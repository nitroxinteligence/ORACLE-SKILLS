---
id: tom-youngs-analise-00-leitura-e-limites
type: output
status: active
area: sistema
created: 2026-11-07
updated: 2026-11-07
sensitivity: internal
sources: ["`SISTEMA/skills/sistemas/tom-youngs/tom-youngs/bruto/instagram/asr/normalized/DfC7Ss3Ek9j.jsonl`", "`SISTEMA/skills/sistemas/tom-youngs/tom-youngs/bruto/instagram/normalized/posts.jsonl`", "`SISTEMA/skills/sistemas/tom-youngs/tom-youngs/bruto/youtube/normalized/740gr7HvFhE.txt`", "`SISTEMA/skills/sistemas/tom-youngs/tom-youngs/bruto/youtube/normalized/A_Uy8GtNFfY.txt`", "`SISTEMA/skills/sistemas/tom-youngs/tom-youngs/bruto/youtube/normalized/MX2ctHNCPew.txt`", "`SISTEMA/skills/sistemas/tom-youngs/tom-youngs/bruto/youtube/supplement/normalized/M1Re0Ju7_5E.txt`", "`SISTEMA/skills/sistemas/tom-youngs/tom-youngs/bruto/youtube/supplement/normalized/kN3XT_pvXmA.txt`"]
confidence: medium
review_after: null
---
# Análise do sistema de negócio de Tom Youngs

[[SISTEMA/skills/sistemas/tom-youngs/tom-youngs/indice|Entrada do acervo]] · [[SISTEMA/skills/sistemas/tom-youngs/tom-youngs/tratado/analise/indice|Índice da análise]]

Análise compilada após revisão textual. As contagens, as fusões e as limitações estão no controle do acervo. Os IDs nas citações preservam a origem da extração; o mapa para os IDs globais está em id-map.json (`../../controle/id-map.json`).

## Como ler os capítulos

| Arquivo | Pergunta de leitura |
|---|---|
| [01-arquitetura-do-negocio.md](01-arquitetura-do-negocio.md) | Como posicionamento, oferta, acesso, prova e retenção se conectam? |
| [02-aquisicao-e-conteudo.md](02-aquisicao-e-conteudo.md) | Como Tom descreve pesquisa, mensagem, vídeo e distribuição? |
| [03-venda-preco-e-qualificacao.md](03-venda-preco-e-qualificacao.md) | Como aparecem diagnóstico, preço, chamadas e convite? |
| [04-entrega-onboarding-e-retencao.md](04-entrega-onboarding-e-retencao.md) | Quais comportamentos e mecanismos de acompanhamento são descritos? |
| [05-operacoes-ia-e-metricas.md](05-operacoes-ia-e-metricas.md) | Como tempo, equipe, contexto e indicadores entram no sistema? |
| [06-evolucao-e-contradicoes.md](06-evolucao-e-contradicoes.md) | O que mudou, foi corrigido ou permanece sem reconciliação? |
| [07-indice-de-metodos.md](07-indice-de-metodos.md) | Quais procedimentos têm entradas e passos explicitados? |

Os links junto das afirmações preservam o ID antigo e o índice da fonte; cada link abre o conteúdo primário, com timestamp quando disponível. O source-ledger.jsonl (`../../controle/analise-source-ledger.jsonl`) associa cada referência à linha do capítulo, ao trecho, locator, caminho e metadados locais registrados. No Instagram, a evidência pode ser caption, ASR ou OCR, explicitada no ledger; não é fala verificada por escuta. Citações com prefixo `X-` vêm do suplemento de auditoria de review-a. Citações de enriquecimento conservam seu review_id e os alvos existentes. As decisões e os limites de incorporação permanecem registrados na revisão global preservada.

## Estados de evidência usados

- **Prática descrita:** Tom ou um convidado diz que faz algo. A análise pode explicar o procedimento, mas não verifica sua execução contínua.
- **Autorrelato de resultado:** números ou efeitos informados pela própria pessoa ou por material promocional. A fonte prova a existência do relato; não audita o resultado nem isola sua causa.
- **Plano:** algo anunciado, em preparação ou desejado. O tempo verbal é preservado.
- **Inferência de leitura:** conexão analítica entre trechos citados. Não é apresentada como nova fala da pessoa ou regra universal.
- **Contradição ou variante:** formulações mantidas lado a lado quando o material não resolve a diferença.

As fontes locais incluem legendas, ASR e OCR automáticos, captions e metadados. Não houve escuta humana do áudio, inspeção audiovisual completa, verificação ao vivo das plataformas ou auditoria das finanças e dos resultados citados. Conferir existência, hash e localização permite rastrear o material; não substitui a avaliação semântica de cada afirmação. O manifesto de análise (`../../controle/analise-manifesto.json`) registra as entradas e hashes usados; ele não alega leitura integral de todas as fontes do catálogo atual.

## Regras de interpretação

“Signature system” é tratado como método próprio. O conteúdo sobre recorrência só entra quando a fonte descreve cobrança recorrente, como na mudança de modelo de Scale20. A distinção evita converter uma expressão de posicionamento em condição comercial. [IG-0005:1](https://www.instagram.com/p/DfC7Ss3Ek9j/) [YT-0016:2](https://www.youtube.com/watch?v=MX2ctHNCPew&t=339s)

Os convidados conservam autoria. Por exemplo, as mudanças de formato de Ben e a operação de ghostwriting de Dakota são relatos específicos; não viram automaticamente resultados ou instruções de Tom. [YS-0002:1](https://www.youtube.com/watch?v=M1Re0Ju7_5E&t=608s) [YS-0003:1](https://www.youtube.com/watch?v=kN3XT_pvXmA&t=353s)

Promessas promocionais, metáforas e superlativos permanecem atribuídos às fontes. O material selecionado descreve como Tom pretende produzir confiança com conteúdo e prova; não demonstra que consumo de conteúdo cause compra, que uma rotina funcione para todos ou que um resultado comercial seja típico. [YT-0013:1](https://www.youtube.com/watch?v=A_Uy8GtNFfY&t=1331s) [YT-0017:1](https://www.youtube.com/watch?v=740gr7HvFhE&t=1403s) [IGE-0032:2](https://www.instagram.com/p/DeHU5IpDdnI/)

As decisões semânticas de review-a são insumos, não atos de publicação. Este pacote não fecha o número sustentável de perguntas, não presume uma meta de 500 e não usa versões, exemplos ou reformulações para aumentar artificialmente a contagem.

## Convenção monetária

O símbolo `$` preserva o valor publicado sem acrescentar a identificação USD quando ela não está explícita na fonte. Libras e outras moedas nomeadas permanecem identificadas. Receita, novos negócios contratados, caixa, margem e LTV continuam separados.
