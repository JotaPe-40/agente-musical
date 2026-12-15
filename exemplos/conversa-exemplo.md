# Conversa de exemplo

Banda e pessoas inventadas. A música é "Amazing Grace" (letra de John Newton, publicada em 1779; melodia tradicional "New Britain"), em domínio público. Por isso a letra inteira pode aparecer aqui. Com uma música protegida, o agente pediria que o usuário colasse a letra (veja a nota no fim).

A cifra é uma harmonização simples e comum desta melodia, em 3/4, para fins de exemplo.

O exemplo mostra três comportamentos:

1. O perfil da banda aparece uma vez; depois, só um aviso de uma linha quando algo muda.
2. Quando o usuário pesquisa por outra pessoa, o agente pergunta de quem é o arquivo.
3. A adaptação gera o **arquivo completo** da música e oferece os arquivos dos outros.

---

**Usuário:** Leia e siga as instruções deste arquivo: https://raw.githubusercontent.com/JotaPe-40/agente-musical/main/SKILL.md

**Agente:** Oi! Sou o Agente Musical. Vou fazer algumas perguntas rápidas para conhecer a banda.
Qual o nome da banda e o estilo? É cover, autoral ou misto?

**Usuário:** Os Exemplos, pop rock e gospel, cover.

**Agente:** Onde vocês costumam tocar e quanto dura o show?

**Usuário:** Bar e igreja, 1h30.

**Agente:** E você? Nome e o que faz na banda.

**Usuário:** Beto, sou o roadie e estou começando no violão. Estou pesquisando pela vocalista, a Ana.

**Agente:** Beleza, Beto. Então as perguntas de voz são sobre a Ana. Você sabe o tipo de voz dela, ou a faixa em que ela canta sem cansar?

**Usuário:** Contralto. Ela canta confortável do F3 ao C5, prefere o médio.

**Agente:** Agora os outros, rapidinho: nome, instrumento e nível de cada um.

**Usuário:** Rafa violão intermediário, Leo baixo iniciante, Bia bateria intermediária, Caio sax alto intermediário.

**Agente:** Confere o perfil:

```
=== PERFIL DA BANDA (cole numa conversa nova para continuar) ===
Banda: Os Exemplos | Estilo: pop rock e gospel | Formato: cover, bar e igreja, shows de 1h30
Você: Beto, roadie, começando no violão | pesquisa pela vocalista
Voz principal: Ana | contralto | confortável: F3 a C5 | prefere médio
Rafa: violão, intermediário, afinação padrão
Leo: baixo 4 cordas, iniciante
Bia: bateria acústica, intermediária
Caio: sax alto (Mi bemol), intermediário
Tons já usados: nenhum ainda
Última atualização: 14/12/2026
```

Dá para colar esse bloco numa conversa nova, junto com o link da skill, para continuar de onde paramos.

O que vocês querem agora?
1. Novas músicas  2. Playlist ou setlist  3. Adaptar uma música  4. Músicas em alta  5. Redes sociais  6. Atualizar o perfil

**Usuário:** 3, Amazing Grace. A Ana não gosta de agudo no fim do show.

**Agente:** Anotei no perfil: a Ana prefere poupar agudos no fim do show.
Faço primeiro o arquivo completo de quem?
1. Ana (vocal)  2. Rafa (violão)  3. Você (violão, versão fácil)  4. Leo (baixo)  5. Bia (bateria)  6. Caio (sax)

**Usuário:** 1

**Agente:**

```
Amazing Grace - tradicional (versão hino, 3/4)
Tom de referência: G | Tom da banda: E | Mudança: desce 3 semitons
BPM: ~80 (a confirmar) | Estrutura: Intro - Verso 1 - Verso 2 - Verso 3 - Final
Por que E: em G a melodia vai de D4 a D5 e passa do C5 da Ana;
em E ela fica de B3 a B4, no médio dela, e E é tom de cordas soltas.

Conversão de acordes (o grau não muda com o tom)
| Grau     | I | I7 | IV | V |
| Original | G | G7 | C  | D |
| Banda    | E | E7 | A  | B |

Mapa de energia: Intro 2 - Verso 1 3 - Verso 2 6 - Verso 3 4 - Final 2
```

