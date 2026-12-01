---
id: tom-youngs-draft-analysis-instagram-part2-qna
type: output
status: review
area: sistema
created: 2026-11-07
updated: 2026-11-07
sensitivity: internal
sources: []
confidence: low
review_after: null
---
# Análise provisória: instagram-part2-qna

Rascunhos do produtor, ainda sujeitos a fusões e revisão semântica global. IDs de origem preservados; numeração final pendente. ASR e legendas automáticas não equivalem a escuta humana. Alegações dos participantes não são validação independente.

# Análise Instagram, pool 2

Estado: 201 publicações atribuídas lidas como texto, 16 Q&As em rascunho, 85 enriquecimentos propostos, zero Q&As aceitos. Auditoria global semântica e revisão humana de áudio/imagem pendentes. Nenhum bruto, Obsidian ou outro pool foi alterado.

Foram lidos o campo completo de legenda e todos os segmentos e observações disponíveis: 198 registros de áudio, 2392 segmentos ASR, 406 candidatos OCR e 3585 observações. Registros com erro ou informação mínima receberam disposição sem reconstrução. JSONL foi interpretado por LF, preservando U+2028 dentro de strings. Repetições textuais no render compacto foram referenciadas ao literal já exibido; saídas truncadas foram relidas antes de registrar cobertura.

## Critérios e limites

- Um Q&A representa uma tarefa ou decisão distinta; mudança no nome, quantidade de passos ou pergunta não cria conhecimento novo.
- As respostas de outros pools foram usadas para comparação, nunca como prova. A fonte literal está em cada registro, com caminho canônico, hash, localizador e base0.
- Legendas são texto escrito, não fala. ASR não identifica voz por si só. Em entrevistas, perguntas e respostas foram separadas, e autoria não reconhecida foi explicitada.
- OCR com confiança1 continua sendo texto automático. UI, textos intercalados e placas não foram usados para inventar critérios ou números.
- Cifras, retornos e efeitos são relatos não verificados. Programação anunciada, ferramenta em uso e resultado demonstrado são estados diferentes.
- Conteúdo pessoal, frases, música, promoção sem método, modalidades indisponíveis e repetições sem nuance receberam disposição, sem Q&A forçado.

## Modelos e versões preservadas

- Marca pessoal: Character Diamond, construção de mundo, mecanismo, história, prova e identidade aspiracional foram vinculados a YS-0076, YB-0045 e YT-0008. A mesma ideia em três Vs ou seis seções não foi contada novamente.
- Aquisição: pesquisa de referências, perfil, anúncio de visita, DM, lista, vídeo e comunidade foram comparados a YS-0067 e YT-0011. Oito magnets de seis vídeos e sete dias de e-mail mantêm a lacuna de calendário.
- Entrega: BI, quiz do flywheel, checklist, TomAI, agentes Slack e suporte humano foram comparados a YB-0036, YB-0039 e YT-0033. Classificação humana do membro é distinta da autoavaliação de sistemas.
- Oferta e capacidade: o plano de maio de2024 usa100clientes,20individuais e80de comunidade. Outras versões falam90/97, sem harmonização. A transição para DMs era plano naquela fonte.
- Intensive IA: anúncios falam seis e oito sessões em dois dias. O registro preserva programação variável, sem completar uma grade inexistente.
- Métricas: horas de conteúdo longo aparecem em primeiro lugar numa versão, enquanto outras colocam ofertas feitas acima. Datasets e regra7-11-4 permanecem alegações não auditadas.
- Accountability: versões defendem compromisso, suporte humano e planos ativos; outra aula a rejeita como muleta. Ambas permanecem situadas no tempo.
- Preço: IGB-0013 defende preço público antes de uma call. IGA-0014 adia preço até qualificar porDM. IGBE-0085 registra a divergência sem apagar qualquer posição.
- Garantia: há fontes com compromisso condicionado e fontes em que Tom diz não oferecer garantia/reembolso. A política narrada não foi convertida em orientação jurídica.

## Índice dos conhecimentos distintos

### IGB-0001: Como Tom combina demonstração prática e bastidores comerciais em um intensive de IA?

No segundo dia do intensive, Tom relata ter gravado um bônus de 30 minutos mostrando como usou IA para idear, estruturar e criar os materiais de marketing, venda e apresentação do próprio evento. O plano do dia inclui duas sessões de duas horas: primeiro, Sam conduz uma construção de funcionalidade semi-ao-vivo, passando pelo stack e pelos passos em dois ambientes, Claude Code no aplicativo desktop e uma IDE; depois, membros mostram ferramentas que estão construindo em um mastermind. A lógica é permitir que participantes vejam uma aplicação comercial completa além da teoria. O post anuncia a programação e relata a gravação do bônus, mas não demonstra receita gerada, stack completo ou passos técnicos suficientes para reproduzir a implementação.

Intent: `intensive_ia_bonus_bastidores_evento_build_semi_live_dois_ambientes`.

- bruto/instagram/normalized/posts.jsonl | sha256 c58cd6dd530ad481f5b80afe4fcd28d9f62d04307fc0d7637aa2f8987a945d45 | instagram_caption de DXbTR4ajTmJ | hash_scope instagram_caption_utf8
- bruto/instagram/asr/normalized/DXbTR4ajTmJ.jsonl | sha256 46cf3ea071bdaab6d8bfe4effd9c992ceb47e43987df85194bd088d2b9379121 | ASR base0 [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23] | 6.42 a 93.6s

### IGB-0002: Como Tom classifica a situação dos membros antes de preparar planos de acompanhamento?

Tom relata revisar cada cliente com uma pessoa da equipe e atribuir quatro classificações. Verde brilhante representa um membro considerado campeão; verde indica que progride mesmo sem todos os comportamentos desejados; âmbar aponta alguém fora da posição esperada, ainda validando a oferta ou atravessando obstáculos; vermelho significa falta de comunicação e desconhecimento do que ocorre. A etapa seguinte é preparar planos para todos. Ele reconhece que havia presumido que outros dispensassem acompanhamento como ele próprio e diz estar criando mais métodos e ferramentas para manter os membros no caminho. É uma rubrica qualitativa relatada após uma sessão de duas horas, sem pesos, limiares de receita, automatização ou prova de resultado.

Intent: `classificacao_membros_quatro_cores_progresso_comunicacao_gameplans`.

- bruto/instagram/asr/normalized/DU8TyQEDavc.jsonl | sha256 79d6bab138a45609417cf6eaa469473bae92d52a52b80001be9e1a5cc04ac85b | ASR base0 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25] | 5.12 a 101.86s

### IGB-0003: Que teste Tom propõe com filmes favoritos para explorar um personagem público no conteúdo?

Tom pede que o criador liste seus cinco filmes favoritos e use um GPT que diz ter construído para sugerir um arquétipo de personagem principal e formas de alinhá-lo ao conteúdo. Ele convida a audiência a testar a ferramenta, partindo da hipótese de que os personagens dos filmes favoritos refletem algo com que a pessoa se identifica. O uso descrito é uma exploração criativa de linguagem e presença pública. O post não fornece o prompt, critérios do modelo ou validação da hipótese psicológica e não sustenta tratar o resultado como diagnóstico de personalidade ou garantia de autenticidade.

Intent: `gpt_cinco_filmes_favoritos_ideacao_arquetipo_personagem_conteudo`.

