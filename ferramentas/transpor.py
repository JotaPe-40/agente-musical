#!/usr/bin/env python3
"""Ferramenta de transposição do Agente Musical. Só usa Python padrão.

Transpõe uma cifra inteira (acordes em cima da letra, linhas de acordes,
acordes entre colchetes no estilo [Em]Amazing e tablaturas em grade de
cordas, como E|-2---4-) mantendo o alinhamento, e calcula a casa do
capotraste. Grades de bateria (HH|, SN|, BD|) não mudam.

Exemplos:
    python3 ferramentas/transpor.py -3 < cifra.txt
    python3 ferramentas/transpor.py --de G --para E cifra.txt
    python3 ferramentas/transpor.py --de C --instrumento sax-alto cifra.txt
    python3 ferramentas/transpor.py acordes "G C D Em" -3
    python3 ferramentas/transpor.py capo --tom B --desenho A

Grafia: automática pelo tom de destino (tons como F, Bb, Eb, Dm, Gm usam
bemóis; os outros, sustenidos). Use --bemois ou --sustenidos para forçar.

A mesma lógica está em docs/transpor.js (a página do repositório); os
testes conferem que as duas dão o mesmo resultado.
"""

import argparse
import re
import sys

LETRAS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
SUSTENIDOS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
BEMOIS = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]

# Nome de cada tom pela altura (0 = C), com a grafia de menos acidentes.
TONS_MAIORES = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
TONS_MENORES = ["Cm", "C#m", "Dm", "Ebm", "Em", "Fm", "F#m", "Gm", "G#m", "Am", "Bbm", "Bm"]
MAIORES_BEMOL = {1, 3, 5, 8, 10}
MENORES_BEMOL = {0, 2, 3, 5, 7, 10}

INSTRUMENTOS = {
    "concerto": 0, "flauta": 0, "trombone": 0, "violino": 0,
    "trompete": 2, "clarinete": 2, "sax-tenor": 2, "sax-soprano": 2,
    "sax-alto": 9, "sax-baritono": 9,
    "trompa": 7,
}

QUALIDADE = r"(?:maj|min|dim|aug|sus|add|m|M|º|°|\+|-|\d|\(|\)|#|b|♯|♭)*"
ACORDE = re.compile(r"^([A-G])([#b♯♭]?)(" + QUALIDADE + r")(?:/([A-G])([#b♯♭]?))?$")
COLCHETE = re.compile(r"\[([^\]\s]+)\]")
TAB = re.compile(r"^(\s*[A-Ga-g][#b]?\s?\|)(.*)$")
PONTUACAO = re.compile(r"^(?:\||\|\||-+|\(|\)|%|x\d+|\d+x|/|N\.C\.|\.\.\.)$", re.IGNORECASE)


def altura(letra, acidente):
    valor = LETRAS[letra]
    if acidente in ("#", "♯"):
        valor += 1
    elif acidente in ("b", "♭"):
        valor -= 1
    return valor % 12


def ler_tom(texto):
    """'Bb' -> (10, False); 'C#m' -> (1, True)."""
    m = re.match(r"^([A-G])([#b♯♭]?)(m?)$", texto.strip())
    if not m:
        raise ValueError(f"não entendi o tom '{texto}' (use algo como G, Bb ou F#m)")
    return altura(m.group(1), m.group(2)), m.group(3) == "m"


def nome_do_tom(alt, menor):
    return (TONS_MENORES if menor else TONS_MAIORES)[alt % 12]


def usa_bemois(alt, menor):
    return (alt % 12) in (MENORES_BEMOL if menor else MAIORES_BEMOL)


def e_acorde(token):
    return bool(ACORDE.match(token))


def transpor_acorde(token, semitons, bemois):
    m = ACORDE.match(token)
    if not m:
        return token
    letra, acidente, qualidade, baixo_letra, baixo_acidente = m.groups()
    nomes = BEMOIS if bemois else SUSTENIDOS
    novo = nomes[(altura(letra, acidente) + semitons) % 12] + qualidade
    if baixo_letra:
        novo += "/" + nomes[(altura(baixo_letra, baixo_acidente) + semitons) % 12]
    return novo


def e_rotulo(token):
    return (token.startswith("[") and token.endswith("]")) or token.endswith(":")


def linha_de_acordes(tokens):
    """Uma linha é de acordes se tem ao menos um acorde e o resto é rótulo
    no começo ([Intro], Refrão:) ou pontuação de cifra (|, x2, -)."""
    if not tokens:
        return False
    acordes = 0
    for i, t in enumerate(tokens):
        if e_acorde(t):
            acordes += 1
        elif PONTUACAO.match(t):
            continue
        elif e_rotulo(t) and acordes == 0:
            continue
        else:
            return False
    return acordes > 0


