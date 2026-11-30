# Estado Atual do Projeto — Readiness para Codex

Data de consolidação: **2026-09-15**.

## Veredito

O repositório `webkauadev/rede-de-apoio` permanece a **fonte operacional única** para requisitos, User Stories, regras de negócio, decisões, rastreabilidade e contexto de agentes. O Figma `tcyj2fkTXei2CJbqaRxqCp` é a fonte visual canônica.

O ciclo de consolidação visual/prototípica T01–T17 foi concluído. A página **`Fluxo Final`** (`5926:1014`) é o protótipo canônico de usuário final; owner pages permanecem como histórico/fonte de migração quando houver equivalente no `Fluxo Final`.

Situação confirmada:

- RF01–RF30 canônicos;
- RNF01–RNF03 canônicos;
- US-001–US-036 oficiais;
- critérios de aceite individuais de US-001–US-036 aprovados e promovidos no fechamento de P01/#73 em 2026-09-15;
- US-036 atribuída a David;
- T01–T17 rastreadas e mapeadas;
- Design Foundation Material 3 aprovada e usada como base visual;
- Navigation Bar principal: `Home · Agenda · Diário · Saúde`;
- T12–T17 acessíveis pela arquitetura `Settings / Management Sheet` no fluxo familiar/profissional;
- LocalSubnav reutilizável consolidada para Saúde, Diário e Controle/Privacidade;
- Issue #84 de integridade do protótipo encerrada como concluída;
- PR #103 consolidou documentalmente o protótipo final;
- PR #104 resolveu a dívida semântica FI-008 em T13;
- P01/P03/P04/P05/P06 resolvidas canonicamente;
- RF30/US-036 foram aprovados canonicamente em 2026-09-14;
- whitelist read-only da Pessoa Idosa definida: T03–T15 para consulta do próprio cuidado; T16/T17 fora do modo Pessoa Idosa;
- fluxo visual read-only da Pessoa Idosa materializado e auditado no `Fluxo Final`.

## Protótipo canônico final

Página Figma: `Fluxo Final` (`5926:1014`).

Estrutura:

- seção de baselines canônicos T01–T17: `5926:1015`;
- seção de estados aprovados/migrados necessários ao fluxo: `5926:32075`;
- seção de overlays canônicos: `5932:4923`;
- `Settings / Management Sheet`: `5932:4924`;
- seção Pessoa Idosa read-only: `5948:5316`;
- `Settings / Management Sheet` filtrado para Pessoa Idosa: `5948:36255`.

### Auditoria final do grafo — 2026-09-14

Auditoria direta pelo Plugin API, usando roots semânticos `[FLUXO FINAL]`, `[PROTO STATE]` e `[OVERLAY]`:

- T01–T17 alcançáveis a partir de T01: **sim**;
- roots/estados alcançados a partir de T01: **66** antes da extensão RF30;
- reaction nodes encontrados no `Fluxo Final`: **186** na auditoria de consolidação principal;
- destinos `NODE` quebrados: **0**;
- `NAVIGATE`/`OVERLAY` nocivo para outra página: **0**;
- FI-001–FI-007: superados no protótipo canônico pela consolidação/migração e pela arquitetura vigente;
- FI-008: resolvido no `Fluxo Final` com hotspots T13 renomeados semanticamente para E22–E25, sem alterar reactions ou escopo.

### Extensão RF30/US-036 — Pessoa Idosa read-only

Registro visual detalhado:

`docs/05_FIGMA/ELDERLY_READ_ONLY_FLOW.yaml`

A implementação visual usa os baselines aprovados do `Fluxo Final` e aplica apenas deltas de permissão:

- T03–T15 disponíveis para consulta do próprio cuidado;
- T04 possui week/day read-only;
- T07 mantém detalhe read-only;
- ações de escrita/administração/exportação foram removidas ou desativadas por componente, sem detach quando havia propriedade apropriada;
- Settings read-only exibe somente T12, T13, T14 e T15;
- T16 e T17 ficam ausentes/inacessíveis no contexto Pessoa Idosa;
- 15 roots auditados em 390×844;
- ações de escrita/administração efetivamente visíveis: **0**;
- destinos `NODE` visíveis fora do grafo read-only: **0**;
- linhas proibidas T16/T17 visíveis no Settings read-only: **0**.

## Direção visual vigente — Material Design 3

