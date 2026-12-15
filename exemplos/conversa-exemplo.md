# Conversa de exemplo

Banda e pessoas inventadas. A música é "Amazing Grace" (letra de John Newton, publicada em 1779; melodia tradicional "New Britain"), em domínio público. Por isso a letra inteira pode aparecer aqui. Com uma música protegida, o agente pediria que o usuário colasse a letra (veja a nota no fim).

A cifra é uma harmonização simples e comum desta melodia, em 3/4, para fins de exemplo. Os arquivos seguem o formato do Cifra Club: acorde sobre a sílaba em que muda, tablatura em grade de cordas e bateria em grade.

O exemplo mostra:

1. A apresentação curta antes da primeira pergunta.
2. O perfil da banda uma vez; depois, só um aviso de uma linha quando algo muda.
3. A pergunta de quem é o arquivo e de qual versão.
4. O arquivo da voz com três letras (original, tradução literal e vocalização) e os arquivos de guitarra, violão simplificado, baixo e bateria.

---

**Usuário:** Leia e siga as instruções deste arquivo: https://raw.githubusercontent.com/JotaPe-40/agente-musical/main/SKILL.md

**Agente:** Oi! Sou o Agente Musical, um especialista que ajuda bandas: indico músicas, monto setlists, adapto cifras para o tom da banda com a parte de cada integrante e trago músicas em alta para tocar e postar.
Para começar, qual é o nome da banda e que estilo vocês tocam?

**Usuário:** Os Exemplos, pop rock e gospel, cover.

**Agente:** Onde vocês costumam tocar e quanto dura o show?

**Usuário:** Bar e igreja, 1h30.

**Agente:** E você? Nome e o que faz na banda.

**Usuário:** Beto, sou o roadie e estou começando no violão. Estou pesquisando pela vocalista, a Ana.

**Agente:** Beleza, Beto. Então as perguntas de voz são sobre a Ana. Você sabe o tipo de voz dela, ou a faixa em que ela canta sem cansar?

**Usuário:** Contralto. Ela canta confortável do F3 ao C5, prefere o médio.

**Agente:** Agora os outros, rapidinho: nome, instrumento e nível de cada um.

**Usuário:** Rafa guitarra intermediário, Leo baixo iniciante, Bia bateria intermediária, Caio sax alto intermediário.

**Agente:** Confere o perfil:

```
=== PERFIL DA BANDA (cole numa conversa nova para continuar) ===
Banda: Os Exemplos | Estilo: pop rock e gospel | Formato: cover, bar e igreja, shows de 1h30
Você: Beto, roadie, aprendendo violão | pesquisa para: Ana (vocal)
Voz principal: Ana | contralto | confortável: F3 a C5 | prefere médio
Rafa: guitarra, intermediário, afinação padrão
Leo: baixo 4 cordas, iniciante
Bia: bateria acústica, intermediária
Caio: sax alto (Mi bemol), intermediário
Tons já usados: nenhum ainda
Última atualização: 15/12/2026
```

Dá para colar esse bloco numa conversa nova, junto com a skill, para continuar de onde paramos.

O que vocês querem agora?
1. Novas músicas  2. Playlist ou setlist  3. Adaptar uma música  4. Músicas em alta  5. Redes sociais  6. Atualizar o perfil

**Usuário:** 3, Amazing Grace. A Ana não gosta de agudo no fim do show.

**Agente:** Anotei no perfil: a Ana prefere poupar agudos no fim do show.
Faço primeiro o arquivo de quem, e em qual versão?
De quem: 1 Ana (voz)  2 Rafa (guitarra)  3 Você (violão)  4 Leo (baixo)  5 Bia (bateria)  6 Caio (sax)
Versão: 1 Adaptada ao tom da banda  2 Original  3 Simplificada  4 Outra

**Usuário:** 1 e 1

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
Amazing Grace | Parte: voz (Ana) | Versão: adaptada
Tom da banda: E (referência G, -3 semitons) | BPM: ~80 | 3/4
Nota mais grave: B3, no "A" que abre o verso 1 (entra sozinha, antes do primeiro compasso)
Nota mais aguda: B4, em "like me" e "I once was lost"
Energia: Verso 1 só guitarra e voz; Verso 2 entra a banda; Verso 3 mais suave para poupar a voz

=== 1. LETRA ORIGINAL ===
[Verso 1]
 E                 A         E
Amazing grace, how sweet the sound
                         B
That saved a wretch like me
  E        E7        A      E
I once was lost, but now am found
               B     E
Was blind, but now I see

[Verso 2]
      E                    A        E
'Twas grace that taught my heart to fear
                     B
And grace my fears relieved
    E        E7       A      E
How precious did that grace appear
           B       E
The hour I first believed

[Verso 3]
        E             A         E
Through many dangers, toils and snares
               B
I have already come
     E          E7         A         E
'Tis grace hath brought me safe thus far
               B       E
And grace will lead me home
[Final]
E