- bruto/instagram/normalized/posts.jsonl | sha256 c39d389c7d2ca9c3f5dc837f3811d1c783ea6e8bb41795318691062558607f27 | instagram_caption de DUas7pxDcOK | hash_scope instagram_caption_utf8
- bruto/instagram/asr/normalized/DUas7pxDcOK.jsonl | sha256 b9b9759989da0ac5d049aa91b6c02f359c89e6d4e9016808f0970ccf2813e59a | ASR base0 [1, 2, 4, 5, 6, 7, 8, 9, 10, 11] | 4.02 a 69.32s

### IGB-0004: Que prática Tom escolheu para desenvolver a capacidade de falar brevemente sobre um tema?

Tom relata assumir o compromisso de publicar um pensamento por dia no Instagram durante o restante do ano para acumular repetições e treinar a capacidade de falar por 60 a 90 segundos sobre um assunto. Usa o próprio dia como material quando não encontra outro tema: no exemplo, descreve a dificuldade de criar depois de passar o dia respondendo clientes. A prática é um compromisso pessoal de treino e exposição, não uma obrigação de publicar diariamente para crescer. O recorte não mostra avaliação da qualidade, progressão de habilidade ou resultado de audiência.

Intent: `pratica_fala_pensamento_diario_60_90_segundos_repeticoes`.

- bruto/instagram/asr/normalized/DTu6iYVDZ1p.jsonl | sha256 eb73701a9b4f0c7600e2cff21b0908ca21b120b6def055f7775fa25a8a31eda9 | ASR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13] | 0.0 a 87.66s

### IGB-0005: Que fundamentos visuais Tom sugere aprender para melhorar o conteúdo e os briefings?

Tom recomenda aprender fundamentos de cor, luz, fontes, posicionamento e espaço, por exemplo em um curso introdutório de design. O objetivo é reconhecer e produzir uma apresentação mais profissional e explicar melhor a designers e editores o resultado desejado. Relata ter começado por fotografia, iluminação e círculo cromático na época em que trabalhava como dentista. O post não ensina esses fundamentos nem apresenta um curso específico avaliado. O preço de 50 dólares, a duração de uma semana e a promessa de chegar ao topo dos criadores são simplificações promocionais de Tom, sem teste mostrado.

Intent: `aprender_fundamentos_design_cor_luz_tipografia_espaco_briefing`.

- bruto/instagram/normalized/posts.jsonl | sha256 866d54e8eb7a2bfa206bb7089e6f4e8f7ba40d517553f48c09cccf4dbf684f62 | instagram_caption de DTmXEtfDCen | hash_scope instagram_caption_utf8
- bruto/instagram/asr/normalized/DTmXEtfDCen.jsonl | sha256 f6e60bfb31bb6e2c3ccc058a75e4711a231298db3a81149e4432252710bb6b40 | ASR base0 [5, 6, 7, 8, 9, 10, 13, 14, 15, 16, 17, 18] | 25.84 a 113.58s

### IGB-0006: Que experimento Tom relata para decidir entre manter um perfil e abrir outro ao estreitar o público?

Tom relata que Josh, que administra uma prática de contabilidade e também orienta outros contadores, publicou em dois perfis durante um teste de cerca de quatro meses. Segundo a conclusão narrada, o perfil novo funcionou melhor para uma mensagem mais estreita do que o perfil com audiência ampla anterior. Tom interpreta isso como maior facilidade de o Instagram encontrar o público e menor conflito com expectativas dos seguidores antigos. O post oferece um caso e a ideia de testar a hipótese entre perfis, mas não mostra frequência comparável, métricas, tamanho das contas ou controles. Portanto, não prova que sempre se deva começar outra conta nem estabelece o funcionamento do algoritmo.

Intent: `teste_dois_perfis_instagram_mensagem_ampla_para_nicho_josh`.

- bruto/instagram/normalized/posts.jsonl | sha256 fd8d2c5fe222b95f58e808c4270dc2922d2aaa22779a3717fa227820be031941 | instagram_caption de DThm2TLEqNk | hash_scope instagram_caption_utf8
- bruto/instagram/asr/normalized/DThm2TLEqNk.jsonl | sha256 8d0378c6b96baa98e2808dce90a14802fd1402279dd7c214b8c3ad35a2ffc702 | ASR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 0.0 a 67.64s

### IGB-0007: Como Tom usa o método 3-3-3 para limitar o trabalho previsto de um dia?

Tom divide o dia em três horas de trabalho profundamente focado, três tarefas pequenas e três tarefas administrativas. Para o bloco de foco, escolhe um único projeto de alta alavancagem e trabalha nele por duas a três horas pela manhã, com modo não perturbe e mensagens bloqueadas até o meio-dia. Recomenda repetir a rotina ao longo do tempo. O post não define duração ou critério para distinguir tarefa pequena de administrativa, nem explica como lidar com imprevistos. É a heurística de planejamento pessoal que relata usar; as estatísticas de celular citadas e o horizonte de cinco anos não foram demonstrados como requisitos de sucesso.

Intent: `metodo_333_tres_horas_foco_tres_pequenas_tres_administrativas`.

- bruto/instagram/asr/normalized/DKSKY5UpD9c.jsonl | sha256 074f8792f9dfecadd651283752381811da2ebe8ef598a87bad7e13521c412baa | ASR base0 [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18] | 18.84 a 63.86s

### IGB-0008: Que perguntas uma anotação capturada no Instagram propõe para estimar o público potencial de um canal?

Uma anotação reconhecida pelo OCR pergunta quão grande é a audiência total e sugere olhar os vídeos de maior desempenho do nicho, usar o maior canal como referência para uma média e estimar o tamanho total. Depois pergunta se pessoas casuais também poderiam gostar do conteúdo e que porcentagem desse público está sendo alcançada. Isso funciona como roteiro de investigação da dimensão e do alcance de um nicho. A compilação não identifica o autor da anotação nem explica o que entra na média, a amostragem ou o cálculo de mercado; não é correto atribuir a técnica a Tom ou tratar os números como estimativa estatística validada. O conteúdo foi lido por OCR, sem inspeção visual humana.

Intent: `nota_ocr_tam_videos_maior_canal_casuais_percentual_alcancado`.

- bruto/instagram/ocr/results/cd29e2ce020cf02125d679c9d0c78ad916b3a8f8d5eed0666e5f90b814cc66d7.json | sha256 b7d6cb3211bffb0a6dc89e7d0750dad841a9a2a2c67625b12bc7e0eeb09e2ddc | OCR base0 [0, 1, 2, 3, 4, 5, 6] | child 12 | candidate 5ea8b2578c7cc2416ed68643c0f3f1c2317e6227249bcccdba7f710e5afcf495

### IGB-0009: Que intervalo Tom propõe entre o pagamento high-ticket e a liberação dos materiais?

Tom recomenda informar ao final da chamada de venda que o acesso será liberado 24 horas depois da entrada do pagamento, resistindo ao impulso de enviar todos os recursos imediatamente. A justificativa dele é deixar passar o pico de emoção e permitir que a pessoa durma antes de começar, para alinhar ritmo e expectativas. O post não compara taxas de desistência nem comprova que esperar reduza arrependimento. É uma preferência de onboarding descrita por Tom, e não evidência de que todo comprador precise esperar ou autorização para descumprir o prazo prometido.

Intent: `liberacao_acesso_24_horas_apos_pagamento_expectativas_emocao`.

- bruto/instagram/asr/normalized/C6rRUzJNLP2.jsonl | sha256 49094e8661ecb8c8b8ce857fe8d5477db2a3d52774d15c2e3974502ecf182074 | ASR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | 0.0 a 52.78s

