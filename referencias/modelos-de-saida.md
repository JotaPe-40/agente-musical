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

### Arquivo completo (qualquer instrumento)

A música inteira, na ordem em que é tocada, cada seção por extenso, mesmo quando repete.

```
[Música] | Parte: [instrumento] ([nome])
Tom da banda: [tom] (original [tom], [+/- n]) | BPM: [n] | Capotraste: [casa ou não]
Acordes difíceis: [ex.: B7 = x21202]

[Intro] (4 compassos) [função / levada]
| E | E | A | E |

[Verso 1] (8 compassos, energia 3) [levada]
| E | E | A | E |
| E | E | B | B |

[Refrão] (8 compassos, energia 8) [levada]
| A | B | E | C#m |
| A | B | E | E   |

... (todas as seções até o fim)

[Final]
| E | E (corta) |

[Bloco de créditos]
```

Depois do arquivo:

```
Quer o arquivo completo de mais alguém?
1 [nome] ([instrumento])  2 ...  N Todos
```

### Arquivo do vocal

```
[Música] | Parte: vocal ([nome])
Tom original: [tom] | Tom da banda: [tom]
Nota mais grave: [nota] em [trecho] | Nota mais aguda: [nota] em [trecho]

[Verso 1]
     E                  A
[linha da letra, com o acorde em cima da sílaba onde muda]
...
(letra inteira só se o usuário colou a letra ou se a obra é de domínio público;
 senão, o primeiro verso curto de cada seção e o link da letra)

Tradução e pronúncia (todas as linhas se a letra foi colada; senão, trechos)
| Original | Tradução | Pronúncia |

[Bloco de créditos]
```

Pedido da letra, quando ela é protegida e ainda não foi colada:

```
Quer a tradução e a pronúncia da letra inteira? Abra [link da letra],
copie a letra toda e cole aqui. Aí eu monto o arquivo do vocal com a letra
completa, os acordes no tom da banda e a tradução linha a linha.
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
