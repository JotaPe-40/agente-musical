# Agente Musical

Uma habilidade (skill) aberta que transforma qualquer agente de IA num **especialista musical para bandas**. Funciona no Claude, no ChatGPT, no Gemini e em modelos locais grátis.

O agente entrevista a banda (nome, estilo, integrantes, voz e instrumento de cada um), monta um perfil e oferece:

1. **Novas músicas** que combinam com a banda e com a voz principal.
2. **Playlist ou setlist** organizada por energia, tom e afinação.
3. **Adaptação de música:** lê a cifra (Cifra Club, Vagalume), escolhe um tom único para a banda a partir da voz principal e gera o **arquivo completo** da música para quem pediu, seção por seção, no tom da banda. Depois oferece os arquivos dos outros integrantes. O vocalista recebe tradução e guia de pronúncia (da letra inteira, se você colar a letra na conversa).
4. **Músicas em alta** para tocar e para postar, com fonte e data.
5. **Análise das redes sociais** públicas da banda, quando pedido.

Feito para **estudo e cover**. Todo documento final traz créditos da fonte e dos compositores, e letras protegidas aparecem só em trechos curtos (veja [Direitos autorais](#direitos-autorais)).

## Como usar

### Jeito rápido (agentes que abrem links)

Numa conversa nova, cole:

```
Leia e siga as instruções deste arquivo: https://raw.githubusercontent.com/JotaPe-40/agente-musical/main/SKILL.md
```

### Plano B: colar o texto (funciona em qualquer agente)

1. Abra o [SKILL.md](SKILL.md) aqui no GitHub.
2. Clique em **Raw** (ou no ícone de copiar arquivo, no canto superior direito).
3. Selecione tudo (Ctrl+A) e copie (Ctrl+C). No celular: "Selecionar tudo" e "Copiar".
4. Cole na conversa e envie.

### Por agente

| Agente | Como carregar | Observação |
|---|---|---|
| **Claude** (claude.ai) | Cole o link acima. Ou baixe a pasta como ZIP e envie em Configurações > Skills (com execução de código ligada) | O upload de skills vale para todos os planos |
| **Claude Code, Codex, Cursor, Copilot** | Copie a pasta para o diretório de skills da ferramenta (formato aberto Agent Skills, `SKILL.md`) | Ex.: `~/.claude/skills/agente-musical/` no Claude Code |
| **ChatGPT** | Cole o link e peça para ele abrir. Se recusar, use o plano B | No plano grátis a navegação varia |
| **Gemini** | Use o plano B, ou crie um Gem com o texto do `SKILL.md` | O app pode não abrir links do GitHub colados no texto |
| **Modelos locais** (Ollama, LM Studio) | Plano B: cole o texto | Sem internet, cole também a cifra da música |

Ainda não testamos todos os agentes. Se você testar, conte numa issue (modelo "Teste em um agente").

### Continuar numa conversa nova

Ao fim da entrevista o agente mostra um bloco **PERFIL DA BANDA**. Guarde-o. Numa conversa nova, cole o link da skill e depois o bloco: o agente pula a entrevista.

## O que tem aqui

```
agente-musical/
├── SKILL.md                      a skill, autossuficiente (cole só ela se quiser)
├── referencias/
│   ├── perguntas-por-funcao.md   entrevista completa por instrumento
│   ├── tom-e-transposicao.md     tabela de semitons, capotraste, sopros, tipos de voz
│   ├── fontes.md                 sites de cifras e letras e o que cada um permite
│   ├── modelos-de-saida.md       formato de cada serviço e bloco de créditos
│   └── redes-sociais.md          o que analisar nas redes
├── exemplos/
│   └── conversa-exemplo.md       sessão completa com uma música em domínio público
└── testes/
    ├── roteiros.md               personas e lista do que conferir
    ├── conferir_transposicao.py  confere se todos os acordes andaram o mesmo intervalo
    └── test_conferir_transposicao.py
```

### Conferir uma transposição

```
python3 testes/conferir_transposicao.py "G C D Em" "E A B C#m"
OK: todos os acordes andaram igual; subiu 9 semitons (ou desceu 3).
```

Só usa Python 3, sem instalar nada. Testes: `python3 -m unittest discover -s testes`.

## Escolhas desta versão

Decisões provisórias, abertas para discussão em issues:

- **Nome:** Agente Musical (skill `agente-musical`).
- **Licença:** MIT.
- **Notação da voz:** letra com número de oitava e o nome em português na primeira vez, como "Lá3 (A3)". Dó central = C4.
- **Idioma:** instruções em português; o agente responde no idioma do usuário. Traduções da skill são bem-vindas.
- **Partitura:** só cifra, tablatura simples e descrição em texto. Sem arquivos de notação por enquanto.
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
