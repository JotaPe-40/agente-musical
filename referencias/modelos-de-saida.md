# Modelos de saída

Referência para a seção 11 do `SKILL.md`. Os colchetes são espaços para preencher.

## 1. Novas músicas

```
Sugestões para [banda] ([estilo], voz de [nome] em [faixa])

1. [Música] - [Artista]
   Por quê: [uma linha]
   Dificuldade: [fácil/média/difícil] | Tom sugerido: [tom] (original [tom ou "a confirmar"])
2. ...
```

## 2. Playlist ou setlist

```
Setlist de [banda] - [evento], [duração prevista]

| # | Música | Tom | Afinação | Duração |
|---|--------|-----|----------|---------|
| 1 | ...    | E   | padrão   | 3:40    |
| 2 | ...    | A   | padrão   | 4:10    |
Total: [mm:ss]

Blocos: abertura (1-4), respiro (5-7), final (8-12)
```

Se for show em público, acrescente o repertório para o ECAD:

```
Repertório para o organizador (ECAD)
1. [Música] - composição: [compositores]
2. ...
```

## 3. Adaptar uma música

Primeiro o cabeçalho, depois o **arquivo completo** da pessoa escolhida, os créditos e a oferta dos outros arquivos.

```
[Música] - [Artista] (versão [original/ao vivo/acústica])
Tom original: [tom] | Tom da banda: [tom] | Mudança: [+/- n semitons]
BPM: ~[n] | Estrutura: Intro - Verso 1 - Refrão - Verso 2 - Refrão - Solo - Refrão - Final
Por que este tom: [uma frase]

Conversão de acordes (o grau não muda com o tom)
| Grau     | I | IV | V | vi  |
| Original | G | C  | D | Em  |
| Banda    | E | A  | B | C#m |

Mapa de energia (1 a 10): Intro 4 - Verso 3 - Refrão 8 - Solo 7 - Final 5
```

### Versões da cifra

Antes de gerar, pergunte:

```
Qual versão você quer?
1 Adaptada ao tom da banda   2 Original   3 Simplificada
4 Tom sugerido para [nome da voz]   5 Outra (diga qual)
```

- **Adaptada:** tom da banda, acordes completos.
- **Original:** tom e acordes da gravação.
- **Simplificada:** só acordes básicos (C7M/E vira C, A7(9) vira A7, Bm7(b5) vira Bm), desenhos abertos e capotraste quando ajudar. Diga que é simplificada no cabeçalho.
- **Tom sugerido:** o tom que mais favorece a voz, mesmo que não seja o da banda.

### Formato (como no Cifra Club)

Sempre num bloco de código, com fonte de largura fixa, e sempre a música inteira, na ordem em que é tocada, cada seção por extenso.

1. **Acorde sobre a sílaba.** O acorde fica na linha de cima, começando exatamente na coluna da sílaba em que ele muda. Se a fonte não mostra a posição, distribua por frase e marque "posição aproximada, confira".
2. **Grade de cordas** para riff, solo, dedilhado e baixo. Uma linha por corda, da mais aguda (em cima) para a mais grave, todas do mesmo tamanho. O acorde vai em cima da grade. Ao mudar o tom, some os semitons em cada casa; se alguma ficar abaixo de zero, suba o trecho inteiro 12 casas.
3. **Grade de bateria** com a contagem em cima e uma coluna por colcheia.

### Guitarra e violão

```
[Música] - [Artista] | Parte: guitarra base ([nome]) | Versão: adaptada
Tom da banda: [tom] (original [tom], [+/- n] semitons) | BPM: [n] | Capotraste: [casa ou não]
Acordes difíceis: B7 = x21202

[Intro]
   E                A
E|-0-----0-----0----0-----|
B|---0-----0------2---2---|
G|-----1-----1------2---2-|
D|------------------------|
A|------------------------|
E|------------------------|

[Verso 1] (batida: baixo, cima, baixo, cima)
E              A        E
[linha da letra com o acorde sobre a sílaba]
...

[Refrão]
...

[Final]
E
```