Material Design 3 governa UX/design visual, subordinado aos requisitos funcionais e regras de negócio aprovados no GitHub.

Documento canônico:

`docs/04_DESIGN_SYSTEM/MATERIAL3_VISUAL_DIRECTION.md`

Regra vigente:

`Requisito aprovado → padrão/role M3 → token semântico Rede de Apoio → Obra/shadcn/local primitive → tela`

Material 3 é referência de UX e papéis semânticos; não significa adotar SDK Material, Google Sans ou paleta baseline Google. A implementação continua baseada em componentes locais, Obra/shadcn e identidade Rede de Apoio.

### Arquitetura visual consolidada

- `AppHeader / Root`: título da página como informação primária, contexto da Pessoa Idosa como secundário quando aplicável e ação global deliberada de Configurações;
- `AppHeader / Back`: voltar + título explícito + contexto/ação opcional quando necessário e autorizado;
- Navigation Bar primária mobile: `Home · Agenda · Diário · Saúde`;
- `Mais` não faz parte do TARGET da Navigation Bar;
- T12–T17 são destinos secundários acessíveis pelo `Settings / Management Sheet` no contexto autorizado;
- no contexto Pessoa Idosa, o Settings é filtrado para T12–T15;
- subnavegação local fica imediatamente abaixo do header nas famílias de telas que exigem troca contextual;
- touch targets mínimos: **48 × 48 px**;
- `STATE = PAGE BASE + DELTA MÍNIMO` permanece a regra de estados.

## Fontes de autoridade

1. Issues/requisitos aprovados e documentos canônicos do GitHub.
2. Registries estruturados do repositório, incluindo `ACCEPTANCE_CRITERIA.yaml` para critérios de aceite das US.
3. `MATERIAL3_VISUAL_DIRECTION.md` + princípios oficiais Material 3 para UX/design visual.
4. `Fluxo Final` no Figma para implementação visual/prototípica vigente, desde que não contradiga decisão funcional aprovada.
5. Owner pages somente como histórico/fonte de migração quando existir equivalente canônico no `Fluxo Final`.
6. Inferência somente quando inevitável e explicitamente marcada.

O Figma nunca aprova requisito, permissão, papel ou critério de aceite.

## Escopo principal

17 telas:

- David: T01, T02, T12, T13, T14, T15;
- Rhuan: T03, T04, T09, T11;
- Henrique: T05, T07, T08, T10;
- Kauã: T06, T16, T17.

36 US aprovadas:

- David 10;
- Rhuan 9;
- Henrique 9;
- Kauã 8.

## Decisões funcionais canônicas

### P01 / #73 — critérios de aceite individuais

Resolvida em 2026-09-15 após aprovação humana explícita do conjunto derivado exclusivamente das fontes canônicas existentes.

- US-001–US-036 possuem critérios individuais aprovados;
- os critérios foram promovidos às Issues correspondentes;
- o registro consolidado é `docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml`;
- `USER_STORIES_INDEX.yaml` referencia o critério aprovado por US;
- `ACCEPTANCE_CRITERIA_DRAFT.yaml` permanece somente como snapshot histórico do conjunto submetido à aprovação;
- qualquer novo critério futuro fora das fontes atuais exige nova decisão explícita.

### P03 / #75 — escrita e correção

- Familiar Principal pode criar registros compatíveis com o cuidado.
- Familiar de Apoio e Familiar de Emergência podem criar registros quando forem Plantonista Atual ou possuírem responsabilidade operacional explicitamente atribuída.
- Profissional da Saúde pode criar registros de saúde do seu domínio enquanto estiver vinculado e autorizado.
- Correção RN-006 pode ser criada por quem possuir permissão efetiva para produzir o mesmo tipo de registro; não é restrita ao autor original.
- Correção sempre gera nova versão vinculada e preserva o original.

### P04 / #76 — superfície de notificações

Não existe Central de Notificações dedicada.

N01–N04 usam feedback transitório global no AppShell (Snackbar/Sonner) e, quando houver ação, levam a telas já existentes:

- N01 → T04;
- N02 → T05;
- N03 → T05 ou T07 conforme o registro;
- N04 → T05, podendo também refletir resumo operacional em T03.

T16 configura somente notificações opcionais.

### P05 / #77 — exportação CSV

Na primeira versão, somente o Familiar Principal pode exportar CSV.

A exportação é contextual em T07, limitada ao histórico autorizado da Pessoa Idosa selecionada e auditada conforme RF29/RNF03.