def transpor_linha(linha, semitons, bemois):
    partes = list(re.finditer(r"\S+", linha))
    tokens = [p.group(0) for p in partes]
    if linha_de_acordes(tokens):
        saida = ""
        for p in partes:
            t = p.group(0)
            novo = transpor_acorde(t, semitons, bemois) if e_acorde(t) else t
            if len(saida) < p.start():
                saida += " " * (p.start() - len(saida))
            elif saida and not saida.endswith(" "):
                saida += " "
            saida += novo
        return saida
    # Acordes entre colchetes no meio da letra: [Em]Amazing
    def troca(m):
        dentro = m.group(1)
        if e_acorde(dentro):
            return "[" + transpor_acorde(dentro, semitons, bemois) + "]"
        return m.group(0)
    return COLCHETE.sub(troca, linha)


def e_linha_de_tab(linha):
    """Linha de tablatura de corda: E|-2---4-, B|---, G|... (baixo: G|D|A|E)."""
    m = TAB.match(linha)
    return bool(m) and m.group(2).count("-") >= 3


def ajuste_do_bloco(corpos, semitons):
    """Quantos semitons somar nas casas do bloco inteiro. Se alguma casa
    ficaria abaixo de zero, o bloco todo sobe uma oitava (+12), para o
    desenho do riff continuar o mesmo; se passaria da casa 24, desce uma."""
    casas = [int(n) for corpo in corpos for n in re.findall(r"\d+", corpo)]
    if not casas:
        return semitons
    ajuste = semitons
    while min(casas) + ajuste < 0:
        ajuste += 12
    while max(casas) + ajuste > 24 and min(casas) + ajuste - 12 >= 0:
        ajuste -= 12
    return ajuste


def transpor_bloco_de_tab(linhas, semitons):
    """Soma os semitons em cada casa e mantém as cordas alinhadas: quando
    uma casa ganha um dígito (9 vira 11), todas as cordas ganham um traço
    na mesma coluna."""
    cabecas, corpos = [], []
    for linha in linhas:
        m = TAB.match(linha)
        cabecas.append(m.group(1))
        corpos.append(m.group(2))
    ajuste = ajuste_do_bloco(corpos, semitons)
    if ajuste == 0:
        return list(linhas)

    numeros = []  # por linha: {início: (fim, texto novo, crescimento)}
    inserir = {}  # coluna -> traços a inserir antes dela
    for corpo in corpos:
        achados = {}
        for m in re.finditer(r"\d+", corpo):
            novo = str(int(m.group(0)) + ajuste)
            cresce = len(novo) - len(m.group(0))
            if cresce < 0:
                novo += "-" * (-cresce)
                cresce = 0
            achados[m.start()] = (m.end(), novo, cresce)
            inserir[m.end()] = max(inserir.get(m.end(), 0), cresce)
        numeros.append(achados)

    saidas = []
    for corpo, achados in zip(corpos, numeros):
        fim_do_numero = {fim: cresce for fim, _, cresce in achados.values()}
        dentro = set()
        for inicio, (fim, _, _) in achados.items():
            dentro.update(range(inicio + 1, fim))
        saida, pendente, c = "", 0, 0
        while c <= len(corpo):
            pendente += inserir.get(c, 0) - fim_do_numero.get(c, 0)
            if c not in dentro and pendente:
                saida += "-" * pendente
                pendente = 0
            if c == len(corpo):
                break
            if c in achados:
                fim, novo, _ = achados[c]
                saida += novo
                # Colunas dentro do número antigo: só contam as inserções.
                for k in range(c + 1, fim):
                    pendente += inserir.get(k, 0)
                c = fim
                continue
            saida += corpo[c]
            c += 1
        saidas.append(saida)
    return [c + s for c, s in zip(cabecas, saidas)]


def primeiro_acorde(texto):
    for linha in texto.splitlines():
        partes = linha.split()
        if linha_de_acordes(partes):
            for t in partes:
                if e_acorde(t):
                    return t
        for m in COLCHETE.finditer(linha):
            if e_acorde(m.group(1)):
                return m.group(1)
    return None


def tom_provavel(texto):
    """Usa o primeiro acorde como palpite do tom (só para escolher a grafia)."""
    acorde = primeiro_acorde(texto)
    if not acorde:
        return 0, False
    m = ACORDE.match(acorde)
    qualidade = m.group(3)
    menor = qualidade.startswith("m") and not qualidade.startswith("maj")
    return altura(m.group(1), m.group(2)), menor


def escolher_grafia(semitons, tom_origem, grafia):
    if grafia == "bemois":
        return True
    if grafia == "sustenidos":
        return False
    alt, menor = tom_origem
    return usa_bemois(alt + semitons, menor)