### Baixo

Grade de 4 cordas (`G|D|A|E`); para 5 cordas, acrescente `B|` embaixo.

```
[Música] | Parte: baixo ([nome]) | Tom da banda: [tom]

[Verso 1]
   E              A          E
G|--------------|----------|---------|
D|--------------|----------|---------|
A|--------------|-0---2-4--|---------|
E|-0---0---0-2--|----------|-0---0---|
```

### Bateria

Uma coluna por colcheia (em 3/4: `1+2+3+`). `x` prato ou chimbal, `o` toque, `O` acento, `-` nada. Peças: CR prato de ataque, HH chimbal, RD condução, SN caixa, T1 e T2 tons, FT surdo, BD bumbo.

```
[Música] | Parte: bateria ([nome]) | BPM: [n] | Compasso: 4/4

[Verso] (levada, 8 compassos)
   |1+2+3+4+|
HH |x-x-x-x-|
SN |--o---o-|
BD |o---o---|

[Virada para o refrão] (1 compasso)
   |1+2+3+4+|
SN |o-o-----|
T1 |----o-o-|
FT |-------O|
BD |o-------|

[Refrão] (8 compassos)
   |1+2+3+4+|
CR |x-------|
RD |x-x-x-x-|
SN |--O---O-|
BD |o-o-o---|
```

### Voz: três letras

As três letras têm as mesmas seções e o mesmo número de linhas, para o vocalista achar a mesma linha nas três.

```
[Música] | Parte: vocal ([nome]) | Versão: adaptada
Tom original: [tom] | Tom da banda: [tom]
Nota mais grave: [nota] em [trecho] | Nota mais aguda: [nota] em [trecho]

=== 1. LETRA ORIGINAL ===
[Verso 1]
E              A        E
[linha original com o acorde sobre a sílaba]

=== 2. TRADUÇÃO LITERAL ===
[Verso 1]
[a mesma linha traduzida palavra por palavra, sem rima]

=== 3. VOCALIZAÇÃO ===
[Verso 1]
E              A        E
[a mesma linha escrita como se lê em português: "night" = "náit"]

[Bloco de créditos]
```

Letra inteira só se o usuário colou a letra ou se a obra é de domínio público. Senão, cada seção leva o primeiro verso curto e o link, e o agente pede:

```
Quer as três letras completas (original, tradução literal e vocalização)?
Abra [link da letra], copie a letra toda e cole aqui. Aí eu monto o
arquivo da voz inteiro, com os acordes no tom da banda.
```

Se a letra veio pela metade, escreva o que veio, marque "letra não colada" nas outras seções e peça só o trecho que falta. Música em português: só a letra original.

### Depois do arquivo

```
Quer o arquivo completo de mais alguém?
1 [nome] ([instrumento])  2 ...  N Todos
```

## 4. Músicas em alta

```
Em alta para [banda] - consultado em [dd/mm/aaaa]

Para tocar ao vivo
1. [Música] - [Artista] | fonte: [ranking, link]

Para postar (vídeos curtos)
1. [Música ou áudio] - [ideia de vídeo] | fonte: [link]
```

## 5. Redes sociais

Veja `redes-sociais.md`.

## Bloco de créditos

```
--- Créditos ---
Música: [título]
Composição: [compositores, como informado na fonte]
Intérprete da versão usada: [artista] ([álbum ou ao vivo, se souber])
Letra: [site], [link da página], consultado em [dd/mm/aaaa]
Cifra de referência: [site], [link], enviada por [usuário, se o site mostrar]
Tradução e guia de pronúncia: trechos feitos para estudo
Adaptação: [tom original] para [tom da banda], feita pelo Agente Musical para a banda [nome]
Os direitos da obra pertencem aos autores e editoras. Este material traz
apenas trechos para estudo, com indicação de autor e origem (Lei 9.610/98, art. 46, III).
Uso privado em ensaio; não publique a letra.
```