### P06 / #78 — papéis acumulados

A permissão efetiva resulta da união das permissões positivas dos papéis familiares acumulados.

Restrições explícitas de segurança, privacidade, escopo e condições contextuais prevalecem. Acumular papéis não elimina uma condição operacional exigida. Notificações não são duplicadas por acúmulo.

## RF30 / US-036 — Pessoa Idosa read-only

Status: **aprovado canonicamente**.

Owner da US-036: **David**.

Regras:

- mesma autenticação do aplicativo;
- conta vinculada ao próprio perfil;
- consulta somente informações autorizadas do próprio cuidado;
- acesso somente leitura;
- nenhum papel familiar;
- não pode ser Plantonista Atual;
- nenhuma criação, correção, conclusão ou alteração de registros;
- nenhuma administração da rede;
- nenhuma exportação CSV na primeira versão;
- senha definida pelo próprio titular;
- acessos negados sujeitos a RNF01/RNF03;
- sem app separado.

Whitelist canônica:

- autenticação: T01/T02;
- leitura do próprio cuidado: T03–T15;
- T13 somente consulta da composição da própria rede;
- T16 e T17 indisponíveis no modo Pessoa Idosa.

Documento detalhado:

`docs/02_BUSINESS_RULES/ELDERLY_READ_ONLY_ACCESS.md`

## Integridade do protótipo

Issue #84: **CLOSED / COMPLETED**.

Registro canônico:

`docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml`

A issue histórica preserva FI-001–FI-008 e suas origens; o `Fluxo Final` registra as resoluções sem apagar evidência das owner pages antigas.

## Design system vigente

Ordem de implementação de primitives:

1. componente local aprovado;
2. Obra/shadcn existente;
3. library vinculada;
4. componente local novo somente quando não houver equivalente.

Tokens oficiais: `docs/04_DESIGN_SYSTEM/DESIGN_TOKENS.md`.

Foundation/registries relevantes:

- `docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml`;
- `docs/04_DESIGN_SYSTEM/MATERIAL3_VISUAL_DIRECTION.md`;
- `docs/04_DESIGN_SYSTEM/LOCAL_SUBNAVIGATION_PATTERN.md`;
- `docs/04_DESIGN_SYSTEM/APP_HEADER_VISUAL_GRAMMAR.md`;
- `docs/04_DESIGN_SYSTEM/COLOR_SURFACE_STRATEGY.md`;
- `docs/02_BUSINESS_RULES/ELDERLY_READ_ONLY_ACCESS.md`;
- `docs/05_FIGMA/FIGMA_REGISTRY.yaml`;
- `docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml`;
- `docs/05_FIGMA/ELDERLY_READ_ONLY_FLOW.yaml`;
- `docs/07_AI_CONTEXT/STATE_MATRIX.yaml`.

## Preflight obrigatório do Codex

Antes de qualquer alteração:

1. ler `AGENTS.md`;
2. ler este arquivo;
3. ler `PROJECT_DECISIONS.md`;
4. ler `docs/04_DESIGN_SYSTEM/MATERIAL3_VISUAL_DIRECTION.md`;
5. resolver requisitos e Issues aplicáveis;
6. ler `USER_STORIES_INDEX.yaml` + `ACCEPTANCE_CRITERIA.yaml` para qualquer US envolvida;
7. ler `SCREEN_REGISTRY.yaml` + `STATE_MATRIX.yaml`;
8. ler `FIGMA_REGISTRY.yaml` + `PROTOTYPE_INTEGRITY.yaml`;
9. para RF30/US-036, ler também `ELDERLY_READ_ONLY_ACCESS.md` + `ELDERLY_READ_ONLY_FLOW.yaml`;
10. consultar `SITEMAP.md`, `SCREENS_CATALOG.md` e `TRACEABILITY_MATRIX.md`;
11. consultar tokens/component map;
12. inspecionar `Design Foundation` e o `Fluxo Final`;
13. somente então editar.

## Definition of Ready do ambiente