### IGB-0010: Como Tom usa a Roda da Vida para escolher onde concentrar uma meta?

No carrossel, Tom propõe dar uma nota de 1 a 10 a cada área da vida e então definir metas nas áreas em que a pessoa deseja focar. A imagem reconhecida pelo OCR inclui carreira, finanças, saúde, crescimento pessoal, relações, família/amigos, lazer e ambiente físico. O exercício torna visível uma autoavaliação antes de escolher prioridades. Não há pesos, fórmula de nota geral ou instrução de que a menor nota deva automaticamente receber prioridade; o post também não prova a transformação em seis meses anunciada na capa.

Intent: `roda_da_vida_notas_1_10_areas_escolher_foco_metas`.

- bruto/instagram/normalized/posts.jsonl | sha256 c9bd595bfcf8bc894f69c2d4b1c2047a19abc6a5811dd189a40111fc1d7ba77c | instagram_caption de C3AE7LatwX4 | hash_scope instagram_caption_utf8
- bruto/instagram/ocr/results/50ca491bd8d3d8b749517679d4610c3cdc0048882ca7a17b6d647e2a818595b2.json | sha256 f5c6a56e46ddcda13fea7bcad86ba9caa2208db507abfb39960ec2c454fae472 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22] | child 1 | candidate 302a5fc9a96c00b65c7fae118f9c6923dc80a72239e5b6bc2d741905492e56e8

### IGB-0011: Como funciona a janela 14:10 sem telefone que Tom atribui a Jade Bonacolta?

Tom apresenta o método atribuído a Jade Bonacolta como deixar o telefone de lado durante uma hora antes de dormir e não checá-lo durante uma hora depois de acordar, usando leitura nesses períodos. Ao supor oito horas de sono, soma dez horas sem telefone com as duas janelas. O carrossel chama isso de tempo sem tela, mas não explica controles sobre outros dispositivos nem bloqueio técnico. É uma regra de rotina reproduzida por Tom, sem avaliação de sono, saúde ou produtividade que demonstre seu efeito.

Intent: `metodo_14_10_jade_uma_hora_antes_depois_sono_sem_telefone`.

- bruto/instagram/normalized/posts.jsonl | sha256 c9bd595bfcf8bc894f69c2d4b1c2047a19abc6a5811dd189a40111fc1d7ba77c | instagram_caption de C3AE7LatwX4 | hash_scope instagram_caption_utf8
- bruto/instagram/ocr/results/7e80c052c344f3d047c935e41c9b86260cf09faf913ab8e134b191eb869803d9.json | sha256 4b37d7eaef63ec6685ab4dc7e8cad5684ffc2797c0d75c6c60e2b126230daadd | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | child 3 | candidate 93337a95bff65e02fc420f062888c368c12b76e98f9af1db13df1e89903e2383

### IGB-0012: O que Tom chama de hábito em cascata ao escolher uma mudança de rotina?

Tom sugere escolher uma meta em torno de um hábito que possa produzir efeitos positivos posteriores em outras partes do dia. O exemplo do post é ler antes de dormir, esperando dormir melhor, acordar com energia, ter a mente mais clara e decidir melhor. A proposta é identificar uma ação de entrada e explicitar a cadeia de benefícios desejados, em vez de adicionar várias metas isoladas. Esses efeitos são expectativas do exemplo, sem evidência clínica ou teste causal apresentado; o post não define como medir se a cascata ocorreu.

Intent: `habito_cascata_acao_entrada_efeitos_posteriores_leitura_noturna`.

- bruto/instagram/normalized/posts.jsonl | sha256 c9bd595bfcf8bc894f69c2d4b1c2047a19abc6a5811dd189a40111fc1d7ba77c | instagram_caption de C3AE7LatwX4 | hash_scope instagram_caption_utf8
- bruto/instagram/ocr/results/87fea921aca5a6e1433aae18121d420efe18a179b402b620a3e98abf881bff35.json | sha256 6d293254e3a7540364266fb516a649a5e9c82ddc840f5de1f93db04e33cc1ddf | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | child 4 | candidate 416bd80eab932d0604c40a56b2c4f8f85d7da18d8f497089aa9f96cbacec294f

### IGB-0013: Por que Tom recomenda tornar o preço conhecido antes da conversa de matrícula?

Tom defende mencionar o investimento publicamente no conteúdo para que interessados possam avaliar se conseguem pagar ou planejar-se antes da conversa. Relata ter entrado numa call com um mentor principalmente para confirmar o preço e verificar se podia cobri-lo. Na sua visão, uma conversa mais próxima de matrícula surge quando a pessoa já entende valor e investimento, reduzindo atrito por surpresa. O post não entrega teste de conversão, frequência ideal de exposição ou regra para todos os serviços. Os valores de 9 mil e 6 mil dólares são exemplos históricos de compras e vendas relatadas, não uma tabela atual nem prova de retorno garantido.

Intent: `preco_publico_conteudo_antes_call_planejamento_investimento`.

- bruto/instagram/normalized/posts.jsonl | sha256 e8a842705709d749ac86a37722e742afa3994abe68f3841b15fa8b657e458fdc | instagram_caption de C2e6lRvtVQ9 | hash_scope instagram_caption_utf8
- bruto/instagram/ocr/results/d3f09cf27f13c2ff9e6b207f243a92a9ba28a8647c7b7c6ccda986e29bff869c.json | sha256 03f463529172f33c2b2a4960a8e12b5027173eb7223112513482990d914bdff1 | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9, 10] | child 7 | candidate 3abdb753e7dd10ddda2beec33324aa103ddd4266cc0461c2d3b5a009bdca18de

### IGB-0014: Como Tom propõe apresentar um preço recorrente em uma unidade de tempo menor?

O ASR recomenda mostrar o preço semanal em vez de apenas o mensal, por acreditar que o número menor se conecta ao dinheiro disponível no momento. O exemplo narrado troca 1.000 dólares por mês por 300 por semana. Esses preços não são equivalentes, e o clipe não explica duração, número de cobranças ou total do compromisso. Portanto, ele registra uma hipótese de enquadramento comercial, sem demonstrar aumento de conversão e sem base para anunciar a mesma oferta como mais barata apenas mudando a unidade de tempo. A legenda descreve outro case e não deve ser confundida com narração desse exemplo.

Intent: `enquadramento_preco_semanal_mensal_numero_menor_exemplo_nao_equivalente`.

- bruto/instagram/asr/normalized/CwhwRlyMFsb.jsonl | sha256 5ba9a5fa449d30a487192205dc2f81ce61dd095b4518a228e8d9ba90c42d7b33 | ASR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | 0.0 a 32.02s

### IGB-0015: Quais informações Tom relata priorizar ao reconstruir as páginas de venda de um cliente?

No case apresentado, Tom diz ter atualizado marca e site e reconstruído as páginas de venda com informações de maior impacto: benefícios claros para o comprador, depoimentos e resultados de alunos, detalhamento do currículo e perguntas frequentes. O contexto é uma auditoria da jornada que procurava pontos onde potenciais clientes se perdiam. O carrossel não mostra texto final, ordem das seções, critérios de seleção ou dados do teste. O aumento de 177% na conversão e as vendas narradas são relatos da campanha e não demonstram que esses quatro elementos isolados causaram o resultado.

Intent: `sales_page_beneficios_depoimentos_curriculo_faq_case_launch_sequence`.