=== 2. TRADUÇÃO LITERAL ===
[Verso 1]
Graça maravilhosa, que doce o som
Que salvou um miserável como eu
Eu estava perdido, mas agora sou encontrado
Estava cego, mas agora eu vejo

[Verso 2]
Foi graça que ensinou meu coração a temer
E graça meus medos aliviou
Quão preciosa aquela graça pareceu
A hora em que eu primeiro acreditei

[Verso 3]
Através de muitos perigos, trabalhos e armadilhas
Eu já vim
É graça que me trouxe seguro até aqui
E graça vai me levar para casa

=== 3. VOCALIZAÇÃO ===
[Verso 1]
 E                 A       E
améizin grêis, ráu suít dâ sáund
                       B
dét sêivd â rétch láik mí
   E        E7        A      E
ái uâns uós lóst, bât náu ém fáund
                B      E
uós bláind, bât náu ái sí

[Verso 2]
     E                 A         E
tuóz grêis dét tót mái rárt tchu fír
                     B
énd grêis mái fírz rilívd
    E       E7      A      E
ráu préchâs did dét grêis âpír
           B       E
dâ áuâr ái fârst bilívd

[Verso 3]
     E               A         E
thru méni dêindjârz, tóilz énd snérz
              B
ái hév ólrédi câm
    E          E7      A        E
tiz grêis héth brót mi sêif dâs fár
              B      E
énd grêis uíl líd mi rôum
[Final]
E

--- Créditos ---
Música: Amazing Grace
Composição: letra de John Newton (1779); melodia tradicional "New Britain"
Intérprete da versão usada: arranjo tradicional de hino
Letra: domínio público
Cifra de referência: harmonização tradicional simples
Tradução literal e vocalização: feitas para estudo
Adaptação: G para E, feita pelo Agente Musical para a banda Os Exemplos
Obra em domínio público.
```

Quer o arquivo completo de mais alguém?
1. Rafa (guitarra)  2. Você (violão, versão simplificada)  3. Leo (baixo)  4. Bia (bateria)  5. Caio (sax)  6. Todos

**Usuário:** 1, 2, 3 e 4

**Agente:**

```
Amazing Grace | Parte: guitarra (Rafa) | Versão: adaptada
Tom da banda: E | BPM: ~80 | 3/4 | Capotraste: não | Timbre: limpo, com um pouco de reverb
Dedilhado de cada compasso: baixo, G, B, e, B, G (uma nota por colcheia)

[Intro] (4 compassos, energia 2)
  E            E            A            E
E|-------0----|-------0----|-------0----|-------0----|
B|-----0---0--|-----0---0--|-----2---2--|-----0---0--|
G|---1-------1|---1-------1|---2-------2|---1-------1|
D|------------|------------|------------|------------|
A|------------|------------|-0----------|------------|
E|-0----------|-0----------|------------|-0----------|

[Verso 1]
 E                 A         E
Amazing grace, how sweet the sound
                         B
That saved a wretch like me
  E        E7        A      E
I once was lost, but now am found
               B     E
Was blind, but now I see

[Verso 2]
      E                    A        E
'Twas grace that taught my heart to fear
                     B
And grace my fears relieved
    E        E7       A      E
How precious did that grace appear
           B       E
The hour I first believed

[Verso 3]
        E             A         E
Through many dangers, toils and snares
               B
I have already come
     E          E7         A         E
'Tis grace hath brought me safe thus far
               B       E
And grace will lead me home
[Final] (2 compassos, deixa soar)
  E            E
E|-------0----|-------0----|
B|-----0---0--|-----0---0--|
G|---1-------1|---1-------1|
D|------------|------------|
A|------------|------------|
E|-0----------|-0----------|

Verso 1: dedilhado leve. Verso 2: o mesmo dedilhado, mais forte.
Verso 3: só o baixo do acorde e a corda B, para abrir espaço para a voz.

--- Créditos ---
Música: Amazing Grace
Composição: letra de John Newton (1779); melodia tradicional "New Britain"
Intérprete da versão usada: arranjo tradicional de hino
Letra: domínio público
Cifra de referência: harmonização tradicional simples
Tradução literal e vocalização: feitas para estudo
Adaptação: G para E, feita pelo Agente Musical para a banda Os Exemplos
Obra em domínio público.
```

```
Amazing Grace | Parte: violão (Beto) | Versão: simplificada
Tom da banda: E | BPM: ~80 | 3/4 | Capotraste: não
Batida: uma para baixo no tempo 1 de cada compasso; quando ficar fácil, baixo, cima, cima.
Acordes: E (022100)  A (x02220)  B7 (x21202)
Simplificada: B virou B7 (acorde aberto) e E7 virou E. O resto da banda segue com B e E7.

[Intro] (4 compassos)
E  E  A  E

[Verso 1]
 E                 A         E
Amazing grace, how sweet the sound
                         B7
That saved a wretch like me
  E        E         A      E
I once was lost, but now am found
               B7    E
Was blind, but now I see

[Verso 2]
      E                    A        E
'Twas grace that taught my heart to fear
                     B7
And grace my fears relieved
    E        E        A      E
