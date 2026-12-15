# Agente Musical como GPT personalizado (ChatGPT)

Um GPT personalizado abre a skill com um clique, sem colar link nem texto. Quem cria precisa de um plano pago do ChatGPT; quem só usa o GPT compartilhado pode estar no plano grátis (as regras do ChatGPT mudam, então confira na hora).

Ainda não existe um GPT oficial: quem cuida do repositório não tem plano pago. Se você tem, crie seguindo os passos abaixo e mande o link na [issue #12](https://github.com/JotaPe-40/agente-musical/issues/12).

Sem GPT, a skill funciona do mesmo jeito: cole o link ou o texto do `SKILL.md` na conversa, como explica o [README](../README.md).

## Passo a passo

1. Baixe o ZIP da última versão em [Releases](https://github.com/JotaPe-40/agente-musical/releases) e descompacte. Ou baixe os arquivos direto do repositório.
2. No ChatGPT, abra **Explorar GPTs** e clique em **Criar**. Vá na aba **Configurar**.
3. Preencha:
   - **Nome:** Agente Musical
   - **Descrição:** Especialista para bandas: adapta cifras ao tom da banda, monta setlist e indica músicas.
   - **Instruções:** cole o conteúdo inteiro de `SKILL-curto.md`. O campo de instruções tem limite de cerca de 8 mil caracteres, e a versão curta cabe nele. Acrescente no fim a linha: `Consulte o arquivo SKILL.md do conhecimento para os detalhes de cada serviço.`
   - **Iniciadores de conversa:** "Quero adaptar uma música para a minha banda", "Monta uma setlist de 1 hora", "Que músicas estão em alta para a gente tocar?"
   - **Conhecimento:** envie `SKILL.md`, os cinco arquivos de `referencias/` e `ferramentas/transpor.py`.
   - **Recursos:** ligue a pesquisa na web (para ler cifras e rankings) e o interpretador de código (para usar o `transpor.py`).
4. Clique em **Criar** e escolha quem pode usar: só você, quem tiver o link, ou a loja de GPTs.
5. Mande o link do GPT na [issue #12](https://github.com/JotaPe-40/agente-musical/issues/12), para entrar no README.

## Ao lançar uma versão nova

Abra o GPT em **Editar**, troque o texto das instruções pelo `SKILL-curto.md` novo e envie de novo os arquivos de conhecimento. O número da versão fica na segunda linha do `SKILL-curto.md`.