- [x] fonte operacional única definida;
- [x] RF01–RF30 indexados;
- [x] US-001–US-036 indexadas;
- [x] critérios de aceite individuais US-001–US-036 aprovados e indexados;
- [x] owner de cada T## definido;
- [x] T01–T17 mapeadas no Figma;
- [x] estados inventariados;
- [x] frames legados distinguidos;
- [x] tokens e component map disponíveis;
- [x] direção Material 3 documentada e aprovada;
- [x] Foundation estrutural de header/navigation criada;
- [x] padrões de LocalSubnav consolidados;
- [x] `Fluxo Final` T01–T17 consolidado e conectado;
- [x] audit de integridade do protótipo concluído;
- [x] Issue #84 encerrada;
- [x] P01/P03/P04/P05/P06 resolvidas;
- [x] RF30/US-036 aprovados;
- [x] whitelist de leitura da Pessoa Idosa definida;
- [x] variantes read-only T03–T15 materializadas/auditadas no Figma.

## Próximo trabalho correto

1. implementar em código a resolução de sessão/categoria Pessoa Idosa e o vínculo obrigatório com o próprio perfil;
2. aplicar a whitelist T03–T15 e bloquear T16/T17 em rota/autorização, não apenas por UI;
3. garantir que componentes/CTAs de escrita/administração sejam omitidos ou desabilitados conforme a matriz no runtime;
4. implementar teste de acesso indevido com bloqueio + evento de auditoria RNF01/RNF03;
5. validar a US-036 ponta a ponta e somente então fechar US-036/RF30.

Não reabrir redesign geral das telas sem requisito, defeito ou decisão canônica que justifique a alteração.

## Atualização posterior — V1 homologada para Codex GitHub-only (2026-10-09)

Este documento originalmente consolida setembro/2026. **A decisão posterior** `docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md` ratifica DB-001–DB-038 para a V1 no limite de implementação e escolhe a stack `STACK_V1_HOMOLOGADA.md`. Não reler textos históricos de `PENDENTE` como se estivessem atuais após o merge.

- **Uma rede por Pessoa Idosa**, constituída completa por transação com Principal+Profissional.
- Plantões distintos simultâneos permitidos; N02 apenas para responsável da ocorrência elegível naquele horário, sem fallback automático.
- Tarefa sem reabertura na V1; uma conclusão por tarefa. Registros clínicos originais imutáveis e correções tipadas/versionadas.
- SQL MySQL V1 é arquivo para Workbench/EER, **não executado**; 30 tabelas no script homologado para prototipação física.
- Documentação, imagens de 17 telas + 9 estados, backlog US-001–US-036 e CI estão em `docs/10_IMPLEMENTACAO/`, disponíveis somente pelo GitHub.
- Codex pode iniciar scaffold Next.js/TypeScript/React/Tailwind/shadcn com MySQL conforme [stack](../10_IMPLEMENTACAO/STACK_V1_HOMOLOGADA.md) e PR pequenos.
- Implantação real com dados sensíveis exige prova de integração, controles LGPD/retention e revisão adicional.

Esta atualização não afirma que aplicativo, banco físico ou deploy já existem.

## Infraestrutura #117 — proposta em revisão (2026-10-09)

Scaffold Next.js V1 em `feat/infra-scaffold-v1`, com página técnica, shell/tokens, MySQL lazy sem execução, testes unitários/E2E e CI. [Runbook](../10_IMPLEMENTACAO/RUNBOOK_LOCAL_V1.md) registra evidências e pendência de dependências dev. As 36 US permanecem não implementadas; SQL/baselines/requisitos preservados. Merge e continuação dependente aguardam revisão humana.

## Atualização — scaffold incorporado e US-001 em revisão (2026-10-09)

O PR #118 foi incorporado à main por revisão humana, base `ed75c72`. A seção anterior de infraestrutura em proposta é histórica. US-001/#37 possui implementação **parcial** na branch `feat/us001-cadastro-conta-v1`: T02/AuthShell, contrato Zod, Argon2id, serviço/repositório preparados e testes. O resolver oficial nega cadastro antes de hash/SQL enquanto faltar decisão canônica sobre como comprovar usuário autorizado (**BLOCKED_BY_DECISION / migration_required**). Persistência e concorrência MySQL não executadas; **G-DB aberto**. Não há sessão, rede, papéis ou cadastro concluído. [Evidências e limites](../10_IMPLEMENTACAO/US001_CADASTRO_CONTA_V1.md). Owner David, aceites e backlog histórico preservados; PR draft e revisão humana obrigatórios.

## Continuação DEC-AUTH-001 — fluxo local de convite em revisão

