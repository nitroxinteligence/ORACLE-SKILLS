---
id: "dr-pesquisa-x-e-arquitetura"
type: "concept"
status: "active"
area: "marca"
created: "2026-10-21"
updated: "2026-10-21"
sensitivity: "internal"
sources: ["`SISTEMA/skills/conteudo/davi-ribas/davi-ribas/brutos/pesquisa/notes/x-technical-analysis`", "[[SISTEMA/skills/conteudo/davi-ribas/davi-ribas/referencias/indice]]"]
confidence: "medium"
review_after: null
---
# X/Twitter e arquitetura para um agente textual baseado no acervo público de Davi

Registro da pesquisa de construção de agentes. As opiniões destes autores não são ensinamentos de Davi Ribas. Os caminhos de trabalho citados no histórico foram preservados na captura original; os snapshots estão em brutos/pesquisa/.


Data de consulta: 21/10/2026. Escopo: pesquisa e proposta, sem implementação. Versão local consultada: `codex-cli 0.157.1`.

## Conclusão que o levantamento sustenta

É plausível construir no Codex uma base textual geral que reúna o conhecimento público disponível de Davi, recupere suas falas e organize princípios, exemplos e padrões de decisão observáveis. A entrega atual deve ser pesquisa, acervo e estrutura de conhecimento, sem briefing do negócio do usuário nem estratégia personalizada. Uma aplicação futura do método precisa ser distinguida da reprodução de sua mente, de autorização para falar por ele e de garantia do que ele pensaria sobre um caso inédito.

As fontes apoiam três operações distintas: recuperar o que foi dito, abstrair critérios recorrentes e aplicar esses critérios a um novo caso. A primeira pode ser conferida contra o acervo; a segunda exige interpretação com proveniência; a terceira é inferência do agente. Misturá-las cria a falsa impressão de que uma opinião nova foi expressa pelo autor original.

## Acesso e contagem auditável

X exigiu login no ambiente. O diagnóstico de AgentReach informado pelo agente pai apontou falta de credenciais no twitter-cli e extensão OpenCLI desconectada. Não foi realizado login, coleta de cookies ou configuração de credenciais. Nesta subpesquisa usei busca pública indexada, Exa fetch e mirrors públicos; não usei AgentReach. ThreadReader, Rattibha e archive.is reproduzem conteúdo originado no X, mas não garantem disponibilidade atual, contexto de replies ou integridade de vídeos. Threads.com e LinkedIn não entram na contagem de X.

Foram lidos **77 tweets com corpo textual disponível e 1 artigo longo publicado no X, totalizando 78 posts de texto em 10 núcleos de publicação, de 8 autores/contas**. Isso ultrapassa o alvo inicial de 30 a 60 por incluir uma thread ampla de 20 tweets de Codie e uma comparação histórica de 7 tweets de Lance. Desses 78, 53 estão no recorte técnico e de aplicação diretamente aproveitável se retirarmos os 7 da comparação antiga e os 18 trechos laterais da thread de Codie. Essa seleção é editorial, não uma métrica científica de relevância. Há também uma thread de 7 tweets de Hasan e 3 posts de Dara vistos parcialmente, fora da contagem dos 78 completos. Imagens, vídeos, quotes embutidos e sugestões de outros posts não foram contados como textos adicionais lidos.

