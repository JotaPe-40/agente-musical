# Como contribuir

Obrigado por querer melhorar o Agente Musical! Contribuições em português são o padrão; inglês e espanhol também são bem-vindos.

## Jeitos de ajudar

- **Testar a skill** num agente (Claude, ChatGPT, Gemini, modelos locais) seguindo `testes/roteiros.md` e contar o resultado numa issue.
- **Sugerir ou ligar uma fonte aberta de cifras ou letras** (domínio público, licença livre). Use o modelo de issue "Nova fonte de cifras ou letras".
- **Detalhar instrumentos** em `referencias/perguntas-por-funcao.md` e nas partes da adaptação.
- **Traduzir** a skill.
- **Melhorar o conferidor** `testes/conferir_transposicao.py`.

## Regras do repositório

1. **Nada de letras protegidas completas.** Exemplos só com obras em domínio público (todos os autores mortos há mais de 70 anos) ou músicas inventadas.
2. **Fontes só com termos que permitem o uso.** Ao sugerir uma fonte, inclua o link dos termos de uso e diga o que eles permitem. Nada de raspagem, robôs ou chaves de API dentro do repositório.
3. **O `SKILL.md` precisa continuar autossuficiente** e curto o bastante para colar numa conversa grátis (meta: até cerca de 25 mil caracteres). Detalhes longos vão em `referencias/`.
4. **Linguagem simples.** A skill é lida por agentes e por músicos que não são técnicos.
5. **Rode os testes** antes do pull request:

   ```
   python3 -m unittest discover -s testes
   ```

## Pull requests

1. Faça um fork e crie um branch com nome curto (`fonte-musica-brasilis`, `instrumento-cavaquinho`).
2. Explique no PR o que muda para quem usa a skill.
3. Se mudou o comportamento do agente, cole um trecho de conversa de teste.

## Conduta

Seja gentil e paciente. Muita gente aqui é músico antes de ser programador.