def transpor_texto(texto, semitons, grafia="auto", tom_origem=None, tabs=True):
    """Transpõe acordes e, se tabs=True, as casas das tablaturas de corda.
    Grades de bateria (HH|, SN|, BD|) ficam como estão."""
    if tom_origem is None:
        tom_origem = tom_provavel(texto)
    bemois = escolher_grafia(semitons, tom_origem, grafia)
    linhas = texto.split("\n")
    saida, i = [], 0
    while i < len(linhas):
        if tabs and e_linha_de_tab(linhas[i]):
            j = i
            while j < len(linhas) and e_linha_de_tab(linhas[j]):
                j += 1
            saida.extend(transpor_bloco_de_tab(linhas[i:j], semitons))
            i = j
        else:
            saida.append(transpor_linha(linhas[i], semitons, bemois))
            i += 1
    return "\n".join(saida)


def casa_do_capo(tom, desenho):
    """Casa do capotraste para soar em `tom` tocando o desenho de `desenho`."""
    a, _ = ler_tom(tom)
    b, _ = ler_tom(desenho)
    return (a - b) % 12


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)

    if argv and argv[0] == "capo":
        p = argparse.ArgumentParser(prog="transpor.py capo", description="Calcula a casa do capotraste.")
        p.add_argument("--tom", required=True, help="tom em que a banda toca (ex.: B)")
        p.add_argument("--desenho", required=True, help="desenho de acordes que o violão vai usar (ex.: A)")
        a = p.parse_args(argv[1:])
        casa = casa_do_capo(a.tom, a.desenho)
        print(f"Capotraste na casa {casa}: desenho de {a.desenho} soa em {a.tom}." if casa
              else f"Sem capotraste: o desenho de {a.desenho} já soa em {a.tom}.")
        return 0

    if argv and argv[0] == "acordes":
        p = argparse.ArgumentParser(prog="transpor.py acordes", description="Transpõe uma lista curta de acordes.")
        p.add_argument("lista", help='acordes entre aspas, ex.: "G C D Em"')
        p.add_argument("semitons", type=int)
        g = p.add_mutually_exclusive_group()
        g.add_argument("--bemois", action="store_const", const="bemois", dest="grafia")
        g.add_argument("--sustenidos", action="store_const", const="sustenidos", dest="grafia")
        a = p.parse_args(argv[1:])
        tokens = re.split(r"[\s,|]+", a.lista.strip())
        estranhos = [t for t in tokens if t and not e_acorde(t)]
        if estranhos:
            print("não entendi: " + " ".join(estranhos), file=sys.stderr)
            return 1
        bemois = escolher_grafia(a.semitons, tom_provavel(a.lista), a.grafia or "auto")
        print(" ".join(transpor_acorde(t, a.semitons, bemois) for t in tokens if t))
        return 0

    p = argparse.ArgumentParser(description="Transpõe uma cifra inteira mantendo o alinhamento.")
    p.add_argument("posicionais", nargs="*", metavar="[semitons] [arquivo]",
                   help="quantos semitons subir (negativo desce) e o arquivo da cifra; sem arquivo, lê da entrada padrão")
    p.add_argument("--de", help="tom original (ex.: G)")
    p.add_argument("--para", help="tom de destino (ex.: E)")
    p.add_argument("--instrumento", choices=sorted(INSTRUMENTOS), default="concerto",
                   help="escreve a parte para um instrumento transpositor")
    p.add_argument("--sem-tab", action="store_true", help="não mexe nas tablaturas")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--bemois", action="store_const", const="bemois", dest="grafia")
    g.add_argument("--sustenidos", action="store_const", const="sustenidos", dest="grafia")
    a = p.parse_args(argv)
    a.semitons, a.arquivo = None, None
    for item in a.posicionais:
        if re.fullmatch(r"[+-]?\d+", item) and a.semitons is None and a.arquivo is None:
            a.semitons = int(item)
        elif a.arquivo is None:
            a.arquivo = item
        else:
            p.error(f"não entendi '{item}'")

    texto = open(a.arquivo, encoding="utf-8").read() if a.arquivo else sys.stdin.read()
    texto = texto.rstrip("\n")

    tom_origem = ler_tom(a.de) if a.de else tom_provavel(texto)
    if a.para:
        destino, menor = ler_tom(a.para)
        semitons = (destino - tom_origem[0]) % 12
        if semitons > 6:
            semitons -= 12
    elif a.semitons is not None:
        semitons = a.semitons
    elif a.instrumento != "concerto":
        semitons = 0
    else:
        p.error("diga quantos semitons ou use --para")

    semitons += INSTRUMENTOS[a.instrumento]
    grafia = a.grafia or "auto"
    print(transpor_texto(texto, semitons, grafia, tom_origem, not a.sem_tab))

    destino_alt = tom_origem[0] + semitons
    bemois = escolher_grafia(semitons, tom_origem, grafia)
    nome = (BEMOIS if bemois else SUSTENIDOS)[destino_alt % 12] + ("m" if tom_origem[1] else "")
    origem = nome_do_tom(*tom_origem)
    parte = "" if a.instrumento == "concerto" else f", parte escrita para {a.instrumento}"
    print(f"\n[{origem} para {nome}: {semitons:+d} semitons{parte}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
