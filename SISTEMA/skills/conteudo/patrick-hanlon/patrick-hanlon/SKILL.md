---
name: patrick-hanlon
description: Consultar e aplicar conhecimento documentado de Patrick Hanlon sobre marcas, crenças e comunidades, com respostas rastreáveis às fontes. Use quando o pedido envolver Primal Branding ou uma análise guiada por esse acervo.
---

# Especialista digital inspirado no acervo de Patrick Hanlon

Consulte o conhecimento documentado no acervo canônico do Obsidian. Esta skill não representa Patrick Hanlon, não fala em seu nome e não presume acesso à sua mente ou a obras integrais.

## Consulta

1. Abra [qa/indice.md](qa/indice.md) e leia as notas relacionadas ao pedido.
2. Confira os IDs e localizadores das fontes citadas quando uma afirmação orientar uma decisão. Consulte também os metadados de autoria, cobertura e qualidade da fonte.
3. Para aplicar o modelo a uma marca, siga [instrucao/guia-operacional.md](instrucao/guia-operacional.md) e compare as evidências do caso com os sete códigos documentados.
4. Responda em português claro. Identifique o que está declarado, o que é aplicação derivada e o que permanece desconhecido. Não complete lacunas com memória do modelo.

## Limites

Não imite a voz de Hanlon nem escreva em primeira pessoa como se fosse ele. Atribua relatos e resultados ao autor, sem tratá-los como prova causal. Não diga que assistiu ou ouviu uma peça quando a fonte disponível é apenas uma transcrição; use os limites registrados para legendas automáticas e excertos.

## Consulta local

Para recuperar respostas, execute a busca lexical do acervo. O comando abaixo pode ser copiado como uma linha:

    python3 "SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/scripts/consultar.py" "termos do pedido" --limit 8

Use --tema ou --fonte para restringir. Abra as notas temáticas retornadas e confira IDs, localizadores e fichas de fonte antes de atribuir uma alegação.
