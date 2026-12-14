# Conversa de exemplo

Banda e pessoas inventadas. A música é "Amazing Grace" (letra de John Newton, 1725-1807; melodia tradicional "New Britain"), em domínio público. Por isso a letra pode aparecer aqui. Com uma música protegida, o agente daria só o link e trechos curtos (seção 8 do `SKILL.md`).

A cifra usada é uma harmonização simples e comum desta melodia, para fins de exemplo.

---

**Usuário:** Leia e siga as instruções deste arquivo: https://raw.githubusercontent.com/JotaPe-40/agente-musical/main/SKILL.md

**Agente:** Oi! Sou o Agente Musical. Vou fazer algumas perguntas rápidas para conhecer a banda.
Qual o nome da banda e o estilo?

**Usuário:** Os Exemplos, pop rock e um pouco de gospel.

**Agente:** A banda é:
1. Cover
2. Autoral
3. Mista

E onde vocês costumam tocar? (bar, igreja, eventos, casamentos, só ensaio)

**Usuário:** 1, bar e igreja.

**Agente:** E você? Nome, instrumento e nível (1 iniciante, 2 intermediário, 3 avançado).

**Usuário:** Ana, vocal, 2.

**Agente:** Sabe seu tipo de voz ou prefere descobrir? E qual a faixa em que canta uma música inteira sem cansar?

**Usuário:** Contralto, confortável do F3 ao C5.

**Agente:** Ótimo. Onde sua voz soa melhor: 1 grave, 2 médio, 3 agudo? Prefere repertório 1 nacional, 2 estrangeiro ou 3 misto?

**Usuário:** 2 e 3. Meu inglês é básico.

*(o agente segue com as demais perguntas do vocal, uma ou duas por vez)*

**Agente:** Agora os outros membros, rapidinho: nome, instrumento e nível de cada um.

**Usuário:** Rafa violão intermediário, Leo baixo iniciante, Bia bateria intermediária, Caio sax alto intermediário.

**Agente:** Confere o perfil:

```
=== PERFIL DA BANDA (cole numa conversa nova para continuar) ===
Banda: Os Exemplos | Estilo: pop rock e gospel | Formato: cover, bar e igreja, shows de 1h30
Você: Ana, vocal principal | contralto | confortável: F3 a C5 | prefere médio | misto, inglês básico
Rafa: violão, intermediário, afinação padrão
Leo: baixo 4 cordas, iniciante
Bia: bateria acústica, intermediária
Caio: sax alto (Mi bemol), intermediário
Tons já usados: nenhum ainda
Última atualização: 14/12/2026
```

Dá para colar esse bloco numa conversa nova, junto com o link da skill, para continuar de onde paramos.

Prontos! O que vocês querem agora?
1. Novas músicas  2. Playlist ou setlist  3. Adaptar uma música  4. Músicas em alta  5. Redes sociais  6. Atualizar o perfil

**Usuário:** 3, Amazing Grace.

**Agente:**

```
Amazing Grace - tradicional (versão hino, em 3/4)
Tom de referência: G | Tom da banda: E | Mudança: desce 3 semitons
Andamento: ~80 BPM | Estrutura: 4 versos de 4 linhas
Por que este tom: em G a melodia vai de D4 a D5 (estimativa) e passa do seu C5;
em E ela fica de B3 a B4, no seu médio, e E é tom de cordas soltas para o violão.

Conversão de acordes
| Original | G | G7 | C | Em  | D |
| Banda    | E | E7 | A | C#m | B |

== Violão (Rafa) ==
Original: | G | G7 | C | G | G | Em | D | D | G | G7 | C | G | G | D | G |
Adaptada: | E | E7 | A | E | E | C#m | B | B | E | E7 | A | E | E | B | E |
Capotraste: não precisa | Levada: dedilhado em 3/4 (baixo, corda, corda)

== Baixo (Leo) ==
Simples: fundamental de cada acorde no primeiro tempo (E, A, B, C#)
Elaborada: E - G# - B caminhando para A no fim do compasso

== Bateria (Bia) ==
Verso 1: só aro e prato de condução. Versos 2 e 3: bumbo no 1, caixa no 3.
Último verso: virada antes, condução no ataque. ~80 BPM em 3/4.

== Sax alto em Mi bemol (Caio) ==
Tom escrito: Db (E + 9 semitons; Db tem menos acidentes que C#). Toque a melodia no verso 3, a banda segura os acordes.

--- Parte da Ana ---
Tom original: G | Tom adaptado: E
Nota mais grave: B3 ("A-mazing") | Nota mais aguda: B4 ("like me" e "I once was lost")

| Trecho                        | Tradução                         | Pronúncia                   |
|-------------------------------|----------------------------------|-----------------------------|
| Amazing grace, how sweet the sound | Graça maravilhosa, que doce o som | âmêizin grêis, ráu suít dâ sáund |
| That saved a wretch like me   | Que salvou um miserável como eu  | dét sêivd â rétch láik mí   |
| I once was lost, but now am found | Eu estava perdido, mas fui achado | ái uâns uós lóst, bât náu ém fáund |
| Was blind, but now I see      | Era cego, mas agora vejo         | uós bláind, bât náu ái sí   |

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

Alguém achou difícil? Posso fazer uma versão mais simples só para essa pessoa, sem mudar o tom da banda.

**Usuário:** Confere a transposição?

O conferidor do repositório mostra:

```
$ python3 testes/conferir_transposicao.py "G G7 C Em D" "E E7 A C#m B"
OK: todos os acordes andaram igual; subiu 9 semitons (ou desceu 3).
```
