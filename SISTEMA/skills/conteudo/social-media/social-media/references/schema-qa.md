---
id: social-media-references-schema-qa
type: playbook
status: active
area: marca
created: '2026-11-11'
updated: '2026-11-11'
sensitivity: internal
sources: []
confidence: medium
review_after: null
---
# Schema e política de Q&A

O arquivo canônico [qa-canonico.json](../qa/qa-canonico.json) é a fonte de verdade. Ele deve validar contra [schema-qa.json](./schema-qa.json); os módulos Markdown em `qa/` são renderizados por tema para navegação e uso humano. Use perguntas reais e decisões; não preencha cotas nem repita uma recomendação em vários temas.

## Campos por Q&A

- `id`: identificador estável, curto, em minúsculas e sem espaços. Exemplo de forma: `conteudo-recorte-01`.
- `tema`: assunto específico da pergunta.
- `pergunta`: consulta que o Q&A responde.
- `resposta_curta`: resposta concisa, sem acrescentar fatos que as fontes não sustentam.
- `como_aplicar`: orientação operacional contextualizada. Omitir somente quando não agregar à resposta.
- `limite_condicao`: limite, condição, tradeoff ou exceção. Omitir somente quando não aplicável.
- `source_ids`: IDs existentes em `../../extract/sources.json`; fontes em status `metadata` não sustentam Q&A de conteúdo.
- `localizadores`: um objeto por fonte usada, com o ID correspondente e a página, capítulo, seção, timestamp ou outro localizador verificável.
- `tipo_atribuicao`: natureza principal da formulação, segundo a tabela abaixo.

| Valor | Uso |
|---|---|
| `afirmacao_atribuida` | Ideia expressa no material e atribuída ao especialista, redigida sem fingir citação literal. |
| `parafrase` | Restatement conciso de uma passagem identificável; manter fonte e localizador. |
| `sintese_operacional` | Interpretação ou combinação de evidências para orientar uma decisão prática. Identificar como síntese do sistema, não como conselho literal do autor. |
| `citacao_direta` | Texto literalmente citado. Usar com parcimônia, delimitadores claros e referência precisa. |

## Regras de evidência e densidade

- Cada `source_id` usado precisa existir em `sources.json`; cada afirmação atribuída precisa de um localizador que a sustente em `evidence.md` ou no arquivo de origem.
- Mantenha `source_ids` e `localizadores[*].source_id` consistentes. Não cite uma obra apenas porque ela aparece no mesmo pacote; ela precisa apoiar aquele Q&A.
- O manifesto e as evidências devem registrar a cobertura real: arquivo integral disponível, trecho, excerto ou outro estado. Não confunda disponibilidade do arquivo com leitura ou compreensão integral do livro.
- Prefira decisões, modelos mentais, tradeoffs e princípios. Registre uma ideia uma vez, no tema mais útil, salvo quando outra aplicação acrescentar uma diferença concreta.
- Respeite os limites de reprodução e atribuição aplicáveis. Quando a ferramenta de pesquisa estabelecer `wordlim`, some `resposta_curta`, `como_aplicar` e `limite_condicao` para cada fonte citada e permaneça abaixo do teto registrado, 200 palavras como padrão para páginas web. Use no máximo 25 palavras citadas literalmente por fonte. Para PDFs preservados, faça uma síntese breve por documento e nunca produza substituto extenso da obra.
- Não converta ideias históricas em regras atuais de plataforma. Valide fatos voláteis separadamente em documentação oficial recente.

## Formato de armazenamento

O JSON canônico concentra os Q&As e os módulos Markdown separam temas para navegação. O índice temático deve apontar apenas para módulos existentes. Não crie módulos vazios nem nomes de tema sem evidência útil.
