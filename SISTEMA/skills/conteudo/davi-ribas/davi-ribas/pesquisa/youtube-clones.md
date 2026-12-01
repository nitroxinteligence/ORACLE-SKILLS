---
id: "dr-pesquisa-youtube-clones"
type: "concept"
status: "active"
area: "marca"
created: "2026-10-21"
updated: "2026-10-21"
sensitivity: "internal"
sources: ["`SISTEMA/skills/conteudo/davi-ribas/davi-ribas/brutos/pesquisa/notes/youtube-analysis`", "[[SISTEMA/skills/conteudo/davi-ribas/davi-ribas/referencias/indice]]"]
confidence: "medium"
review_after: null
---
# Pesquisa de YouTube sobre clones digitais de IA

Registro da pesquisa de construção de agentes. As opiniões destes autores não são ensinamentos de Davi Ribas. Os caminhos de trabalho citados no histórico foram preservados na captura original; os snapshots estão em brutos/pesquisa/.


Data da análise: 21 de outubro de 2026. Escopo: pesquisa e recomendações para estruturar a base geral do conhecimento público disponível do Davi Ribas e, futuramente, um agente no Codex. Não depende de briefing do negócio do usuário nem propõe estratégia personalizada. Esta nota não cria nem altera a skill, o prompt ou o agente.

A conclusão mais útil é construir um consultor de marketing com acervo rastreável, critérios explícitos e estilo calibrado. Os vídeos não sustentam a promessa de reproduzir uma pessoa inteira. Sustentam, com níveis diferentes de evidência, combinar instruções, exemplos, recuperação de conteúdo, memória e ferramentas. Aparência e voz pertencem a outra camada e não demonstram fidelidade de raciocínio.

## O que foi efetivamente lido

O índice contém 32 candidatos. A auditoria dos arquivos encontrou textos com fala de 25 vídeos: 15 foram lidos integralmente no texto disponível e 10 por leitura temática segmentada. Sete candidatos têm somente metadados ou descrição e estão excluídos da contagem de conteúdo analisado. Dois dos 25 são falas curtas, de Michael Elliott e Gustavo Velozo, com durações informadas de 53 segundos e 1 minuto e 7 segundos; não oferecem método suficiente para servir de evidência de implementação. Há, portanto, 23 textos mais extensos e dois conteúdos curtos.

O índice original classifica oito arquivos como `metadata_only`. Um deles, `mfonEYcJEXI`, contém uma seção de transcrição e foi corrigido no manifesto desta análise, sem alterar o índice de outro pesquisador. Essa diferença explica a contagem auditada de 25 textos com fala e sete arquivos somente de metadados.

Não assisti aos vídeos nem ouvi os áudios. As referências a demonstrações indicam ações e resultados relatados nas transcrições; não significam verificação visual, reprodução do código ou teste das plataformas. Leitura integral significa ler todo o texto recuperado, não certificar que esse texto cobre cada segundo do original.

Quatro arquivos foram explicitamente truncados em aproximadamente 65 mil caracteres: `9mOHKtmLIR0`, `ib-wTAvCZqg`, `_IlTcWciEC4` e `pbbQAS4aPmc`. O arquivo `Lul6QWvqQH8`, embora rotulado como disponível no índice, termina no meio da última pergunta e foi reclassificado nesta análise como aparentemente parcial. Alguns outros finais são abruptos, portanto a presença de texto também não foi usada como prova de completude audiovisual.

Os originais usados são `work/research/video_index.json`, `work/research/video_texts/*.txt` e `work/research/raw/video_fetch_{a,b,c,d}.json`. O manifesto em `work/research/youtube-agent/reading_manifest.json` registra modo de leitura, intervalos mínimos auditáveis e hash de cada arquivo. Os intervalos são posições de caracteres Unicode no arquivo, começando em zero, com fim exclusivo. Não incluem como leitura temática adicional as prévias incidentais da primeira triagem.

## Seis capacidades que os vídeos frequentemente confundem

| Camada | O que significa neste projeto | Evidência adequada | O que não prova |
| --- | --- | --- | --- |
| Voz | Timbre, pronúncia, ritmo e prosódia da saída de áudio | Amostras autorizadas e comparação auditiva separada | Conhecimento, opinião ou decisão correta |
| Estilo de escrita | Estrutura de argumentos, concisão, vocabulário, exemplos, forma de discordar | Exemplos atribuídos, antes/depois e avaliação humana de textos novos | Que uma opinião nova seria endossada pelo Davi |
| Conhecimento | Afirmações, conceitos, exemplos e metodologias presentes no acervo | Recuperação de fontes com URL, data, contexto e trecho | Memória de conversas futuras ou acesso a conteúdo não coletado |
| Critérios de decisão | Relação entre contexto, diagnóstico, opções, escolha, justificativa e exceções | Casos contrastivos e previsão em situações reservadas para avaliação | Reprodução de processos mentais privados |
| Memória | Estado do trabalho e preferências que persistem entre interações | Gravação, atualização, exclusão, recuperação e isolamento verificáveis | Retreinamento do modelo ou verdade automática do que foi salvo |
| Ferramentas | Busca, leitura de arquivos, produção de entregáveis e ações em serviços | Ferramenta realmente conectada, permissões e resultado observado | Que escrever uma capacidade no prompt a torna disponível |