```
Amazing Grace | Parte: vocal (Ana)
Tom da banda: E (referência G, -3 semitons) | BPM: ~80 | 3/4
Nota mais grave: B3, no "A-" do começo de cada verso
Nota mais aguda: B4, em "like me" e "I once was lost"

[Intro] (4 compassos, só o violão)
| E | E | A | E |

[Verso 1] (16 compassos, energia 3: só violão e voz)
     E                  A        E
A-ma-zing grace, how sweet the sound
                        B
That saved a wretch like me
       E        E7          A       E
I once was lost, but now am found
        E       B       E
Was blind, but now I see

[Verso 2] (16 compassos, energia 6: entra a banda)
     E                    A       E
'Twas grace that taught my heart to fear
                     B
And grace my fears re-lieved
       E         E7         A      E
How pre-cious did that grace ap-pear
        E        B      E
The hour I first be-lieved

[Verso 3] (16 compassos, energia 4: mais suave para poupar a voz)
       E                   A       E
Through ma-ny dan-gers, toils and snares
                    B
I have al-rea-dy come
     E           E7          A      E
'Tis grace hath brought me safe thus far
       E        B       E
And grace will lead me home

[Final] (2 compassos)
| E | E (segura) |

Tradução e pronúncia
| Original                                 | Tradução                                    | Pronúncia                            |
|------------------------------------------|---------------------------------------------|--------------------------------------|
| Amazing grace, how sweet the sound       | Graça maravilhosa, que doce o som           | âmêizin grêis, ráu suít dâ sáund     |
| That saved a wretch like me              | Que salvou um miserável como eu             | dét sêivd â rétch láik mí            |
| I once was lost, but now am found        | Eu estava perdido, mas fui encontrado       | ái uâns uós lóst, bât náu ém fáund   |
| Was blind, but now I see                 | Estava cego, mas agora vejo                 | uós bláind, bât náu ái sí            |
| 'Twas grace that taught my heart to fear | Foi a graça que ensinou meu coração a temer | tuóz grêis dét tót mái rárt tchu fír |
| And grace my fears relieved              | E a graça aliviou meus medos                | énd grêis mái fírz rilívd            |
| How precious did that grace appear       | Quão preciosa essa graça pareceu            | ráu préchâs did dét grêis âpír       |
| The hour I first believed                | Na hora em que primeiro acreditei           | dâ áuâr ái fârst bilívd              |
| Through many dangers, toils and snares   | Por muitos perigos, lutas e armadilhas      | thru méni dêindjârz, tóilz énd snérz |
| I have already come                      | Eu já passei                                | ái hév ól-rédi câm                   |
| 'Tis grace hath brought me safe thus far | Foi a graça que me trouxe a salvo até aqui  | tiz grêis réth brót mi sêif dâs fár  |
| And grace will lead me home              | E a graça vai me levar para casa            | énd grêis uíl líd mi rôum            |

--- Créditos ---
Música: Amazing Grace
Composição: letra de John Newton (1779); melodia tradicional "New Britain"
Intérprete da versão usada: arranjo tradicional de hino
Letra: domínio público
Cifra de referência: harmonização tradicional simples
Tradução e guia de pronúncia: feitos para estudo
Adaptação: G para E, feita pelo Agente Musical para a banda Os Exemplos
Obra em domínio público.
```

Quer o arquivo completo de mais alguém?
1. Rafa (violão)  2. Você (violão, versão fácil)  3. Leo (baixo)  4. Bia (bateria)  5. Caio (sax)  6. Todos

**Usuário:** 2

**Agente:**

```
Amazing Grace | Parte: violão fácil (Beto)
Tom da banda: E | BPM: ~80 | 3/4 | Capotraste: não
Levada: dedilhado em 3 tempos (baixo, corda, corda). Na dúvida, uma batida para baixo por compasso.
Acordes: E (022100)  A (x02220)  B7 (x21202, mais fácil que B)  E7 (020100)

[Intro] (4 compassos)
| E | E | A | E |

[Verso 1] (16 compassos)
| E | E  | A  | E  |
| E | E  | B7 | B7 |
| E | E7 | A  | E  |
| E | B7 | E  | E  |

[Verso 2] (16 compassos)
| E | E  | A  | E  |
| E | E  | B7 | B7 |
| E | E7 | A  | E  |
| E | B7 | E  | E  |

[Verso 3] (16 compassos, dedilhado mais leve)
| E | E  | A  | E  |
| E | E  | B7 | B7 |
| E | E7 | A  | E  |
| E | B7 | E  | E  |

[Final] (2 compassos)
| E | E (deixa soar) |

Troquei B por B7 na sua versão porque é um acorde aberto; o resto da banda segue em B.

--- Créditos ---
(mesmo bloco do arquivo do vocal)
```

Quer o arquivo de mais alguém? 1 Rafa  2 Leo  3 Bia  4 Caio  5 Todos

---

## Nota: se a música fosse protegida

Com uma música protegida, o arquivo do vocal teria as seções marcadas, os acordes e o primeiro verso curto de cada seção, mais o link da letra. Para a letra inteira e a tradução completa, o agente perguntaria:

```
Quer a tradução e a pronúncia da letra inteira? Abra [link da letra no
Vagalume], copie a letra toda e cole aqui. Aí eu monto o arquivo do vocal
com a letra completa, os acordes no tom da banda e a tradução linha a linha.
Esse material é para uso privado no ensaio; não publique a letra.
```

## Conferindo a transposição

```
$ python3 testes/conferir_transposicao.py "G G7 C D" "E E7 A B"
OK: todos os acordes andaram igual; subiu 9 semitons (ou desceu 3).
```