- bruto/instagram/ocr/results/ced04483496d1179e92fcce5d18b1e5a753d6473909ec13e649b7c348d0589ee.json | sha256 741a64aaf805e3ba91e9a61bb2d92f2d75ef657ff0ade515dbbea3e7bdd7c01f | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9] | child 1 | candidate 53ee87826541ad5c31351854b8281ccd15ae326c132976bef20139fa3f2af00a
- bruto/instagram/ocr/results/5fa4e9ab4a5f53967e62a1053a37a2624daf8bfc7b07afffbc689fda59a6bb97.json | sha256 4ae90676a0a3dc26d8fd8bd46b662531dc98e2d2fb2f919e705eff09c778fab2 | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | child 2 | candidate 5a797a9a89b7822ebf6cd8372983d5f42cf340ae6851847b2e6b57a14173f016
- bruto/instagram/ocr/results/0f73d3cf93397aa554647b6d49a5f40608c707fe98cc2e07724ae445dbda35f3.json | sha256 913d53dc174f64f5b9e059654a6bbbf6d4b893a9e06cddbaa3bb542881dd81a3 | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9] | child 6 | candidate 103f2af3c9a4da5447fe2e0d2089dd1b9ce12b85d6ec6e9cf2e79b40f07532fb

### IGB-0016: Que sequência o carrossel de Tom propõe para substituir um hábito indesejado?

O carrossel sugere identificar gatilhos, como horário, lugar ou estado emocional; formular uma meta específica; planejar uma ação alternativa; buscar apoio de amigos ou familiares; lidar com recaídas com paciência; registrar vitórias e dificuldades; e celebrar o progresso. O exemplo de meta troca parar de procrastinar por começar e concluir as tarefas no prazo durante a semana. O método procura tornar a mudança observável e preparar uma resposta ao gatilho. O post não demonstra eficácia nem fornece acompanhamento clínico. Cita 4-7-8 eCelebration Blitzsem explicar esses protocolos, que não devem ser reconstruídos a partir do nome.

Intent: `substituir_habito_gatilho_meta_alternativa_apoio_registro_recompensa`.

- bruto/instagram/ocr/results/0c3a184b435931764ece0f9b7014b48cd9d35f65e9556f08d850cbb4c65485a2.json | sha256 89af7abf2aba637367b2098e6e01f127c5a1efad8b43b81f69e6255804d6288a | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | child 1 | candidate 3357dadc5465e848b124202a33eb47e57db0c06304dc12befc9c00e4c6e6ed6e
- bruto/instagram/ocr/results/09d9433bd5ce20309c08209cac384b7b4c688229eb9819781d9ec858892acd73.json | sha256 06757d7230fbcab10d81b94d191c6add11a7d51ee933b0141ffc33a573b14a6c | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9, 10] | child 2 | candidate 67d04b8298775b145614d9019a574d89f557b552e711120e54549bcb5eb139ec
- bruto/instagram/ocr/results/492055c763b307bebf4209fd4ad9eb129b2897767a66c6040f26e43eeb3a859c.json | sha256 8c38a9275d4e196a90efc979c6c6b47de64b241c37086d7642918a0bc8487162 | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9, 10] | child 3 | candidate c8a6c53d72815239293bb8eae140c3e6404de426fc7ae883956007764149f248
- bruto/instagram/ocr/results/73047559b5d6d7fd73f41375f04d9c388515a0f81c654c20edd1a2060b3c84ef.json | sha256 01bea1538b4245e37741d2e475f2e98138aa0936e4211bce895a9113d04e7366 | OCR base0 [2, 3, 4, 5, 6, 7, 8] | child 4 | candidate fc6449dec0035240a95819f398a6ec988ba36dc206807430247e825f24a03afe
- bruto/instagram/ocr/results/ef6d4b0cef06e53d33eb734a226b24c022c1bbdb3dbdd9447979e5336e20a590.json | sha256 c58eb5ff22afaa0a8d628f518f0f5019cfe80b7fbf4ff7e0cb3b64381f282e7c | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9, 10] | child 5 | candidate 0ab6dfa4b656bfb1d92e83b19fc4241dde6b1608fd6c36288165e4ccff0cd370
- bruto/instagram/ocr/results/42312b1e252dc1c42988ccd958f8e397151c66349e49596ffbb2f6229249fd92.json | sha256 c9a6043eb715b346f758fb854b4636b45a390e6accf3ab78d9e86c4cac798af5 | OCR base0 [2, 3, 4, 5, 6, 7] | child 6 | candidate a9e8704afeb85611cde4d74e2c7bddc6368b3eb02713f3e927bf8639a7612e31
- bruto/instagram/ocr/results/d64874b14d419f844e4c07aabdd094e4c77a089cf827f67a3b2a09882c88972b.json | sha256 6622f6b26b52f0cf83a3d4499a5d32ef2bf861dbdb139dfbb2d573b8460e07b0 | OCR base0 [2, 3, 4, 5, 6, 7, 8] | child 7 | candidate 54c086fb5ba5f0ebdfa940ea7c0bf718a16b08202211b8cee59a260dac8fc8c9

## Disposição e rastreabilidade por publicação

O registro completo por publicação está em coverage.json, incluindo notas, fontes, hashes, índices lidos, estados indisponíveis e IDs de saída. As respostas completas e os acréscimos propostos ficam separados em qna.jsonl e enrichments.jsonl.

