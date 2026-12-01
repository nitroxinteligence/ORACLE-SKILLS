---
id: andre-cia-registro-pesquisa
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
# Registro da pesquisa

## Pergunta de trabalho

Identificar, extrair e organizar conhecimento público de André Cia sobre copywriting para uso em páginas, VSLs, ofertas, criativos, anúncios e e-mails. O usuário confirmou @ciaandre, limitou as fontes a públicas e escolheu o departamento copywriting do Obsidian.

## Roteamento e consultas

O Agent Reach v1.5.0 foi usado conforme SKILL.md e referências de busca, vídeo, web e social. Antes da orientação expressa para usá-lo em todas as pesquisas houve buscas iniciais na web e no conector Exa. A coleta posterior usou as rotas documentadas de Agent Reach: Exa, Jina Reader, yt-dlp e OpenCLI. Não apresentar o roteador como a fonte do ensino; as fontes são os conteúdos de André e seus publicadores.

| Frente | Consulta ou procedimento | Resultado |
|---|---|---|
| Descoberta YouTube | ytsearch60: André Cia copywriting podcast | 60 resultados brutos |
| Nome exato | ytsearch70: André Cia entre aspas | 70 resultados brutos |
| Canal autoral CopyHacks | listagem pública do canal UCeHM_qtzASeU84lc7mf3Y6Q | 81 vídeos |
| Unificação | deduplicação por ID e exclusão editorial | 180 candidatos; 83 selecionados |
| Podcasts adicionais | busca Exa por participações e copywriting | confirmou fontes e republicações; nenhuma nova fonte adicionada por título apenas |
| Textos e livros | Exa e leitura Jina de páginas oficiais | 12 registros com acesso qualificado |
| Instagram | doctor e OpenCLI para ciaandre | 429, nenhum post recuperado |
| Legendas | yt-dlp, português original, sem baixar vídeos | 82 recuperadas |
| Vídeo restante | agent-reach transcribe | nenhum provedor configurado |

## Critérios

Incluídos: aulas autorais, entrevistas, palestras e demonstrações sobre copy. Prioridade para conversas completas e fontes publicadas pelo próprio autor, organizador ou entrevistador. O canal André Cia e o canal histórico CopyHacks foram distinguidos de homônimos. Resultados sobre inteligência americana, música, esportes e o jornalista de mesmo nome não entraram no ensino.

Foram excluídos cursos pirateados, reuploads não legitimados, descrições de download, falas de outros autores sem atribuição e cortes repetidos dos episódios já incluídos. O material localizado apenas como bibliografia permaneceu nessa categoria.

## Transformação e auditoria

O lote foi dividido em curadorias sem sobreposição de fontes. Os JSONs em `etl/curadoria/` registram perguntas, sínteses, intervalos e limites. A limpeza removeu eventos vazios e duplicações adjacentes nas legendas. Essa operação melhora a leitura, sem corrigir supostas falas pelo conhecimento do modelo.

Dados de conta, cookies e URLs assinadas de mídia não foram transferidos dos metadados completos para o acervo. Os hashes e os registros de cada tentativa permitem distinguir fonte encontrada, legenda extraída, conteúdo lido e conhecimento derivado.

O verificador do Agent Reach informou disponibilidade da v1.6.0. Nenhuma atualização foi feita durante a pesquisa. Atualizar o software não demonstra que o acesso ao Instagram será restabelecido.

Navegação: [[SISTEMA/skills/copywriting/andre-cia/andre-cia/pesquisas/inventario|inventário]] e [[SISTEMA/skills/copywriting/andre-cia/andre-cia/pesquisas/limites|cobertura real]].
