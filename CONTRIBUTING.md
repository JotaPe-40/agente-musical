# Como contribuir

Obrigado por querer melhorar o Agente Musical! Contribuições em português são o padrão; inglês e espanhol também são bem-vindos.

## Jeitos de ajudar

- **Testar a skill** num agente (Claude, ChatGPT, Gemini, modelos locais) seguindo `testes/roteiros.md` e contar o resultado numa issue.
- **Sugerir ou ligar uma fonte aberta de cifras ou letras** (domínio público, licença livre). Use o modelo de issue "Nova fonte de cifras ou letras".
- **Detalhar instrumentos** em `referencias/perguntas-por-funcao.md` e nas partes da adaptação.
- **Traduzir** a skill.
- **Melhorar a ferramenta** `ferramentas/transpor.py` e a página em `docs/` (as duas têm a mesma lógica e os testes conferem isso).

## Regras do repositório

1. **Nada de letras protegidas completas.** Exemplos só com obras em domínio público (todos os autores mortos há mais de 70 anos) ou músicas inventadas.
2. **Fontes só com termos que permitem o uso.** Ao sugerir uma fonte, inclua o link dos termos de uso e diga o que eles permitem. Nada de raspagem, robôs ou chaves de API dentro do repositório.
3. **O `SKILL.md` precisa continuar autossuficiente** e curto o bastante para colar numa conversa grátis (até 25 mil caracteres; o `SKILL-curto.md`, até 7.500). Detalhes longos vão em `referencias/`. Mudou uma regra do `SKILL.md`? Veja se ela também precisa ir para o `SKILL-curto.md`.
4. **Linguagem simples.** A skill é lida por agentes e por músicos que não são técnicos.
5. **Versão e histórico:** ao mudar o comportamento da skill, suba o número da versão no topo do `SKILL.md` e do `SKILL-curto.md` e escreva o que mudou no `CHANGELOG.md`. Quem cuida do repositório cria a tag (`v1.3.0`, por exemplo) e a Release sai sozinha com o ZIP.
6. **Rode os testes** antes do pull request:

   ```
   python3 -m unittest discover -s testes
   ```

## Pull requests

1. Faça um fork e crie um branch com nome curto (`fonte-musica-brasilis`, `instrumento-cavaquinho`).
2. Explique no PR o que muda para quem usa a skill.
3. Se mudou o comportamento do agente, cole um trecho de conversa de teste.

## Conduta

Seja gentil e paciente. Muita gente aqui é músico antes de ser programador.
