# Histórico de versões

O número da versão fica no topo do `SKILL.md` e do `SKILL-curto.md`. Se você colou uma versão antiga numa conversa ou num GPT, compare o número com o daqui.

Formato: `MAIOR.MENOR.CORREÇÃO`. MAIOR muda o jeito de usar; MENOR traz serviço ou formato novo; CORREÇÃO ajusta texto e regras.

## Próxima versão

- O Gem saiu do passo a passo, porque os Gems não estão disponíveis em todas as contas do Gemini. No Gemini, cole o link ou o texto.
- O GPT personalizado virou um pedido à comunidade (issue #12), porque criar um GPT pede plano pago do ChatGPT.
- Página: os créditos que ficam fora dos blocos de cifra agora vão junto para a folha, e a folha anota quando o tom foi mudado na página.

## 1.2.0 (15/12/2026)

- **Apresentação:** o agente se apresenta em duas ou três linhas antes da primeira pergunta.
- **Regras de ouro** no topo e **conferência** no fim, que o agente percorre antes de entregar qualquer arquivo. Uma delas: se não tem a letra inteira, diz o que falta e pede que colem.
- **Formato como no Cifra Club:** acorde sobre a sílaba em que muda, tablatura em grade de cordas (guitarra, violão e baixo) e bateria em grade (HH, SN, BD).
- **Versões da cifra:** adaptada ao tom da banda, original, simplificada, tom sugerido para a voz ou outra.
- **Voz com três letras:** original, tradução literal e vocalização, linha a linha.
- **Ferramenta de transposição** `ferramentas/transpor.py`: transpõe cifras inteiras, tablaturas e partes de sopro, e calcula o capotraste.
- **Página para imprimir:** https://jotape-40.github.io/agente-musical/ arruma a resposta do agente, muda o tom e imprime ou salva em PDF.
- **Versão curta** `SKILL-curto.md` para modelos pequenos e para as instruções de GPTs e Gems.
- **Pacote pronto** em Releases (ZIP para o Claude) e passo a passo para GPT personalizado e Gem em `integracoes/`.
- Exemplo de Amazing Grace refeito no formato novo.

## 1.1.0 (15/12/2026)

- O perfil da banda aparece uma vez; depois, só um aviso de uma linha.
- A adaptação pergunta de quem é o arquivo, gera a música inteira e oferece os arquivos dos outros.
- Para tradução e pronúncia da letra inteira, o agente pede que o usuário cole a letra.
- Ideias gerais de arranjo, teoria e voz (com crédito ao SkillDB no README).

## 1.0.0 (14/12/2026)

- Primeira versão: entrevista, perfil, menu com seis serviços, regras de direitos autorais e créditos, referências, exemplo, conferidor de transposição e issues para a comunidade.