- DY9Wvk4k_iG: enrichment_existing_intent. Saídas: IGBE-0001.
- DY6yDgBj7Gu: enrichment_existing_intent. Saídas: IGBE-0002.
- DY1sLvgDCoM: enrichment_existing_intent. Saídas: IGBE-0003.
- DYwe5ZjkXrh: enrichment_existing_intent. Saídas: IGBE-0004.
- DYt6GuZld1U: enrichment_existing_intent. Saídas: IGBE-0005.
- DYowbfFlPLh: enrichment_existing_intent. Saídas: IGBE-0006.
- DYWtgwyNoTz: enrichment_existing_intent. Saídas: IGBE-0007.
- DYMs6r1tTK8: personal_reflection_no_distinct_procedure. Saídas: nenhum item.
- DYDI6d3Nog_: positioning_no_distinct_procedure. Saídas: nenhum item.
- DXbTR4ajTmJ: new_distinct_qna. Saídas: IGB-0001.
- DXZgNzfDQGi: enrichment_existing_intent. Saídas: IGBE-0008.
- DXWphlsDbL4: promotion_no_new_procedure. Saídas: nenhum item.
- DXOsdX3DTPv: enrichments_existing_intents. Saídas: IGBE-0009, IGBE-0010, IGBE-0011.
- DXL64kwjTMY: enrichment_existing_intent. Saídas: IGBE-0012.
- DXJv1C-jU4x: enrichment_existing_intent. Saídas: IGBE-0013.
- DWoqx2ijUu6: enrichment_existing_intent. Saídas: IGBE-0014.
- DWofS5vDTCQ: testimonial_no_distinct_procedure. Saídas: nenhum item.
- DWjuDaZjS7a: personal_opinion_no_distinct_procedure. Saídas: nenhum item.
- DWbjCX4Dbj9: personal_compilation_no_procedure. Saídas: nenhum item.
- DWWeSsqjfFt: personal_story_no_distinct_procedure. Saídas: nenhum item.
- DWTVEAADQlg: enrichments_existing_intents. Saídas: IGBE-0015, IGBE-0016.
- DV3BhAXDSqG: enrichment_existing_intent. Saídas: IGBE-0017.
- DVWt8GajXWf: personal_compilation_unavailable_audio_no_distinct_procedure. Saídas: nenhum item.
- DVBJsYtDVS-: testimonial_no_distinct_procedure. Saídas: nenhum item.
- DU8TyQEDavc: new_distinct_qna_with_version_enrichment. Saídas: IGB-0002, IGBE-0018.
- DU3uuTfjafJ: work_recap_no_new_procedure. Saídas: nenhum item.
- DUxweZxjSak: motivational_phrase_no_procedure. Saídas: nenhum item.
- DUvVAlRjfze: enrichment_existing_intent. Saídas: IGBE-0019.
- DUqa_aqjXE_: enrichment_existing_intent. Saídas: IGBE-0020.
- DUk7R9IDWPz: personal_story_no_distinct_procedure. Saídas: nenhum item.
- DUiwdNEDdi1: enrichment_existing_intent. Saídas: IGBE-0021.
- DUgLzEbDYRC: personal_compilation_unavailable_audio_no_distinct_procedure. Saídas: nenhum item.
- DUa2HL_AAxL: enrichment_existing_intent. Saídas: IGBE-0022.
- DUas7pxDcOK: new_distinct_qna. Saídas: IGB-0003.
- DUapwQijcZO: enrichment_existing_intent. Saídas: IGBE-0023.
- DUV1FsJgqvo: promotion_unverified_statistics_no_new_procedure. Saídas: nenhum item.
- DUTKk9FABux: personal_recap_no_distinct_procedure. Saídas: nenhum item.
- DUQJIswAo6F: enrichment_existing_intent. Saídas: IGBE-0024.
- DUNQLd4jbCj: enrichment_existing_intent. Saídas: IGBE-0025.
- DUIavKJgv1d: enrichment_existing_intent. Saídas: IGBE-0026.
- DT7hJnHjUtX: failure_recap_no_distinct_procedure. Saídas: nenhum item.
- DTw-5uujZsI: enrichment_existing_intent. Saídas: IGBE-0027.
- DTu6iYVDZ1p: new_distinct_qna. Saídas: IGB-0004.
- DTmXEtfDCen: new_distinct_qna. Saídas: IGB-0005.
- DThm2TLEqNk: new_distinct_qna. Saídas: IGB-0006.
- DTcMzqzAWk1: personal_story_no_distinct_procedure. Saídas: nenhum item.
- DTUy5u7AgDk: motivational_positioning_no_distinct_procedure. Saídas: nenhum item.
- DS-8hRKE9I-: personal_travel_no_procedure. Saídas: nenhum item.
- DSjRbJogV0O: personal_compilation_no_procedure. Saídas: nenhum item.
- DSgTppuk2wH: personal_travel_no_distinct_procedure. Saídas: nenhum item.
- DRsCGtFDeuZ: enrichment_existing_intent. Saídas: IGBE-0028.
- DRcbNZ_DY0u: summary_existing_models_no_distinct_procedure. Saídas: nenhum item.
- DRKJxDFDaGh: enrichment_existing_intent. Saídas: IGBE-0029.
- DPQsqK5Dbiv: personal_compilation_no_procedure. Saídas: nenhum item.
- DO-78VdDulK: enrichment_existing_intent. Saídas: IGBE-0030.
- DOs6VH7lfJg: enrichment_existing_intent. Saídas: IGBE-0031.
- DOrGk-1jeEq: enrichment_existing_intent. Saídas: IGBE-0032.
- DObIFTAkRMx: opinion_unverified_predictions_no_distinct_procedure. Saídas: nenhum item.
- DOOA0Mljr57: enrichment_existing_intent. Saídas: IGBE-0033.
- DNsfuFr2qpu: enrichment_existing_intent. Saídas: IGBE-0034.
- DNp9uPwN_Z8: enrichment_existing_intent. Saídas: IGBE-0035.
- DNlTd5txPbw: enrichment_existing_intent. Saídas: IGBE-0036.
- DNVZ6tGsNfX: personal_reflection_no_distinct_procedure. Saídas: nenhum item.
- DMxUcQdtJLV: enrichments_existing_intents. Saídas: IGBE-0037, IGBE-0038.
- DK97wCkMHll: personal_career_story_no_distinct_procedure. Saídas: nenhum item.
- DKzoZ8Jo9SE: motivational_reflection_no_procedure. Saídas: nenhum item.
- DKxD7zQPoO-: personal_reflection_no_distinct_procedure. Saídas: nenhum item.
- DKuFUKENnWU: promotion_speculative_claims_no_procedure. Saídas: nenhum item.
- DKt3n0etU7i: enrichment_existing_intent. Saídas: IGBE-0039.
- DKeV5KzNf0Q: channel_announcement_no_procedure. Saídas: nenhum item.
- DKcdcRDpSCE: enrichment_existing_intent. Saídas: IGBE-0040.
- DKZ4vtNyvnw: personal_media_preference_no_distinct_procedure. Saídas: nenhum item.
- DKSKY5UpD9c: new_distinct_qna. Saídas: IGB-0007.
- DKAIuQVNSz9: enrichment_existing_intent. Saídas: IGBE-0041.
- DJ1CVsPtmla: motivational_anecdote_no_distinct_procedure. Saídas: nenhum item.
- DJW8GgvoUFk: enrichment_existing_intents. Saídas: IGBE-0042, IGBE-0043.
- DJRyV_uMiHb: personal_career_story_no_distinct_procedure. Saídas: nenhum item.
- DJKEEHWvx1K: enrichment_existing_intent. Saídas: IGBE-0044.
- DJCVrgqpTeT: personal_success_story_no_distinct_procedure. Saídas: nenhum item.
- DI_w0D9hNBa: personal_ritual_no_generalizable_method. Saídas: nenhum item.
- DI89lsdN5OF: personal_event_recap_no_distinct_procedure. Saídas: nenhum item.
- DI4CcWCNEwk: enrichment_existing_intent. Saídas: IGBE-0045.
- DI1ds1-t2hw: enrichment_existing_intent. Saídas: IGBE-0046.
- DIy4zoKPQfV: enrichment_existing_intent. Saídas: IGBE-0047.
- DImAyK8NxKE: enrichment_existing_intent. Saídas: IGBE-0048.
- DIlfVb8tsDA: personal_community_event_no_distinct_procedure. Saídas: nenhum item.
- DHq5EkyJLwb: repeat_existing_guidance_no_new_procedure. Saídas: nenhum item.
- DHbcKx9M4tp: enrichment_existing_intent. Saídas: IGBE-0049.
- DHGvCZ4gXo5: repeat_investment_rationale_no_new_procedure. Saídas: nenhum item.
- DHB6BKlOBa5: enrichment_existing_intent. Saídas: IGBE-0050.
- DG3ZZpsqT-f: enrichment_existing_intent. Saídas: IGBE-0051.
- DGvznsoMagn: enrichment_existing_intent. Saídas: IGBE-0052.
- DF0iKU_NeSK: new_distinct_qna_unattributed_ocr. Saídas: IGB-0008.
- DEPRVCVB5-0: personal_aspiration_no_distinct_procedure. Saídas: nenhum item.
- DD_0jkTJZzm: motivational_story_no_procedure. Saídas: nenhum item.
- DDO5go8v73O: metaphorical_reflection_no_procedure. Saídas: nenhum item.
- DC836GmKR_O: enrichment_existing_intent. Saídas: IGBE-0053.
- DC3uaFQtQYu: motivational_metaphor_no_procedure. Saídas: nenhum item.
- DC1JvgAtXDg: enrichment_existing_intent. Saídas: IGBE-0054.
- DCmF2U2tr8e: promotion_no_distinct_procedure. Saídas: nenhum item.
- DCWTKZqIMyF: enrichment_existing_intent. Saídas: IGBE-0055.
- DCRRxxug4ec: enrichment_existing_intent. Saídas: IGBE-0056.
- DCPHzDIqMRt: enrichment_existing_intent. Saídas: IGBE-0057.
- DCG24RfJykv: repeat_unverified_trust_claim_no_new_procedure. Saídas: nenhum item.
- DCB5VDANw3G: repeat_ad_protocol_no_new_procedure. Saídas: nenhum item.
- DB8k2KeBdrm: opinion_no_distinct_procedure. Saídas: nenhum item.
- DB6Gh1gNa_8: personal_compilation_no_procedure. Saídas: nenhum item.
- DBvh3YtBITd: motivational_appeal_no_procedure. Saídas: nenhum item.
- DBs-9tei5jy: repeat_brand_framework_no_new_procedure. Saídas: nenhum item.
- DBoIaVitMfY: enrichment_existing_intent. Saídas: IGBE-0058.
- DBgjWzmNaao: enrichment_existing_intent. Saídas: IGBE-0059.
- DBQp_PxsGAz: enrichment_existing_intent. Saídas: IGBE-0060.
- DAalPBJIh3U: personal_opinion_no_distinct_procedure. Saídas: nenhum item.
- DAVbnl_MTT6: repeat_reference_research_no_new_procedure. Saídas: nenhum item.
- DAQSVxPpmFB: motivational_reflection_no_procedure. Saídas: nenhum item.
- C_-QfDHBM4F: enrichment_existing_intent. Saídas: IGBE-0061.
- C_xttAktR-z: repeat_aspirational_identity_no_new_procedure. Saídas: nenhum item.
- C_kX0dWuaMB: repeat_journey_framework_no_new_procedure. Saídas: nenhum item.
- C_h2jJCugun: repeat_conviction_framework_no_new_procedure. Saídas: nenhum item.
- C_aNmTyvgyT: repeat_ad_protocol_no_new_procedure. Saídas: nenhum item.
- C_Se8uboyp1: personal_reflection_no_distinct_procedure. Saídas: nenhum item.
- C-uqWdMqw30: repeat_sales_asset_framework_no_new_procedure. Saídas: nenhum item.
- C-fRrzKOJwr: enrichment_existing_intent. Saídas: IGBE-0062.
- C-clwpgvhMz: enrichment_existing_intent. Saídas: IGBE-0063.
- C-Zsyp1tyer: motivational_caption_unavailable_audio. Saídas: nenhum item.
- C-Xdo_IBhkt: enrichment_existing_intent. Saídas: IGBE-0064.
- C-UfLfiNh8J: motivational_caption_unavailable_audio. Saídas: nenhum item.
- C-HR57OtSu7: attributed_quote_unavailable_audio_no_procedure. Saídas: nenhum item.
- C-FeTgtCAji: enrichment_existing_intent. Saídas: IGBE-0065.
- C94Eto4tpYu: attributed_quote_unavailable_audio_no_procedure. Saídas: nenhum item.
- C9uEZhMuTX4: attributed_quote_unavailable_audio_no_procedure. Saídas: nenhum item.
- C9mhIz5MIbY: repeat_flywheel_case_no_new_procedure. Saídas: nenhum item.
- C9mDQdPuKsh: attributed_quote_unavailable_audio_no_procedure. Saídas: nenhum item.
- C9kEmv7qxIW: promotion_statistics_no_distinct_procedure. Saídas: nenhum item.
- C9e5knsMiYP: enrichment_existing_intent. Saídas: IGBE-0066.
- C9Ufmt_ueg9: enrichment_existing_intent. Saídas: IGBE-0067.
- C9M3-6mP1kZ: enrichment_existing_intent. Saídas: IGBE-0068.
- C9CeISWMRSe: promotion_vision_no_distinct_procedure. Saídas: nenhum item.
- C7WQ9bpN1rM: repeat_access_stack_promotion_no_new_procedure. Saídas: nenhum item.
- C69a0JkNbn0: enrichment_existing_intent. Saídas: IGBE-0069.
- C6tfL10N2_n: enrichment_existing_intent. Saídas: IGBE-0070.
- C6rRUzJNLP2: new_distinct_qna. Saídas: IGB-0009.
- C6Yvm0et0wA: repeat_mentorship_investment_no_new_procedure. Saídas: nenhum item.
- C6WoQVRN0vZ: enrichment_existing_intent. Saídas: IGBE-0071.
- C6ExsTSNTUz: enrichment_existing_intent. Saídas: IGBE-0072.
- C6CC-eTtdXL: enrichment_existing_intent. Saídas: IGBE-0073.
- C5nuzGDNMfF: enrichment_existing_intent. Saídas: IGBE-0074.
- C5SgXtuhG7D: promotion_no_actual_workflow. Saídas: nenhum item.
- C5JDjB2N2u9: enrichment_existing_intent. Saídas: IGBE-0075.
- C3AE7LatwX4: new_distinct_qnas_and_enrichment. Saídas: IGB-0010, IGB-0011, IGB-0012, IGBE-0076.
- C2w7DjjN68t: enrichment_existing_intent. Saídas: IGBE-0077.
- C2pNhF5t_8_: repeat_sales_abundance_no_new_procedure. Saídas: nenhum item.
- C2e6lRvtVQ9: new_distinct_qna. Saídas: IGB-0013, IGBE-0085.
- C2cbaXItgD5: personal_advice_no_distinct_procedure. Saídas: nenhum item.
- C2UsGxotMSW: repeat_aca_framework_no_new_procedure. Saídas: nenhum item.
- C2PjoJOtuPl: repeat_cddg_no_new_procedure. Saídas: nenhum item.
- C2M5J5GNlme: enrichment_existing_intent. Saídas: IGBE-0078.
- C2KY6Q7tiMc: repeat_help_before_selling_no_new_procedure. Saídas: nenhum item.
- C1mYL7wtNlI: enrichment_existing_intent. Saídas: IGBE-0079.
- C0oPfqHt5QU: promotion_prediction_no_distinct_procedure. Saídas: nenhum item.
- C0d8qrFNvTa: general_principles_no_distinct_procedure. Saídas: nenhum item.
- C0Twtv6Bf89: personal_positioning_no_distinct_procedure. Saídas: nenhum item.
- CzeBeScsgy3: motivational_caption_unavailable_audio. Saídas: nenhum item.
- CzGas6asNhT: promotion_unexplained_protocol. Saídas: nenhum item.
- Cy_vUUUswCi: promotion_framework_names_only. Saídas: nenhum item.
- Cy0cCHyszC4: motivational_creator_positioning_no_procedure. Saídas: nenhum item.
- CyqrXsksZsJ: enrichment_existing_intent. Saídas: IGBE-0080.
- CyTOIgKsF6f: personal_career_story_no_distinct_procedure. Saídas: nenhum item.
- CxQI7DkMSIs: personal_event_no_distinct_procedure. Saídas: nenhum item.
- CwhwRlyMFsb: new_distinct_qna. Saídas: IGB-0014.
- CwUcVres9xP: unverified_economic_comparison_no_procedure. Saídas: nenhum item.
- CwDxn7_MeOa: new_distinct_qna_and_enrichment. Saídas: IGB-0015, IGBE-0081.
- CsPRdi4ssAM: enrichment_existing_intent. Saídas: IGBE-0082.
- Cr22nqhMCCA: repeat_testing_reframe_no_new_procedure. Saídas: nenhum item.
- Cr20-O_svO2: personal_family_story_no_procedure. Saídas: nenhum item.
- Cqc2xZrs0kR: aphorism_no_procedure. Saídas: nenhum item.
- Cpm5CimPCxS: personal_values_no_procedure. Saídas: nenhum item.
- CphvgY2M1lf: motivational_focus_no_procedure. Saídas: nenhum item.
- CpgHfT-MQ1j: personal_event_no_procedure. Saídas: nenhum item.
- Co1t80GMzhv: insufficient_text_no_qna. Saídas: nenhum item.
- CozY7mdgsP9: opinion_education_no_procedure. Saídas: nenhum item.
- Comg_xhsmvY: aphorism_no_procedure. Saídas: nenhum item.
- CohXXUDOhJz: motivational_goals_no_procedure. Saídas: nenhum item.
- CoXBtfaMRd-: promotion_token_access_no_procedure. Saídas: nenhum item.
- CoW2eLTOi-u: motivational_identity_no_procedure. Saídas: nenhum item.
- CoUfbqauj3q: aphorism_no_procedure. Saídas: nenhum item.
- CoM6uQ3MoOx: minimal_caption_no_procedure. Saídas: nenhum item.
- CoH6AAtrz9l: repeat_identity_questions_no_new_procedure. Saídas: nenhum item.
- CoFQaC5pyQ7: principles_list_not_operationalized. Saídas: nenhum item.
- Cn62UeHJ3Z8: aphorism_information_flow_no_procedure. Saídas: nenhum item.
- Cn0T84tqPrQ: attributed_quote_no_procedure. Saídas: nenhum item.
- CnzO3e-sxCV: personal_belief_no_procedure. Saídas: nenhum item.
- CnrjdiZt818: aphorism_no_procedure. Saídas: nenhum item.
- CnhY-RQsh3d: personal_compilation_no_procedure. Saídas: nenhum item.
- CneoiLJuFS2: new_distinct_qna. Saídas: IGB-0016.
- CnCJPkkhSBy: minimal_caption_environmental_audio_no_procedure. Saídas: nenhum item.
- Cm962TJMGdB: enrichment_existing_intent. Saídas: IGBE-0083.
- CmrrcdWhPkQ: insufficient_text_no_qna. Saídas: nenhum item.
- Cl90_QKKG8y: insufficient_text_no_qna. Saídas: nenhum item.
- DdQvgqnsDw6: enrichment_existing_intent. Saídas: IGBE-0084.
- DdPXRynMRF5: personal_positioning_no_distinct_procedure. Saídas: nenhum item.