How precious did that grace appear
           B7      E
The hour I first believed

[Verso 3]
        E             A         E
Through many dangers, toils and snares
               B7
I have already come
     E          E          A         E
'Tis grace hath brought me safe thus far
               B7      E
And grace will lead me home
[Final]
E

--- Créditos ---
Música: Amazing Grace
Composição: letra de John Newton (1779); melodia tradicional "New Britain"
Intérprete da versão usada: arranjo tradicional de hino
Letra: domínio público
Cifra de referência: harmonização tradicional simples
Tradução literal e vocalização: feitas para estudo
Adaptação: G para E, feita pelo Agente Musical para a banda Os Exemplos
Obra em domínio público.
```

```
Amazing Grace | Parte: baixo (Leo) | Versão: adaptada, para iniciante
Tom da banda: E | BPM: ~80 | 3/4
Uma nota por compasso, no tempo 1, deixando soar os três tempos.
Verso 1: o baixo não toca (só guitarra e voz). Entra no Verso 2.

[Intro] (4 compassos): não toca

[Verso 1] (16 compassos): não toca

[Verso 2] (16 compassos)
  E      E      A      E      E      E      B      B
G|------|------|------|------|------|------|------|------|
D|------|------|------|------|------|------|------|------|
A|------|------|-0----|------|------|------|-2----|-2----|
E|-0----|-0----|------|-0----|-0----|-0----|------|------|
  E      E7     A      E      E      B      E      E
G|------|------|------|------|------|------|------|------|
D|------|------|------|------|------|------|------|------|
A|------|------|-0----|------|------|-2----|------|------|
E|-0----|-0----|------|-0----|-0----|------|-0----|-0----|

[Verso 3] (16 compassos, mais leve)
  E      E      A      E      E      E      B      B
G|------|------|------|------|------|------|------|------|
D|------|------|------|------|------|------|------|------|
A|------|------|-0----|------|------|------|-2----|-2----|
E|-0----|-0----|------|-0----|-0----|-0----|------|------|
  E      E7     A      E      E      B      E      E
G|------|------|------|------|------|------|------|------|
D|------|------|------|------|------|------|------|------|
A|------|------|-0----|------|------|-2----|------|------|
E|-0----|-0----|------|-0----|-0----|------|-0----|-0----|

[Final] (2 compassos)
  E      E
G|------|------|
D|------|------|
A|------|------|
E|-0----|------|

--- Créditos ---
Música: Amazing Grace
Composição: letra de John Newton (1779); melodia tradicional "New Britain"
Intérprete da versão usada: arranjo tradicional de hino
Letra: domínio público
Cifra de referência: harmonização tradicional simples
Tradução literal e vocalização: feitas para estudo
Adaptação: G para E, feita pelo Agente Musical para a banda Os Exemplos
Obra em domínio público.
```

```
Amazing Grace | Parte: bateria (Bia) | Versão: adaptada
BPM: ~80 | Compasso: 3/4 | Grade: uma coluna por colcheia
x prato ou chimbal, o toque, O acento, - nada

[Intro] (4 compassos): não toca

[Verso 1] (16 compassos): não toca. No compasso 16, a virada:
   |1+2+3+|
SN |------|
T1 |--o-o-|
FT |----o-|
BD |o-----|

[Verso 2] (16 compassos, energia 6, valsa)
   |1+2+3+|
CR |x-----|   (só no compasso 1)
HH |x-x-x-|
SN |--o-o-|
BD |o-----|

[Verso 3] (16 compassos, energia 4, só chimbal e bumbo)
   |1+2+3+|
HH |x-x-x-|
BD |o-----|

[Final] (2 compassos)
   |1+2+3+|1+2+3+|
CR |x-----|------|
BD |o-----|------|

--- Créditos ---
Música: Amazing Grace
Composição: letra de John Newton (1779); melodia tradicional "New Britain"
Intérprete da versão usada: arranjo tradicional de hino
Letra: domínio público
Cifra de referência: harmonização tradicional simples
Tradução literal e vocalização: feitas para estudo
Adaptação: G para E, feita pelo Agente Musical para a banda Os Exemplos
Obra em domínio público.
```

Quer o arquivo de mais alguém? 1 Caio (sax)  2 Todos no tom original (G)

---

## Nota: se a música fosse protegida

Com uma música protegida, o arquivo da voz teria as seções marcadas, os acordes e o primeiro verso curto de cada seção, mais o link da letra. Para as três letras completas, o agente pediria:

```
Quer as três letras completas (original, tradução literal e vocalização)?
Abra [link da letra no Vagalume], copie a letra toda e cole aqui. Aí eu
monto o arquivo da voz inteiro, com os acordes no tom da banda.
Esse material é para uso privado no ensaio; não publique a letra.
```

## Conferindo a transposição

```
$ python3 ferramentas/transpor.py acordes "G G7 C D" -3
E E7 A B
$ python3 testes/conferir_transposicao.py "G G7 C D" "E E7 A B"
OK: todos os acordes andaram igual; subiu 9 semitons (ou desceu 3).
```
