---
id: andre-cia-operacao
type: playbook
status: active
area: sistema
created: 2026-10-27
updated: 2026-10-27
sensitivity: internal
sources: []
confidence: high
review_after: null
---
# Operação da biblioteca

## Recuperação

```sh
python3 "~/.codex/skills/andre-cia/scripts/consultar.py" "oferta promessa prova VSL" --limite 8
python3 "~/.codex/skills/andre-cia/scripts/consultar.py" "depoimentos CTA" --camada brutos --limite 5
python3 "~/.codex/skills/andre-cia/scripts/consultar.py" "oferta promessa" --vault-todo --limite 8
```

As camadas são `q-a`, `brutos`, `tratados`, `pesquisas` e `todas`. A primeira consulta reconstrói o cache quando arquivos mudam. O cache indexa as notas, não contém pesos treinados. A consulta normal cobre todo o acervo de André Cia nesta pasta do Obsidian. `--vault-todo` amplia para outras notas Markdown de até 2 MB e informa conclusão ou varredura parcial por tempo limite. Resultados fora da biblioteca são marcados como contexto externo. Na coleta inicial, essa expansão terminou parcial; a biblioteca local foi consultada normalmente.

## Conferir a legenda na origem

Antes de usar Agent Reach, leia sua documentação instalada e a referência de vídeo. Na coleta inicial elas estavam em `~/.local/share/uv/tools/agent-reach/lib/python3.11/site-packages/agent_reach/skill/`. Se o caminho mudar, localize a documentação da instalação ativa.

```sh
python3 "~/.codex/skills/andre-cia/scripts/conferir-trecho.py" yt-8ZkNXa64JFk --inicio 115 --fim 175
```

O helper usa yt-dlp, rota de YouTube documentada pelo Agent Reach, e exibe até 120 palavras para conferência interna. A legenda completa permanece apenas em diretório temporário durante o comando. Use o contexto para redigir síntese própria e respeite limites de citação. Não há prova de fidelidade ao áudio a partir da legenda.

## Extração e manutenção

O procedimento completo está em [[etl/workflow|workflow ETL]]. Os manifestos em `etl/` registram seleção, extração, curadoria e validação. O original de cada vídeo continua na URL canônica com o localizador de tempo. O hash da legenda coletada documenta a versão de trabalho usada nesta análise.

Novas fontes públicas podem ser adicionadas por execução do módulo de extração com diretório temporário explícito, seguido de curadoria contextual, Q&A e validação. Nenhuma etapa gera Q&A automaticamente a partir de títulos. Preserve as capturas e as decisões de exclusão. Não promover livros apenas localizados ou posts não recuperados a fontes de ensino.

## Quando houver dados novos do negócio

Consulte o Q&A por tema e faça uma aplicação nova: organize a hipótese de argumento, a prova disponível, as objeções e o próximo passo. Para VSL, considere também quem apresenta e o grau de familiaridade do público. Para anúncio ou e-mail, escolha uma função clara na sequência. Mostre lacunas factuais no rascunho em vez de inventar provas e condições.

Navegação: biblioteca (`indice`) e [[q-a/indice|perguntas e respostas]].