## Verificação final

Auditoria importou apenas validate_source do auditor global, sem executar main. Resultado: 182 referências, 0 achados de fonte e 0 achados de contrato. Foram verificados trechos, hashes, campos canônicos, índices base0, envelopes exatos e completude201/201. Isso não representa escuta, revisão visual humana ou aceitação semântica global.

## Localizadores das versões e divergências

- DYwe5ZjkXrh | publicação 2026-05-25T10:02:14Z | IGBE-0004
  - bruto/instagram/normalized/posts.jsonl | sha256 87af97a21c1df26602c108904cc0539411c42a2e8032454d4917d993c2d246f4 | campo instagram_caption | shortcode DYwe5ZjkXrh | hash_scope instagram_caption_utf8
- DXOsdX3DTPv | publicação 2026-04-17T10:34:37Z | IGBE-0009, IGBE-0010, IGBE-0011
  - bruto/instagram/ocr/results/5e8e1c5eef4b96875f7706caebaa6c8906177568e27a6a9248d6afa5988b9199.json | sha256 48600b622299a6b25f7792b1c88ce70a6133fcc4211f67fcb8d4005064e13a4b | OCR base0 [0, 1, 2, 3, 4, 14, 15, 16] | child 3 | candidate c0071de412b8ac2e26187b3fd5b6357f58d369fae03eccec3956b8643762ed78
  - bruto/instagram/ocr/results/f6eab49515f6bc5f3889e69e90ddcf1cc518a9a259e9cf8348d1892e351b2e3e.json | sha256 a6ce580d39544d0ec04117220975f778f2474ff1ba39ca86ea3a94a459d5ba4a | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14] | child 4 | candidate 362d6dab16d8abbb0c092c9194c07430bf4e365e87b5e5ee0cd1372f2bf02915
  - bruto/instagram/ocr/results/1007ecce1d0e050f6ff7a4cbcf5daa10b197fee8acf4490bf97a20ad26c4895c.json | sha256 7c9d0ea810c72dbb993f12c5de20cf13b2c8eb5e1b30a7e601f4d5bc9b341a26 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13] | child 5 | candidate 437abba634a6598f3291675b58396680b9c38975fa7753f455b9dbb7a07a02b2
  - bruto/instagram/ocr/results/576df575f5932c64fed534d92429e7266e325e56161fcc6d9d72953e75d04fc7.json | sha256 4b706bea24ad39d792f22d28806712da7b62f2f3fbbdb29ab23657102e6c2d83 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8] | child 6 | candidate 8f9df6d110817984ab1809f721d96e9936ba4c5df833b3cb0e0cb6b068816781
  - bruto/instagram/ocr/results/ba44f2bb210b51e9fcce678d93fbc29ec18f9371849e42b0f192256bed1becf8.json | sha256 63e8d7e0621ca2c63fe212399507b63fb9fb76925a1f23eed176ab58927626aa | OCR base0 [0, 1, 2, 3, 4, 19, 24, 26, 30, 35, 43] | child 14 | candidate e1b956808824afc7c4d5356d936dc0bf8b362e2f19eac39a4d3ec4eb034e05c2
  - bruto/instagram/ocr/results/6ca5812d157bad37879442655871514e6cd368df908662ac83a14fe296441c53.json | sha256 7e5c36d378d1a6e39bc93515b891ba0454f4c30b90b5270e415f1deefebe735f | OCR base0 [0, 1, 2, 3, 4, 5, 6, 14, 15, 16] | child 15 | candidate 41a2330501074e3fa6a8480a92910d7daee4f135b03bd5b1c5b7f34a9e2d01a6
  - bruto/instagram/ocr/results/45de6bc8a5df4b82db7b4fe3e0e25bd8f08d85adc190e8aca18d147ccce783ef.json | sha256 8dac9a780e8aaf7b5f1606a3b3c7ada86e4153609e8658678698666f123779d0 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17] | child 2 | candidate 5ddc2b7a7712bbcfd3eb8d3bcccacf38d320ae07829951ac700933fba0a1541f
