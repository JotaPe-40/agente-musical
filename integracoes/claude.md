# Agente Musical no Claude

## Pelo link (mais rápido)

Numa conversa nova, cole:

```
Leia e siga as instruções deste arquivo: https://raw.githubusercontent.com/JotaPe-40/agente-musical/main/SKILL.md
```

## Como skill instalada

1. Baixe `agente-musical.zip` da última versão em [Releases](https://github.com/JotaPe-40/agente-musical/releases). Não descompacte.
2. No Claude, abra **Configurações > Capacidades**, confira se a execução de código está ligada e, em **Skills**, envie o ZIP.
3. Numa conversa, peça algo como "adapta Amazing Grace para a minha banda". O Claude usa a skill sozinho quando o pedido combina com ela.

Com a execução de código ligada, o Claude também pode usar `ferramentas/transpor.py`, que vem no ZIP, para transpor acordes e tablaturas sem errar a conta.

## Num Projeto do Claude

Crie um Projeto, cole o `SKILL.md` nas instruções do Projeto e envie os arquivos de `referencias/` como conhecimento. Toda conversa nova no Projeto já começa como Agente Musical.

## Claude Code

Copie a pasta para `~/.claude/skills/agente-musical/` (ou para `.claude/skills/` do seu projeto).
