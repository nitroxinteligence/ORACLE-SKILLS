# Persistência no Obsidian e no AI Memory

O Obsidian guarda fontes e contexto editorial. O AI Memory permite recuperar decisões e respostas duráveis no ambiente conectado. O sistema não fica treinado por isso: a melhoria depende de recuperar os registros corretos na próxima tarefa e verificar sua aplicação.

## O que registrar

Guarde respostas confirmadas, preferências de voz, decisões, limites e correções úteis, com fonte, data e escopo. Dados pessoais de terceiros, segredos e exemplos fictícios não entram como fatos do usuário. Não envie automaticamente o curso integral ao AI Memory; use sínteses úteis e caminhos para as fontes privadas.

Cada entrada contém `id`, `campo`, `valor`, `origem`, `fonte`, `declarado_em`, `registrado_em`, `escopo`, `estado`, `limite_publico` e `revisar_quando`. Uma correção mantém a decisão anterior como superada e aponta sua sucessora, sem apagar silenciosamente a divergência.

## Obsidian

Confirme o destino em `contexto-vault.json` e a autorização aplicável. Quando o usuário pedir aprovação do destino antes da incorporação, prepare tudo fora do vault e apresente os arquivos concretos primeiro.

Preserve a fonte da resposta. Atualize somente os campos pertinentes do briefing, a nota de contexto e o índice/log autorizados. Fonte preservada é imutável; resposta nova é nova evidência. Leia os arquivos gravados e confirme links e conteúdo.

## AI Memory

1. Consulte a documentação da versão e descubra as ferramentas realmente disponíveis. Prefira MCP nativo quando exposto. CLI é alternativa documentada, não escrita direta no SQLite ou no diretório interno da wiki.
2. Confira `status`, endpoint, diretório do servidor, workspace e projeto. Um binário instalado não prova que a conexão aponta para a instância do Codex. Duas instâncias podem ter nomes de projeto iguais.
3. Liste ou busque os projetos apenas para identificar o escopo pedido. Use workspace e projeto explícitos. Não escolha `default` ou a primeira resposta por conveniência.
4. Leia a página existente antes de atualizá-la. Não sobrescreva decisões não relacionadas. Envie apenas o mínimo útil; no CLI, `write-page --body -` permite texto pelo stdin.
5. Depois da gravação, leia o caminho exato e faça uma busca pelo identificador da decisão. Registre o resultado real de cada operação. Não anuncie sincronização se só o Obsidian foi atualizado.
6. Em conexão ausente, autenticação negada, projeto ambíguo ou instância diferente, preserve a proposta local, registre a pendência e peça somente a ação necessária. Não inicie outra instância, migre bases ou contorne controles por iniciativa própria.

Documentação consultada como referência do procedimento: [programmatic-memory](https://github.com/akitaonrails/ai-memory/blob/main/docs/programmatic-memory.md) e [install](https://github.com/akitaonrails/ai-memory/blob/main/docs/install.md). Sintaxe e capacidade efetiva devem ser conferidas no ambiente atual.

Estado de sincronização: `nao_solicitado`, `preparado`, `obsidian_verificado`, `ai_memory_verificado` ou `parcial_com_pendencia`. Nunca use apenas `salvo` para representar dois destinos sem verificar ambos.