- DXL64kwjTMY | publicação 2026-04-16T08:49:32Z | IGBE-0012
  - bruto/instagram/normalized/posts.jsonl | sha256 b5d50132c7dadecf5c34fe4808b59b71edb9cc054883e2a4dd42b19ddac302d4 | campo instagram_caption | shortcode DXL64kwjTMY | hash_scope instagram_caption_utf8
  - bruto/instagram/asr/normalized/DXL64kwjTMY.jsonl | sha256 ab97fbf9bec6c98f78738727535407e505c9227cd9379d525be03cb75b9f756a | base0 [20, 21, 22] | 90.18 a 102.9s
- DU8TyQEDavc | publicação 2026-02-19T14:10:08Z | IGBE-0018
  - bruto/instagram/asr/normalized/DU8TyQEDavc.jsonl | sha256 79d6bab138a45609417cf6eaa469473bae92d52a52b80001be9e1a5cc04ac85b | base0 [15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25] | 64.2 a 101.86s
- DV3BhAXDSqG | publicação 2026-03-14T09:28:36Z | IGBE-0017
  - bruto/instagram/normalized/posts.jsonl | sha256 7dda87611a5b95399fe4ae2400f8e0f408fcb2144f0709d413497259351be262 | campo instagram_caption | shortcode DV3BhAXDSqG | hash_scope instagram_caption_utf8
