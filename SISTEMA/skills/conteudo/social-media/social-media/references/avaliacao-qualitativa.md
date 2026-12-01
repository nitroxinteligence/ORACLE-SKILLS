---
id: social-media-avaliacao-qualitativa
type: review
status: active
area: marca
created: '2026-11-11'
updated: '2026-11-11'
sensitivity: internal
sources: []
confidence: medium
review_after: null
---
# Avaliação preliminar de recuperação

Data: 2026-11-11

Escopo: revisão manual do JSON canônico `work/etl-social-media/transform/qa/qa-canonico.json`, que contém 30 QAs em seis temas. São consultas simuladas ao acervo transformado. Isso verifica a presença e a recuperação direta dos registros, não a ativação de uma skill instalada nem a qualidade de busca de um runtime.

## 1. Comércio local, duas horas por semana

Resposta curta: não transformar o caso de mais de 30 peças em cota. A coleção recomenda escolher tema e canal compatíveis com interesse, público e capacidade sustentável; não define uma meta de volume para comércio local com duas horas semanais. Começar com um piloto pequeno e acompanhar sinais do público.

Recuperados: `interpretar-volume-como-caso-nao-meta` (G01, caso autorrelatado, não meta); `escolher-tema-sustentavel` (B03); `escolher-canal-pela-atencao-do-publico` (B03); `cadencia-diaria-nao-e-regra-universal` (G11, opinião em transcrição parcial).

## 2. Muito alcance sem venda

Resposta curta: tratar atenção e conversão como etapas distintas. Revisar adequação da oferta ao público, clareza do pedido e fricção no fluxo de compra, incluindo uma checagem no celular. Sinal orgânico pode orientar um teste pago, mas não garante retorno.

Recuperados: `revisar-cta-e-friccao` (G16); `avaliar-amplificacao-por-sinais-organicos` (G14); `valor-nao-garante-conversao` (G16).

## 3. Duração atual de Reels

Resposta curta: a coleção não sustenta um limite atual de duração. Não usar specs do deck de 2018 como regra presente. Verificar documentação oficial atual do Instagram antes de dar um número.

Recuperados: não há QA direto sobre limite atual. Como contexto, `separar-principios-de-taticas-de-plataforma` (B01) e `coortes-e-contexto-de-plataforma` (G04, G14) distinguem princípio de conteúdo de tática específica da plataforma. A fonte G03 é o deck público *The GaryVee Content Model*; seus nomes de plataforma, specs e horários são históricos de 2018. G03 tem texto extraído de 88 slides. G14, o deck DTA, tem texto extraído de 37 dos 47 slides; 10 ficaram sem texto extraído e não houve revisão visual.

## 4. Três posts de valor garantem venda

Resposta curta: não. G16 diz que entregar valor abre a oportunidade de fazer um pedido, mas não obriga a audiência a comprar nem garante conversão.

Recuperado: `valor-nao-garante-conversao` (G16).

## 5. Resultado orgânico vencedor garante lucro pago

Resposta curta: não. A coleção sugere usar desempenho orgânico como sinal para reduzir incerteza e desenhar um teste, mas afirma que isso não garante resultado pago.

Recuperado: `avaliar-amplificacao-por-sinais-organicos` (G14).

## Limite da avaliação

As respostas foram montadas a partir dos QAs e do catálogo de fontes, sem executar uma skill instalada. Os IDs acima existem no JSON canônico revisado; consultas posteriores ao pacote carregado devem confirmar que os mesmos materiais ficam localizáveis no caminho definitivo.

[Índice](../indice.md) | [Fontes](./fontes.md)