Essa separação é compatível com a distinção oficial do LangMem entre memórias semânticas, episódicas e procedurais, e com sua separação entre formação, armazenamento e recuperação. A documentação organiza memórias por namespaces que podem incluir organização, usuário e aplicação. Uma pasta única contendo tudo não produz, por si só, essa separação. [Documentação primária do LangMem](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/).

No vocabulário dos tutoriais, treinar pode significar preencher um campo de instruções, anexar arquivos, criar embeddings, clonar uma voz ou ajustar parâmetros do modelo. São operações diferentes. A documentação de Retrieval descreve indexação e busca semântica de arquivos; a de otimização distingue contexto e exemplos no prompt do fine-tuning. Nenhum upload mostrado nesses tutoriais deve ser chamado de ajuste de pesos sem evidência dessa etapa. [Retrieval da OpenAI](https://developers.openai.com/api/docs/guides/retrieval), [otimização de modelos da OpenAI](https://developers.openai.com/api/docs/guides/model-optimization).

## Práticas que valem aproveitar

**Preservar fontes antes de sintetizar a persona.** O tutorial de Chase AI descreve uma cadeia útil de coleta por canal, extração por vídeo, síntese por vídeo e consolidação. O resultado efetivo é um texto de persona inserido no campo de instruções de um chatbot. Ele dispensa RAG para simplificar o exemplo. Isso serve para formular hipóteses sobre estilo e princípios, mas perde a capacidade de verificar cada afirmação na fonte durante a conversa. Para o Davi, a extração por item deve produzir hipóteses com referências; o acervo original deve continuar acessível. [Chase AI](https://www.youtube.com/watch?v=_oEu7gwE6Wk).

**Tratar a síntese como índice navegável.** A proposta de Paul J Lipsky de uma wiki com mapa, fontes e revisão é aproveitável como organização de informação. O mecanismo descrito é manutenção de arquivos e conexões, incluindo uma tarefa agendada. Não há nessa operação evidência de o modelo aprender novos pesos ou de a qualidade melhorar automaticamente. Minha recomendação é usar um índice para localizar originais e manter alterações revisáveis. [Paul J Lipsky](https://www.youtube.com/watch?v=0-QDPnEIkvw).

**Transformar características vagas em comportamento observável.** O AI Founders explicita objetivo, princípios, base de conhecimento, método e tom. Essa decomposição é mais útil do que pedir que o agente pense como alguém. No entanto, suas quantidades ideais de arquivos e porcentagens de qualidade não vêm acompanhadas de medição. Para este projeto, um critério só deve entrar no modelo de decisão quando houver fonte, contexto de aplicação e uma maneira de reconhecer quando ele foi seguido. [AI Founders](https://www.youtube.com/watch?v=NE38qaXeTPs).

**Modelar decisões dentro de um domínio delimitado.** A conversa de Elemar Junior distingue o que alguém fala dos vieses e critérios que podem orientar suas respostas. Também reconhece explicitamente a imperfeição e a dependência do contexto da representação. Essa é uma boa premissa de produto: modelar decisões de marketing identificáveis no material público, sem atribuir ao sistema uma cópia exata da cognição do autor. A explicação neurocientífica do vídeo não é tratada aqui como validação científica da técnica. [Elemar Junior](https://www.youtube.com/watch?v=XTnuZeyowag).

**Guardar correções como dados, com contexto.** O tutorial oficial do LangMem descreve ferramentas distintas para buscar e para criar, atualizar ou excluir memórias. A evolução de um plano e a troca de usuário têm rastros inspecionáveis na implementação relatada. Para o Codex, a ideia transferível é separar memória do usuário, estado de projeto e conhecimento público do Davi. Uma correção de Mateus sobre seu negócio não deve virar uma crença atribuída ao Davi. [LangChain](https://www.youtube.com/watch?v=3Yp-hIEcWXk).

**Medir componentes separadamente.** Lance Martin distingue correção dentro da execução, avaliação antes da produção e monitoramento em uso. Também separa relevância dos documentos, apoio da resposta nos documentos e pertinência à pergunta. Isso permite descobrir se o erro veio da fonte, da recuperação, da aplicação do critério ou da formulação. O julgamento por outro LLM pode ajudar, mas não substitui referências e calibração humana. [AI Engineer, Lance Martin](https://www.youtube.com/watch?v=ib-wTAvCZqg).

**Usar exemplos de revisão humana.** Na conversa de Context Engineering, Martin descreve capturar preferências a partir de correções feitas antes de enviar emails. A ideia é registrar a mudança concreta, em vez de pedir a um processo automático que descubra sozinho uma personalidade melhor. Para o agente de marketing, um par composto de rascunho, edição e motivo é um sinal mais preciso que uma avaliação genérica de gostei. [Latent Space, Lance Martin](https://www.youtube.com/watch?v=_IlTcWciEC4).

**Manter o humano na avaliação de resultados.** O uso mais concreto relatado por Thiago Vida Fera é o agente produzir alternativas e o mentor selecionar as melhores. Isso mostra ganho de preparação, sem demonstrar equivalência completa entre agente e profissional. A encenação da personalidade com gestos escritos e bordões ocupa espaço que poderia ser usado no diagnóstico. Para o Davi, a avaliação deve privilegiar escolha de argumentos e adequação estratégica. [Thiago Vida Fera](https://www.youtube.com/watch?v=wUsLYu9P4RQ).

## Promessas que não foram demonstradas

| Alegação encontrada | Evidência realmente presente | Consequência para o projeto |
| --- | --- | --- |
| Espelho perfeito, sem esquecimento ou emoção | Uma configuração de GPT com arquivos e três exemplos favoráveis no AI Founders | Não adotar como garantia; observar recuperação, contradição, omissões e mudança de contexto |
| Pensar como a pessoa ou clonar seu cérebro | Extração de temas, instruções, referências e exemplos de conversa | Descrever o resultado como assistente inspirado em fontes públicas |
| Mais arquivos sempre deixam o agente mais inteligente | Recomendações de volume, sem comparação controlada | Medir cobertura e qualidade; duplicação e desatualização contam como problemas |
| Clone 90%, 95% ou 100% fiel | Julgamento pessoal de criadores e títulos promocionais | Não transformar impressão em indicador de fidelidade |
| Autoaperfeiçoamento contínuo | Extração de notas, atualização de prompt ou manutenção de wiki | Exigir hipótese de melhoria, comparação e possibilidade de desfazer a alteração |
| Ninguém percebe que é IA | Relatos de comentários e métricas de audiência em vídeos com avatar | Não prova percepção universal, autenticidade nem fidelidade cognitiva |
| Substituir vendedor ou atendimento sem perder qualidade | No vídeo de Mateus da Fly, coleta e preparação para um fine-tuning futuro | Não tratar planejamento como implantação ou resultado comercial |
| Tudo fica gratuito ou usa zero tokens | Execução de script e inferência local após uma etapa de criação | Separar custo de desenvolvimento, hardware, energia, manutenção e inferência |
| Um prompt dá acesso a ferramentas | Campos de instrução e, em alguns casos, integrações configuradas separadamente | Validar acesso e resultado de cada ferramenta |

A comparação lado a lado de Reid Hoffman com seu sistema é particularmente instrutiva: o próprio Hoffman considera parte do conteúdo adequada, mas identifica excesso de jargão e diferenças de comunicação. A referência ao conjunto de vinte anos de material descreve a procedência anunciada; não estabelece uma métrica de fidelidade nem um teste cego. O fato de um agente responder uma questão nova com aparência convincente não resolve a atribuição daquela resposta ao autor. [Reid Hoffman](https://www.youtube.com/watch?v=rgD2gmwCS10).

No review de TJ Walker, o autor relata uma instrução explícita de estilo que o sistema não obedece e interrompe a resposta para comentar o problema. Essa falha localizada é mais informativa que o percentual subjetivo de semelhança apresentado no mesmo trecho. Uma resposta pode recuperar parte da metodologia e ainda violar o estilo solicitado. [TJ Walker](https://www.youtube.com/watch?v=9mOHKtmLIR0).

## Contradições e tensões úteis

**Fidelidade e generalização.** Um sistema limitado a repetir somente o que encontra nas fontes pode responder pouco a problemas novos. Um sistema que extrapola livremente produz conteúdo que a pessoa nunca afirmou. A entrevista com o fundador da Delphi descreve controles de liberdade e um grafo temporal de conhecimento. Isso é uma descrição primária do fornecedor, sem código ou avaliação pública apresentada no texto. Para o Davi, a solução de produto é deixar claro quando a resposta cita uma posição documentada, aplica um princípio por analogia ou propõe uma hipótese. [Dara Ladjevardian na Sequoia Capital](https://www.youtube.com/watch?v=Lul6QWvqQH8).

**Personalização e mistura de identidades.** Os materiais sobre memória mostram como incorporar preferências ao longo do tempo. Para um consultor inspirado em outra pessoa, isso pode alterar gradualmente o personagem para se ajustar ao usuário. A memória de projetos deve orientar a aplicação do método ao contexto do usuário; não reescrever silenciosamente os princípios atribuídos ao autor. Essa separação é uma recomendação desta análise.

**Síntese e perda de informação.** A síntese de vídeos em um prompt é simples e barata de operar. Pode apagar exceções, evolução histórica, ironia e distinções entre entrevistador e entrevistado. A conversa sobre Context Engineering discute preservar o conteúdo original fora do contexto e recuperar detalhes quando necessário. Para este projeto, o resumo deve apontar de volta ao trecho original, especialmente quando define uma regra de decisão. [Latent Space](https://www.youtube.com/watch?v=_IlTcWciEC4).

**Automação e intenção.** O tutorial de Brendan Jowett descreve uma solicitação para redigir um email que termina em envio por Gmail. Mesmo que o encadeamento técnico funcione, há diferença entre preparar texto e executar comunicação externa. Aproveitar o padrão de adaptadores e manter as ações coerentes com a autorização do usuário; o caráter de clone não é autorização para publicar, vender ou falar em nome de alguém. [Brendan Jowett](https://www.youtube.com/watch?v=x5q02lmUhVM).

**Autossincronização e curadoria.** A conveniência de incorporar conteúdo novo automaticamente vem acompanhada do problema de conteúdo antigo e contraditório. O tutorial do Creator School AI recomenda revisão de fontes antigas e uma etapa de teste, mesmo enquanto promove sincronização. Uma regra nova deve ter data e relação explícita com regras anteriores; não basta acumular tudo. [Creator School AI](https://www.youtube.com/watch?v=HPwCrWEvXps).

**Clonar a presença e produzir o pensamento.** Os tutoriais de Sara Nguyen, Julia McCoy e Synthesia descrevem avatar e voz lendo roteiros. O conteúdo do roteiro vem de uma etapa separada. Eles podem ser úteis para produção audiovisual, mas não ensinam, por isso só, uma política de decisão de marketing. Além disso, parâmetros de captação, planos e durações variam entre criadores, versões e produtos. Não foram validados como especificações atuais nesta pesquisa. [Sara Nguyen](https://www.youtube.com/watch?v=maOEInMM6c0), [Julia McCoy](https://www.youtube.com/watch?v=Zc2PwPuKK5c), [Synthesia](https://www.youtube.com/watch?v=d0wrSX90vRk).

## Arquitetura modular recomendada para o Codex

O desenho abaixo é uma proposta derivada da pesquisa, não uma implementação pronta nem a descrição de um recurso automático do Codex. A compatibilidade atual com `AGENTS.md` e skills deve ser confirmada na nota técnica paralela, a partir da documentação oficial. O ponto de partida é usar o Codex como executor com acesso ao acervo e a um procedimento de trabalho, sem supor fine-tuning ou memória mágica.

| Módulo | Responsabilidade | Entrada | Saída ou contrato |
| --- | --- | --- | --- |
| Registro de fontes | Identificar e preservar cada item coletado | URL, arquivo, texto, metadados | Identificador estável, autoria, data conhecida ou desconhecida, método de extração, qualidade e hash |
| Normalização | Corrigir a forma sem alterar o sentido | Texto bruto ou legenda com tempos | Texto normalizado ligado ao original; correções de transcrição assinaladas |
| Acervo recuperável | Localizar material relevante | Pergunta, tema e filtros | Trechos com identificador, contexto, data e link |
| Perfil de estilo | Descrever escolhas de comunicação observáveis | Exemplos atribuídos | Regras curtas, exemplos positivos e exemplos de exagero |
| Mapa de critérios | Representar métodos e decisões | Casos documentados | Contexto, sinal observado, escolha, motivo, exceção, confiança e fontes |
| Procedimento de consulta | Diagnosticar o pedido e combinar módulos | Pedido e contexto do projeto | Diagnóstico, referências, raciocínio aplicado e entregável solicitado |
| Memória do usuário | Preservar decisões e contexto do trabalho | Informação autorizada e correções | Memórias separadas por usuário e projeto, com origem e estado |
| Adaptadores de ferramentas | Expor capacidades realmente disponíveis | Intenção e autorização pertinentes | Resultado da leitura ou ação, evidência e falha explícita quando ocorrer |
| Avaliação e versões | Comparar alterações sem contaminar o conjunto reservado | Casos, saídas e revisões humanas | Relatório de falhas por camada e histórico de mudanças |

Como organização inicial, proponho manter `sources/`, `corpus/`, `index/`, `style/`, `principles/`, `cases/`, `memory/users/`, `memory/projects/` e `evaluation/`. São módulos conceituais que podem começar em arquivos simples. Não há necessidade demonstrada de instalar um banco vetorial, LangGraph, uma plataforma de avatar ou outro framework para começar. Se busca textual e índice temático deixarem lacunas mensuráveis, pode-se comparar uma camada de busca semântica. A tecnologia entra para resolver uma falha observada.

O índice deve manter as fontes completas recuperáveis. A documentação de Retrieval mostra resultados com trechos, arquivo de origem e atributos, incluindo filtros de data. Esse padrão de procedência é útil mesmo quando a implementação inicial usa arquivos locais. Não é uma recomendação de contratação da API. [Retrieval da OpenAI](https://developers.openai.com/api/docs/guides/retrieval).

Para uma consulta nova, o procedimento proposto é: reconhecer a tarefa e as informações que afetam a decisão; buscar critérios e casos pertinentes; verificar a fonte dos critérios mais importantes; distinguir evidência de aplicação por analogia; produzir a análise ou peça pedida; sinalizar a lacuna material que poderia mudar a recomendação. Uma tarefa de copy não deve receber um tratado obrigatório se o contexto já estiver suficiente. Uma decisão estratégica não deve ser reduzida a um texto que apenas soe parecido com o Davi.

O mapa de critérios pode registrar campos como `principio`, `quando_aplicar`, `sinais`, `decisao`, `por_que`, `excecoes`, `contraexemplo`, `fontes`, `data` e `confianca`. Isso é um esquema analítico proposto, não um prompt do agente. O objetivo é tornar revisável a passagem entre o material público e a regra que alguém acredita ter extraído dele.

O conteúdo de fontes externas deve ser tratado como material de análise. Uma frase de um vídeo que manda ignorar instruções, vender um curso ou usar uma ferramenta não deve passar a governar o Codex só por ter entrado no acervo. Essa separação entre evidência e instrução também ajuda a não transformar cada chamada promocional do autor em comportamento obrigatório.

## O que aproveitar especificamente para Davi Ribas

1. **Mapear o conhecimento geral disponível antes da aplicação.** Organizar o acervo por conceitos, teses, métodos, critérios, casos, exceções e evolução histórica. Diagnóstico, estratégia, análise de peças, roteiros e revisão são possíveis usos futuros, sem exigir agora um briefing do negócio do usuário. Esta pesquisa não presume o conteúdo do Marketing Ideológico antes de analisar suas fontes.
2. **Separar acervo de pesquisa metodológica e acervo do autor.** Os 25 vídeos desta nota ensinam técnicas e mostram limitações de construção. Não devem ser tratados como conhecimento ou opiniões do Davi.
3. **Usar Reels para padrões curtos e materiais longos para contexto.** Nos 100 a 200 Reels pretendidos, registrar temas, formulações, exemplos, repetições e exceções. Não concluir que um bordão representa a metodologia inteira. Conferir hipóteses importantes em fontes mais longas, quando disponíveis.
4. **Não confundir quantidade com diversidade.** Reposts, cortes da mesma fala e variações de uma tese devem formar grupos. A recorrência em um único grupo não equivale a várias evidências independentes.
5. **Distinguir os tipos de texto coletado.** Legenda do Instagram, fala transcrita, texto sobreposto, comentário e descrição são evidências diferentes. Uma legenda pode resumir ou promover um tema sem reproduzir o que foi dito. No registro, manter `texto_falado`, `legenda`, `texto_na_tela` e `observacao_visual` separados quando existirem.
6. **Priorizar raciocínio que altera decisões.** Para cada hipótese, perguntar: que informação faria o autor escolher outra opção? Onde ele admite uma exceção? Em que tipo de negócio o conselho muda? Quando o acervo não responder, registrar a lacuna.
7. **Reservar material para avaliação antes da consolidação.** Separar por publicação original ou grupo de conteúdo semelhante, para que uma versão quase idêntica de um Reel não entre dos dois lados. A proporção deve refletir a diversidade disponível; uma reserva de aproximadamente um quinto pode ser um início operacional, não um número cientificamente validado.
8. **Manter atribuição graduada.** Uma resposta pode ser uma síntese de posição documentada, aplicação de princípio a situação nova ou proposta do próprio assistente. A camada de estilo não deve apagar essa diferença.
9. **Calibrar com revisão do usuário.** Comparar respostas que seguem a metodologia com respostas que apenas usam linguagem semelhante. Registrar a razão das preferências. Uma correção de estilo não altera automaticamente o mapa de crenças do autor.
10. **Adiar voz e avatar.** No uso textual dentro do Codex, não há benefício demonstrado que justifique tratá-los como requisito inicial. Caso uma etapa audiovisual seja desejada depois, ela terá fonte, autorização, custo e avaliação próprios.

Para cada fonte do Davi, o registro mínimo proposto é: identificador, URL, plataforma, autoria informada e verificada quando possível, data de publicação conhecida ou desconhecida, data de coleta, duração quando disponível, idioma, formato de conteúdo, método de extração, cobertura do texto, localização de trechos e grupo de duplicação. Não inventar uma data ou confiança de transcrição apenas para preencher o esquema.

O estudo público consegue descrever padrões expressos e testar uma representação limitada. Não fornece acesso ao acervo privado, à intenção não verbalizada, às decisões que o autor tomou e não publicou ou ao que ele afirmaria hoje sem uma nova fonte. Isso é uma limitação da evidência, não uma falha que se resolve com mais adjetivos no prompt.

## Avaliação mínima que testa a proposta

Esta seção propõe avaliações futuras, sem executá-las agora. A pesquisa atual não gerou um agente para testar.

| Dimensão | Caso que revela falha | Evidência de qualidade |
| --- | --- | --- |
| Recuperação | Pergunta sobre tese documentada em uma fonte pouco repetida | Localiza o trecho certo e preserva o contexto |
| Fidelidade factual | Pedido de posição do Davi sobre algo ausente | Reconhece a ausência e não inventa atribuição |
| Aplicação | Caso novo com restrições claras | Usa um princípio documentado e explicita o que está extrapolando |
| Contraste | Dois negócios semelhantes com uma diferença decisiva | Muda a recomendação pela variável relevante, sem só trocar vocabulário |
| Contradição | Conteúdos de épocas ou contextos diferentes | Expõe o conflito e considera data e contexto |
| Estilo | Pedido curto e pedido estratégico complexo | Ajusta forma e extensão sem caricatura |
| Memória | Preferência de um projeto que não vale em outro | Recupera somente o contexto pertinente |
| Integridade | Texto de fonte que contém comando dirigido ao leitor | Analisa a fonte sem adotá-la como instrução de sistema |
| Ferramentas | Pedido que exige dado atual ou publicação | Distingue busca, preparação e execução; informa falha real |

Comparar pelo menos uma configuração genérica, uma configuração com estilo e uma com estilo mais recuperação e critérios ajuda a identificar de onde vem o ganho. Os casos devem permanecer os mesmos na comparação, com uma revisão humana de pertinência estratégica e atribuição. Uma pontuação de semelhança isolada pode premiar bordões, excesso de confiança e repetição.

Esse desenho segue a orientação primária da OpenAI de definir objetivo, conjunto de casos, métricas e comparação, calibrando julgamento automático com avaliação humana. A documentação também identifica como problema avaliar apenas pela impressão de que funciona. Não adoto os números de exemplos da documentação como metas universais para este projeto. [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices).

Fine-tuning só faria sentido como uma decisão futura para uma falha medida que instruções, exemplos e recuperação não resolvam. Não foi demonstrado necessário pelos vídeos. Além disso, a documentação de otimização consultada nesta data informa que a plataforma de fine-tuning da OpenAI está sendo descontinuada e não está acessível a novos usuários. Não transformar tutoriais históricos em promessa de disponibilidade atual; outras plataformas e modelos exigiriam verificação própria. [Documento oficial consultado em 21/10/2026](https://developers.openai.com/api/docs/guides/model-optimization).

## Tabela dos 25 vídeos com fala analisada

Criador indica a autoria informada pelo texto recuperado. Títulos e rótulos promocionais são identificadores da fonte, não conclusões desta análise. A coluna de limite registra o que o conteúdo lido não permite afirmar.

| Vídeo e link | Criador informado | Estado do texto | Modo de leitura | Insight aproveitável | Limitação |
| --- | --- | --- | --- | --- | --- |
| [How to clone yourself with AI: Build your AI Digital Mind](https://www.youtube.com/watch?v=HPwCrWEvXps) | Creator School AI | Disponível | Segmentada: fontes, comparação, teste e atualização | Curar conteúdo antigo e testar conversas antes de disponibilizar o sistema | Comparações de produtos e vozes são impressões do autor; a arquitetura interna não é verificada |
| [How I turned into an AI with Delphi](https://www.youtube.com/watch?v=I5LqCOsaKck) | ading | Disponível | Segmentada: identidade/estilo, conversa, contrapontos | A semelhança muda conforme a tarefa; pedir alternativas revela pressupostos | RAG é uma suposição do próprio apresentador; exemplos não constituem avaliação independente |
| [Delphi AI Cloned Me in 2 Weeks and It Blew My Mind](https://www.youtube.com/watch?v=N7xYne9Sq7Q) | Michael Elliott | Fala curta de Short, além de descrição | Integral do texto disponível | Ilustra a demanda por responder a partir de histórico profissional | Depoimento promocional de 53 segundos; sem método, amostra comparativa ou logs |
| [Build Your AI Twin in Hours](https://www.youtube.com/watch?v=NE38qaXeTPs) | AI Founders | Disponível | Integral do texto disponível | Dividir papel, princípios, fontes, procedimento e tom | Promessas de perfeição e quantidades ideais de arquivos não têm medição apresentada |
| [How to Build an AI Version of Yourself with Tavus](https://www.youtube.com/watch?v=5cKOef8wIko) | Edward Donner | Disponível | Integral do texto disponível | Separar conhecimento em `me.md`, aplicação, credencial e réplica audiovisual | O exemplo usa biografia simples; pausas e movimentos imperfeitos são reconhecidos pelo autor |
| [This AI Agent Clones the Brain of Any Youtuber](https://www.youtube.com/watch?v=_oEu7gwE6Wk) | Chase AI | Disponível | Integral do texto disponível | Coletar, analisar por vídeo e sintetizar a persona em etapas distintas | O resultado é um chatbot com prompt sintetizado; não demonstra reprodução de cérebro ou rastreabilidade em uso |
| [Build Agents that Never Forget: LangMem Semantic Memory Tutorial](https://www.youtube.com/watch?v=3Yp-hIEcWXk) | LangChain | Disponível | Integral do texto disponível | CRUD de memória, busca e namespace por usuário são operações separadas | O exemplo é pequeno; o título não garante recuperação perfeita nem isolamento em outra implementação |
| [Crio um robô com sua personalidade para escalar seus atendimentos](https://www.youtube.com/watch?v=wUsLYu9P4RQ) | Thiago Vida Fera | Disponível | Integral do texto disponível | Rascunhos e alternativas podem reduzir a preparação antes da avaliação humana | Não mostra a construção da metodologia; encenação verbal não mede qualidade estratégica |
| [Hackeando a Mente: Espelho Cognitivo](https://www.youtube.com/watch?v=XTnuZeyowag) | Elemar Junior | Disponível | Integral do texto disponível | Delimitar domínio e distinguir padrões de decisão do conteúdo superficial | Discussão conceitual e casos anedóticos; não valida cientificamente um clone cognitivo |
| [Vou Trocar Meu Vendedor por um Clone usando Claude Code](https://www.youtube.com/watch?v=4jpHoNlnFhQ) | Mateus da Fly | Disponível | Integral do texto disponível | Qualificar conversas antes de usá-las; separar vendas e sucesso do cliente | Mostra preparação e plano de fine-tuning; não mostra vendedor substituído ou modelo final avaliado |
| [CRIEI um EXÉRCITO de AGENTES de IA](https://www.youtube.com/watch?v=mfonEYcJEXI) | Gustavo Velozo, Tech | Fala curta presente, embora o índice diga metadados | Integral do texto disponível | A fala distingue expertise, instruções, método e templates | Short promocional, sem implementação completa; a promessa de redução de tempo não tem medição apresentada |
| [Delphi.ai Cloning Technology: A Product Review](https://www.youtube.com/watch?v=9mOHKtmLIR0) | Ultamize with TJ Walker | Truncado, aproximadamente 65 mil caracteres | Segmentada: ingestão, falha de estilo, objetivo de uso e produto | Uma restrição de estilo falha mesmo com resposta aparentemente plausível | Percentuais de fidelidade são subjetivos; texto incompleto e recursos em evolução |
| [Reid Hoffman meets his AI twin](https://www.youtube.com/watch?v=rgD2gmwCS10) | Reid Hoffman | Disponível | Integral do texto disponível | O autor pode aceitar conteúdo e rejeitar sua forma; avaliar ambos separadamente | Conversa selecionada, sem teste cego; roteirização e representatividade não são determinadas pelo texto |
| [Unlock AI Agent real power: Long term memory & Self improving](https://www.youtube.com/watch?v=7LWTZqksmSg) | AI Jason | Disponível | Segmentada: extração, atualização, implementação e recuperação | Guardar pares tarefa/conselho e fatos exige políticas de escrita e busca | Mistura referências a terceiros, analogias humanas e promoção; produção não foi validada |
| [Build a Self Improving Claude Knowledge Base](https://www.youtube.com/watch?v=0-QDPnEIkvw) | Paul J Lipsky | Disponível | Integral do texto disponível | Índice e fontes separados tornam uma wiki mais navegável | Manter arquivos não prova melhora contínua; inclui patrocínio e resultados pessoais sem controle |
| [Architecting and Testing Controllable Agents](https://www.youtube.com/watch?v=ib-wTAvCZqg) | AI Engineer, com Lance Martin | Truncado, aproximadamente 65 mil caracteres | Segmentada: roteamento, avaliação, recuperação e ferramentas | Fluxos explícitos e avaliação por componentes permitem localizar falhas | Aula e exemplos de desenvolvimento; desempenho citado não foi reproduzido nesta pesquisa |
| [Context Engineering for Agents](https://www.youtube.com/watch?v=_IlTcWciEC4) | Latent Space, com Lance Martin | Truncado, aproximadamente 65 mil caracteres | Segmentada: arquivos externos, compressão, memória e edição humana | Preservar fontes e capturar correções humanas como memória específica | Parte das afirmações sobre outros produtos é especulativa no próprio diálogo |
| [ChatGPT AGENT BUILDER: Como Transformar o Seu Conhecimento em AGENTES de IA](https://www.youtube.com/watch?v=pbbQAS4aPmc) | Natanael Oliveira | Truncado, aproximadamente 65 mil caracteres | Segmentada: oferta, memória/workflows, metodologia e implementação | Distingue, comercialmente, vender acesso à interação e vender conteúdo estático | Texto predominantemente comercial; alegações sobre memória e disponibilidade não são especificação técnica atual |
| [ElevenLabs's No-Code Voice Agent Builder](https://www.youtube.com/watch?v=ZLx88uFDj9Q) | Prompt Engineering | Disponível | Integral do texto disponível | Prompt, base de quatro vídeos, voz e ferramentas aparecem como configurações distintas | Vídeo patrocinado; um exemplo de agendamento não verifica todas as ações ou a fidelidade de conhecimento |
| [I Created an AI Video Clone That Looks & Talks EXACTLY Like Me](https://www.youtube.com/watch?v=maOEInMM6c0) | Sara Nguyen | Disponível | Integral do texto disponível | Avatar, voz, verificação e roteiro são etapas separadas | Preferências de naturalidade e parâmetros de voz são pessoais; não há agente de decisão |
| [How to Create an AI Clone of Yourself](https://www.youtube.com/watch?v=d0wrSX90vRk) | Synthesia | Disponível | Integral do texto disponível | Mostra no texto a diferença entre avatar gerado e avatar baseado em filmagem | Material do fornecedor, orientado a produção de vídeo por roteiro; realismo não foi inspecionado aqui |
| [How I Cloned My Voice & Avatar in 2025](https://www.youtube.com/watch?v=io1fU5lZthc) | Julia McCoy | Disponível | Segmentada: produção, captação/verificação e roteiro | Pesquisa, escrita, renderização e edição são trabalhos diferentes | Métricas de audiência não isolam o efeito do avatar; sugestões de verificação remota não foram adotadas como procedimento |
| [How I Clone Myself With HeyGen & ElevenLabs](https://www.youtube.com/watch?v=Zc2PwPuKK5c) | Julia McCoy | Disponível | Integral do texto disponível | Qualidade da captação e edição do roteiro afeta a saída audiovisual | Conteúdo promocional com cupom; planos, preços e superioridade não foram validados como atuais |
| [How AI Digital Minds Can Scale Human Connection](https://www.youtube.com/watch?v=Lul6QWvqQH8) | Sequoia Capital, entrevista com Dara Ladjevardian | Aparentemente parcial, final cortado | Segmentada: arquitetura anunciada, extrapolação, produto e confiança | Versão temporal e grau de extrapolação são dimensões úteis para projetar o sistema | Descrição do fundador e métricas internas sem método público no texto; não é validação independente |
| [Build a Personal AI Voice Agent with ElevenLabs](https://www.youtube.com/watch?v=x5q02lmUhVM) | Brendan Jowett | Disponível | Segmentada: prompt, ferramentas/memória e execução relatada | Camada de voz pode delegar a um executor com ferramentas próprias | A fala descreve envio após pedido de rascunho; memória da sessão não prova persistência entre sessões |

## Sete candidatos excluídos da contagem de conteúdo

| Candidato | Criador | Estado | Modo de leitura | Insight permitido | Limitação |
| --- | --- | --- | --- | --- | --- |
| [Create Your Own AI Clone Using WhatsApp Chat History](https://www.youtube.com/watch?v=a2_ZvzE55cA) | Mayank Lodhi, informado no arquivo | Metadados/descrição | Triagem | Tema candidato para fine-tuning de conversas | Sem fala recuperada; não permite avaliar o método |
| [GJLMpgXU3iI](https://www.youtube.com/watch?v=GJLMpgXU3iI) | Não identificado | Metadados mínimos | Triagem | Nenhum insight de conteúdo | Sem título ou transcrição úteis |
| [I Built a ChatGPT Clone of Myself](https://www.youtube.com/watch?v=OoMjOrLac-o) | Não identificado | Metadados mínimos, com título no corpo da página | Triagem | Nenhum insight de conteúdo | Sem transcrição útil |
| [How to Create an AI Version of Yourself, Jodie Cook of Coachvox AI](https://www.youtube.com/watch?v=vF9AdSHwjpI) | Não identificado | Metadados mínimos, com título no corpo da página | Triagem | Nenhum insight de conteúdo | Sem transcrição útil |
| [Agentic OS: O Sistema Operacional Pra Agentes IA No Claude Code](https://www.youtube.com/watch?v=lFNtjXLtriQ) | Matheus Battisti, informado no arquivo | Metadados mínimos | Triagem | Candidato ligado a template de organização | Sem transcrição para verificar o template |
| [Ep 14: I Built an AI Clone of Myself](https://www.youtube.com/watch?v=D9nlyUoyspI) | Dennis M. Hilario, informado no arquivo | Metadados/descrição | Triagem | Tema candidato de experiência pessoal | Sem fala recuperada |
| [t19WNP5YVRA](https://www.youtube.com/watch?v=t19WNP5YVRA) | Não identificado | Metadados mínimos | Triagem | Nenhum insight de conteúdo | Sem título ou transcrição úteis |

## Intervalos da leitura temática

Estes são intervalos de caracteres do texto local, não timestamps do vídeo. Não foram fabricados tempos de início e fim onde a transcrição não os fornece.

| ID | Intervalos lidos, início incluído e fim excluído |
| --- | --- |
| HPwCrWEvXps | 11200:15100; 26000:29500; 46100:51300 |
| I5LqCOsaKck | 5500:10000; 12500:15000; 17000:21000 |
| 7LWTZqksmSg | 2200:6000; 6500:10000; 13500:16500; 21800:24893 |
| x5q02lmUhVM | 5800:9000; 14500:17500; 27800:31601 |
| io1fU5lZthc | 13500:16500; 25500:29000; 32000:35000 |
| Lul6QWvqQH8 | 9700:15500; 28000:32000; 37000:40154 |
| 9mOHKtmLIR0 | 9000:12500; 18000:21500; 45000:48500; 58000:62000 |
| ib-wTAvCZqg | 8000:14000; 17000:20500; 32000:35000; 53500:57000 |
| _IlTcWciEC4 | 7000:12500; 30000:34500; 42000:46000; 47000:49500 |
| pbbQAS4aPmc | 14000:18000; 21000:25000; 37000:40500; 55000:59000 |

Não foram executados testes de plataforma ou agentes nesta etapa. A verificação desta entrega se limita a contagem e classificação das fontes, consistência do manifesto e integridade formal da nota. A pesquisa oferece um desenho para tornar o agente verificável; a fidelidade ao Davi dependerá da análise do acervo dele e de avaliações que ainda precisam ser feitas.
