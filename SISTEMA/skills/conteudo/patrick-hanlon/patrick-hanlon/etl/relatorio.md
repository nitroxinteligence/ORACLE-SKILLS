---
id: "patrick-hanlon-relatorio-etl"
type: "review"
status: "active"
area: "sistema"
created: "2026-11-11"
updated: "2026-11-11"
sensitivity: "internal"
sources:
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/b003-primal-branding-thinktopia.md|B003]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/b016-primal-branding-thinktopia-apresentacao-de-50-slides.md|B016]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/b017-primal-branding-for-creating-internal-brand-communities-thinktopia-apresentacao-de-38-slides.md|B017]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/b018-7-elements-form-the-social-code-of-brands.md|B018]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w001-build-a-belief-system.md|W001]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w003-brandings-7-best-tools.md|W003]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w004-7-ways-for-leaders-to-improve-their-brand.md|W004]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w005-defining-your-brand-vision.md|W005]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w007-primal-branding-as-structured-process-for-content-creation.md|W007]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w009-primal-branding-patrick-hanlon-tedxelpaso.md|W009]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w012-patrick-hanlon-on-primal-branding-beliefs-bands.md|W012]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w013-part-2-patrick-hanlon-on-brand-authenticity-narratives-beliefs.md|W013]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w014-part-3-primal-branding-music.md|W014]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w015-developing-a-belief-system-for-brands.md|W015]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w016-primal-branding-with-patrick-hanlon.md|W016]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w017-episode-23-primal-branding-secrets-insider-tips-from-author-patrick-hanlon.md|W017]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w018-cracking-the-code-creating-great-brands.md|W018]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w019-ecc119-primal-branding.md|W019]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w020-halo-in-conversation-with-patrick-hanlon-part-one.md|W020]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w021-the-code-of-a-brand-community.md|W021]]"
  - "[[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/fontes/w022-brand-enthusiasts-back-beliefs-not-products.md|W022]]"
confidence: "high"
review_after: null
---
# Relatório do ETL

## Processo

- EXTRAÇÃO pesquisou livros, PDFs, artigos, entrevistas e transcrições públicas. As capturas integrais ficaram em diretórios temporários.
- TRANSFORMAÇÃO produziu Q&As curtos com IDs, temas, nível de conhecimento, confiança, fontes e localizadores.
- CARGA gerou fichas compactas, notas temáticas e a consulta lexical local. As capturas brutas não foram copiadas ao vault.

## Contagens

- Registries de entrada: 39 linhas; 38 URLs canônicas após aliases.
- Q&As finais: 39 em 13 temas.
- Acesso por URL canônica: blocked: 2, full_text: 28, metadata_only: 6, partial: 2.
- Com texto capturado: 30 registros. Isso não significa texto de livro.
- Registros de livros: 4 full_text, 1 partial, 6 metadata_only e 1 blocked.
- Não foi localizado PDF oficial integral dos dois livros.

## Pesquisa

- Agent Reach Exa: 47 consultas; 244 entradas de resultados retornadas; 155 entradas solicitadas; 4 erros.
- Resultados retornados não equivalem a fontes únicas, fontes lidas ou trechos incorporados.
- Os logs completos de pesquisa ficam no diretório temporário de auditoria.

## Cobertura de livros

Primal Branding e The Social Code foram identificados, mas nenhum texto integral oficial foi encontrado. A página institucional, os decks, os catálogos e o artigo parcialmente extraído foram classificados por seu tipo real. Consulte [[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/etl/bibliografia|bibliografia]] e [[SISTEMA/skills/conteudo/patrick-hanlon/patrick-hanlon/etl/cobertura|limites de cobertura]].

## Integridade e orçamento

- Cada ficha registra dois hashes separados: hash do corpo Markdown da ficha e hash do artefato de captura. Os escopos estão nos campos hash_scope e capture_hash_scope.
- O hash do artefato de captura não autentica a página remota. Registros bloqueados podem conter somente resposta de bloqueio.
- A transformação limita a alocação de resposta a 170 palavras por fonte, com evidência breve de até 25 palavras e nota de até 5 palavras.
- Transformação finalizada em 2026-11-11 (America/Recife).

## Arquivos de auditoria temporários

Os registries e logs do ETL permanecem em /tmp/patrick-hanlon-etl-20261111. Eles não são dependências da consulta no vault.