DEC-AUTH-001 homologada na Issue #37 resolveu o modelo de autorização. Na mesma branch/PR #120, bootstrap é CLI local controlada; T02 aceita convite individual, validado/consumido atomicamente com criação somente de identidade CUIDADOR. Rate limit persistente, auditoria sanitizada, origem configurada e reconciliação de COMMIT foram implementados. MySQL **8.4.11 rootless local descartável** executou `001`/`002`/`003`/`004`: 30/30/31/32 tabelas; DDL base preservado. [Evidências e limites atuais](../10_IMPLEMENTACAO/US001_CADASTRO_CONTA_V1.md) substituem os bloqueios funcionais históricos da seção anterior. Login/sessões US-002, emissão futura por Principal US-005/007, segurança pública e revisão humana continuam pendentes; US/RF não finalizadas e G-DB global não encerrado. Sem merge/deploy.

## Incremento US-002 — T01/login/sessões (2026-10-13)

A [instrução técnica da Issue #38](https://github.com/webkauadev/rede-de-apoio/issues/38#issuecomment-6145678447)
registra a incorporação humana do PR #120 na base `53796a4`. Esse registro supera o estado histórico
"US-001 em revisão" das seções anteriores. Nesta branch `feat/us002-login-sessoes-v1`, T01 usa
AuthShell/tokens; login Argon2id, sessões SQL revogáveis, guardas server-side, Origin e limite
persistente estão preparados. Aditiva 005 **não executada**. Testes de SQL usam mocks; E2E sem
MySQL verificam UI e falha fechada, não persistência real. Conta autenticada não ganha papéis
ou acesso clínico. US-002/RF02 continuam abertas, owner David preservado; sem merge/deploy.
[Relatório e rastreabilidade](../10_IMPLEMENTACAO/US002_LOGIN_SESSOES_V1.md) descrevem integração
MySQL pendente de nova autorização e gates públicos ainda abertos.

### US-002: continuidade física autorizada e executada

Issue #38/#6146197937 e parecer PR #121 autorizaram somente MySQL 8.4 novo/rootless/loopback.
Migração 005 foi executada: **34 tabelas em 8.4.11**, 30 testes de integração e 20 E2E MySQL passaram.
Rotação agora restringe revogação ao titular autenticado; limpeza de buckets após lock global corrige
um deadlock físico encontrado. [Evidências atuais](../10_IMPLEMENTACAO/US002_LOGIN_SESSOES_V1.md)
superam a pendência de autorização/execução da seção anterior. Recursos próprios do ensaio removidos,
preexistentes preservados. PR #121 continua Draft para nova revisão; US-002/RF02 abertas, owner David,
gates globais/públicos abertos, sem merge/deploy.

## Hierarquia de fontes da branch candidata da M3 (Rodada 4P.4)

Nesta branch (`docs/m3-documentacao-base-20261128`, PR #140 em Draft) as fontes valem nesta ordem:

1. **Baseline histórica preservada:** requisitos, US e critérios aprovados; SQL e `.mwb` V1; `Fluxo Final` canônico; artefatos da M2.
2. **Decisões autorizadas individualmente pelo usuário:** D-01–D-19 e DC-01–DC-03, em `entrega/m3-final-2026/DECISOES_E_REGRAS_CANDIDATAS_M3.md`.
3. **Fontes integradas como candidatas nesta branch:** seções "Rodada 4P.2" em `docs/` (regras RC-01–RC-07, matriz O-01–O-29, UC-02, contrato de concorrência, estados) e o bloco `complementary_criteria` (CC-01–CC-03).
4. **Artefatos da V1.1 candidata:** `entrega/sql-eer/v1-1-candidata-mig01/` (SQL, Workbench, extração, vistas EER); diagramas e protótipo candidatos no Figma de trabalho `ljFSoPfNcvDgZtdR2sHmti` (páginas `8092:3326`, `8098:3326`, `8117:3326`); registros `candidate_*_4p4` nos YAML de contexto.
5. **Aprovações humanas pendentes:** aprovação coletiva (merge do PR #140), teste humano do protótipo, validação da cliente e manifestação do professor.

Ao trabalhar nesta branch, não use só as fontes anteriores à Rodada 4P: consulte os itens 2–4 e trate-os como candidatos. Não promova a versão candidata à `main` nem a declare aprovada sem aprovação coletiva registrada. Inventário completo: `entrega/m3-final-2026/SINCRONIZACAO_ENTREGAVEIS_4P4.md`.
