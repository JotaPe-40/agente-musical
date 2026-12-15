# Agente Musical

Uma habilidade (skill) aberta que transforma qualquer agente de IA num **especialista musical para bandas**. Funciona no Claude, no ChatGPT, no Gemini e em modelos locais grátis.

O agente entrevista a banda (nome, estilo, integrantes, voz e instrumento de cada um), monta um perfil e oferece:

1. **Novas músicas** que combinam com a banda e com a voz principal.
2. **Playlist ou setlist** organizada por energia, tom e afinação.
3. **Adaptação de música:** lê a cifra (Cifra Club, Vagalume), escolhe um tom único para a banda a partir da voz principal e gera o **arquivo completo** da música para quem pediu, seção por seção, no tom da banda. Sai como no Cifra Club (acordes sobre a letra, tablatura e bateria em grade) e depois o agente oferece os arquivos dos outros integrantes. A voz recebe três letras: original, tradução literal e vocalização (da letra inteira, se você colar a letra na conversa).
4. **Músicas em alta** para tocar e para postar, com fonte e data.
5. **Análise das redes sociais** públicas da banda, quando pedido.

Feito para **estudo e cover**. Todo documento final traz créditos da fonte e dos compositores, e letras protegidas aparecem só em trechos curtos (veja [Direitos autorais](#direitos-autorais)).

## Como usar

Versão atual: **1.2.0** ([o que mudou](CHANGELOG.md)).

### Jeito rápido (agentes que abrem links)

Numa conversa nova, cole:

```
Leia e siga as instruções deste arquivo: https://raw.githubusercontent.com/JotaPe-40/agente-musical/main/SKILL.md
```

### Colar o texto (funciona em qualquer agente)

1. Abra o [SKILL.md](SKILL.md) aqui no GitHub.
2. Clique em **Raw** (ou no ícone de copiar arquivo, no canto superior direito).
3. Selecione tudo (Ctrl+A) e copie (Ctrl+C). No celular: "Selecionar tudo" e "Copiar".
4. Cole na conversa e envie.

Em modelos pequenos (Ollama, LM Studio) ou quando o chat limita o tamanho, cole o [SKILL-curto.md](SKILL-curto.md), uma versão de cerca de 5 mil caracteres com o essencial.

### Por agente

| Agente | Como carregar | Passo a passo |
|---|---|---|
| **Claude** | Cole o link, ou instale o `agente-musical.zip` da [última Release](https://github.com/JotaPe-40/agente-musical/releases/latest) como skill | [integracoes/claude.md](integracoes/claude.md) |
| **ChatGPT** | Cole o link ou o texto. Um GPT pronto está [em busca de alguém com plano pago](https://github.com/JotaPe-40/agente-musical/issues/12) | [integracoes/chatgpt.md](integracoes/chatgpt.md) |
| **Gemini** | Cole o link ou o texto | [integracoes/gemini.md](integracoes/gemini.md) |
| **Claude Code, Codex, Cursor, Copilot** | Copie a pasta para o diretório de skills da ferramenta (formato aberto Agent Skills) | Ex.: `~/.claude/skills/agente-musical/` |
| **Modelos locais** | Cole o `SKILL-curto.md`; sem internet, cole também a cifra da música | |

Ainda não testamos todos os agentes. Se você testar, conte numa issue (modelo "Teste em um agente").

### Continuar numa conversa nova

Ao fim da entrevista o agente mostra um bloco **PERFIL DA BANDA**. Guarde-o. Numa conversa nova, carregue a skill e cole o bloco: o agente pula a entrevista.

## Como a cifra sai

Como no Cifra Club, sempre a música inteira, seção por seção:

- **Acorde em cima da sílaba** em que ele muda, com a letra embaixo.
- **Tablatura em grade de cordas** para riffs, solos e dedilhados (guitarra e violão `E|B|G|D|A|E`, baixo `G|D|A|E`).
- **Bateria em grade** (HH chimbal, SN caixa, BD bumbo e outras peças), com a contagem em cima.
- **Voz com três letras:** a original com os acordes, a tradução literal e a vocalização (como se lê em português).

Você escolhe a versão: adaptada ao tom da banda, original, simplificada, tom sugerido para a voz ou outra. Veja o [exemplo completo](exemplos/conversa-exemplo.md) com Amazing Grace (domínio público).

## Imprimir ou salvar em PDF

Quando o agente não consegue criar arquivos (o Gemini, por exemplo), copie a resposta e cole na **[página do Agente Musical](https://jotape-40.github.io/agente-musical/)**. Ela arruma a cifra com os acordes destacados, muda o tom (acordes e tablaturas), e imprime ou salva em PDF. Nada é enviado: tudo acontece no seu navegador.

No Gemini também dá para usar **Compartilhar e exportar > Exportar para o Documentos Google** na resposta.

## Como a IA usa o repositório

- **Lendo o `SKILL.md` pelo link** (agentes que navegam) ou **colado na conversa** (qualquer agente). É o jeito principal.
- **Como skill instalada:** o ZIP da Release segue o formato Agent Skills (pasta com `SKILL.md`, `referencias/` e `ferramentas/`).
- **Como GPT personalizado:** as instruções ficam salvas e a banda abre com um clique. Criar um GPT pede plano pago do ChatGPT, então pedimos ajuda da comunidade [nesta issue](https://github.com/JotaPe-40/agente-musical/issues/12).
- **Rodando a ferramenta:** agentes que executam código (Claude com execução de código, interpretador do ChatGPT, Claude Code) podem usar `ferramentas/transpor.py` para transpor sem errar a conta.

A IA não grava nada no GitHub sozinha. Para guardar uma cifra, use a página acima ou copie a resposta.

## Ferramenta de transposição

Só precisa de Python 3, sem instalar nada:

```
python3 ferramentas/transpor.py -3 cifra.txt                 # desce 3 semitons (acordes e tablaturas)
python3 ferramentas/transpor.py --de G --para E cifra.txt    # do tom G para E
python3 ferramentas/transpor.py --de C --instrumento sax-alto cifra.txt
python3 ferramentas/transpor.py acordes "G C D Em" -3        # E A B C#m
python3 ferramentas/transpor.py capo --tom B --desenho A     # capotraste na casa 2
```

A página usa a mesma lógica (`docs/transpor.js`), e os testes conferem que as duas dão o mesmo resultado.

## O que tem aqui

```
agente-musical/
├── SKILL.md                      a skill, autossuficiente
├── SKILL-curto.md                versão curta para modelos pequenos e GPTs
├── CHANGELOG.md                  o que mudou em cada versão
├── referencias/
│   ├── perguntas-por-funcao.md   entrevista completa por instrumento
│   ├── tom-e-transposicao.md     tabela de semitons, capotraste, sopros, tipos de voz
│   ├── fontes.md                 sites de cifras e letras e o que cada um permite
│   ├── modelos-de-saida.md       formato de cada serviço, grades e bloco de créditos
│   └── redes-sociais.md          o que analisar nas redes
├── ferramentas/
│   └── transpor.py               transpõe cifras, tablaturas e sopros; calcula o capotraste
├── docs/                         a página para imprimir (GitHub Pages)
├── integracoes/                  passo a passo para Claude, ChatGPT e Gemini
├── exemplos/
│   └── conversa-exemplo.md       sessão completa com uma música em domínio público
└── testes/
    ├── roteiros.md               personas e lista do que conferir
    ├── conferir_transposicao.py  confere se todos os acordes andaram o mesmo intervalo
    └── test_*.py                 testes (rodam no GitHub a cada envio)
```

Testes: `python3 -m unittest discover -s testes`.

## Escolhas desta versão

Decisões provisórias, abertas para discussão em issues:

- **Nome:** Agente Musical (skill `agente-musical`).
- **Licença:** MIT.
- **Notação da voz:** letra com número de oitava e o nome em português na primeira vez, como "Lá3 (A3)". Dó central = C4.
- **Idioma:** instruções em português; o agente responde no idioma do usuário. Traduções da skill são bem-vindas.
- **Partitura:** cifra, tablatura e grade de bateria em texto. Sem arquivos de notação por enquanto.
- **Músicas em alta:** rankings públicos que abram sem login, sempre com fonte e data.
- **Público:** todos (bar, igreja, eventos, casamentos). A entrevista pergunta onde a banda toca.

## Direitos autorais

Isto é uma leitura geral da Lei 9.610/98 e dos termos dos sites, não parecer jurídico.

- **Cifra:** acordes completos por seção, já transpostos, com link e créditos.
- **Letra protegida:** só link e trechos curtos para estudo (tradução e pronúncia). Nunca a letra inteira.
- **Letra inteira:** só em domínio público ou quando o próprio usuário cola a letra para o ensaio dele (uso privado).
- **Créditos obrigatórios** em todo documento final: site, link, data, compositores e intérprete.
- **Sem robôs:** o agente abre só a página da música pedida. Se o site barrar ou pedir login, ele dá o link e pede que você cole o texto.
- **Show em público** paga direitos ao ECAD (quem paga é o local ou o organizador). A skill gera a lista de repertório com compositores.

Este repositório não guarda letras protegidas. Os exemplos usam obras em domínio público ou inventadas.

## Inspirações

Algumas ideias gerais de arranjo (mapa de energia por seção, função de cada instrumento, transições), de teoria (grau dos acordes, mudança de tom no meio da música) e de voz (harmonia em terças, aquecimento, cansaço vocal) vieram da leitura das skills [Arrangement](https://skilldb.dev/skills/music-skills/arrangement), [Music Theory](https://skilldb.dev/skills/music-skills/music-theory) e [Vocal Production](https://skilldb.dev/skills/music-skills/vocal-production) do [SkillDB](https://skilldb.dev/skills/music-skills). O SkillDB não publica essas skills com licença aberta ("© 2026 SkillDB. All rights reserved."), então nenhum texto foi copiado: as ideias foram escritas com nossas palavras.

## Contribuir

Quer ligar uma fonte aberta de cifras, detalhar um instrumento, traduzir ou testar num agente? Veja [CONTRIBUTING.md](CONTRIBUTING.md) e as [issues abertas](https://github.com/JotaPe-40/agente-musical/issues).

## Licença

[MIT](LICENSE).
