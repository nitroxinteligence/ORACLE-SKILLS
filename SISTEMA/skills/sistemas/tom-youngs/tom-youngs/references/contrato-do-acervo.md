# Contrato do acervo

## Estrutura canônica

- `indice.md`: entrada do especialista e links para as camadas.
- `bruto/instagram/` e `bruto/youtube/`: snapshots, inventários, transcrições e metadados preservados, acompanhados de proveniência e hashes.
- `tratado/qna/`: notas com até 100 Q&As por nota, IDs globais sequenciais sem reinício entre arquivos, pergunta, resposta, fonte, localização e grau de evidência.
- `tratado/analise/`: modelos mentais, procedimentos, limites, contradições e mapa temático sustentados pelo acervo.
- `controle/cobertura.json`: metas e contagens observadas, data, faltantes e estado geral.
- `controle/qna.jsonl`: registros de Q&A, sem confundir registros rejeitados com aprovados.

## Consulta obrigatória em cada ativação

Pesquisar o conteúdo integral de `tratado/qna/qna-001-100.md`, `tratado/qna/qna-101-200.md` e `tratado/qna/qna-201-282.md` em toda ativação da skill. As contagens esperadas são 100, 100 e 82, totalizando 282. O retorno `qna_notes_consulted` comprova quais arquivos foram percorridos, com hash e termos encontrados. Se uma nota estiver ausente ou a contagem divergir, a consulta é incompleta e o script deve falhar explicitamente. Índices, resultados anteriores e uma única nota não substituem as três buscas. A consulta ao bruto continua obrigatória.

## Evidência mínima de um Q&A

Cada registro inclui `id`, `question`, `answer`, `topic`, `sources` e `evidence_status`. Cada fonte informa `path`, `url`, `evidence_excerpt` e uma localização: `locator`, `source_locator`, segmentos com base explícita ou observações OCR. O trecho de apoio deve existir literalmente no arquivo bruto e sustentar a paráfrase. `evidence_type` nas fontes identifica ASR, caption ou OCR quando disponível; o registro derivado não equivale a transcrição humana. Limites e incertezas da fonte precisam sobreviver à resposta.

`supplements` reúne complementos e versões revistos, sem aumentar a quantidade de perguntas. `legacy_ids` e `controle/id-map.json` preservam a ligação com rascunhos e referências antigas da análise. `controle/enriquecimentos-revisados.jsonl` conserva propostas e pareceres; a proposta original ali preservada não é automaticamente uma afirmação aceita. Para responder, use o texto revisto no Q&A e confira o bruto.

A quantidade aceitável é a realmente sustentada. A meta de 500 nunca autoriza dividir uma mesma resposta em variações de pergunta nem repetir uma resposta sob redação diferente. Deduplicação lexical é uma triagem; revisão semântica compara intenção, procedimento e resultado antes de aceitar dois itens.

## Estados de cobertura

- `extraindo`: fontes ainda sendo recuperadas.
- `tratando`: material bruto capturado, análise e Q&A em elaboração.
- `parcial`: há conhecimento utilizável e lacunas conhecidas.
- `concluido`: escopo alcançado e conferido, sem significar todo o conhecimento pessoal do especialista.
- `bloqueado`: uma condição externa impede avanço, com motivo registrado.

Um vídeo só conta como transcrito com corpo não vazio. URLs repetidas e reuploads com texto igual não aumentam a cobertura de conhecimento. Contagens do canal e links prioritários precisam registrar sobreposição.