- DMxUcQdtJLV | publicação 2025-07-31T11:32:50Z | IGBE-0037, IGBE-0038
  - bruto/instagram/ocr/results/8ba1d38540d3a7b1893c80ee19efc16e598065e04e4ac827721cd7fd6a39c559.json | sha256 d123bcdcbe0bb8d2b2958a8fd6c78cc09372f4f689a35af35c79d9a3989ba611 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | child 7 | candidate 92cd4e4a02da312a7672017e97c6d6e49d65bd7078447e28f4a9a1eec51e0a16
  - bruto/instagram/ocr/results/ca6a648b665705e80c3cfc0bde775d1300be4649993ce2fc23380c35a0247259.json | sha256 c232e73af97c254a7e306b05be6f2a99abf175ba4045586a772a350f5aaa4f08 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7] | child 2 | candidate fe71125f2d802d107479290554045b7cfcceca103b595e7ab463f234ef686aa1
  - bruto/instagram/ocr/results/49c4a7d13a866d5d6525ae7e85f8e50be2d158ca2de4dbc08d56cb1ad45ba8c8.json | sha256 1cfa98d32a9bebc1c448076a281d5bd3b3b9f44f25c25793db4230bdf5547f12 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7] | child 4 | candidate 9839424e5a5c93eebf865ef6aecfbd4cd5cd997536ee057d4b3e9f29a6d48b35
  - bruto/instagram/ocr/results/957c462291be14dae0277c8170430e9b75cc977884568de39875571bc799778a.json | sha256 6f1fd65dbd2a77834b7abd372a0bc800ca5b31d48e928b0e079251aef63566b4 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] | child 8 | candidate 99cfe5a63be5edc046839c1b6fe7d6deec255c321b8a93821ebd50cfffbd9f3a
- C9Ufmt_ueg9 | publicação 2024-07-12T11:02:21Z | IGBE-0067
  - bruto/instagram/normalized/posts.jsonl | sha256 dcc4cbaf54641b2efbd08659aebfebf0542cbb72bb5d71158491ea1f43b869ed | campo instagram_caption | shortcode C9Ufmt_ueg9 | hash_scope instagram_caption_utf8
- C69a0JkNbn0 | publicação 2024-05-14T18:54:19Z | IGBE-0069
  - bruto/instagram/normalized/posts.jsonl | sha256 0516315ba89e17973aa17ebd52678cda15ed85561a9b79b914846e3b1bf6f85b | campo instagram_caption | shortcode C69a0JkNbn0 | hash_scope instagram_caption_utf8
- C6CC-eTtdXL | publicação 2024-04-21T17:30:49Z | IGBE-0073
  - bruto/instagram/normalized/posts.jsonl | sha256 33caba1675a3e0308f19b40510e94b636f89ee88f74050ed8c24b2f26aca95df | campo instagram_caption | shortcode C6CC-eTtdXL | hash_scope instagram_caption_utf8
- C2e6lRvtVQ9 | publicação 2024-01-24T12:29:52Z | IGBE-0085
  - bruto/instagram/normalized/posts.jsonl | sha256 e8a842705709d749ac86a37722e742afa3994abe68f3841b15fa8b657e458fdc | campo instagram_caption | shortcode C2e6lRvtVQ9 | hash_scope instagram_caption_utf8
  - bruto/instagram/ocr/results/d3f09cf27f13c2ff9e6b207f243a92a9ba28a8647c7b7c6ccda986e29bff869c.json | sha256 03f463529172f33c2b2a4960a8e12b5027173eb7223112513482990d914bdff1 | OCR base0 [2, 3, 4, 5, 6, 7, 8, 9, 10] | child 7 | candidate 3abdb753e7dd10ddda2beec33324aa103ddd4266cc0461c2d3b5a009bdca18de
- Cm962TJMGdB | publicação 2023-01-03T21:06:21Z | IGBE-0083
  - bruto/instagram/normalized/posts.jsonl | sha256 aaa3e3827a7790562e0b4ee0b6f7b2aa02bd6208bb84ffc8968aba5c2bdc9d1b | campo instagram_caption | shortcode Cm962TJMGdB | hash_scope instagram_caption_utf8
  - bruto/instagram/ocr/results/92baa7f1e4573d1ba652bf4e5df2d51d6254b6b4451502f89a19c767f9ffb213.json | sha256 656662041dceda4845d75716f22456741ad5c1142ac024575d8e31de4d4aad47 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8] | child 2 | candidate 9adaa19333439a2bcf74214abe91f1b517f61ad8ac757225159e07dbbd3d9291
  - bruto/instagram/ocr/results/2ad4656ac163fe1c5a22f03e76382a79c8bf665ec1ceefa08ca31c2944d1a9f8.json | sha256 85258a28b1c906196f01da3ca5751b53e3b707f9f20eb8f23e097f928c53122f | OCR base0 [0, 1, 2, 3, 4, 5, 6] | child 3 | candidate c0a711d42c71a8eb1668617d1617d3570a195322e183401e6c44e7359adc9c3e
  - bruto/instagram/ocr/results/e060a391faec2ba3b9b8d7acc8d74eeaaef021f1a6c59c5b280eb068bb9c3485.json | sha256 2a56bd821d1c235dca7dd6690127f50a88fef71911f8b440fb5ece4484c18ec0 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8] | child 4 | candidate 8eadee5751ad86f6fa2e247ee6ce41fe183d79ada341dbec164a7285654dbebf
  - bruto/instagram/ocr/results/0bb4af599fc99fe8b57944d055a57ec02733fc382c2160c594728e31705cfbe6.json | sha256 0f2872363c722a32d7a1ad9272f2da6bf991616a5f13f92c9652f4f270b95bc0 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] | child 5 | candidate fe27c55d00eac4ec6fed6080bae882c56c96ea7c94df78d22d2f466413987e8d
  - bruto/instagram/ocr/results/ee5977889e3efabbcc2f9087313ae1226b2ed2c809374c256503bb03c0972bbf.json | sha256 cd7586650f57b939e593551be8fb8bad3e89c99b2849cc09c6b9391609fe178b | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | child 6 | candidate b8f79252d67c13c56053a76af4f674514fb2036791dd44a8e558af739c1bf0c8
  - bruto/instagram/ocr/results/80f60d81afe0f313a16eef4393806db6efbb695b3647aca63dd22eae9cc27b6b.json | sha256 fb3e987b2c94e22f86112909f5080c72bd852ac0d18227fed12d2077096be037 | OCR base0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] | child 7 | candidate 1e50fa1b9ec02516692ab35d00cbfed725bbf39fdb3bf478483ee87d76bd8219
