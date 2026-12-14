# Tom e transposição

Referência para a seção 6 do `SKILL.md`.

## Passo a passo

1. Ache a faixa confortável do vocalista (nota mais grave e mais aguda que ele sustenta sem cansar).
2. Ache a nota mais grave e a mais aguda da melodia original.
3. Conte quantos semitons a melodia precisa subir ou descer para caber na faixa, com o ponto mais alto do refrão na zona preferida.
4. Se a voz original é de outro tipo (feminina e masculina), teste a mudança de oitava antes de transpor muito.
5. Entre dois tons possíveis, escolha o mais fácil para os instrumentos.
6. Some o mesmo número de semitons a todos os acordes.

## Tabela de transposição (nota fundamental)

Ache a fundamental do acorde na coluna "Original" e ande até a coluna do número de semitons. O tipo do acorde (m, 7, maj7, sus4, dim, add9) não muda. Em acordes com baixo (`D/F#`), transponha as duas notas.

Esta tabela usa uma grafia fixa. Ao escrever, prefira bemóis em tons como F, Bb, Eb, Ab, Db, Dm, Gm, Cm e Fm, e sustenidos nos outros (C# = Db, Eb = D#, F# = Gb, Ab = G#, Bb = A#).

| Original | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 | +9 | +10 | +11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **C** | C# | D | Eb | E | F | F# | G | Ab | A | Bb | B |
| **C#** | D | Eb | E | F | F# | G | Ab | A | Bb | B | C |
| **D** | Eb | E | F | F# | G | Ab | A | Bb | B | C | C# |
| **Eb** | E | F | F# | G | Ab | A | Bb | B | C | C# | D |
| **E** | F | F# | G | Ab | A | Bb | B | C | C# | D | Eb |
| **F** | F# | G | Ab | A | Bb | B | C | C# | D | Eb | E |
| **F#** | G | Ab | A | Bb | B | C | C# | D | Eb | E | F |
| **G** | Ab | A | Bb | B | C | C# | D | Eb | E | F | F# |
| **Ab** | A | Bb | B | C | C# | D | Eb | E | F | F# | G |
| **A** | Bb | B | C | C# | D | Eb | E | F | F# | G | Ab |
| **Bb** | B | C | C# | D | Eb | E | F | F# | G | Ab | A |
| **B** | C | C# | D | Eb | E | F | F# | G | Ab | A | Bb |

Para descer, use 12 menos o número: descer 3 semitons é o mesmo que subir 9.

## Nomes das notas

| Português | Dó | Ré | Mi | Fá | Sol | Lá | Si |
|---|---|---|---|---|---|---|---|
| Cifra | C | D | E | F | G | A | B |

O Dó central é C4 (Dó4). O Lá do diapasão, 440 Hz, é A4.

## Tipos de voz (faixas aproximadas)

São médias de manuais de canto; cada pessoa varia. Use só como ponto de partida e confirme com o vocalista.

| Tipo | Faixa típica |
|---|---|
| Baixo | E2 a E4 |
| Barítono | A2 a A4 |
| Tenor | C3 a C5 |
| Contralto | F3 a F5 |
| Mezzo-soprano | A3 a A5 |
| Soprano | C4 a C6 |

## Capotraste

Para tocar no tom K usando o desenho do tom S, coloque o capotraste na casa (K − S) em semitons.

| Tom da banda | Desenho fácil | Capotraste |
|---|---|---|
| Bb | G | casa 3 |
| B | A | casa 2 |
| C# / Db | C | casa 1 |
| Eb | C | casa 3 |
| F | D | casa 3 |
| F# | E | casa 2 |
| Ab | G | casa 1 |

Afinação meio tom abaixo (Eb padrão): tudo soa um semitom abaixo do desenho.

## Instrumentos transpositores

A parte é escrita a partir do tom de concerto (o tom que a banda toca de verdade).

| Instrumento | Afinação | Escreva | Exemplo (concerto em C) |
|---|---|---|---|
| Trompete, clarinete, sax soprano | Si bemol | +2 semitons | D |
| Sax tenor | Si bemol | +2 semitons (uma oitava abaixo na prática) | D |
| Sax alto | Mi bemol | +9 semitons (sexta maior acima) | A |
| Sax barítono | Mi bemol | +9 semitons (uma oitava abaixo na prática) | A |
| Trompa | Fá | +7 semitons (quinta justa acima) | G |
| Flauta, trombone, violino, oboé | Dó | sem transposição | C |

Exemplo: banda em E. Sax alto lê em Db (E + 9; escreva Db, que tem menos acidentes que C#). Trompete lê em F# (E + 2).

## Conferência automática

`testes/conferir_transposicao.py` compara a lista de acordes original com a adaptada e confirma que todos andaram o mesmo número de semitons.
