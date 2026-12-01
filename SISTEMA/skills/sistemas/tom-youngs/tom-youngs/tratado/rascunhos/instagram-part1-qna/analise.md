---
id: tom-youngs-draft-analysis-instagram-part1-qna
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
# Análise provisória: instagram-part1-qna

Rascunhos do produtor, ainda sujeitos a fusões e revisão semântica global. IDs de origem preservados; numeração final pendente. ASR e legendas automáticas não equivalem a escuta humana. Alegações dos participantes não são validação independente.

# Análise do pool Instagram IGA

Escopo: leitura integral do texto disponível em caption, ASR e OCR. Não houve escuta, inspeção visual humana, nova extração ou validação externa de resultados.

Os métodos, etapas, critérios e versões estão descritos nas respostas e nas adições propostas. Fontes canônicas, hashes, índices e envelopes temporais estão nos JSONL; coverage.json registra também as fontes lidas que não geraram item.

Checkpoint: 200/200 posts; 20 Q&As em rascunho; 57 enriquecimentos propostos; aceitos globalmente: 0.

Critérios: comparar intenção e resposta com o catálogo existente; não transformar repetição, promoção ou autobiografia sem método em Q&A; preservar versões e contradições; separar caption de fala e convidados do autor; números são relatos sem verificação independente; confiança OCR não confirma acerto.

## Modelos e procedimentos extraídos

### IGA-0001: Como o narrador do perfil de Tom prepara uma sessão coletiva antes de abrir as perguntas?

No exemplo publicado, ele relata uma sessão de 90 minutos em que começa com uma apresentação de 15 a 20 minutos. Essa abertura esclarece o resultado pretendido e os problemas comuns que impedem alcançá-lo; a caption acrescenta como superar o obstáculo e melhorar no futuro. Só então passa às perguntas, aprofundando cada negócio à luz desse contexto compartilhado. O procedimento é preparar objetivo e obstáculos antes do encontro e usar essa base para contextualizar o Q&A. A fonte descreve aquela sessão e não mostra uma comparação de aprendizagem ou satisfação com sessões sem abertura.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `0a5b8dcbd7da25350bcc2458b4a665fab2843ca57116e4dd5bc8d91bc4d864ae`; caption; localizador DYASfO6NvO4/instagram_caption
- `bruto/instagram/asr/normalized/DYASfO6NvO4.jsonl`; SHA-256 `356e2891a437f98db221ca2dd348ddf0df1725636b84c31840642c4dd21be233`; ASR base 0 [2, 3, 4, 5, 6, 7, 8, 9]; 15.22 a 58.92 s

### IGA-0002: Como o narrador do perfil de Tom usa dados de utilização para decidir quais ferramentas educacionais desenvolver?

No walkthrough de abril de 2026, ele relata coletar quais ferramentas cada membro usa, por quanto tempo e com que frequência. Propõe devolver esses dados ao sistema de IA para decidir quais recursos aprofundar e quais retirar por pouco uso. O critério é observar comportamento de utilização, além de apenas criar ferramentas que parecem interessantes. A peça descreve a coleta e a intenção de decisão, mas não fornece eventos de telemetria, limites mínimos de uso, uma decisão já tomada ou evidência de que maior utilização cause melhor aprendizagem.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/asr/normalized/DWlQCcojXmR.jsonl`; SHA-256 `d810ed176cab52a42d932f59dc3feaa17f7397776ff861f7ed60f6aab0aa92b6`; ASR base 0 [31, 32, 33, 34, 35, 36, 37]; 80.58 a 121.828 s

### IGA-0003: Que justificativa o texto atribuído a Tom apresenta para evitar prometer acesso vitalício a material educacional?

Na captura transcrita por OCR, a mensagem atribuída a Tom diz que informação fica desatualizada rapidamente e relaciona a reconstrução e o relançamento do material em dezembro à responsabilidade de fornecer conteúdo atual. Também declara que não teria oferecido acesso vitalício nos documentos da oferta. O princípio apresentado é alinhar a política de acesso ao ciclo de atualização do produto. A captura mostra apenas esse lado da conversa: não permite confirmar o contrato, as promessas anteriores, os direitos do comprador ou o tratamento dado aos antigos membros. Os comentários sobre a medicina não são usados como evidência dessa política.

Limites: OCR automático sem inspeção visual humana, mesmo com confiança declarada igual a 1. Mensagem parcial e unilateral, sem contrato ou histórico completo da oferta. Relato da posição do autor, sem avaliação jurídica.

- `bruto/instagram/ocr/results/3790270dccd4498fa3c4e18791ec5ebfc6bbeeaaf25e8707f9615e674bbbbf81.json`; SHA-256 `8e027a614d1b084b68886fce1bfcd9e3d4f570dcbdd0eb7ab5458d872e03ed27`; OCR base 0 [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 19, 20]; child 17

### IGA-0004: O que o narrador do perfil de Tom verificava ao visitar lojas que vendiam seus brinquedos tecnológicos?

Ao recordar seu trabalho comercial no Natal de 2015, ele relata percorrer as lojas da região de Oxford Street e conversar com os gerentes. Conferia se as vendas estavam indo bem, se o ponto de venda e a exposição estavam adequados e se a equipe entendia o produto. O caso descreve acompanhamento do canal depois de conseguir distribuição, combinando venda, apresentação e conhecimento de quem atende. Não informa frequência das visitas, metas, instrumentos de registro ou efeito isolado dessa rotina nas vendas.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/asr/normalized/DT5HNHwgGoC.jsonl`; SHA-256 `3705fead4e3bdf16822ed2428b4c47b19862fcc207b53bce5dee9c431dcbb232`; ASR base 0 [23, 24, 25, 26, 27, 28, 29]; 82.04 a 110.517 s

### IGA-0005: Que prática de ritmo de fala o narrador do perfil de Tom usa para se sentir mais confortável gravando vídeos?

Ele relata usar as gravações diárias para praticar falar mais devagar, associando as palavras aos pensamentos em vez de tentar apressar a frase. Na caption, destaca aceitar pausas curtas e o silêncio entre sentenças, inclusive para dar mais peso à mensagem. Diz perceber melhora pessoal. A explicação sobre conexão entre cérebro e boca é sua interpretação e aparece com formulações diferentes no áudio e na caption; a fonte não estabelece a causa da gagueira nem oferece tratamento clínico. O exercício é descrito como prática de comunicação do próprio narrador, sem garantia de resultado para outra pessoa.

Limites: ASR automático e caption, sem escuta humana. Relato de prática pessoal, sem avaliação clínica de fluência ou causa da gagueira.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `49e628b94f375d4b6e8798f54841a9a03162b24a0c1835e2942b643acfc07b69`; caption; localizador DTzu0P7Dei1/instagram_caption
- `bruto/instagram/asr/normalized/DTzu0P7Dei1.jsonl`; SHA-256 `71059f0c925b90c4287add88c62ec94ded1dcb90b486b3bcde0c057394e0704d`; ASR base 0 [12, 13, 14, 15, 16]; 73.82 a 106.58 s

### IGA-0006: Que informações Tom diz incluir em um brief para profissionais criativos?

O relato recomenda um brief claro e simples que explicite o que se quer, as características do resultado esperado, os prazos e os entregáveis. Ele contrapõe isso à instrução vaga que enviou no primeiro emprego, pedindo ao designer apenas para fazer algo solicitado pelo gerente até o dia seguinte. Cita como referência um brief usado para contratar seu editor de YouTube. A publicação ensina esses componentes gerais, mas não fornece o documento completo, um modelo de critérios de aprovação ou evidência comparativa de qualidade das entregas.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `7d57286009cc46871f54dd73524cca384b7ad92211b0c700c64631d362cc36a5`; caption; localizador DTpJPrQAkMU/instagram_caption
- `bruto/instagram/asr/normalized/DTpJPrQAkMU.jsonl`; SHA-256 `9bf8e1a84da5a062184235a432f6cdd938e6eb9a84b81706fc6fde123c96fa07`; ASR base 0 [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]; 27.92 a 102.0 s

### IGA-0007: Como Tom organiza um vídeo de YouTube pelo framework dos cinco Cs?

O modelo tem cinco componentes. Click é definir título e thumbnail, idealmente antes de produzir. Credibility é mostrar por que vale ouvir o autor, com resultados, transformações ou casos nos primeiros 90 segundos. Connect aproxima a pessoa por histórias, desafios e valores. Core Content ensina os métodos e a propriedade intelectual. Calls to Action organiza três convites: um nos primeiros 90 segundos para um lead magnet, um no meio para a oferta e um no fim que desperte interesse no próximo vídeo. O framework reúne embalagem, confiança, conexão, ensino e continuidade do canal. Os 100 mil views e a atribuição de 80% do resultado à embalagem são alegações do post, sem teste que confirme percentuais, conversão ou eficácia universal.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `9ec8b0be20f5d55e5644705b9e5dc3ea821790343d1f3799dcb86bd586095215`; caption; localizador DPEFkZOFb_D/instagram_caption
- `bruto/instagram/asr/normalized/DPEFkZOFb_D.jsonl`; SHA-256 `6751d0e3499359220180e5a793041220045df00a0d607bd4950145520736e5d6`; ASR base 0 [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]; 20.16 a 82.44 s

### IGA-0008: Quais entregáveis Tom anuncia para planejar a campanha comercial de novembro e dezembro no intensivo Q4?

A proposta do evento reúne seis entregáveis: meta de caixa do trimestre desdobrada por mês e número de novos clientes; plano de uma página com dois ou três projetos prioritários; revisão da mensagem, bônus e urgência da oferta; calendário de conteúdo e promoções para novembro e dezembro, incluindo feriados e Black Friday; auditoria do caminho de conteúdo para DMs e clientes; e feedback de pares para testar os planos antes de enviá-los. É uma pauta anunciada para um encontro de um dia em Londres, e não evidência de que essas atividades ocorreram ou produziram um trimestre recorde. O post não fornece as planilhas, os critérios de auditoria ou o conteúdo do bônus chamado Q5.

Limites: Agenda promocional anunciada, sem verificação de execução ou resultados. Caption não é fala; OCR dos slides não foi inspecionado visualmente por humano.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6ce21763ffa85c095bf7ffe394620f47449248f9e272e974f11dcfa395b81f5d`; caption; localizador DNz6UGpWoBd/instagram_caption

### IGA-0009: Que informações o quadro do mastermind de Barcelona pede que cada participante apresente?

No texto reconhecido por OCR, o quadro pede nome, localização, quem a pessoa ajuda e como, além da única questão que quer ver respondida. Esse conjunto apresenta o participante e torna explícita sua prioridade para a conversa. A caption situa as fotos em um encontro de dois dias em Barcelona. Não é possível inferir apenas do quadro quanto tempo cada pessoa teve, como as perguntas foram selecionadas ou que resultado a dinâmica produziu; a grafia do OCR contém erros e não houve inspeção visual humana.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3ccc6078a87491eaaf87671faa150a84ee45777c91312fed5a2201df372b67ef`; caption; localizador DI39NH-NIZB/instagram_caption
- `bruto/instagram/ocr/results/910e642ff0437e0e9ac1b2cf0f3b0d8117b503cefc3c97a6073fc3457d5b9d58.json`; SHA-256 `909fc0efb4257e9cb9cb57c6413adee2f2acf6800f1f9130dd7fcbef7f5a2b29`; OCR base 0 [0, 1, 2, 3, 4, 5]; child 1

### IGA-0010: O que Tom chama de Stoke Index e como o usa para refletir sobre o próprio negócio?

É uma autoavaliação informal de entusiasmo: ao acordar, ele pergunta quão animado está para fazer o trabalho que faz. A intenção é avaliar se o negócio aproxima a vida que ele quer, em vez de medir sucesso apenas por bens ou pela comparação com outras pessoas. A caption usa 11 de 10 como expressão de entusiasmo alto e propõe reconsiderar escolhas quando isso falta. Não fornece escala padronizada, série histórica ou regra de decisão; uma manhã de baixa energia não basta para diagnosticar um negócio errado. A transcrição omite uma negação nessa passagem, por isso a condição é interpretada pela caption, não corrigida silenciosamente no áudio.

Limites: Autoavaliação subjetiva e retórica de 11/10, sem validação. ASR tem inversão aparente da condição em outro segmento; caption é a fonte da condição. Sem escuta ou inspeção visual humana.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3c47568994357fbf25e149b39d5aca95a42709d759297535e8f8cf0572ba4064`; caption; localizador DH6PIvfo42h/instagram_caption
- `bruto/instagram/asr/normalized/DH6PIvfo42h.jsonl`; SHA-256 `e730e49e6be0f6ed29a10cb06561b347c4c11d3e82f4863a3c16c3bb01114f73`; ASR base 0 [2, 3, 4, 5, 6, 7, 8]; 15.34 a 37.7 s

### IGA-0011: Como Tom aplica a ideia da Lei de Parkinson aos próprios projetos?

Ele parte da ideia de que o trabalho tende a ocupar o tempo disponível e relata impor prazos curtos e firmes a cada projeto para criar um limite de execução. Usa a própria tendência a deixar tarefas para o fim como justificativa para definir um prazo deliberado. A peça não explica como estimar o prazo, avaliar qualidade ou acomodar dependências. A frase de que uma tarefa deixada para o último minuto levaria só um minuto é uma ilustração retórica, não uma medida de duração nem garantia de produtividade. O efeito relatado é pessoal, sem comparação controlada.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `c396490c0a91012cab4b1a11e95c5b7b6df91a533b62920e7c63778839e6e8f4`; caption; localizador DCjH77eMxMq/instagram_caption
- `bruto/instagram/asr/normalized/DCjH77eMxMq.jsonl`; SHA-256 `84b6981ee0e4f5bd78074deaa67e014f5941f708f797e95edc0605d502bd7011`; ASR base 0 [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]; 17.94 a 61.76 s

### IGA-0012: Que reenquadramento da objeção de preço aparece no clipe publicado no perfil de Tom?

O interlocutor não identificado responde ao comentário de que está caro dizendo que talvez tenha avaliado mal a importância do problema. Retoma o impacto no negócio e contrapõe uma meta grande ao investimento pequeno que o prospect aceita fazer. Em seguida, o narrador do perfil associa seus próprios investimentos desconfortáveis a maior disposição para executar. É uma tentativa retórica de voltar à importância e ao valor percebido do problema, não uma demonstração de que o preço caiba no orçamento. A peça não investiga capacidade de pagamento, adequação da oferta ou retorno; gastar mais não prova comprometimento nem assegura multiplicar o investimento.

Limites: ASR sem diarização nem escuta humana; interlocutor do clipe não identificado. Reenquadramento comercial descrito, sem teste de eficácia ou avaliação de capacidade financeira. A promessa de retorno10x é crença do narrador, não resultado garantido.

- `bruto/instagram/asr/normalized/DBYYTGytPmY.jsonl`; SHA-256 `bb97aa5832c96521fa8552c52938e5edbc0e6f06de03c6f01abb8ff4897acdf2`; ASR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; 0.0 a 24.84 s
- `bruto/instagram/asr/normalized/DBYYTGytPmY.jsonl`; SHA-256 `bb97aa5832c96521fa8552c52938e5edbc0e6f06de03c6f01abb8ff4897acdf2`; ASR base 0 [13, 14, 15, 16, 17, 18, 19, 20, 21, 22]; 24.98 a 44.62 s

### IGA-0013: Quais condições Tom propõe preparar para uma sessão de trabalho que ele chama de flow?

A proposta é reduzir bloqueadores, como distrações, cansaço e falta de clareza, e preparar três condições: um resultado claro para a sessão, feedback imediato sobre avanço e uma tarefa com nível de desafio adequado. Como exemplo de feedback, cita uma lista em que se acompanha o que foi concluído. Acrescenta procurar trabalho que pareça divertido. O post descreve sua interpretação de flow, sem mostrar como graduar dificuldade, medir o estado ou demonstrar que ele possa ser acionado à vontade; as referências a outros empreendedores e a uma organização de pesquisa não foram verificadas.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e6a53506707e8ea62b7bbad1dad4b22d253d50b9f1ceca29c597ff3c4201565a`; caption; localizador DAqCD5dvOdm/instagram_caption
- `bruto/instagram/asr/normalized/DAqCD5dvOdm.jsonl`; SHA-256 `e20541b5ffbfd1726e422cf25661a268ec2234ca2d958ccae12ef7b75e82bcf5`; ASR base 0 [7, 8, 9, 10, 11, 12, 13, 14, 15]; 33.88 a 79.06 s

### IGA-0014: Que resposta Tom sugere quando um prospect pede preço antes da qualificação por DM?

Ele sugere dizer que há diferentes formas de trabalhar e pedir permissão para fazer algumas perguntas e verificar se consegue ajudar, antes de informar o preço. A justificativa é construir contexto de valor antes de a pessoa julgar apenas o número. A afirmação de atender todos os orçamentos deve ser entendida como texto do roteiro, sem prova de que existam opções para qualquer capacidade de pagamento. O início do vídeo manda nunca dar preço em DM, mas o restante apenas mostra adiar a resposta; não explica quando ou onde apresentar os valores. Isso precisa ser separado dos relatos de venda completa por DM em outras fontes.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `2a5a83877c0440f917f545ef836b71e1160eb77797a5389f308b85a68999d747`; caption; localizador C_xYgy_qEXk/instagram_caption
- `bruto/instagram/asr/normalized/C_xYgy_qEXk.jsonl`; SHA-256 `be1c122a8c6da24fc8d82a26d3fd0febc693be78cd9816bdd8509ed9321396cd`; ASR base 0 [0, 1, 2, 3, 4, 5, 6]; 0.0 a 18.6 s

### IGA-0015: Como Tom separa feedback pessoal, provas de clientes e referências de marketing no celular?

Ele mantém três pastas no álbum do telefone. Be Proud reúne comentários, mensagens e boas notícias que lembram o valor do próprio trabalho. Results reúne resultados, depoimentos e vitórias de clientes para recuperar e compartilhar rapidamente. Marketing guarda capturas de anúncios, textos e peças que servem de referência ao criar. A separação dá um destino a cada tipo de material e reduz o esforço de procurá-lo depois. O relato não fornece regras de autorização para publicar depoimentos, identificação de origem, metadados ou atualização; ter uma captura não verifica seu conteúdo nem autoriza copiar a criação de outra pessoa.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `2ea12712ff34c5808e6008852fc71c936ea08ee7e70e8214234602c842a6a031`; caption; localizador C8b-6CKtBDA/instagram_caption
- `bruto/instagram/asr/normalized/C8b-6CKtBDA.jsonl`; SHA-256 `69a0b30cc1b0759cbf2da7aa1ce583ffe4dc37d22a4a1d26e9db1b78d109eae3`; ASR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]; 0.0 a 83.08 s

### IGA-0016: Quais cinco atitudes Tom organiza nos Levels of Winning e qual prefere nessa versão?

A lista distingue positive active, a determinação de fazer funcionar; positive passive, a expectativa de aprender com quem já fez; neutral passive, esperar para ver; negative passive, acreditar que funciona para outros mas talvez não para si; e negative active, procurar provar que para si não funcionará. Tom prefere a segunda postura: escolher referências de uma vida desejada, imitar a execução e depois modificar. Para a última, o slide propõe inverter o desafio e convidar a pessoa a provar que consegue fazer funcionar. É uma taxonomia motivacional do autor, sem instrumento validado ou garantia de resultado. A orientação de copiar de 2024 difere da defesa posterior de adaptar guardrails às próprias preferências; não devem ser fundidas como regra única. As classificações não demonstram que dúvidas, falhas ou exaustão sejam culpa de uma atitude individual.

Limites: Modelo motivacional do autor, sem validação psicológica ou causal. OCR automático sem inspeção visual humana; grafias originais preservadas nas fontes. Promessas de que tudo funciona com tempo não foram aceitas como fato.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `63f9648c26ac844aebc22bcdcc3de3b231f5d0583f49ed621cca7dedef8164ed`; caption; localizador C7tZ8QQN2pR/instagram_caption
- `bruto/instagram/ocr/results/57d0df0eb5a2af1a9742751f819f6cc720bd16eaaa0746190b5e55683d3d6863.json`; SHA-256 `05a10e602027f69ceab6eb13db6f2aadb9a5e97280699615387b1daec1a63d70`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7]; child 2
- `bruto/instagram/ocr/results/767e07b638a85cda9cce8cb46e9e3813c1ad242fc63a7550ca0a6cc74e64fa1f.json`; SHA-256 `c1f90dfc6ca3bada77cacda0a883489ab30c931eb3254ba955a530a1b8dcddd4`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7]; child 3
- `bruto/instagram/ocr/results/38b25b731ad2f320420fbfc62b7261b8397e34e6f6e230588a6192d46307229e.json`; SHA-256 `439b321ca0690674f6ada953111a96ec984d23fe19569b272db62e625b708033`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]; child 4
- `bruto/instagram/ocr/results/fc8ab6de8ec57566a5aff154c2f847ccaf087bc082cbc29feebc6691b319af88.json`; SHA-256 `71fd7f8670ff979374f498ef80f229440fead997d6e001b2c85cfa8f9054899c`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]; child 5
- `bruto/instagram/ocr/results/9e108d589d5d1cc069f3b32f1a41b7f661164d04d79873a852dd5226919c0919.json`; SHA-256 `ffba6781ccf6b1c9806b51eec8c352e76160cafae294e488ddb210de87af892a`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]; child 6
- `bruto/instagram/ocr/results/ca024ae80a01536426f9eb3f6154b4d2a59e1642f357e8123b1e9ef3a11265f7.json`; SHA-256 `17a9abab6948db4f7e965a8a226673aa337d70301746de030e2c599d3bb5bc4a`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]; child 7
- `bruto/instagram/ocr/results/ad827a715b9c941f4371c8475ecaa4f7d1522aed2a7837a180fd12cbb104049b.json`; SHA-256 `5066d291a6c57406ed8cadc02f95f06e62832c515cc4cb92f06c68f9b873cf74`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7]; child 8

### IGA-0017: Que perguntas Tom usa para entender por que um prospect considera que o programa talvez não seja adequado?

A caption começa por reconhecer a dúvida e pedir permissão para uma pergunta pessoal. Então pergunta se a pessoa participaria caso a oferta fosse perfeita. Se a resposta for positiva, pergunta qual é a diferença entre o programa atual e o que seria ideal, ou o que precisaria mudar para funcionar para aquela pessoa. O objetivo é obter uma lacuna concreta de adequação, em vez de discutir uma objeção vaga. A própria caption deixa ao vendedor avaliar se pode atender à necessidade; não implica prometer qualquer adaptação. O post não demonstra que esse roteiro elimine resistência nem que todo prospect deva comprar.

Limites: Texto de caption, ASR ou OCR revisado pelo agente, sem escuta ou inspeção visual humana. A fonte não demonstra eficácia causal ou universal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bf573e29d4f0875d7b7a93fdccd445a602a0d49126583198f07071c811ee1a70`; caption; localizador C6MfxBRt7t3/instagram_caption
- `bruto/instagram/asr/normalized/C6MfxBRt7t3.jsonl`; SHA-256 `84d788f3c91eb51c08c863bcb87145365411c053d45a940a7d5a00bbbc81afb6`; ASR base 0 [0, 1, 2, 3, 4, 5, 6, 7]; 0.0 a 41.04 s

### IGA-0018: Que arranjo de poupança automática Tom descreve no carrossel de janeiro de 2024?

O slide propõe abrir uma conta de poupança em outro banco, evitar usar o cartão dessa conta e programar uma transferência mensal de 20% quando receber o pagamento. Dá como destino uma reserva equivalente a seis meses de despesas de vida. A fonte chega a sugerir cortar o cartão, o que é parte do roteiro apresentado, não uma condição necessária demonstrada. É uma proposta genérica de separar e automatizar a reserva pessoal, diferente da alocação de caixa empresarial de Profit First. O post não avalia renda disponível, dívidas, liquidez, instituição ou situação de quem lê; 20% e seis meses são parâmetros propostos pelo autor, sem adequação individual estabelecida.

Limites: Descrição de uma proposta histórica do autor, sem recomendação financeira individual. OCR automático sem inspeção visual humana. Percentual e tamanho da reserva não foram validados como universais.

- `bruto/instagram/ocr/results/9d771fe95d73ad16c4367503bdb9de7ae0071a4c1b3a14e771dee81bc2719f4e.json`; SHA-256 `cfe1eea33e43a8be5d81a3d70de7ccf45b0a172afae6e40a3737a0335c4a3a13`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]; child 5

### IGA-0019: Que registros Tom sugere usar como referências de progresso físico no carrossel de janeiro de 2024?

O slide propõe registrar melhores marcas de força em séries de três, cinco e dez repetições e tempos de corrida de cinco e dez quilômetros. A ideia é guardar uma linha de base para comparar a evolução no ano seguinte, em vez de depender só de uma impressão vaga. Isso descreve os exemplos escolhidos por Tom; o material não mostra protocolo de teste, técnica, plano de treino ou avaliação de segurança. Não estabelece que todos devam testar essas marcas ou ultrapassá-las todo ano.

Limites: Exemplos de registro do autor, sem prescrição de treino ou avaliação individual. OCR automático sem inspeção visual humana.

- `bruto/instagram/ocr/results/0f5234d2b46e4341411b3c7b017d76dc63fa4b381818ad739ca3ee0a13c16ef2.json`; SHA-256 `5495c486605bf1ed2243fa3c3a06887b823dce95b696ba6ee1d008093197d05b`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]; child 3

### IGA-0020: Como Tom propõe planejar a continuidade de um projeto pessoal antes de chegar à data final?

No exemplo de um projeto físico, ele sugere definir uma data de conclusão e já planejar o objetivo seguinte, como uma participação esportiva futura, para que a rotina não fique sem direção depois do primeiro marco. Acrescenta ter alguém para acompanhar o compromisso e escolher uma forma de prática que a pessoa considere divertida, inclusive em grupo. O princípio de planejamento é ligar fim, próximo objetivo e apoio antes de encerrar o ciclo. A fonte não demonstra prevenção de recaída, não informa como escolher uma meta adequada e não valida as recomendações alimentares ou de suplementação presentes no restante do carrossel.

Limites: Descrição de planejamento em um exemplo pessoal, sem prescrição de treino ou nutrição. A estatística de recaída no slide não tem fonte e não foi aceita como evidência de eficácia. OCR automático sem inspeção visual humana.

- `bruto/instagram/ocr/results/c9206ba0ff68f4ee0c64cfef5bca503c8c87cbfaa7f68db89383da3a45fdc4af.json`; SHA-256 `c99f94bd231b578eac58a6b6919b30545ba2ac771432356385600231cf42897e`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]; child 1
- `bruto/instagram/ocr/results/da1a02c8848ce4165bd74e49326475e99fab9d2bfe0d148dadd70a2c1e775732.json`; SHA-256 `e20f6e1baca048cef43176d3846a9213e95902c1a72841e3de10dcc7f16e7ce6`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]; child 2
- `bruto/instagram/ocr/results/8d07374a914a2216c7e387f3dd4f17ace6ae83c8d6ea97606525fbcfe5c3de8a.json`; SHA-256 `02a2066aa05275ea4b449dfdf9018af0f8f13b2e0d28d74edcc8f9b46d423e52`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]; child 8
- `bruto/instagram/ocr/results/607d6c099cd7755a71a1c0447ab287be72bdbada7e85a54fc511d6c127d46d0d.json`; SHA-256 `e337d9f03eb8ce596c5363b3b057d52d4596b9df4e32d638ffe19682e74caa30`; OCR base 0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]; child 9

## Enriquecimentos e versões propostos

### IGAE-0001 para YS-0076

Na publicação de maio de 2026, a origem autobiográfica do Diamond é descrita como a troca de publicar nove vezes ao dia em todas as plataformas por concentrar-se em um canal e tornar a pessoa interessante para seguir. A peça anuncia o framework, mas não ensina seus quatro pontos. A caption declara 1,1 milhão em novos negócios e a transcrição 1,14 milhão em 2025; a diferença de precisão deve ser preservada, sem atribuir esses resultados ao framework como causa demonstrada.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `27942e7cd8e57498eed35f2ce51718ab742112060a1ed80b37035e07c994d7de`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/DY4NI7skxts.jsonl`; SHA-256 `29508b38c2c5a4a459144d4f3536aea4e1190ee16df351798d7736798688e609`; 24.6 a 87.46 s

### IGAE-0002 para IG-0007

Em maio de 2026, Tom descreve a minissérie como seis partes e diz repeti-la dentro da onda de buscas do quarto trimestre nos dois anos anteriores. A fala apresenta receita seguindo intenção e queda após janeiro como interpretação do próprio histórico, sem dados de busca anexados, base comparável ou teste que sustente a afirmação de que isso ocorre sempre. Não transforma um trimestre lento em diagnóstico automaticamente sazonal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `489db62c770684621dd5b7c145e29c772270a2eb653cf0ae6ea68a96e2a2016d`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/DYrVRR9kqS1.jsonl`; SHA-256 `17557e86313d0f7469d6399cdc1768f4e3ed33fa29a5a18ddee44ad86c824a4d`; 0.64 a 65.9 s

### IGAE-0003 para YB-0013

Na reflexão de maio de 2026, o narrador do perfil relaciona o desconforto de aguardar o próximo paciente, cliente do café ou chamada à decisão de agrupar suas chamadas em apenas duas tardes, terça e quarta. É uma justificativa emocional pessoal para concentrar compromissos. A fala menciona cortisol de modo coloquial, sem medida fisiológica, e não descreve como converter vendas assíncronas nesta peça.

- `bruto/instagram/asr/normalized/DYM4_Odtz2Q.jsonl`; SHA-256 `385927dbbc01c057cde1c393a209acf2374ed913b7ee312927e073186a83d89c`; 86.05 a 125.61 s

### IGAE-0004 para YS-0076

A peça curta de maio de 2026 enfatiza declarar de que lado se está e convidar a audiência a escolher uma posição, usando uma visão de mundo e oposição ao modo como outros agem. O tom é mais hostil que a formulação de Ollie sobre criticar métodos sem atacar pessoas em YB-0038. É retórica de posicionamento e uma promessa de crescimento sem comprovação, não instrução validada para atacar pessoas ou para obter crescimento ilimitado.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `45f09b7618c640335cd74af136e07441fb413f10707cd1add875ca8b78e0bf8c`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/DX_hJ2OtcIS.jsonl`; SHA-256 `b0ccc9b827ca3749f4ec18bed7e40d8d3769113a4fb4994c570dce08e7d99f86`; 25.54 a 50.0 s

### IGAE-0005 para YS-0064

O caso atribuído a Ben em maio de 2026 ilustra a fase com ativos ainda pequenos: depois de cerca de quatro meses de conteúdo, a caption relata apenas aproximadamente 300 contatos de e-mail recém-coletados e pergunta sobre quando o flywheel funcionaria. Tom usa o caso para falar de sustentar confiança enquanto ativos se acumulam. A comemoração posterior é relatada após cerca de um ano de trabalho conjunto; não fornece um prazo geral nem demonstra o efeito isolado da lista. As capturas de mensagens e métricas permanecem relatos de terceiros, não auditoria.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `4811e4850b9829c80b6b585c2de746e0d37879d6830ecf64a9bdb689b5d5e365`; caption ou OCR com índices no JSONL

### IGAE-0006 para YB-0036

No comentário de abril de 2026, o narrador do perfil enfatiza que a proposta educacional deve entregar transformação e que IA precisa integrar a infraestrutura de dados, arquitetura, sistemas e segurança, em vez de aparecer apenas como um GPT acrescentado ao produto. Relata reconstruir a operação novamente após mudanças nas ferramentas. Essa é sua direção de arquitetura e produto; a peça não entrega implementação técnica nem mede o uso ou a satisfação dos clientes.

- `bruto/instagram/asr/normalized/DXwszXzNRg_.jsonl`; SHA-256 `402c2226ff232808dad228123313087da9bc16df2249856f7c2027c3f8f224d0`; 47.96 a 104.88 s

### IGAE-0007 para YT-0071

O walkthrough de abril de 2026 descreve o checklist de implementação como disponível em meses e semanas, com links aos recursos e caixas que o membro pode marcar. O operador diz enxergar o progresso e o que ainda falta implementar. Exemplifica oferta escalável e caixa no segundo mês e fundamentos de e-mail no terceiro, como roteiro dessa versão, sem garantia de resultado ou evidência de conclusão. Isso deve ser distinguido do plano de desafios mensais mencionado na fonte anterior.

- `bruto/instagram/asr/normalized/DWlQCcojXmR.jsonl`; SHA-256 `d810ed176cab52a42d932f59dc3feaa17f7397776ff861f7ed60f6aab0aa92b6`; 27.34 a 80.58 s

### IGAE-0008 para IGB-0002

Na demonstração de abril de 2026, o narrador descreve uma reunião mensal de duas horas para classificar membros em verde brilhante, verde, laranja e vermelho com base em dados. A peça não fornece as regras de cada cor nem as vincula a uma faixa de NPS; não permite deduzir limiares quantitativos do semáforo. Integrações diretas adicionais com bancos de dados são descritas como desenvolvimento futuro. A fonte complementa a rubrica qualitativa de IGB-0002 sem substituir suas definições.

- `bruto/instagram/asr/normalized/DWlQCcojXmR.jsonl`; SHA-256 `d810ed176cab52a42d932f59dc3feaa17f7397776ff861f7ed60f6aab0aa92b6`; 133.368 a 165.228 s

### IGAE-0009 para YB-0026

Na live de março de 2026, o narrador organiza a entrega personalizada em propriedade intelectual assinatura, camada de dados dos membros e ferramentas/interface que aplicariam o método aos dados para recomendar em tempo real. Relata já construir a plataforma, enquanto novas conexões e recomendações aparecem também no futuro. Prevê que UX e UI, especialmente ferramentas úteis que façam a pessoa retornar, se tornem competências do educador. Não há validação técnica, medida de retenção ou demonstração de que todo educador deva criar software próprio.

- `bruto/instagram/asr/normalized/DWbag9qjZ0-.jsonl`; SHA-256 `8464091267f9c9fb110c57c35ae675faa44f386797ac12ab0674f24e4b742164`; 483.92 a 644.7 s
- `bruto/instagram/asr/normalized/DWbag9qjZ0-.jsonl`; SHA-256 `8464091267f9c9fb110c57c35ae675faa44f386797ac12ab0674f24e4b742164`; 2247.91 a 2315.95 s

### IGAE-0010 para YB-0037

A live especifica os fundamentos que o narrador espera antes de acelerar com IA: método próprio, dados, clientes, tração e processos para atrair tráfego, converter e entregar valor. Formula IA como ampliação de capacidades da equipe. São critérios comerciais de prontidão na sua visão, sem checklist técnico ou evidência de que IA seja incapaz de apoiar qualquer fase inicial.

- `bruto/instagram/asr/normalized/DWbag9qjZ0-.jsonl`; SHA-256 `8464091267f9c9fb110c57c35ae675faa44f386797ac12ab0674f24e4b742164`; 1245.164 a 1426.827 s

### IGAE-0011 para YT-0055, YS-0082

O narrador acrescenta como plano duas experiências presenciais anuais, uma em Londres em setembro e outra nos Alpes em março, além de explorar objetos físicos enviados aos membros. Liga isso à convivência entre pessoas com interesses próximos e ao acesso rápido a ideias dentro de comunidades privadas. O valor de US$5 mil mensais que diz pagar por um grupo é gasto pessoal relatado, sem cálculo de retorno; datas dos eventos e novos objetos são planos, não execução confirmada.

- `bruto/instagram/asr/normalized/DWbag9qjZ0-.jsonl`; SHA-256 `8464091267f9c9fb110c57c35ae675faa44f386797ac12ab0674f24e4b742164`; 774.343 a 955.423 s
- `bruto/instagram/asr/normalized/DWbag9qjZ0-.jsonl`; SHA-256 `8464091267f9c9fb110c57c35ae675faa44f386797ac12ab0674f24e4b742164`; 1462.447 a 1601.627 s
- `bruto/instagram/asr/normalized/DWbag9qjZ0-.jsonl`; SHA-256 `8464091267f9c9fb110c57c35ae675faa44f386797ac12ab0674f24e4b742164`; 2355.87 a 2374.45 s

### IGAE-0012 para YT-0053

Em fevereiro de 2026, o narrador relata interromper, após cerca de quarenta dias, o desafio de publicar bastidores diariamente. Diz que o formato virou uma obrigação de última hora, afastou o planejamento criativo e desfez a rotina de produção em lote que lhe permitia passar menos tempo na plataforma. O caso mostra rever um compromisso de cadência quando entra em conflito com paixão, habilidade e processo de produção. É avaliação pessoal de sustentabilidade, não prova de que vídeo cru ou publicação diária falhem para outras pessoas.

- `bruto/instagram/asr/normalized/DVJssWVDdJL.jsonl`; SHA-256 `15dee89768a9fdea6bf42ce4f288403de0789bf7b70ec3ebef6a7df692bec559`; 23.18 a 142.974 s

### IGAE-0013 para YT-0055

O carrossel de fevereiro de 2026 chama a combinação de educação premium híbrida e enumera insights, estratégia, networking, experiências presenciais, consultoria personalizada baseada em dados e serviços feitos para o cliente com IA. A tese é combinar transformação de identidade, circulação social de ideias e implementação, em vez de apenas fornecer informação. O OCR não demonstra demanda, preço adequado, substituição de universidades ou que essa seja a única oferta capaz de sobreviver.

- `bruto/instagram/ocr/results/27418e9df286414ed1beaf5fb7b8bcd37a5bc9904b15260491a9199ca9205090.json`; SHA-256 `a85d50de555fe9b3893c98b05c48fb0ff253261a76150eec964f3a3afbfc983c`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/b812acd0289ce34a1906e3c57ac46b1fa4adc5fb767b4b1fea5824ccfa43e765.json`; SHA-256 `509aee9bc4be2179c4ec3e4beb97717c7631e65a6e3d650dbd8bba5ac7c10e1f`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/b41369856313877d749f5cd18d0a0a024328273450e86f2908107fa9256f5ce2.json`; SHA-256 `ed4a3cabf581426b3612a0d4d99535ed40a4eb28be493b891acb2b577739ac05`; caption ou OCR com índices no JSONL

### IGAE-0014 para YB-0023, YS-0069

Nesta versão de fevereiro de 2026, Tom descreve a equipe pequena como apoio para deixar tarefas em que outras pessoas são melhores e mira margem de 70% ou mais. A meta difere dos 80% a 95% citados em outra fonte e não deve ser fundida em um resultado único. Apresenta contratação, software e infraestrutura como investimentos na capacidade, mas não calcula retorno nem demonstra a margem efetiva; as funções de edição, sistemas e concierge repetem a estrutura já relatada.

- `bruto/instagram/asr/normalized/DUX3yM_DdGh.jsonl`; SHA-256 `98e4a94ea84a54c7b6bd64baae89bb9ca485b5c4c77294c5ea83aca7f4e9cfde`; 57.42 a 228.986 s

### IGAE-0015 para YT-0053

No vídeo de novembro de 2025, Tom privilegia um único formato de talking head com microfone e câmera e apresenta aparência profissional como condição para interromper o scroll de educadores. Essa é uma formulação mais prescritiva que os relatos de outros formatos viáveis e que sua revisão posterior do desafio diário. Deve permanecer como preferência e tese daquele momento, sem universalizar equipamento ou aparência como requisito comprovado. A proposta de cem publicações e análise de outliers já coincide com YT-0085.

- `bruto/instagram/asr/normalized/DQ1ucRWkf8Z.jsonl`; SHA-256 `ee6c8a9f7b3a30f61c885926a606bdd8359c137d51827f33cd38f1f951008383`; 16.72 a 44.3 s
- `bruto/instagram/asr/normalized/DQ1ucRWkf8Z.jsonl`; SHA-256 `ee6c8a9f7b3a30f61c885926a606bdd8359c137d51827f33cd38f1f951008383`; 58.72 a 92.84 s

### IGAE-0016 para YT-0011

Em outubro de 2025, o narrador relata testar uma variante acionada por novo seguidor: mensagem de boas-vindas com convite opcional, botão de curiosidade, apresentação de minicurso de sete dias com leitura diária curta, pedido de e-mail e integração ao provedor para iniciar a sequência. Depois oferece acesso à VSL e à página de interesse. O gatilho difere do comentário por palavra-chave. A conversão de 10% de seguidores para e-mail e os cliques de 39% e 22% vêm de uma janela inicial de aproximadamente 21 a 24 horas, sem base completa; não estabelecem expectativa geral nem disponibilidade atual do recurso.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `526113efcb926ea09eeb7a381c88836e3b372c0d21904ddd2408fa9ef30a11e4`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/DQMXl-6DZZt.jsonl`; SHA-256 `ec559a472031d85eab5dad1da50ec32602680cc36282766db3ed23f35bbf5ffe`; 45.5 a 107.442 s

### IGAE-0017 para YT-0062

Em julho de 2025, o narrador critica garantias com condições tão restritivas que, na sua avaliação, tornariam a promessa de reembolso vazia e prejudicariam a integridade percebida. Essa ressalva limita a leitura da recomendação de vincular garantias às ações do cliente: uma condição não é justificada apenas por existir. A peça não fornece cláusulas ou casos verificáveis, por isso não permite decidir a validade de uma garantia concreta nem afirmar conduta irregular de um criador.

- `bruto/instagram/asr/normalized/DMZ3L8sNWjK.jsonl`; SHA-256 `6ef79b1d5538f58da4af562be58bd01df7232a1b8c0a396193917584befff711`; 0.92 a 35.48 s

### IGAE-0018 para YS-0007

Em junho de 2025, Tom relata insatisfação com um mentor que cancelava sessões na última hora e, segundo ele, se dedicava pouco aos clientes. O exemplo acrescenta critérios observáveis à avaliação de uma mentoria: cumprir compromissos, pontualidade e cuidado com a entrega. A crítica é unilateral e não verificada; idade, educação em casa ou experiência formal de emprego não devem ser usados como prova de competência ou falta dela.

- `bruto/instagram/asr/normalized/DK2NRKGpkiV.jsonl`; SHA-256 `d91afbda14050981a4a6cb2775987db4374da9a16fb8ef0d7242379150371e6f`; 24.14 a 58.82 s

### IGAE-0019 para YT-0100

Na versão de abril de 2025, Tom descreve um vídeo longo semanal no YouTube ou podcast, cinco posts de feed de segunda a sexta e três a cinco stories por dia, com bastidores e convites ocasionais. É a cadência que relata ter executado, distinta de temporadas e frequências de outras fases. Os aumentos de audiência e receita citados não isolam o efeito dessa agenda e não a tornam frequência ótima para outro criador.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `930604a75fc487cd4aa991ecba04beffcf88a027b9eacb7359fedc03ce2ec7c4`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/DItvNG4PD_v.jsonl`; SHA-256 `9e2f8086becfd5401e6770ce30dfff0526b7aed1c5d48fd5f92f08e55a2d7b4f`; 8.76 a 40.2 s

### IGAE-0020 para YS-0069

Em março de 2025, Tom relata ter tentado contratar setter quando faturava cerca de 10 a 15 mil por mês para evitar conversar por DM, e diz que lhe faltava antes um sistema melhor. Cita a orientação recebida de esperar até 30 mil mensais, mas é conselho daquele mentor no caso pessoal, sem critério de capacidade, custos ou validação universal. A peça anuncia Chat-to-Close, porém não mostra as etapas desse fluxo.

- `bruto/instagram/asr/normalized/DH3qDlGOYRx.jsonl`; SHA-256 `12e84318d17a13fc77b668b67fcd0e9ef90b5dcd5ed886e83eefc7c113b76227`; 31.2 a 66.28 s

### IGAE-0021 para YT-0002

Na publicação de março de 2025, Tom também usa os rótulos sales-based conversion e marketing-based conversion. No primeiro agrupa tráfego frio, equipe comercial e chamadas; no segundo, contatos de marketing que preparam confiança e facilitariam a venda. Esses são agrupamentos e preferências do autor, não categorias excludentes nem evidência de que equipes ou funis causem clientes ruins. A peça anuncia a sequência de contatos, sem detalhá-la.

- `bruto/instagram/asr/normalized/DHMEZLhOs49.jsonl`; SHA-256 `7eef853a6ad8aaeae1d65178bb198b395ac1bd761b24c6b3612715bf9bca3dec`; 20.2 a 62.96 s

### IGAE-0022 para YT-0095

No relato de março de 2025, Tom diz ter colocado o quadro como tela do celular. A meta de £75 mil aparece na fala como receita e também como imagem de saldo; relata US$70 mil recebidos em dezembro e reconhece não ter atingido o valor exato em libras. Diz chegar a 50 mil seguidores em 1º de janeiro e mudar de apartamento depois. Esses resultados e unidades diferentes não provam que o quadro produziu as conquistas, nem que todas as metas foram cumpridas.

- `bruto/instagram/asr/normalized/DHJq7PhNfgD.jsonl`; SHA-256 `6e3a70bec93fd48e462259ad17890682ee7adef25bd2e7bfd72370a06adb2d91`; 22.12 a 87.58 s

### IGAE-0023 para YT-0008

A versão de dezembro de 2024 chama de Trust Triangle a combinação de autoridade, identificação e prova. Autoridade é explicar o mecanismo distinto; identificação vem de paixões, opiniões, hábitos e particularidades; prova inclui entrevistas de caso com clientes. É outro agrupamento dos temas de conteúdo, diferente do Iconic Venn de categoria, método e prova. A fala não demonstra que confiança seja a única condição de compra ou que esse mix elimine chamadas para todo negócio.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `9fbbafa8440c0111a40cd4d39fb639c6355b781441139b6071083ff265f96fc6`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/DD9Py4YJFl0.jsonl`; SHA-256 `dffcd4b79d82cac06af4e7e9f8cb31f850b9ac1e17fe4394792346762f9f64a8`; 11.5 a 55.6 s

### IGAE-0024 para YT-0012

Na publicação de novembro de 2024, Tom denomina Freedom Creator Code cinco preferências: clientes compatíveis ligados a One Simple Offer; flywheel em vez de funis; One Simple Ad em vez de prospecção fria; One Simple Video para reduzir chamadas comerciais; e trabalho abaixo de vinte horas semanais como meta do modelo. São a identidade e os nomes comerciais daquela versão, não instruções completas, garantia de carga horária ou prova de que modelos alternativos fracassem.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b6ebe6a95d72e9cf5105cd54d5f43c6db21e38c8d7199149513b84f00f1e6e0d`; caption ou OCR com índices no JSONL

### IGAE-0025 para YS-0066

A lista curta de novembro de 2024 pede escrever cinco metas do mês e gratidão pela manhã, enquanto a aula longa registrada no item fala em dez metas. Trata-se de variação na quantidade sugerida, não erro a harmonizar silenciosamente. A leitura de dez páginas é situada antes de dormir nesta peça; outras fontes a colocam de manhã. São exemplos de rotina, sem evidência de quantidade ou horário ideais.

- `bruto/instagram/asr/normalized/DB_FFmRC1dZ.jsonl`; SHA-256 `77a11c4add3fb5afaaf5c6685368e6aa84b2b510ccedbcabcd23a50f4645c31f`; 2.48 a 36.84 s

### IGAE-0026 para YT-0008

Na lista de outubro de 2024, os três posts fixados são origem e transformação pessoal, valores centrais e método único demonstrado por transformação de um cliente. É uma composição diferente da versão que explicita metodologia, antítese e identidade pessoal. As duas listas partilham confiança e afinidade, mas a prova de cliente está explícita no terceiro post desta versão; a publicação não mede o efeito dos posts fixados nas vendas.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bb3a0fd8aebba31b37b048c72179b9b55f66d8db2a961420cbe57f010011368a`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/DBa9nI-K20j.jsonl`; SHA-256 `d65f4c4dee5e6a8dbe30f0a9dd88f0d44738569bd879bd29836e5a9832f35741`; 0.0 a 51.74 s

### IGAE-0027 para YT-0008

A peça de setembro de 2024 destaca explicar por que um procedimento importa, em vez de publicar apenas tutoriais de como fazer, para comunicar crenças e relevância da solução. A formulação inicial manda parar conteúdo educacional, mas o próprio trecho descreve educação que muda crenças. Não deve ser lida como proibição universal de ensinar: o framework 5C de outra fonte reserva espaço central para ensinar a IP. A melhora do negócio atribuída à mudança é autorrelato, sem teste causal.

- `bruto/instagram/asr/normalized/DAF_inMP96G.jsonl`; SHA-256 `e7db503e59b2a4b1ee7a05d3f4ab314e09f849bcab215501bce5028795925aff`; 0.08 a 42.22 s

### IGAE-0028 para IGA-0012

Na versão de setembro de 2024, o narrador pergunta se o investimento é muito dinheiro para o prospect e transforma a resposta em argumento para comprometimento e identidade. Diz que casos anteriores provariam a oferta e desloca a pergunta para se a pessoa vai executar. Essa fala não demonstra que todos os clientes com restrição financeira tenham melhores resultados ou que estudos de caso garantam resultado individual; não resolve a diferença entre achar caro e não poder pagar.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1e59298bb1070fc7c3958e9c53319f3a1e14958766c9bf96854a662243ed3b09`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/DADaDhnBvkv.jsonl`; SHA-256 `e6e464e0aefb71bbb347cda37e2d37f2c626e1c3571a6f2d0e13b4c1b575a99d`; 0.0 a 41.1 s

### IGAE-0029 para YT-0010

Em setembro de 2024, Tom declara limites de 77 membros no grupo e vinte na modalidade individual. Relata abrir inscrições uma semana por mês ou quando um cliente termina e libera vaga. Esse é o limite anunciado naquela versão; a analogia com marcas de luxo e a frase de que disponibilidade reduz desejo não demonstram demanda nem devem justificar escassez fictícia. A peça não fornece ocupação real ou histórico da lista.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6a7fc2cf5d3b7de3a1afedf61437e54d02f671e5e84b888a1452b624d5bb9d0a`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/C_z95s_qnZm.jsonl`; SHA-256 `348e440cb00e3ca548c73dc54b071e35e0cf8b4fdf894922bac194e443cd643f`; 35.46 a 60.72 s

### IGAE-0030 para YT-0008

Ao detalhar transformação pessoal, a parte 5 divide a narrativa em queda com que o público se identifique, momento de recuperação e histórico que explique por que ouvir o autor. Usa carreira e condição física como exemplos pessoais. A estrutura pretende mostrar uma jornada próxima da desejada pelo prospect; aparência, riqueza ou uma recuperação relatada não comprovam eficácia profissional ou que o cliente terá o mesmo resultado.

- `bruto/instagram/asr/normalized/C_vOm_utxQF.jsonl`; SHA-256 `86e077ec739e783df15130a0257db7eb4cad0febe0ac42925b33169f12723335`; 0.0 a 76.38 s

### IGAE-0031 para YT-0008

No detalhamento de resultados, Tom pede apresentar o público como protagonista da própria história e o educador como apoio. Sugere entrevistas de caso e histórias de clientes para tornar visível a possibilidade de transformação. É um enquadramento narrativo; os valores e vitórias citados nessa peça são relatos selecionados e não demonstram resultado típico ou causalidade.

- `bruto/instagram/asr/normalized/C_shbG1NSns.jsonl`; SHA-256 `10056ae73b87ee76c00276abe7303d0916700180af9b5b43802da9409e3d37da`; 0.0 a 39.0 s
- `bruto/instagram/asr/normalized/C_shbG1NSns.jsonl`; SHA-256 `10056ae73b87ee76c00276abe7303d0916700180af9b5b43802da9409e3d37da`; 56.72 a 73.48 s

### IGAE-0032 para YT-0013

Na simplificação de agosto de 2024, Tom usa três Cs: conteúdo curto e anúncio de visita ao perfil para atrair, conteúdo longo para aprofundar; conversas por DM iniciadas por CTAs; e conversão por chamada ou documento de oferta. Essa versão mantém chamada como opção, diferente de peças promocionais que a excluem. A promessa de chegar a receita em semanas a partir do caso de Dan não é um prazo demonstrado para qualquer pessoa.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3b95909610681ab2cbaf9eb6e95bac8b0ff5c0e808033d9d8c08e378f44e7e5c`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/C-m_2n5iulv.jsonl`; SHA-256 `d3ea5d33d584995ed5ed63075b7a981ea8ac21c3c1f42b9cec7b603522155485`; 16.74 a 62.16 s

### IGAE-0033 para YS-0081

Na versão de agosto de 2024, Tom relata inserir diariamente um pequeno convite entre o conteúdo normal. O convite pode ser para um recurso gratuito, como newsletter, ou para algo pago. É uma frequência diferente de algumas vezes por semana de outra fonte. A afirmação de que mais ofertas sempre geram mais dinheiro e de que todas as pessoas gostam de ser abordadas é retórica do autor, sem teste de frequência ou aceitação.

- `bruto/instagram/asr/normalized/C-kh--tMcfr.jsonl`; SHA-256 `07d4e7e0edb03319d444c91d473fb9aca61037ef6f00ae46d5da582ee5d2a87e`; 3.94 a 57.44 s

### IGAE-0034 para YT-0090

Em julho de 2024, a comparação ilustrativa é cinco vendas de US$2 mil versus quinhentas de US$20, ambas US$10 mil brutos. A fala começa admitindo que depende da distribuição existente e favorece vender menos vezes uma solução de maior valor quando a audiência é pequena. Também insiste em aprender a habilidade e obter prova antes de cobrar. A conclusão de que isso serve a todo iniciante e o prazo de dois anos são generalizações do autor, não benchmarks de facilidade ou requisitos demonstrados.

- `bruto/instagram/asr/normalized/C94irqKKdKF.jsonl`; SHA-256 `79821b17f2d762f7c8adb2fd39a68d2b83da23ffde32b5098195dcf86bd06395`; 0.0 a 65.28 s

### IGAE-0035 para YT-0008

Uma caption de julho de 2024 atribui a Donald Miller o enquadramento do produto como solução a um problema externo, interno e filosófico e da ação de compra como fechamento da história. Tom associa isso ao uso de histórias de conversão e aos três sins. O post não define as três camadas, dá exemplos ou apresenta o livro; registra-se apenas a formulação citada, sem confirmar a citação na fonte original ou inferir um roteiro completo.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `2dee41d7dba8345d9695c4acf2e541757ffbe0a8ae272864c627846d6c684fce`; caption ou OCR com índices no JSONL

### IGAE-0036 para YT-0013

O caso apresentado como Jake em junho de 2024 usa Discord como comunidade privada junto da lista de e-mail. One Simple Video inclui história pessoal e casos de clientes; One Simple Offer é a entrega de valor sem uma pilha de produtos. A aplicação reforça que comunidade, vídeo, anúncio e oferta são funções que podem usar canais próprios do caso. O lucro de US$85 mil em dezesseis semanas e o efeito atribuído à regra 7-11-4 são alegações promocionais, sem auditoria ou atribuição causal.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `28f19c60a179a6f6375429d48348bd60b5c42ffb12a33489079172b516ba665c`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/43157242857ab4bcc721e7ff17280fbf677f8d56acf3c38bdca9e7c4c6854a6d.json`; SHA-256 `eeb733d15558b88b82ef7f2b44b170af29d06980dc96193f014ba2faa7cf1082`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/45c89130a5d6174b35a89fdf9f61518b6390e5648cf0f37023798c9e9aec33a1.json`; SHA-256 `3d6a0daebc51b4e9a4a2ab34374399668a2ad00f1494b8873ba9b47fb2fec169`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/6fdb81dbe950d2852a64941b78a4ff71c1c0586ae9f311b96493f7b3b8610297.json`; SHA-256 `4eac419a8af2a36c4772cd3561fa528ccad4c97cce009ebe77800ca87c405d9d`; caption ou OCR com índices no JSONL

### IGAE-0037 para YT-0008

Em maio de 2024, Tom relata enviar à lista um e-mail explicitando a vida e o negócio que queria e o que não queria, com convite a permanecer ou cancelar a inscrição. Diz observar zero cancelamentos naquela mensagem e interpreta isso como interesse no tema. O procedimento testa a comunicação de valores com uma audiência existente; o resultado não prova concordância de quem não abriu, não leu ou não tomou ação, e o post não informa tamanho da base exposta ou janela de observação.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `8202533c7ae94274d501a8a23d1b4d2f0d12c8461125c48a981d28db64f87ab3`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/C60vNyYNxlk.jsonl`; SHA-256 `dbeaf2f2cff9ec84aafd4ff057e0000cf2dc7182cedceacd39d0f035e4c57ea3`; 0.58 a 59.34 s

### IGAE-0038 para YT-0005

No anúncio de maio de 2024, Tom relata perguntar à audiência qual tema queria e escolher geração de leads. Oferece o workshop ao vivo por US$45, com playbooks, planilhas, gravação e chamada individual como bônus, e anuncia vender o conjunto depois por US$400. Esse é um exemplo de empacotar sessão e ferramentas numa entrada paga. A peça é uma oferta anunciada, sem comprovação do preço posterior, entrega dos bônus, receita ou conversão para a mentoria.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1eb735dbcd34e0e5ef29fcfedcc5aedac1f3f8519092583bec769f365499db7b`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/C6v9pj_NIui.jsonl`; SHA-256 `fdc37b92984ec2a497bba5b4ed85060ae316cb0fce019e15607fea04413d1dd5`; 10.62 a 51.54 s

### IGAE-0039 para YS-0066

A publicação de maio de 2024 propõe reescrever dez metas mensais todas as manhãs sem consultar o registro anterior. Se não lembrar uma meta, Tom sugere substituí-la por outra mais marcante. Esse é o exercício que recomenda; a memória não é demonstrada como medida de relevância, e esquecer não prova que o objetivo seja irrelevante. A prática também difere da lista de cinco metas da fonte de novembro de 2024.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d08309b9fc7216659d072258f2eebfcc9a3d09735d029fb922220add41614b94`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/797635b12bb8496c7555a67e8389bdacba21220d5701dae88050273a83e8357b.json`; SHA-256 `4ef5105633c808bfa8ae7397103c7f8769dc754e2b6d07b5e3ed44575bbfbfa2`; caption ou OCR com índices no JSONL

### IGAE-0040 para YB-0015

Na peça de abril de 2024, Tom estima concentrar ideação e roteiro em um bloco de três horas e filmagem em aproximadamente uma hora. A revisão para republicar aparece como três meses, enquanto outra fonte fala em seis; são versões de cadência pessoal. O conselho de dedicar 80% ao gancho é uma heurística, sem medida de esforço ou prova de que esse percentual produza mais alcance.

- `bruto/instagram/asr/normalized/C5XzdyeI-lN.jsonl`; SHA-256 `eaaa314062ed5b2663d304084c84a65fcfa86bd339d5d4caecb8488c2496a3e9`; 29.26 a 72.32 s

### IGAE-0041 para YT-0095

Em fevereiro de 2024, Tom chama a primeira versão de Minimum Viable Vision: descrever vida, casa, lugar, convivência, trabalho, clientes e renda desejada daqui a alguns anos; depois trabalhar para trás em metas e projetos. Admite que a visão mudará com o tempo. O caráter mínimo é ter uma direção suficientemente específica para agir, sem exigir que a previsão inicial permaneça igual ou que visualizar assegure a realização.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `7975143131105984d4fc11826f7ac412fdc482b8634a66f2283454b38ba1e849`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/C3ZwTkWtP3u.jsonl`; SHA-256 `01fb608837dff9a50924f7165d1c5094a732ddea3521788bf8e66709050d8b38`; 29.2 a 72.1 s

### IGAE-0042 para YT-0085

Na lista de janeiro de 2024, o microconteúdo é definido como pequenos clipes de emoção alta retirados dos vídeos longos para oferecer uma amostra. É um critério editorial para selecionar recortes, distinto de escolher apenas publicações curtas que já viraram outliers. A mesma lista combina conteúdo curto de descoberta, longo de confiança, captura de e-mail e comunidade; o post não mede retenção ou conversão dos recortes.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6e8e280019abae97983fe49b7e3aff6c4015e41e562ab472c9911d84c9f24c36`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/e86359a9748886bad48dbc567f2592983d61fac9e1a4baca887070899e03131b.json`; SHA-256 `ba485a9b05a01e896f2e50a3109146c79109cd72cec1b0cd76812ece1378037b`; caption ou OCR com índices no JSONL

### IGAE-0043 para YT-0073

A versão de dezembro de 2023 chama o mix de GAP: Growth para descoberta, Authority para mostrar competência e ajuda, Personality para paixões e opiniões fora da expertise. Situa principalmente crescimento e autoridade no feed e personalidade nos stories, como miniblog da vida. Não fornece proporções, e não deve ser igualada automaticamente às divisões 20 peças ou 80/20 de outras fontes. A alegação de Instagram ser a melhor plataforma é a avaliação daquele momento.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6505f1656950b57f0e6444d6ffbe27eeeb3151bda2d3f85c31b6f4e60581ee55`; caption ou OCR com índices no JSONL

### IGAE-0044 para YT-0013

O plano anunciado em dezembro de 2023 distribui atração em Instagram e anúncios, nutrição em YouTube e conversão na newsletter semanal, que convida a uma chamada gratuita de adequação. Em versões posteriores, vídeo longo e e-mail assumem funções com nomes diferentes. O registro descreve um plano para 2024, não execução ou prova de que nunca faltariam leads; as receitas de referência de terceiros não foram verificadas.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `ca092a6b33420bb72aeaa5623563fff2de605315c1bc23f09cd93ecdb0eb3352`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/C0yezj3NOO0.jsonl`; SHA-256 `96049e11d6c6d2deaaa6a803a9d9ef3abc60b7ef2aa403ea596299633da11306`; 7.42 a 45.6 s

### IGAE-0045 para YB-0047

A lista curta de novembro de 2023 inclui Expert Secrets para marca e monetização, Millionaire Master Plan para caminho financeiro, Deep Work para foco, $100M Offers para ofertas e Psycho-Cybernetics para mentalidade. Deep Work é uma referência adicional em relação à sequência longa. São descrições e preferências do autor na caption, sem consulta às obras ou prova de que ler a lista produza renda de US$10 mil por mês.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `92cb50fd2bbdee507f45225db426f506dd300b6d10fd212eaeadcad8af114af9`; caption ou OCR com índices no JSONL

### IGAE-0046 para YB-0035

Na peça de novembro de 2023, Tom recomenda formar um banco de vídeos curtos e longos que responda às perguntas recorrentes de prospects antes da chamada. A intenção é reservar mais da conversa para entender a pessoa e a adequação, em vez de explicar do zero o vendedor e a oferta. A afirmação de que perguntas são apenas insegurança ou de que o cliente não deva perguntar é uma generalização do narrador; a fonte não demonstra que um banco elimine dúvidas legítimas ou assegure fechamento.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b028fa62d07bd6e8f629a5a757a0be60a7bd76880d2fab516db4e525dd09c6ac`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/CzTjyw4swVL.jsonl`; SHA-256 `3b7df06f23efc6d4e839c5fffb74d8f7d94ec22a135bdac1d76abbcda7840948`; 0.0 a 44.84 s

### IGAE-0047 para YB-0047

A lista de outubro de 2023 acrescenta The Mountain Is You, atribuído no ASR a Brianna Wiest, como leitura que Tom associa a lidar com desconforto e resistência. Os outros dois são Psycho-Cybernetics e The Millionaire Master Plan. A grafia do sobrenome na caption difere do ASR; o conteúdo do livro não foi consultado e as promessas de transformar a vida ou enriquecer permanecem a avaliação promocional de Tom.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `cc83b1aa49a40d3ecb722a5693edf4b20dd48edd07a4644976268c62efa1ca19`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/Cy3KsFJMc6M.jsonl`; SHA-256 `c04abc3f156295a73b320d0240059f36fe9bc2b4d00637c7888b693edda1bc00`; 4.6 a 42.8 s

### IGAE-0048 para YT-0009

Em outubro de 2023, Tom rejeita a escolha exclusiva entre pago e orgânico: descreve anúncios simples trazendo pessoas novas ao conteúdo e conteúdo gratuito explicando o que faz, para quem e como ajuda. É uma versão de aquisição de público, diferente do retargeting para seguidores existentes de outras aulas. Também contrasta com a retórica posterior de que o orgânico morreu; as duas falas não constituem uma conclusão verificada sobre o mercado.

- `bruto/instagram/asr/normalized/CydjPzAMYW6.jsonl`; SHA-256 `cb2ea6cada8c64430c3d5f4217188b8e807a7ffb8bd697174122378e9b34e728`; 0.0 a 34.32 s

### IGAE-0049 para YS-0029

Na explicação curta de outubro de 2023, Tom organiza o exercício em três listas: o que ama fazer, aquilo em que tem habilidade e o que o mundo precisa e remunera. O último grupo reúne duas dimensões que aparecem separadas no exercício de quatro partes da outra fonte. Propõe procurar a interseção para pensar uma missão; a lista não é um teste que torne o propósito automaticamente claro nem valida demanda de um negócio.

- `bruto/instagram/asr/normalized/CyAtNwdMVks.jsonl`; SHA-256 `e6a6b24c1a8cd63d59c5da240d4d6e3700a510674bb999a9cf74796fef93eeff`; 16.66 a 41.96 s

### IGAE-0050 para YT-0059, YB-0003

No blueprint de setembro de 2023, Tom sugere quinze consultas gratuitas para pesquisar o mercado e lapidar a oferta. Essa quantidade descreve consulta exploratória e não deve substituir silenciosamente as trinta apresentações de oferta ou cem conversas de outras fontes, que aparecem em contextos diferentes. O alvo de US$3 mil e a previsão de uma venda por semana são exemplos comerciais do autor, sem demanda ou conversão garantidas.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `0a0e0ffdc7546d785a782f6b98add7d57fdbca60b30d60ba9981ea10149550fe`; caption ou OCR com índices no JSONL
- `bruto/instagram/asr/normalized/Cw2E0jrM-Y2.jsonl`; SHA-256 `1b37ae17ef68f057ca3a47f02e097824c374a1cb6d08c7851355cbedaa5d1def`; 6.18 a 60.94 s

### IGAE-0051 para IGA-0015

Na fonte de setembro de 2023, Tom mantém também uma pasta de e-mails chamada Be Proud, para guardar mensagens positivas e boas notícias sem depender apenas das capturas no celular. Relata sugerir o mesmo aos clientes. É organização de feedback e lembranças de realizações, sem evidência de efeito clínico sobre autoestima ou de autorização para publicar mensagens privadas.

- `bruto/instagram/asr/normalized/CwuVhH6MGoy.jsonl`; SHA-256 `b4268f575df490efd130c30a0e46a1030da8233fd5842451dba83cfa43d39c1e`; 27.9 a 56.62 s

### IGAE-0052 para YB-0047

O carrossel de abril de 2023 acrescenta referências e funções que Tom lhes atribui: Rich Dad Poor Dad para educação financeira e ativos; The 4-Hour Workweek para o modelo de trabalho digital; How to Win Friends and Influence People para relações; Start With Why para propósito; The Motivation Myth para ação e hábitos; e Rocket Fuel para equipe fundadora. Expert Secrets, $100M Offers e Deep Work reaparecem. O título promete dez, mas só nove livros recebem resenha detalhada nos slides disponíveis; a décima justificativa não foi reconstruída da capa. São avaliações do post, sem consulta às obras ou validação de suas promessas.

- `bruto/instagram/ocr/results/1c565ce6168af91f12bf61fe455818b8e853aef4cfc9d82c8723dac53dbc8433.json`; SHA-256 `b642c90f625e882691efb5ed785f6401fbab750ad0f988b6e50bbf544bb8f473`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/8f39a2e0944356c366f84951c714ccaf2b478bd23cb7aa3cd8231c6e32d99a87.json`; SHA-256 `ee41d3ada5ff03528dc8f759e1ad5454a84c66b6e3ae39eae92de24bd77c8c80`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/2e5d4305b8ef13bd4921b28f2308d70f492d6cb2c08421e38156dd77aae91fb9.json`; SHA-256 `e53fdcc6c951c0fecbbff12d28e8dc8055269b50f95d35f897d4db7390766ca9`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/fd9af41cbfd2c89154262ed37065e641a0280a7da5af1a5f5a0eb232e6f3bcc1.json`; SHA-256 `ba956f8a186d25eb5263ce8548d41f7f50d22a44abd48b78e09b628213bd6c68`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/b4424d251fcba84ac022c6c1a62c6d4e48ff1898b8858fdf2858f0452c103c4b.json`; SHA-256 `373ce6bd9e3aca607988531d3e902338d491da232eaa323c22046c773ba0f9ca`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/d0af4049d2dbfb001efef3e53b961f9604ea6d628788c36d7a7e9cdd9b46a751.json`; SHA-256 `739ed81d9e7ab99b71db9862f0f604554d40d3cdd78a16d606ed284e698d41df`; caption ou OCR com índices no JSONL

### IGAE-0053 para YT-0012

Em março de 2023, Tom dizia aceitar pessoalmente os riscos de hustle e burnout e relatava dias frequentes de mais de dezesseis horas entre seus pares. Essa posição histórica difere da ênfase posterior em limites de agenda e rotina de liberdade. É uma preferência e relato daquela fase, não evidência de que jornadas longas sejam necessárias, eficazes ou seguras nem confirmação da rotina de todos os pares.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a0eacb85fc2eedbb67b36d42beb7e9dc3f21e1c72442b66ccaebb80774cbb83b`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/f0edcc2891f4116ff566148ed81a1e8c56c2548eeb4f4b089cefbada574cddfa.json`; SHA-256 `4ebc38146a4ad95769f19ec88b3718fc2926141aa570edc78bfc28d61c79bd5d`; caption ou OCR com índices no JSONL

### IGAE-0054 para YB-0008

O carrossel de janeiro de 2023 atribui o Character Alarm a Eric Partaker via Sahil Bloom. No exemplo apresentado como próprio, Tom usa 7h para fundador com gratidão e foco, 14h para atleta e 18h para estudante que desenvolve habilidades. O slide anterior tem outro exemplo de 7h, 9h e 17h, incluindo família; não são todos os horários deTom. São versões diferentes do modelo de 6h, 11h e 14h relatado depois. O post descreve lembretes de papel e intenção, sem validar a explicação de condicionamento ou efeito sobre metas.

- `bruto/instagram/ocr/results/2360441572990a64de3074fea60d3a046fccb9b54cb7eb8a8144ec2d44a15d9e.json`; SHA-256 `d9ffbcb8ce5372308952b650097977c054e9def42858c27c76e5a1f018fdd3f3`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/2a90f7244e4356ecfeea3c10efadda49877af0740d3fcbba6558e2cf225276b7.json`; SHA-256 `905f826f9e7703929d885e5026b1fedc7e8a79cc6e615dcb874f2a591ca959bd`; caption ou OCR com índices no JSONL

### IGAE-0055 para YT-0085

Na postagem de janeiro de 2023, Tom chama a regra de Law of 100 e a atribui, com essa grafia na caption, a Noah Kagen. O OCR diz que ele não se permite sequer pensar em resultados antes de repetir algo cem vezes. É uma regra pessoal para adiar julgamento inicial, mais ampla que o exemplo posterior de cem posts; não é limiar estatístico nem motivo para ignorar feedback, perdas ou riscos durante as tentativas.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bc184c15f42bccb57e81444c1360e73a2f6f1f5d636df620bc8906814e2cd3d9`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/62019869c45f853366b84a9fc383338cfc911af4541699bac05bb47f4382ba76.json`; SHA-256 `f85ee71201f356f0bdb473ddc1c3bcb0954219bf6327885de9126b97fc7c8271`; caption ou OCR com índices no JSONL

### IGAE-0056 para YT-0095

No carrossel de janeiro de 2023, Tom acrescenta uma pergunta de decisão: escolher um papel ou referência e perguntar o que aquela pessoa faria diante das opções. Nos exemplos de negócio e criação, associa o papel a planejar, criar e publicar. É uma heurística para tornar comportamentos desejados visíveis, sem demonstrar redução mensurável de fadiga ou sucesso em 99% dos casos. Imaginar a decisão de uma referência não substitui considerar as próprias condições e preferências.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `ff5e0895a908d12823d05146eeab7cfd9b141bb1e97dd4fe59980196a9a6af43`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/f95c51b9dbe76bf0ae5a1cdce2bb87652f83deb48a7e24a1dbf57280147c6472.json`; SHA-256 `2f030aa7794861dfbc8e17e65e78f30b17d9fc9d3f2062be00ef6b74504bb603`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/fa565f0528e7d53eff420a810f91cf2965cd9fd34ef9482e6641f1a29c5b0a5a.json`; SHA-256 `4eee5cf0a909e0e20fc5972f119bc3654e4b17316ca433683a7cf698d07f6269`; caption ou OCR com índices no JSONL
- `bruto/instagram/ocr/results/bd5193f4be2dc16f16ceabc1a6cb51d0a14022d1e2aae41032187e91e1fd4720.json`; SHA-256 `da59f5e66a69cd2efee44b8fda9e76595409cfc70cb3b1a53edffaf9ce04bb1c`; caption ou OCR com índices no JSONL

### IGAE-0057 para IGB-0012

A caption de novembro de 2023 agrupa três exemplos de hábitos em cascata: inscrever-se em eventos que criem prazo e compromisso, reservar uma hora de leitura antes de dormir e registrar a alimentação. A leitura é uma hora nesta versão, enquanto outras peças usam dez páginas. O post não mede as cadeias de efeitos ou mostra que uma mudança cause as demais; as alegações sobre sono, inteligência, alimentação e transformação em doze semanas não foram validadas. O ASR contém música e não é evidência de fala do autor sobre os hábitos.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e546ada3832b0b01448d8c94ab4c59bcbdb56c3b2fcca33335d01bc98a12f7b5`; caption ou OCR com índices no JSONL

## Registro de leitura por publicação

## DY4NI7skxts

Reitera a passagem de volume de publicações para foco em um canal e expressão do caráter. Não apresenta os quatro pontos do Diamond nesta peça. Caption menciona 1,1 milhão e ASR 1,14 milhão; ambos são autorrelatos de 2025, sem auditoria de causalidade. Comparado ao Diamond já descrito em YS-0076.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0001.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `27942e7cd8e57498eed35f2ce51718ab742112060a1ed80b37035e07c994d7de`
- `bruto/instagram/asr/normalized/DY4NI7skxts.jsonl`; SHA-256 `29508b38c2c5a4a459144d4f3536aea4e1190ee16df351798d7736798688e609`; segmentos base 0 [0, 33]; envelope [0.0, 87.46] s

## DYrVRR9kqS1

Versão promocional da tese sazonal já registrada em IG-0007. Acrescenta minissérie de seis partes e janela Q4; nenhuma série de busca ou causalidade é demonstrada. Todo caption e todos os segmentos foram lidos.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0002.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `489db62c770684621dd5b7c145e29c772270a2eb653cf0ae6ea68a96e2a2016d`
- `bruto/instagram/asr/normalized/DYrVRR9kqS1.jsonl`; SHA-256 `17557e86313d0f7469d6399cdc1768f4e3ed33fa29a5a18ddee44ad86c824a4d`; segmentos base 0 [0, 18]; envelope [0.64, 65.9] s

## DYU7uCKNBH1

História pessoal sobre simulação de medicina e uma discussão em aula na adolescência. Não fornece método de negócio ou orientação distinta. A fala ofensiva é contexto autobiográfico, não recomendação.

Disposição: personal_story_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `79e200556220c2518e0e8679d611ee72e827f7978a4ccecaf8256c9ee8e2389f`
- `bruto/instagram/asr/normalized/DYU7uCKNBH1.jsonl`; SHA-256 `0290722306b753abacd5c2be27383c8245a42654c01e53f98268175cff5721fa`; segmentos base 0 [0, 29]; envelope [0.0, 128.652] s

## DYM4_Odtz2Q

Reflexão pessoal sobre antecipar atendimentos e agrupar chamadas às terças e quartas à tarde. Complementa a proteção de agenda já coberta; a referência a cortisol não é medição clínica.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0003.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `68d0b622fb2aac5e8271699f546db144c7c522c40907c663ca9e68c8f431fa83`
- `bruto/instagram/asr/normalized/DYM4_Odtz2Q.jsonl`; SHA-256 `385927dbbc01c057cde1c393a209acf2374ed913b7ee312927e073186a83d89c`; segmentos base 0 [0, 30]; envelope [0.0, 127.89] s

## DYASfO6NvO4

Método distinto de preparação de sessão coletiva: contexto antes das perguntas. YT-0064 cobre reformulação da pergunta, não esta pauta inicial. Extraído um Q&A sobre o desenho da sessão.

Disposição: qna_and_or_enrichment. Q&As: IGA-0001. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `0a5b8dcbd7da25350bcc2458b4a665fab2843ca57116e4dd5bc8d91bc4d864ae`
- `bruto/instagram/asr/normalized/DYASfO6NvO4.jsonl`; SHA-256 `356e2891a437f98db221ca2dd348ddf0df1725636b84c31840642c4dd21be233`; segmentos base 0 [0, 9]; envelope [0.0, 58.92] s

## DX_hJ2OtcIS

Reitera opinião e oposição para criar afinidade, com linguagem hostil. Não criar conselho universal de hostilidade. Comparado à formulação de Ollie sobre criticar métodos e ao Diamond; registrar a diferença de tom e a ausência de teste.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0004.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `45f09b7618c640335cd74af136e07441fb413f10707cd1add875ca8b78e0bf8c`
- `bruto/instagram/asr/normalized/DX_hJ2OtcIS.jsonl`; SHA-256 `b0ccc9b827ca3749f4ec18bed7e40d8d3769113a4fb4994c570dce08e7d99f86`; segmentos base 0 [0, 11]; envelope [0.0, 50.0] s

## DX_XieCDYZX

Caption e nove candidatos OCR integralmente lidos, incluindo texto truncado, baixa confiança e resultados atribuídos a Ben. História ilustra a leverage trap já coberta, não um método novo. Não converter receita, ROAS ou capturas em resultado auditado. OCR de plano de aquisição é incompleto e não permite reconstruir a operação.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0005.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `4811e4850b9829c80b6b585c2de746e0d37879d6830ecf64a9bdb689b5d5e365`
- `bruto/instagram/ocr/results/94606ec54e5ba889f566b8152ac0831e33c392ed54cea68473dbd737e8097445.json`; SHA-256 `c3f34e4e8a1bd88bcc38985891158378804054f4f8198d89f34c187006d56d99`; observações base 0 []; child 0; candidate aead28733471e440e040171d84311fc7399e4ac59d6ef8401f22bb753fc5937b
- `bruto/instagram/ocr/results/be909cb5c46dd0c5bebf077656c4a44b53ad0cb2eb1c84e8f2497aba10cfaa86.json`; SHA-256 `fdeb2467493cd36d8f6be1df6a1a736a3a5cfd2516720b132a4d1868dd49d2de`; observações base 0 [0, 62]; child 1; candidate 8279846146f3f73cb351694825cd031c824efd3d330fba8bcda6f6600134f5a5
- `bruto/instagram/ocr/results/524bee8fe9c806451039aa7c3744c370f54e198b37f8a58043b7305cb0e03b7b.json`; SHA-256 `3739f3779861830e9e5d463d9233fca0813b97daf6e59bfecd7937da48dbb144`; observações base 0 [0, 13]; child 2; candidate 0b5861e3d5642457986880a018d85b384a2d05c24bf9e103fe50fdc2e06f888c
- `bruto/instagram/ocr/results/3697b1850fcc34fb17a2faa0b58d7fc8684978181cbb6ca8cefae28695887a68.json`; SHA-256 `8e3bb985bcfb3c7c1028ca83c3886bf9c781f7cae20c523a47fde9f236e7e76c`; observações base 0 [0, 6]; child 3; candidate 106a59d66b9e3c592c07a339bf7817d7067ce4212c0872df7c966fa29709315d
- `bruto/instagram/ocr/results/8e12f9bba1219049b03d119f9c1ee66fc24df470e058939ecd6207049ce89c26.json`; SHA-256 `3869caedcbb781c283d94aa3dad032c3b82d1f9ed6b4e556b834acdee47d6bce`; observações base 0 [0, 10]; child 4; candidate 4436b1167f34b60aa26f4f13c1de53503d6c56c8c19ab886f45014a649fba230
- `bruto/instagram/ocr/results/a6541e39b43732b494e43780d61f02bf1c1298e170b552a4e172eb68a9a457e7.json`; SHA-256 `b105f33e0082c3cb2a25335d4cf1fcef58f524cc8a51e74127e5dacab02b921d`; observações base 0 [0, 11]; child 5; candidate c00a9662071aec86d035b9bb55b0b159407cb7f0a727f1e8831cccda9dad0cba
- `bruto/instagram/ocr/results/f1c27b274bb5e7e9eb7f13c2b01baaa68c1506702fec28d8bf290663cc535293.json`; SHA-256 `c5f58e3a04dabc231224fde79d7a386c3f98e6ed0c7f4d6348d5beea16d4925f`; observações base 0 [0, 6]; child 6; candidate b5e753aa35d045d46ff5304a31fa541adcebec53baaea9656d41119994b2e143
- `bruto/instagram/ocr/results/63e03e1f2b181940ea41a92e144c33db797efe2978ad7d7e3fb9aba56e6124d1.json`; SHA-256 `2045538f369cbcbfa18b1a8dcbb944adae8773c7e65e0f46299e1837cdfde639`; observações base 0 [0, 24]; child 7; candidate 59827995d3c6e7bae96b31d86ca27caa94ba675a7db23da262b05454ef5e74a6
- `bruto/instagram/ocr/results/57b144b975bec4aeb3dd5af1ef1a4ee1b03f161788bc6395c0ffb929aff05e28.json`; SHA-256 `fbb0cf2ed9184cc71a5c4520c1ec2dbf1cdcdad0a8b80266b4f45f1004286a93`; observações base 0 [0, 40]; child 8; candidate 92caa383e5a9b69503deb3f67b34b2d2bbfd66d8c1c9667e7b3063350243f639

## DXwxW6Wt7M2

Relato de risco, dívida e liberdade para jogar golfe sem pedir licença. Números de caixa pessoais e motivação, sem novo mecanismo ou processo. Não inferir recomendação para abandonar emprego.

Disposição: personal_motivation_no_distinct_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3f2c82493b893ebfe9b9fdf1367d11969f1f31d9c7f1ad849ec2ea14fa35c973`
- `bruto/instagram/asr/normalized/DXwxW6Wt7M2.jsonl`; SHA-256 `19cea98a19ff69255ea84f2d0eda1f13c6f068f1244308419297e21655c4d7cc`; segmentos base 0 [0, 26]; envelope [0.0, 157.088] s

## DXwszXzNRg_

Fala inicial de terceiro sem atribuição confirmada e comentário posterior do narrador. Mantida separação; alegações sobre demissões de empresa externa não são usadas. Reitera IA como infraestrutura de dados e sistemas, já coberta por YB-0036.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0006.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `fd64043e373ca2db9274cc9ec7364b7af0249369264037e9bfd7a1b962a6e323`
- `bruto/instagram/asr/normalized/DXwszXzNRg_.jsonl`; SHA-256 `402c2226ff232808dad228123313087da9bc16df2249856f7c2027c3f8f224d0`; segmentos base 0 [0, 18]; envelope [0.0, 104.88] s

## DXrHZZ7jQdV

Promoção de vídeo sobre personalidade e crítica à terceirização de voz à IA. Reitera YS-0076 e YT-0054 sem ensinar os quatro passos; CTA alterna PERSONAL e PERSONALITY na caption. Não gerar item artificial.

Disposição: reiteration_promotion_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `003119464a53e85199c02745582cc90309fa683603bc59ae20f714c762349d55`
- `bruto/instagram/asr/normalized/DXrHZZ7jQdV.jsonl`; SHA-256 `87eae19969f29b28e6caf4be4e75a5d46629614b137011ff0c568b0d66d9d4e5`; segmentos base 0 [0, 14]; envelope [0.0, 82.3] s

## DW--GBPjfi-

Anedota de roda riscada ao estacionar e analogia com mantra de golfe atribuído a Rory. Não fornece procedimento replicável e não demonstra que cautela cause erro. Sem Q&A artificial.

Disposição: personal_analogy_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1fd37e9abaad35f8af95ca4131646b2e972ac4baa103f5325c60b694660d6d01`
- `bruto/instagram/asr/normalized/DW--GBPjfi-.jsonl`; SHA-256 `717a406640dc450cd945e1a6174b6d82ecc6e284cd466ff94ddeb1e5c9f7b70e`; segmentos base 0 [0, 22]; envelope [0.0, 99.38] s

## DWlQCcojXmR

Walkthrough textual de plataforma: checklist implementado, telemetria de uso e semáforo mensal. Distingue recurso relatado como existente de futuras integrações. Novo Q&A apenas para telemetria; checklist e check-in enriquecem temas existentes. Sem inspeção da interface.

Disposição: qna_and_or_enrichment. Q&As: IGA-0002. Enriquecimentos: IGAE-0007, IGAE-0008.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `449bf78f5e0950fe6abf1d9d5dabad8061e700d376f1a72b18f80d521afeb0b2`
- `bruto/instagram/asr/normalized/DWlQCcojXmR.jsonl`; SHA-256 `d810ed176cab52a42d932f59dc3feaa17f7397776ff861f7ed60f6aab0aa92b6`; segmentos base 0 [0, 50]; envelope [0.0, 177.808] s

## DWbag9qjZ0-

Live de cerca de 43 minutos inteiramente lida em caption e 534 segmentos. Alterna cozinha, previsão e produto. Sem nova prova de resultados. Modelos de IA, prontidão, valor humano e pares já cobertos. UX/UI passa a ser competência de desenho de ferramentas úteis e recorrentes; previsão não é evidência de retenção. Cozinha é contexto incidental.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0009, IGAE-0010, IGAE-0011.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `dbf115b854965f03d8a703a152d1cc93d4cfc6dd46aff679dddc8def97a14c50`
- `bruto/instagram/asr/normalized/DWbag9qjZ0-.jsonl`; SHA-256 `8464091267f9c9fb110c57c35ae675faa44f386797ac12ab0674f24e4b742164`; segmentos base 0 [0, 533]; envelope [0.0, 2605.75] s

## DWZGSBLDWER

Repete transição com estágios e renda clínica já coberta em YS-0028; detalhes sobre novo cartão e crédito são autobiografia, não novo método. Nenhum aconselhamento de crédito extraído.

Disposição: reiteration_personal_story. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `2fc85e9a13bac858ad69062a25b94ed99e5ebb967848fa371d0acfca19dc883a`
- `bruto/instagram/asr/normalized/DWZGSBLDWER.jsonl`; SHA-256 `3bd92f9cca0b5281565bd024f18e8c3e0ea3bebea2bce5d71958d915830b3331`; segmentos base 0 [0, 27]; envelope [0.0, 150.154] s

## DWEJ08SDT-v

Recompensa pessoal com compra de esquis após preparar workshop. Sem critério transferível para orçamento, marco ou recompensa. Preços e promessas de workshop são relatos, não gerar conselho financeiro.

Disposição: personal_reward_story_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `076b49459a1a0e7b557a8626c3ff71330d3cb34ffd8e74266f212949ef62e4a4`
- `bruto/instagram/asr/normalized/DWEJ08SDT-v.jsonl`; SHA-256 `5163689b2d3261b198aaf2fa17527ed4542207cbcb33abd0286c7adf07258e4a`; segmentos base 0 [0, 19]; envelope [0.0, 108.0] s

## DV6btTvjTBr

Caption 10/52; três áudios sem segmentos por erro e todos os 17 candidatos OCR lidos, vários vazios ou ilegíveis. Texto de transporte, placas e cenário sem método distinto. Falta de áudio é limitação explícita, não conteúdo presumido.

Disposição: insufficient_available_method_audio_errors. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `77b00fcecf5be6b5c146dc106abe1e6f54c68b1c76e2bdc8897508dc42e176e8`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s
- `bruto/instagram/ocr/results/eedb37d6a60391b8c473e60ce79487c5b08ac5a17e849b08c197885eea1c67e5.json`; SHA-256 `0e478859630fe9761825096b33d16e13d7c5b0c4dba88d2a425c3ab59ef88b51`; observações base 0 [0, 2]; child 0; candidate 09ad1a506707b23d023b46189839d59f02f5911dc33ed5b7a42289165563eca2
- `bruto/instagram/ocr/results/beb5c7ae094e6370af48ca9d2ade1e360ee746380d572585410db833490390eb.json`; SHA-256 `840b27c5a19202e6291a15fa4c6a42e8b8c686816ebbcb499dcee4713182a187`; observações base 0 [0, 1]; child 1; candidate 54f6101f7bf137e393aa2bfecc4bf983c20c8fbd8c2eb2fc21175fafb25e2c59
- `bruto/instagram/ocr/results/70300835680f569248cbf06fe562b028d13f83e2ac5bdd356e60a20230515526.json`; SHA-256 `d692afbb514ed2ad48903b7659923543af1e07f6e7916f251e1cd2b5ca326a62`; observações base 0 [0, 4]; child 2; candidate 3a3e8de3ff52065a94362d3f68977048a33cea1942655a5d4a36da3112443694
- `bruto/instagram/ocr/results/eed3f1e808d9eeb129832f68ea7a57b3d0f97b0e0e8191cde7ed43602fd844a0.json`; SHA-256 `e4550a0902130b4439b74e558217417a4e089c2a384937f639e7a7520fe0ecbd`; observações base 0 [0, 0]; child 3; candidate 46be35b64a05a9ad509cb15ed17fe261b2954a4d14d980ee4f8dce6625a486f4
- `bruto/instagram/ocr/results/c8f0d986cb3ef45abde04fff117ee243d5af2a7659a24ff27050e3e72b2260af.json`; SHA-256 `4388163272e5470b955a4a2990edc31320ff43a1c67b07c929bc6456a7518672`; observações base 0 [0, 1]; child 5; candidate cac678b6ba573790b6092cb8b9eb105b2e6763d2c155db93120166d52e67d0a5
- `bruto/instagram/ocr/results/fd755e4949262e86474fe3ad4df86836fcf4aa1558817da60f16c0798cf4588a.json`; SHA-256 `bc46146edacb5efb28d22850cd0344c7c8c555159b9488910a226228623bc764`; observações base 0 []; child 6; candidate 24b221539c17cfbffb3549559e096ca492d6d0b8969f260b5afef69349767e5c
- `bruto/instagram/ocr/results/2a117340937a62c464e9c30bca829abfb3c1ba2b2ad0ec1f222d634a616426b5.json`; SHA-256 `f763595ba603a7e048a512d9eb6611ebfc2306d23beede5b6642817ed539a94d`; observações base 0 []; child 7; candidate f7c837207c442a022df83d78b5a889b404d5c9e68d7b1b5b24410a08a528bd01
- `bruto/instagram/ocr/results/ed81e5ab1fb3a40fe9fc30e754879f637f20bf50a586b16a9b5c93e0d4e6584e.json`; SHA-256 `482a8b8b43bb1c166d0763e281876b04c309e16be50388fd7e0b37a9d1a116f9`; observações base 0 []; child 8; candidate c9e45d7682be40aaa549fc427f33f177da1e7ba2ed4e1bd98d591f9f0f4717ea
- `bruto/instagram/ocr/results/4e3f35ae7c71ea4a6837d696a9ace4d5202c7bc2d8e4ab02636a7a2ca9bb304b.json`; SHA-256 `c611e9b5145bbbfaaa018a216da86914a48433ac975a56f122204186ce79f50f`; observações base 0 [0, 0]; child 9; candidate 107b0ab13af42cbb9c6a2ae8e6782ccf6bd883449e447a6be50386e3182b31e2
- `bruto/instagram/ocr/results/1e557a3f554a056e54e5bbeffe902cec014a8698c9e93e3ac3cc6c4842c04c01.json`; SHA-256 `97a1fab5888c782d44f6342b27a4775192424c73f01d11f88049213479af2af7`; observações base 0 []; child 10; candidate 31775103cd270552424fc144b2f6e9185c1aff28c9b896af7e21c8220d74f2dc
- `bruto/instagram/ocr/results/422abd8dcd467ae69babfca9340bebbaaaf21a3b33b50570177012d7a991a04a.json`; SHA-256 `5b846e962d728eaffc1088dc0d97b2651e519650217ad03a09baa8c4a4bf69c5`; observações base 0 []; child 11; candidate 43451b9e21eabd5e6e8cdf126d0e7620bdc1cb7a0422ca5176d5c1930e0b40bc
- `bruto/instagram/ocr/results/0e18ad277cfa44b879a85a318feb9ad173960541ccdc571c7f4468edea5a0bca.json`; SHA-256 `3566aba801e80a08098ebdc9e619af1f5b2cb15a90f4fa036047aa935473a01e`; observações base 0 [0, 1]; child 12; candidate be9f805963b69caaf7e81320a932980349bd16a8486c3059a0355b50d4141c6d
- `bruto/instagram/ocr/results/1c953d431eabf6179c5a3618c972712a75c94a475945269488f5426c3a406576.json`; SHA-256 `688de3453d61b19c72824a434bccb3c2d3e5ac255a3becc06f6ea07517c92ba0`; observações base 0 []; child 13; candidate 0f248b1b6dde6ff0a6184c8d5601bc8570a24554061fed1e6d653c8102eac0ba
- `bruto/instagram/ocr/results/f0b02403e9362427a4491cdcbff054053b51129982aaf953295cee5831093d52.json`; SHA-256 `f8a2615b1b51c104676f534ff82bbad4d590e769ecdaf7328edece56ae2a4d5f`; observações base 0 []; child 15; candidate ca0fd7f27b7d3e2cafddbb6ebe547c1006fc68c7fcddd01815763ca2070b875d
- `bruto/instagram/ocr/results/2f1f9934febec0406edb7df87b22a48de5d34d07b4ffaca561aa10b3159dace7.json`; SHA-256 `0b57a419f4eea8b6b7f361b1525e3ca7959f56c97f2f77249c6e204124b158e4`; observações base 0 []; child 16; candidate c2f4092909d84addb22c3c0d6d6c221e4e5c76f9638cc2834d5b295df3de9163
- `bruto/instagram/ocr/results/c6c864c76d542953aef74cc9db9e0bd8382807a854d5311c6df2a8fd22e9882f.json`; SHA-256 `8125917b6ebb1324ea2d186612f71ea47a3fc3a25844606ea67b867ae0076419`; observações base 0 []; child 17; candidate 438bb73191e66d558a52c89387c9d89eca6c46e6f0e6e1da939d566d9371e7a5
- `bruto/instagram/ocr/results/5656bfaec80708923ea8584b55152bf84e89de635fe401cfc27845520a57a46b.json`; SHA-256 `ac8420b596db67dc2556976361683a19326f5759e8d22982e626897fa64206fc`; observações base 0 [0, 0]; child 18; candidate bb00cf8dd1b8539d2ca13f47d4f09fa07043314743e131246267ac9f7a02ce9d

## DV6TBRAjS_Z

Ironia: caption esclarece que não está fechando o coaching e anuncia sessão de marca. ASR satírico não deve ser lido como cancelamento real nem prova de substituição de profissionais por GPT. Reitera valor de suporte e pares sem método novo.

Disposição: satire_promotion_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `0fc0662e410057b1ae7d08a02376ed54cfa0c0bc6d35acd4ac57832002faee51`
- `bruto/instagram/asr/normalized/DV6TBRAjS_Z.jsonl`; SHA-256 `3da36134bae289d71ccd762093b161d982b97ddf39fd9e710f7e6c770a8e9b35`; segmentos base 0 [0, 17]; envelope [0.0, 84.34] s

## DVJssWVDdJL

Após 40 dias, narrador encerra desafio diário por falta de alinhamento criativo e atrito. Versão contrária a tomar conteúdo cru diário como regra. Enriquecimento da escolha de formato sustentável.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0012.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `bruto/instagram/asr/normalized/DVJssWVDdJL.jsonl`; SHA-256 `15dee89768a9fdea6bf42ce4f288403de0789bf7b70ec3ebef6a7df692bec559`; segmentos base 0 [0, 35]; envelope [0.0, 142.974] s

## DU0_b-djXL-

Reflexão de dia improdutivo e adiamento de palestra; intenção de retomar amanhã. Sem método adicional além de priorização já catalogada. Não transformar autocrítica em regra de produtividade.

Disposição: personal_reflection_no_distinct_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `accba61c7c05da27f7c3102197a83e1fb970147bff547557b4d27eae87146ee4`
- `bruto/instagram/asr/normalized/DU0_b-djXL-.jsonl`; SHA-256 `d22c99d4f71fea2f8f785313a809310c7772ea20c639d97063a23a4f76ab9ea7`; segmentos base 0 [0, 22]; envelope [0.0, 75.42] s

## DU0jwhfjan1

Caption e 16 slides OCR lidos integralmente. Modelo de educação premium repete identidade, experiência, habilidades e implementação já cobertos; lista de componentes enriquece YT-0055. Afirmações de extinção, queda de matrículas e 105k/m não são verificadas nem usadas como fatos externos.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0013.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1b8482595ef19494bd7802a1f2386b10fa46fa1645cb605a531fa166dd8257e9`
- `bruto/instagram/ocr/results/589cf3c93fe3389779146a7d4b6094866a77d22ff93ca714bcd12aea6f35d10b.json`; SHA-256 `d9cc8e9455f732cd9bf4763036c725773d6c265a67263f60392039905a3e7193`; observações base 0 [0, 4]; child 0; candidate 72c20acd1bfbc85156a3a44f9a520fb87f3ae7e12404d1b441aa123b9cd863cb
- `bruto/instagram/ocr/results/75a62968b9e35888d5bad4797477aedd5612c1ea5a0c917ec95df001cdd3a1e2.json`; SHA-256 `185d3e5b773164c6297df596a425f5bfe4775a571641516e615eb73f5822301d`; observações base 0 [0, 6]; child 1; candidate 339103a0b543bb868ab8a142f4091e97fc92cdabfa2e7b30d1961bf7e51811ac
- `bruto/instagram/ocr/results/eff73308ea0b47852fa784dcfb7855de527443c5406d910536f16b103461e08d.json`; SHA-256 `12a4d9b8bbf53a1719548dae48feb83b2ff00a985badde73e07e5b9875be6e6c`; observações base 0 [0, 4]; child 2; candidate ba441361948cf4096c1b3e1f91a69ae16042190a1633d9b176cd8ffe540c0a37
- `bruto/instagram/ocr/results/a8a19d75c9f6b1f51b7a01e806bf8abe6253612fa66960c1d1d95fe435fb7c58.json`; SHA-256 `981337e8aa2927ad266246cf44d8dc0174796a9d81686e69d58ddfd25698305e`; observações base 0 [0, 7]; child 3; candidate 304e2f2bc80252159bd1befdb8bdb3cf43797963f407576bbf892f53da5523a1
- `bruto/instagram/ocr/results/27418e9df286414ed1beaf5fb7b8bcd37a5bc9904b15260491a9199ca9205090.json`; SHA-256 `a85d50de555fe9b3893c98b05c48fb0ff253261a76150eec964f3a3afbfc983c`; observações base 0 [0, 11]; child 4; candidate 7163c1c7923d6fdb253253890cae19e4514475e8ab4591a61379263c095d3429
- `bruto/instagram/ocr/results/824b95a5ab13ef1d0708b0747079fd7c2303e614b4c976f3ee7debc96ce6f4eb.json`; SHA-256 `da210283e8e10aae91dd5898204b7b0eeab4d70725ea756807e5d32a327c8dcb`; observações base 0 [0, 4]; child 5; candidate 8c68815b0afe73152ec560de8c47d0c0d1e0ecc75b1d6c59a2c19965dcacf81b
- `bruto/instagram/ocr/results/b812acd0289ce34a1906e3c57ac46b1fa4adc5fb767b4b1fea5824ccfa43e765.json`; SHA-256 `509aee9bc4be2179c4ec3e4beb97717c7631e65a6e3d650dbd8bba5ac7c10e1f`; observações base 0 [0, 10]; child 6; candidate a43c1338ad88378709c121fc4bdfe008626e92f0f3dca1015182969d16a9bfd7
- `bruto/instagram/ocr/results/a2903e518605750e71617ab193b4f77f5f699e743ae3007ee6784826e9202be3.json`; SHA-256 `f460b926ab467e8dd34ce264694f590f21e1085d19a543fb2d02fcd33e02ee65`; observações base 0 [0, 6]; child 7; candidate 69f8c860388e7fd4f13b8968b5644f48d3d0110daa6db17912b86f764ad1c2cc
- `bruto/instagram/ocr/results/59cfe14ed0536abd45e1f4148191b977772c4bc43d4eefe974d9e051a4607783.json`; SHA-256 `bff564f7b3dac2dff57bd6b9a8d8b245254b7100f843ebbcc79d9709032c65b1`; observações base 0 [0, 6]; child 8; candidate b730cc02cff43999372bdce775ef97b60f0ebee2632b50c82664e01ebf6c740d
- `bruto/instagram/ocr/results/df86d6919d2492d1c0618dc5f8c7b6d6b2843f84295c573f6c716c00d3c7c508.json`; SHA-256 `4c297a8258b88ae8bc6e02ae113607d8dd8a8c138a0faf0aaf63fc75e5e3ea8b`; observações base 0 [0, 7]; child 9; candidate 88efe9e471e9c2fecfe8daea7c7e766a18ab45d21fb42684a162812c45561b03
- `bruto/instagram/ocr/results/3dd3cb5cc2069d6dd1a3613fd76534f890a11983c1730cd4400421f665e8c43f.json`; SHA-256 `c7dcdd1b7e64c4e80e328a0b8b5f0ebba075a76328909a031ffad55653adaf4e`; observações base 0 [0, 6]; child 10; candidate 6acd9ae0395f53271acb812b8ccff9ac8f80a42bd4d3bec768efbc536e7e7bcb
- `bruto/instagram/ocr/results/b41369856313877d749f5cd18d0a0a024328273450e86f2908107fa9256f5ce2.json`; SHA-256 `ed4a3cabf581426b3612a0d4d99535ed40a4eb28be493b891acb2b577739ac05`; observações base 0 [0, 7]; child 11; candidate 9317ba286e92b6d1c5027455c7853b98411b1c1b984f4cd5f9e23c9945bef4a9
- `bruto/instagram/ocr/results/97e1fc23c6c580ced6a07e4fbe2c95fab56fe9b00d0ef2acd432cdc28700bb71.json`; SHA-256 `eacf6bd52678ea4ee4ba0318583e0ddb7e0739f38d51b3a12f0887befd3acf10`; observações base 0 [0, 4]; child 12; candidate 8995f43eb667685333b9806cc0e7a498543b55b5666d1e1e2f8d42efaf6b89d3
- `bruto/instagram/ocr/results/b1d70c2cb175c4e2cd6100716f865c6de5db07a1b45506706c1e1caa7921432d.json`; SHA-256 `aac4dfaab58ae6801cb13f4809a1fd71b03b41090940cdb353686643ca2025e9`; observações base 0 [0, 3]; child 13; candidate 70daa2204e338569a4f2354d3a69188679562bd906d82bf67f06f82f0040c71d
- `bruto/instagram/ocr/results/101991fb6e19a24d1a69c3a89e91eefc61783baf22bb7020b198d2e55ee7b4fe.json`; SHA-256 `3e00e13484a7ee757a36636744b6048c125086ba11b090b6480e0dfe8e042959`; observações base 0 [0, 5]; child 14; candidate ff1d4a57f3e95aa066a6c8f3321c3aa10dd7e4a3c8a87af7f8be831691ad2dee
- `bruto/instagram/ocr/results/40c9852cbcf11c08ca240f68a69d3ff9db9043236c9d7787d0e15d85656ce704.json`; SHA-256 `7665255d5fb2249a149dd9acc7988c7969c67ea3d0c694f15068fc6e4f7481fe`; observações base 0 [0, 32]; child 15; candidate 5dbd2def11b21bb8af798f99e3af61425b8a82bef5496764efabf15d04f8c0e2

## DUgA9cejda_

Usa exame corporal como analogia para linha de base, meta e indicadores de entrada e saída. Reitera medição já coberta. Metas e percentuais corporais não são orientação médica ou nutricional extraída.

Disposição: reiteration_measurement_personal_analogy. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b03ad045c804e902469759ba9dbee18fb8c0a80497fb6d338c7dd6529e770b1d`
- `bruto/instagram/asr/normalized/DUgA9cejda_.jsonl`; SHA-256 `b5c416d2bdcb7f4887acd8b153ae13c2e1da731de4ff83c5d667dc785f5dda4f`; segmentos base 0 [0, 17]; envelope [0.0, 102.7] s

## DUX3yM_DdGh

Repete três contratações já cobertas em YS-0069. Versão de fevereiro de 2026 fala em meta de margem 70% ou mais, diferente de 80 a 95% de YB-0023; preservar versões sem assumir margem realizada.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0014.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `02f68f27e2af05a01ada4070dc492780ec7595efe151fb658d92850739607dcf`
- `bruto/instagram/asr/normalized/DUX3yM_DdGh.jsonl`; SHA-256 `98e4a94ea84a54c7b6bd64baae89bb9ca485b5c4c77294c5ea83aca7f4e9cfde`; segmentos base 0 [0, 34]; envelope [0.0, 228.986] s

## DUQiU27gOcd

Relata férias em janeiro e entrada em sprint de fevereiro e março com oito semanas. Cadência e preferência sazonal já cobertas em YT-0023; não transforma observação de vitórias de membros em prova da tese sobre estações e energia.

Disposição: reiteration_personal_sprint_calendar. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `97d240d8c80d2805374059db8839ab80c33baa712bf860b9fdaece0a98ecbcd4`
- `bruto/instagram/asr/normalized/DUQiU27gOcd.jsonl`; SHA-256 `89747ad082576dbb99b13268f59aec5e69d0213f9b6114739c8d8d067c38e067`; segmentos base 0 [0, 23]; envelope [0.0, 86.68] s

## DT-2gbBjUF-

Todos os 17 OCR e dois áudios sem segmentos lidos. Fotografias, métricas e aforismos sem método novo, exceto posição escrita sobre acesso vitalício e conteúdo desatualizado. Extraído Q&A limitado ao texto da mensagem, sem presumir contrato nem lado ausente da conversa.

Disposição: qna_and_or_enrichment. Q&As: IGA-0003. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `85fd1a02b7383523f595706d89509f4e13e137424649af3ed664dcd3922ea370`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s
- `bruto/instagram/ocr/results/9fb568e04ee71f32d08e8dcf5a0027fe885fe86e3d55ffca4858ddcc5edc3381.json`; SHA-256 `6067678a8e22323008d8486dc8ecfd7bf3e7b42e43c1e816f0ea9f0c34af7cc9`; observações base 0 [0, 1]; child 0; candidate 9159fb059524f1181f3c8d86d0e4b88fcf64891fa8ea3cb40f5bdeb4bf70a29c
- `bruto/instagram/ocr/results/deaeab41524d02d5b4522ae4597e8ceeb61228845c5c740dc8831120d7a28e37.json`; SHA-256 `d8a6c87ef81dd91b7fff94ded0b6fb571d7bad0ebd150812f9109835b383fc3e`; observações base 0 [0, 1]; child 1; candidate 92e1932f2f8032f6949e6fecf04c0e5515ea8afb6d91c9782ef8a908da6f9f9e
- `bruto/instagram/ocr/results/60565315f1b622cc796510e861c0ab2bd39b375f3ef4d511e99f6d1a8e2e372c.json`; SHA-256 `33f941174c28d74c9381a64536cb01cc695916edbb99e7a2076f592d70791535`; observações base 0 [0, 1]; child 2; candidate 69f3e8610c869859cddff4e763b9746a108c4ff18d0a8ae8305104729086950f
- `bruto/instagram/ocr/results/af8c20454daeb8a683810aecbf852c3e96827a556b1d0cdda172df46b20e7be9.json`; SHA-256 `fc41edab143ddf57c56a06536700f7c9c7488e21c12dd0afcf438482c2a879bb`; observações base 0 []; child 4; candidate 4b48548e3827d5f7b6e9700adc8cd02a87dab3e648bb14f45e845844a1e672a8
- `bruto/instagram/ocr/results/f04d551c100970c527003ab53d227af4d251414f8ecf6ba3b3231cabb92312cd.json`; SHA-256 `ebdf07fc900eb0d45ce83cf3e3fdbb6a392c17563757f6d3479c701bad725bf3`; observações base 0 []; child 5; candidate 108c98a24632c40a13a5dd0bcca5032ffebce2b838ab118bca6ff4cdb72927d4
- `bruto/instagram/ocr/results/a54eeb9b337947f8c6b077c62726695eb055b4957c3257f06323e442eec0c414.json`; SHA-256 `7d1820e66b43d91c40dc278d8f9114cacbfa71d30bbf0abc93ac70f2b253ed70`; observações base 0 []; child 6; candidate e7b1745c39becdeb42daf9b1db9f9d31b3c494ec351e4b1fe22a2e9f95769716
- `bruto/instagram/ocr/results/c3a0e5f2bbaadac18f332306b1192033f7b4d003c90f953f6fe2c4520a39039e.json`; SHA-256 `c2142ae7afe57a049e8edaca0452455a2ad1c040d5a0d0f5193d01095c4c580c`; observações base 0 [0, 4]; child 7; candidate 5bfa13e59ea01dfcf74f1e325b8c423574c337655de777c0680afb995999519f
- `bruto/instagram/ocr/results/7c1191a1291783b5f69083a72d55591d6d7949ddd80bf796751714d5b59c3182.json`; SHA-256 `4a4525fd08716ed3d6ed2dc29e0020d2a416c5e99341c0be80e5fcbceac22cd0`; observações base 0 [0, 7]; child 8; candidate aecbe81c41838e760fe8f07024f152f65c8cdb323a054b4ef4ec0f20b4658ef4
- `bruto/instagram/ocr/results/145283bef80731ead865724674e8366440284d5f40f469bd2fcec4df297b3c13.json`; SHA-256 `44e0151a28fe9f80f1c26d6f24ab0a5b5a87a4fb0e9e05ef7bfdb7951eecf351`; observações base 0 [0, 5]; child 9; candidate 6480b894fd9c80fdf064b9051fb5abfab0137e886e01011745d07cbcb9135b5c
- `bruto/instagram/ocr/results/e4649358837838ae7cf0ebe294f1b54bae3a32e3218759ec235344ce2f16f5f8.json`; SHA-256 `e9ccfd9736d7ecf5fb164ae18759c8087c7effc3896017faad395f573bad3a49`; observações base 0 [0, 11]; child 10; candidate 05d3914e5e4b9f5580d73d3e0d76009953ee0d824fdf2451058f7cfe5cfe9604
- `bruto/instagram/ocr/results/35c6ea30db5f76aa1f74d7e12d575ebfc255e1ad7b537a8f26f83a000a44984d.json`; SHA-256 `e40218f4f07cebe9adf883956a844522639cd6fc59bd04c33e17b6d51199fdac`; observações base 0 []; child 11; candidate 7eb96e41054b4a7a72896f1ea6eeb141c8379b9a6f3b5f489fa01c3cee191c9e
- `bruto/instagram/ocr/results/b6a095e176239107b252bec0f9502743fade734ef7fed35540f363c3d9bfa82d.json`; SHA-256 `e2e71c9f1e13f49ac1912c0fc164a9e32ff5dee13218b4c7313bc885c6acfbf8`; observações base 0 [0, 4]; child 12; candidate 2f5f3e29355332d869b2ac0c2edd9298f7154602e2bac78823008fbd1b14a8e4
- `bruto/instagram/ocr/results/4acb16793197625a48d1c99ef4d93b3d5ad88fc3dfb58621be05644a60e503cc.json`; SHA-256 `51fafa74cd5333a921019a4fe3e521a139bf22074f92d5c456d57c3a45e39609`; observações base 0 [0, 2]; child 13; candidate 9d2e6aa5d6548e6d52a632620145d6dd0c9a507a43639b0183956c7610668aa7
- `bruto/instagram/ocr/results/a4fce041118d759c21e900dc841f4fbe99c5212dc958768dea0b9799bbcceff8.json`; SHA-256 `afa1315ddfeb789019d5339295aeeaf6651c869707a63c1215ad4713e63bf293`; observações base 0 []; child 14; candidate fa484e571154ecbcac4ce807c84de494165c20a183803d57441a9ac5c6fcc9d1
- `bruto/instagram/ocr/results/53eaab39fd2f46ae77150e65d842240168d30e2dac52c30f0df8efa46d2bfb3c.json`; SHA-256 `d8e24c9300681bbcbaf3b0469ccc25c1519e6498e88efd6287c4a1372d23122e`; observações base 0 []; child 16; candidate 11240ac996600fcad4d6b7650b548fe34a8486c38aa7d8104c1a69cd4bbac4bb
- `bruto/instagram/ocr/results/3790270dccd4498fa3c4e18791ec5ebfc6bbeeaaf25e8707f9615e674bbbbf81.json`; SHA-256 `8e027a614d1b084b68886fce1bfcd9e3d4f570dcbdd0eb7ab5458d872e03ed27`; observações base 0 [0, 20]; child 17; candidate 7fb06bab235c2e6fcb7b5bf7becea236327c86616061b4b901c1a6a08fcb5460
- `bruto/instagram/ocr/results/9e65c5fcd735579579e3d5b91fedf831b411b56e31242ed331745b3a7765cb9d.json`; SHA-256 `16c8a4c4008c4d18063157324a44832481a2e3f1dbe6366c9ce040274595f144`; observações base 0 [0, 6]; child 18; candidate e73f0277fc72cd669f757734ad9ce7c621f892e5664e29176fd9fd43a9a53c8a

## DT-Z7mwDSz7

Relato de frustração após falhas de gravação e sensação de alívio ao limpar e passar roupa. A alegação de redução de cortisol em 40% é referência de segunda mão sem evidência anexada; não extraída como orientação. Caption sugere reter algumas tarefas, mas não apresenta método de delegação distinto.

Disposição: personal_stress_story_unverified_health_claim. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `948b425e22bc4c56270d115a49d4ac2e3f408b55ae3a3afcfe5c160644ec486d`
- `bruto/instagram/asr/normalized/DT-Z7mwDSz7.jsonl`; SHA-256 `63bd69c6b8544984d4ed39e7079c496a4b73925cffc679634b587458c70c3fe7`; segmentos base 0 [0, 22]; envelope [0.0, 113.5] s

## DT5HNHwgGoC

Autobiografia profissional com procedimento concreto de acompanhamento varejista: gerente, vendas, exposição e entendimento do produto. Extraído apenas esse escopo; narrativa de aprender habilidades e prazo de dez anos já coberta.

Disposição: qna_and_or_enrichment. Q&As: IGA-0004. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a2fd9486947c29373c8db1b02f002424900b91f36f7f85118e0f7322ca9483e5`
- `bruto/instagram/asr/normalized/DT5HNHwgGoC.jsonl`; SHA-256 `3705fead4e3bdf16822ed2428b4c47b19862fcc207b53bce5dee9c431dcbb232`; segmentos base 0 [0, 40]; envelope [0.0, 174.977] s

## DT3LsqxDXHN

Caption sobre diversão e fotografia, 20 candidatos OCR de cenário lidos. Sem instrução fotográfica, receita ou método de negócio. Não inferir técnica a partir de nomes de câmera e filme.

Disposição: personal_photos_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b96b81f86d33dd8f3f01eded4f451023aac6ce79c156d7d6b33c3837b8bb7bcd`
- `bruto/instagram/ocr/results/caae3712506b9c98448266d4e060e05a180b611f1b25c866c73a3a68f0283e6e.json`; SHA-256 `13b38cde4a073252d9e4324533e7ddddcb9db8bfc469a3049cb72719eda377ff`; observações base 0 []; child 0; candidate b1a879c29ca9f317aba254b48405161f2d1f35372864a94e99dc07ade8beb9c3
- `bruto/instagram/ocr/results/fb263857bad3247367abc26bced970e6741652bbc668c76b290509c937795e4c.json`; SHA-256 `a70f29ce797f654afeb34a8eb8f6f14b4ea7f732577b147839139d5ac4753445`; observações base 0 []; child 1; candidate d978e54a9278648e82b2a96924a512d0a583d9a2a8fc3cf3884db21f9af53303
- `bruto/instagram/ocr/results/4629f0effd023c94dccdccd9c76deaf39157c25256d16ad647f094e14e9c805d.json`; SHA-256 `bc3bf16bf115362bba37a2dc28047dd34820d9cab5a765eed5cbd4f042a17d9b`; observações base 0 []; child 2; candidate b2c65fb76a7bebd3ca656f821102ef5b5a9f5a0b1b8aec00697a359871971c84
- `bruto/instagram/ocr/results/fc76576c36022df047b1c46601161f662e50117bbee53d40513482b61e5e5ccf.json`; SHA-256 `e756a394fa3b652ca9c7ae6df313b2b2e5a12a044e2b0fc56006f7357869f697`; observações base 0 []; child 3; candidate 26cc67c678ce66f049d849151424c614069f9ef8903d8bd7fe6a8cef1472c051
- `bruto/instagram/ocr/results/261b3c7f03b9cc636bb45dcdc52e23480e9c8656b5f95fa8479e865f70d2eb1b.json`; SHA-256 `d9f0c286e29aeca2243e179371d38baa1203a9e79286b57eeb310a2ce5d7c22b`; observações base 0 [0, 0]; child 4; candidate 9e1a1e302f99d95cde19aab0072d98744b31f01a362f460d4cb93b52c2c467fb
- `bruto/instagram/ocr/results/03313e867d7e5c97eac0c7f5f7adeb8085c846596a4ac43ef198f8829383ee6e.json`; SHA-256 `20ec2f74cd0546ec86634507935508c1bfce7ccb9512d15a6baf113f3b258888`; observações base 0 []; child 5; candidate dc094e93e0f7e301c1ba2846594da66da0bb864922fa2c8f1ccc4fb8ab6c6b35
- `bruto/instagram/ocr/results/4bf0c3e9a30671e6b8b72010b0ee241b199607bb61a5ac2a66c5d3e4ddba510c.json`; SHA-256 `b0c67eb12bab17311ddebd71830cf68db43421291608d5dfc5d4a82d82049158`; observações base 0 []; child 6; candidate b0b39060194a2310767ed06d8d59651daf154c048d4310671fe1c137f6d863ad
- `bruto/instagram/ocr/results/e342c6a7d322b90b49e525842f6ff99e6b0d451703ad7ea5765a22282b8457c5.json`; SHA-256 `8564a70911adfb14e3a084469862ca96a9de1cacf9895c7915d6daca5f34434d`; observações base 0 []; child 7; candidate 8141437ee40bca2e0c037791f2fe783dc6ce0a7f5d43855156c4afa76e611354
- `bruto/instagram/ocr/results/d881cb09235396e9a9171b9b88d03a5a4f987ce696a9b19318e1f94591709899.json`; SHA-256 `33c4423efcfbe8697d83b1fa6007c5ad1fadaf8e1730ba6e1ffa75788673f268`; observações base 0 []; child 8; candidate 85e9c84d6ab34034b4d4feaf33e901d8c2a01c7e72455cc48e54d99a4f6a905a
- `bruto/instagram/ocr/results/108e8362b511807c23bc71c44042c60ea3240a18efa74a2ad564ae0d8505e49d.json`; SHA-256 `45cc2a168c82d9126f2a3c48c31ddafd265841b65c912df9156d62718440f85f`; observações base 0 [0, 6]; child 9; candidate 7db64ea28742b91f3eb17929cfd94e5daf27c4f0b3ae51ad5ef3575420f2808e
- `bruto/instagram/ocr/results/78a613911389b357f6e6ed6e8a2accaa838117ceb9274717cc68586a51ae4d2b.json`; SHA-256 `7ae4ba0f5896364143c1b88fc60f9a2add3ca25e2463ebc202b8a740a5936ccf`; observações base 0 []; child 10; candidate 444e3b4936106ff3b02ed8c1825ed730fb0a1a171ebf47210f432869786fb104
- `bruto/instagram/ocr/results/6c12b24e993845603490fcb8a2bde86f84ccb58e9075e0a16483be06dcdbaa30.json`; SHA-256 `ea20d6a6a8bd254782c263369e59d95a88e747821153dd4c4f71847b44921627`; observações base 0 []; child 11; candidate 075502116f16aeffb24580c4453e3f8b1b14d4a0e7e15ea1c5ce2d4dab6c2392
- `bruto/instagram/ocr/results/e8516825577dd5d99dd6543d45a401cf395c6108c6ea2ae642e313450c15ed3c.json`; SHA-256 `0ea4f682f2db15f1c621b27c7ea059ca92743386dc4c1211f88c1ded3cb6f402`; observações base 0 []; child 12; candidate 7b288f7c83382f18f71df41d183b2fd4ae6314454a37dad1feb611019de8bde5
- `bruto/instagram/ocr/results/4a61aa66b847c5cf3aaec4cdd8e0569b18df8b1b855dbd838afbeaeb16859af0.json`; SHA-256 `925f7555dafc28cefa4f98690cc5702c98cd58f6b84a576da2224eec082af2e5`; observações base 0 []; child 13; candidate bf75a8ad0f730a316129ba9eb4fd2413fa203d4a5b01d023f0e94dfda31401ea
- `bruto/instagram/ocr/results/4d4aaec968fbf1cb68169fdd10588bde84560ce92bf24b450b273b071dd7a952.json`; SHA-256 `783b1bdeb5d39bb00918dcf1cb0b0932a7c41422b345707ead1c2b1c4dd4637a`; observações base 0 []; child 14; candidate d6941bfd130c6bdd360cd8bbf742ec9f6817a2fc2bcff5de253a682d95ea9204
- `bruto/instagram/ocr/results/67d01c54ab91d7720dbdfefb76627a369cbb3d6d07bbed35e6dd3badf5aa8d07.json`; SHA-256 `5fcb38f1adf0204db6a3ff73241c1bf1ae12f1dc3cf30e47409ae18279f152b7`; observações base 0 []; child 15; candidate 59ba7b174772a11b7027d6e72d0cf2af6c454610eda162ddad9650759715db88
- `bruto/instagram/ocr/results/2c7312a5357b0147fac8a80a73975f889f2e6133f7c89d5d409f135a6fd36bd2.json`; SHA-256 `fbf8485e843d19a26315a0932f4360283d7fe679619e79bab941bfbf49485307`; observações base 0 [0, 3]; child 16; candidate e5d96f9691a709f23ee749b49950c294dc36f429c19854712f2d096016345a50
- `bruto/instagram/ocr/results/7e63e9cde6476c98edac504bf2b9d1890c8ce5cb8be0b7b3acf226051a958910.json`; SHA-256 `09c5768fd77abc6e77bba057d9bb90b81506f3328a3758ddcfe14052592b88e2`; observações base 0 [0, 4]; child 17; candidate 993234bcc021af4495be937d5b0f010c56a3c863e3caa5e1c1c67ec88d227bf0
- `bruto/instagram/ocr/results/aa40522a769809aa59e530956b090e0508f136378c15c6200e9597d8dad94cb7.json`; SHA-256 `768423cf6879ceb485aaaea5e51953ff8f3327fee22fea291bd4323d5c78a544`; observações base 0 []; child 18; candidate 2a6b61a01d8b0aa8bbccb2d7111fbb3232a2a619ac10848e391104ed6eb40a1f
- `bruto/instagram/ocr/results/1052e7959622739618a4b6cd2cbd6af238ebed9f138762704976d040faecff9d.json`; SHA-256 `867ad11554a2991211cddf5910d906d1444a81889294683c3d760b6d6d432c63`; observações base 0 []; child 19; candidate 8ebc43d33428c90abcb8f82cb0aa38b036c84e766e5b4540f912adaec899b6dd

## DT2cJZIDSxz

História de demissão, dificuldade e realização de comprar um carro. Sem passos adicionais verificáveis. Não apresentar persistência como garantia nem cinco anos como prazo universal.

Disposição: personal_motivation_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b1a2452631c083b30b81b37a8c39e2a0e5d27ef38af338263ec622634ebbef50`
- `bruto/instagram/asr/normalized/DT2cJZIDSxz.jsonl`; SHA-256 `736e8e5c55135db1c6b3ffeb23629441478be55936e632d75c97aa990b9adfb9`; segmentos base 0 [0, 34]; envelope [0.0, 184.202] s

## DTzu0P7Dei1

Prática de comunicação pessoal com fala mais lenta e pausas. Caption e ASR dão explicações distintas sobre velocidade cérebro-boca, ambas hipóteses não clínicas. Q&A limitado ao exercício relatado, sem tratamento de gagueira.

Disposição: qna_and_or_enrichment. Q&As: IGA-0005. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `49e628b94f375d4b6e8798f54841a9a03162b24a0c1835e2942b643acfc07b69`
- `bruto/instagram/asr/normalized/DTzu0P7Dei1.jsonl`; SHA-256 `71059f0c925b90c4287add88c62ec94ded1dcb90b486b3bcde0c057394e0704d`; segmentos base 0 [0, 18]; envelope [0.0, 112.32] s

## DTpJPrQAkMU

Brief criativo com resultado pretendido, especificidade, prazo e entregáveis. Comparado a contratação com IA, que é outro procedimento. Template é anunciado, não disponível na peça.

Disposição: qna_and_or_enrichment. Q&As: IGA-0006. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `7d57286009cc46871f54dd73524cca384b7ad92211b0c700c64631d362cc36a5`
- `bruto/instagram/asr/normalized/DTpJPrQAkMU.jsonl`; SHA-256 `9bf8e1a84da5a062184235a432f6cdd938e6eb9a84b81706fc6fde123c96fa07`; segmentos base 0 [0, 17]; envelope [0.0, 102.0] s

## DTnl8JqgTkN

Caption autobiográfica sobre temporadas de esqui e pausa de carreira; todos os 19 OCR e dois segmentos de áudio lidos. ASR reconhece apenas despedida e música. Afirmação sobre taxa de suicídio de dentistas não tem fonte e não é adotada. Sem método novo.

Disposição: personal_gap_year_story_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `cfb550cf9329aa80a5f1fb128d7db80ee782fdeeea7ad6b36d914c9ce8bffe80`
- `bruto/instagram/asr/normalized/DTnl8JqgTkN__child_01.jsonl`; SHA-256 `d8599f5d507ad06652f0e8527aebba730942709045de0c7a994c49c8fc315aaf`; segmentos base 0 [0, 1]; envelope [0.0, 59.98] s
- `bruto/instagram/ocr/results/93c5639d6bef606b6599762f7583c17dd512b758a95ba536b857ee6182ab98a3.json`; SHA-256 `e8b16ab09b1ec89bbf194bf25d17fa8096e98dae913073068a7981abb43d6990`; observações base 0 []; child 0; candidate 0f65b3d9e59571b2652fdc73f587c6445348442b8c6c5274b917d6f8ae42c985
- `bruto/instagram/ocr/results/4e8eacb11d873acee1b7108774db3001e181cd2eb69a22bacb159e709b4745c5.json`; SHA-256 `079eef9a2c60ac7a32816973342a6168674920fa5248fd46ef8fff780fcefd86`; observações base 0 []; child 2; candidate 884dab6667ccd5430ac6a51dd6bb3209654044bfda05d2469c9b239e57dc95da
- `bruto/instagram/ocr/results/b265167a6b08add747ed02805935e2014931abeed50972bed0e1bc3900574555.json`; SHA-256 `038c7b0236abdf49c80510b25e23bd7c662fd8951536f2e8d3e7ad4d6eadae04`; observações base 0 [0, 1]; child 3; candidate d99db7d76d6ca6fe35290078397468ad71289f6b4f0df840f9c868eb565db145
- `bruto/instagram/ocr/results/4ffad5e5291ecf8e1f5c23790aac51fa539ef09afdc57654da4861ec44af00e1.json`; SHA-256 `1313baa4df887273d2aed42f35dd65669b6534fde5f4589d7955dbdbacfbe52e`; observações base 0 [0, 0]; child 4; candidate f3cdee0cf84a37b85f0a1dfdd0cb93931ae5dfed2e265b05871a58756fd69e52
- `bruto/instagram/ocr/results/2e949ea79fc5bf744930e4611f1c70fbf2fe2b371f2c48002eee00cd4ae7faf5.json`; SHA-256 `1fb024c5350e4d40b6742b5ae880fc20a6c5f044e4a252ed56ec454f88707e10`; observações base 0 [0, 0]; child 5; candidate b63c350c155540b495a91c9a7ab946ef64fa6ee2c97c071c774ac58f788a96ad
- `bruto/instagram/ocr/results/a3fbbb41c48aa535bf614cd8327c0f71b877581d99dfcc8ef228678ece6c8ad7.json`; SHA-256 `2d8c98066cdd40c1e8c9d968b247d97452c449e715ef1662bafcd69dc1ae22df`; observações base 0 [0, 8]; child 6; candidate 0cbf8c5bf30a74e742ed9b930f04656fa7e6bfec190c25a4107e2b40b208c88a
- `bruto/instagram/ocr/results/a5d96e5529ceac211ac816682e0afd05b230fc7087f8e6db1af8244e8f6a8fb2.json`; SHA-256 `d44067bb7735a28ed3776550e5df1b5a1779256fa24db6aaa50a9df8248becf9`; observações base 0 [0, 0]; child 7; candidate c396c87ab51a74e33d01e6bfc4d4a0da03b3c8fc7171cf5c7e38d016b34bb251
- `bruto/instagram/ocr/results/3777a8cad3d7205a02b05c7302685fee1232ed457f0cc4e8b81e02dfff8c7301.json`; SHA-256 `fb5fec4101ada944169e397a3fa56d6ebaf3a2184293a39b0e4b012e09b9723f`; observações base 0 []; child 8; candidate 146dac0c484282816509ff21386c207de14ae8606d8331f8720291f918e61760
- `bruto/instagram/ocr/results/494ba42c367ad3efdb209cbe0be5e6e690cff783a10663013423a00bac04188f.json`; SHA-256 `1caf7d1675f5d38f09a2975f0b1e90e920d3a609f8bf4c72bdfe6a42e3b011a5`; observações base 0 []; child 9; candidate ee15b98ec7b00173838a16f5e4a07ec7ea830ded26bf32b6fc786331352871f1
- `bruto/instagram/ocr/results/b9d37311e8aec6204a03335d6a143cff6aeaa38401f54926533f6d174d74d1ce.json`; SHA-256 `3ab00e666a4884f8f8246ac3b44367a6d182a948836873836b9a5bde33c9a38f`; observações base 0 [0, 1]; child 10; candidate 10f26f81e943ed097394a6e53c287c75e3fdafd247f0c2f707f41f66cdd7d2cd
- `bruto/instagram/ocr/results/823f19d277c9c556a7060f556f01fe915e28d83432041f2419bf595cef582156.json`; SHA-256 `19c92819eea8fbe47acdba2936d405327efa0e6461d314d52bc902480d1dfa81`; observações base 0 []; child 11; candidate c202d6b6cc864f675877892167ae95dc521118c24e0eaf5650f9e61ed553afc7
- `bruto/instagram/ocr/results/89fa8e60b33e279abf713c5a41c1b09f83f9d9dbe1d0d6d34843a1ab3f480bf4.json`; SHA-256 `5c19d120d1ccac404607f86833c3e4a0633512c8d8f7c502b54437076d1184e4`; observações base 0 [0, 2]; child 12; candidate 45ac7ca983c216e4b205c4974bc4c809724195f462d0fc728eaafa670a4253a4
- `bruto/instagram/ocr/results/f7c1b3e01d3137869b4c7380d693c5deb18f4c88271a1ce89302ee94a8c47459.json`; SHA-256 `25077c6c2181486cd97df8d7f2bfe088aefe0aa0f457cbf708846ee77d4f6d0a`; observações base 0 []; child 13; candidate f67ad2933dae70f7c9986088ed52dc6d557c198835fbf176f2495b27ed5beb76
- `bruto/instagram/ocr/results/c4602b1ab7f1cf5353c30dc91826f586fd5d6710b00fad75cf99e9130ce8df97.json`; SHA-256 `88cd65c83f94deb7b045141cab66cad43ba322a8c5aece9dee21e7854b1ccb6a`; observações base 0 [0, 2]; child 14; candidate 4114b00b5546859c9f42cd8ae5b655d382c83abf3e745007c0a10666f0421f1d
- `bruto/instagram/ocr/results/00120fd8688c9bd6652b2651df36dee969770a7e0297827ed6de90316d996480.json`; SHA-256 `5b7a244b1c1033b93fd2a4d14a3a75a5d97bf9ca4f139cb470e231b162479710`; observações base 0 []; child 15; candidate 68db297ef3ce12842d3f83768db54fee0a3bc70130bc809ff3b8cdbeb56127db
- `bruto/instagram/ocr/results/051f338a9dc2edf435b8a945ea86cd4a745841528cae52c1c4912f49c5faf031.json`; SHA-256 `aecc2626dfae0bd58be273d468482bc725b3de2771038a6300e603a00b6b71c2`; observações base 0 [0, 0]; child 16; candidate 43b2a640afabdbf97f58903a500d5f944b322d1d2d6a48cc7eee70cd8bb6f988
- `bruto/instagram/ocr/results/6cabf0b2d9dabb7628906e0776fc045ee8f89817fcd42182c300f15cbb9fd92c.json`; SHA-256 `b8a1da5a4c4ace4ab9c2542bb97146cb1ea42c07e22a4749312a0a7621225b89`; observações base 0 []; child 17; candidate 920672fbeb8405680414292a50db8a1865e28f2e6e572f3dde376c80a43bdd74
- `bruto/instagram/ocr/results/2b86e034321402cf17081cb8834f5926f58c0053f7353dae343e2b0b24470fa6.json`; SHA-256 `5fe701f83d6d0e45ff803f48e82693743bd2db4fafe9a3366454e17d8dba3293`; observações base 0 []; child 18; candidate 9188dcc6602079277f578821328120bf80995a75b0158d745d88fb9d57e7e740
- `bruto/instagram/ocr/results/648bbb997c00a180d7c81267e58de30f79546d27fbf45bda054f1db3eea18692.json`; SHA-256 `00cef64b1cd4e51085b83b9f16c78d53551778bc44b9380bf4e6112af999e983`; observações base 0 [0, 1]; child 19; candidate 336106445bee293156cfdf2bbd4b651e9d4e9736593bb5fad84c2ece286c4f35

## DTfAX9oAuWa

Preferência por espaço para refletir após metas realizadas, já coberta nas cadências de revisão. Realizações e situação de saúde de terceiro são relato pessoal, sem método adicional e não transferidas para Q&A.

Disposição: reiteration_personal_realignment. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `17fffee861bd87cf5299d127b8e0718565486431d5d57405661f43ae2bbf144e`
- `bruto/instagram/asr/normalized/DTfAX9oAuWa.jsonl`; SHA-256 `a5de6641d6673e59b4c7cab94824aadffc032c22eb84003204084601402f1af1`; segmentos base 0 [0, 21]; envelope [0.24, 151.829] s

## DTeY1lAgXsh

Meme gráfico sobre experimentar para descobrir. Sem hipótese, protocolo, medida ou ação distinta das práticas já cobertas; níveis sete e dez são ilustração humorística, não escala validada.

Disposição: meme_reiteration_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bad70efb9a81fbc6cb6c32c2f43748f369c8c427f5b6ac5ca494e5181465ca74`
- `bruto/instagram/asr/normalized/DTeY1lAgXsh.jsonl`; SHA-256 `2d84c50807db143c181c13bda879cea5970aa679f6b40380ad8332b523ad3706`; segmentos base 0 [0, 9]; envelope [0.0, 55.5] s

## DQ1ucRWkf8Z

Reitera dominar formato, estudar referências, cem testes e repetir vencedores, já detalhados em YT-0085 e YB-0005. Opinião de que só aparência profissional funciona conflita com escolha por pessoa de YT-0053; nuance preservada em enriquecimento.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0015.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `8287d5185af290113c270ce913f3bafe7d4d4a547a68a588510383914f7be9c6`
- `bruto/instagram/asr/normalized/DQ1ucRWkf8Z.jsonl`; SHA-256 `ee6c8a9f7b3a30f61c885926a606bdd8359c137d51827f33cd38f1f951008383`; segmentos base 0 [0, 28]; envelope [0.0, 105.46] s

## DQT9q_Zjuy5

Reitera identidade em vez de informação com promessa de 20k/m, sem mecanismo ou prática nova. Já coberto em YT-0055; sem item repetido.

Disposição: reiteration_promotion_identity. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1e401e80c3f0355221c69f7990009225daffd2c83bf3fdaa439afb1318cb1769`
- `bruto/instagram/asr/normalized/DQT9q_Zjuy5.jsonl`; SHA-256 `cdb03c0fd52832eae48402699bb8e1902bf19843cd8d0d95323709f2d46f07ac`; segmentos base 0 [0, 11]; envelope [0.0, 28.78] s

## DQMXl-6DZZt

Novo gatilho de entrada para automação já catalogada: seguir perfil em vez de comentar. Mini curso por e-mail e VSL; métricas de 21 a 24 horas e denominadores incompletos não são benchmark. Enriquecer YT-0011.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0016.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `526113efcb926ea09eeb7a381c88836e3b372c0d21904ddd2408fa9ef30a11e4`
- `bruto/instagram/asr/normalized/DQMXl-6DZZt.jsonl`; SHA-256 `ec559a472031d85eab5dad1da50ec32602680cc36282766db3ed23f35bbf5ffe`; segmentos base 0 [0, 28]; envelope [0.0, 125.222] s

## DPrJ_CgjHod

16 slides OCR inteiros. Versão de outubro de 2025 do mesmo carrossel de educação híbrida de DU0jwhfjan1, com previsões de substituição e receita sem validação. Sem novo método além do enriquecimento já proposto para YT-0055.

Disposição: repeated_carousel_version_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `5ec137669f5b500a138953eb8feea23cf14262c9b9848036f0fa2803c8e2e807`
- `bruto/instagram/ocr/results/e02b1620c3f3b36566dee18ff8969cb8f9c62ccad012fe3d8792e765056ba415.json`; SHA-256 `d4cb29dd52999b8a6b800955b590984eae1fcc56f2eb9692e77ab6a9b467754f`; observações base 0 [0, 3]; child 0; candidate 8e98f19091e3fc63d619a77eb87263f481ff623b355c57cb20bcd402af4a67c1
- `bruto/instagram/ocr/results/477bbfb627e20f3f21ebf21e1fe9ab0a376c36e6ae65f73b46960c61eb1ec6b0.json`; SHA-256 `37e957eb1432d6fba15acd99fee7e4a2a79aa3c1463558494238447e4a845e8b`; observações base 0 [0, 5]; child 1; candidate 13ea417d3e9ff23cc3d242357732b130a4d470051339f0328be4d0233d479c3c
- `bruto/instagram/ocr/results/b19371be5a36754ac86ccbf0815f19a5d4543a5b3181678faca42e3073f49715.json`; SHA-256 `efe08654c3866ce256d7b9661378c8e3f2d1a4f9d9819c1263844c3012653448`; observações base 0 [0, 2]; child 2; candidate 2b9bad1c70920f62e9465c0ab7534517f4aa52f1dd298dc95716829e3bc6ec78
- `bruto/instagram/ocr/results/4c6b48ee37d2507e55df57494fe48a5c9ecde96b11bea397d1477169d4aac70f.json`; SHA-256 `8ad4826e99a11606e160e39dac0a39d2f37fd0a1dbd898f1f8bf04dfad8d2170`; observações base 0 [0, 3]; child 3; candidate d2fed2a8f4338bb4b659afa469eafa322e7e60e7018e6a0d912f1c7457f58008
- `bruto/instagram/ocr/results/12bb6536504b7b94c1c841290aa005118b7d2ae8553e3221ea73c70e859a6ff9.json`; SHA-256 `fd0ba3b552f6bbd9aece595279bd2b84c1eed498ee92bb729d5e57a3082abf09`; observações base 0 [0, 5]; child 4; candidate db21fccbeeea052cf50146e9138f2b3550758eeaf45e0c6cdb2b0ef1e34f3adf
- `bruto/instagram/ocr/results/fdfd214692de135295baf1e26b546513421d5d8a4cd10738a15d2b493ffdd922.json`; SHA-256 `4bd8da519115106193fd023db5e9b1e0359af65eb12738c8e88326c809116e2e`; observações base 0 [0, 3]; child 5; candidate d805be849ca449ea9fd02d79fa07bb05de780b15435e6e475b918c8e6b06e3d3
- `bruto/instagram/ocr/results/9bcd817feaad58fca8a5240de2cfec2d90271b199385b9662793788ff0566bc4.json`; SHA-256 `fb2ef1da46aabc86151961c91ff8d593022355ed002dce127068e78a5e4e8cdc`; observações base 0 [0, 9]; child 6; candidate 585d1b5ec4921e641a398b126e07507092c89be17699ef2239e8b22a0148240e
- `bruto/instagram/ocr/results/e654c6f10ce7c6d601a15e8099131d65c80e7b1ee60a394c5dde04f47dd49ce9.json`; SHA-256 `f77ba9d45511da176fd20d0b0e6e30289c36c2ddd104b852611919f51d03c27e`; observações base 0 [0, 2]; child 7; candidate 77f71e4b83b6a816b069a197eaa5dfa841237cd83393e17f62691e791ec9c8b2
- `bruto/instagram/ocr/results/74563701a7aa830976b7bd967dbf9e735b0c4fd0b881077e12716d7714d5ccd1.json`; SHA-256 `acf2cab6d83b066cf3c378941962f28ac0ae9dfbf6dd6d5496be159f7175ce45`; observações base 0 [0, 5]; child 8; candidate 7a3a83ee62facc80c2702e3e4948b423f1044632261da243b6a0d9fee1081b4b
- `bruto/instagram/ocr/results/3066ee51c0853147f2be4179779b3f4237ce74de92bd7caff047d89e36263bd4.json`; SHA-256 `d8bd00b20763e32b668143372acc6bf5485d6b901cb33527d739a0599c4c1b02`; observações base 0 [0, 6]; child 9; candidate 59aef8494fc46b252f8d5d27d183325a159beaa1eb52fade63d013c9e03721d1
- `bruto/instagram/ocr/results/4b49fb03776fd8b9aff64e78e94eede4aee48a785bb37ccbb75b810762d5073b.json`; SHA-256 `22c15d899798174a89886ffae01555b25fbaf6bc4f722d08661aba00bf6c2e1c`; observações base 0 [0, 5]; child 10; candidate 4d6c306260e49ced67c340a868ad3c06af1d8e310bb5d14134ffa1071e8a247f
- `bruto/instagram/ocr/results/013474d916b83291aee2d2054519ae54a9f297b56c258f7a9dabd3f65325decc.json`; SHA-256 `461233211ce577e5b0400d177eae695614469b98a20a719fec7baa202dd11a4c`; observações base 0 [0, 3]; child 11; candidate 8589875f4e14357f1ecfe3d2a3f48e67fc83ca50ba3a9fb9cb2ca9d8bdebbfce
- `bruto/instagram/ocr/results/a11535468ed59da18e0432ee50e643c73ce34bb4028c16054efa00a4ba7e87b8.json`; SHA-256 `2b91d8a146400289dc8a69987cc33dc28f48c21b74ea47f8ed81d4a596401147`; observações base 0 [0, 3]; child 12; candidate c304c089eb2d737eac6f4812ee06afc3c242df38f2800f2197e202837392f325
- `bruto/instagram/ocr/results/c59c1eadf569d1bbc1737456c451f2b0ad457bdf6beeba6eab3c96d2a3de97d5.json`; SHA-256 `583b2ec067e69a197a138e47fdd575b3e3c6abd8544b43842f70e6f156adaddc`; observações base 0 [0, 2]; child 13; candidate 2f879c6a0a9a3bc0c0d47cc416f76d900915c2262fd0c2123a174ce12efcd8fd
- `bruto/instagram/ocr/results/2759d00b38be221ade267837e25ee09e77956a205dd4f1170b2c15c37b20d704.json`; SHA-256 `f344f7e1da150b9e8bbf919830fb097118f0dbf9865191b5baff114bffbeee34`; observações base 0 [0, 4]; child 14; candidate 454f9eb02ea314d03cefbefeeaf3d20d94d4ae1f115de6d37f92e1d8e51fa289
- `bruto/instagram/ocr/results/5a278a58710f96f0415d4697db497bc708a19f1736a920219902a27d52f019fc.json`; SHA-256 `f5f5275b2cb32ee6aa314a5719fcb935da3c200886322542a655e756744d3585`; observações base 0 [0, 5]; child 15; candidate d00dd24ab11cc4d8a22fe450d8b07267b5ebba3fa331603d38bf30970cb950b2

## DPEFkZOFb_D

Framework 5C diferente das quatro partes de retenção em IG-0003 e das sete partes do sales asset. Extraído em um único Q&A com três CTAs e posicionamento temporal, sem fatiar o modelo.

Disposição: qna_and_or_enrichment. Q&As: IGA-0007. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `9ec8b0be20f5d55e5644705b9e5dc3ea821790343d1f3799dcb86bd586095215`
- `bruto/instagram/asr/normalized/DPEFkZOFb_D.jsonl`; SHA-256 `6751d0e3499359220180e5a793041220045df00a0d607bd4950145520736e5d6`; segmentos base 0 [0, 35]; envelope [0.08, 88.68] s

## DO5yYm6CXuU

Opinião sobre histórias pessoais, tropeços e humor para vínculo. Reitera caráter e histórias já cobertos, sem desenvolver a fórmula anunciada. Não gerar Q&A da promoção.

Disposição: reiteration_storytelling_promotion. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `942192b5b6994a0de1b5a16f02bb1da4ab0dd671d4a3c864ba6931cbc4e3cb2d`
- `bruto/instagram/asr/normalized/DO5yYm6CXuU.jsonl`; SHA-256 `37a32bb054234e9c31ff6c9aa2b84b88157f4c6631e4e17fefe4421babfa36d3`; segmentos base 0 [0, 14]; envelope [0.0, 70.56] s

## DOyD-SaClNA

Caption e ASR sobre suposto estudo MIT integralmente lidos. Fonte científica não fornecida; percentuais e interpretações neurológicas não são adotados. Orientação de usar IA para brainstorming e preservar voz já coberta em YT-0054. Sem consulta externa conforme contrato.

Disposição: unverified_external_study_reiteration_ai_voice. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `655b76565d802980a47330295e9f4a60a1f8a2b2e5de7d3c8a4b1de0fe0cfe9d`
- `bruto/instagram/asr/normalized/DOyD-SaClNA.jsonl`; SHA-256 `bdac5d9eec0710aa0326ec245e7f32854055e98b0fb25e7cc3af87920443c6d1`; segmentos base 0 [0, 16]; envelope [0.0, 94.08] s

## DOnwwLjAgcK

Clippagem atribuída pela caption a Alexis Ohanian e comentário do narrador separados. Previsão sobre eventos e conexão humana repete YT-0055; investimentos esportivos citados não foram verificados. Sem processo novo.

Disposição: guest_prediction_reiteration_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d5088c34600c20fad7c2c804ad57b0fbdd87ad12cd62ef65b4dc25f474656e1c`
- `bruto/instagram/asr/normalized/DOnwwLjAgcK.jsonl`; SHA-256 `96801f8ad924e1ae9ccfffade6b3babe2a23d828ad691b0dba6afbf15001e110`; segmentos base 0 [0, 19]; envelope [0.0, 82.7] s

## DOV4RQlAq_L

Promoção de anúncios com percentuais externos atribuídos à Cloudflare e Google, sem documento fonte. Retorno 37x é autorrelato. Não ensina a estratégia prometida nem prova fim do orgânico; nenhum Q&A artificial.

Disposição: promotion_unverified_external_statistics_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `57063170b87968d7dc44e2ccf1b6823da8cdb5e7ae06f32a48f3dfe5584aa78d`
- `bruto/instagram/asr/normalized/DOV4RQlAq_L.jsonl`; SHA-256 `d45d2f2df4e1d6bfcaeeb7019befa750f882108cdb6d3f4139bfb17615d08a26`; segmentos base 0 [0, 16]; envelope [0.0, 87.94] s

## DODt60KjZr9

Propõe registrar gasto histórico com educação, mas usa casos selecionados para sugerir necessidade de 50 a 100 mil para chegar a 100k/m. Não demonstra causalidade ou necessidade; tema já coberto na mentoria, sem recomendação de gasto mínimo.

Disposição: reiteration_unverified_education_spend_claim. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d963b6a8b8922cf58c4ccf2a8ee813319209a1640ca1a8967a4c6b1112e549a2`
- `bruto/instagram/asr/normalized/DODt60KjZr9.jsonl`; SHA-256 `1609879499f47e5cc0c8ac6f3854d8102f3904944ffce0654e9a522da37fe464`; segmentos base 0 [0, 16]; envelope [0.0, 68.22] s

## DNz6UGpWoBd

Anúncio de intensivo Q4 com entregáveis de planejamento comercial. Caption e nove OCR lidos. Distingue agenda prometida de método executado e resultado; sem prova de recorde. Não fundir com Summer Perspective, que é outro evento.

Disposição: qna_and_or_enrichment. Q&As: IGA-0008. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6ce21763ffa85c095bf7ffe394620f47449248f9e272e974f11dcfa395b81f5d`
- `bruto/instagram/ocr/results/a44eab169e82ff12fe0cb3b5d627161656d0f51c10c18c5c58d350bda4ee31ee.json`; SHA-256 `a6875deb60ac6e7ec2382ba032fea3ca1c3565fbb0bfe7510d7126ddb9c720a7`; observações base 0 [0, 6]; child 0; candidate abd11152cb757817817ef7f87d4ce706528b4405faa3118c823ceb23ebd38751
- `bruto/instagram/ocr/results/7fbc5c337621dadf893721409d731fd04f76d9854073ac8c70df853bc7f47898.json`; SHA-256 `09b096324ac36f605d490d3d1ec6498398fd7d08a7aba8b413948f51d47c4a86`; observações base 0 []; child 1; candidate 612d6e22e76a5e1ef192f47d9d6b0fe58258ce61b81d0b8c7e092f216b87224a
- `bruto/instagram/ocr/results/a30fe57a5f72eda82fd31c256e2f701fef8d27171a429d30796a31514ff6ff2b.json`; SHA-256 `6e767ac2a98c4859555988f1c2fa187a62eb91a5dda740f7028381b95af52d35`; observações base 0 [0, 7]; child 2; candidate 6199acd2fbcce95de8fd6d41e1b874724391cd2fe6aca2800b1e97a5dfec682d
- `bruto/instagram/ocr/results/3bfcdca176666b878bb8eeb13aadeb04270ab23ae6cc17d427f5ae7cb8e78cbc.json`; SHA-256 `4da0c5974e317eb6b9b09366ad687ee8402bb4b735ee00b039ed6ac6c1bc0cc3`; observações base 0 [0, 3]; child 3; candidate e14f9ab5fbf8f57a9c074bfeb5337d47fea8c9fb9bbfd0459509479b324bf18c
- `bruto/instagram/ocr/results/8ee7d7aaec6088d584ec24f46968e72d0ce14ea3ba9e9ea5610135de2a8762fb.json`; SHA-256 `4530496003cbbf823e133c8cf0c4d07dd513681377ce210bd07a872289e50873`; observações base 0 []; child 4; candidate a26cf86739e276e773d4fbcda7af847d343c4db0c6a79918a944f807062b34fe
- `bruto/instagram/ocr/results/7b2e0ad7de3928cb1c9553df142aec840a5153f3afc7d343db4a972b0547faf0.json`; SHA-256 `664506c9b53bf4ab2e83642c4c9905a35f84ff55c596471e50b4e3d24df13dc7`; observações base 0 []; child 5; candidate 67abf41e35eb5152cfa64f1171634621f82a54dfb4b64cd773dd74ab10775560
- `bruto/instagram/ocr/results/740dff5a47ac169e5714955ffeaf7a3f317d9ed9b4cb7eba18b66c2d1151e0c4.json`; SHA-256 `62cc18b7baad6c048ca08147ba4a9d00ae8e4caecb1737c08f48ed123920b734`; observações base 0 [0, 5]; child 6; candidate 6dc5b36e780d538cefdd6367bad56d63e5d21efbb8257fe8a54185da6e60613d
- `bruto/instagram/ocr/results/0a3154bdc51125d7e03dbdbf8744881426faa268968745f6b8bd23fccb866496.json`; SHA-256 `03da82137f321c32a2c4384606937cfd4c69e4824d5e2e238d6fd6e9891e5f10`; observações base 0 []; child 7; candidate 523f13e4e6da8616087f9ad2f4fbf37e06ba5cd7e527de6da309eeb31e1b7e28
- `bruto/instagram/ocr/results/f18e3a9998ec55fc33613100386dbb713a4e214e694a8daa9abfb8621d6a6ebc.json`; SHA-256 `737ba195a5a22fa775743b3f1c38bce304a5d7902cc8efac04e2f92253fd9b8a`; observações base 0 []; child 8; candidate b2c5c4e7d486af1768b15be7c9cc12fb0339d410878e88ae726735f6e4575eb3

## DMZ3L8sNWjK

Crítica de condições de garantia que frustrariam o reembolso. Complementa as versões do próprio autor sobre garantia condicionada; não identifica nem julga terceiros como fato.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0017.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `305857fb6b932fcaeb953b6a8cc95bc4ad3b1217dda74789db032157590f1631`
- `bruto/instagram/asr/normalized/DMZ3L8sNWjK.jsonl`; SHA-256 `6ef79b1d5538f58da4af562be58bd01df7232a1b8c0a396193917584befff711`; segmentos base 0 [0, 5]; envelope [0.92, 35.48] s

## DLAgfE0sx2f

Lista retrospectiva de conselhos amplos a um eu de 21 anos: corpo, marca, habilidades e diversão. Não ensina método adicional aos já cobertos; lucro100k não é verificado e afirmações sobre idade/saúde não são adotadas.

Disposição: personal_advice_reiteration_no_distinct_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `aef835d55938afe8c0b1fba2417b7314ef3e5f26c883156bb90ee2e333853542`
- `bruto/instagram/asr/normalized/DLAgfE0sx2f.jsonl`; SHA-256 `c5fc59cb90b32323d96c61b1733b736c9f6343e8039616c7bf187486f04edaf7`; segmentos base 0 [0, 13]; envelope [0.0, 65.96] s

## DK2NRKGpkiV

Experiência unilateral de mentor sem profissionalismo. Critérios concretos de pontualidade, respeito a chamadas e esforço complementam seleção de mentor, sem transformar idade/escolaridade em indicador.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0018.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `fb1aa7f2df1d7f17ac948c6bf96ced202682578669ae79f1e92cab1a26d40e6d`
- `bruto/instagram/asr/normalized/DK2NRKGpkiV.jsonl`; SHA-256 `d91afbda14050981a4a6cb2775987db4374da9a16fb8ef0d7242379150371e6f`; segmentos base 0 [0, 11]; envelope [0.0, 58.82] s

## DKufDCKAohW

Tese do efeito cumulativo com analogia de artistas e CTA de roadmap. Dados de rankings e idade não têm fonte; roadmap não é ensinado. Relação de vantagem cumulativa não é método novo em relação à leverage trap.

Disposição: cumulative_advantage_analogy_promotion_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e070a5b0c3efc9daea29c8f653098eda06ff2daac001d350f7a168f58245c100`
- `bruto/instagram/asr/normalized/DKufDCKAohW.jsonl`; SHA-256 `8fcc4691f421e4f3109378a82d160518dbe69e296d987ad6c961e753b5bd6190`; segmentos base 0 [0, 27]; envelope [0.0, 79.22] s

## DKcqIYRN73w

Caption autobiográfica sobre aniversário, tacos e recompensa. Áudio sem faixa e 12 OCR lidos. Fragmentos de livros e métricas não sustentam método; não inferir dos trechos truncados. Fitting já em YS-0080, mas não ensinado aqui.

Disposição: personal_celebration_no_method_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `baca5c31b3a494fdf8401b9b752d170b411266044b23dac6353b38c1f386ac4a`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s
- `bruto/instagram/ocr/results/b842b664d98c807dd9823a4a644a7a1d09f4c378e43d09db477bf1fecb71cb2b.json`; SHA-256 `7c0fab76db60bf53295b142ee3159fbdd65283cf89b2dbb19418b700ba15c8bc`; observações base 0 []; child 0; candidate 1bd0496d17ecd644cd11dafdd20e7583870b39e41e1b96d91b58989cd1510dab
- `bruto/instagram/ocr/results/f2f5ad29a6772e72f1ad59e8da81cf3b8079dfca0286010ad5460a892dbaa567.json`; SHA-256 `79d5795ee245db230c16e08007fb6082038220da3cacce5c62c597a485219a32`; observações base 0 [0, 0]; child 1; candidate 993159fd93198ae1d48829783a7c2db526ae2585c89317e63934a3a1a4d80c76
- `bruto/instagram/ocr/results/5e30b8e9d6f9f2d4389529b079b102a3670061e7692b3b8c33f122186ebcf1e7.json`; SHA-256 `7ee29a7c31fd144d839017f0ed9d09695e37a913858928952f37e909c7456190`; observações base 0 [0, 8]; child 2; candidate 501b9f9b6a0e23f68768eabbba72970998da1ed274180ff2399399b7651ee92a
- `bruto/instagram/ocr/results/0cdb30baa8fc039929da1380df56d3e3e45c70f59ef65cdd160ec61ab4041b86.json`; SHA-256 `a181dfc781649128fab179c3b4b86f9a5289627ff9988585aa5c0dfa4a023cad`; observações base 0 []; child 3; candidate 4e2d954b3ae92a6524f966b04395188c701755d9c253be00b36f675ee0df1da6
- `bruto/instagram/ocr/results/89981c2a8af8b7d13bdfcedbf8147bb28ccd2fc4470044c2118e67f1029eb0c5.json`; SHA-256 `25c85b31bb610a4534ff33e8bfbc1a9916c8039c19ec6694faa0b817be44862e`; observações base 0 [0, 2]; child 4; candidate 4069007a7db567fbd477f08e033d70c10fa68129cd60d1db95095332fb1ab46f
- `bruto/instagram/ocr/results/ee9a028e437ddd75be6e9775955d0674aa965dcb7783aaaf5553ab5a81369aa4.json`; SHA-256 `a6e5954d39b95ba9022ff4cc97974fa575c27db40ea992d603fc7f7d5a479a9d`; observações base 0 []; child 5; candidate c79b63258345a972a09a8c536e70851883cf50dd07712cd1c64b84198824c1d0
- `bruto/instagram/ocr/results/ee7b25c437f205465ccaba46fdfbf5267e73aad6decd371b5b2ab0bc6db3341c.json`; SHA-256 `787ef1264bbc264049638ebb652ee46fbed89099ba2263c98d25d16c54e5c7f8`; observações base 0 []; child 6; candidate 052f9e17e27b26b4624d6ca04729b9c2e7730bee2a1fa8048ab6d4892527c90a
- `bruto/instagram/ocr/results/77e6ff4565e7dd2471f191866d6ee3a101b26e034480ffc521530923ba262994.json`; SHA-256 `40be665e1720181bc3ff8373f2dfce6accfc58dd3c5dd65317fb2150f030bd6a`; observações base 0 [0, 3]; child 7; candidate 51db0776913149572587931bc37d467cf0b3ff816dcc9dc150167fb9db670e1e
- `bruto/instagram/ocr/results/4184abe7ada051ca4a433bd453717f6549695b1a5a4117ea15a4792e01e2e5da.json`; SHA-256 `3a6d482644fe687b35583b7f624bc45d4d583e66e2c4796b72aa80c8bf6ee5c2`; observações base 0 [0, 56]; child 8; candidate 42b3efe1a97c70ca0a0ff5ff5b6e0198a90359d5718fd85d16dcda482a9bb144
- `bruto/instagram/ocr/results/e014a2fb73af8d9b422adcfa5ed8875c94586a651f528980953444d2faa98c50.json`; SHA-256 `206cf1131941afe11ac258cab0d250edd35b358a728eba7450f612719ee6f35b`; observações base 0 []; child 9; candidate 3d4fd1634e16aadb7d9766eb8e75210358885d7dc7decd82343dbef1a7aafd97
- `bruto/instagram/ocr/results/4ca4c477cd564ebffdd688ed7278b616062a58a64c0ef87c472663a836e9411a.json`; SHA-256 `19aed2e8c77af455163dcd7355f1e7fd537918a9fc22d99d34b62835778b033b`; observações base 0 []; child 10; candidate 3921cdf2c443a29348d7f01509cfbfc9342f6437a4d4dc7dd5641d97b6645871
- `bruto/instagram/ocr/results/b53935bd0833a2a40fd3dd066c6959e3ea85d495ce9327949340af8436261a17.json`; SHA-256 `93a2d5e51d66bc25ff600cf39c7ddd33c059bad6502b4910c2f78fc7ea652e48`; observações base 0 []; child 12; candidate e74bce1b5cf6574f8e75db7271e35c34087890e7f1556e1842d2fd2e7728e14d

## DKPlU6pv8YY

Clipo inicial de convidado referido depois como Simon e réplica pessoal sobre dinheiro, dívida e felicidade. Sem método; falantes não confundidos. Não aconselhar suportar privação como caminho garantido.

Disposição: guest_and_author_personal_motivation_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `8eacb8ba3e73358dfebce7e9700659f93bbe12ba9232c841c6c76f7c84792379`
- `bruto/instagram/asr/normalized/DKPlU6pv8YY.jsonl`; SHA-256 `9ffcfce01212295d98951794847b1b2b02bb5f92d9343d4188186619cbb3813e`; segmentos base 0 [0, 17]; envelope [0.0, 79.58] s

## DKNAw24CeYU

Tese motivacional sobre empreendedorismo e desenvolvimento pessoal; sem processo ou critério diferente. Não extrair como tratamento para estresse ou ansiedade.

Disposição: motivational_thesis_no_distinct_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `66260fed621cc856ef2901b61df4042846b7a220498a124788a79e1ee7d2a4c0`
- `bruto/instagram/asr/normalized/DKNAw24CeYU.jsonl`; SHA-256 `41e8b764d2e2328635fa97f997b1f4a8e3fd7c2147c981f7316a151ec29ad100`; segmentos base 0 [0, 15]; envelope [0.0, 47.96] s

## DKKb8MqPoqf

Promoção do flywheel com comparação de calendários e métricas autorrelatadas. Não ensina etapas novas; equipe e margem são versão histórica já coberta, sem balanço.

Disposição: flywheel_promotion_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bab027952c63aba3f486d00d305637fa12be3d70e5900ab5e2daee258789a9db`
- `bruto/instagram/asr/normalized/DKKb8MqPoqf.jsonl`; SHA-256 `640d0b0034422e359a4be9e052de69b3c9004d7b5ba0af76be6da0ec7d46f04b`; segmentos base 0 [0, 18]; envelope [0.0, 60.36] s

## DKH3EToqKSU

Retórica de obsessão e dedicação; referência a dispensar sono é hipérbole do narrador, não orientação adotada. Sem procedimento concreto; não criar Q&A de conselho universal.

Disposição: motivational_hyperbole_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a87e57c3da66a8423ae4ce8115291d24d0187e62dd39412911f52814fbc1e569`
- `bruto/instagram/asr/normalized/DKH3EToqKSU.jsonl`; SHA-256 `019d0281419b070f30c5f165afd1069c932854de516aed2e993a08c08a97dd95`; segmentos base 0 [0, 9]; envelope [0.0, 42.82] s

## DJ9j49UsOIl

Reflexão sobre quatro negócios anteriores como prática de design, estoque, anúncios e e-mail. Reitera aprendizagem por experimentos e competências; não apresenta procedimento de análise de falhas novo.

Disposição: reiteration_skill_stacking_personal_story. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3574bbde041d9e94a400ef98dfd1176a08bf55299cd84b8228e2df5493ebf135`
- `bruto/instagram/asr/normalized/DJ9j49UsOIl.jsonl`; SHA-256 `cc6910083281d77b6c6fb5b78b09fa0709ef6436a412912ec3fe22bf27d864dc`; segmentos base 0 [0, 10]; envelope [0.0, 50.1] s

## DI39NH-NIZB

Relato do mastermind de Barcelona; dez candidatos OCR lidos. Quadro traz informação concreta de apresentação e pergunta prioritária. Extraído Q&A de escopo limitado ao quadro, sem presumir cronograma ou eficácia.

Disposição: qna_and_or_enrichment. Q&As: IGA-0009. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3ccc6078a87491eaaf87671faa150a84ee45777c91312fed5a2201df372b67ef`
- `bruto/instagram/ocr/results/e25206044c02bf38ad1a945932f7b1682244fea1168826916fd271fc5a357c92.json`; SHA-256 `8a4e1851964915a9de2a6a84f6ea6093d18df233e2e569f9d5b58be39f457b52`; observações base 0 []; child 0; candidate 646d10fcf2bfc93ae3c397bb6bc3facf5a84e9bd601d5e8644055f2c9cd15a47
- `bruto/instagram/ocr/results/910e642ff0437e0e9ac1b2cf0f3b0d8117b503cefc3c97a6073fc3457d5b9d58.json`; SHA-256 `909fc0efb4257e9cb9cb57c6413adee2f2acf6800f1f9130dd7fcbef7f5a2b29`; observações base 0 [0, 5]; child 1; candidate e3c2eea6d2559094908cd59ff3eb54540abb72056b4efd2fa2ea70e7b9f59550
- `bruto/instagram/ocr/results/608566fc338082c3bc2576e128b12911712d3f1796813db5f0eb40b87957b7a7.json`; SHA-256 `d6ff8c67f03c5328f34a190b04bbfd9df4cdf6cadedfeb7c53e70fe86cdd61fb`; observações base 0 [0, 1]; child 2; candidate e6d8265654f07548102e0743bcba6f1d37ec55efc128863c29a2ef42d03da805
- `bruto/instagram/ocr/results/4e68bea11f122e5ad3669deb0ce836f010206943f08a04d8e5ccfddf285f3386.json`; SHA-256 `fa9ccd95ca52d8c77467ad7cc30843c2d090064d7aa35f8984f5edf6e84b513f`; observações base 0 []; child 3; candidate f855a1939f25fca3f1c9ff92bc24544b858ed86b4dbcf289bf25abc5f0c3382b
- `bruto/instagram/ocr/results/26986eefda704248639d6fa454c0c12cfcaf980ed951577c85c94ff3d6695b81.json`; SHA-256 `8c78ad3f9a226dfcb8ded137017ce9a62f983946ac3bd6c15bed7c163de94910`; observações base 0 []; child 4; candidate 517ad09390df0a7b5e8524745303a9ffbd6e2303e6f574f28daf3622c3a48098
- `bruto/instagram/ocr/results/13816879b677ad842ebdd052e240d91ef99f12f599c1823a9e57c265bfb1d0e8.json`; SHA-256 `4bf2311231e612841473ed2cc5eb975d21e6f04a26bb671ee3cfe2a1567af604`; observações base 0 [0, 4]; child 5; candidate 9655556d4b75d9962c156a384459fa30ac6fb2bcf12868cf930a22826b8c614b
- `bruto/instagram/ocr/results/51f6c10f0a5883889a0b211e77df613402f11215586490d59fab4e7521b95035.json`; SHA-256 `dfe217c16a432b4f00e0c1b1339ef30d44805c2450bac8f934c8b9e975777eed`; observações base 0 []; child 6; candidate 59dd565b2347668f9fb05f9a7d369f53ab57564fd555d27d2f99f2c8d0eacb7b
- `bruto/instagram/ocr/results/acaa201902d9683d7f69c9bd3f1cb843c9736d3f7ba58f3d9f0118570a2ba309.json`; SHA-256 `25c49dc18be01d596c6cdb4022962bf9613cb21276298492431db852ab5ba937`; observações base 0 []; child 7; candidate ebc24b66c6e40ebaa0b5bc0900a408f022cb6bf87eb958f1c9b34a8d1e7c9a42
- `bruto/instagram/ocr/results/7a3df3bcd13646b1646894b47f8cfa286b393404de017880d4b084efc16ee5f2.json`; SHA-256 `ee7f0a7a707ac1bd57e1c36743b2ad30ddce8a03506f6505f2397eb6fb87e6cb`; observações base 0 []; child 8; candidate e58d693786e5accc764b66de89a30799f78ddf803ab715f92b4c55ec1508daf5
- `bruto/instagram/ocr/results/727143de69c907e06169f9136e36a34d899d74729eb6746df6c7c310af606c40.json`; SHA-256 `98565e09a7bdde909d0efa10edd7546904392839b461c98f148271b769f8fec0`; observações base 0 []; child 9; candidate 551847805fc563d9b9c57796697f5048af0df93482f2954593cf23fdbcd35cb0

## DIwT8mPyfRb

Combina livro, visão e cadência; conteúdos já catalogados em YT-0095, YT-0100 e YT-0074. Alegações de dinheiro após ler livro e investir valor desconfortável não demonstram causalidade. Sem repetir modelo.

Disposição: reiteration_roadmap_promotion. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6350ac4bb425fcf0dacce55079e0c4ce125eb1d9785fffbebc38a84ea35eb94b`
- `bruto/instagram/asr/normalized/DIwT8mPyfRb.jsonl`; SHA-256 `a7e05c72ab12a34226525d6163d8b5843261717955c69168d063e2cb8f13cf1f`; segmentos base 0 [0, 19]; envelope [0.0, 78.88] s

## DItvNG4PD_v

Cadência concreta de um vídeo longo, cinco posts e três a cinco stories; enriquece calendário existente como versão de abril de 2025. Crescimento e receita são autorrelatos, sem atribuição causal.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0019.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `930604a75fc487cd4aa991ecba04beffcf88a027b9eacb7359fedc03ce2ec7c4`
- `bruto/instagram/asr/normalized/DItvNG4PD_v.jsonl`; SHA-256 `9e2f8086becfd5401e6770ce30dfff0526b7aed1c5d48fd5f92f08e55a2d7b4f`; segmentos base 0 [0, 15]; envelope [0.0, 48.14] s

## DH6PIvfo42h

Stoke Index como pergunta diária subjetiva de entusiasmo. Novo critério pessoal distinto de métricas econômicas; caption esclarece negação que falta no ASR em 37,86s. Escala 11/10 é retórica, não instrumento de saúde ou diagnóstico de negócio.

Disposição: qna_and_or_enrichment. Q&As: IGA-0010. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3c47568994357fbf25e149b39d5aca95a42709d759297535e8f8cf0572ba4064`
- `bruto/instagram/asr/normalized/DH6PIvfo42h.jsonl`; SHA-256 `e730e49e6be0f6ed29a10cb06561b347c4c11d3e82f4863a3c16c3bb01114f73`; segmentos base 0 [0, 19]; envelope [0.0, 66.9] s

## DH3qDlGOYRx

Relato de tentativa prematura de contratar setter; o fluxo Chat-to-Close não é ensinado. Enriquecimento do critério de delegação, sem adotar limiar de receita como regra.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0020.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `621058159d82328a62bff41a9f7c32d86842b9ce90e51032dba4a440d5148481`
- `bruto/instagram/asr/normalized/DH3qDlGOYRx.jsonl`; SHA-256 `12e84318d17a13fc77b668b67fcd0e9ef90b5dcd5ed886e83eefc7c113b76227`; segmentos base 0 [0, 16]; envelope [0.0, 66.28] s

## DHl93mbtL1p

Mesmo meme FAFO de DTeY1lAgXsh com pequenas diferenças de ASR. Leitura integral concluída, sem nova intenção ou método; não contar repetição como Q&A.

Disposição: repeated_meme_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `baf3e4dd40cb6175796de7a0ee569eb61f7ea3c1c321d153636c50cc4d0f636a`
- `bruto/instagram/asr/normalized/DHl93mbtL1p.jsonl`; SHA-256 `b7089d7b839b8217be15001ebdc0c7861550c98e114c2fd44f49e183186afb9e`; segmentos base 0 [0, 9]; envelope [0.0, 55.5] s

## DHlvWTUCNQ1

Regra recebida de mentor: escolher a tarefa mais evitada no dia para não cair nas fáceis. Mesma prioridade por resistência já em YS-0066, sem novo método. Evitação não prova importância por si só.

Disposição: reiteration_resistance_priority. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `65820f3896777590a5e8a15cd93e52006959c18eca867482ce027b457b0cd810`
- `bruto/instagram/asr/normalized/DHlvWTUCNQ1.jsonl`; SHA-256 `fbf0aab3bb62c2815317cc627e7c7f8177d6ac216689051f21e23902d742748e`; segmentos base 0 [0, 17]; envelope [0.0, 68.28] s

## DHeBC2iMARV

Opinião sobre desejos pessoais e julgamento alheio; sem procedimento novo. Não universalizar a ideia de que decisões nunca precisam ser justificadas a pessoas afetadas.

Disposição: personal_values_opinion_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `305b69b7f7a9b7b361c0ae7ec834a41c392a05ed943e29d6071050b731e91829`
- `bruto/instagram/asr/normalized/DHeBC2iMARV.jsonl`; SHA-256 `6f2d503a6e83a8b557f6a70d0a0143f9c7b06a0e2a39b497a825a77cd97485fd`; segmentos base 0 [0, 8]; envelope [0.4, 40.48] s

## DHTt7Sht-RN

Metáfora do cano, gargalo e alternância expansão/consolidação já detalhadas em YT-0081 e YS-0064. Nenhuma etapa adicional, sem novo item.

Disposição: reiteration_growth_constraints. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `7dfb7cf70c86baed2272d3e1870c6e75fd98524ae0a9560047eb455a2bb9b675`
- `bruto/instagram/asr/normalized/DHTt7Sht-RN.jsonl`; SHA-256 `9d129d7bbc95a94f319ae571e5c89e2d28f2ca3a0fbfc5cfe49f81333a07cac5`; segmentos base 0 [0, 13]; envelope [0.0, 65.4] s

## DHMEZLhOs49

Nova terminologia para tese já coberta: sales-based e marketing-based conversion. Acrescenta vocabulário e limitações, sem nova pergunta.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0021.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `337a388ce5d5026bde9e037fb1c89974e4ef9773894d5cdbb66b459aa3f6c7b2`
- `bruto/instagram/asr/normalized/DHMEZLhOs49.jsonl`; SHA-256 `7eef853a6ad8aaeae1d65178bb198b395ac1bd761b24c6b3612715bf9bca3dec`; segmentos base 0 [0, 15]; envelope [0.0, 71.9] s

## DHJq7PhNfgD

Caso concreto do vision board já coberto. Preservar £75 mil como meta e US$70 mil como recebido, sem considerar equivalentes; o próprio ASR admite não cumprir a receita exata. Enriquecimento com limite de evidência.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0022.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `34f8c8a645c016defa0ed35970a6fc5070835937200522f4de8744307986d13e`
- `bruto/instagram/asr/normalized/DHJq7PhNfgD.jsonl`; SHA-256 `6e3a70bec93fd48e462259ad17890682ee7adef25bd2e7bfd72370a06adb2d91`; segmentos base 0 [0, 27]; envelope [0.0, 94.46] s

## DG591xTMIZy

Priorizar decisão, inclusive não, em conversas existentes em vez de apenas abrir novas. Já integralmente contemplado em YT-0102, sem necessidade de novo item ou repetição de resposta.

Disposição: reiteration_dm_closure. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `5a00b50efd398b5970c1b136c05850c20010ee792466142426bc080e28bceb03`
- `bruto/instagram/asr/normalized/DG591xTMIZy.jsonl`; SHA-256 `de3347222d129974d4a0fad90f2fb0de5684fc6653492b781575d5fe20083bdc`; segmentos base 0 [0, 16]; envelope [0.0, 91.18] s

## DEMsxeNpqpt

Balanço pessoal de metas2024 com uma cumprida, outras próximas e objetivo físico perdido em período estressante. Não demonstra método novo, causalidade de esforço composto ou resultado garantido. Lido integralmente.

Disposição: personal_year_review_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `16048061dd2440bd1891e82a57e15bf362e63ec2622bacbd3701ccb177a8d491`
- `bruto/instagram/asr/normalized/DEMsxeNpqpt.jsonl`; SHA-256 `8cb9c54b894dc2a7e99796fe149a45655c19805d2832fc4146841f086a78ff92`; segmentos base 0 [0, 22]; envelope [0.0, 77.3] s

## DECZZeEtIFU

Retórica de que sobrecarga indicaria crescimento. Sem procedimento ou critério de avaliação e sem prova de que sempre passa. Não adotada como orientação psicológica.

Disposição: motivational_overwhelm_claim_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d52b0d01347a567816c0761d6d7c2cc2a810c60ea421ae8f4ae799710ee60f02`
- `bruto/instagram/asr/normalized/DECZZeEtIFU.jsonl`; SHA-256 `9c9bf8c25865949dc06182a0edb1ce509ee7b05a88a1fc139fa463f0853302ec`; segmentos base 0 [0, 10]; envelope [0.0, 56.3] s

## DD9Py4YJFl0

Trust Triangle reagrupa autoridade/mecanismo, identificação e prova já cobertos em YT-0008. Manter nome e agrupamento como versão, sem novo Q&A.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0023.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `9fbbafa8440c0111a40cd4d39fb639c6355b781441139b6071083ff265f96fc6`
- `bruto/instagram/asr/normalized/DD9Py4YJFl0.jsonl`; SHA-256 `dffcd4b79d82cac06af4e7e9f8cb31f850b9ac1e17fe4394792346762f9f64a8`; segmentos base 0 [0, 17]; envelope [0.0, 62.38] s

## DDwpRZQqdn2

Mesma história sobre não desenhar e acreditar não ser criativo de YS-0075. Reitera revisar rótulo com evidências de vídeos feitos, sem adicionar procedimento distinto.

Disposição: reiteration_creativity_belief_story. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e6763abb4d6dd1b4ef9be169555149aa774dbd7e91e4169ca4bed68e19609df8`
- `bruto/instagram/asr/normalized/DDwpRZQqdn2.jsonl`; SHA-256 `0ef78abc1a65d5913847e4b33f6058219914ca150913a2bd45db7539218a9328`; segmentos base 0 [0, 18]; envelope [0.0, 53.64] s

## DDopad3iOMs

Curadoria de contas que acompanha para trocar memes/notícias por inspiração. Essa separação de feed pessoal/profissional já é tratada em YT-0096. Nenhuma instrução adicional; estatísticas externas não verificadas.

Disposição: reiteration_feed_attention. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `4e70332bc20c6a6962ffc9289fca1134ade42f904274445b4e1e5fa62013268a`
- `bruto/instagram/asr/normalized/DDopad3iOMs.jsonl`; SHA-256 `3d72e5b9848e11225d38cd587cf71591f9a78b8049169b20241c1fc66524f2d4`; segmentos base 0 [0, 22]; envelope [0.0, 84.98] s

## DDEmScDOCC8

Três temas de conteúdo: mundo, método e identidade aspiracional, já cobertos em YT-0008. Masterclass de dez passos apenas anunciada. Sem repetir modelo ou aceitar correlação de audiência/negócio como causa.

Disposição: reiteration_content_world_method_identity. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e6293e86edaf0587eb73e66c2a44f8f56d349e1dbe312b35c9d105692dd0beae`
- `bruto/instagram/asr/normalized/DDEmScDOCC8.jsonl`; SHA-256 `6098917ad8ba41799915806b53c67d95a2a3ff9c0120c1ed0f645799e6735be6`; segmentos base 0 [0, 24]; envelope [0.16, 62.28] s

## DDDCSrau2wr

Caption monk mode, sete áudios em geral de uma ou poucas palavras e 13 OCR lidos. Livros, placas e escrita de baixa confiança sem instrução coerente; não reconstruir método de produtividade a partir deles.

Disposição: low_information_multimedia_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1c05a8be235c61f94dcaed432818bb2f9bed84d792154675df3916d4fbe68afc`
- `bruto/instagram/asr/normalized/DDDCSrau2wr__child_01.jsonl`; SHA-256 `ff3a449783dbda60f141685572d1e67343e23270f57f6660706d73eb8f519ba9`; segmentos base 0 [0, 0]; envelope [0.0, 8.38] s
- `bruto/instagram/asr/normalized/DDDCSrau2wr__child_03.jsonl`; SHA-256 `e7cebf46343baae38f2ad38612c270530fd820c6d20b55a457aaf3c6bc2ef9a2`; segmentos base 0 [0, 2]; envelope [0.0, 16.0] s
- `bruto/instagram/asr/normalized/DDDCSrau2wr__child_08.jsonl`; SHA-256 `23dd6627e3e194992f50d889b20832245029ab7b044fe1dd1a30ec09d31905be`; segmentos base 0 [0, 0]; envelope [0.0, 9.28] s
- `bruto/instagram/asr/normalized/DDDCSrau2wr__child_11.jsonl`; SHA-256 `422ab43edfcfd2273e3bdc966a6e647f4e9b7a33b2d6d4bb839a7c2693e423cc`; segmentos base 0 [0, 0]; envelope [0.0, 7.0] s
- `bruto/instagram/asr/normalized/DDDCSrau2wr__child_13.jsonl`; SHA-256 `fba660a9b31ca8c70be46ec238b587e6230f0b8624b3336d94fbb338a2d27eb9`; segmentos base 0 [0, 0]; envelope [0.0, 1.0] s
- `bruto/instagram/asr/normalized/DDDCSrau2wr__child_14.jsonl`; SHA-256 `98f25ad0e3fa487f9160f95dbc3c70a1056a597fb040f3cda5ef2ceb8fa5e3aa`; segmentos base 0 [0, 0]; envelope [0.0, 29.98] s
- `bruto/instagram/asr/normalized/DDDCSrau2wr__child_19.jsonl`; SHA-256 `ccdbc1481d8f6e100e1813139482ec237ac02dcc2b6a17c2e1a755eb76fe0260`; segmentos base 0 [0, 0]; envelope [0.0, 6.32] s
- `bruto/instagram/ocr/results/77ededb3bee5bb5202bd30b9435e8d19bf84cab1541a989ea2b314422ed6fbdc.json`; SHA-256 `2705eda48190ae541980f00378e3dce86164698eb3a1180f79b9f9bf13d82e7c`; observações base 0 [0, 0]; child 0; candidate 297e827723cd299914f3d5f3162eb044f518163ae58712d10393172590c6ae12
- `bruto/instagram/ocr/results/3418923cb1e9affa97adde75cce448f91188c5f5f127eae5381b69c29273dd73.json`; SHA-256 `e644f479b23bccf4102ce19049811e572a07d7d4c13a8d5f89cbe8c4fa84d5e6`; observações base 0 [0, 11]; child 2; candidate 1432c4ddf3a9b68b8e7e416fa44a9b191e05bc3b051a95de2087f1435310da5c
- `bruto/instagram/ocr/results/1f399fe730a6d221bb6ac015652a29a897b6fb4ec989ecfdce70f0aad90b96aa.json`; SHA-256 `c5299209bc587edf8660009650619a2e88b463f164fdab031e746b0a0cf41ece`; observações base 0 []; child 4; candidate 653807ee3e7463cb48e8bfaafe9476b4d3d4a28964954828a96f51aace65b11d
- `bruto/instagram/ocr/results/288208dfe9a632568d14150fa37ea4e8d8328a18f7e5d67c821cbb90007c96bd.json`; SHA-256 `a781e10243ce9dbf4fa607db72120a35601cef582fd346cfebb94e448b0a3bc9`; observações base 0 [0, 7]; child 5; candidate e1775d36b6b092a584898cccdb83d0abf31d13f0c816c4b78d74236e050a86c1
- `bruto/instagram/ocr/results/5bb2b46789d55b9700dccd6a1b5744bb1bda1ac8ad968dbe1646b66f5f112e95.json`; SHA-256 `40f4ff8d03ab2d1b9b6455ed28679c47fd3ac2c98e7ebf75c46d55cb5ae2dbfa`; observações base 0 [0, 2]; child 6; candidate 435ccbba7065dc89ac0f8516a553b9fcebb275fd7e32852196f977e0a311a2a1
- `bruto/instagram/ocr/results/46f799128d7ed025087e480e61bdba952880d0d3dd9179bc9c24628d8974cf97.json`; SHA-256 `d67a01534fe6ca52cbadb4117a3ee18cf505e39c66d3d01de84eec106444b4c0`; observações base 0 [0, 1]; child 7; candidate 591679bf2d166e8903cce6df68c52c6d774a8b4f31016ff30cb74df903d55985
- `bruto/instagram/ocr/results/f9e67d966878c331f7d285aec1417cc61dc4ab8624af426538f50f89b3273792.json`; SHA-256 `87e623ba28806f5390afb15ef64d952b7da5dbae34ca6ec2e6e08ef770ff3eea`; observações base 0 [0, 38]; child 9; candidate f51f42ff1ca4c7eb44e66c07f7793bdde3d8d35646de25a48f93d14252f2d793
- `bruto/instagram/ocr/results/f3c45cdd69ff3b68e27ccb1fc43013ecb0ba5911732546009ddc59f0916b2139.json`; SHA-256 `cd25eb439d645ad73eb6322b09d51f5adc6253984983f70b59ea947cec1398e9`; observações base 0 []; child 10; candidate a823baad77c1ace11e6d03cb57bbdb02218699063b3d9eaa8e646b2f60bf3f67
- `bruto/instagram/ocr/results/077fa8247f75596ecccd86bde6dc2c579c56fd620749b273a3de72288489c329.json`; SHA-256 `ba4726530085ec2fa72008ec4d32f168abcefb80e489553086a7064a514147fe`; observações base 0 [0, 2]; child 12; candidate 628d44e92a43b15cb48ce68c267703323dab9f08d60ce42c74859ffe0eb2d16e
- `bruto/instagram/ocr/results/41cd5b59ddb7cfc1c53f158f90c5ab4949cc762bd7f8c3ae06fc80ae77d8be22.json`; SHA-256 `75d8b883450c0b1e401d901f1d191fa72a498907d2ad8919468294116cdabc67`; observações base 0 [0, 0]; child 15; candidate 45afc09f1ea48ba38e60c5345e578522fbdea7825d25ec128430f40f89eb0602
- `bruto/instagram/ocr/results/9619ce0dba94f013b1d90d8bd93015656ebcc715955e2cfc7c102a6a8bb9f8d5.json`; SHA-256 `a1d3b830bd1afd95604ae43f94b3a0d483a4c5fb0ca056325c88f70308f90945`; observações base 0 [0, 2]; child 16; candidate 83a20c3463ca32eee08c8bd0f8ab8a198a5b2e4869098ed8194800b5e7c12e96
- `bruto/instagram/ocr/results/852df594fed9ceaf0eccc29be45254e248a0f3ecae9801ae40fbd24a348c636d.json`; SHA-256 `f9587e884572742e0635f55bd3570fac7a29135f3fa7f6ec5ab32a4e7cb4b5fe`; observações base 0 [0, 2]; child 17; candidate 1ab017aaf86a7cd5e2a60f0be0930ad7f2f03588ada185681850e7e535a7967f
- `bruto/instagram/ocr/results/49a1c1ded86736c9d1bb334392745f03c2843634082b8aa2e328b91603bbecef.json`; SHA-256 `9c097f624c43f0511ece2582a5cee005e996541087293a46a0ee80bb8a0f0c1e`; observações base 0 [0, 2]; child 18; candidate 9da996e3a1291b5881b690dc2d4e3ffcfad4032c54f71c84ed32602d7f162071

## DC6TGZaKIfB

Reitera contraposição funil/flywheel de YT-0002 com tom de extinção, sem medição ou etapa nova. Não adotar como fato que funis acabaram ou que todo criador mudou de modelo.

Disposição: reiteration_funnel_flywheel_promotion. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e7bb63a2743857837e5a6eaa72d9e3d965e6f92a22c5edb6d200eee06dcc9694`
- `bruto/instagram/asr/normalized/DC6TGZaKIfB.jsonl`; SHA-256 `0ee483fe080bd5766adf0f9b18dbb6de6fc7b1bedf46b2936e8a3a9caa7309fb`; segmentos base 0 [0, 11]; envelope [0.0, 60.02] s

## DClsuuQN50R

Três sins: pessoa, método e oferta, já descritos em YT-0008 e também repetidos em outros posts deste pool. Sem novo conhecimento distinto.

Disposição: reiteration_three_yes. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `79aeb9637ab3792ff5d29f426cda0edebe28e7b7597ff7807e4d99e8879ace2c`
- `bruto/instagram/asr/normalized/DClsuuQN50R.jsonl`; SHA-256 `06a920448acf1feee3e1e458032a9ecb7a843022acbebf2f1c989cb5c583891e`; segmentos base 0 [0, 14]; envelope [0.26, 50.42] s

## DCjH77eMxMq

Aplicação pessoal da Lei de Parkinson por prazos curtos; diferente de planejar agenda e foco em YS-0066. Não aceitar ilustração de um minuto como literal. Extraído Q&A com limites.

Disposição: qna_and_or_enrichment. Q&As: IGA-0011. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `c396490c0a91012cab4b1a11e95c5b7b6df91a533b62920e7c63778839e6e8f4`
- `bruto/instagram/asr/normalized/DCjH77eMxMq.jsonl`; SHA-256 `84b6981ee0e4f5bd78074deaa67e014f5941f708f797e95edc0605d502bd7011`; segmentos base 0 [0, 18]; envelope [0.0, 61.76] s

## DCTvnNKsDZP

Defesa de conteúdo longo e sete horas de exposição já em YB-0028. Clipe inicial sem atribuição confirmada não é fundido com Tom. Multiplicador200 e estudo Google não têm fonte anexada; nenhum método novo.

Disposição: guest_clip_reiteration_long_content_unverified_stats. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a364dac3d8d7ef55bd399c361092f68b4edba2406c437e1f2ac102707db34f37`
- `bruto/instagram/asr/normalized/DCTvnNKsDZP.jsonl`; SHA-256 `7e471a382f46abcc7556bc2b04aaffe808934d9ee5d6a4f205541c8a1e36904b`; segmentos base 0 [0, 25]; envelope [0.0, 58.2] s

## DCMUJzItL-0

Caption apresenta Freedom Creator Code, cinco áudios pouco informativos e 11 OCR lidos. Mapeamento de nomes de ferramentas complementa contraste de modelos, sem novo processo ou resultado comprovado.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0024.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b6ebe6a95d72e9cf5105cd54d5f43c6db21e38c8d7199149513b84f00f1e6e0d`
- `bruto/instagram/asr/normalized/DCMUJzItL-0__child_03.jsonl`; SHA-256 `fd466819adffe472ff1f6c19c7c570255b12b63107a05d2beb1bcc8ff19c3414`; segmentos base 0 [0, 0]; envelope [0.0, 20.94] s
- `bruto/instagram/asr/normalized/DCMUJzItL-0__child_06.jsonl`; SHA-256 `f5b4dc1a3d91a39004a5c520504373d7cf38ea0b124eb16cff8cd57b5bd89323`; segmentos base 0 [0, 0]; envelope [0.0, 13.38] s
- `bruto/instagram/asr/normalized/DCMUJzItL-0__child_07.jsonl`; SHA-256 `61b1e81827354f467fcf6525da8cfee1738e45ea8aba488cd17a3b0a6e31d7b2`; segmentos base 0 [0, 0]; envelope [0.0, 3.0] s
- `bruto/instagram/asr/normalized/DCMUJzItL-0__child_08.jsonl`; SHA-256 `98f25ad0e3fa487f9160f95dbc3c70a1056a597fb040f3cda5ef2ceb8fa5e3aa`; segmentos base 0 [0, 0]; envelope [0.0, 29.98] s
- `bruto/instagram/asr/normalized/DCMUJzItL-0__child_14.jsonl`; SHA-256 `98f25ad0e3fa487f9160f95dbc3c70a1056a597fb040f3cda5ef2ceb8fa5e3aa`; segmentos base 0 [0, 0]; envelope [0.0, 29.98] s
- `bruto/instagram/ocr/results/47a48c1b9ceb04f684e4f4e5661d04df0078016e071af60ac9ba32da5072e10a.json`; SHA-256 `659566f5e5e5d62332725a8654c6b000ac16c2f7c0888b628830f984a13c7188`; observações base 0 [0, 0]; child 0; candidate ecd99c3b6452341541a21bfa4255ac4af6f588ba9a458ad936d767334c522e12
- `bruto/instagram/ocr/results/7afaa1b60d7c1cb502542b5420bd93300702c08a7c01eede25318efcf56a2a59.json`; SHA-256 `ea3a88182b43e0c0a2ef526472f9c18677e3a3e9ca943f6df007f5008aa77227`; observações base 0 [0, 1]; child 1; candidate 63c42e5e0b4ca06dd96b03bbd05ea12eb93a527f73df5b536bdc2dbb7902ee8f
- `bruto/instagram/ocr/results/122a2d2910dc616e03300d71a0dd6ac788cc54e02035225c6e62ba9dddffd1e6.json`; SHA-256 `bf0f511d105367f1257ae51d5617dbdb81e243de1b92373e45560def73bc543c`; observações base 0 []; child 2; candidate 31b800f3536ba8e7ac0c7c36469d41af99d390bf4083e0ee23b34f4dd7ad37f1
- `bruto/instagram/ocr/results/303065fec0efbcaba5019adf20f1e2b7d2c63a58cbe369b60db038f41f53e43d.json`; SHA-256 `aab5577b2ff9794fbb17d88d6f0a22907a4374eea94df690ba9db327dca383a0`; observações base 0 []; child 4; candidate 17a09f4e31b72d9edbcbabae6be0a5d9ca322c52d9b6cb501c7f6b68751664e5
- `bruto/instagram/ocr/results/78c620b4c57713e1ac8fd04c9570fc1f0df8fc08615471e589b0cd5f4a1c6bb2.json`; SHA-256 `41bdf8b36418332547b8e3457e9dd07e4b4da89cc2266435c26a7fecd62b1fb1`; observações base 0 [0, 4]; child 5; candidate 33434e4be85f1c631f54701c82d1066cc4324194c5d7ef84bb5eb1c6c8605cfd
- `bruto/instagram/ocr/results/542022375f4074070691f726d71f5c65d55868afeab32ecf1f445575f4a6c239.json`; SHA-256 `e9e5570d7101bfa424d955ad0f2636a6099ec2b07f0ed6f1e00633bdfac71bfa`; observações base 0 [0, 2]; child 9; candidate 6538c8c30525b4c6c00aa05e5c35c2d0999a836960a10b62201d1db9348ba695
- `bruto/instagram/ocr/results/5e33463ae300c9c72fa403c78839400bc41b4c5902a3b9b37f859ac24f0e70e0.json`; SHA-256 `e32d01146c787faf784d8aef7459fe55f8d02106bf503b22856cf1b4c1cff2e1`; observações base 0 [0, 4]; child 10; candidate e23fb1f9d2dac08a9f4c60f369d3cdcec70ed42c25fac7ea90d40c52c81657ea
- `bruto/instagram/ocr/results/ab2443500d2f25d6be91e8bd11fc739b70f76cf6897e9d042f71a6c87ca6e7f2.json`; SHA-256 `34cc40c7dc797975be39ad7d417de4de93e37484ae13afee84ec127215ee8655`; observações base 0 [0, 1]; child 11; candidate 71c75cea4f6456ea5b484eedffff42198da07339cfd30a5b7c4d4eda001134e6
- `bruto/instagram/ocr/results/cc2f0d2b34abe715bf2a777ed098ca2e4f41c15fd688f9baacca10f2f3b47c5d.json`; SHA-256 `9db2ba3d2df60573f66c8aad50c62202a68561c29981be457cb2bc1b0b344813`; observações base 0 [0, 15]; child 12; candidate 2d027ae69db289d2e883d1765e9b2f3882b385c654cc46bc1d9d7db0d675f157
- `bruto/instagram/ocr/results/c700a0d3757e186c457215d765037fb8028460fecc352278bc6421afb338bf4d.json`; SHA-256 `825c2cb8b8aa740d58f252afe15466f2b82d797eb9f1f77332484813220b5170`; observações base 0 [0, 1]; child 13; candidate 9fd4ecd0f122f75bb66816cb3111b40a296851750a72e56b6b79e3d57e4a924b
- `bruto/instagram/ocr/results/24e57b61a531e226d25828d84877ec482cfa719fff33e0003c892418da9acd69.json`; SHA-256 `2029c02409068c3e36e4492b9a99029fddb28d3ac8f34d948369e3cabb5a828b`; observações base 0 [0, 1]; child 15; candidate faf2e89cef5f5654f696c1e2f8e9929af49e3e7ec101c60db4ed2f364adc057d

## DCER8Qaq2wv

Anedota de jogador de rugby treinando em suposto descanso e analogia de consistência. Sem cronograma ou contexto de recuperação; não transformar em regra de nunca descansar.

Disposição: sports_motivation_analogy_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `8ec0294544847038221c4e91e2883870b5f59e2a6ed939b8070fda168278c588`
- `bruto/instagram/asr/normalized/DCER8Qaq2wv.jsonl`; SHA-256 `3dc5e819f4e586b5fef5a472d44a4d820eb46052122e7374e1bc3ffc91a013ba`; segmentos base 0 [0, 11]; envelope [0.0, 55.18] s

## DB_FFmRC1dZ

Lista de hábitos e clareza sobre vida, valores e motivação; modelo amplo já coberto. Nesta versão pede cinco metas por mês, versus dez em YS-0066. Registrar diferença de quantidade sem padronizar.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0025.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6f07e51ab5f2c3c1e7a508672ae6183656495403acf2f81dd3c8c4f2fb0e3d36`
- `bruto/instagram/asr/normalized/DB_FFmRC1dZ.jsonl`; SHA-256 `77a11c4add3fb5afaaf5c6685368e6aa84b2b510ccedbcabcd23a50f4645c31f`; segmentos base 0 [0, 18]; envelope [0.0, 40.6] s

## DB0xvItCuBe

Repetição dos três sins, pessoa/método/oferta, de DClsuuQN50R e YT-0008. Números de audiência/leads são relatos, sem método adicional.

Disposição: repeated_three_yes. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `4acd85abe77d6fd70f9a00554f4aac963646a2a12ab8262cecdd4fab6a184e0f`
- `bruto/instagram/asr/normalized/DB0xvItCuBe.jsonl`; SHA-256 `443da93f1951c9cc5252503468016363935bac9a8503a5e08346b59128b518f9`; segmentos base 0 [0, 19]; envelope [0.0, 56.0] s

## DBiwU77IdWl

Clipe inicial de terceiro não identificado e relato pessoal de saída do emprego separados. Metáfora de salto sem paraquedas sem avaliação de caixa ou risco; sem método útil novo e sem adotar urgência como garantia.

Disposição: risk_motivation_story_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b6f4b7dbc967277ee91c1cd9e5ccf5885e21b7fae928fa83d8d90308033812e5`
- `bruto/instagram/asr/normalized/DBiwU77IdWl.jsonl`; SHA-256 `06eb72967fd8901916aff8c980504bcb5187a6d5dd3b587cc9f432c3a700ce0f`; segmentos base 0 [0, 17]; envelope [0.0, 56.16] s

## DBa9nI-K20j

Variação dos três posts fixados em YT-0008: origem, valores e método com caso. Enriquecimento preserva composição distinta da versão mecanismo/antítese/identidade.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0026.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bb3a0fd8aebba31b37b048c72179b9b55f66d8db2a961420cbe57f010011368a`
- `bruto/instagram/asr/normalized/DBa9nI-K20j.jsonl`; SHA-256 `d65f4c4dee5e6a8dbe30f0a9dd88f0d44738569bd879bd29836e5a9832f35741`; segmentos base 0 [0, 15]; envelope [0.0, 57.28] s

## DBYYTGytPmY

Clipe de preço com falante não identificado, seguido por opinião pessoal sobre investimento. Diferente de objeção de tempo em YB-0046 e comparação de cenários em YT-0043. Q&A descreve a retórica, sem presumir capacidade financeira nem eficácia.

Disposição: qna_and_or_enrichment. Q&As: IGA-0012. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d4fe54b8ab97bd5753e44cb97ca5df63e6842f2c2f4c6a233f97cf77c94f8323`
- `bruto/instagram/asr/normalized/DBYYTGytPmY.jsonl`; SHA-256 `bb97aa5832c96521fa8552c52938e5edbc0e6f06de03c6f01abb8ff4897acdf2`; segmentos base 0 [0, 24]; envelope [0.0, 50.42] s

## DBI7iAPJygB

Convite genérico a agir nas metas adiadas; sem critério novo para escolher o passo ou avaliar risco. Reitera priorização, sem Q&A artificial.

Disposição: motivational_action_prompt_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e55e3d74b2e4460608abbab876cc978536320829ddd8647f6465e2b529185494`
- `bruto/instagram/asr/normalized/DBI7iAPJygB.jsonl`; SHA-256 `7e0c7f039649b4750b2237854d067b2f00338638e48c641509edfa5fffceb426`; segmentos base 0 [0, 12]; envelope [0.0, 52.8] s

## DA-oVofpIeC

Três argumentos para YouTube: exposição, efeito acumulado e mudança de crenças. Já cobertos em YB-0028, YT-0006 e YT-0008. Estudo Google e ranking de busca não verificados nesta fonte; sem método novo.

Disposição: reiteration_long_content_promotion. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `ee6cbc83f09e7dba63f76d85b1b847a346576375e9ede73373f03cd455e3a475`
- `bruto/instagram/asr/normalized/DA-oVofpIeC.jsonl`; SHA-256 `725d90d7e9b00bd3c52bb68927b811136541115572339383ab74ada1ec1be139`; segmentos base 0 [0, 19]; envelope [0.16, 60.02] s

## DA5ey75skEH

Reitera diferenciação por crenças/método em vez de seguidores e promessas maiores. Mesmo antagonismo funis/flywheel já catalogado, sem novas etapas.

Disposição: reiteration_belief_shift_promotion. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `72d0918252e318a1944581234b0f5caf0f575485861d0e5527d98a044254daf6`
- `bruto/instagram/asr/normalized/DA5ey75skEH.jsonl`; SHA-256 `88e48292559852005b57cd0f961c8e7fe53c77a820749bff7ba49d29713df8f4`; segmentos base 0 [0, 18]; envelope [0.0, 48.92] s

## DAvgoLPte5J

Workshop de checklist porUS$20 anunciado, com data e sem gravação. Nove OCR lidos, principalmente testemunhos e resultados de terceiros. O checklist em si não consta; não reconstruir a partir de prova promocional.

Disposição: workshop_promotion_missing_promised_checklist. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `67e8f6e14d8da48a7ecbacbf93633b4c7707189ccd0046c615c97f71dcd66150`
- `bruto/instagram/ocr/results/0e897de1c0b789bdaa35f86967dc992f5502c6ed55ff2e6eeb470f7d20c8ec89.json`; SHA-256 `2ffcbb7ec1db938b73b0c8df0ebbd1f27199a7d3225f52560e05c25bd903ef81`; observações base 0 [0, 3]; child 0; candidate 98cd8dd6df5b1e6562f2fcc979a054847892bc64b3de96529f0db86348fec39f
- `bruto/instagram/ocr/results/19d7d169d0ab9ed6b130b3cdb56bddb719edd2a963587bd324a21cd820abe38a.json`; SHA-256 `9b6748bab0493c2b7c32d30221115c582d4eba6b3b6689da958c29cf5371304d`; observações base 0 [0, 3]; child 1; candidate 4ebed5d87c0a63af4283ee79b3229833a6ad46d794e1bb4d4636b41cb4184aee
- `bruto/instagram/ocr/results/866150fe6b5370764dc9cd16cf9a57d37fa5386d1db228074baea928132c93af.json`; SHA-256 `daba1cbdbbe91206d6bde46b7090bea7a09af6b2a2464554bfe038a3ddd6842c`; observações base 0 [0, 18]; child 2; candidate f6a1f6557f56f750c73a9152b6c3379a6da65d50b3579af1aed250309a2145d0
- `bruto/instagram/ocr/results/08c765cd78ded1e876d0a2a30b8cee2bdea33c5a1ecfdcc8cc66b94bde87858e.json`; SHA-256 `39a60800faa43e613ad221de34be85de9645bccfde00e3de5494990de2e21e00`; observações base 0 [0, 8]; child 3; candidate 62d6a93fb2ef51b547cacbd9302dc3abf605305282f2cc95bed983129b343204
- `bruto/instagram/ocr/results/3e045772e9701764747236b3ef2b0a05e8d257363ee9b019b53b3c7d37cf89cb.json`; SHA-256 `4bbe36a0f5824e3cb95efb557ebb36f12ee2c74bb2314b8c0a3113533ea5f933`; observações base 0 [0, 12]; child 4; candidate 09722797ef83b5d9d88eddfbf95f6535b5f5b0722efad2cc569d65e7835f0e82
- `bruto/instagram/ocr/results/53e99c78039d173dbdff7958e6f133172722d39a3786298c78d272734abfd956.json`; SHA-256 `a0acc249cfadde2fffa200fa4baac673fa8856ab4a1d553d0edf2cb874c9ea29`; observações base 0 [0, 7]; child 5; candidate ed4d466d749e8dbe5b09f008f8c5eebd0d9dd77398453c893c36a1b7a027f0b6
- `bruto/instagram/ocr/results/c9543cc07501f1ee334e9154e8b97be4b813f85193f846647a1030578097a267.json`; SHA-256 `d401c2703253d77562b886535781b584a8a639537144344fe6465689b0e1088c`; observações base 0 [0, 8]; child 6; candidate e117939835d05ed9ddd33533a18717c4190419f19e744848df73758ed32e51e9
- `bruto/instagram/ocr/results/d750b53eba966610db65a2a3a365384eaef1ad204db4d0e4507142c0227370b4.json`; SHA-256 `891437187113dc7b7bd941f864fb0d96bc1ca7aa6541da214dc249908a3efe3a`; observações base 0 [0, 8]; child 7; candidate 22f528cdb2b82fff48d5b4c448030de28a099a0a7b9207f02067903b2589e973
- `bruto/instagram/ocr/results/0d6f03d30f87965177695e01dd3b1d56bf165d56ecf292f28f9b79aa5abe1390.json`; SHA-256 `9d8c0e4082f36fa49f5139a266dec7d8e4d7a8ea4873a841312ece6635e6f659`; observações base 0 [0, 7]; child 8; candidate af27bfa36fffcf35a913b95e9a7a541123cb4b9a12f32fd4869aad67afbfe0ff

## DAqCD5dvOdm

Modelo de sessão de flow com três condições e bloqueadores. Distinto da lista ampla de gestão do tempo. Fonte citada pelo narrador não anexada; Q&A descreve sua proposta e não promete controle de estado mental.

Disposição: qna_and_or_enrichment. Q&As: IGA-0013. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e6a53506707e8ea62b7bbad1dad4b22d253d50b9f1ceca29c597ff3c4201565a`
- `bruto/instagram/asr/normalized/DAqCD5dvOdm.jsonl`; SHA-256 `e20541b5ffbfd1726e422cf25661a268ec2234ca2d958ccae12ef7b75e82bcf5`; segmentos base 0 [0, 15]; envelope [0.0, 79.06] s

## DAS21glSXBg

Mais uma repetição dos três sins já em YT-0008; a oferta detalhada é somente prometida por CTA. Sem novo método ou adição relevante.

Disposição: repeated_three_yes. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e7b99e81f3d045c038f6bce4bb97049b2c4497d315ed4f80eeb2384b5d90ab2a`
- `bruto/instagram/asr/normalized/DAS21glSXBg.jsonl`; SHA-256 `ac1f4bda0f2d49a9dfdeaeef7bda9f94e4542689fd563b005eb57cd342e84ee0`; segmentos base 0 [0, 10]; envelope [0.0, 36.64] s

## DAF_inMP96G

Tese de trocar tutoriais de como por conteúdo que explica porquê e muda crenças. Enriquecimento de posicionamento, preservando tensão com fontes que ensinam métodos e IP.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0027.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `fc844714890dd7a4aa69cd71dbcc55f44750b32122d853b0fffff506e76a8cda`
- `bruto/instagram/asr/normalized/DAF_inMP96G.jsonl`; SHA-256 `e7db503e59b2a4b1ee7a05d3f4ab314e09f849bcab215501bce5028795925aff`; segmentos base 0 [0, 13]; envelope [0.08, 49.02] s

## DADaDhnBvkv

Variante de objeção financeira: custo desconfortável como razão para executar. Mesmo reenquadramento de IGA-0012, sem novo Q&A; diferenciar dificuldade real de pagar de valor percebido.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0028.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1e59298bb1070fc7c3958e9c53319f3a1e14958766c9bf96854a662243ed3b09`
- `bruto/instagram/asr/normalized/DADaDhnBvkv.jsonl`; SHA-256 `e6e464e0aefb71bbb347cda37e2d37f2c626e1c3571a6f2d0e13b4c1b575a99d`; segmentos base 0 [0, 10]; envelope [0.0, 42.42] s

## C_z95s_qnZm

Fala inicial de terceiro e exemplo do narrador separados. Capacidade77 grupo/20individual e janela mensal são versão de setembro2024; enriquece venda com waitlist em vez de novo item.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0029.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6a7fc2cf5d3b7de3a1afedf61437e54d02f671e5e84b888a1452b624d5bb9d0a`
- `bruto/instagram/asr/normalized/C_z95s_qnZm.jsonl`; SHA-256 `348e440cb00e3ca548c73dc54b071e35e0cf8b4fdf894922bac194e443cd643f`; segmentos base 0 [0, 18]; envelope [0.0, 66.02] s

## C_xYgy_qEXk

Resposta concreta ao pedido de preço em DM: pedir permissão para investigar antes. Intenção diferente da qualificação geral, mas deve registrar conflito com venda inteiramente em DM e não adotar regra absoluta.

Disposição: qna_and_or_enrichment. Q&As: IGA-0014. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `2a5a83877c0440f917f545ef836b71e1160eb77797a5389f308b85a68999d747`
- `bruto/instagram/asr/normalized/C_xYgy_qEXk.jsonl`; SHA-256 `be1c122a8c6da24fc8d82a26d3fd0febc693be78cd9816bdd8509ed9321396cd`; segmentos base 0 [0, 9]; envelope [0.0, 27.44] s

## C_vOm_utxQF

Parte5 do modelo de seis conteúdos, já coberto em YT-0008. Acrescenta estrutura da história: queda reconhecível, recuperação e histórico, sem criar pergunta separada por etapa.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0030.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `83060310a6a40a1cd3b807f79ce19ed39ad9482bd510818e6c1886b8eb5c8011`
- `bruto/instagram/asr/normalized/C_vOm_utxQF.jsonl`; SHA-256 `86e077ec739e783df15130a0257db7eb4cad0febe0ac42925b33169f12723335`; segmentos base 0 [0, 13]; envelope [0.0, 76.38] s

## C_shbG1NSns

Parte4 trata prova e audiência como protagonista. Complementa conteúdo com enquadramento narrativo, sem converter resultados citados de clientes em fatos auditados.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0031.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `184dd028adddaa5c5936bb21830a7a6c2d5d94482a6a9474e57aa3d8e2dd53a9`
- `bruto/instagram/asr/normalized/C_shbG1NSns.jsonl`; SHA-256 `10056ae73b87ee76c00276abe7303d0916700180af9b5b43802da9409e3d37da`; segmentos base 0 [0, 16]; envelope [0.0, 73.48] s

## C_fW8iliNY6

Mostra uma abertura genérica a evitar e promove40+ templates de hooks, mas não fornece os templates. Tipos de gancho já em YB-0030; sem novo Q&A da promessa.

Disposição: hook_template_promotion_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `94ebc76263982c807783f871516314734b4258d728786c9472bbc5036a53ce87`
- `bruto/instagram/asr/normalized/C_fW8iliNY6.jsonl`; SHA-256 `c1df4e2747c705213eac0d8a2c13175d5983f94a99eadba422cf1a1bc92e01ab`; segmentos base 0 [0, 4]; envelope [0.0, 15.0] s

## C_P6bcECy-P

Restrições alinhadas a valores e regra de nenhuma chamada antes 13h, já contempladas em YT-0019 e YB-0013. ASR encurta condição temporal numa frase; caption esclarece manhã. Sem método novo.

Disposição: reiteration_values_calendar_constraints. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `fe5d8f848720b96ff21ebc889d9fbc04d0d17d0a18bfe38bcd4eea44398c6ddf`
- `bruto/instagram/asr/normalized/C_P6bcECy-P.jsonl`; SHA-256 `55b23dd465e9b7d678621a00c3ac0c3fabd01f0681e30cecb3cadd6a5ae9c630`; segmentos base 0 [0, 7]; envelope [0.0, 31.38] s

## C_NVYkPhBUJ

Reflexão de adequação pessoal e competências aprendidas no e-commerce que falhou. Mesmo relato de skill stacking, sem processo de seleção ou validação distinto.

Disposição: reiteration_personal_skill_learning. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `dc48508b79b0843aacb2c8c2d4725056f26cbcf3f1675516116a7210d17b7883`
- `bruto/instagram/asr/normalized/C_NVYkPhBUJ.jsonl`; SHA-256 `c78eb1d0dd543dd09feecdbb43121e8590583f70095b944be42dec4cf73e3123`; segmentos base 0 [0, 9]; envelope [0.0, 44.26] s

## C_ILx-oRFrf

Internet para encontrar pessoas semelhantes e leitura de livro como origem de desejo de carreira. Já em YB-0025; nenhum procedimento adicional.

Disposição: reiteration_personal_tribe_story. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b3323aba30b5038c28d6b1d9bf33c6af2faf04f86cb8a4d61b2592f9e07ca420`
- `bruto/instagram/asr/normalized/C_ILx-oRFrf.jsonl`; SHA-256 `0a50e1761bb9c0aafc9b545e603b0ddff5be20ee3d701d23b1ef785851f11751`; segmentos base 0 [0, 6]; envelope [0.0, 32.14] s

## C_AoTZuu1oD

Opinião sobre empreendedorismo e combinação de especialidade com generalismo. Não fornece mapa de competências ou avaliação de risco; não adotar como fato que emprego seja sempre mais arriscado.

Disposição: entrepreneurship_opinion_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `00040b667c69e90c21a240275df129344657b5f6175bc5fbd6c0b4f370cf4b39`
- `bruto/instagram/asr/normalized/C_AoTZuu1oD.jsonl`; SHA-256 `3e051c93d53f6ac39073f6ed1edcde1bf095308e2760e74602acd640d69cd761`; segmentos base 0 [0, 14]; envelope [0.0, 67.34] s

## C-96m_7P55O

Motivação baseada em desafios e persistência. Relação entre sofrimento e sucesso é crença do autor, sem método ou dado; não tratar sofrimento como condição necessária ou suficiente.

Disposição: motivational_correlation_claim_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `afa55c6779433e664e9259a021648b40f93c216360b41c35116c2a7b7603e773`
- `bruto/instagram/asr/normalized/C-96m_7P55O.jsonl`; SHA-256 `27bed0e5423b21704de239677cd3f41bb1b6f1d6763c714b4b5e5c60de0daa21`; segmentos base 0 [0, 28]; envelope [0.0, 69.38] s

## C-4vAnQxsTe

Crença em dinheiro como energia abundante e metas grandes, já contemplada como crença em YT-0056. Sem processo novo nem base para aconselhamento financeiro.

Disposição: belief_reiteration_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `4ef7480350d552106446dc4d4307dd8b229064295e81f04e73bc80e7d53427ac`
- `bruto/instagram/asr/normalized/C-4vAnQxsTe.jsonl`; SHA-256 `8d4ba5a5072a26ed8bde15e888c7590bb1726f3ea3f562f9693a5cd1e28b36b2`; segmentos base 0 [0, 4]; envelope [0.0, 17.24] s

## C-m_2n5iulv

Três Cs reagrupam atração/nutrição, conversas e conversão do flywheel. Números de Dan e prazos são relatos sem verificação; preservar opção de call ou documento.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0032.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3b95909610681ab2cbaf9eb6e95bac8b0ff5c0e808033d9d8c08e378f44e7e5c`
- `bruto/instagram/asr/normalized/C-m_2n5iulv.jsonl`; SHA-256 `d3ea5d33d584995ed5ed63075b7a981ea8ac21c3c1f42b9cec7b603522155485`; segmentos base 0 [0, 12]; envelope [0.0, 62.16] s

## C-kh--tMcfr

Convite diário para algo grátis ou pago, variante de intervalos de oferta nos stories. Enriquecimento preserva frequência diferente e não promete receita proporcional às ofertas.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0033.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `67b236b3121733dcd250d7959c108ed94dd36b08df8bdea351c3a83de1ee42a9`
- `bruto/instagram/asr/normalized/C-kh--tMcfr.jsonl`; SHA-256 `07d4e7e0edb03319d444c91d473fb9aca61037ef6f00ae46d5da582ee5d2a87e`; segmentos base 0 [0, 10]; envelope [0.0, 57.44] s

## C-aH9q8JuGT

Anúncio de meta 50 mil e reconhecimento de anos de prática. Sem detalhamento novo do plano; resultados futuros ainda incertos nessa data, não confundir intenção com realização.

Disposição: personal_goal_announcement_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `35b74d88e9b7c858801e2103c84a1bbc030de739cd9b53c587a2932eada596a9`
- `bruto/instagram/asr/normalized/C-aH9q8JuGT.jsonl`; SHA-256 `1caa2e1e5fff15eee1b95321b5c97e346c45dc5dc68e5bc4868ca9e3e463a269`; segmentos base 0 [0, 8]; envelope [0.0, 46.26] s

## C-J96xktph_

Caption sobre tempo com família e citação atribuída a Amber Lyon; áudio com erro sem segmentos. Tema motivacional já em YB-0044, sem processo novo.

Disposição: family_priority_story_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `22e8e5783937794618038951511ca264c610e080a774b96ec19f3378d7cc363b`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C-IGX_gpe71

Sete passos de Winning The Week já completos em YB-0009. Acrescenta exemplo de blocos30a90min, mas não altera mecanismo. Fonte atribui a livro sem consulta ao livro; nenhum Q&A repetido.

Disposição: reiteration_winning_week. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `5ed47d4744a601c43b4ff58e06601970a412a1ba0258d9dd1c9b4e544abe7633`
- `bruto/instagram/asr/normalized/C-IGX_gpe71.jsonl`; SHA-256 `01a28e056a3834dd4c97c6e467e10b603c53c34d4b672cf97c882f940d7e0bce`; segmentos base 0 [0, 37]; envelope [0.0, 80.44] s

## C-Et2TNtWrY

Pergunta genérica sobre tornar produto melhor e relato500horas. Áudio sem segmentos; sem critérios, etapas ou prova que sustentem método distinto.

Disposição: product_quality_reflection_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d2f2e8a585640e82e9c8b9d0d0947dd6cb1240cd5586f445e96f6a47284be0bf`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C-C8w7QqVuj

Quatro fases habilidade/prova/comunidade/pagamento já cobertas por YB-0001 e YS-0063. CaptionPIZZA e ASRPeter divergem no CTA; não corrigir silenciosamente nem extrair método novo.

Disposição: reiteration_microeducation_four_phases. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a294ccfc4b4f34f8c83cdc83a8fc24e88e931e2e43e481c374bd74bc367aeed1`
- `bruto/instagram/asr/normalized/C-C8w7QqVuj.jsonl`; SHA-256 `8d0f5aa1374947cee7cb302215999182cf5823a8af9855b479b4e19d787447ab`; segmentos base 0 [0, 18]; envelope [0.0, 71.0] s

## C-Ae2lyqu83

Seis passos habilidade/conteúdo/prática/ensino/comunidade/implementação já em YB-0001 e YS-0063. Valor3a 5 mil e garantia de chegar são formulações do autor, não preço validado ou promessa assumida.

Disposição: reiteration_microeducation_six_steps. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `24819499af7fef361352369ec3cfcba9b9317a779a998dcfe2c30cf0e24fca8c`
- `bruto/instagram/asr/normalized/C-Ae2lyqu83.jsonl`; SHA-256 `dcfd5b1f1b8966ba91c0ed109dc072588484f5599d0a068024565dc560de06e8`; segmentos base 0 [0, 29]; envelope [0.0, 89.84] s

## C94irqKKdKF

Compara volume/preço e relaciona distribuição com escolha de oferta; sequência de prova já catalogada. Enriquecimento no tema de migração low-ticket, sem novo Q&A.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0034.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bdc2caff91c2111e96d818ac3fe7e51645d39ebc5363d6cf15620725ec8f782a`
- `bruto/instagram/asr/normalized/C94irqKKdKF.jsonl`; SHA-256 `79821b17f2d762f7c8adb2fd39a68d2b83da23ffde32b5098195dcf86bd06395`; segmentos base 0 [0, 11]; envelope [0.0, 65.28] s

## C91nflvNSDz

Citação motivacional atribuída a Zig Ziglar, CTA e áudio sem segmentos. Sem procedimento ou conhecimento distinto para Q&A.

Disposição: quote_only_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a90c881390bc19b328a70be887936fdfdf26a0aebba4734d5a2c94a86bb22781`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C9y59HFtwia

Caption cita Donald Miller e três camadas de problema, além dos três sins. Atribuição mantida como citação na caption, não fala de Tom nem consulta ao livro. Enriquecimento de storytelling com limites.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0035.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `2dee41d7dba8345d9695c4acf2e541757ffbe0a8ae272864c627846d6c684fce`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C9jWm6ltkja

Citação atribuída a Seth Godin e apelo a decidir rapidamente; áudio sem segmentos. Sem processo de decisão ou critério de informação suficiente; não universalizar pressa.

Disposição: quote_decision_prompt_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `7ba29b6a15b1ca984778bccda2c2f92a37c42b7f058d6b9ecfe6e05c7df0d353`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C9hXhBhPUCG

Promoção de oportunidade com estatísticas de patrimônio e previsão de mercado sem fontes anexadas. CasoDan 3 mil/22views é relato. Não ensina processo adicional; nenhum Q&A factual dos números.

Disposição: opportunity_promotion_unverified_statistics. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `523e59071a775fd19927e63fd82a98fcb159c3b792d406c8066c2fe1c2284a73`
- `bruto/instagram/asr/normalized/C9hXhBhPUCG.jsonl`; SHA-256 `d9560d79cf443c25fa62e45ca7b9938e36d2218ba4428dbc576f54b65d89be66`; segmentos base 0 [0, 19]; envelope [0.0, 69.28] s

## C9g2gv-NXY_

Caption sobre foco no resultado do cliente e citação de Donald Miller; áudio indisponível. Reitera consolidar produto em vez de só aumentar aquisição, sem procedimento novo.

Disposição: customer_success_thesis_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6708e466c1cb76b6e7fcefd42764288dc8833061fdf2300bf2c888c79e6a0f15`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C9cMExLtQy_

Frase sobre clareza conquistada por ação e CTA; áudio sem segmentos. Mesmo princípio de experimentar já em YB-0010, sem nova etapa.

Disposição: clarity_quote_reiteration_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `223e3348f39c7e928710edbacd803134f9d56f05c08c450a4a6c218d461899db`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C9UVD55ta1v

Citação de Alex Hormozi sobre dizer não ao que diverge do compromisso, sem áudio. Prioridade e foco já em YS-0066; não atribuir citação a técnica criada por Tom.

Disposição: attributed_quote_reiteration_focus. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b1f43461e81efda3d807f1b3925b23721c0250c7306bb64c7e39e6256d3f2e92`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C9FFn6Ft_hv

Caption propõe um canal curto e um longo, exatamente a escolha já em YT-0006; áudio indisponível. Não é nova pergunta.

Disposição: reiteration_two_channels_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `099c98aa413cbbbcf86c699421f53531bfe460ccda1ee10707262ad215afec5d`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C8okJG3taL1

Dinheiro como opções e energia, valor como deslocamento da dor ao sonho. Crenças e metáforas sem processo novo; áudio indisponível, nenhuma orientação financeira extraída.

Disposição: money_belief_metaphor_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `c142b4b3d9c62ce79051e8133287c2abd60fd5bb81e09dc339f68267022a744f`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C8hF_eZtr74

Bio simples que diga público, serviço e diferença em uma frase; já contido na preparação de perfil de YS-0067. Exemplo da loja é analogia, não teste de compreensão por criança.

Disposição: reiteration_profile_clarity. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `c2d61506942c39a2f4d3a5a95adba8a5da71697b7b98c0f34cad774626eb3959`
- `bruto/instagram/asr/normalized/C8hF_eZtr74.jsonl`; SHA-256 `da206ef74eca0d61a45ba47a8aa8027a3060348dc6e5674e970b31ad3bfbc83d`; segmentos base 0 [0, 12]; envelope [0.0, 55.18] s

## C8b-6CKtBDA

Organização concreta em três pastas pessoais, provas de clientes e referências de marketing. Diferente de biblioteca de conteúdo próprio; novo Q&A reúne as três funções.

Disposição: qna_and_or_enrichment. Q&As: IGA-0015. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `2ea12712ff34c5808e6008852fc71c936ea08ee7e70e8214234602c842a6a031`
- `bruto/instagram/asr/normalized/C8b-6CKtBDA.jsonl`; SHA-256 `69a0b30cc1b0759cbf2da7aa1ce583ffe4dc37d22a4a1d26e9db1b78d109eae3`; segmentos base 0 [0, 14]; envelope [0.0, 83.08] s

## C8JntL1pjZB

Caption e dez slides OCR sobre casoJake lidos integralmente. Quatro mecanismos já em YT-0013; Discord e lista de e-mail exemplificam adaptação de canal. Receita 85 mil/16semanas e regraGoogle não são prova auditada.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0036.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `28f19c60a179a6f6375429d48348bd60b5c42ffb12a33489079172b516ba665c`
- `bruto/instagram/ocr/results/0ffc35a369de92a372fbb6b5e793c914471024648b5ec6b9fa0973ad8b0c7308.json`; SHA-256 `a0efc5e17d565b5dd34a65a4de481755bc41589ecc862012fb6f05880fa016ac`; observações base 0 [0, 3]; child 0; candidate b4cbea1c7ce80ca37cb43346b7ad664cb308f6d31ac225d30d631ddd2b008679
- `bruto/instagram/ocr/results/8bed7c7b480242a5f857f2cd652b07a981aa48b7d3d3ffaeae61d096e3f29f42.json`; SHA-256 `bb291d8221e4fed319fde45d2173d648dfd2e794df47dc4112eba2fbb862365c`; observações base 0 [0, 25]; child 1; candidate cd27725533fdffdfbe11822f3d3fe790a531bf7cb899a6e23af1e6be04444a03
- `bruto/instagram/ocr/results/9a510ec2015858442a4b5ca2ad55375e21b2cba94ec6dd93d790049f13a45749.json`; SHA-256 `8a9415455707b88a3da71fc76c180378e6eb378eb550ef48db38e56c83a34e81`; observações base 0 [0, 7]; child 2; candidate a6c599cddc95777fcd09804913f6ac7411f80d2b7bcb04e7b39ca589bc72f14a
- `bruto/instagram/ocr/results/8bfac2f831e87cde01c51ec03760533fbb2074a2dc3258fc75f3b818e633c50f.json`; SHA-256 `8dd141cd939e30719bea0b43fa8a9fef6ee2812f0ad814b7ec5ff380928ae1da`; observações base 0 [0, 8]; child 3; candidate 0d5d1f94bb69055f3088b06530b3e08e84decda06730bed04ecf310d0689dd7f
- `bruto/instagram/ocr/results/7cfd66139281d77e306e55ea4ae679a346a3b3e7dc899760944402041c7d075a.json`; SHA-256 `daeac995a5173bbb5fcf095d0668c4b93959bc3601e145a481dff8997f10ebc0`; observações base 0 [0, 17]; child 4; candidate 950efbfeb071e34d4e172f3059f76ff59028d172581e30b4f75f4d60d8859707
- `bruto/instagram/ocr/results/9e5bcfcd407c1f2e5afadacc6e471be83250aa0805d6e48830a82fef716965d6.json`; SHA-256 `815d745d47cba4fd6f1615b6b6c4b09cb89cc261339dfd124d5d9cb6cd15845c`; observações base 0 [0, 8]; child 5; candidate 0ee2fafe291f26b49f5135bfddffb88ab1c27e12268635fbcae66fbcccd9370e
- `bruto/instagram/ocr/results/43157242857ab4bcc721e7ff17280fbf677f8d56acf3c38bdca9e7c4c6854a6d.json`; SHA-256 `eeb733d15558b88b82ef7f2b44b170af29d06980dc96193f014ba2faa7cf1082`; observações base 0 [0, 10]; child 6; candidate 3e74473833eb7d8011d7bd72e8304d9341a82fdd2e7bc961df9e2f0ac0640fd5
- `bruto/instagram/ocr/results/45c89130a5d6174b35a89fdf9f61518b6390e5648cf0f37023798c9e9aec33a1.json`; SHA-256 `3d6a0daebc51b4e9a4a2ab34374399668a2ad00f1494b8873ba9b47fb2fec169`; observações base 0 [0, 9]; child 7; candidate a1c0e85aa25ebd286ff7456a906934d1205ff0f0059675c5d48f5a5985e1ba62
- `bruto/instagram/ocr/results/6fdb81dbe950d2852a64941b78a4ff71c1c0586ae9f311b96493f7b3b8610297.json`; SHA-256 `4eac419a8af2a36c4772cd3561fa528ccad4c97cce009ebe77800ca87c405d9d`; observações base 0 [0, 9]; child 8; candidate 0a7cebbf156f942d4d1b224d97f74ffba22adfa5ae9b0c2ec9ae7a71bc827348
- `bruto/instagram/ocr/results/8b7dbfe574dd5bc583a3b6d8397f16748b70466ab2cba15fc61e24f26322697f.json`; SHA-256 `306c2e05a8a1c99e768032d722fb98b278e7d8de92a4b2c66e3bf5db49f495ab`; observações base 0 [0, 25]; child 9; candidate 9488546b51a8a0fa882a593ec99190518acca1110313aac4c3c4cd563a8ec3f3

## C7tZ8QQN2pR

Taxonomia de cinco atitudes distintas da dicotomia medo/fé de YT-0056. Todos os dez OCR e caption lidos; preservar como modelo subjetivo de 2024 e tensão com adaptação do modelo do mentor em YT-0020.

Disposição: qna_and_or_enrichment. Q&As: IGA-0016. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `63f9648c26ac844aebc22bcdcc3de3b231f5d0583f49ed621cca7dedef8164ed`
- `bruto/instagram/ocr/results/5a43cb705cc2ca51a8549791a133566d1e31292ccdf82597a3d1d0a9bada3fd5.json`; SHA-256 `3d4d86cb135bd108569dc601f6bb8d3804a8943826c072a671bfa7c4c55c759d`; observações base 0 [0, 6]; child 0; candidate 1b5cb548b63afc72252876218bfbfb2e28f1e9ad92295c242e325bbd45a49ef9
- `bruto/instagram/ocr/results/fc3b24c3b4754e9637d55c86f2d0f1154bf5b5697bf9df2aeaff461377b9401a.json`; SHA-256 `7aad12d8b0974a1cb6a4f98eaf3f0cf856d603b3cc3dd34d4aaea91730183b99`; observações base 0 [0, 7]; child 1; candidate 1e963d7ead6b24a79dec0768b08372bea0232f193ab08aeb3527464b177c4b4d
- `bruto/instagram/ocr/results/57d0df0eb5a2af1a9742751f819f6cc720bd16eaaa0746190b5e55683d3d6863.json`; SHA-256 `05a10e602027f69ceab6eb13db6f2aadb9a5e97280699615387b1daec1a63d70`; observações base 0 [0, 7]; child 2; candidate d1e3ad2a952ed47b1d5d45bd2706aba2d4b5d1b0e75c4c17ae7b0fc64ba9463d
- `bruto/instagram/ocr/results/767e07b638a85cda9cce8cb46e9e3813c1ad242fc63a7550ca0a6cc74e64fa1f.json`; SHA-256 `c1f90dfc6ca3bada77cacda0a883489ab30c931eb3254ba955a530a1b8dcddd4`; observações base 0 [0, 7]; child 3; candidate 21a2ad28c7efb4a1f6076c00e6a0441afc58887cefae305997b8c67293f9dffd
- `bruto/instagram/ocr/results/38b25b731ad2f320420fbfc62b7261b8397e34e6f6e230588a6192d46307229e.json`; SHA-256 `439b321ca0690674f6ada953111a96ec984d23fe19569b272db62e625b708033`; observações base 0 [0, 9]; child 4; candidate 91a0edc52aaef6b70f9a2eb3c645f602b1a46cc504a8fe91e99ecebbafe81933
- `bruto/instagram/ocr/results/fc8ab6de8ec57566a5aff154c2f847ccaf087bc082cbc29feebc6691b319af88.json`; SHA-256 `71fd7f8670ff979374f498ef80f229440fead997d6e001b2c85cfa8f9054899c`; observações base 0 [0, 9]; child 5; candidate 8b6dd94c2f4f8933c6b13e54702d10ab12ff32a633a75f838887c562f51d020c
- `bruto/instagram/ocr/results/9e108d589d5d1cc069f3b32f1a41b7f661164d04d79873a852dd5226919c0919.json`; SHA-256 `ffba6781ccf6b1c9806b51eec8c352e76160cafae294e488ddb210de87af892a`; observações base 0 [0, 9]; child 6; candidate ab8a68e32a6e944174514e103ba2526144019596b3fcc88738e1e73708e043e0
- `bruto/instagram/ocr/results/ca024ae80a01536426f9eb3f6154b4d2a59e1642f357e8123b1e9ef3a11265f7.json`; SHA-256 `17a9abab6948db4f7e965a8a226673aa337d70301746de030e2c599d3bb5bc4a`; observações base 0 [0, 10]; child 7; candidate 68d9d6221f10e0ee721f66f6fd05c76913e8fefbb966144576080e0024ec9eb2
- `bruto/instagram/ocr/results/ad827a715b9c941f4371c8475ecaa4f7d1522aed2a7837a180fd12cbb104049b.json`; SHA-256 `5066d291a6c57406ed8cadc02f95f06e62832c515cc4cb92f06c68f9b873cf74`; observações base 0 [0, 7]; child 8; candidate 33018047528f9cd9ca38424add93b165cacf70aff1bf8f45c60139622f335b44
- `bruto/instagram/ocr/results/3705beb872b5b965d0b217e7bc8ff42d454812be59d82a4909f95881e1396514.json`; SHA-256 `2f0318918a9c4d3a1cc05d2e6dd428b8091b6e992a8211ab3874f1dc6b490076`; observações base 0 [0, 40]; child 9; candidate 2de97ddc642f43b20d2e495ef49c09a0f5c25d89153e0aaa19c915370bae302f

## C63Tn6dt7GJ

Caption vazia, seis áudios com pouco texto/erro e quatro OCR, em geral vazios ou baixa confiança. Todo texto lido, sem método sustentável. Não inferir conteúdo pelas imagens não inspecionadas.

Disposição: low_information_media_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `bruto/instagram/asr/normalized/C63Tn6dt7GJ__child_01.jsonl`; SHA-256 `b14f0dd49623fae43109ea43810bd7ebaa1bb41b4d68f875dbe046fc8a76b00b`; segmentos base 0 [0, 0]; envelope [0.0, 3.24] s
- `bruto/instagram/asr/normalized/C63Tn6dt7GJ__child_03.jsonl`; SHA-256 `52a77ec9eba5c70a87784a0f7c233e1b2d147640d03d33d6a7f1337462adf544`; segmentos base 0 [0, 0]; envelope [0.0, 2.0] s
- `bruto/instagram/asr/normalized/C63Tn6dt7GJ__child_05.jsonl`; SHA-256 `e01b2e86d13f0aca57cbb137f7d0a22c5b2f6f0d5aa236354c202eb670240f76`; segmentos base 0 [0, 0]; envelope [0.0, 0.84] s
- `bruto/instagram/asr/normalized/C63Tn6dt7GJ__child_07.jsonl`; SHA-256 `a9a297053fe9be4a662704243c498d836b50e68aaf6c6aeb101a6ae8af6c6743`; segmentos base 0 [0, 2]; envelope [0.0, 29.26] s
- `bruto/instagram/asr/normalized/C63Tn6dt7GJ__child_08.jsonl`; SHA-256 `7fbe351edd42c90f9aca9d2900091a38d06747aec06f3171b42cda065df15e1d`; segmentos base 0 [0, 0]; envelope [0.0, 12.3] s
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s
- `bruto/instagram/ocr/results/d57ee7dbf558036c716e2133bf9d12caa2e36991364c433918ef80abbd17f260.json`; SHA-256 `d444227536040ec4d8422aaf3025eb141323f51c56f7ae16774ba3f7c844b139`; observações base 0 []; child 0; candidate 8894ac65687b5edf763efa3be4bf7a9195e22108a47bf5657ba03cddec0d3aef
- `bruto/instagram/ocr/results/f6bb29c42b685ee2c1c43eb2b261aed287ae81401d28c05c605e07249f1bfae7.json`; SHA-256 `0b884c2fc545bb525f3c70ead602c5af31f05af64888d689401cde114b458a8e`; observações base 0 [0, 2]; child 2; candidate e718fb68a525131c9ab5db70946f9793e12e9225779074e12cd932e4931cf42b
- `bruto/instagram/ocr/results/60a926ca5c26fbe8df147ce4075c5e8d45494384d4881a868355bd1ec9e00db8.json`; SHA-256 `8460f08f03601c73255cf7be4ff7d4a0c99f24ebca14f2d1a7b68184367a0aea`; observações base 0 []; child 4; candidate 8127d6326641b8743d71ea484b6b539fc4583cc69aaff62ccae38d044bef8a01
- `bruto/instagram/ocr/results/90383ca6dc56f89c4961774af73f146f21ea25878333baa6cbb5cf8e9af69a7c.json`; SHA-256 `2b6257b60891fd24912eb072caf687f314f0ae88d85956924116911375456a16`; observações base 0 []; child 6; candidate c8c384a0523fbd5ba2a3c97d64a89312b0414dc3aa422bb75364c75f4b2c308f

## C60vNyYNxlk

Experimento de e-mail sobre objetivos e permissão para sair. Enriquecimento de comunicação de valores e teste; zero cancelamentos não prova interesse de todos.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0037.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `8202533c7ae94274d501a8a23d1b4d2f0d12c8461125c48a981d28db64f87ab3`
- `bruto/instagram/asr/normalized/C60vNyYNxlk.jsonl`; SHA-256 `dbeaf2f2cff9ec84aafd4ff057e0000cf2dc7182cedceacd39d0f035e4c57ea3`; segmentos base 0 [0, 9]; envelope [0.58, 59.34] s

## C6v9pj_NIui

WorkshopOSA e toolkit anunciados; pesquisa de tema, preço ao vivo45 e pacote posterior400. Não é walkthrough real do protocolo; enriquecer micro-oferta, sem reconstruir materiais ausentes.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0038.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1eb735dbcd34e0e5ef29fcfedcc5aedac1f3f8519092583bec769f365499db7b`
- `bruto/instagram/asr/normalized/C6v9pj_NIui.jsonl`; SHA-256 `fdc37b92984ec2a497bba5b4ed85060ae316cb0fce019e15607fea04413d1dd5`; segmentos base 0 [0, 12]; envelope [0.0, 51.54] s

## C6eHkCtt07N

Três previsões de mercado e convite a comunidade. Estatísticas de educação e creator economy não têm fonte no material. Sem processo além de construir marca/comunidade já coberto; não extrair números como fatos.

Disposição: trend_predictions_promotion_unverified_data. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `661dca08a4ea82e2866c28ce91973952633e0044aef5620b105e9858d3aa37ab`
- `bruto/instagram/asr/normalized/C6eHkCtt07N.jsonl`; SHA-256 `9e5c5b3f3424bc93be5f39c7061889a9607de835bd01431d9dd04073c0419cbe`; segmentos base 0 [0, 9]; envelope [0.0, 49.72] s

## C6cBYdnt__M

Regra específica de reescrever dez metas sem olhar o dia anterior. Enriquecimento das variações de metas mensais, sem inferir que memória mede importância.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0039.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d08309b9fc7216659d072258f2eebfcc9a3d09735d029fb922220add41614b94`
- `bruto/instagram/ocr/results/797635b12bb8496c7555a67e8389bdacba21220d5701dae88050273a83e8357b.json`; SHA-256 `4ef5105633c808bfa8ae7397103c7f8769dc754e2b6d07b5e3ed44575bbfbfa2`; observações base 0 [0, 10]; child None; candidate 096b6d445f8dbf3bd8cc6a89142675f655aa615844b3b4c597f12caddadada03

## C6OkyUGtUsT

Caption e dez slides OCR lidos. Promoção de curso e CreatorOS, com duplicação trimestral já descrita em YB-0027. Não ensina o conteúdo dos36vídeos/8playbooks e não confirma atribuição histórica da frase aFranklin; sem item artificial.

Disposição: course_promotion_existing_template_structure. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `038f2583e0414d41bf0c0ac92ab6cbcb24d561e37f18c8e3827397444ae0d104`
- `bruto/instagram/ocr/results/64762dad2cf8fc8631aa90fa59d193c6711119909f06af31160d32b7015c578c.json`; SHA-256 `18df7551dbf9ba61a9e93bcc10b5222bd205e9b893be0b6fbc8c3f21683e9240`; observações base 0 [0, 7]; child 0; candidate 8a5d45079823ca8187f42dea590b7d61d2ca19ebc17df6dc5125d238ae910f2e
- `bruto/instagram/ocr/results/2d4c0dbd00ec300d029d79111be2b2ec7f8dfae2c5eec11691915ed5cbdbbe0f.json`; SHA-256 `769812fa973c2bb7ed97c03e5acaf43f418d52a5f7f9fe5c81366525451c92b5`; observações base 0 [0, 7]; child 1; candidate 267a5dfb79a11ef841ca56d19cbd88bf5100af1e3ad675a3a9d44d622d5d0a15
- `bruto/instagram/ocr/results/674f6c93086e44e1c51755874ee879bec2d5527eb937f2f12a8a4a114f5b65b0.json`; SHA-256 `b741e6104500d120f9273dd4e0a9a68c8acefe9854d779677bfcfe906b1f71e2`; observações base 0 [0, 14]; child 2; candidate 7a85d725b77453584ea4355e34ad62b56b3380090dfeeaa41bf340bcf095c886
- `bruto/instagram/ocr/results/82977274eeec2f8ab03746de7a2d3e9135bbb217da1af6b516dfb3f8812f5312.json`; SHA-256 `ba4ec7e8c377d7f225ae3013004ecbe7201f0e6b9dda64f437499bba39622048`; observações base 0 [0, 7]; child 3; candidate 8f8a865e8b0313847d479b60805a96a2d3096b3e2b7fef4b413607932edc578f
- `bruto/instagram/ocr/results/b0d10fe9e9d6e24460321d7225e6c7a0de49bd617c930af507bff2f82590f678.json`; SHA-256 `eefb73daac3b608831dfe886a7c849b90ac8f237dc4b75dd49ca06c382504f79`; observações base 0 [0, 8]; child 4; candidate 525e69b65e1376d2def2b6867a50fffab458a96ce79bacf8bbcda568005ba6ec
- `bruto/instagram/ocr/results/b7c7f7d598e697326bfca6ba426fe7ed944cc451c0eeb47a7bf7c15f6f26b8e0.json`; SHA-256 `c48ccf90a2effeb3176b40757b2252a1195b79904f73deceecb468cb1f19646a`; observações base 0 [0, 11]; child 5; candidate 39ab78fee76890239c37f576ccf0325d164bb4c4a8df78e0eeabdb941ead5296
- `bruto/instagram/ocr/results/5dc355c8893e508ff947d09dd8d2c754d14f31ee5c282d69370b34cde7f4b900.json`; SHA-256 `5718d4d5bc4e6ab4eb9815a5f76dd2476a1c29d632a12083f9a1e5deb94635ad`; observações base 0 [0, 21]; child 6; candidate 353b51e2c1ef274b2a7391547c30a0fd3e6e0d71b6b9ecadfabf948ce079543b
- `bruto/instagram/ocr/results/0cffaebe91f98648ef2d5036d7f8f939041076bad1494e506a353b6a565cdc3a.json`; SHA-256 `75be1f9a26d67978fc2743daf0119f7ae99c48d13a3f5c80edcbe9555dda9939`; observações base 0 [0, 22]; child 7; candidate 255b75768c585b77b4550d4d4f2f964351ab3661c72476e4216e5b9cf7d261bf
- `bruto/instagram/ocr/results/05e95832a822a086500ad5544e9afc7b56bb5273e1c96aa7f1c801b6cff7dc02.json`; SHA-256 `bfcd232670d77569e19858eaeaeb2180e410c527190a53cfbd4982711443ec26`; observações base 0 [0, 31]; child 8; candidate 60bc2ce0ff897f95a2ea0d7fa41602feaf7b817ee0ce720e7073a193ce0c941a
- `bruto/instagram/ocr/results/cbc67bf43d80ddc96456163d56e978b9af444569e5f8bd4d7683d7cb61dcca19.json`; SHA-256 `bf806621931a560c764eb04c3a23f9485a0b787b84c63d0749bfb3bff361be94`; observações base 0 [0, 47]; child 9; candidate 1bb61cff4fe5c875e889b7bda2b10f8edc7ef9e9db791cf1d88ba75632c1a479

## C6MfxBRt7t3

Perguntas concretas para incerteza de adequação: se fosse perfeito e qual a lacuna. Diferente de preço e tempo. Extraído um Q&A, preservando agência do prospect e impossibilidade de garantir encaixe.

Disposição: qna_and_or_enrichment. Q&As: IGA-0017. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bf573e29d4f0875d7b7a93fdccd445a602a0d49126583198f07071c811ee1a70`
- `bruto/instagram/asr/normalized/C6MfxBRt7t3.jsonl`; SHA-256 `84d788f3c91eb51c08c863bcb87145365411c053d45a940a7d5a00bbbc81afb6`; segmentos base 0 [0, 8]; envelope [0.0, 42.26] s

## C6HRMSWNfTh

Lista de trabalhos anteriores e seis aforismos OCR. Sem processo profissional novo; consistência, intenção e estudante são valores repetidos, não método distinto.

Disposição: biography_and_aphorisms_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `98ade231e6b3f910e0aa4b2a1ce5f5da80e6f98173be79d661ac2fb09a4bfca7`
- `bruto/instagram/ocr/results/8873c955dd023ec6243fe958f6e62b540ce8f5f7baba00736617994ca3b2af1e.json`; SHA-256 `ed551bcb8a08a8c76ddecdc6ffb07085d97adbfb664a0d37a258cc7d4b5ec3a5`; observações base 0 [0, 5]; child 0; candidate 1b786d47a18d43b20b9455cbecfa85de7ab681ae71d37ee3bb36b27e567b0378
- `bruto/instagram/ocr/results/081b98b5b1af407a0ce7b4d64d32b1f22830feb828d4522ce755ac2623c48f0d.json`; SHA-256 `03f06b53d09d8d8591f114c9d84c5aad0fdb6a576ff488651e066931f0adf1cd`; observações base 0 [0, 4]; child 1; candidate 165456012def811d623afc8a833be0a861e2b44ff83420af7144fc88b637c93a
- `bruto/instagram/ocr/results/09bfe4a7367489808930219b963b354468eb61a0e34cf0795f3008fad53cd2d8.json`; SHA-256 `c5373c8891f7da4e1ae655eb1a14341dc3adf5f8f2cd18803a28badd94d869a7`; observações base 0 [0, 7]; child 2; candidate 738b63752feae350dbeb976fb09c9265b5b7d731b4ff186993d458dc94a98250
- `bruto/instagram/ocr/results/037edd8a926431efa54049456b9f2c825db7ddad80b8bf2287beee1e72a12559.json`; SHA-256 `f02225a42d85931ed3049092fa1960f28988c8c993aa3a68a7cbc6f3e3a7ba30`; observações base 0 [0, 10]; child 3; candidate 8ed016724170fdf7bda5fa7c9f1ed54d183eee9a758eea66bd51f100bfcca27c
- `bruto/instagram/ocr/results/00de6b48ca43cd3ab3cf948ae5a0b921bee39e98bcd9b0f827058090146a6b53.json`; SHA-256 `6ac59e48696b3f8a2911c437f2da3ddf75c317e3856114a9c16318301a87930e`; observações base 0 [0, 5]; child 4; candidate 378943bf7aebd1bbfd14a6240221e00aeef86589da6307673aa088c5bbe79b7e
- `bruto/instagram/ocr/results/21c38569c88da8ba4166e549aa9046d2c64c48e8c93dc90eb5c6572eee3addf4.json`; SHA-256 `401cef4fee9a31203490ab137f8928acf04f4a4db465f8bc56120fce155156bc`; observações base 0 [0, 5]; child 5; candidate d935c9bc688da00bb0f6cad574e8ac39766c1fb80ab649535a10fcd6c9b2112e

## C5vRwVttkTJ

Habilidade, marca e venda em três partes; já detalhado nas sequências de microeducação. Exemplos de habilidades e mentor não alteram intenção; promessa de nunca faltar renda não assumida.

Disposição: reiteration_skill_brand_sales. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `ff72e08592c34959fb33fa9de7f6fb55b6ee073ab92343b9b05713ed7e316c53`
- `bruto/instagram/asr/normalized/C5vRwVttkTJ.jsonl`; SHA-256 `30ef14abab7066b598e7800fe5abe2aa0765d30db616c2f2aae50c57c0231f1a`; segmentos base 0 [0, 28]; envelope [0.0, 63.5] s

## C5p6DectSi-

Analogia de visão, plano e preparação com ConorMcGregor e clipe citado. Reitera clareza/plano/prática; não confirma preparo do atleta nem previsibilidade de resultados, sem método novo.

Disposição: sports_analogy_reiteration_preparation. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `819f982b5eb59a16ee042147577d3519dd3f4d1d63c133551b64cb628356b9ab`
- `bruto/instagram/asr/normalized/C5p6DectSi-.jsonl`; SHA-256 `d97cf41d217fc648c06b1cfad127201a599148529d3989dd064be593ccccc352`; segmentos base 0 [0, 15]; envelope [0.0, 65.42] s

## C5jaQskMAKW

Promoção do sistemaNotion para pesquisa/planejamento/criação. Não mostra o sistema nem traz etapas adicionais à biblioteca já coberta.

Disposição: content_system_promotion_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a50ebd902367461aca614c5512cc6b20f3ae12048b2dad64f264f02ae9c53921`
- `bruto/instagram/asr/normalized/C5jaQskMAKW.jsonl`; SHA-256 `f9aaf164f2dc03f8fb7520adcd665138ae885a7f17af2aa2a96086fd0c65bcdd`; segmentos base 0 [0, 8]; envelope [0.0, 52.94] s

## C5dxijWNK4k

Versão de 2024 dos três conselhos físicos/habilidade/diversão repetidos em DLAgfE0sx2f. Sem novo processo ou critério; conselhos de saúde e álcool não adotados como orientação.

Disposição: repeated_life_advice_version. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `862ba9f135cc31e87444861b48bfc60b667ad869db191e8e3c3049b15040ed1b`
- `bruto/instagram/asr/normalized/C5dxijWNK4k.jsonl`; SHA-256 `0e7c516a1fbbf46167784147e81508c8272874260677a12198394efbf20333c8`; segmentos base 0 [0, 17]; envelope [0.0, 77.7] s

## C5XzdyeI-lN

Pesquisa/referência, hook, produção em lote e base de ideias já cobertos; versão com estimativa3hroteiro+1hgravação e reaproveitamento em 3meses, diferente do ciclo6meses. Enriquecer sem novo Q&A.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0040.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `672a424e2bfd6fd2d64ed4ccbe5dba5b0cbb2d6c9b69ed51c19360364d049270`
- `bruto/instagram/asr/normalized/C5XzdyeI-lN.jsonl`; SHA-256 `eaaa314062ed5b2663d304084c84a65fcfa86bd339d5d4caecb8488c2496a3e9`; segmentos base 0 [0, 15]; envelope [0.0, 72.32] s

## C5QkUjRNKyZ

Explicação promocional do modelo de microeducação e entrega híbrida já em YB-0001. Dados de empreendedores e plataformas não verificados; não confirma iniciar sem qualquer recurso ou custo.

Disposição: microeducation_reiteration_promotion. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a40b46fbe14f3bb737e02d9114c72ec38c54b9f70f688ef5b4828e94e6f0fda1`
- `bruto/instagram/asr/normalized/C5QkUjRNKyZ.jsonl`; SHA-256 `8e545e3816d5fd1a324e37633f49c5802ec2e266263deee5b5d7c7406522ba74`; segmentos base 0 [0, 17]; envelope [0.0, 67.04] s

## C3ZwTkWtP3u

MVV é nome específico da visão inicial revisável, com perguntas e decomposição em metas/projetos. Mesma intenção de YT-0095, acrescentar termo e caráter provisório em vez de novo Q&A.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0041.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `7975143131105984d4fc11826f7ac412fdc482b8634a66f2283454b38ba1e849`
- `bruto/instagram/asr/normalized/C3ZwTkWtP3u.jsonl`; SHA-256 `01fb608837dff9a50924f7165d1c5094a732ddea3521788bf8e66709050d8b38`; segmentos base 0 [0, 23]; envelope [0.0, 77.76] s

## C2r-RE5rbaY

Caption e dez slidesOCR inteiros. Lista mistura foco, saúde, leitura e poupança; extraído somente procedimento específico de reserva pessoal. Afirmação de entrar no 1% não é prova e doses físicas/sono não viram recomendação clínica.

Disposição: qna_and_or_enrichment. Q&As: IGA-0018. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `8ca8e36f0a50d23dd857f878cc7d653cd2c45e724b2170ae8b68c9008500dcbf`
- `bruto/instagram/ocr/results/906e80a7ec3b8d36669045b2975535056c1f898edd2ce3b5583890dd177576cc.json`; SHA-256 `0d3799dfc78772211a2674ece94338f826726465d8787625f6e1294a3e3f5efe`; observações base 0 [0, 6]; child 0; candidate 2742225b7507b88f2475185ac03b714ccf1336c5cd34730aa4f088c3a91f9a12
- `bruto/instagram/ocr/results/a8e6f02c05a00eaa8cab6109851cc7a901f1a3dd6a4017be9206ee77401ad4b9.json`; SHA-256 `a51ee8c42eda663e080d6d3a5c596f7c097b7662523b5f098e45d580749dda23`; observações base 0 [0, 8]; child 1; candidate 2a5e68a3a17a7b36d2de61a101c9a17b71ab505e79107ce8dc3060d687cdbb99
- `bruto/instagram/ocr/results/80817339a9088ddfb589502f5f54216b1a77d57ff0cb60d99ac9b37bfd69679c.json`; SHA-256 `0303f3cf543c8000ed6b3e7ac5481c8ebaee09bcbdf80ca42944a309bc8d8c52`; observações base 0 [0, 11]; child 2; candidate 76a7aa8e517127f7152f11077027a41a52e27353d6e41b7b0f3d6fe2722dbf0f
- `bruto/instagram/ocr/results/c9c233adfd0d5fb0d1ece623f5d32764d9042ee396d6cfd627d9a3ba248129fe.json`; SHA-256 `4f0a790acd4d8a8cb1c83a0e65917c979cb6b4f63cd03e003991327a276b9782`; observações base 0 [0, 11]; child 3; candidate c8c977f87bbb7f22ec6da955704e648c057da37677d677e95d350a8a3057ad22
- `bruto/instagram/ocr/results/93e5548536ac7d4ed4533690c456c4588de942fdf003634354550d754887a58f.json`; SHA-256 `c223be7df702d5ea633ccf1642fafb3d5b783c85248bc4bea6d6d09b8db25f08`; observações base 0 [0, 11]; child 4; candidate 39f1ec08d82b9192d7f8b69ca91ce1515497d7082c10bf9f2ff61787b2f600d5
- `bruto/instagram/ocr/results/9d771fe95d73ad16c4367503bdb9de7ae0071a4c1b3a14e771dee81bc2719f4e.json`; SHA-256 `cfe1eea33e43a8be5d81a3d70de7ccf45b0a172afae6e40a3737a0335c4a3a13`; observações base 0 [0, 13]; child 5; candidate 390b35aabb65d161c7088ef58b44fc16ae17bd7ff2e98d38fca1531e21c2c2d8
- `bruto/instagram/ocr/results/b47628f17106f4d6694abaa49cb85581920896a6db72817dce20bf97171a0987.json`; SHA-256 `f890844952052a1d1df48d30ba985e4a832c44b47364cfbade189a8e7c9591a1`; observações base 0 [0, 10]; child 6; candidate e91b134c8bb998200d44b77785dc6fe3631ecd153bf65a69f2c10e1f54a28676
- `bruto/instagram/ocr/results/648a47f69d9a1a206d5faab0cbaba8cab3d0c2d767fe434e0015a573264f9e75.json`; SHA-256 `791992b752464dd757a91e5bfda859ce893c045bf496f61d3597f6a7b157ad39`; observações base 0 [0, 10]; child 7; candidate eb85c3ff5f1de352e91a511ab159d3033053b85ca40d1c5d887ae92b7c082157
- `bruto/instagram/ocr/results/75ef50cab319e146a4ea47f1ea9e52c773aaa2ad94094f359a110417fe02b87a.json`; SHA-256 `54b7cb9545e669ff898d09784502603e5658c8a9c765e82d109e0cfbc896f086`; observações base 0 [0, 28]; child 8; candidate b57224879a5af7b622f72a4b28fcf5e86a4c0b0c74e62753a991f69790a7828f
- `bruto/instagram/ocr/results/f2754f4a9e486895594ec4300498b27ea34218bcd7ffc15c7d50b2e5590afc02.json`; SHA-256 `fce12b55a21f1382e21b309346f35994fc371968bcf4f41e4f7e39110fccc17a`; observações base 0 [0, 32]; child 9; candidate 8d7c605e2ee21fda60ba73cb18bec0333d68e4957c52908f81c7799c559ab75d

## C2Z6tGQNZSN

Caption e dezOCR lidos. Equação4partes já em YB-0012; novo procedimento específico é registrar referências físicas para comparar evolução anual. Separado de conselhos clínicos e promessas sobre idade.

Disposição: qna_and_or_enrichment. Q&As: IGA-0019. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a1221a1d7b501f80f6dda09cc783d3410c81cc2e77b88c60373d4fe78ed48dc3`
- `bruto/instagram/ocr/results/93f30771139286c54cccccdd67fe99f6eff952aa64909af5c960df1df59434da.json`; SHA-256 `aaf71fd0485f69b2e3e3a3306cc28583942bdc3c39667c8c2296eeed3b5b490b`; observações base 0 [0, 6]; child 0; candidate f533283297a141efd5fbc2165c54b905961af01008c9ab7822035682df9534f4
- `bruto/instagram/ocr/results/2c558039dafffb2827b3d599345fd6f32e94cb59e907a1e72a9df3b9216d119a.json`; SHA-256 `f9966b7856d7abb55af4b61252ed6a4d6cc18e1df5d521f281154758e4cff7b5`; observações base 0 [0, 13]; child 1; candidate bb4fffe715e69b428610f4afd84aebe4f84b37fc30cf1d9b98463ff2b035f728
- `bruto/instagram/ocr/results/8e8aa657386f81d3778880109c92e6f2be97c3521d17826496386b09e1e4cf85.json`; SHA-256 `923d78c46371072727a4d82a4d895797c620b88d028b079e452ffe4add8b0419`; observações base 0 [0, 15]; child 2; candidate 2cf81d5e24ae52b572db02b3a2cf1102870fb69526e01e32fc9e608a59283aaf
- `bruto/instagram/ocr/results/0f5234d2b46e4341411b3c7b017d76dc63fa4b381818ad739ca3ee0a13c16ef2.json`; SHA-256 `5495c486605bf1ed2243fa3c3a06887b823dce95b696ba6ee1d008093197d05b`; observações base 0 [0, 14]; child 3; candidate aeed35c113a7b7f64fcf8e117dfd619f1016fccad5dba2fa26b8a2867852c341
- `bruto/instagram/ocr/results/1f726d37290ce740a8432f0053eaddb658be103900cb0deeeef09219a0175b70.json`; SHA-256 `0f0c87410b4cc23d40000c75920f318e5ec0ca55003d0c05a9e9289f7ce7665e`; observações base 0 [0, 16]; child 4; candidate 16101ebf3d4145848d0992757c2ec23b4258eebc9087485ec828dc1223202360
- `bruto/instagram/ocr/results/628c5c0708ad5aaccd9a9376b5c043daa6fa117cb1e040ff79578c8ebe5b8153.json`; SHA-256 `f69e239056a9f7e3e5d25ad771f94184ca1e8a4d3a580c197994eb6924b823d3`; observações base 0 [0, 13]; child 5; candidate ac0cad921b44a650b3f5bc3a4c901358f8bfe2d12f6dd2cb51a7e09fe867c61d
- `bruto/instagram/ocr/results/125eedbdd7d63e639e6b1672b31dc3fb1fbbaccd5137bb1bd219cd6a28174e24.json`; SHA-256 `278db3460d11a164218bb913eda929d82604e53e61d214973eeaa3183cccc959`; observações base 0 [0, 11]; child 6; candidate e70e189d2b1f3f1fd897bdbd43ddb76e34c5f35bbb90e1644fc059b0af48bd35
- `bruto/instagram/ocr/results/0ebcafe6eb0ca47eaed63508d1a69015aa5c8383c0216d1450087d59d2f6b800.json`; SHA-256 `5404c1ab4c59fd882403a05f4ee471a84177d60a3443b39188fceb842149de4a`; observações base 0 [0, 12]; child 7; candidate dfb74b3fb9ce662024e2a1fee09f2dd7ded61ed58df701e773158f5aef004622
- `bruto/instagram/ocr/results/5dad760cea54a4b774a23340452a1f7a722dc6e87249da552d0683e2a1609b4f.json`; SHA-256 `5dfc47b61f0aa6781f75143312350c48aee72885eb72a2a59f061c41dbf10144`; observações base 0 [0, 11]; child 8; candidate 7849c8886f12ac6be56329452a9677a7de3858d49a56a0382b412bac5262cb36
- `bruto/instagram/ocr/results/a30034545ffb5e4ed3b0c939e3e8e355e05a5f9730b446b1ebc51f839b291305.json`; SHA-256 `4f5982f9f2821708f3cc5b54b9a44da844ce712c89af592f37d8aff780d0feb8`; observações base 0 [0, 31]; child 9; candidate 920010b4c11225fc8bac7ccb590b25347ac525ec091e0962cd9f3fa40a497940

## C2RtRw0N0CZ

Cinco etapas de estratégia social já relacionadas ao flywheel. Caption e nove OCR lidos, incluindo trecho inicialmente truncado reaberto integralmente. Critério de clipe com emoção acrescenta nuance à reformatação.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0042.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6e8e280019abae97983fe49b7e3aff6c4015e41e562ab472c9911d84c9f24c36`
- `bruto/instagram/ocr/results/516a4546b4ad55f1d89fb8c8f0ef7e20eae819e0173ce7e9e35c3354ba1189b1.json`; SHA-256 `448591eb0330079448faaee8323a4578b0734cfbb879092d4b51dffea8399e04`; observações base 0 [0, 8]; child 0; candidate 5bfcb3e3b40c56d94348996df8f0ea9f2b313edd30a7044866d6b86f5f3b1ab0
- `bruto/instagram/ocr/results/fb1f54297fe58fa7b2ea710d8cb1b1b51b81ffcc0c9ee0017e792e393a58adf5.json`; SHA-256 `2cecdd5b8e05c1aba6e5862f70a9519d12178565eca66d1cf3e4aaba42325f49`; observações base 0 [0, 10]; child 1; candidate bbc9209a487d61eab65c50388ef1faca09494dcd793716f69a180987ff3595d6
- `bruto/instagram/ocr/results/20650a790ee6bb4560acd394e7231743d10e8e540c7d3feb10bc848fccc42fd7.json`; SHA-256 `8509ebcca6857839cc0f38fdb3ceac271ad9981fe5d5202ca4ac64d1cc706e12`; observações base 0 [0, 10]; child 2; candidate 1c20de5c5eca506ff69e1bb777c37bbebf37a9b2c9bd0a17c6be792f0ae00b51
- `bruto/instagram/ocr/results/8a67f01c1e97b29606a5e4ae89e741e337a7b010058ccc8c89768ffe44dfc639.json`; SHA-256 `6eaf7dbc56f1a50132d11d3ec4a4d389c980e907277e54693ec87f8dfc41df99`; observações base 0 [0, 9]; child 3; candidate a7ff7fc035fe841992805a4ee87b8e989f65ed69fa523c2efcd81cb5bbef0a3e
- `bruto/instagram/ocr/results/e86359a9748886bad48dbc567f2592983d61fac9e1a4baca887070899e03131b.json`; SHA-256 `ba485a9b05a01e896f2e50a3109146c79109cd72cec1b0cd76812ece1378037b`; observações base 0 [0, 8]; child 4; candidate 0c76fe3f4ef231ad85f3ac4ad293c7241f129b24ed9ebc2053b8a43b15b39b4b
- `bruto/instagram/ocr/results/d53422c70c34384aff9f6ef1314024802ed617379f5a820e581c547ea057f827.json`; SHA-256 `ca5d3b47e3013135c8c5dfdda8a5c03a117cfa069b38772c4450157e932019df`; observações base 0 [0, 13]; child 5; candidate 079b1a975d1b4797e28f3779e21db83b5659b80bce661326396924655a41b3c1
- `bruto/instagram/ocr/results/35fa16c00613fc1fad8ab5d6297cfe8e8f9b2a52c2deda41a5efdb799deb2027.json`; SHA-256 `9bd9d271030a37781680640d48f48e5e0b5bfeba45320a429bd8736a27798607`; observações base 0 [0, 12]; child 6; candidate 52188521d25097aeed052f588dabe779190d403eacfa914d9ef6b08c0a30c036
- `bruto/instagram/ocr/results/455fe34149a0f6f849628aca23e2d4c48babc1a5a36e977a84a405808be312c3.json`; SHA-256 `dc1a8211063dce301393d8e6910d8cca30f57efe5d3b4e89c3bef6f37a6dc51a`; observações base 0 [0, 13]; child 7; candidate 3a81992c387b50f6e7a43f5b985c8f586187439cd82fbca8e8d24b71b82b6667
- `bruto/instagram/ocr/results/3d4cd89d7e510a299fcc5af2b58aefeefda97fc1d4897b60403d9b99ca4c9f45.json`; SHA-256 `23d8a871c74b5abfd2449d57b0092f8110dc5e28e256c6675485efff7eb2fea4`; observações base 0 [0, 8]; child 8; candidate f57c173d6aac99956484939296035068436fbb08ca49978786a06950b487e9f8

## C1hfCBPNEhJ

Caption repete equação de sucesso; ASR é montagem de depoimentos de terceiros sem identificação por segmento. Não tratar elogios como fala de Tom ou resultado independente. Sem novo método.

Disposição: testimonials_existing_success_equation. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `f2cbd35e2a3f3c251e0988fa94191c512fcb9c52a2b72437999f15fd6ad1ca75`
- `bruto/instagram/asr/normalized/C1hfCBPNEhJ.jsonl`; SHA-256 `0b2cdbda687dad94d5eb2d8628b2d3ce5a9a6687ec2ee627b1f9f62c0fa8757d`; segmentos base 0 [0, 24]; envelope [0.0, 85.08] s

## C1eXOs-NClJ

GAP reagrupa conteúdo de crescimento, autoridade e personalidade; mesma intenção do mix YT-0073. Áudio sem faixa apesar de metadado indicar áudio, portanto só caption é evidência textual desse método.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0043.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `6505f1656950b57f0e6444d6ffbe27eeeb3151bda2d3f85c31b6f4e60581ee55`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## C0yezj3NOO0

Planoanunciado2024 distribui atraçãoInstagram, nutriçãoYouTube e conversãoNewslettersemanal com call. Varia do longo como conversão em versões posteriores; enriquecer YT-0013 e manter status de plano.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0044.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `ca092a6b33420bb72aeaa5623563fff2de605315c1bc23f09cd93ecdb0eb3352`
- `bruto/instagram/asr/normalized/C0yezj3NOO0.jsonl`; SHA-256 `96049e11d6c6d2deaaa6a803a9d9ef3abc60b7ef2aa403ea596299633da11306`; segmentos base 0 [0, 9]; envelope [0.0, 45.6] s

## C0OkHM1tSEd

Caption descreve três hábitos em cascata: evento com prazo, leitura antes de dormir e registro alimentar. ASR é letra de música alheia ao conteúdo, não orientação de Tom. Prazos/accountability e leitura já cobertos; não converter registro alimentar em conselho clínico nem promessa de transformação12semanas. Na conferência final, os exemplos e a duração da leitura foram propostos como enriquecimento do novo destino específico IGB-0012.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0057.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e546ada3832b0b01448d8c94ab4c59bcbdb56c3b2fcca33335d01bc98a12f7b5`
- `bruto/instagram/asr/normalized/C0OkHM1tSEd.jsonl`; SHA-256 `e85ea67a8a86fcd2e28e9948a4503df179e41e0e45283adbabc5100badfc52ea`; segmentos base 0 [0, 2]; envelope [0.0, 9.02] s

## C0EElQfNONQ

AnúncioAAblueprint para profissionais querendo mudança de carreira. Fórmula só nomeada, não ensinada; resultados de renda são relatos. Nenhum novo método.

Disposição: ad_promotion_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b4ed1e1fcb410d426db21ddca991a8650bfb04d89314a8f203a77d66db044473`
- `bruto/instagram/asr/normalized/C0EElQfNONQ.jsonl`; SHA-256 `66e01251d030752e8392b6da01bb93157cd37de33f7ad8660dff60602a61f73f`; segmentos base 0 [0, 10]; envelope [0.0, 53.56] s

## Cz59sulN4uG

Lista5livros com funções; DeepWork acrescenta referência para foco não listada em YB-0047. ASR contém apenas música, caption é a fonte; não alegar consulta ou validação das obras.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0045.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `92cb50fd2bbdee507f45225db426f506dd300b6d10fd212eaeadcad8af114af9`
- `bruto/instagram/asr/normalized/Cz59sulN4uG.jsonl`; SHA-256 `fc5d1e6a2238a6e1bb780bb5c5d35432ca4ce11149ba27460913f0708490579d`; segmentos base 0 [0, 1]; envelope [0.0, 6.68] s

## Cz39o9ZN4EJ

Três objeções gerais de começar, tempo e dinheiro, respondidas por compromisso e revisão de hábitos. Sem processo distinto dos já cobertos; não assumir que toda restrição real seja desculpa ou falta de interesse.

Disposição: motivational_objection_reiteration. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `154d634da69fcb110abff95d5f823729a3c2b49e5f7984cf329f955ab3f81bcb`
- `bruto/instagram/asr/normalized/Cz39o9ZN4EJ.jsonl`; SHA-256 `03be5b3b1147271e4e979511e59065304b58078eef7f69e0c7f2af5418ca7100`; segmentos base 0 [0, 15]; envelope [0.0, 43.14] s

## CzveuusMwhU

Método dos três alarmes já integralmente coberto em YB-0008 com os mesmos horários e papéis. Sem nova pergunta ou adição necessária.

Disposição: reiteration_three_alarms. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d814d7b92502144546e1868302d40adbb572da6a9a7d193d580a8f9cd64a034a`
- `bruto/instagram/asr/normalized/CzveuusMwhU.jsonl`; SHA-256 `dba71daf77e14e36974c74d8ba54268484d2f2a62b8fb145f3394015e7bd9834`; segmentos base 0 [0, 19]; envelope [0.0, 50.8] s

## CzTjyw4swVL

Banco de conteúdo para perguntas antes da call acrescenta função aos ativos de venda. Afirmações de que só vendedor deva perguntar e de que perguntas sejam medo não são tomadas como diagnóstico.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0046.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b028fa62d07bd6e8f629a5a757a0be60a7bd76880d2fab516db4e525dd09c6ac`
- `bruto/instagram/asr/normalized/CzTjyw4swVL.jsonl`; SHA-256 `3b7df06f23efc6d4e839c5fffb74d8f7d94ec22a135bdac1d76abbcda7840948`; segmentos base 0 [0, 8]; envelope [0.0, 44.84] s

## CzJZcDHsO-0

Caption de seis passos combina foco, plano, criação, desafio, habilidades e oferta já catalogados. Áudio sem segmentos. Relação seguidos/seguidores não demonstra criação de riqueza e não vira métrica validada; sem novo Q&A.

Disposição: reiteration_start_business_caption_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b38e4a4bed74c70492428e675498c0f62ec92d60413b232a7ececd2c4dc560a2`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## Cy3KsFJMc6M

Três livros, com referência adicional TheMountainIsYou para resistência. Enriquecer catálogo de leitura existente, sem transformar recomendação em evidência das obras.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0047.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `cc83b1aa49a40d3ecb722a5693edf4b20dd48edd07a4644976268c62efa1ca19`
- `bruto/instagram/asr/normalized/Cy3KsFJMc6M.jsonl`; SHA-256 `c04abc3f156295a73b320d0240059f36fe9bc2b4d00637c7888b693edda1bc00`; segmentos base 0 [0, 9]; envelope [0.0, 42.8] s

## CyvuwpLMyTX

Apresentação e cinco convites ao recém-chegado: notificações, treinamento, call45min,newsletter,YouTube. Trata-se de onboarding promocional do perfil, não do programa; nenhum novo mecanismo além da jornada já catalogada.

Disposição: profile_welcome_promotion_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `f31b5930aa23948dec24c3f7880ebde6e7e2b12c2c55030856cf0baac98f8083`
- `bruto/instagram/asr/normalized/CyvuwpLMyTX.jsonl`; SHA-256 `93226837015fed1b2a9e77d22f3634443c8f0088f19279501ddddb595b970760`; segmentos base 0 [0, 22]; envelope [0.0, 107.52] s

## CydjPzAMYW6

Defende complementaridade pago/orgânico para atrair e educar, já em YT-0009. Registrar diferença histórica frente a promoções posteriores de morte do orgânico sem resolver por generalização.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0048.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `aa62aa7e1862ab8d98048313561aecb21f899b23e3812a75b56e598a99ae2fe1`
- `bruto/instagram/asr/normalized/CydjPzAMYW6.jsonl`; SHA-256 `cb2ea6cada8c64430c3d5f4217188b8e807a7ffb8bd697174122378e9b34e728`; segmentos base 0 [0, 14]; envelope [0.0, 39.06] s

## CyAtNwdMVks

Missão como interseção de paixões, habilidades e necessidade remunerável; versão de três grupos do ikigai já em YS-0029, sem novo Q&A.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0049.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `8a1809ff4ae55c2a8e73a0db116611b2bce198eb2eb58be33e47caf9dffee10f`
- `bruto/instagram/asr/normalized/CyAtNwdMVks.jsonl`; SHA-256 `e6a6b24c1a8cd63d59c5da240d4d6e3700a510674bb999a9cf74796fef93eeff`; segmentos base 0 [0, 7]; envelope [0.0, 41.96] s

## CxcfKMbMeIp

Relato de autonomia com chamadas em caminhadas e rotina pessoal. Nenhum processo distinto ou dado causal de perda de peso; sem Q&A novo.

Disposição: personal_freedom_routine_no_new_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `9677dbc6387daaa380569a105edf907a6f6ed9af428b02268a11304b951983ad`
- `bruto/instagram/asr/normalized/CxcfKMbMeIp.jsonl`; SHA-256 `3bcfcaadbabc31a40f5e17ece2afd356751a92f83756902e216db647a732cf9f`; segmentos base 0 [0, 9]; envelope [0.0, 47.48] s

## CxZ8Pa4s_2V

Previsão de fragmentação da educação em micro-negócios. Sem método novo e sem evidência de colapso universitário ou eficiência comparativa; não adotada como fato.

Disposição: education_prediction_promotion_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `520d3ce1678e71eebd8cceab0aa4b09faf4daa9a6cee5c97873b7e399238ab70`
- `bruto/instagram/asr/normalized/CxZ8Pa4s_2V.jsonl`; SHA-256 `dcaaed158cce902b4a356619ed2a65af174fa9be2cbfbc41990834172a83aa02`; segmentos base 0 [0, 8]; envelope [0.0, 50.82] s

## CxVIvSAMb5D

Três princípios amplos de velocidade, pagar ajuda e rede, sem implementação ou métrica. Áudio indisponível; não converter relação network/networth em fato ou garantia.

Disposição: generic_principles_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `69387900b4cdd17abba273875d6bbf268b194fc379c417ec75cd240947e326ce`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## Cw2E0jrM-Y2

Sete passos de coaching, sendo o último CTA. Esquema repete público/método/prova/conteúdo/DM/calls. Número15 de consultas é versão de pesquisa distinta das30apresentações de oferta e100conversas em outras aulas.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0050.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `0a0e0ffdc7546d785a782f6b98add7d57fdbca60b30d60ba9981ea10149550fe`
- `bruto/instagram/asr/normalized/Cw2E0jrM-Y2.jsonl`; SHA-256 `1b37ae17ef68f057ca3a47f02e097824c374a1cb6d08c7851355cbedaa5d1def`; segmentos base 0 [0, 9]; envelope [0.0, 62.96] s

## CwuVhH6MGoy

Detalha BeProud já em IGA-0015 e acrescenta pasta equivalente para e-mails. Enriquecer o próprio item em vez de uma segunda pergunta sobre uma das três pastas.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0051.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `91480abcde53bbd861083df8f3db58bb88b14612ea7079b592ac519afeec4877`
- `bruto/instagram/asr/normalized/CwuVhH6MGoy.jsonl`; SHA-256 `b4268f575df490efd130c30a0e46a1030da8233fd5842451dba83cfa43d39c1e`; segmentos base 0 [0, 10]; envelope [0.0, 56.62] s

## Cwdf371Mbd_

Anúncio de curso gratuito com nomeSolopreneurLaunchSequence. Não ensina a sequência; números e transformação são relatos. Sem Q&A de conteúdo apenas prometido.

Disposição: course_promotion_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `ab032106cf5b40dbf6df8dde07eaa373b4bd856d33c6cefec4cef3d9c62ad4b6`
- `bruto/instagram/asr/normalized/Cwdf371Mbd_.jsonl`; SHA-256 `d13f69b5f956f22871b3a447f40995b94dc287608ae6cf87247620df7e25c017`; segmentos base 0 [0, 10]; envelope [0.0, 44.2] s

## CwLACr2MkD8

PromoçãoLaunchSequence com resultados de aluno na caption e outros números no áudio. Sem passos ou critério; não reconciliar receitas/durações nem tratá-las como prova auditada.

Disposição: client_result_promotion_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b273754dc8fd9c4e57926dbb9d65846cea78283cc85cd2e1aed95dee427b26e4`
- `bruto/instagram/asr/normalized/CwLACr2MkD8.jsonl`; SHA-256 `29753309dbf35988e72c37e436b39c027207a0f04db4c8c0f0e050c6860cc107`; segmentos base 0 [0, 7]; envelope [0.0, 39.24] s

## CtpWBT5SFOO

Cinco áudios e doisOCR lidos: brincadeiras pessoais, conversa sobre cidades e aniversário, sem método. Não deduzir ensinamento pelas imagens não inspecionadas.

Disposição: personal_multimedia_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `229668704997de39dc8aed5175214e140f68d6f85f908c80dc82f73bb68540bf`
- `bruto/instagram/asr/normalized/CtpWBT5SFOO__child_00.jsonl`; SHA-256 `e6cdf244533ca7fd0f62e67a7c509ef7465851ce0c5a2d464dfa1cf77d9ce9b0`; segmentos base 0 [0, 8]; envelope [0.0, 45.1] s
- `bruto/instagram/asr/normalized/CtpWBT5SFOO__child_01.jsonl`; SHA-256 `d98bf6299fd3bdff48240945feb30976e0d731394e3f6bd676dc7b474970b81a`; segmentos base 0 [0, 2]; envelope [0.0, 7.4] s
- `bruto/instagram/asr/normalized/CtpWBT5SFOO__child_04.jsonl`; SHA-256 `dd303928a8bbc3cedee3fc099767d599da4ce533ad93c873342a2e8b5cafe2a7`; segmentos base 0 [0, 1]; envelope [0.0, 6.1] s
- `bruto/instagram/asr/normalized/CtpWBT5SFOO__child_05.jsonl`; SHA-256 `3bc192ac2adf9850964e2244db4d2cc4e9072017a13d3d4f2d543fed5c996870`; segmentos base 0 [0, 3]; envelope [0.0, 14.0] s
- `bruto/instagram/asr/normalized/CtpWBT5SFOO__child_06.jsonl`; SHA-256 `141ae0fd96e05cc4520edaef48960f719e448ce30d2661f5c02cfd5dae89aa50`; segmentos base 0 [0, 5]; envelope [0.0, 15.26] s
- `bruto/instagram/ocr/results/c9731b7df33e866cc7ce406263ecd43b04ba7862b22b95c41968d24b73262676.json`; SHA-256 `7b16988955548d271799be108d0153fcb092de579208019613e34e00aa9fe47b`; observações base 0 []; child 2; candidate b68445fb0fa09e86bee60cd9fbcca04cf0020bf49f0eec6d6b8cf58555b3decb
- `bruto/instagram/ocr/results/2779c89dcf8abd21edf7c7b614dbe97cc6a0da35f717af49bec44ee91ded0560.json`; SHA-256 `6d42ffda12c3152f1771a412285b1fd9dff05def471cec551fed955fd99dd26c`; observações base 0 []; child 3; candidate cdc67ed2bc6c91914c630398c528f7992034d9aaac4d736bd1de5316f7f53e06

## CsBze2PMoDk

Caption vazia e únicoOCR sem texto detectado. Nenhum áudio disponível. Sem evidência textual para produzir item, mas cobertura do disponível concluída.

Disposição: no_available_textual_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `bruto/instagram/ocr/results/20c84fb7217714acfdb227f4eddb7a6a93a9be631603538df51e4fe4d053e64a.json`; SHA-256 `70d0a344bbf8f8cc415e93be3f49401f685f4ae0f07a9f8d62e668dbcce192e4`; observações base 0 []; child None; candidate 1f32ee0e305ccd744a694134642979e1897d2a4ad95c063b1b9e0e77de9b8733

## CrsdnbQNo1R

Aforismo sobre continuar aprendendo e growth mindset, sem processo ou critério adicional; não transformar afirmação sobre todos os highperformers em fato.

Disposição: learning_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `b786b4d41e5b9b4e44b24b894192f5758e6064368de878eee0e3b1fd376ca1c2`
- `bruto/instagram/ocr/results/26722777d1ffa6ea9d5f10b0292bfa7be973adab28c1879fa157f8feef15df2e.json`; SHA-256 `bd715bcc2fd2447799906eaed4b17ac079cfe1a6fac7db63e0d3dcfe3b62ba9e`; observações base 0 [0, 8]; child None; candidate 338f2dcf475bcdfe00d29fc36b5a5cff77787db887745b67f53e66d8f3f0ff75

## CrkvUzZu2G-

Vendas como decisão e cadeia decisão/empoderamento/confiança/fechamento. Princípio de closure já em YT-0102; não acrescenta roteiro ou efeito testado.

Disposição: reiteration_decision_closure_aphorism. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `10f07c0aa5d6c872573ccde11ce8c10000ea77f25147dc6a6475a0b11b2d8a3a`
- `bruto/instagram/ocr/results/b463706e4633d1db399a3ef71f944dd0f9dcdc11bb188629c6af26f1944dd56e.json`; SHA-256 `673259ffc905d6c43d29fa99739f28f73b5d0dc74717e30613741658bc3691ca`; observações base 0 [0, 7]; child None; candidate 7d151d405af6919aa6e71bac7fd5778f19e0067607a7866c8c888d8547613a1a

## Crbwws1spyH

Metáfora de dinheiro como pontos infinitos para ajudar mais pessoas. Sem operação, orçamento ou critério de investimento; não apresentar como fato econômico.

Disposição: money_metaphor_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `8140818df80c91a9a774b930bbdec6f7d0f9096f3ee0e6130a827b95f82008b7`
- `bruto/instagram/ocr/results/45da7636cfdfb1cba47fe89b06a4afcd4b7701b174ad695045361db7099e3d40.json`; SHA-256 `8c766d3a65209b983e231163054b07d5b608d525513ccdc3c045ab9332a27258`; observações base 0 [0, 3]; child None; candidate 58ea694575e12f00747a97725402fc27a80a27a4716e7c2ce6dc7eab95c1dbfc

## CqxIhzdOjZv

Caption e dezOCR lidos. Título promete10livros, mas há somente nove resenhas detalhadas nos slides disponíveis; capa do décimo não permite reconstruir motivo. Complementa biblioteca, sem contar listas como novos métodos.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0052.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `7866ec6a27a6ce635db1fe0038cf4c3dad2157fd496db788088c285e8ad61bdc`
- `bruto/instagram/ocr/results/b61b0da04a314b0c8c41de9ed9cadc73cbe241ff1ed69cb1d6da04f7d6138319.json`; SHA-256 `663b6b12394c1a6691c1d18cd8ab7a1382889e76cfd9a91ed7e364427c8c6dd8`; observações base 0 [0, 64]; child 0; candidate 7c4d459763936579d09c6fc53e6ccd85ef4b883bc311d6ebc5a28cd51b47bb86
- `bruto/instagram/ocr/results/1c565ce6168af91f12bf61fe455818b8e853aef4cfc9d82c8723dac53dbc8433.json`; SHA-256 `b642c90f625e882691efb5ed785f6401fbab750ad0f988b6e50bbf544bb8f473`; observações base 0 [0, 16]; child 1; candidate c8b86028670a856b0c03130f2bbc0108b48f38201ac8f69df3103dd3f38cc431
- `bruto/instagram/ocr/results/8f39a2e0944356c366f84951c714ccaf2b478bd23cb7aa3cd8231c6e32d99a87.json`; SHA-256 `ee41d3ada5ff03528dc8f759e1ad5454a84c66b6e3ae39eae92de24bd77c8c80`; observações base 0 [0, 14]; child 2; candidate 052fd6cdab20575da32a9da123b783b337757a83c0fccba6ebb6df841ee432c4
- `bruto/instagram/ocr/results/2e5d4305b8ef13bd4921b28f2308d70f492d6cb2c08421e38156dd77aae91fb9.json`; SHA-256 `e53fdcc6c951c0fecbbff12d28e8dc8055269b50f95d35f897d4db7390766ca9`; observações base 0 [0, 15]; child 3; candidate 0181610488742d7553c43e81267e106a89eb4dea76800674bb8d67849e18faf2
- `bruto/instagram/ocr/results/95c95cd0bb0d22db9f8163144ff37520499f3dad777dc7e868c4cd1f4cae0df7.json`; SHA-256 `518452f00e4b180f5e972eef1a794dffabf48fcaafee23043f53c2382c552734`; observações base 0 [0, 14]; child 4; candidate c0fd7cff85c513dce005ba423cdaa56ba6d0003cd62e0b98680d6b4a843701de
- `bruto/instagram/ocr/results/fd9af41cbfd2c89154262ed37065e641a0280a7da5af1a5f5a0eb232e6f3bcc1.json`; SHA-256 `ba956f8a186d25eb5263ce8548d41f7f50d22a44abd48b78e09b628213bd6c68`; observações base 0 [0, 15]; child 5; candidate b030527fdac6f450f78a602fdca583d8a821ddfe10293932588ac2316cc2fba8
- `bruto/instagram/ocr/results/6d2c543f5bf0b24a93552f7c4b002aa01483ba26e988f35b2f0fb5cf1fa4a54e.json`; SHA-256 `a05a4f3a5c824ed358801ed5a95b837948d8f5ca7be3c396c260f34a964b6ce8`; observações base 0 [0, 14]; child 6; candidate 0afda34460df23ee1980c83a2b863f2fe1760ff51017281947c811cdcf58aa86
- `bruto/instagram/ocr/results/b4424d251fcba84ac022c6c1a62c6d4e48ff1898b8858fdf2858f0452c103c4b.json`; SHA-256 `373ce6bd9e3aca607988531d3e902338d491da232eaa323c22046c773ba0f9ca`; observações base 0 [0, 14]; child 7; candidate d3e2abcc83a68409b96d8ec709128d36f48d12abb9577bfb2f0d6acaad3c191f
- `bruto/instagram/ocr/results/9e659735b7fb28532b3d78a26f75806eab768ef8d097ca44d1670a4166dc017e.json`; SHA-256 `d70284f5f5f6812d010fea8e81e39d7aba6d300ae26478fcf74cebd89f84651c`; observações base 0 [0, 14]; child 8; candidate dc913fa1ae5294063883bee7f188c0887fcb5df7b5a2cd85bb1c6088205bd86e
- `bruto/instagram/ocr/results/d0af4049d2dbfb001efef3e53b961f9604ea6d628788c36d7a7e9cdd9b46a751.json`; SHA-256 `739ed81d9e7ab99b71db9862f0f604554d40d3cdd78a16d606ed284e698d41df`; observações base 0 [0, 12]; child 9; candidate 94b97626e16b1d029243c666e6d7068d763d533af816782048d6625d199ab3db

## CqXtGLcAqSt

Aforismo sobre caos e estrutura, sem ação ou critério adicional aos modelos de priorização já cobertos.

Disposição: aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `86722838fa368d087d70dac7a03dd9c6c07a0dbc1afd4bb7552d599fa1b9ecc0`
- `bruto/instagram/ocr/results/0df55e49c42827ece09ac15010fb1681bb7b1c104411600f7a8ee4a1ed35163c.json`; SHA-256 `8e176716e98bca3e98e6975362dd1afeb907889ed914bfec4934fd5c27513267`; observações base 0 [0, 3]; child None; candidate 1648de7191c19f98e5faa0ab1066c674749d4a3730a03bc2ffb5a9983c00c40a

## CqSjcKLMtav

Frase sobre reduzir foco para ampliar capacidade; sem procedimento distinto de foco já catalogado.

Disposição: aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `cecd62eedf6cef4e9f77e66797ccccdc62227790bde61aae82c97ce2142c6d93`
- `bruto/instagram/ocr/results/7e814965601e9daed9a67c766a60cd72a2ad3d015ce9805dab79cf21deca8d56.json`; SHA-256 `23f5e4b3f64ebb6b94d9a84bd0b4200ca1742f8ff545e009741abf96db64e04e`; observações base 0 [0, 3]; child None; candidate be4c6eca6895f1a9d1cd5cc8c5639f6f8a5c7e394f7e61a44b0d2a6ca9e6fceb

## CqLG0urMHZT

Frase de tentar muitas coisas, já reaparece nos seis aforismos de C6HRMSWNfTh. Não apresenta protocolo de experimento.

Disposição: repeated_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a9bca48a185634038f75b29abae907d9a52c57e84bcb9811858362a46a6b146a`
- `bruto/instagram/ocr/results/f2ce24d0e3e39d73f9011b88e1f1de831260522b204c69ba88ef33a3545c1b62.json`; SHA-256 `2cc695df8dbeaef29df2156e29ff73a2e3eec804fab9500a41eda0b516777a6c`; observações base 0 [0, 5]; child None; candidate ec04b79ef0e2d934a9be74b32c5ac8b5e68435126d483cc28035eaaf73233625

## CqLGm2zMPmL

História de recreação e cinco áudios de pouquíssima informação. Nenhuma técnica esportiva ou rotina ensinada, não reconstruir de imagens.

Disposição: personal_sport_multimedia_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a1efe7a86caf29e73e4cbf41e06dc1d6bd88a0fee1fa2bb5e58f1406381766ce`
- `bruto/instagram/asr/normalized/CqLGm2zMPmL__child_00.jsonl`; SHA-256 `f9d62f0ce5731ee119afc5dfc265e1ce96c4859afa310329d96b9944db4c0e8b`; segmentos base 0 [0, 0]; envelope [0.0, 16.42] s
- `bruto/instagram/asr/normalized/CqLGm2zMPmL__child_01.jsonl`; SHA-256 `0cce904d1b7af94cda3b0dcf4bee1bcf8de866e58b3899526b8964e09164e23f`; segmentos base 0 [0, 1]; envelope [0.0, 4.0] s
- `bruto/instagram/asr/normalized/CqLGm2zMPmL__child_02.jsonl`; SHA-256 `2c797364ff3859ac05db36191c08b31314d0ba51b7d98b630a58daa568e1b311`; segmentos base 0 [0, 1]; envelope [0.0, 32.0] s
- `bruto/instagram/asr/normalized/CqLGm2zMPmL__child_03.jsonl`; SHA-256 `98f25ad0e3fa487f9160f95dbc3c70a1056a597fb040f3cda5ef2ceb8fa5e3aa`; segmentos base 0 [0, 0]; envelope [0.0, 29.98] s
- `bruto/instagram/asr/normalized/CqLGm2zMPmL__child_04.jsonl`; SHA-256 `9e0efc7bbfff160f0a182e89cdf331acd6a7c8fea883b6e82abb090cf343fe50`; segmentos base 0 [0, 1]; envelope [0.0, 31.24] s

## Cp-URc_sH7m

Homenagem a pais e privilégios, dois áudios e seteOCR lidos. Motivação familiar já em YB-0044; história de terceiros e cardápio não fornecem método novo.

Disposição: family_story_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `c0facb600b8b5ea6ac2917dc2892ce0e7ae66bd7a0bc7dd1059451ef71439b1d`
- `bruto/instagram/asr/normalized/Cp-URc_sH7m__child_02.jsonl`; SHA-256 `623e7388dea2bfa0bd62cad4e3653cdd800860fd98af69fb2e16b1bd7cf5aefa`; segmentos base 0 [0, 2]; envelope [0.0, 9.78] s
- `bruto/instagram/asr/normalized/Cp-URc_sH7m__child_03.jsonl`; SHA-256 `6f126d5377348494d5ce87549e36990f21d22fe1aedf2dc1c6898ed7696b479a`; segmentos base 0 [0, 0]; envelope [0.0, 13.92] s
- `bruto/instagram/ocr/results/46406c3f6ba1b129d3e6b5dff3e773da404fc22f5a77a8170ac86cf5deaf4cc9.json`; SHA-256 `757017071d7a6f50c8966d95483b51f02d2116af427f72aee20719db561820e0`; observações base 0 []; child 0; candidate b501d97e2d042d45203a1feff87bb80f1602f694172e2d05047c4b71119191e6
- `bruto/instagram/ocr/results/20f30018829e3e575691813211f7784efb21abbd71979d6a62e01239486fc58a.json`; SHA-256 `c7be893d659c7552f22900ddca3938eef6646af9908cb197482c303398850376`; observações base 0 []; child 1; candidate ac7e562aec00e42f42ffcd1dc2b551bb4a9fae45c053828887d383d31bfb4d29
- `bruto/instagram/ocr/results/9bae555945441ee34c9a3257a4188634c599b4b2fab483672b13ed0f81bac0f0.json`; SHA-256 `3dcfe78444aa321da7378e809c183eeb44b6209b5f88e1bafc34691a73e91a03`; observações base 0 []; child 4; candidate 3b823355375ca9ffcae593e12c6cc6951f2819e3fd92b25004fb92d3aba5ff4e
- `bruto/instagram/ocr/results/fe41b8433e8cba0b0dee4d6fc67b9a523398f3fa2a95cc259f313ac0858ac5ed.json`; SHA-256 `3c17f216ae7db35eb6fbfccddfdaf353c38fea170315bb03efef57dfbfa3a0bc`; observações base 0 []; child 5; candidate 4d9dc4ab5f49a1289d74599f69a795b23d6e6485eca7c399401a9aec3c73e52f
- `bruto/instagram/ocr/results/eb3a64fa9c09239c498a969d65fa6096820125222de34440ec9c1775356d40ed.json`; SHA-256 `cf2ed859f1e14fcfcf26951105742a45de597b04b0cc703c6541cfdf33b7221b`; observações base 0 []; child 6; candidate b8e946e7c909be0f78c8bd73178c4ff87bc768f9e8681d10c1645f4ac0c31616
- `bruto/instagram/ocr/results/5157fd3b034786a9a2902bbd962b9756df6471c55b80c5a7f66056fc656964ad.json`; SHA-256 `311e6a2c8be96cbb19ab43cf89b29b3608c511961c9e01952d4f22050184a9a3`; observações base 0 [0, 20]; child 7; candidate 2d2d964f72a7241551fb042eef70e253a510f54349568e8e54405054a3abb7c3
- `bruto/instagram/ocr/results/3b2adef62d78dc1ffe0460bb2cfd0a02941da84d73d2f9b0adbb325a1e768012.json`; SHA-256 `34ddfec5ac631a6c6b2f973f6a953998d9246f1b338914f639d906e65ad5ba46`; observações base 0 []; child 8; candidate baa035898ae391d979a3d60cd71b9431533a9fe434f6f456de74c6cbd923a58b

## Cp23axhstRx

Plano de fase2UnorthodoxDigital com rebrand,equipe,testes,pass ecomunidade. DoisOCR sem texto. Anúncio não ensina passos técnicos nem comprova lançamento, demanda ou resultadosWeb3.

Disposição: business_plan_announcement_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `acb907e2b1d48cd9b95748442bfe59dffde9a269434702d20e4add201547f7df`
- `bruto/instagram/ocr/results/d11f31c6e3d63ab487c1181e4fae5f5aca0777dafdc52a468ed407ec216c092d.json`; SHA-256 `32e6a955f263055702596808ddf8aaa624c8b2e30d98a1aadefaae1b2f1e6251`; observações base 0 []; child 0; candidate a08237560a283397bf9ef595ed11ab62d29f0f9a53132d521d8eab67efd0116b
- `bruto/instagram/ocr/results/63b80303ab81ae752b1b035d000d298c33c53569c77c9871f8d019346808b92f.json`; SHA-256 `38608b9aa5e2a7268726e8b4c1dd0ceb9f4d108a26e11b11c6fd122f5e5af963`; observações base 0 []; child 1; candidate a22e4fa3ab46c2ce21cfffbd6c4b18ead61af5253b1a7108b890393d12f41ae3

## Cpzw51PDvNs

Versão2023 aceita trabalho 16h e reconhece risco de burnout, diferente da identidade de liberdade nas fontes posteriores. Registrar evolução de preferência sem propor esse regime como método.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0053.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a0eacb85fc2eedbb67b36d42beb7e9dc3f21e1c72442b66ccaebb80774cbb83b`
- `bruto/instagram/ocr/results/f0edcc2891f4116ff566148ed81a1e8c56c2548eeb4f4b089cefbada574cddfa.json`; SHA-256 `4ebc38146a4ad95769f19ec88b3718fc2926141aa570edc78bfc28d61c79bd5d`; observações base 0 [0, 10]; child None; candidate 66112be4c3c7efb3e5add9f04eb17c5dffc22926cd61cf9655a63e8a4e8ae0d4

## CpclqT5MCTZ

Aforismo sobre distração e foco, sem método novo além da proteção da atenção já catalogada.

Disposição: focus_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `c921399beaaf45aa3e27fab849c4bd51dbd453ea2db03699a4da7e1757a89713`
- `bruto/instagram/ocr/results/7401d7e87394e2f22e371b226f4fcaf580f2f50d8ed05ff96aa7de86ed5b3cae.json`; SHA-256 `5554d8aa27ae1111b840b8755e809491fc17315b4eae754beb960296b68850a5`; observações base 0 [0, 5]; child None; candidate d930d09b8e716804787cf3d657205cecdc6ed1604780017618b8184964747163

## CpNWqyoJ72K

Caption buyrumour/sellnews eOCR chama comprar e vender ao aparecer na notícia de pior conselho. Texto é insuficiente ou ambíguo para regra operacional de investimento; nenhum Q&A financeiro inventado.

Disposição: ambiguous_investment_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `cd22b3ec0066e20045f5b44af7ca8bb81b4d82b5f569f9a8f28b971e3d60f2f8`
- `bruto/instagram/ocr/results/a0b6ddf6db006b9aaa9258e0a7e571a2da9036fbb5f03ab3ccf4eb7c8d540122.json`; SHA-256 `043c926b0077dd32604fd1d5e8fb9c4221e8f8ea8607b98f6c3e1201cbd9bc90`; observações base 0 [0, 4]; child None; candidate 72ff1347bea17b08ba353d0d188d14e6905be09a06b3946c59848cb704c3cf38

## CpGN1_0tT-w

Anúncio de entrevista de artista e ASR apenasThankyou. Sem conteúdo da entrevista ou técnica artística disponível, nenhum método.

Disposição: interview_announcement_low_information. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `5578446ee9111241ecee0555abca5ad787b9b08a98039c76e94254001473f4f4`
- `bruto/instagram/asr/normalized/CpGN1_0tT-w.jsonl`; SHA-256 `52a77ec9eba5c70a87784a0f7c233e1b2d147640d03d33d6a7f1337462adf544`; segmentos base 0 [0, 0]; envelope [0.0, 2.0] s

## Cow0HsItO69

Cadeia intenção/metas/planos/progresso como aforismo, sem ação nova. Já coberta pela arquitetura visão-planejamento-ação.

Disposição: intention_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `255da688a0567d28184246ec509b1be42a8cb9448ed334536d5eb6aae5ae41ee`
- `bruto/instagram/ocr/results/4f9d6628cb54e0f173d50553a31d5d8e68997fd1d2011706f28e8a5c35177833.json`; SHA-256 `45a0f6dff777cb8c4fd78003456cae23c00170d5d5536c4cbd537eebbb44e22a`; observações base 0 [0, 3]; child None; candidate c6541f935121d4ab6b60d54495107d4f1193e21937d792673bd3c0b5a18b1bc1

## CouW4AWM3uu

Caption vazia eOCR sem texto detectado. Nenhum áudio; cobertura do texto disponível concluída, sem evidência para Q&A.

Disposição: no_available_textual_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `bruto/instagram/ocr/results/29e10cc8d47081b8e67f9dda046655665b7734a5d7810ac9998c3c08adb82fb7.json`; SHA-256 `5f2ba4e262aacdcd2d6b07d0c483dd346eb7a329cb1400dda5bed7052abd3176`; observações base 0 []; child None; candidate 65209e5a8b5137becc38c3676d508eea455952362e77e6fbfbf11ca01ef6ea21

## CopFv7-uUzS

Fórmula retórica habilidade=volume vezes tempo, sem medição, feedback ou protocolo. Reitera prática continuada, não garantia de domínio.

Disposição: practice_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `c36a664db8cc52f29866034f4eaf4c1b67042228579cf1d3301e8c13c18288f2`
- `bruto/instagram/ocr/results/ce54a62ec6197022264bdb782685b0109658d57e1427097cdfe0b216c245b113.json`; SHA-256 `82b67f16b00c4d6e7543ed62a971a75a44be9a31435d9b2d814850e9b723f8ed`; observações base 0 [0, 8]; child None; candidate 8846a1e2aa1c484942d97dec9cffcf19c5aa6afae2ef9fcbdca1b0b7ea9e11e0

## Cohy3FosCM8

Caption de encontro pessoal e áudio sem transcrição por erro. Sem método; não inferir identidade, teor ou ensinamentos do encontro.

Disposição: personal_meeting_audio_unavailable. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a7c3a75549ce78a1e28093cd1846a98a5a2d2f7a2c61f22222a4a5ec0e7bc30b`
- `bruto/instagram/asr/manifest.jsonl`; SHA-256 `3c95684efaad0039d4876ae90d760a5560a0079cb1c8d7d6b49ec15eb543080f`; segmentos base 0 []; envelope None s

## CoeykNjs4LH

Princípios de histórias, ações e integridade; sem procedimento novo ou exemplos. Aforismo repetido emC6HRMSWNfTh, não nova técnica.

Disposição: integrity_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `208d6b0ad98e92c9bdb82f30cb558bab1e153babe0b5b9546f9267d2e33b5124`
- `bruto/instagram/ocr/results/c1928bd060be54334c989796a94d45d19bc52690a26790d82f9cf58395a7ebf1.json`; SHA-256 `75a61a32c34ee0b26731ffa7f84222864b718aa0eec90122c3306a433d67f3ed`; observações base 0 [0, 5]; child None; candidate be5d117fa0a2094d175b9dcbbaa73914022a624e3fb6727240d6e44c78f7b4fd

## CoZpGfbOD6n

Aforismo sobre preocupação com julgamento por idade. Sem método ou evidência psicológica, não tratado como padrão de envelhecimento.

Disposição: self_expression_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `f8cd3998c99b2d1130d399140849e65bade97b9f3bfe4cca94873b29989dc43c`
- `bruto/instagram/ocr/results/6ace2af36a913751804fa0853a724d7a5872fb23ae8a2ee4e59bc9ce5970caae.json`; SHA-256 `89278dc5f6bb5fec5f3056e2e1af9c11b3ef5c546efbf180c148905b665090cf`; observações base 0 [0, 7]; child None; candidate af79a3117253ce93ab3b55f39d820ee5d939b7d2afc9024f22083dcb68e46d3a

## CoQOHsOMOcg

Caption vazia eOCR sem texto. Nenhum áudio disponível; não há método textual recuperável, cobertura concluída.

Disposição: no_available_textual_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `bruto/instagram/ocr/results/efe9a9924245ee0625a6cb22b9c346f48b2468df73585344fc8f89a64b46f6ab.json`; SHA-256 `d623477d5c69ad589c74ed1a183265c0fc3a3faaf92e7c856a8a55c57f9e97b0`; observações base 0 []; child None; candidate db9b2c4e43db098b97e0cd1853d3d8aa8c9fc4d751f8a63c4a533627b9cce534

## CoH53wQstNh

Caption pessoal e seisOCR sem texto; sem método de evento ou viagem e sem conteúdo científico sobreCOVID.

Disposição: personal_event_caption_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `5458d1b942da20312a141bc23b9078eb1fa6a8496963771f96ebb2b0a7565b61`
- `bruto/instagram/ocr/results/16f6423c3868ebad18b987ac025c33a33787116fa4a2142f7e3b36bfaad75cd1.json`; SHA-256 `0ac97dc3c48b08c8ab9c3f9963a56f941644764ba8884b4942a5c41064712cdd`; observações base 0 []; child 0; candidate c1bca4d07ed11d9447a8af030cd9a1b015e4bf8494000d910490bfb743232158
- `bruto/instagram/ocr/results/72a22ed07071596c222e5759324efea0670d2803ee4a1fd72a756766beefcd72.json`; SHA-256 `c8692c2158d9eedb333c35708f493868c977da41e64a081c8683005d98b4e863`; observações base 0 []; child 1; candidate 78ced6428537a63ae0d3e9c9c80c99a5e3351a0e1694fdcf1d8e71327bbd2d8d
- `bruto/instagram/ocr/results/7c4f8b8cb25b32db76831278c953e6153de627b6699ed8bdaa2225c577f89e5a.json`; SHA-256 `52d59c5ea6eea24dc9d0665285cc16a411132e43939788818f1e6640f54366f6`; observações base 0 []; child 2; candidate 32f8e9caf927d01c8d9d2f8f43f36edaa9d09915bf27dd3ed27c1df67f8e215a
- `bruto/instagram/ocr/results/9862f89782558af3321ae0947d44b96a0d1a6668e4db34176afa7503945eebb9.json`; SHA-256 `04e43263e381900c4462bf99fcc0548fac417a3c498bc8ee2015ee670d2c4234`; observações base 0 []; child 3; candidate 50a672f93bfc2fed5deba31bdc110f85cb33b4c469c353385ff7ca9dd3f05078
- `bruto/instagram/ocr/results/1dbedfff7ddf14b2f151b922e0eb0ba78388829d00b568d89b1a631ca8f2a600.json`; SHA-256 `a95732746dae838047bd0172c0e6a613f16016f8a226bbda832f76e3cc45df39`; observações base 0 []; child 4; candidate 0c49eb81e342970deff031cf4148e995c5a67759575afa940e80726e2436603e
- `bruto/instagram/ocr/results/f9fb46f2f6c09d308f43e70a898484fd3f68ed7edf7ae25d87edc58554cb4266.json`; SHA-256 `7ff7408968280072b373ebe7e4b7d334f98bff4c7d3cc39ae3fddbfa97b6ad8c`; observações base 0 []; child 5; candidate 656e2471847301cd304cba58fbf90f6c396ad8e33e6a295fa6d14352502dfdc3

## CoCrqFAONqw

Caption e dezOCR sobre identidade lidos. Referência aEricPartaker viaSahilBloom e versão antiga de horários dos alarmes complementam YB-0008; não atribuir invenção aoTom nem validar condicionamento psicológico.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0054.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a1585578c130a6149b585c347a74c43f356be5d63d712ccc185a17afea1daeaf`
- `bruto/instagram/ocr/results/85b0e3cc0c55dddcfdc095595ddad051c9f7c0be64433799bb41327142536533.json`; SHA-256 `e892dad8f791f34e373a1ff4edd03d02dc1f6a3e449e36d716fb5bfec6d276b5`; observações base 0 [0, 5]; child 0; candidate 533a2cb0450dbaea4d7781c028d82e16c57bd612dce43d614846c1e895aaef25
- `bruto/instagram/ocr/results/88a58d4b49f76b9e014097a87b0e768d6ae6e25c3a51252276bd1a317db72fde.json`; SHA-256 `154baec54e255c7f9ef3844adc13ae1f2961637097c6c1307e9eda2d87f6bd5a`; observações base 0 [0, 6]; child 1; candidate c2015675bfcff9768aeb744703d6cdb45a9f26cbc4cf3e163cf848cbd393e4b8
- `bruto/instagram/ocr/results/97a2afaffcfe5cb0b13bf07f42a75c0033e4ad900466dcb1f5d9b70abebc3ce1.json`; SHA-256 `e97633e1ee3463f191e93ab80d73cd5c244d82172064c3b319a9e546bde59d26`; observações base 0 [0, 8]; child 2; candidate e89d384cfe7e7bf0e09b4978d393a0c4f9607c985cdd57fc7a6b9969db4beeed
- `bruto/instagram/ocr/results/fc2cf270a381165a470de41b39aece4e876a9ab317aa28f93d3e300697fb0be9.json`; SHA-256 `4b806c6e71fc17b87b622d18cb89631af3f88d02b369051ba87d108ea31ab941`; observações base 0 [0, 7]; child 3; candidate 140ae41d16eeaffcc1bd78d47fb37af924a2f08716079a9211a4a100e4a780e3
- `bruto/instagram/ocr/results/52ad855bc91df494a3cc10a9c87cfe54e1a2bcbf4ac894bef8f4a42a4d0b388a.json`; SHA-256 `482efe1cbc69727fafe0e19e07bcf9d2bfa398587e2d2407c73da3da42fe8347`; observações base 0 [0, 10]; child 4; candidate 169a359315cc3cf4ff3a18f8209cbaf547f622c7fcb244d3d7fdbc8f344d664e
- `bruto/instagram/ocr/results/23d417e0082cbd4356f68506ce07d034317efc170812b752853f7518ea21226f.json`; SHA-256 `a24bb1bc0640edaa1eb2e52031b39be3320aa859fc5c21b73e883f849a8c6f0d`; observações base 0 [0, 9]; child 5; candidate f4744c8a96905064bbe7628c45a1e23f94400c347a19ea0e26ef5efec83a4972
- `bruto/instagram/ocr/results/2360441572990a64de3074fea60d3a046fccb9b54cb7eb8a8144ec2d44a15d9e.json`; SHA-256 `d9ffbcb8ce5372308952b650097977c054e9def42858c27c76e5a1f018fdd3f3`; observações base 0 [0, 15]; child 6; candidate b0d980bb8e98d425c74ef59fe2853cc79e572ae7939d347523dd8d5f93bd0cc0
- `bruto/instagram/ocr/results/2a90f7244e4356ecfeea3c10efadda49877af0740d3fcbba6558e2cf225276b7.json`; SHA-256 `905f826f9e7703929d885e5026b1fedc7e8a79cc6e615dcb874f2a591ca959bd`; observações base 0 [0, 10]; child 7; candidate c714df72b668c233d13a51505173699f337b54dae47bceda59465855f1ce73ab
- `bruto/instagram/ocr/results/b6021508277da0cee7c79361c20da15d2f78e18302da93edcb56cf06aec06655.json`; SHA-256 `111da341d73983afdb3ac6e048072907e98398ba59d2b255139cfc2d8ab34914`; observações base 0 [0, 7]; child 8; candidate 7b3e9a3871875bf3f10f29b72683890a1bea324967de84acc100b4f0a572c1df
- `bruto/instagram/ocr/results/cb3b3154a6f9b0c661213d8d841a90c108f695a8a4afbcb0761b506686e282c1.json`; SHA-256 `a649c66900c9b4143c528e2da08def36332b3b53e19ef97dd9218002fce4e5e5`; observações base 0 [0, 16]; child 9; candidate 24c5d8197798833cedc8088e2adfc10dd5d4a02eec16d926f366185c075d891a

## Cn9h7vtMmnM

Aforismo oportunidades acima de obstáculos, sem critério ou procedimento adicional.

Disposição: opportunity_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `a213c884a86eb6612c1a79997d8fc4b9c5bbc4d7102eee0f19f0e91ac041da39`
- `bruto/instagram/ocr/results/1e0b5896ae081f18da078ea50b10903e04d0f41500be50edcd6c91fa960d6ce0.json`; SHA-256 `8e682f3f87f9c85ca25fb632bc35152b07803d3e8a9b70796d418e2f27d8b6c0`; observações base 0 [0, 3]; child None; candidate 6618a77cec88e2440234105078a11ef8b7a59ce7fdf1f9e594c615744fc6c4e8

## Cn6rEySsIeW

LançamentoTEAM247 e dezOCR de marcas/cenário, com parte baixa confiança. Sem método de lançamento ou treino descrito, não inferir das imagens.

Disposição: brand_event_photos_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `c6ec21e9beb53b05e56496ec47393e8d63f78944649ac3a7afdfa469005552c3`
- `bruto/instagram/ocr/results/0d1cfcfba89e9e530e08ff018b6a6f69b95b8c8d511668b3ce4c2b9ef0929d2c.json`; SHA-256 `4042033763e5ce035746c3bb29c35f51b6da1763a8fe07a6894bd2e3d465a517`; observações base 0 [0, 1]; child 0; candidate 1527348e0ca12a80b73a01a4ac0716f3d9c20142021b9d87582a3bc84cfa0067
- `bruto/instagram/ocr/results/7a7368dd2c799e0bdc573a8fecbdec16ccd217f05c36b3497075e1bb5f26cd64.json`; SHA-256 `eab0e1bb8d8e1e639cd4fe82b2b76c042b7627b4c2651899a4ab4b86c7b63999`; observações base 0 []; child 1; candidate 437543e750976a69ae7f82ff60f8218b55315871c823cc7a02742caad0c7ed13
- `bruto/instagram/ocr/results/b7be95e7167b3a59fc95df8a68c92469967685eecc70788b98ed0eccb9f992b0.json`; SHA-256 `6e7f387342c108f2f50c076ffb75c1635e7170f081f3b800a79a6dc971234ab1`; observações base 0 []; child 2; candidate bae237418fc82399716bf22ea0186993c16ca2c9e83c5cdf6f13ab6905ba2ce6
- `bruto/instagram/ocr/results/ce20276c31e79378ff91e4f15fb70562b002c51cfba9ce64eaf743312b00f2a1.json`; SHA-256 `0f20c5bcfe54de963d878caf7f43ea56202aa296269c1ae5ec924cb114d406fb`; observações base 0 [0, 5]; child 3; candidate 938424ad9c55431279d6140fb404b46d9f828b7117fa9f6d9fbddc771e945b09
- `bruto/instagram/ocr/results/d8a19d8be52bebb8dbf0bc07b729c100d1d87d47c2e147b38178e391b0ee5a1b.json`; SHA-256 `4e5dba9dc0886e0f5dc46fb09eeb9b218005ac85013b5a015965eb28246ee5c5`; observações base 0 [0, 0]; child 4; candidate b7a8c5297e990e70283d69ca9a46073e0e34b9d27366eedaa57324158e387b82
- `bruto/instagram/ocr/results/b9936b8776169589d9851662f218318a635d0940015d343aade14fefeedb7407.json`; SHA-256 `224f1cda14492e8fcf29fe5fc6473590ff2ce9713f43f314506816d0b89f70d0`; observações base 0 [0, 0]; child 5; candidate 14a374c5d75c2eb1f3f24215563b8c5920a4af0702061aa4080b58842f9f0599
- `bruto/instagram/ocr/results/af372b87e98ef86ca15ee00366c0d5c40cb07c6e268d1c69aa11cb03427cce8c.json`; SHA-256 `f0780051e936510d9f3038186b5cc0a7b51d2fcbcc56d951827f7ca77eaaf5c3`; observações base 0 [0, 7]; child 6; candidate 524c19e767bbdd73c2a0260b1cc489b8998ce4e6e012d572b5d4d0a6316c1190
- `bruto/instagram/ocr/results/4678e8ad12ce17ced1b28f07bf7ffa2a63509bbdae73b644a68630ce6c64b1a9.json`; SHA-256 `d092f644c0c926163464fbed64bf7cb6d4ef2c4ac639602091f0d5a54df41dbd`; observações base 0 [0, 7]; child 7; candidate 897d8ce5ba0e8c29036fcc08a7be380d46748d24aad9becbf9f169e4e78d2c9a
- `bruto/instagram/ocr/results/01f6df0f1a1891d967b6f73532a5d6d432b906f954ce1590857f08d6e9e82f00.json`; SHA-256 `b785384231b138b7dd05635714f40e0ec936839d115903e22e14b93a2cf99c3b`; observações base 0 []; child 8; candidate 49d7cfd7ea114daa82177556e95c0c8ab89aba74458e8090b87b9d858305b0c9
- `bruto/instagram/ocr/results/7303014903a15020644b6d07cd0392dd7ca2a3237567f68cdfc393339d8ecd28.json`; SHA-256 `b09cecfe27609fd067601427d2885887d4f544d30b0a2899a0be38a3c0c40489`; observações base 0 [0, 3]; child 9; candidate 7c05d675298d22a1dac5cd2cb3308c89475b80b84fb74b2275075696a2313a2d

## Cn4YXe_tbb8

Aforismo de autonomia no próprio caminho, sem processo novo ou regra universal de responsabilidade.

Disposição: autonomy_aphorism_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `1065110da1f833960856032e6f5ad432595d8bf6409b105381fb9a29db9d9636`
- `bruto/instagram/ocr/results/54f0334bbcaf8267de41d70956691fa106c0109d6dc75197164515d2b88d5ec2.json`; SHA-256 `2d6a4a0c299cb3b613b0ffb69cec459592ed9e254480f325082677d155d577e6`; observações base 0 [0, 4]; child None; candidate b434b3a6edc88527dabb6eb8c4b6db63fb2ed2234e7d1c5d1ea6782a60f756d6

## CnnUeexMdC0

CaptionDance,WhyNot eOCR sem texto. Sem instrução de dança ou método de negócio disponível.

Disposição: personal_caption_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `7fdf2812507b0dac51252a66977183818c5b256466b6b1e70267cb353700e1b1`
- `bruto/instagram/ocr/results/9cd0b87ffecd7c0c460711938f4bb5b5d6a9d4898db8b3a26cb79b538c96d27a.json`; SHA-256 `c257fc53758d4af0aa79d93c72b40f763ef9dfe9fad3d80561e5e784e39be1a1`; observações base 0 []; child None; candidate 511d76ab571455aebcc44e0b7f630dc31ea2c205b159287b31769d60c7bd7c9c

## Cnma2TysvuV

Lawof100 atribuída na caption aNoahKagen. Cem repetições antes de avaliar já em YT-0085; acrescenta origem declarada e generalização, sem outroQ&A.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0055.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `bc184c15f42bccb57e81444c1360e73a2f6f1f5d636df620bc8906814e2cd3d9`
- `bruto/instagram/ocr/results/62019869c45f853366b84a9fc383338cfc911af4541699bac05bb47f4382ba76.json`; SHA-256 `f85ee71201f356f0bdb473ddc1c3bcb0954219bf6327885de9126b97fc7c8271`; observações base 0 [0, 8]; child None; candidate 4d3ebbbe3841e037be935d843a80c43585b0ad809229bea7ae5306e5423f32d4

## CnhQqoYOaNa

Um ano de foco e dizer não às distrações, mesmo aforismo deC6HRMSWNfTh. Sem plano de execução ou critério novo.

Disposição: repeated_focus_aphorism. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `d08c91409bdc73ce5557e4108e80bf9a3aa617990485a1dcd8ff5f551ce89f71`
- `bruto/instagram/ocr/results/d8be61450229347ec052faf11bf1b07b2104fe4293e22614b0f06bd8f7c0e293.json`; SHA-256 `94189c65bf917aa260ccd547e03a7a143ba723efd1ed167dd0277fc4d188ddff`; observações base 0 [0, 7]; child None; candidate 52ffac9ea7d7fbc35ef9e563cde6999ec5984429630da0cfb0c23511022ca44e

## CnBtya3Mn1j

Caption e oitoOCR lidos. Prompt de decisão com identidade e referência complementa YT-0095; percentuais99 e afirmações sobre comida ou fadiga não adotados como ciência.

Disposição: qna_and_or_enrichment. Q&As: . Enriquecimentos: IGAE-0056.

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `ff5e0895a908d12823d05146eeab7cfd9b141bb1e97dd4fe59980196a9a6af43`
- `bruto/instagram/ocr/results/c0badc10a17df2dcd4177dc3bc9db07b6fdb688deea203ad7830e64844464ccb.json`; SHA-256 `fe7b91814903b48e28a9e9027d3db0fde75ab135d3e3c0c89de77986aea0b6f9`; observações base 0 [0, 6]; child 0; candidate 8032bd0b5aea1d3abd25ac9cb605f25a6c0242398ebc778226813de4304ce8f8
- `bruto/instagram/ocr/results/2ad53538e459382cf4168264a896150a253d1992ba4a22a160f7c007db817771.json`; SHA-256 `7bd8ded4e87dad20cbcffed448f2ccc74e5d1e03fff737d625e2d97c83dd0394`; observações base 0 [0, 8]; child 1; candidate 64cc8616f0120aeb4624765b76814b9d1494efaf36e527c851d868ffca359980
- `bruto/instagram/ocr/results/88668eba0a3d4beb9789d9e4f4b880e873356e682769a58f7105fcb420edf86c.json`; SHA-256 `f86e77b164fd19f302e3aae7e95f602a052c15c003155884b666af707bfeae0d`; observações base 0 [0, 8]; child 2; candidate 4f91dc39468206ba75efc0d072b798b6cb384aa000b6facfb9c907c6951d83c0
- `bruto/instagram/ocr/results/48ad20fb414ec4627cf87e42b6de11709fde69d33bf0058e6e0a4717a8b7c22a.json`; SHA-256 `40246c361f5c500a8805591f4e13816ea118c6917f4aeb653431abc927940757`; observações base 0 [0, 9]; child 3; candidate 3232941e795d04424e6dd96a2251595e10eab6ed4d15fe2c3ed8f3c594b38b26
- `bruto/instagram/ocr/results/f95c51b9dbe76bf0ae5a1cdce2bb87652f83deb48a7e24a1dbf57280147c6472.json`; SHA-256 `2f030aa7794861dfbc8e17e65e78f30b17d9fc9d3f2062be00ef6b74504bb603`; observações base 0 [0, 11]; child 4; candidate e6d40d194d9ef2c6b5d3a2d585e9149621f68761b9aafb44d5d4a7592b374c34
- `bruto/instagram/ocr/results/fa565f0528e7d53eff420a810f91cf2965cd9fd34ef9482e6641f1a29c5b0a5a.json`; SHA-256 `4eee5cf0a909e0e20fc5972f119bc3654e4b17316ca433683a7cf698d07f6269`; observações base 0 [0, 10]; child 5; candidate 7a1fbb7b5db0b40f97e80fed681e894dfe1a6bacaaa8e48c3a240005063d57bd
- `bruto/instagram/ocr/results/bd5193f4be2dc16f16ceabc1a6cb51d0a14022d1e2aae41032187e91e1fd4720.json`; SHA-256 `da59f5e66a69cd2efee44b8fda9e76595409cfc70cb3b1a53edffaf9ce04bb1c`; observações base 0 [0, 6]; child 6; candidate 4a25e8e071c875d4b059414c822f1b3ceb4015349141bf23e1cbb6f743217eba
- `bruto/instagram/ocr/results/142bbed7ab03c38ff49737f593ff22acfc27a77a9ba1d18dbbe1df660d357375.json`; SHA-256 `aeec9b7905f7bfbc1e9f25b28386e3491e8f0641a194fd702482ba1f53a07628`; observações base 0 [0, 16]; child 7; candidate 7b0a8c13939398f197fbc5101f432efa22bbf5619e87837d24f360f2e071a709

## Cm6rYOGMkLH

Caption e dezOCR lidos. Selecionado apenas planejamento não clínico: fim e próxima etapa de um projeto, apoio e diversão. Alegações sobre jejum, eletrólitos, hidratação,90/10,musculação e taxa 90% de recaída não foram validadas ou convertidas em conselhos.

Disposição: qna_and_or_enrichment. Q&As: IGA-0020. Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3c0e7e8547ecab9de37876f7042b7762a3ffb02385ebf0f694a2c415a766919f`
- `bruto/instagram/ocr/results/70c986ded890d22c42fe1b0ce17bd5256f6cfd35762b752845543cf7a0dc89e1.json`; SHA-256 `3891da592ea725ffd4fe825d15f138ad42beb667e35659f0a0043dc333aa1dcf`; observações base 0 [0, 9]; child 0; candidate ee49d226e95f25a98a021e3c40d7d496a7dcb99a71b049969b823a2efc9705e4
- `bruto/instagram/ocr/results/c9206ba0ff68f4ee0c64cfef5bca503c8c87cbfaa7f68db89383da3a45fdc4af.json`; SHA-256 `c99f94bd231b578eac58a6b6919b30545ba2ac771432356385600231cf42897e`; observações base 0 [0, 9]; child 1; candidate 47d4c958c0f8b8315ccb7c17a59105ca31ca41eca2a0d3d7ed65de33916ae22b
- `bruto/instagram/ocr/results/da1a02c8848ce4165bd74e49326475e99fab9d2bfe0d148dadd70a2c1e775732.json`; SHA-256 `e20f6e1baca048cef43176d3846a9213e95902c1a72841e3de10dcc7f16e7ce6`; observações base 0 [0, 11]; child 2; candidate d8014cd814c8321bb77f7410e5ec36229864750588b5b749bbbf561591d6db5d
- `bruto/instagram/ocr/results/db2aa2f6ef59e61eeb401f6445b1b00e601a674294b0e4b216b1a04aa947ec64.json`; SHA-256 `931faa9e4522d08e58abf5756c5d5a55f3f58c6ecbed0c3e8f032a368beee284`; observações base 0 [0, 12]; child 3; candidate 912107f14d278d5cf006b0144147e2b992cac4534c583d0fa2fc102baf0a6233
- `bruto/instagram/ocr/results/985cc34fe326ce586e14235ea06751d7652042ae5462f984bad063c612019e1c.json`; SHA-256 `5029fa2f052c52c56b177a494e55d8b541787241fa27b17f2c8621a9ae8e225f`; observações base 0 [0, 11]; child 4; candidate 213e8c983218b5b8fc05818c1ec4dc42750a23991dba68652dff5ad566d8d435
- `bruto/instagram/ocr/results/2afbd9a45420f4a71245b16be3e4abad1bc8333d9ab91ab26a6ba02281c0e4f3.json`; SHA-256 `e8faeb8c3462686661b58c6044ed4c78aad5067be39ebcd06984e351009dca5b`; observações base 0 [0, 10]; child 5; candidate 579d8965d607b0b1b0843c5b2513aa6356cdf187c6929adc49c0f6d3ff1bf4a9
- `bruto/instagram/ocr/results/797bc93b6e2506c04074a4bcc04eb3d85881ddb80f8d034ab665aa74270e5d32.json`; SHA-256 `0edfe3337e70cbba3d5c6d8dab5ec18bad744df04e83786a89763387fb496d5e`; observações base 0 [0, 10]; child 6; candidate 882041c9bf9dcc457b77ec477664c6d3339e8f2cdfd1482cc126b8bcbaf3f19e
- `bruto/instagram/ocr/results/3296d1a0b8efbefc6ac2654fc448c763991378651710e90fba4e5570a8ea64e1.json`; SHA-256 `d1f246aeb412c1df55b65504e662f5affabb15e880135874f5af32cc56e86fb4`; observações base 0 [0, 11]; child 7; candidate e44d789ec6eb73ba7020402c91b9701e92f73342217a5bd00e2ebd1fcdf6d54e
- `bruto/instagram/ocr/results/8d07374a914a2216c7e387f3dd4f17ace6ae83c8d6ea97606525fbcfe5c3de8a.json`; SHA-256 `02a2066aa05275ea4b449dfdf9018af0f8f13b2e0d28d74edcc8f9b46d423e52`; observações base 0 [0, 10]; child 8; candidate 569ebb1883626969b21df687f45bd120a699b0273411cae42b7ce4a120a12e6a
- `bruto/instagram/ocr/results/607d6c099cd7755a71a1c0447ab287be72bdbada7e85a54fc511d6c127d46d0d.json`; SHA-256 `e337d9f03eb8ce596c5363b3b057d52d4596b9df4e32d638ffe19682e74caa30`; observações base 0 [0, 9]; child 9; candidate 9f4f0b7c64fdef8f6cb48ac81820f0ba4050cc27a3e588b29aca43ebf5232f14

## Cm4S-eDsfu8

Caption22 e dezOCR em geral vazios, com marcas e texto de cenário. Nenhum método ou ensinamento sustentado pelo texto disponível.

Disposição: personal_year_photos_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `3d47ab6eef80c6b4dd7ea2abc70a6f239296215cef84983005145f98cd345ebc`
- `bruto/instagram/ocr/results/dacc352fc06b37eb921efc4cbcaf4c92c1089ab84de767cbcd2e2baa97a55ad1.json`; SHA-256 `86919541b0167c0d6fcd035c6b1177dfb82d66434d0eaef5b607af45dcc9dcd0`; observações base 0 []; child 0; candidate 0f2362b860f8492eef9ec45c64986d2edcc78cce2574e4417694b6bcb60ef482
- `bruto/instagram/ocr/results/d9b1e14a5a557255e67db5a8dbaee0d9580fd9f49474eabc70526bb63037922f.json`; SHA-256 `cf5f82abd0be5c65a5c4b28f6bfc5e9f111ecd3af4ee1f6374bfb58d56ad71d3`; observações base 0 []; child 1; candidate 80ea62bba876a18ffc066cc4e05fc40efb8cae82e23c6bd629612ee5b4f93145
- `bruto/instagram/ocr/results/af5a971a05dd802a796508b3a57e19fe4c3e8f5d1b1f71e35e8495ea7b8f566e.json`; SHA-256 `247f94a8f441adf3582a5be1ab3cd96767db01e1f46d344a13ac4135846d5ebd`; observações base 0 []; child 2; candidate 2cfdf211830aa7ce68ca336955226f563cd0ae38f6a08cee2e28a987d7233a06
- `bruto/instagram/ocr/results/e401af3d9f71b5632fc0272efd7809eeef91c64a231ca2d060c5896518c3040b.json`; SHA-256 `0f4ee892a406903e5b0f7b62884a65318ef4d72a06be9c541879feff6d7a48ab`; observações base 0 []; child 3; candidate 5a9ccd59e39d7747814fc71d1c54af113a51e5d1b0168cefeaf09a62e01fa77a
- `bruto/instagram/ocr/results/9a33becfdba830349f7950f42b0347c5ae696258deb1dbb703be2278369878f3.json`; SHA-256 `c12a7e70b46f64dc9f707df2e464406c456001632470e355dfb0eaff2e896354`; observações base 0 []; child 4; candidate 36bc48fbc8d5ee9ebd5222e94809b748c056d5f3b93465173b4ef499d7a9dfe8
- `bruto/instagram/ocr/results/536940e25a0be56400ec1e46cfad0822da40ca17324c6a42694d0a4e0ef7efce.json`; SHA-256 `0f207fd3a11b355a270fdd3302a810468c7ab4702228c65be7c6f3b6cc70dc9f`; observações base 0 []; child 5; candidate 24af7d8477d7fd5e231a405bb30127e0692e17b76ab9e9dbf5b10f4d347edc11
- `bruto/instagram/ocr/results/4b13d8980412ae2b44048887de5e53ecf02a8f6e95ac93bed70169e6e0cd3161.json`; SHA-256 `9650f058c5a3cfbac34a9238977a8624fb8c8d562139736048ca91182fc008fd`; observações base 0 [0, 2]; child 6; candidate 71efb0888af4fc1d7eb933bec31e656c3907ddf5c3e5a524310b9dbcbf0ea602
- `bruto/instagram/ocr/results/b1efc3cb65f2582f656cfdfa5d8ddbded7ec4c0d23b29c8a9e768279ba92a2e2.json`; SHA-256 `336cf177f0655d6a85859710557c93a773ce3ae419e6251c99fcd99385ed57c3`; observações base 0 [0, 6]; child 7; candidate 6c16a836ddfcbee847ca569229026385c7e6757c0eb7ed2812a6646588236c7d
- `bruto/instagram/ocr/results/5413e2025ed18e22420af4a7a865431f8db796b6491e4010d9eb5ac8589b8d37.json`; SHA-256 `ab88ffbe7d34d637f4710f049c0ce8c6c114ba20c0fb31a8a5bd8e42693ebe9f`; observações base 0 []; child 8; candidate 2f8c5adea74dcdb016ff0a90df267c09955c1c7f09f4ce39ba2f364fd44cebb4
- `bruto/instagram/ocr/results/a61f658e02c06591378d6c5398b2d9392b4255c85bdeb3f2358e688b091148f6.json`; SHA-256 `f1356308ee4f591908e923c673ff52572d5cea072744452c4305c91583d6c34d`; observações base 0 []; child 9; candidate db7319c1893b6d7f5cf67e289a4a348a99f3d2fd4d4637a764ff323d98462ef7

## CgK7ylwqkvB

Caption de montagem e hashtagsNFT; ASR reconhece letra de música. Música não atribuída como fala ou conhecimento deTom e não reproduzida emQ&A.

Disposição: music_montage_no_method. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `eb0b1013454dcf148859b280ca8d0e7b08b6b579dbc9acd1212931b90f8c14d9`
- `bruto/instagram/asr/normalized/CgK7ylwqkvB.jsonl`; SHA-256 `e70454f2f1998c62c21350fd4fc7ac48f426a45eef98eb18084bf450ea1a39df`; segmentos base 0 [0, 3]; envelope [0.0, 16.0] s

## DU5nPpQgEOf

Depoimento de terceiro sobreTom na caption e ASR, com trecho inicial que pergunta se deve abrir novo perfil num pivot. A resposta do teste não aparece no material disponível; não deduzir a partir do elogio. Separar falas e resultados de terceiros, não transformar sete dígitos em resultado verificado deScale20.

Disposição: guest_testimonial_missing_experiment_answer. Q&As: . Enriquecimentos: .

- `bruto/instagram/normalized/posts.jsonl`; SHA-256 `22568f54d242464fed408911cce95ad888406abdd8b3ceee1cd019f9cf9b5dcb`
- `bruto/instagram/asr/normalized/DU5nPpQgEOf.jsonl`; SHA-256 `8ff2a6428a341d74d7dc71c5844b842a1b8069f6fcd30059b882f99f1958f4e5`; segmentos base 0 [0, 18]; envelope [0.0, 84.66] s
