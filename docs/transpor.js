/* Transposição do Agente Musical: mesma lógica de ferramentas/transpor.py.
   Os testes (testes/test_transpor.py) conferem que os dois dão o mesmo resultado. */
(function (raiz) {
  "use strict";
  var LETRAS = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
  var SUSTENIDOS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"];
  var BEMOIS = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"];
  var MAIORES_BEMOL = [1, 3, 5, 8, 10];
  var MENORES_BEMOL = [0, 2, 3, 5, 7, 10];
  var QUALIDADE = "(?:maj|min|dim|aug|sus|add|m|M|º|°|\\+|-|\\d|\\(|\\)|#|b|♯|♭)*";
  var ACORDE = new RegExp("^([A-G])([#b♯♭]?)(" + QUALIDADE + ")(?:/([A-G])([#b♯♭]?))?$");
  var COLCHETE = /\[([^\]\s]+)\]/g;
  var TAB = /^(\s*[A-Ga-g][#b]?\s?\|)(.*)$/;
  var PONTUACAO = /^(?:\||\|\||-+|\(|\)|%|x\d+|\d+x|\/|N\.C\.|\.\.\.)$/i;

  function mod12(n) { return ((n % 12) + 12) % 12; }

  function altura(letra, acidente) {
    var v = LETRAS[letra];
    if (acidente === "#" || acidente === "♯") v += 1;
    else if (acidente === "b" || acidente === "♭") v -= 1;
    return mod12(v);
  }

  function eAcorde(t) { return ACORDE.test(t); }

  function transporAcorde(t, semitons, bemois) {
    var m = ACORDE.exec(t);
    if (!m) return t;
    var nomes = bemois ? BEMOIS : SUSTENIDOS;
    var novo = nomes[mod12(altura(m[1], m[2]) + semitons)] + m[3];
    if (m[4]) novo += "/" + nomes[mod12(altura(m[4], m[5] || "") + semitons)];
    return novo;
  }

  function eRotulo(t) {
    return (t.charAt(0) === "[" && t.charAt(t.length - 1) === "]") || t.charAt(t.length - 1) === ":";
  }

  function linhaDeAcordes(tokens) {
    if (!tokens.length) return false;
    var acordes = 0;
    for (var i = 0; i < tokens.length; i++) {
      var t = tokens[i];
      if (eAcorde(t)) acordes++;
      else if (PONTUACAO.test(t)) continue;
      else if (eRotulo(t) && acordes === 0) continue;
      else return false;
    }
    return acordes > 0;
  }

  function partesDaLinha(linha) {
    var re = /\S+/g, m, partes = [];
    while ((m = re.exec(linha)) !== null) partes.push({ texto: m[0], inicio: m.index });
    return partes;
  }

  function transporLinha(linha, semitons, bemois) {
    var partes = partesDaLinha(linha);
    var tokens = partes.map(function (p) { return p.texto; });
    if (linhaDeAcordes(tokens)) {
      var saida = "";
      partes.forEach(function (p) {
        var novo = eAcorde(p.texto) ? transporAcorde(p.texto, semitons, bemois) : p.texto;
        if (saida.length < p.inicio) saida += new Array(p.inicio - saida.length + 1).join(" ");
        else if (saida && saida.charAt(saida.length - 1) !== " ") saida += " ";
        saida += novo;
      });
      return saida;
    }
    return linha.replace(COLCHETE, function (todo, dentro) {
      return eAcorde(dentro) ? "[" + transporAcorde(dentro, semitons, bemois) + "]" : todo;
    });
  }

  function eLinhaDeTab(linha) {
    var m = TAB.exec(linha);
    return !!m && (m[2].match(/-/g) || []).length >= 3;
  }

  function ajusteDoBloco(corpos, semitons) {
    var casas = [];
    corpos.forEach(function (c) { (c.match(/\d+/g) || []).forEach(function (n) { casas.push(parseInt(n, 10)); }); });
    if (!casas.length) return semitons;
    var min = Math.min.apply(null, casas), max = Math.max.apply(null, casas), ajuste = semitons;
    while (min + ajuste < 0) ajuste += 12;
    while (max + ajuste > 24 && min + ajuste - 12 >= 0) ajuste -= 12;
    return ajuste;
  }

  function transporBlocoDeTab(linhas, semitons) {
    var cabecas = [], corpos = [];
    linhas.forEach(function (l) { var m = TAB.exec(l); cabecas.push(m[1]); corpos.push(m[2]); });
    var ajuste = ajusteDoBloco(corpos, semitons);
    if (ajuste === 0) return linhas.slice();
    var inserir = {};
    var numeros = corpos.map(function (corpo) {
      var achados = {}, re = /\d+/g, m;
      while ((m = re.exec(corpo)) !== null) {
        var novo = String(parseInt(m[0], 10) + ajuste);
        var cresce = novo.length - m[0].length;
        if (cresce < 0) { novo += new Array(-cresce + 1).join("-"); cresce = 0; }
        var fim = m.index + m[0].length;
        achados[m.index] = { fim: fim, novo: novo, cresce: cresce };
        inserir[fim] = Math.max(inserir[fim] || 0, cresce);
      }
      return achados;
    });
    var saidas = corpos.map(function (corpo, idx) {
      var achados = numeros[idx], fimDoNumero = {}, dentro = {};
      Object.keys(achados).forEach(function (k) {
        var ini = parseInt(k, 10), a = achados[k];
        fimDoNumero[a.fim] = a.cresce;
        for (var x = ini + 1; x < a.fim; x++) dentro[x] = true;
      });
      var saida = "", pendente = 0, c = 0;
      while (c <= corpo.length) {
        pendente += (inserir[c] || 0) - (fimDoNumero[c] || 0);
        if (!dentro[c] && pendente) { saida += new Array(pendente + 1).join("-"); pendente = 0; }
        if (c === corpo.length) break;
        if (achados[c]) {
          var a = achados[c];
          saida += a.novo;
          for (var k = c + 1; k < a.fim; k++) pendente += inserir[k] || 0;
          c = a.fim;
          continue;
        }
        saida += corpo.charAt(c);
        c++;
      }
      return saida;
    });
    return cabecas.map(function (c, i) { return c + saidas[i]; });
  }

  function primeiroAcorde(texto) {
    var linhas = texto.split("\n");
    for (var i = 0; i < linhas.length; i++) {
      var tokens = linhas[i].split(/\s+/).filter(Boolean);
      if (linhaDeAcordes(tokens)) {
        for (var j = 0; j < tokens.length; j++) if (eAcorde(tokens[j])) return tokens[j];
      }
      var re = /\[([^\]\s]+)\]/g, m;
      while ((m = re.exec(linhas[i])) !== null) if (eAcorde(m[1])) return m[1];
    }
    return null;
  }

  function tomProvavel(texto) {
    var a = primeiroAcorde(texto);
    if (!a) return [0, false];
    var m = ACORDE.exec(a);
    var q = m[3];
    var menor = q.charAt(0) === "m" && q.indexOf("maj") !== 0;
    return [altura(m[1], m[2]), menor];
  }

  function escolherGrafia(semitons, tomOrigem, grafia) {
    if (grafia === "bemois") return true;
    if (grafia === "sustenidos") return false;
    var alt = mod12(tomOrigem[0] + semitons);
    return (tomOrigem[1] ? MENORES_BEMOL : MAIORES_BEMOL).indexOf(alt) !== -1;
  }

  function transporTexto(texto, semitons, grafia, tomOrigem, tabs) {
    if (!tomOrigem) tomOrigem = tomProvavel(texto);
    if (tabs === undefined) tabs = true;
    var bemois = escolherGrafia(semitons, tomOrigem, grafia || "auto");
    var linhas = texto.split("\n"), saida = [], i = 0;
    while (i < linhas.length) {
      if (tabs && eLinhaDeTab(linhas[i])) {
        var j = i;
        while (j < linhas.length && eLinhaDeTab(linhas[j])) j++;
        Array.prototype.push.apply(saida, transporBlocoDeTab(linhas.slice(i, j), semitons));
        i = j;
      } else {
        saida.push(transporLinha(linhas[i], semitons, bemois));
        i++;
      }
    }
    return saida.join("\n");
  }

  var api = {
    eAcorde: eAcorde,
    eLinhaDeTab: eLinhaDeTab,
    linhaDeAcordes: linhaDeAcordes,
    partesDaLinha: partesDaLinha,
    transporAcorde: transporAcorde,
    transporTexto: transporTexto,
    tomProvavel: tomProvavel,
    escolherGrafia: escolherGrafia
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else raiz.Transpor = api;
})(this);
