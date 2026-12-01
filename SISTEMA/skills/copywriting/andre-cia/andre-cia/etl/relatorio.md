---
id: andre-cia-relatorio-etl
type: review
status: active
area: sistema
created: 2026-10-27
updated: 2026-10-27
sensitivity: internal
sources: []
confidence: high
review_after: null
---
# Relatório do ETL de André Cia

Escopo autorizado: fontes públicas do André Cia da CopyU, com foco em copywriting e instalação no Obsidian em `SISTEMA/skills/copywriting/andre-cia/andre-cia`. O destino e a identidade foram confirmados pelo usuário.

## Resultado do tratamento

- 180 candidatos YouTube únicos; 83 selecionados, dos quais 16 são podcasts ou palestras.
- 82 legendas públicas recuperadas, cerca de 22,06 horas nominais e 225.047 palavras no intermediário textual.
- 82 fichas de curadoria: 76 leituras textuais integrais e seis por recortes contextuais declarados.
- 163 perguntas e respostas, com evidências e localizadores por tempo.
- 12 registros complementares web, Instagram e bibliográficos; total de 95 registros no inventário.
- Zero posts Instagram, zero livros completos e zero PDFs integrais obtidos.

As quantidades de horas e palavras descrevem a extração textual. Não são prova de vídeos assistidos ou de revisão integral de seu conteúdo audiovisual. A situação por fonte consta no [[SISTEMA/skills/copywriting/andre-cia/andre-cia/pesquisas/inventario|inventário]].

## Arquitetura

`scripts/etl/extract.py` coleta as legendas públicas pelo backend do Agent Reach. `scripts/etl/transform.py` transforma a curadoria contextual fornecida em notas; não cria respostas a partir de metadados. `scripts/etl/validate.py` confere as invariantes do lote e `scripts/etl/load.py` realiza carga inicial sem sobrescrever destino existente.

`scripts/consultar.py` recupera notas de todas as camadas e pode ampliar a consulta ao vault inteiro, marcando resultados externos para conferência. O índice SQLite é derivado e reconstruível. `scripts/conferir-trecho.py` retorna uma passagem limitada da legenda pública para consultar a origem.

Brutos têm hashes, metadados sanitizados e excertos curtos. As transcrições integrais de trabalho ficam fora do pacote distribuído. Fontes e derivados permanecem separados. Os JSONs de curadoria e o manifesto do corpus permitem reconstruir as notas.

## Validação e carga

Os resultados efetivos ficam em `etl/validacao.json`, `etl/teste-consulta.json`, `etl/avaliacao-comportamental.json` quando disponível e `etl/recibo-carga.json`. A existência deste relatório, sozinha, não confirma que a carga ou os testes passaram. O recibo registra o destino e hashes dos arquivos da carga.

O verificador deve confirmar referências de todos os Q&As, ausência de perguntas duplicadas, quantidade entre 50 e 200, intervalos válidos, vínculos internos e integridade dos brutos. A busca deve retornar conhecimento de Q&A e evidências, e a conferência de um trecho deve produzir conteúdo real. O teste comportamental é uma aplicação de escopo local, sem publicação.

## Pendências de cobertura

Instagram permaneceu bloqueado por HTTP 429. O vídeo `kKP0g9v7kIE` não forneceu legenda na coleta; o fallback de transcrição do Agent Reach encontrou ausência de provedor configurado. Livros foram localizados, sem leitura integral. Essas frentes continuam pendentes para uma ampliação futura, sem invalidar o conteúdo efetivamente processado.

Detalhes: [[SISTEMA/skills/copywriting/andre-cia/andre-cia/pesquisas/limites|limites]], [[SISTEMA/skills/copywriting/andre-cia/andre-cia/pesquisas/registro-de-pesquisa|pesquisa]] e [[SISTEMA/skills/copywriting/andre-cia/andre-cia/etl/workflow|workflow]].

## Encerramento da carga em 28/10/2026

O caminho canônico foi conferido após promoção da cópia temporária preservada. A skill local foi vinculada a essa pasta e passou na validação de estrutura. Pelo caminho instalado, a consulta normal retornou seis notas, incluindo Q&A e fichas, e a consulta de brutos retornou quatro evidências. O recibo de instalação e o teste de consulta registram esses caminhos. A aparição no menu da interface não foi inspecionada. A varredura ampliada das demais notas do vault permaneceu parcial; a consulta do acervo canônico foi concluída.
