# Acervo Oracle (`ORACLE-SKILLS`)

Acervo público e assinado de skills do **Oracle System**, compatível com **Oracle Web**, **Oracle Desktop**, **Claude Code**, **Codex**, **Antigravity** e instaladores do padrão Agent Skills (`npx skills`).

## Destaques desta arquitetura

- **Nomes legíveis nativos**: cada skill usa seu próprio slug humano em `name:` (por exemplo: `ads-test`, `davi-ribas`, `andre-cia`, `discovery-call`, `copywriting-conversao`), eliminando identificadores técnicos com hash (`/oracle-skill-...`) nos menus de comando.
- **Zero duplicatas fantasmas**: referências upstream em `SISTEMA/recursos-skills/` usam `UPSTREAM-SKILL.md`, garantindo que scanners recursivos descubram apenas as **266 skills canônicas** em `SISTEMA/skills/`.
- **Acervo leve e focado em texto/código**: vídeos `.mp4` e dumps brutos pesados são excluídos da distribuição.

## Departamentos (12 áreas, 266 skills)

| Departamento | Skills |
| :--- | :---: |
| **Código** (`codigo`) | 69 |
| **Conteúdo** (`conteudo`) | 48 |
| **Conversão** (`conversao`) | 6 |
| **Copywriting** (`copywriting`) | 1 |
| **Entrega** (`entrega`) | 7 |
| **Leads** (`leads`) | 6 |
| **Marketing** (`marketing`) | 84 |
| **Oferta** (`oferta`) | 6 |
| **Pesquisa** (`pesquisa`) | 6 |
| **Sistemas** (`sistemas`) | 9 |
| **Tráfego** (`trafego`) | 18 |
| **Vendas** (`vendas`) | 6 |

## Como funciona a publicação assinada

As mudanças aprovadas em `SISTEMA/skills` e `SISTEMA/recursos-skills` acionam o workflow `.github/workflows/skills-release.yml`. O pipeline verifica caminhos, referências relativas, wikilinks, unicidade de nomes, ausência de credenciais/caminhos locais, licenças e o inventário completo antes de assinar uma nova release.

O Oracle System consulta essa release em **Acervo de skills**, preservando notas editadas no vault. Atualizações do aplicativo nativo continuam no [canal do Oracle System](https://github.com/nitroxinteligence/ORACLE-PLUGIN).

## Licenças e uso

Executar uma skill exige um host/modelo e as ferramentas indicadas nela. Instalar o acervo não conecta contas nem executa instruções automaticamente. As notas pessoais do vault não fazem parte desta distribuição.

As contribuições autorais têm distribuição autorizada pelo titular. Licenças e avisos de terceiros permanecem nos respectivos arquivos `LICENSE` e no manifesto assinado.
