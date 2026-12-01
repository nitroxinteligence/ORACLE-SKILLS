---
id: "andre-cia-workflow"
type: "playbook"
status: "active"
area: "sistema"
created: "2026-10-27"
updated: "2026-10-27"
sensitivity: "internal"
sources: []
confidence: "medium"
review_after: null
---
# André Cia: workflow de conhecimento para copywriting

Escopo confirmado em 27/10/2026: André Cia da CopyU, Instagram @ciaandre; fontes públicas; acervo em `Obsidian Vault/OS/SISTEMA/skills/copywriting/andre-cia/andre-cia`.

## Resultado desejado

Uma biblioteca consultável para criar VSLs, páginas de vendas, ofertas, anúncios, criativos e e-mails. A skill recupera as fontes em cada uso. A biblioteca representa o material efetivamente acessado e suas sínteses; não representa toda a experiência ou o pensamento privado do especialista.

## Extração

1. Usar Agent Reach conforme sua documentação: Exa para descoberta, yt-dlp para YouTube, OpenCLI para Instagram e Jina Reader para páginas públicas.
2. Identificar o autor e selecionar de 50 a 100 vídeos relevantes, priorizando podcasts completos, palestras e aulas autorais. Remover homônimos, pirataria, depoimentos e repetições de cortes.
3. Registrar URL, canal, título, data, duração, procedimento, nível de acesso, hash e resultado da tentativa. Um resultado de busca não equivale a um conteúdo lido.
4. Obter legendas públicas e preservar tempos. Legendas automáticas precisam de limpeza de duplicações e conferência contextual. Não há revisão humana de áudio implícita.
5. Pesquisar publicações do Instagram, artigos, PDFs e livros oficiais. Material indisponível permanece identificado como lacuna, sem conteúdo inventado.

## Tratamento

1. Separar material do autor, falas de apresentadores, anúncios comerciais, aplicações novas e conhecimentos de terceiros.
2. Produzir fichas por fonte, com achados, contexto, localizadores e limites.
3. Produzir cerca de 150 perguntas e respostas úteis, dentro do intervalo solicitado de 50 a 200. Cada resposta deve apontar para evidência realmente acessada.
4. Cobrir público e pesquisa, promessa e oferta, atenção e headlines, narrativa, prova, objeções, CTA, VSL, páginas, criativos, e-mails e uso de IA.
5. Manter paráfrases próprias. Preservar metadados, referências, hashes e excertos curtos no acervo; não distribuir cópias integrais de obras protegidas.
6. Registrar divergências históricas e incertezas. Não transformar resultado comercial declarado em promessa de desempenho.

## Carga no Obsidian

```text
SISTEMA/skills/copywriting/andre-cia/andre-cia/
  indice.md
  SKILL.md
  agents/openai.yaml
  brutos/                 metadados, evidências e registros de coleta
  tratados/               fichas e sínteses por fonte
  q-a/                    perguntas e respostas com fontes
  pesquisas/              inventários, consultas e lacunas
  etl/                    configuração, manifestos e recibo
  scripts/                coleta, tratamento, busca e validação
  referencias/            orientações de operação
```

Brutos preservados recebem hash; correções são escritas em derivados. A carga valida contagens, vínculos e integridade antes de registrar o recibo. A pasta de copywriting é criada conforme a escolha expressa do usuário.

## Uso da skill

Invocação prevista: `$andre-cia`.

Em cada uso, consultar o Q&A, voltar às fontes relevantes e ampliar a busca para as demais notas do vault quando necessário. A saída distingue ensinamento documentado, síntese entre fontes e aplicação nova ao negócio do usuário.

Exemplo de pedido: `Use $andre-cia para estruturar uma VSL. Consulte o acervo, identifique os critérios aplicáveis e peça somente os dados comerciais que faltarem.`

## Critério de conclusão

- 50 a 100 vídeos selecionados e situação de acesso explícita para cada um.
- Conteúdo substantivo extraído dos vídeos disponíveis, sem confundir a lista de links com extração.
- Tentativas e cobertura real de Instagram, livros e PDFs registradas.
- Entre 50 e 200 Q&As, com evidência e localizadores.
- Biblioteca carregada no destino confirmado e skill instalada, com busca local exercitada.
- Limitações de acesso e de fidelidade expostas no relatório final.

## Situação inicial

Descoberta inicial: 180 vídeos candidatos únicos; 83 selecionados, incluindo 16 podcasts ou palestras e cerca de 22,7 horas nominais de vídeo. Esses números descrevem a seleção, e não uma alegação de leitura integral ou extração concluída. Os resultados de coleta serão registrados no relatório final.

[[SISTEMA/skills/copywriting/andre-cia/andre-cia/indice|Biblioteca]] e [[SISTEMA/skills/copywriting/andre-cia/andre-cia/etl/relatorio|relatório]].
