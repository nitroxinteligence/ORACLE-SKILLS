---
id: andre-cia-limites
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
# Cobertura e limites da coleta

| Medida | Resultado desta versão |
|---|---:|
| Candidatos únicos no YouTube | 180 |
| Vídeos selecionados | 83 |
| Selecionados como podcasts ou palestras | 16 |
| Vídeos com legenda pública recuperada | 82 |
| Fontes YouTube com curadoria | 82 |
| Leituras integrais de texto | 76 |
| Leituras de recortes contextuais | 6 |
| Perguntas e respostas | 163 |
| Registros web, Instagram e bibliográficos | 12 |
| Publicações do Instagram recuperadas | 0 |
| Livros completos lidos | 0 |
| PDFs completos baixados | 0 |

## Instagram

A identidade foi confirmada pelo usuário e pela página oficial da CopyU. O teste documentado foi `opencli instagram user ciaandre --limit 36 -f yaml`, depois da leitura das instruções do Agent Reach e da execução de doctor. A resposta foi HTTP 429, com indicação de verificar login. Não houve retorno de posts, reels ou captions. Isso é uma lacuna de acesso, não ausência de conteúdo do autor.

## Livros e PDF

Foram localizadas descrições oficiais de Headlines e E-mails que Vendem, sua versão 2.0 e Product Booster. Uma página do autor Paulo Maccedo fornece pequena contribuição identificada como prefácio de André Cia; o restante desse livro é de Maccedo. O PDF oficial Gatilhos Mentais na Prática teve somente seção indexada recuperada; o domínio não resolveu durante a consulta. A biblioteca não apresenta esses itens como obras integralmente estudadas.

## YouTube

As legendas foram extraídas por yt-dlp, rota documentada pelo Agent Reach. A validação encontrou conteúdo não vazio em 82 vídeos, em vez de aceitar apenas a presença de uma URL ou o código de saída. O vídeo `kKP0g9v7kIE` não forneceu legenda no idioma solicitado. A alternativa `agent-reach transcribe` falhou por ausência de provedor de transcrição configurado. O registro não foi usado no Q&A.

Leitura integral refere-se à transcrição textual, não à revisão humana do áudio ou das imagens. Seis fontes extensas têm recortes e intervalos lidos explicitados na ficha. Nenhuma delas é contada como integral. Nomes, pontuação e palavras podem estar incorretos nas legendas. Não há diarização; atribuições ao convidado dependem do contexto da conversa e continuam qualificadas.

Os 83 selecionados somam cerca de 22,7 horas nominais, incluindo o vídeo sem legenda. Isso não significa 22,7 horas assistidas ou semanticamente revisadas por inteiro. Cortes duplicados de podcasts, homônimos, depoimentos e reuploads não legitimados foram excluídos da seleção de ensino.

## Preservação e reutilização

Brutos incluem metadados sanitizados, capturas de descoberta, registros de acesso e excertos de até 18 palavras por vídeo. As transcrições integrais foram usadas como intermediários de tratamento fora do pacote do Obsidian. Os hashes registram sua versão de coleta; a fonte completa continua na URL do autor ou do publicador. O helper de conferência recupera uma passagem limitada quando houver acesso público.

O Q&A reúne paráfrases. Ele concentra o conteúdo de ensino efetivamente analisado no YouTube. Os registros web complementam o inventário e a bibliografia, com seus níveis de evidência. Uma descrição comercial não se transforma em conteúdo de um curso ou livro. Os arquivos não treinam pesos e não reproduzem a mente inteira do especialista.

As recomendações antigas sobre plataformas e ferramentas não foram validadas como instruções atuais de operação. Resultados comerciais citados pelos participantes são relatos, sem auditoria independente. Exemplos de saúde ou finanças não foram promovidos a orientação especializada nessas áreas.

Navegação: [[SISTEMA/skills/copywriting/andre-cia/andre-cia/pesquisas/inventario|fontes]] e [[SISTEMA/skills/copywriting/andre-cia/andre-cia/q-a/indice|Q&A]].
