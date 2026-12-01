---
id: "dr-pesquisa-reddit"
type: "concept"
status: "active"
area: "marca"
created: "2026-10-21"
updated: "2026-10-21"
sensitivity: "internal"
sources: ["`SISTEMA/skills/conteudo/davi-ribas/davi-ribas/brutos/pesquisa/notes/reddit-analysis`", "[[SISTEMA/skills/conteudo/davi-ribas/davi-ribas/referencias/indice]]"]
confidence: "medium"
review_after: null
---
# Reddit: clones de conhecimento, raciocínio e estilo

Registro da pesquisa de construção de agentes. As opiniões destes autores não são ensinamentos de Davi Ribas. Os caminhos de trabalho citados no histórico foram preservados na captura original; os snapshots estão em brutos/pesquisa/.


Consulta em 21/10/2026. Escopo desta nota: pesquisa geral para orientar a organização do acervo público de Davi Ribas e uma futura base consultável no Codex. Não é um prompt do Davi, uma skill pronta, uma implementação nem uma estratégia para o negócio pessoal do usuário.

## Cobertura e procedência

Foram examinadas **38 threads únicas**, com leitura do post ou do conteúdo disponível do post, e **pelo menos 324 comentários completos de conteúdo**, distribuídos por **37 dessas threads**. Uma thread não tinha comentários. O número é um limite inferior conservador, somado na matriz abaixo. Trechos de comentários interrompidos, bots declarados, mensagens removidas sem conteúdo, cartões de posts relacionados, duplicações de leitura e anúncios evidentes não entram nessa soma. Alguns comentários muito breves são respostas humanas completas e entram na contagem; não constituem evidência técnica.

O acesso foi por **Exa e ferramenta web**, com cópias públicas renderizadas/indexadas do Reddit. Não houve leitura por sessão autenticada do Reddit. O diagnóstico do processo principal já havia identificado OpenCLI sem extensão conectada, ausência de rdt e CAPTCHA no navegador. A documentação local do Agent Reach e a referência social foram lidas antes de usar a rota de pesquisa. Não se tentou resolver CAPTCHA, fazer login ou instalar extensão.

Exa recuperou o post e 35 comentários de `18sscao`; três intervenções promocionais foram excluídas da contagem conservadora. Exa com URLs sem slug deu timeout. A ferramenta web com os links completos foi a rota estável para as demais páginas. A leitura não expandiu todos os botões de respostas ocultas. Portanto, esta nota **não equivale a um censo de todos os comentários existentes**.

Houve diferenças entre snapshots: `1pn85kn` e `1qupmeh` tinham corpo em uma cópia indexada e apareceram removidos pelos filtros do Reddit em uma leitura posterior; os comentários continuaram disponíveis. Em `1buwxuz`, o corpo atual estava apagado pelo autor, mas o seed indexado continha o texto anterior. Isso está explícito na matriz. Datas exatas vieram de metadados com horário do Exa ou do rodapé da thread; datas relativas de crawl não foram tratadas como data de publicação. Contagens de votos não foram usadas como medida de validade.

Os arquivos de suporte estão em `work/research/reddit-agent/`: `18sscao.md`, `web_open1.md` a `web_open13.md`, buscas `round1_*.md` e `search*.md`, `dates1.md` e `primary*.md`. São recortes de pesquisa, não exportações oficiais da API. O arquivo `comment_audit_auto.json` é uma extração auxiliar incompleta, não a autoridade das contagens, pois o HTML indexado varia e alguns nomes têm marcação diferente. A matriz foi revisada manualmente e usa mínimos conservadores.

## O que os relatos sustentam

### 1. Parecer com alguém, saber o que ele publicou e aplicar um método são capacidades diferentes

