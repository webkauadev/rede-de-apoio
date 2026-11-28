# PROJETO DE SOFTWARE — Rede de Apoio a Cuidadores de Idosos

**Disciplina:** Fábrica de Software I — IFRO · **Entrega:** Milestone 3 (Final), 2026
**Equipe:** David, Ruan, Henrique e Kauã Fernandes
**Cliente:** Giulia — identificada na RFP anteriormente fornecida pela equipe; fonte ainda não versionada neste repositório
**Versão:** em elaboração, 2026-11-28 · base `main` @ `51bb001`

> Documento em elaboração, **sem homologação acadêmica** e sem avaliação da cliente. Requisitos, critérios e regras citados aqui são apresentados a partir das fontes canônicas do repositório. Em caso de divergência, **prevalece a fonte canônica**. A situação de cada capítulo está no [README](README.md#índice-e-situação-das-seções).

## Sumário

1. [Resumo do projeto](#1-resumo-do-projeto)
2. [Introdução](#2-introdução)
3. [Propósito do documento](#3-propósito-do-documento)
4. [Concepção do sistema](#4-concepção-do-sistema)
5. [Descrição geral](#5-descrição-geral)
6. [Usuários, papéis e stakeholders](#6-usuários-papéis-e-stakeholders)
7. [Abrangência e sistemas similares](#7-abrangência-e-sistemas-similares)
8. [Suposições e dependências](#8-suposições-e-dependências)
9. [Estudo de viabilidade](#9-estudo-de-viabilidade)
10. [Metodologia Kanban](#10-metodologia-kanban)
11. [Requisitos funcionais](#11-requisitos-funcionais)
12. [Requisitos não funcionais](#12-requisitos-não-funcionais)
13. [User Stories](#13-user-stories)
14. [Prototipagem](#14-prototipagem)
15. [Fluxos do protótipo](#15-fluxos-do-protótipo)
16. [Modelo lógico e físico do banco de dados](#16-modelo-lógico-e-físico-do-banco-de-dados)
17. [Diagramas de atividades](#17-diagramas-de-atividades)
18. [Diagramas de sequência](#18-diagramas-de-sequência)
19. [Diagramas de classes](#19-diagramas-de-classes)
20. [Diagramas de casos de uso](#20-diagramas-de-casos-de-uso)
21. [Especificação dos casos de uso](#21-especificação-dos-casos-de-uso)
22. [Matrizes de rastreabilidade](#22-matrizes-de-rastreabilidade)
23. [Processos e métricas](#23-processos-e-métricas)
24. [Limitações e pendências](#24-limitações-e-pendências)
25. [Referências](#25-referências)

---

## 1. Resumo do projeto

A Rede de Apoio a Cuidadores de Idosos é um aplicativo **mobile-first** para organizar o cuidado de uma pessoa idosa com a participação de familiares e profissionais da saúde. O sistema centraliza plantões, calendário, diário de cuidados, medicamentos, tarefas, compromissos, histórico, contatos, informações de emergência e auditoria ([contexto do projeto](../../docs/00_PROJECT_CONTEXT.md)).

O escopo canônico tem:

- 30 requisitos funcionais (RF01–RF30);
- 3 requisitos não funcionais (RNF01–RNF03);
- 36 User Stories (US-001–US-036), com critérios de aceite individuais aprovados por decisão humana explícita registrada no GitHub em 2026-09-15 (P01/#73);
- 17 telas prototipadas (T01–T17).

A persistência está modelada em MySQL, com 34 tabelas e 79 chaves estrangeiras.

## 2. Introdução

O cuidado de uma pessoa idosa costuma ser dividido entre vários familiares e profissionais da saúde. A proposta do projeto é que todos esses participantes consultem e registrem o cuidado em um único lugar. Para isso, o projeto segue princípios definidos em sua [documentação de contexto](../../docs/00_PROJECT_CONTEXT.md):

- rastreabilidade de ponta a ponta (RF → US → Tela → Estado → Componente);
- consistência visual;
- controle de acesso a dados sensíveis;
- preservação dos registros de cuidado.

O projeto foi conduzido ao longo das milestones da disciplina Fábrica de Software I. As milestones anteriores produziram os requisitos e as User Stories, o protótipo no Figma, a modelagem UML e o modelo físico do banco de dados. Esta M3 consolida esse acervo em um documento acadêmico.

## 3. Propósito do documento

Este documento:

- apresenta o projeto de software de forma integrada para avaliação na M3;
- reúne, em uma estrutura navegável, a concepção, os requisitos, a prototipagem, a modelagem UML e de banco e o processo;
- referencia as fontes canônicas em vez de substituí-las.

Ele não cria requisitos, critérios de aceite, regras de negócio ou permissões. Também não registra aprovação acadêmica.

Público-alvo: professores da disciplina, a cliente e os integrantes da equipe.

## 4. Concepção do sistema

O sistema é organizado em torno de uma **rede de cuidado** associada a uma Pessoa Idosa. As regras centrais estão em [BUSINESS_RULES.md](../../docs/02_BUSINESS_RULES/BUSINESS_RULES.md):

| Regra | Conteúdo resumido |
|---|---|
| RN-001 | Exatamente um Familiar Principal ativo por rede; a transferência é atômica. |
| RN-002 | Os papéis familiares Principal, Apoio e Emergência são acumuláveis. A permissão efetiva é a união das permissões positivas, preservadas as restrições explícitas e as condições contextuais. |
| RN-003 | Plantonista Atual é uma condição temporária do plantão, não um usuário nem um perfil. |
| RN-004 | Profissional da Saúde é uma categoria separada, sem papéis familiares. A rede tem ao menos um profissional. |
| RN-005 / RN-006 | Registros de cuidado são imutáveis. Uma correção gera um novo registro vinculado ao original e pode ser feita por quem tem permissão efetiva para produzir aquele tipo de registro. |
| RN-007 / RN-008 | Dados pessoais e de saúde têm controle de acesso. Operações relevantes, exportações CSV e acessos negados são auditados. |
| RN-009 | A Pessoa Idosa tem acesso próprio, somente de leitura. |
| RN-010 | A escrita é autorizada por categoria e contexto: Principal; Apoio ou Emergência quando Plantonista Atual ou com responsabilidade atribuída; Profissional no seu domínio. |
| RN-011 | Na primeira versão, a exportação CSV é exclusiva do Familiar Principal, feita a partir da T07 e auditada. |

Os estados de cuidado reconhecidos são:

- Programado
- Pendente
- Atrasado (após 15 minutos sem registro de uma ação com horário programado)
- Concluído
- Sem registro de execução (indica só a ausência de registro, não prova que o cuidado deixou de acontecer)
- Corrigido

Também fazem parte da concepção estas decisões funcionais, registradas no GitHub ([AGENTS.md](../../AGENTS.md), §7):

- **P04:** não há Central de Notificações dedicada. As notificações N01–N04 usam feedback transitório e telas já existentes.
- **P05:** CSV apenas pelo Principal.
- **P06:** a união de permissões não duplica notificações.

Em 2026-10-09, o solicitante ratificou internamente as decisões técnicas da V1. Esse registro é uma autorização interna para implementação, e não uma homologação acadêmica. As decisões incluem:

- uma rede por perfil, que pode ser criado antes da rede;
- constituição atômica da rede, com um Principal e ao menos um Profissional;
- plantões que podem se sobrepor, cada um com um responsável;
- uma conclusão por tarefa;
- no máximo uma administração registrada por ocorrência programada.

Detalhes no adendo de [BUSINESS_RULES.md](../../docs/02_BUSINESS_RULES/BUSINESS_RULES.md#ratificação-operacional-da-v1--2026-10-09).

## 5. Descrição geral

O aplicativo segue uma interface mobile-first, com largura de referência de 390 px e alvos de toque de no mínimo 48×48 px. O Material Design 3 orienta a experiência do usuário, e a identidade visual é própria da Rede de Apoio ([CLAUDE.md](../../CLAUDE.md)).

A navegação principal usa a barra `Home · Agenda · Diário · Saúde`. As telas T12–T17 são destinos secundários, acessados por Configurações ([README do repositório](../../README.md)). O cadastro operacional contextual (T06, T08, T09, T10 e T11) usa Bottom Sheet ([AGENTS.md](../../AGENTS.md), §4.1).

Telas do protótipo, conforme [SCREEN_REGISTRY.yaml](../../docs/07_AI_CONTEXT/SCREEN_REGISTRY.yaml):

| Tela | Nome | Responsável |
|---|---|---|
| T01 | Login | David |
| T02 | Cadastro de Conta | David |
| T03 | Home / Visão Geral do Cuidado | Ruan |
| T04 | Calendário de Cuidados | Ruan |
| T05 | Detalhamento do Dia | Henrique |
| T06 | Diário de Cuidados | Kauã |
| T07 | Histórico de Cuidados | Henrique |
| T08 | Medicamentos | Henrique |
| T09 | Tarefas | Ruan |
| T10 | Consultas e Recomendações | Henrique |
| T11 | Compromissos | Ruan |
| T12 | Perfil da Pessoa Idosa | David |
| T13 | Rede de Cuidado | David |
| T14 | Contatos Importantes | David |
| T15 | Informações de Emergência | David |
| T16 | Preferências de Notificações | Kauã |
| T17 | Auditoria | Kauã |

A fonte registra "Rhuan" como responsável. Aqui se usa a grafia correta, Ruan. A descrição detalhada das telas e dos estados fica para os [capítulos 14](#14-prototipagem) e [15](#15-fluxos-do-protótipo).

## 6. Usuários, papéis e stakeholders

Fonte: [USERS_AND_ROLES.md](../../docs/02_BUSINESS_RULES/USERS_AND_ROLES.md).

| Categoria | Características |
|---|---|
| **Familiar** | Categoria com papéis acumuláveis: **Principal** (exatamente um ativo por rede), **Apoio** e **Emergência** (zero ou mais cada). O Principal pode acumular Apoio, e Emergência pode acumular Principal ou Apoio. |
| **Profissional da Saúde** | Categoria independente; pode haver mais de um, e a rede tem ao menos um. Não recebe papéis familiares e produz registros de saúde do seu domínio enquanto vinculado e autorizado. |
| **Pessoa Idosa** | Categoria própria (RF30/US-036), somente leitura. Usa a mesma autenticação do aplicativo e define a própria senha. Não tem papéis familiares, não pode ser Plantonista Atual, não escreve nem corrige registros, não administra a rede e não exporta CSV. Acessa T01/T02 e as leituras T03–T15 (em T13, só consulta); T16 e T17 não fazem parte desse modo. |
| **Plantonista Atual** | **Não é usuário nem perfil.** É uma condição temporária ocupada por um Familiar vinculado ou por um Profissional durante o intervalo de um plantão. |

**Stakeholders:**

- **Cliente:** Giulia, identificada na RFP anteriormente fornecida pela equipe. Essa fonte ainda não está versionada neste repositório.
- **Equipe de desenvolvimento:** David, Ruan, Henrique e Kauã Fernandes.

**Pendente:**

- versionar a RFP (ou um trecho autorizado);
- validar os dados da cliente;
- identificar os demais stakeholders.

Fontes previstas: a RFP e informações da equipe. Nenhum dado além do nome da cliente foi registrado aqui.

## 7. Abrangência e sistemas similares

**Pendente.** Não há estudo de sistemas similares no repositório.

- **Fonte prevista:** pesquisa da equipe, com referências citáveis.
- **Abrangência funcional já documentada:** RF01–RF30 ([capítulo 11](#11-requisitos-funcionais)).

## 8. Suposições e dependências

Abaixo estão apenas as suposições, limites e dependências já registrados nas fontes.

**Dependências:**

- **GitHub** (`webkauadev/rede-de-apoio`): fonte canônica de requisitos e artefatos técnicos ([AGENTS.md](../../AGENTS.md), §1).
- **Figma** (`tcyj2fkTXei2CJbqaRxqCp`, página `Fluxo Final`): fonte do protótipo visual. O repositório tem também um snapshot estático de 2026-10-09 com 26 imagens ([AGENTS.md](../../AGENTS.md), §12).
- **MySQL 8.4.x** para importar o SQL consolidado e **MySQL Workbench** para abrir o modelo `.mwb` ([relatório SQL+EER](../sql-eer/RELATORIO_FINAL.md)).
- **GitLab institucional**: comprovação acadêmica do processo Kanban.

**Limites e suposições documentados:**

- A ratificação da V1 autoriza a implementação técnica. Ela **não prova** conformidade com a LGPD nem o funcionamento do MySQL ou das integrações ([BUSINESS_RULES.md](../../docs/02_BUSINESS_RULES/BUSINESS_RULES.md#ratificação-operacional-da-v1--2026-10-09)).
- Dados de saúde não são excluídos automaticamente. O prazo legal de retenção depende de revisão específica antes de produção (mesma fonte).
- Os itens a seguir ainda exigem testes e revisão de implantação ([AGENTS.md](../../AGENTS.md), §13):
  - dados pessoais reais;
  - política de retenção;
  - segurança em produção;
  - sessão e autenticação testadas;
  - MySQL real;
  - backups;
  - controle clínico;
  - agendamento com horário de verão (DST) ambíguo.
- As evidências do banco vêm de importação em um ambiente MySQL descartável. Elas comprovam a estrutura SQL, não as regras de negócio ([capítulo 16](#16-modelo-lógico-e-físico-do-banco-de-dados)).

**Pendente:** suposições de negócio e de operação, como contexto de uso e premissas sobre a cliente e os usuários. Fontes previstas: RFP e decisão da equipe.

## 9. Estudo de viabilidade

**Pendente.** Não há estudo de viabilidade no repositório.

- **Fonte prevista:** elaboração da equipe, abordando viabilidade técnica, operacional, econômica e legal (LGPD).
- **Insumos existentes:** os limites listados no [capítulo 8](#8-suposições-e-dependências).

## 10. Metodologia Kanban

**Pendente de auditoria.** O processo da M3 é comprovado academicamente no GitLab institucional (`fabrica-de-software-i-2026/projeto6`).

| Integrante | Issues da M3 |
|---|---|
| David | #255–#260 |
| Ruan | #261–#266 |
| Henrique | #267–#272 |
| Kauã | #273–#278 |

A equipe aprovou 24 tarefas, seis por integrante. O cadastro dessas issues foi informado como concluído em 12/11/2026.

**Ainda não confirmados:** estado atual, responsáveis, movimentações no board e conclusões. Nenhuma tarefa é declarada aqui como em andamento ou concluída.

**Fonte prevista:** auditoria do board e das issues do GitLab, com data de coleta.

## 11. Requisitos funcionais

Panorama dos requisitos funcionais canônicos, na ordem e com os identificadores de [REQUIREMENTS_INDEX.yaml](../../docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml):

- **Transcrição detalhada:** descrições completas, critérios e análise individual de qualidade (correção, precisão, completude, consistência, priorização, verificabilidade, modificabilidade e rastreabilidade) ficam para uma rodada específica.
- **Prioridade:** o índice canônico não tem campo de prioridade, e nenhuma prioridade é atribuída aqui.

| RF | Título | Issue | Responsável | User Stories |
|---|---|---|---|---|
| RF01 | Cadastrar conta de acesso | #5 | David | US-001 |
| RF02 | Autenticar-se | #6 | David | US-002 |
| RF03 | Manter perfil da pessoa idosa | #7 | David | US-003, US-004 |
| RF04 | Vincular/desvincular membros | #8 | David | US-005, US-006 |
| RF05 | Gerenciar papéis acumuláveis e permissões | #9 | David | US-007 |
| RF06 | Gerenciar plantões | #10 | Ruan | US-008 |
| RF07 | Consultar calendário e histórico diário | #11 | Ruan | US-009, US-010 |
| RF08 | Atribuir plantonista | #12 | Ruan | US-011 |
| RF09 | Solicitar/registrar troca de plantão | #13 | Ruan | US-012, US-013 |
| RF10 | Notificar eventos de plantão | #14 | Ruan | US-014 |
| RF11 | Registrar diário | #15 | David | US-015 |
| RF12 | Consultar histórico | #16 | David | US-016 |
| RF13 | Identificar autoria e data/hora | #17 | Henrique | — (transversal) |
| RF14 | Cadastrar medicamentos | #18 | Henrique | US-017 |
| RF15 | Registrar posologia e horários | #19 | Henrique | US-018 |
| RF16 | Registrar administração de medicamento | #20 | Henrique | US-019 |
| RF17 | Lembrete obrigatório de cuidado programado ao plantonista | #21 | Henrique | US-020 |
| RF18 | Registrar sintomas e intercorrências | #22 | Henrique | US-021 |
| RF19 | Registrar consultas e recomendações | #23 | Ruan | US-022 |
| RF20 | Registrar compromissos | #24 | Ruan | US-023 |
| RF21 | Gerenciar tarefas | #25 | Ruan | US-024, US-025 |
| RF22 | Manter contatos importantes | #26 | David | US-026 |
| RF23 | Anexar documentos e imagens | #27 | Henrique | US-027 |
| RF24 | Consultar informações de emergência | #28 | David | US-028 |
| RF25 | Notificar registros/ações realizados | #29 | Kauã | US-029 |
| RF26 | Alertar atraso após 15 minutos | #30 | Kauã | US-030 |
| RF27 | Preferências de notificações opcionais | #31 | Kauã | US-031 |
| RF28 | Exportar históricos em CSV | #32 | Kauã | US-032 |
| RF29 | Consultar log de auditoria | #33 | Kauã | US-033 |
| RF30 | Permitir acesso de consulta à Pessoa Idosa | #34 | David | US-036 |

Observações:

- **RF13** é transversal (`canonical_transversal`): não tem User Story própria e não pode ser usado como segunda origem de uma US.
- **Responsáveis:** a fonte grafa "Rhuan". O responsável pelo RF é registrado separadamente do responsável pela US ([capítulo 13](#13-user-stories)). As duas atribuições são reproduzidas como estão nas fontes.

## 12. Requisitos não funcionais

Panorama conforme [REQUIREMENTS_INDEX.yaml](../../docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml). A transcrição detalhada e a análise de qualidade ficam para uma rodada específica.

| RNF | Título | Issue | Responsável | Situação | User Story de origem |
|---|---|---|---|---|---|
| RNF01 | Controle de acesso a dados pessoais e de saúde | #35 | Kauã | canônico | US-035 |
| RNF02 | Imutabilidade e correção versionada | #82 | Kauã | canônico | US-034 |
| RNF03 | Trilha de auditoria rastreável e preservada | #36 | Kauã | canônico, transversal | — (influencia RF29/US-033 sem ser segunda origem) |

Detalhamento complementar do RNF02: [RNF02_IMUTABILIDADE_E_CORRECAO.md](../../docs/01_REQUIREMENTS/RNF02_IMUTABILIDADE_E_CORRECAO.md).

## 13. User Stories

Panorama conforme [USER_STORIES_INDEX.yaml](../../docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml). Cada US tem exatamente um requisito de origem. Os critérios de aceite individuais de US-001–US-036 foram aprovados por decisão humana explícita registrada no GitHub em 2026-09-15 (P01/#73) e estão em [ACCEPTANCE_CRITERIA.yaml](../../docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml). A transcrição das histórias e dos critérios fica para uma rodada específica.

| US | Título | Origem | Issue | Responsável | Telas |
|---|---|---|---|---|---|
| US-001 | Cadastrar conta | RF01 | #37 | David | T02 |
| US-002 | Entrar | RF02 | #38 | David | T01 |
| US-003 | Cadastrar pessoa idosa | RF03 | #39 | David | T12 |
| US-004 | Atualizar perfil | RF03 | #40 | David | T12 |
| US-005 | Vincular membro | RF04 | #41 | David | T13 |
| US-006 | Desvincular membro | RF04 | #42 | David | T13 |
| US-007 | Gerenciar papéis acumuláveis | RF05 | #43 | David | T13 |
| US-008 | Criar/alterar/cancelar plantão | RF06 | #44 | Ruan | T04 |
| US-009 | Consultar escala calendário | RF07 | #45 | Ruan | T04, T03 |
| US-010 | Consultar detalhes/histórico de um dia | RF07 | #46 | Henrique | T05 |
| US-011 | Atribuir plantonista | RF08 | #47 | Ruan | T04, T13 |
| US-012 | Solicitar troca | RF09 | #48 | Ruan | — |
| US-013 | Responder troca | RF09 | #49 | Ruan | — |
| US-014 | Receber avisos de mudanças no plantão | RF10 | #50 | Ruan | T04 |
| US-015 | Registrar ocorrência no diário | RF11 | #51 | Kauã | T06 |
| US-016 | Consultar histórico | RF12 | #52 | Henrique | T07 |
| US-017 | Cadastrar medicamento | RF14 | #53 | Henrique | T08 |
| US-018 | Registrar posologia/horários | RF15 | #54 | Henrique | T08 |
| US-019 | Registrar administração de medicamento | RF16 | #55 | Henrique | T08, T05 |
| US-020 | Receber lembrete obrigatório | RF17 | #56 | Henrique | T03, T08, T09 |
| US-021 | Registrar sintoma/intercorrência | RF18 | #57 | Henrique | T06, T05 |
| US-022 | Registrar consulta/recomendação | RF19 | #58 | Henrique | T10 |
| US-023 | Registrar compromisso | RF20 | #59 | Ruan | T11, T05 |
| US-024 | Criar/atribuir tarefa | RF21 | #60 | Ruan | T09 |
| US-025 | Concluir tarefa | RF21 | #61 | Ruan | T09, T05 |
| US-026 | Manter contatos importantes | RF22 | #62 | David | T14 |
| US-027 | Anexar documento/imagem | RF23 | #63 | Henrique | T06, T10 |
| US-028 | Consultar informações de emergência | RF24 | #64 | David | T15 |
| US-029 | Receber notificação de cuidado realizado | RF25 | #65 | Kauã | T03 |
| US-030 | Receber alerta de atraso após 15 min | RF26 | #66 | Kauã | T03, T05, T09 |
| US-031 | Configurar notificações opcionais | RF27 | #67 | Kauã | T16 |
| US-032 | Exportar históricos CSV | RF28 | #68 | Kauã | T07 |
| US-033 | Consultar log de auditoria | RF29 | #69 | Kauã | T17 |
| US-034 | Corrigir registro sem apagar original | RNF02 | #70 | Kauã | T06, T07 |
| US-035 | Bloquear e registrar acesso não autorizado | RNF01 | #71 | Kauã | T17 |
| US-036 | Acessar informações do próprio cuidado | RF30 | #72 | David | T01, T02, T12 |

Observações:

- **Distribuição por responsável:** David 10, Ruan 9, Henrique 9, Kauã 8 (total 36).
- **Origens:** 34 US têm origem em RF, e duas (US-034 e US-035) têm origem em RNF.
- **Sem tela registrada:** US-012 e US-013 têm o campo de telas vazio no índice. A verificação de onde essas histórias aparecem no protótipo fica para o [capítulo 22](#22-matrizes-de-rastreabilidade).

## 14. Prototipagem

**Pendente.**

- **Fontes previstas:**
  - [FIGMA_REGISTRY.yaml](../../docs/05_FIGMA/FIGMA_REGISTRY.yaml);
  - [SCREENS_CATALOG.md](../../docs/03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md);
  - o snapshot visual em [FIGMA_SNAPSHOT](../../docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/README.md) (26 imagens, 2026-10-09);
  - o Figma `Fluxo Final` (`5926:1014`).
- **Decisão pendente:** se o snapshot basta ou se será necessária uma nova exportação depois das correções do PR #127, ainda não mesclado.

## 15. Fluxos do protótipo

**Pendente.**

- **Fontes previstas:**
  - [SITEMAP.md](../../docs/03_INFORMATION_ARCHITECTURE/SITEMAP.md);
  - [SCREEN_STATES.md](../../docs/03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md);
  - [PROTOTYPE_INTEGRITY.yaml](../../docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml).
- **Material não mesclado:** os testes de navegação de encerramento da M2 estão no PR #137 e só podem ser citados como pendentes.

## 16. Modelo lógico e físico do banco de dados

Panorama a partir do [relatório da entrega SQL+EER](../sql-eer/RELATORIO_FINAL.md) e do [relatório Workbench nativo](../sql-eer/RELATORIO_WORKBENCH_NATIVO.md). Nenhum artefato do banco foi alterado.

### 16.1 Modelo físico

O pacote de importação é [01_schema_completo_v1.sql](../sql-eer/01_schema_completo_v1.sql). Conforme o [manifesto](../sql-eer/02_manifest_estrutura.json), ele consolida as tabelas de quatro fontes em `database/mysql/`, que continuam preservadas: `001` (30 tabelas), `003`, `004` (1 tabela cada) e `005` (2 tabelas). O `002` é um script de validação. Como o `001_rede_de_apoio_schema.sql` sozinho tem 30 tabelas, ele **não** deve ser citado como modelo completo.

| Verificação (MySQL 8.4.11, importação em 2026-10-13) | Resultado registrado |
|---|---|
| Tabelas (todas InnoDB) | 34 |
| PRIMARY KEY | 34 |
| FOREIGN KEY | 79 |
| CHECK | 50 |
| UNIQUE secundárias | 44 |
| Casos negativos estruturais | 8 PASS, com rollback |

As contagens de 34 tabelas e 79 FKs foram reconferidas diretamente no arquivo SQL em 2026-11-28.

**Limite da evidência:** a importação ocorreu em um ambiente MySQL local e descartável. A prova é estrutural e **não comprova** regras de negócio ou de autorização ([manifesto](../sql-eer/02_manifest_estrutura.json)).

### 16.2 Modelo editável (EER)

O modelo [rede_de_apoio_v1.mwb](../sql-eer/rede_de_apoio_v1.mwb) foi salvo e reaberto no MySQL Workbench 8.0.47. Ele contém as 34 tabelas, as 79 relações e **6 diagramas**. A palavra "vistas" do relatório se refere a esses diagramas: o SQL não tem `CREATE VIEW`.

| Diagrama | Tabelas / conexões | Exportação |
|---|---|---|
| Geral | 34 / 79 | [SVG](../sql-eer/diagrama_geral.svg) |
| Identidade e rede | 10 / 14 | [SVG](../sql-eer/diagrama_identidade_rede.svg) |
| Agenda e tarefas | 11 / 30 | [SVG](../sql-eer/diagrama_agenda_tarefas.svg) |
| Medicação | 10 / 22 | [SVG](../sql-eer/diagrama_medicacao.svg) |
| Diário e consultas | 11 / 25 | [SVG](../sql-eer/diagrama_diario_consultas.svg) |
| Suporte técnico | 10 / 20 | [SVG](../sql-eer/diagrama_suporte_tecnico.svg) |

Os diagramas temáticos repetem figuras das mesmas tabelas do catálogo, sem duplicar tabelas físicas. Em 2026-10-16, os extremos de cardinalidade foram corrigidos e as vistas reexportadas ([relatório nativo](../sql-eer/RELATORIO_WORKBENCH_NATIVO.md)).

### 16.3 Modelo lógico

O modelo lógico tem duas bases:

- o **DB-G**, um recorte didático de 17 tabelas com PKs e FKs prioritárias ([Modelagem Geral](../../docs/uml/modelagem-geral/README.md));
- o **EER-G**, uma prancha que referencia o modelo Workbench integral já existente e **não** é um diagrama novo da M3.

O [dicionário de dados](../../docs/09_BANCO_DE_DADOS/03_DICIONARIO_DE_DADOS.md) está marcado como proposta e precisa ser conferido contra o SQL V1 antes de ser usado como base.

**Pendente:**

- descrição do modelo lógico por domínio;
- inclusão das figuras;
- reconciliação entre dicionário e SQL;
- vínculo RN/RF/US ↔ tabelas, que existe no PR #126 (Draft, não mesclado).

## 17. Diagramas de atividades

**Pendente.**

- **Fonte prevista:** [AT-G.md](../../docs/uml/modelagem-geral/AT-G.md) e a prancha correspondente no Figma.
- **Decisão pendente:** escopo de diagramas de atividades e de máquina de estados para a M3.

## 18. Diagramas de sequência

**Pendente.**

- **Fontes previstas:** [SQ-G.md](../../docs/uml/modelagem-geral/SQ-G.md) e SQ-01/02/03 ([especificações por domínio](../../docs/uml/especificacao-para-figma/README.md)).
- **Situação a reavaliar:** a matriz de 16/10/2026 é uma fotografia histórica, anterior às correções posteriores da M2. A situação atual não foi reavaliada.

## 19. Diagramas de classes

**Pendente.**

- **Fontes previstas:** [CL-G.md](../../docs/uml/modelagem-geral/CL-G.md) e CL-01/02/03 ([especificações por domínio](../../docs/uml/especificacao-para-figma/README.md)).

## 20. Diagramas de casos de uso

**Pendente.**

- **Fontes previstas:** [UC-G.md](../../docs/uml/modelagem-geral/UC-G.md) e UC-01/02/03 ([especificações por domínio](../../docs/uml/especificacao-para-figma/README.md)).

## 21. Especificação dos casos de uso

**Pendente.** Não há especificação formal no repositório (fluxo principal e alternativos, pré e pós-condições).

- **Fonte prevista:** derivação das US, dos critérios aprovados e dos diagramas de sequência, sem criar comportamento novo.

## 22. Matrizes de rastreabilidade

**Pendente.** É preciso unificar uma matriz bidirecional RF ↔ US ↔ Tela ↔ UC ↔ Classe ↔ Tabela.

- **Fontes previstas:**
  - [TRACEABILITY_MATRIX.md](../../docs/03_INFORMATION_ARCHITECTURE/TRACEABILITY_MATRIX.md);
  - [matriz-rastreabilidade.md](../../docs/uml/matriz-rastreabilidade.md);
  - [MATRIZ-RASTREABILIDADE-2026-10-27.md](../../docs/uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md).

## 23. Processos e métricas

**Pendente de auditoria.** Nenhuma métrica (Lead Time, Cycle Time, Throughput, WIP) foi coletada.

- **Fonte prevista:** GitLab institucional, com fonte, data e método de coleta registrados.
- **Snapshots antigos:** [METRICS_SNAPSHOT.md](../../docs/08_MILESTONE/METRICS_SNAPSHOT.md) é uma fotografia do GitHub de 2026-09-16 e não representa a M3.

## 24. Limitações e pendências

**Pendente de consolidação.**

- **Fontes previstas:**
  - [decisões e bloqueios do PR #139](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/DECISOES_E_BLOQUEIOS.md) (não mesclado);
  - [STATUS-CORRECOES-M2.md](../../docs/uml/auditoria-final/STATUS-CORRECOES-M2.md);
  - [PENDENCIAS_DOCUMENTAIS.md](../../docs/01_REQUIREMENTS/PENDENCIAS_DOCUMENTAIS.md).
- **Limitações já conhecidas:**
  - não há homologação acadêmica;
  - a avaliação da cliente não foi realizada;
  - a fonte da cliente (RFP) não está versionada;
  - os dados do GitLab estão pendentes de auditoria;
  - a issue #135 (vulnerabilidades na CI do aplicativo) está aberta, fora do escopo documental.

## 25. Referências

**Pendente.**

- **Fonte prevista:** [diretrizes do professor sobre UML](../../docs/uml/diretrizes-professor.md) e as normas e materiais que a equipe efetivamente citar.
- **Regra:** nenhuma referência é listada antes de ser confirmada.