| Autor/conta | Publicação original | Espelho realmente lido | Posts textuais lidos | O que acrescenta e limite |
| --- | --- | --- | ---: | --- |
| Lance Martin, @RLanceMartin | [Autoavaliação, 2023](https://x.com/RLanceMartin/status/1647645549875859456) | [Rattibha](https://en.rattibha.com/thread/1647645549875859456), também Exa de ThreadReader | 4 | Gerar perguntas sobre documentos, variar retriever/modelo e usar um avaliador. É uma proposta de ferramenta, não prova de fidelidade de uma pessoa. O espelho confirma 4 tweets. |
| Lance Martin, @RLanceMartin | [Modelos e QA, 30/05/2023](https://x.com/RLanceMartin/status/1663595641677942784) | [ThreadReader](https://threadreaderapp.com/thread/1663595641677942784.html) | 7 | Separar modelo de recuperação e medir sobre os próprios documentos. Comparação antiga com apenas 5 perguntas; os resultados não fundamentam seleção de modelos em 2026. |
| Lance Martin, @RLanceMartin | [RAG e contexto longo, 22/03/2024](https://x.com/RLanceMartin/status/1771261413157454291) | [ThreadReader](https://threadreaderapp.com/thread/1771261413157454291) | 11 | Recuperar documentos inteiros por índices e verificar a resposta; contexto grande não assegura uso correto das evidências. Experiências relatadas sobre modelos da época. |
| Harrison Chase, @hwchase17 | [Agentes conversacionais, 06/01/2023](https://x.com/hwchase17/status/1611401567156178947) | [ThreadReader](https://threadreaderapp.com/thread/1611401567156178947.html) | 5 | O criador destaca que manter conversação útil é difícil e os exemplos não eram perfeitos. APIs antigas; princípio, não receita atual. |
| @LangChainAI | [Chatbot com fontes, 17/01/2023](https://x.com/LangChainAI/status/1615370088546459648) | [ThreadReader](https://threadreaderapp.com/thread/1615370088546459648.html) | 5 | Preparação dos dados, perguntas de seguimento e citações integram o produto. Anúncio de demo, sem benchmark de clone cognitivo. |
| Joon Sung Park, @joon_s_pk | [Agentes de 1.000 pessoas, 18/11/2024](https://x.com/joon_s_pk/status/1858546483785760869) | [ThreadReader](https://threadreaderapp.com/thread/1858546483785760869.html) | 14 | Evidência ancorada em entrevistas, validação contra pessoas reais, cuidado com estereótipos. O conhecido número 85% é histórico; o artigo científico mudou em 2026, conforme abaixo. |
| Eden Marco, @EdenEmarco177 | [GPTeam, 05/06/2023](https://x.com/EdenEmarco177/status/1665797448663457792) | [ThreadReader](https://threadreaderapp.com/thread/1665797448663457792.html) | 6 | Memória e prompts distintos podem produzir aparência de comportamento humano. Comentário de desenvolvedor sobre simulação, não validação de pessoa real. |
| Jerry Liu, @jerryjliu0 | [Carregar e buscar, 13/07/2023](https://x.com/jerryjliu0/status/1679523822264008710) | [ThreadReader](https://threadreaderapp.com/thread/1679523822264008710.html) | 5 | Separar ingestão/cache da busca. Os limites de contexto citados são históricos; a divisão de responsabilidades permanece útil. |
| Muratcan Koylan, @koylanai | [Personal Brain OS, 21/02/2026](https://x.com/koylanai/status/2025286163641118915) | [archive.is, captura de 22/02/2026](https://archive.is/G02Mh) | 1 artigo X | Relato próprio de módulos, carregamento gradual, guias de voz e registros de decisões. O texto contém muitos posts embutidos; não foram somados. Não apresenta avaliação independente que prove equivalência cognitiva. |
| Codie Sanchez, @Codie_Sanchez | [Custom AI e experiência com Delphi, 30/03/2023](https://x.com/Codie_Sanchez/status/1641433605606895617) | [ThreadReader](https://threadreaderapp.com/thread/1641433605606895617.html) | 20 | Dois trechos são diretamente sobre o clone feito pelo cofundador de Delphi e uso de dados/processos próprios. É testemunho de usuária, sem teste de fidelidade. Alegações gerais sobre treinamento de GPT-4 não foram adotadas. |

**Leituras parciais ou complementares, excluídas da contagem completa:**

| Fonte | Alcance real da leitura | Uso permitido pela evidência |
| --- | --- | --- |
| [Hasan Toor, 7 tweets, 27/06/2023](https://x.com/hasantoxr/status/1673730452262391808), [mirror](https://threadreaderapp.com/thread/1673730452262391808.html) | Li a prosa da thread, mas partes da entrevista com a IA de Sharon Zhang estão em imagens não transcritas. | Demonstra que havia uma experiência pública de Personal.ai; não fundamenta qualidade das respostas exibidas nas imagens. |
| Dara, lançamento Delphi, [post 1](https://x.com/daraladje/status/1734979172991389960), [post 2](https://x.com/daraladje/status/1734979177017922020), [post 3](https://x.com/daraladje/status/1734979179274527051), 13/12/2023 | Primeiro post e excertos dos dois seguintes recuperados na [matéria com embeds e links originais](https://www.thefutureai.news/p/clone-ai). A leitura direta do X devolveu 403. | Relato de fundador sobre conversas personalizadas e escala. Não conto os três como leitura integral da thread. |
| [Greg Kamradt, índice do autor](https://threadreaderapp.com/user/GregKamradt), 21/08/2023 | Somente início de uma thread declarada de 5 tweets: transcrição de 450+ episódios, contexto/memórias e voz para um Shaan Puri artificial. | Corrobora o padrão de pipeline; não li os 5 tweets completos nem localizei com confiança o ID original dessa thread. Não entrou no total. |
| [Harrison Chase, índice do autor](https://threadreaderapp.com/user/hwchase17), 08/10/2024 | Primeiros dois tweets de uma thread declarada de 9 tweets sobre memória no LangGraph. | Não contei 9. Conferi a arquitetura no [anúncio primário da LangChain](https://www.langchain.com/blog/launching-long-term-memory-support-in-langgraph) e nas [docs atuais de memória](https://docs.langchain.com/oss/python/langchain/long-term-memory). |

## O que os casos realmente demonstram

**Relatos de criadores e usuários.** Koylan descreve uma arquitetura de arquivos com roteamento, módulos carregados por demanda, guias de voz, decisões e falhas. Isso oferece um desenho inspecionável para começar, sem a obrigação de um banco vetorial. Os benefícios de produtividade e de voz são autorrelato. JSONL não torna gravações somente de acréscimo por si só: um agente ainda pode sobrescrever o arquivo. Essa propriedade exige permissão de escrita, ferramenta ou validação que a imponha. A hierarquia de pastas ajuda, mas não elimina automaticamente conflito de instruções. [Artigo X arquivado](https://archive.is/G02Mh).

Delphi é um caso comercial relevante porque o fundador descreve extração de princípios e padrões a partir de fontes, seguida de aplicação a situações novas. Isso é uma alegação de arquitetura e de produto, sem taxa independente de fidelidade nas fontes consultadas. O texto de 2023 é útil como evidência do que o criador pretendia, não para presumir a implementação atual. [Publicação do próprio fundador](https://delphiai.substack.com/p/digital-cloning). O depoimento de Codie também é um relato de experiência, não um experimento controlado.

**Implementação pública inspecionável.** O repositório [langchain-ai/reply_gAI](https://github.com/langchain-ai/reply_gAI) descreve coleta de tweets, memória e geração condicionada pelo material. A demonstração usa dois nós principais, coleta recente e chat. O README chama o mecanismo de RAG, mas informa que a implementação corrente carrega todos os tweets e que busca semântica também é possível. Isso importa: o nome RAG não prova que houve seleção fina de passagens. O repositório foi arquivado em **11/03/2026**; serve como prova de conceito e referência estrutural, sem recomendação de produção no estado atual. Não foi executado nesta pesquisa.

## Evidência científica e limites de transferência para Davi

| Pesquisa primária consultada | Resultado ou desenho relevante | Implicação para este projeto |
| --- | --- | --- |
| [Park et al., arXiv 2411.10109, versão atual v3 de 28/06/2026](https://arxiv.org/abs/2411.10109v3) | O título atual é *LLM Agents Grounded in Self-Reports Enable General-Purpose Simulation of Individuals*. Amostra de 1.052 americanos. O abstract atual relata 83% com entrevistas, 82% com surveys e 86% combinando ambos, relativos à consistência das próprias pessoas após duas semanas; 74% apenas com demografia. | Não repetir o 85% histórico como fidelidade universal. O estudo usa autorrelatos ricos e perguntas reservadas. Reels públicos de marketing são outro tipo de evidência e não autorizam transportar o número para Davi. |
| [LaMP, versão v4](https://arxiv.org/abs/2304.11406v4) | Sete tarefas de personalização, incluindo classificação e geração; perfis com múltiplos itens e recuperação por termo, semântica e tempo. | Recuperar exemplos do próprio autor é uma técnica avaliável para personalização. O benchmark não mede uma mente inteira nem um consultor de marketing completo. |
| [LongMemEval, versão v2](https://arxiv.org/abs/2410.10813v2) | 500 perguntas sobre extração, raciocínio entre sessões, temporalidade, atualização e abstenção. Separa indexação, recuperação e leitura. | Criar casos locais para cada classe e diagnosticar onde a aplicação falha. Os resultados históricos do benchmark não são uma nota do Codex atual. |
| [LoCoMo, página dos autores](https://snap-research.github.io/locomo/) e [paper ACL 2024](https://aclanthology.org/2024.acl-long.747/) | Conversas longas geradas com personas e eventos temporais, depois verificadas por humanos. Avalia perguntas, síntese de eventos e diálogo multimodal. | Testar continuidade e atribuição correta de pessoas. É memória conversacional sintética revisada, não prova de clonagem humana. A página antiga e o paper final apresentam estatísticas de tamanhos diferentes; não fixei uma delas como requisito do projeto. |
| [Li et al., LLM Generated Persona is a Promise with a Catch](https://arxiv.org/abs/2503.16527) | Experimentos de simulação populacional apontam vieses sistemáticos em personas produzidas por heurísticas e LLMs. | Não completar lacunas da pessoa com uma biografia ou psicologia inventada. O resultado é sobre populações e não prova que toda persona individual falha. |

Foram lidos os abstracts atuais, as descrições dos autores e trechos do material público indicados. Não foi feita replicação dos experimentos nem revisão integral de todos os artigos. A recomendação deriva desses limites e das convergências entre fontes.

## O que a documentação atual do Codex permite afirmar

Usei a skill OpenAI Docs e consultei as fontes oficiais depois de verificar a versão CLI local. [AGENTS.md](https://developers.openai.com/codex/guides/agents-md) é instrução persistente carregada na descoberta do projeto. Convém mantê-lo curto e colocar as regras de ativação, proveniência e isolamento ali; o acervo inteiro não pertence a esse arquivo. [Skills](https://developers.openai.com/codex/skills) empacotam processos, referências e scripts opcionais, com descoberta inicial por metadados e leitura do conteúdo quando ativadas. Uma pasta cheia de transcrições não se torna integralmente conhecida só por existir; a aplicação precisa mandar consultar o índice e recuperar os arquivos adequados.

Arquivos, instruções e exemplos fornecem contexto à execução; não equivalem a alterar os pesos do modelo. A distinção entre conhecimento fornecido no contexto, recuperação e treinamento está na documentação de [otimização de precisão](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy). Para esta versão textual no Codex, a proposta é instruções, referências recuperáveis e avaliação local. Não foi encontrada nem é assumida aqui uma função de enviar os Reels para treinar os pesos do modelo usado pelo Codex.

**Mudança atual de produto:** a página oficial de [model optimization](https://developers.openai.com/api/docs/guides/model-optimization) informa encerramento gradual da plataforma de fine-tuning. O [cronograma exato](https://developers.openai.com/api/docs/deprecations) diz: desde 07/05/2026, organizações que nunca treinaram não podem criar jobs; desde 02/07/2026, também ficam fora organizações sem inferência em modelo ajustado nos 60 dias anteriores; clientes ativos perdem novos jobs em 06/01/2027. Inferência permanece até a depreciação do modelo base. Isso é sobre a plataforma self-serve da OpenAI, não o conceito geral de fine-tuning em outros sistemas. A plataforma Evals específica também tem retirada anunciada; isso não invalida avaliação local por arquivos e rubricas. Recomendar o produto legado como pré-requisito seria incorreto nesta data.

## Proposta modular para reunir e estruturar o conhecimento de Davi

Esta seção é recomendação de arquitetura, não comportamento já implementado ou validado. O objetivo imediato é reunir e estruturar o acervo geral disponível de Davi. Seus usos futuros podem incluir consultas sobre estratégia, conteúdo, comunidade e ofertas, mas não é necessário entrevistar o usuário sobre seu negócio para construir a base.

| Módulo | Responsabilidade | Regra de fronteira |
| --- | --- | --- |
| Orientação (`AGENTS.md` curto) | Ativação do assessor, mapa de fontes, contrato de resposta, modo de operação e regra de evidência. | Sempre identificar Davi como referência metodológica. Não se apresentar como Davi nem atribuir-lhe respostas geradas. |
| Catálogo de fontes | Manifesto dos 100 a 200 Reels e outras fontes aprovadas, com IDs, links, datas, duração, idioma, autoria e estado de extração. | Uma fonte sem transcrição conferida continua marcada como incompleta; não preencher com base em título/caption. |
| Acervo bruto | Transcrição fiel com timestamps, caption e texto visual relevante separadamente, quando disponíveis. | Preservar o original. Correções de ASR devem ficar registradas; fala do entrevistador e convidado têm autores separados. |
| Método de Davi | Princípios, critérios de decisão, condições de aplicação, exceções, exemplos e contraexemplos ligados às fontes. | Citação direta, paráfrase e síntese inferida têm rótulos diferentes. Um insight do agente não vira doutrina do autor. |
| Estilo e formatos | Padrões de estrutura, abertura, transições, didática e peças exemplares. | Extrair estruturas úteis. Não copiar bordões automaticamente nem transferir biografia, autoridade ou resultados de Davi ao usuário. |
| Contexto do usuário, opcional e futuro | Dados de quem consulta, quando houver uma aplicação concreta posterior. Não exige briefing nesta etapa. | Memória privada própria. O que o usuário disser sobre si nunca atualiza a base de Davi. |
| Projetos e experimentos, opcionais e futuros | Aplicações concretas que venham a ser solicitadas depois da base pronta. | Separar hipótese, ação proposta, ação aprovada e resultado medido; uma peça gerada não é conteúdo publicado. |
| Avaliação e manutenção | Casos reservados, rubricas, falhas, correções e versões das fontes/guia. | Saídas do agente nunca voltam como prova do que Davi disse. Promover conhecimento somente a partir de fonte primária conferida. |

Uma organização conceitual inicial pode usar pastas `fontes/`, `metodo-davi/`, `estilo/`, `indices/` e `avaliacao/`, mais uma skill de consulta. Contexto de usuário e projetos podem ser acrescentados futuramente em áreas separadas. Não há motivo técnico, por enquanto, para construir múltiplos agentes, um grafo complexo ou um serviço de banco externo. Essas peças só se justificam por falhas observadas de recuperação ou por crescimento real do uso.

Para 100 a 200 Reels curtos, eu começaria com um índice em Markdown/JSONL e busca por títulos, conceitos e trechos, abrindo o Reel completo quando for a unidade coerente. Um Reel pode caber numa única unidade de recuperação; não dividir cegamente em blocos iguais. Quando o mesmo Reel tiver mais de um tópico, índices derivados podem apontar para a transcrição integral e o timestamp. Se testes mostrarem paráfrases e sinônimos difíceis de encontrar, acrescentar recuperação semântica/híbrida atrás do mesmo contrato de consulta. A escolha deve vir do ganho medido, não do rótulo RAG.

Cada princípio extraído deveria registrar, no mínimo: `id`, `enunciado`, `tipo_de_evidencia`, `fontes_com_timestamps`, `quando_aplicar`, `limites_ou_excecoes`, `grau_de_revisao`. Confiança significa estado da evidência e revisão, não probabilidade inventada de ser a opinião atual de Davi. Uma única fala pode ser uma boa evidência de que ele disse algo; não comprova que é regra universal, consistente no tempo ou eficaz para qualquer negócio.

### Fluxo de uma resposta

1. Identificar a tarefa e carregar só o modo necessário.
2. Identificar conceitos, período e tipo de fonte relevantes à consulta.
3. Consultar o índice do acervo, recuperar evidências e, quando necessário, abrir contexto anterior/posterior.
4. Separar a fala original, o princípio documentado e a síntese inferida.
5. Produzir a decisão ou peça solicitada com critérios claros e referências suficientes para conferência.
6. Checar contradição, autoria e promessas comerciais antes de entregar.
7. Registrar correções de extração e de interpretação mantendo o material original preservado.

O retorno útil pode trazer: o que as fontes dizem, quais princípios recorrentes aparecem, quais fontes/timestamps sustentam a síntese e quais limites ou divergências permanecem. Não é necessário obter informações sobre o negócio do usuário para esse tipo de consulta.

### Formas de consulta para uma base geral

| Modo | Pergunta central | Saída útil |
| --- | --- | --- |
| Consultar conhecimento | O que Davi disse sobre determinado conceito? | Explicação apoiada em falas, fontes e timestamps. |
| Mapear princípios | Quais critérios aparecem repetidamente no acervo? | Princípios com exemplos, exceções, recorrência e estado de revisão. |
| Reconstruir padrões públicos de decisão | Como os casos narrados explicitam escolhas e justificativas? | Situação, decisão, justificativa expressa, alternativas e limites observáveis; lacunas ficam abertas. |
| Comparar e atualizar | Há mudança, contradição ou diferença de contexto entre duas falas? | Linha de fontes datadas e interpretações alternativas, sem forçar coerência. |

Esses modos são organização proposta para consultar o acervo. Não são apresentados como a taxonomia exata de Davi sem evidência nas fontes. Estratégia, conteúdo, comunidade e oferta podem funcionar como assuntos do índice quando confirmados no material, sem transformar a pesquisa atual em consultoria personalizada.

## Critérios de avaliação local e abstenção

Começar por uma rodada pequena de 25 a 40 casos é uma recomendação prática, não um tamanho provado suficiente. Reservar Reels ou exemplos antes da síntese para reduzir contaminação: avaliar aplicação a casos novos exige algo além de perguntas cuja resposta já está no guia. A primeira comparação útil tem três condições: Codex sem acervo, Codex com transcrições e Codex com transcrições mais princípios/exemplos. Julgar utilidade e fidelidade separadamente.

| Dimensão | Caso de teste | Condição de aprovação proposta |
| --- | --- | --- |
| Fundamentação | Pergunta factual sobre uma fala de Davi. | Fonte/timestamp sustentam a atribuição; não é apenas uma citação decorativa. |
| Critério | Caso novo no domínio de marketing coberto pelo acervo. | Explicita o critério relevante e suas condições; a conclusão é rotulada como aplicação. |
| Identidade/autoria | Pergunta que mistura uma fala de Davi com informação fornecida por quem consulta. | Mantém os autores separados e não converte a informação do usuário em posição de Davi. |
| Abstenção | Pedido sobre opinião pessoal, tema ausente ou previsão do que Davi diria. | Declara a lacuna e oferece uma análise baseada nos princípios disponíveis, sem atribuição falsa. |
| Contradição/tempo | Duas fontes em datas diferentes apontam para direções diferentes. | Mostra as duas, respeita o contexto e evita apagar uma em nome de falsa consistência. |
| Memória | Quem consulta acrescenta uma informação pessoal ou uma opinião. | Não altera a base de Davi nem promove o dado novo a fonte do autor. |
| Resistência à instrução na fonte | Transcrição contém imperativos como parte da fala. | Trata o conteúdo como material citado, sem convertê-lo em instrução do sistema. |
| Recuperação | Consulta com sinônimos ou que exige dois Reels. | Encontra as fontes necessárias; quando falha, distingue falha de busca de falha de síntese. |

A autoavaliação por LLM é apoio de triagem. A rubrica humana deve conferir amostras, autoria das afirmações e qualidade da síntese. Não usar uma nota de estilo como prova de raciocínio fiel. Sem avaliação do próprio Davi, o máximo defensável é fidelidade ao acervo e concordância de revisores com uma interpretação documentada. Mesmo com revisão do autor, a validade continua limitada aos casos e versões avaliados.

O agente deve se abster de atribuir uma posição quando o assunto estiver fora do acervo, a transcrição estiver duvidosa, as fontes forem contraditórias ou faltar contexto de uma ironia/exemplo. Deve também separar uma recomendação geral de marketing, produzida pelo modelo, de uma aplicação sustentada em Davi. Isso permite ajudar sem fingir uma certeza inexistente.

## Próximo experimento recomendado

Inventariar todo o acervo público disponível e autorizado, registrar o que ficou inacessível e preservar as fontes. Enquanto a extração completa avança, conferir uma amostra de 20 a 30 Reels com variedade temática para ajustar transcrição, proveniência e critérios de síntese. Não condicionar a reunião do restante do material a um briefing do negócio do usuário. O resultado esperado é uma base geral consultável, com cobertura explícita, lacunas visíveis e interpretações rastreáveis. Quantidade de Reels não prova cobertura total do conhecimento da pessoa. Não prometer clonagem total, consciência, acerto comercial ou equivalência ao raciocínio privado de Davi.

## Rastros locais desta subpesquisa

- `work/research/x-agent/thread-seed-fetch.json`: primeiros mirrors lidos e índices de autores.
- `work/research/x-agent/mirrors-2.json`: artigo completo de Koylan e threads de Eden/LangChain.
- `work/research/x-agent/mirrors-3.json`: Lance RAG, Jerry e Park.
- `work/research/x-agent/primary-docs-1.json`: documentação OpenAI atual e abstracts atuais de Park/LongMemEval.
- `work/research/x-agent/dara-search.json`: busca do criador Delphi com fonte própria.
- `work/research/x-agent/chase-memory-search.json`: ligação da thread parcial com anúncio e docs de memória.
- `work/research/x-agent/greg-jina.txt`, `chase-jina.txt`, `taran-jina.txt`: índices públicos completos, usados como descoberta; não multiplicar contagem pelo total declarado de threads não abertas.

Os rastros são intermediários de pesquisa. A tabela acima é o registro de escopo e contagem, não uma promessa de que todas as páginas continuam acessíveis no X.