O caso mais instrutivo é [Gemma como clone de mensagens](https://www.reddit.com/r/unsloth/comments/1v841cn/i_tried_finetuning_gemma_to_clone_myself_but_i/). O autor relata 479 mil mensagens brutas, 13.409 sessões após limpeza e três épocas de QLoRA. O registro egípcio, o uso de emojis e as respostas curtas ficaram parecidos com os dele, enquanto a continuidade semântica falhava em conversas sobre trabalho. A descrição técnica foi explicitamente redigida por Claude para o autor. Não houve acesso ao dataset, aos logs completos ou reprodução independente; o valor é a descrição concreta da dissociação entre estilo e coerência.

Em [personal chatbot](https://www.reddit.com/r/LocalLLaMA/comments/1n81d1t/level_0_finetuned_my_first_personal_chatbot/), o modelo passa a apresentação sobre quem é o autor, mas inventa experiências ao responder perguntas gerais. Em [47 mil mensagens filtradas](https://www.reddit.com/r/LocalLLaMA/comments/1pn85kn/building_a_digital_me_which_models_dont_drift/), 2.400 exemplos selecionados não impediram respostas de assistente genérico; o autor diz que forçar brevidade reduziu a personalidade. São relatos, não comparações controladas entre modelos.

**Aplicação ao acervo do Davi:** medir recuperação de conceitos, relações entre princípios, exceções e atribuição correta antes de avaliar bordões ou cadência. Copiar vocabulário não valida a reconstrução do raciocínio. O objetivo atual é estruturar o conhecimento disponível, sem prometer acesso à mente, às intenções privadas ou a todas as decisões que ele tomaria.

### 2. O material bruto precisa conservar o contexto que explica a fala

Na discussão sobre [diários pessoais](https://www.reddit.com/r/LocalLLaMA/comments/17j1zcw/best_way_to_finetune_llm_based_on_daily_journals/), um participante aponta que exemplos de diário ensinam a continuar diários; isso não fornece, por si só, exemplos do tipo de interação desejada. Há propostas de gerar perguntas e respostas, mas divergência sobre quantos exemplos humanos seriam necessários para validar a transformação. Em [clone a partir de WhatsApp de grupo](https://www.reddit.com/r/LocalLLaMA/comments/1cbgvy7/how_to_clone_myself_based_on_years_of_a_whatsapp/), o debate inclui preservar o contexto dos interlocutores e evitar restringir o clone às conversas que só ocorrem com os mesmos amigos.

O comentário de `toothpastespiders` em [local LLM clone](https://www.reddit.com/r/LocalLLaMA/comments/1b0my66/how_can_i_make_a_local_llm_clone_of_myself/) recomenda representar a mesma fala por diferentes ângulos e explicar as circunstâncias que a originam. É uma experiência pessoal, sem avaliação disponível, mas chama atenção para uma lacuna real de documentação: a conclusão isolada não contém necessariamente suas condições de uso.

**Aplicação ao acervo:** cada Reel deve manter transcrição literal, URL, data quando disponível, identificador, timestamps, interlocutor, contexto do argumento e eventuais referências a uma sequência maior. Um segundo registro pode explicitar tese, mecanismo, exemplo, condição, objeção e exceção, sempre vinculado ao trecho de origem. Perguntas geradas para organizar esse conteúdo devem ser rotuladas como sintéticas. Não devem aparecer como entrevistas reais com o Davi nem como falas dele.

Uma centena de Reels sobre o mesmo bordão não equivale à cobertura de uma centena de conceitos. É melhor registrar cobertura temática, profundidade e repetições do que usar quantidade de arquivos como garantia de completude. Isso é uma inferência de organização a partir dos relatos, não um resultado experimental do Reddit.

### 3. Papéis e autores precisam permanecer separados

No [treino sobre escritos próprios](https://www.reddit.com/r/LocalLLaMA/comments/1bzczyc/trained_an_llm_on_my_own_writings_somewhat_funny/), o autor inverte os papéis de um export do ChatGPT para que o alvo de treino sejam as mensagens humanas, não as respostas do modelo. O [arquivo de configuração publicado](https://gist.github.com/e-p-armstrong/b85e13d044c47b0bfb60b61ad7daeefd) existe e foi inspecionado; isso confirma um artefato da implementação, não a fidelidade anunciada. Em [mimic one person](https://www.reddit.com/r/LocalLLaMA/comments/1opi34d/finetuning_a_chat_model_to_mimic_one_person/), participantes recomendam colocar o indivíduo de interesse no papel de saída e separar as outras falas.

Existe apoio técnico primário para a separação: o [SFT Trainer do TRL](https://huggingface.co/docs/trl/sft_trainer) documenta treino com perda apenas nas respostas do assistente, condicionado ao formato e ao chat template corretos. Logo, simplesmente reunir todas as falas no mesmo arquivo não é uma especificação suficiente de quem se quer representar.

**Aplicação ao acervo:** distinguir Davi, entrevistador, aluno, convidado, legenda editorial, comentário de Instagram e anotação do pesquisador. Um vídeo salvo no perfil dele não torna toda fala do vídeo autoria dele. Na base futura, memória do usuário, acervo do Davi e respostas produzidas pelo sistema devem ter procedências distintas.

### 4. A contaminação de identidade é um defeito observável, não só uma preocupação abstrata

Em [companion com SFT e DPO](https://www.reddit.com/r/LocalLLaMA/comments/1s1j85l/i_finetuned_qwen3527b_with_35k_examples_into_an/), o autor relata que a personagem passou a afirmar que tinha esposa porque o usuário mencionara a própria esposa. Também descreve memória dominada por uma categoria de conversa e um filtro para violações de fatos sobre a própria personagem. Não há dataset aberto nem validação das taxas anunciadas. Nos comentários, ele corrige a expressão “46k pares feitos à mão”: os pares eram gerados por um pipeline de pontuação cujos critérios foram desenhados manualmente.

Em [lições do clone de 65B](https://www.reddit.com/r/LocalLLaMA/comments/15bhh2j/lessons_learned_from_cloning_myself_into_an_ai/), o autor relata convites para encontros inexistentes e acontecimentos inventados. Seu dataset também absorveu mensagens em que ele falava sobre o próprio bot. Em [experimento com escrita pública](https://www.reddit.com/r/ArtificialInteligence/comments/1ge6f8h/personal_agent_digital_twin_experiment/), o problema declarado é saber quando o modelo põe palavras na boca da pessoa. O [repositório do projeto](https://github.com/ammonhaggerty/my-digital-twin) traz um exemplo de pergunta tendenciosa que provoca uma falsa história de vida, mesmo com instruções para permanecer no corpus.

**Aplicação ao acervo:** uma resposta futura precisa distinguir “Davi afirmou”, “síntese de vários trechos” e “aplicação inferida a um caso novo”. Informações sobre o usuário não podem se tornar biografia, crença ou caso do Davi. Textos gerados pelo sistema não devem voltar automaticamente ao acervo como fonte primária. Essa é uma regra de procedência do projeto; os relatos não demonstram uma taxa universal de contaminação.

### 5. RAG, contexto e fine-tuning aparecem como alternativas complementares, com resultados divergentes

Há sucesso subjetivo com few-shot e character cards em [AI chatbot clone](https://www.reddit.com/r/LocalLLaMA/comments/1jl0u7f/ai_chatbot_clone_of_myself/). O participante que escreve descrições de produto na [thread de Gemma](https://www.reddit.com/r/unsloth/comments/1v841cn/i_tried_finetuning_gemma_to_clone_myself_but_i/) diz ter melhorado com exemplos, extração de padrões, prompt de estilo e três rodadas de correções humanas, depois de RAG sozinho não funcionar bem. A sua estimativa de “90 a 95%” é pessoal, sem protocolo divulgado.

Há casos com treino efetivo e código, como [WhatsApp AI Clone](https://github.com/kinggongzilla/whatsapp-ai-clone). O README inspecionado descreve processamento, atribuição de papéis, QLoRA e inferência; também limita o exemplo a dois interlocutores e registra dificuldades com idiomas e formatos de exportação. Há casos em que RAG ingênuo dá resultados ruins, como [How to design a Digital Twin](https://www.reddit.com/r/LangChain/comments/1qjclu5/how_to_design_a_digital_twin/), que usa embeddings, Chroma e busca semântica, mas não recebeu comentários no snapshot. Em [voz como comportamento](https://www.reddit.com/r/POP_Agents/comments/1s1h46c/why_does_a_model_that_can_retrieve_everything/), a queixa é ter artigos relevantes no contexto e ainda receber prosa genérica.

O [artigo original de RAG](https://arxiv.org/abs/2005.11401) trata de combinar memória paramétrica com uma memória externa recuperável e de tarefas intensivas em conhecimento. Ele não é prova de clonagem de personalidade ou de raciocínio de uma pessoa.

**Decisão de pesquisa adequada ao estágio atual:** preservar o corpus, criar um mapa de conceitos com evidência e estabelecer uma referência de avaliação antes de escolher treino. A futura consulta pode combinar recuperação de fontes com instruções e exemplos curados. Fine-tuning permanece uma hipótese para comparar se houver falhas mensuráveis e um dataset validado. Nada nesta pesquisa demonstra que 100 a 200 Reels bastam para fine-tuning fiel, nem que sejam insuficientes para uma base útil.

Essa recomendação é uma inferência de engenharia e gestão de evidência. Não constitui execução de fine-tuning dentro do Codex, e não presume que o produto permita modificar os pesos do modelo utilizado.

### 6. O desempenho precisa ser medido fora dos exemplos que causaram a primeira boa impressão

Em [humor de personagem que não funcionou](https://www.reddit.com/r/LocalLLaMA/comments/1r75io7/i_failed_to_finetune_a_model_to_match_a_character/), o autor chega a loss de treino de 0,01 sem obter a fala pretendida e observa piora na avaliação. Nos comentários, esclarece que há 2.872 amostras e janelas curtas, não conversas completas com estado evoluindo. Em [fav character](https://www.reddit.com/r/SillyTavernAI/comments/1neecyu/so_did_anyone_finetuned_a_llm_to_become_their_fav/), o autor descreve várias iterações até obter consistência, mas também admite que o comportamento parece mais estreito. Nenhuma das threads valida equivalência de raciocínio humano.

O [TRL](https://huggingface.co/docs/trl/sft_trainer) define a loss de SFT no nível de tokens. Portanto, essa loss não é, por definição, uma nota de fidelidade à pessoa ou de qualidade estratégica. Na literatura primária, [Park e colaboradores, versão de junho de 2026](https://arxiv.org/abs/2411.10109v3), avaliaram agentes baseados em autorrelatos de 1.052 pessoas contra respostas reservadas e um referencial de consistência das próprias pessoas. É um desenho de avaliação útil para estudar, mas os dados eram entrevistas e surveys. O estudo não valida um clone de um criador brasileiro derivado de Reels.

**O que preparar agora, sem fazer estratégia personalizada:** um conjunto geral de perguntas de verificação do acervo. Ele deve testar recuperação de citação, distinção entre conceitos próximos, relação entre tese e exemplo, condições de aplicação, contradições entre fontes, desconhecimento quando não houver evidência e atribuição correta. Casos novos podem avaliar se uma aplicação mantém as condições do princípio, mas a resposta precisa ser identificada como inferência. Não deve ser anunciada como resposta que o Davi efetivamente daria.

Para uma comparação posterior, manter casos separados dos exemplos de redação e registrar versão do corpus, modelo, instruções, fontes recuperadas e correção humana. Avaliar a evidência separadamente do estilo, para que uma boa imitação verbal não esconda uma conclusão sem base.

### 7. Consistência em sessões longas e entre versões continua pouco comprovada

O autor de [voice-cloned conversational agent](https://www.reddit.com/r/LLMDevs/comments/1qupmeh/help_sub500ms_voicecloned_conversational_agent/) descreve perda de padrões após contexto longo, resumo que perde textura e dificuldade de representar uma mudança gradual de humor para sinceridade. A configuração e os percentuais não foram reproduzidos, parte do texto indexado estava redigida como relato técnico, e o post apareceu removido na consulta posterior. É um caso para formular testes, não para escolher hardware nem prometer latência.

Em [recriar um companion antigo](https://www.reddit.com/r/ChatGPTcomplaints/comments/1w2cwb8/has_anyone_successfully_recreated_a_longterm_ai/), o pedido explícito é saber se a semelhança dura semanas ou meses; as respostas recuperadas fornecem pouca evidência longitudinal. Em [replicar personalidade de um modelo proprietário](https://www.reddit.com/r/MachineLearning/comments/1d9fc05/d_what_is_the_best_way_to_go_about_replicating_a/), o autor relata que o mesmo projeto muda de caráter ao trocar o modelo. As alegações sobre datas e funções específicas da API são opiniões históricas dos participantes e não foram usadas como documentação de produto.

**Aplicação ao acervo:** versionar fontes e sínteses. Se uma atualização mudar conclusões, o sistema precisa permitir retornar à fonte e identificar o que mudou. Salvar um corpus e uma síntese organizada é mais auditável do que depender apenas de uma conversa longa cujo contexto já não é visível.

## Divergências que não devem virar regras do projeto

| Afirmação encontrada | O que a leitura permite concluir |
|---|---|
| “Só fine-tuning serve” | Há opinião assim em `1cuqbpq`, mas há relatos de utilidade com exemplos e contexto. Não foi demonstrada uma regra universal. |
| “Fine-tuning não é treinamento” | É terminologia incorreta. A documentação primária do TRL descreve explicitamente o treinamento supervisionado de adaptação. |
| “Fine-tuning nunca aprende fatos” | Não há suporte para essa proibição absoluta nas fontes consultadas. O argumento prático aqui é procedência e atualização, não impossibilidade. |
| “600 exemplos bastam”, “10 mil são necessários” | São estimativas de participantes, com unidades diferentes: pares, mensagens, sessões e tokens. Não são limiares validados para Reels do Davi. |
| “Modelos base são sempre melhores para persona” | Os participantes de `1pn85kn` sugerem isso. Não apresentam comparação controlada. E imitação social não é o único objetivo de uma base consultiva. |
| “Muito contexto resolve” | Um projeto prefere corpus inteiro no contexto; outros relatam drift e perda de textura. Contexto disponível e uso correto do contexto são questões diferentes a testar. |
| “RAG mais fine-tuning é automaticamente RAFT” | A frase aparece em buscas auxiliares. Não foi adotada como definição técnica, nem utilizada para escolher arquitetura. |
| “35k SFT e 46k DPO todos manuais” | O próprio autor de `1s1j85l` esclarece que a geração dos pares era automatizada. Os critérios de pontuação eram manuais. |
| “87%, 90%, 95% fiel” | Os protocolos, denominadores e conjuntos de teste não estão disponíveis. Percentuais não podem ser agregados nem comparados. |

## Consequências para a estrutura da base do Davi

Esta é uma proposta de organização do conhecimento, ainda sem criar uma skill ou um prompt:

| Camada | Conteúdo | Risco que ajuda a detectar |
|---|---|---|
| Fontes preservadas | Identificador, URL, data conhecida, transcrição, timestamps, autoria, correções, origem da legenda ou transcrição | Inventar fala, confundir convidado com Davi, perder o contexto de um corte |
| Índice do acervo | Temas, formatos, relações entre vídeos, duplicações, séries e cobertura | Confundir volume com completude ou repetição com consenso |
| Conceitos e relações | Definição, tese, premissas, mecanismo, exemplos, objeções, exceções, links para os trechos | Colecionar bordões sem documentar o método que lhes dá sentido |
| Sínteses com rótulo | Síntese interpretativa separada da transcrição e de citações literais | Transformar uma interpretação do pesquisador em declaração do Davi |
| Lacunas e contradições | Tema ausente, conteúdo inacessível, versão posterior, mudança de posição, dúvida de transcrição | Preencher ausência com certeza ou apagar tensões reais do material |
| Avaliação geral | Perguntas com evidência esperada, casos novos identificados como inferência, abstenções e violações de autoria | Aprovar respostas porque soam bem, mesmo quando atribuem algo inexistente |
| Histórico de geração | Resultados do sistema e correções fora do corpus primário | Realimentar respostas artificiais como se fossem novas fontes do autor |

Nenhuma dessas camadas requer um briefing do negócio do usuário para a pesquisa atual. A finalidade comercial apenas aumenta a importância de rastrear evidência e separar conhecimento público do autor de aplicações novas feitas pelo sistema.

## Matriz das 38 threads

**Acesso:** E = Exa fetch público; W = ferramenta web, página pública renderizada/indexada; S = seed indexado fornecido pelo processo principal. Não houve acesso autenticado. **Post:** integral significa o corpo disponível do post, não todas as mídias anexas; links, imagens e vídeos anexos não foram automaticamente assistidos. **Comentários:** mínimo de completos lidos; não representa o total que a thread informa existir. **Qualidade:** A = artefato de implementação inspecionado mais relato; B = execução relatada com detalhes/falhas, sem reprodução; C = discussão, pergunta ou conselho sem teste verificável; D = promoção/alegação não comprovada, retida apenas para delimitar limites. A qualidade não mede popularidade.

| # | Thread e URL | Data | Subreddit | Acesso e post lido | Comentários | Qualidade e insight útil |
|---|---|---|---|---|---:|---|
| 1 | [Create an AI clone of yourself](https://www.reddit.com/r/LocalLLaMA/comments/18sscao/create_an_ai_clone_of_yourself_code_tutorial/) | 2023-12-28 | LocalLLaMA | E; integral | 32 | A; código real, mas comentários pedem limiar de dados e avaliação que o anúncio não resolve. |
| 2 | [Finetuned llama 2-7b on WhatsApp](https://www.reddit.com/r/LocalLLaMA/comments/18ny05c/finetuned_llama_27b_on_my_whatsapp_chats/) | 2023-12-21 | LocalLLaMA | W; integral | 21 | A; papéis, três épocas e problemas de mistura de idiomas. |
| 3 | [How can I make a local LLM clone](https://www.reddit.com/r/LocalLLaMA/comments/1b0my66/how_can_i_make_a_local_llm_clone_of_myself/) | 2024-02-26 | LocalLLaMA | W; integral; também trecho longo de comentário | 4 | B/C; diferentes visões da mesma fala e contexto pessoal no dataset. |
| 4 | [Lessons learned from cloning myself](https://www.reddit.com/r/LocalLLaMA/comments/15bhh2j/lessons_learned_from_cloning_myself_into_an_ai/) | 2023-07-27 | LocalLLaMA | W; integral; código nos comentários | 11 | B; inventa vivências e compromissos, mistura tarefas e muda o comportamento. |
| 5 | [AI chatbot clone of myself](https://www.reddit.com/r/LocalLLaMA/comments/1jl0u7f/ai_chatbot_clone_of_myself/) | 2025-03-27 | LocalLLaMA | W; integral | 10 | B/C; começar com exemplos; organização do dataset como custo principal. Alegação de spyware sem prova não adotada. |
| 6 | [Digital me e assistant mode](https://www.reddit.com/r/LocalLLaMA/comments/1pn85kn/building_a_digital_me_which_models_dont_drift/) | 2025-12-15 | LocalLLaMA | W; corpo indexado; removido na leitura posterior | 6 | B; 47k mensagens, 2.400 exemplos e conflito entre brevidade e personalidade. Sugestões de modelos são opiniões. |
| 7 | [WhatsApp de grupo](https://www.reddit.com/r/LocalLLaMA/comments/1cbgvy7/how_to_clone_myself_based_on_years_of_a_whatsapp/) | 2024-04-23 | LocalLLaMA | W; integral; há trecho adicional via Exa | 18 | B; contexto dos interlocutores, preparação de dados e falha de RAM relatada. |
| 8 | [Mimic one person](https://www.reddit.com/r/LocalLLaMA/comments/1opi34d/finetuning_a_chat_model_to_mimic_one_person/) | 2025-11-05 | LocalLLaMA | W; integral | 4 | C; separar pessoa alvo, outros falantes e máscaras de treino; números de exemplos não validados. |
| 9 | [Trained on my own writings](https://www.reddit.com/r/LocalLLaMA/comments/1bzczyc/trained_an_llm_on_my_own_writings_somewhat_funny/) | 2024-04-08 | LocalLLaMA | W; integral textual; imagem não analisada | 16 | A; configuração publicada e papéis invertidos no export. Sem validação de raciocínio. |
| 10 | [Failed to match character humor](https://www.reddit.com/r/LocalLLaMA/comments/1r75io7/i_failed_to_finetune_a_model_to_match_a_character/) | 2026-02-17 | LocalLLaMA | W; integral | 6 | B; loss baixa não resolve a tarefa; microjanelas de conversa podem não cobrir estado prolongado. |
| 11 | [Voice agent e coherence decay](https://www.reddit.com/r/LLMDevs/comments/1qupmeh/help_sub500ms_voicecloned_conversational_agent/) | 2026-02-03 | LLMDevs | W; corpo indexado parcial; removido depois; comentários lidos | 3 | B; drift, resumo que perde textura e “uncanny valley”; percentuais e latências não comprovados. |
| 12 | [Persona RAG de conteúdo online](https://www.reddit.com/r/LLMDevs/comments/1ok0tjn/i_built_a_local_rag_system_that_simulates_any/) | 2025-10-30 | LLMDevs | W; integral indexado | 2 | D; leitores pedem repo, não há demonstração recuperada. Claims de precisão/velocidade descartadas. |
| 13 | [How to design a Digital Twin](https://www.reddit.com/r/LangChain/comments/1qjclu5/how_to_design_a_digital_twin/) | 2026-01-21 | LangChain | W; integral | 0 | B; implementação descrita com resultado ruim, sem discussão ou diagnóstico independente. |
| 14 | [Capture voice and writing style](https://www.reddit.com/r/AI_Agents/comments/1moi6fy/how_to_capture_voice_and_writing_style_for_agents/) | 2025-08-12 | AI_Agents | W; integral | 3 | B/C; exemplos de estilo, fatos recuperados e revisão. Bots e comentário de fornecedor excluídos. |
| 15 | [First personal chatbot](https://www.reddit.com/r/LocalLLaMA/comments/1n81d1t/level_0_finetuned_my_first_personal_chatbot/) | 2025-09-04 | LocalLLaMA | W; integral | 10 | B; apresentação convincente convive com biografia inventada; notebook linkado, não executado. |
| 16 | [Why no personal clone app](https://www.reddit.com/r/LocalLLaMA/comments/1qclwn6/why_doesnt_a_personal_clone_ai_app_exist_yet/) | 2026-01-14 | LocalLLaMA | W; integral; último comentário parcial não contado | 7 | C; discordância sobre viabilidade, volume de dados e manutenção. Relato de infraestrutura comercial não verificado. |
| 17 | [Daily journals](https://www.reddit.com/r/LocalLLaMA/comments/17j1zcw/best_way_to_finetune_llm_based_on_daily_journals/) | 2023-10-29 | LocalLLaMA | W; integral; resposta final parcial não contada | 10 | B/C; formato de origem versus formato de uso; divergências sobre RAG e tamanho do dataset. |
| 18 | [35k SFT e 46k DPO companion](https://www.reddit.com/r/LocalLLaMA/comments/1s1j85l/i_finetuned_qwen3527b_with_35k_examples_into_an/) | 2026-03-23 | LocalLLaMA | W; integral | 10 | B/D; contaminação por fatos do usuário, memória desbalanceada e esclarecimento de dados “manuais”. |
| 19 | [How to clone a person](https://www.reddit.com/r/LocalLLaMA/comments/1ofwh82/how_to_clone_a_person/) | 2025-10-25 | LocalLLaMA | W; integral | 16 | C; diferença entre escrita pública e pessoa completa. Promoção de fundador excluída da contagem. |
| 20 | [Making chatbots more real](https://www.reddit.com/r/LocalLLaMA/comments/1b4p2mb/making_chatbots_more_real/) | 2024-03-02 | LocalLLaMA | W; integral | 8 | B/C; agentes internos produzem resultados divergentes; há relato de piora e vazamento de conversas internas. |
| 21 | [Qualities without breaking character](https://www.reddit.com/r/LocalLLaMA/comments/14v7jz3/how_can_you_train_llms_with_particular_qualities/) | 2023-07-09 | LocalLLaMA | W; integral | 6 | C; prompts, exemplos e controle de estado; opiniões sem benchmark. |
| 22 | [Recreate long-term AI companion](https://www.reddit.com/r/ChatGPTcomplaints/comments/1w2cwb8/has_anyone_successfully_recreated_a_longterm_ai/) | 2026-08-30 | ChatGPTcomplaints | W; integral; comentário adicional parcial | 5 | B/C; procura evidência longitudinal e recebe pouco acompanhamento de longo prazo. |
| 23 | [Digital Twin Proxy](https://www.reddit.com/r/LocalLLaMA/comments/1m820ry/i_used_a_local_llm_and_http_proxy_to_create_a/) | 2025-07-24 | LocalLLaMA | W; integral | 4 | B; contexto do usuário obtido da navegação, não prova de simulação da pessoa. |
| 24 | [Gemma clone que perde o assunto](https://www.reddit.com/r/unsloth/comments/1v841cn/i_tried_finetuning_gemma_to_clone_myself_but_i/) | 2026-07-27 | unsloth | W; integral textual; gráfico não analisado | 6 | B; bom dialeto e estilo, má continuidade; descrição técnica redigida por Claude, sem reprodução. |
| 25 | [Replicating proprietary personality](https://www.reddit.com/r/MachineLearning/comments/1d9fc05/d_what_is_the_best_way_to_go_about_replicating_a/) | 2024-06-06 | MachineLearning | W; integral | 15 | B/C; troca do modelo altera experiência; preservar logs e testar conversas, não apenas pares soltos. |
| 26 | [Favorite character fine-tune](https://www.reddit.com/r/SillyTavernAI/comments/1neecyu/so_did_anyone_finetuned_a_llm_to_become_their_fav/) | 2025-09-11 | SillyTavernAI | W; integral | 12 | B/C; consistência subjetiva após iterações, com escopo mais estreito; limiares numéricos não generalizáveis. |
| 27 | [Local companion with knowledge graph](https://www.reddit.com/r/LocalLLaMA/comments/1ivrtrq/open_source_local_ai_companion_that_learns_about/) | 2025-02-22 | LocalLLaMA | W; integral | 8 | B; memória contextual e ações são camadas distintas. Spam de companion excluído. |
| 28 | [Personal agent experiment](https://www.reddit.com/r/ArtificialInteligence/comments/1ge6f8h/personal_agent_digital_twin_experiment/) | 2024-10-28 | ArtificialInteligence | W; integral | 1 | A; corpus público organizado em contexto, repo inspecionado, autor relata falsas atribuições. |
| 29 | [Digital friend that knows me](https://www.reddit.com/r/MachineLearning/comments/1buwxuz/d_can_rag_be_used_to_create_a_digital_friend_that/) | 2024-04-03 | MachineLearning | S + W; corpo anterior indexado, atual apagado | 4 | C; links conceituais e viés de uma apresentação pública de si mesmo. |
| 30 | [Training from chats](https://www.reddit.com/r/LangChain/comments/1cuqbpq/training_a_chatbot_based_on_chats/) | 2024-05-18 | LangChain | W; integral | 18 | C; isolamento de usuários; opiniões técnicas incompatíveis e pedidos de progresso sem prova de conclusão. Publicidade excluída. |
| 31 | [Clone Factory](https://www.reddit.com/r/LocalLLaMA/comments/1bcg6ct/i_built_a_simplest_web_app_to_create_ai_clone/) | 2024-03-11 | LocalLLaMA | W; integral | 7 | B; código linkado e usuário relata persona teatral indesejada e lentidão. Repo não executado. |
| 32 | [Cloning Myself with GPT4All](https://www.reddit.com/r/LocalLLaMA/comments/1jfgdsz/cloning_myself/) | 2025-03-20 | LocalLLaMA | W; integral | 2 | B; diário, histórico e interface de voz. Não demonstra clone de raciocínio; descrição de TTS do comentário não adotada. |
| 33 | [Twin in meetings](https://www.reddit.com/r/AI_Agents/comments/1m6330a/how_i_created_a_digital_twin_of_myself_that_can/) | 2025-07-22 | AI_Agents | W; integral | 10 | D/B; promoção de demo; autor limita o que ela faz e diz não usar em reunião séria. |
| 34 | [Retrieval versus voice behavior](https://www.reddit.com/r/POP_Agents/comments/1s1h46c/why_does_a_model_that_can_retrieve_everything/) | 2026-03-23 | POP_Agents | W; integral; comentário final parcial | 4 | C; consulta a artigos não garante estilo; explicações causais e especulação de computação não adotadas como fato. |
| 35 | [Free chatbot clone tutorial](https://www.reddit.com/r/LocalLLaMA/comments/1e76cxh/train_and_host_a_free_chatbot_clone_of_yourself/) | 2024-07-19 | LocalLLaMA | W; post é um link; comentários lidos | 2 | C; apenas link de tutorial e reações, sem evidência de fidelidade. |
| 36 | [AI overwriting your tone](https://www.reddit.com/r/ArtificialInteligence/comments/1ourafh/how_do_you_keep_your_ai_from_overwriting_your_tone/) | 2025-11-12 | ArtificialInteligence | W; integral | 6 | B/C; revisão humana e tom mais brusco que o autor; mecanismos alegados não testados. Links promocionais excluídos. |
| 37 | [Text completion format](https://www.reddit.com/r/LocalLLaMA/comments/19a89o9/formulate_your_problems_as_text_completion/) | 2024-01-19 | LocalLLaMA | W; integral | 5 | B; formato e amostragem mudam a experiência; ranking de modelos histórico e subjetivo. |
| 38 | [65B trained on texts, original](https://www.reddit.com/r/LocalLLaMA/comments/154to1w/i_trained_the_65b_model_on_my_texts_so_i_can_talk/) | 2023-07-20 | LocalLLaMA | W; post-link e especificações em comentário | 12 | B; 30k mensagens, boa conversa aparente e pouca utilidade como assistente; complementa a thread de lições. |
|  | **Total: 38 threads, 37 com comentários** |  |  |  | **324** | **Mínimo conservador de comentários completos, sem contar duplicações entre leituras.** |

## Descartes e limites de interpretação

- `14jrxb2` e `1lvxtc1` apareceram em buscas, mas falharam ao abrir. Não integram as 38 threads nem a contagem de comentários.
- `1q5hc8x`, no subreddit de uma empresa de desenvolvimento, anuncia centenas de milhares de mensagens, “60% indistinguível” e pilha extensa sem artefatos verificáveis recuperados. Não foi usada como evidência, nem incluída na matriz.
- Posts genéricos de SaaS, marketing de avatares, clonagem de websites, Reels de IA, parentes falecidos sem implementação descrita, remoções sem conteúdo, republicações e cartões recomendados não foram usados para aumentar a cobertura.
- Tutoriais e repositórios demonstram que uma implementação existe. Eles não demonstram que foi executada aqui, que funciona hoje em todos os ambientes, que o autor dispõe de consentimento para todo dado usado, ou que preserva raciocínio humano.
- Não foram coletados chats privados, mensagens pessoais, dados íntimos, cookies ou conteúdo obtido após autenticação. A análise de privacidade foi limitada a procedência e separação de informações; não é parecer jurídico.
- Esta pesquisa não confirma que algum desses sistemas toma decisões equivalentes às do indivíduo em situações inéditas. Também não constitui medição de preferência do público, retorno comercial, eficácia de mentoria ou resultado de marketing.
- A observação mais consistente é uma lista de modos de falha que merecem avaliação: fatos inventados, papéis misturados, estilo genérico, contexto perdido, ausência de abstenção e excesso de confiança. O valor para o projeto atual é construir um acervo que permita detectar e corrigir essas falhas com fontes rastreáveis.

## Fontes primárias de apoio técnico, sem extrapolar seu alcance

1. [WhatsApp AI Clone, README e código](https://github.com/kinggongzilla/whatsapp-ai-clone): pipeline e limitações declaradas, inspecionados; não executados.
2. [Configuração MIMIC](https://gist.github.com/e-p-armstrong/b85e13d044c47b0bfb60b61ad7daeefd): configuração Axolotl/GaLore pública; sem dataset ou execução nesta pesquisa.
3. [My Digital Twin](https://github.com/ammonhaggerty/my-digital-twin): relato primário do próprio autor, corpus organizado, escolha de contexto e falsas atribuições; sem validação independente.
4. [TRL SFT Trainer](https://huggingface.co/docs/trl/sft_trainer): formatos, treino, loss e separação das respostas do assistente.
5. [Lewis et al., RAG](https://arxiv.org/abs/2005.11401): fundamento de memória externa recuperável, sem validação de clone humano.
6. [Park et al., simulação de indivíduos, v3](https://arxiv.org/abs/2411.10109v3): exemplo de avaliação com autorrelatos e respostas reservadas; não é estudo sobre Reels nem sobre Davi Ribas.
