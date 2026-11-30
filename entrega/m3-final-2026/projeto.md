# PROJETO DE SOFTWARE — Rede de Apoio a Cuidadores de Idosos

**Disciplina:** Fábrica de Software I — IFRO · **Entrega:** Milestone 3 (Final), 2026
**Equipe:** David Balbino, Ruan Nogueira, Henrique Bonatto e Kauã Fernandes (nomes de exibição no GitLab institucional; ver L35)
**Cliente:** Giulia — identificada na RFP (cópia arquivada do AVA; ver [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md))
**Versão:** em elaboração, 2026-11-28 · base `main` @ `51bb001`
**Versão navegável:** [portal HTML autocontido](portal/dist/rede-de-apoio-portal.html), gerado a partir deste arquivo (instruções em [portal/README.md](portal/README.md)).

> Documento **em construção**. Nas fontes consultadas, não foi localizada comprovação de homologação acadêmica nem evidência verificável da avaliação da cliente. Requisitos, critérios e regras citados aqui são apresentados a partir das fontes canônicas do repositório. Em caso de divergência, **prevalece a fonte canônica**. A situação de cada capítulo está no [README](README.md#índice-e-situação-das-seções).

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIAS L08, L03**
>
> **Insumo necessário:** evidência verificável da avaliação da cliente e, quando existir, do parecer ou nota do professor.
>
> **Providência:** a equipe deve informar se a avaliação da cliente já ocorreu e apresentar o registro, ou providenciar sua realização; vincular o registro oficial do professor quando existir.
>
> **Critério de conclusão:** registros reais, com data e autoria, vinculados à documentação.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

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

A Rede de Apoio a Cuidadores de Idosos é um aplicativo **mobile-first** para organizar o cuidado de uma pessoa idosa com a participação de familiares e profissionais da saúde. O sistema centraliza plantões, calendário, diário de cuidados, medicamentos, tarefas, compromissos, histórico, contatos, informações de emergência e auditoria ([contexto do projeto](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/00_PROJECT_CONTEXT.md)).

O escopo canônico tem:

- 30 requisitos funcionais (RF01–RF30);
- 3 requisitos não funcionais (RNF01–RNF03);
- 36 User Stories (US-001–US-036), com critérios de aceite individuais aprovados por decisão humana explícita registrada no GitHub em 2026-09-15 (P01/#73);
- 17 telas prototipadas (T01–T17).

A persistência está modelada em MySQL: a V1 histórica tem 34 tabelas e 79 chaves estrangeiras; a versão técnica candidata principal da entrega, V1.1 (MIG-01), tem 34 tabelas, 81 chaves estrangeiras e 56 CHECKs, sujeita à aprovação coletiva (seção 16.6).

## 2. Introdução

O cuidado de uma pessoa idosa costuma ser dividido entre vários familiares e profissionais da saúde. A proposta do projeto é que todos esses participantes consultem e registrem o cuidado em um único lugar. Para isso, o projeto segue princípios definidos em sua [documentação de contexto](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/00_PROJECT_CONTEXT.md):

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

O sistema é organizado em torno de uma **rede de cuidado** associada a uma Pessoa Idosa. As regras centrais estão em [BUSINESS_RULES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/BUSINESS_RULES.md):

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

Também fazem parte da concepção estas decisões funcionais, registradas no GitHub ([AGENTS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/AGENTS.md), §7):

- **P04:** não há Central de Notificações dedicada. As notificações N01–N04 usam feedback transitório e telas já existentes.
- **P05:** CSV apenas pelo Principal.
- **P06:** a união de permissões não duplica notificações.

Em 2026-10-09, o solicitante ratificou internamente as decisões técnicas da V1. Esse registro é uma autorização interna para implementação, e não uma homologação acadêmica. As decisões incluem:

- uma rede por perfil, que pode ser criado antes da rede;
- constituição atômica da rede, com um Principal e ao menos um Profissional;
- plantões que podem se sobrepor, cada um com um responsável;
- uma conclusão por tarefa;
- no máximo uma administração registrada por ocorrência programada.

Detalhes no adendo de [BUSINESS_RULES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/BUSINESS_RULES.md#ratificação-operacional-da-v1--2026-10-09).

## 5. Descrição geral

O aplicativo segue uma interface mobile-first, com largura de referência de 390 px e alvos de toque de no mínimo 48×48 px. O Material Design 3 orienta a experiência do usuário, e a identidade visual é própria da Rede de Apoio ([CLAUDE.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/CLAUDE.md)).

A navegação principal usa a barra `Home · Agenda · Diário · Saúde`. As telas T12–T17 são destinos secundários, acessados por Configurações ([README do repositório](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/README.md)). O cadastro operacional contextual (T06, T08, T09, T10 e T11) usa Bottom Sheet ([AGENTS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/AGENTS.md), §4.1).

Telas do protótipo, conforme [SCREEN_REGISTRY.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/07_AI_CONTEXT/SCREEN_REGISTRY.yaml):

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

Fonte: [USERS_AND_ROLES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/USERS_AND_ROLES.md).

| Categoria | Características |
|---|---|
| **Familiar** | Categoria com papéis acumuláveis: **Principal** (exatamente um ativo por rede), **Apoio** e **Emergência** (zero ou mais cada). O Principal pode acumular Apoio, e Emergência pode acumular Principal ou Apoio. |
| **Profissional da Saúde** | Categoria independente; pode haver mais de um, e a rede tem ao menos um. Não recebe papéis familiares e produz registros de saúde do seu domínio enquanto vinculado e autorizado. |
| **Pessoa Idosa** | Categoria própria (RF30/US-036), somente leitura. Usa a mesma autenticação do aplicativo e define a própria senha. Não tem papéis familiares, não pode ser Plantonista Atual, não escreve nem corrige registros, não administra a rede e não exporta CSV. Acessa T01/T02 e as leituras T03–T15 (em T13, só consulta); T16 e T17 não fazem parte desse modo. |
| **Plantonista Atual** | **Não é usuário nem perfil.** É uma condição temporária ocupada por um Familiar vinculado ou por um Profissional durante o intervalo de um plantão. |

**Stakeholders:**

- **Cliente:** Giulia, identificada na RFP da disciplina (cópia arquivada do AVA, R69; ver [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)). A RFP não traz sobrenome nem contato e é ponto de partida da elicitação, não aprovação das regras de negócio.
- **Equipe de desenvolvimento:** David, Ruan, Henrique e Kauã Fernandes.

**Pendente:**

- decidir se uma cópia da RFP será versionada no repositório (a RFP já foi localizada);
- validar os dados da cliente;
- identificar os demais stakeholders.

Fontes previstas: a RFP e informações da equipe. Nenhum dado além do nome da cliente foi registrado aqui.

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIAS L06, L07**
>
> **Insumo necessário:** dados autorizados da cliente e lista dos demais stakeholders. A RFP, já localizada, identifica apenas a cliente e o contexto dos cuidadores.
>
> **Providência:** fornecer os dados validados e decidir sobre o versionamento de uma cópia da RFP; nada deve ser presumido.
>
> **Critério de conclusão:** dados inseridos neste capítulo, com a RFP como fonte.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

## 7. Abrangência e sistemas similares

**Situação: parcialmente documentado** (Rodadas 4G e 4G.1). A abrangência vem do escopo canônico já registrado. A comparação cobre os três sistemas indicados, cada um com referência oficial, e ainda aguarda validação da equipe (L15-A).

### 7.1 Abrangência do sistema

O escopo canônico tem 30 requisitos funcionais (RF01–RF30), 3 não funcionais (RNF01–RNF03) e 36 User Stories ([capítulos 11–13](#11-requisitos-funcionais)), distribuídos nas áreas do Site Map ([seção 15.1](#151-mapa-das-telas)):

| Área do Site Map | Telas | Exemplos de requisitos (capítulo 11) |
|---|---|---|
| Pré-autenticação | T01, T02 | RF01 cadastro de conta; RF02 autenticação |
| Agenda e plantões | T04, T05 | RF06–RF10 plantões, escala, atribuição, troca e notificação |
| Registros de cuidado | T06, T07 | RF11 diário; RF12 histórico; RF28 exportação CSV |
| Rotina e saúde | T08–T11 | RF14–RF17 medicamentos, posologia, administração e lembrete; RF18–RF21 sintomas, consultas, compromissos e tarefas |
| Rede e apoio | T12–T15 | RF03–RF05 perfil, membros e papéis; RF22 contatos; RF24 emergência; RF30 acesso da Pessoa Idosa |
| Controle e privacidade | T16, T17 | RF27 preferências; RF29 auditoria |

Os requisitos não funcionais RNF01 (controle de acesso a dados pessoais e de saúde), RNF02 (imutabilidade e correção versionada) e RNF03 (trilha de auditoria) atravessam todas as áreas.

**Fora do escopo documentado da V1:**

- Central de Notificações dedicada: N01–N04 usam feedback transitório (P04, [capítulo 4](#4-concepção-do-sistema)).
- Aplicativo separado para a Pessoa Idosa (RN-009).
- Exportação CSV por outro ator além do Familiar Principal (RN-011).
- Segunda rede por perfil, reabertura de tarefa, permuta bilateral de plantões e dose PRN ou múltipla automática: exigem nova decisão, conforme as decisões V1 citadas no [capítulo 21](#21-especificação-dos-casos-de-uso).

A implementação do aplicativo não faz parte desta entrega.

### 7.2 Método da comparação

- **Fontes:** somente páginas oficiais, consultadas em 2026-11-28.
- **O que se registra de cada sistema:** apenas o que **a página consultada declara**. Que uma página não mencione uma funcionalidade **não** significa que o produto não a tenha; por isso, as diferenças são escritas como "não descrito na página consultada".
- **O que se registra da Rede de Apoio:** apenas os requisitos documentados, e não funcionalidades presumidas. A comparação confronta o comportamento **especificado** da Rede de Apoio com o que as páginas declaram dos produtos em operação; nenhuma implementação da Rede de Apoio é demonstrada.
- **Limites:** não se avalia superioridade, eficácia nem vantagem competitiva, e nenhum texto publicitário foi copiado.

| Sistema | Página oficial | Resultado do acesso |
|---|---|---|
| Lotsa Helping Hands | `caregiver.lotsahelpinghands.com/how/` | Lida normalmente ("Lotsa Helping Hands - How It Works") |
| Caring Village | `caringvillage.com/app/` | Lida normalmente ("Caregiver App for Families \| Caring Village Tools & Features") |
| CaringBridge | `support.caringbridge.org/` | Lida normalmente ("Free Online Tool for Sharing Health Updates"). É fonte oficial alternativa, localizada e conferida pelo ChatGPT, e lida também nesta rodada. |
| CaringBridge (página indicada inicialmente) | `caringbridge.org/resources/ways-to-support-someone-during-health-journey` | **Sem texto legível** (HTTP 200, sem conteúdo visível nem título); não usada |

### 7.3 Comparação

| Aspecto | Lotsa Helping Hands | Caring Village | CaringBridge |
|---|---|---|---|
| **Público-alvo declarado** | Famílias e pessoas em situação de crise (doença, recuperação pós-cirúrgica, cuidado de longo prazo); "Coordenadores", em geral amigos ou familiares próximos; voluntários convidados por um membro | Cuidadores familiares; cuidadores profissionais e equipes de cuidado convidados; familiares que apenas leem as atualizações | Cuidadores familiares e pessoas cuidadas; a página cita "pacientes, cuidadores, família e amigos" |
| **Funcionalidades descritas na página** | Comunidade privada na web; calendário de atividades com voluntários; inscrição em tarefas (refeições, transporte, compras); coordenador cancela ou reatribui tarefas; lembretes por e-mail; mural de mensagens, galeria de fotos e seção de recursos; gestão de membros pelo coordenador; privacidade dos nomes dos voluntários | Diário com registro de humor e sintomas; planos de cuidado diários ou semanais; calendário compartilhado com pedido de voluntários; acompanhamento de medicamentos com lembrete de dose e marcação de dose tomada; armazenamento de documentos em pastas; mensagens criptografadas; lista de tarefas com responsável; assistente de IA; acesso de profissionais convidados; aplicativos iOS, Android e web; login e papel por pessoa | Página privada e gratuita para compartilhar atualizações de saúde com todos ao mesmo tempo; configuração de privacidade; publicação de atualizações; organização e mobilização da comunidade de apoio; recursos de apoio para necessidades cotidianas (por exemplo, ajuda com tarefas diárias e serviços externos como Meal Train e GoFundMe); acesso por celular, tablet ou computador |
| **Semelhanças com a Rede de Apoio** (pelos requisitos) | Calendário compartilhado (RF07); tarefas atribuídas a responsáveis (RF21); gestão de membros (RF04); lembretes (RF17, com natureza distinta: na Rede de Apoio é lembrete obrigatório ao responsável designado) | Diário e sintomas (RF11, RF18); medicamentos, posologia e administração (RF14–RF16); lembretes (RF17, RF26); tarefas com responsável (RF21); calendário (RF07); participação de profissionais (categoria Profissional da Saúde, RN-004); papéis por pessoa (RF05) | Compartilhar informações com a rede de cuidado (RF11; a US-015 fala em "compartilhar informação relevante com a rede"); organização da rede de apoio (RF04); controle de acesso aos dados (RNF01, com natureza distinta: na Rede de Apoio é controle por categoria, papel e contexto) |
| **Diferenças fundamentadas** (requisitos da Rede de Apoio não descritos na página consultada) | Plantões com responsável, troca e condição temporária de Plantonista Atual (RF06–RF10, RN-003); registros de cuidado e saúde (RF11, RF14–RF19); imutabilidade e correção versionada (RNF02); trilha de auditoria (RF29, RNF03); acesso próprio somente leitura da Pessoa Idosa (RF30); papéis familiares acumuláveis com um único Principal (RF05, RN-001) | Plantões e Plantonista Atual (RF06–RF10, RN-003); imutabilidade e correção versionada (RNF02); trilha de auditoria consultável (RF29); exportação CSV exclusiva do Principal (RF28); acesso próprio da Pessoa Idosa (RF30) | Plantões e Plantonista Atual (RF06–RF10, RN-003); medicamentos, posologia e administração (RF14–RF16); tarefas atribuídas a responsáveis (RF21); imutabilidade e correção versionada (RNF02); trilha de auditoria (RF29, RNF03); permissões por categoria e papéis acumuláveis (RF05, RN-001, RN-002); acesso próprio somente leitura da Pessoa Idosa (RF30); exportação CSV (RF28) |
| **Itens da página sem requisito correspondente na Rede de Apoio** | Mural, fotos e mensagens entre membros | Mensagens, assistente de IA e área de documentos. O RF23 prevê anexos **contextuais**, sem área principal "Documentos". | Integração com serviços externos de apoio (arrecadação, refeições, vales-presente) |
| **Referência** | [R64](#25-referências) | [R65](#25-referências) | [R66](#25-referências) |

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L15 (subitem L15-A)**
>
> **Insumo necessário:** validação, pela equipe, da comparação com os três sistemas.
>
> **Providência:** a equipe revisa a tabela e registra a validação ou os ajustes. Nenhuma funcionalidade foi inferida além do que as páginas oficiais declaram.
>
> **Critério de conclusão:** comparação validada pela equipe e registrada.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

## 8. Suposições e dependências

Abaixo estão apenas as suposições, limites e dependências já registrados nas fontes.

**Dependências:**

- **GitHub** (`webkauadev/rede-de-apoio`): fonte canônica de requisitos e artefatos técnicos ([AGENTS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/AGENTS.md), §1).
- **Figma** (`tcyj2fkTXei2CJbqaRxqCp`, página `Fluxo Final`): fonte do protótipo visual. O repositório tem também um snapshot estático de 2026-10-09 com 26 imagens ([AGENTS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/AGENTS.md), §12).
- **MySQL 8.4.x** para importar o SQL consolidado e **MySQL Workbench** para abrir o modelo `.mwb` ([relatório SQL+EER](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_FINAL.md)).
- **GitLab institucional**: comprovação acadêmica do processo Kanban.

**Limites e suposições documentados:**

- A ratificação da V1 autoriza a implementação técnica. Ela **não prova** conformidade com a LGPD nem o funcionamento do MySQL ou das integrações ([BUSINESS_RULES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/BUSINESS_RULES.md#ratificação-operacional-da-v1--2026-10-09)).
- Dados de saúde não são excluídos automaticamente. O prazo legal de retenção depende de revisão específica antes de produção (mesma fonte).
- Os itens a seguir ainda exigem testes e revisão de implantação ([AGENTS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/AGENTS.md), §13):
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

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L15 (subitem L15-C)**
>
> **Insumo necessário:** suposições de negócio e de operação (contexto de uso e premissas sobre a cliente e os usuários).
>
> **Providência:** a equipe fornece as suposições, com base na RFP e em suas decisões.
>
> **Critério de conclusão:** suposições inseridas com fonte.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

## 9. Estudo de viabilidade

**Situação: parcialmente documentado** (Rodada 4G). Este capítulo reúne **apenas** o que pode ser sustentado pelos documentos do repositório. É uma análise documental: **não demonstra** que o produto funciona. Cada item é classificado como **Fato** (comprovado em fonte versionada), **Hipótese** (plausível, sem comprovação) ou **Pendente** (depende de dado ou decisão).

### 9.1 Viabilidade técnica

| Item | Classificação | Evidência |
|---|---|---|
| Requisitos, critérios de aceite e regras de negócio canônicos e versionados | Fato | Capítulos 11–13; [capítulo 4](#4-concepção-do-sistema) |
| Protótipo com 17 telas e estados documentados | Fato (snapshot de 09/10/2026) | [Capítulo 14](#14-prototipagem) |
| Modelo físico SQL V1 com 34 tabelas e 79 FKs, importado em MySQL 8.4.11 descartável, e modelo Workbench com 6 diagramas; V1.1 candidata com 81 FKs e 56 CHECKs, validada em MySQL 8.0.46 e 8.4.11 e sincronizada com o Workbench (seção 16.6) | Fato (validação estrutural) | [Capítulo 16](#16-modelo-lógico-e-físico-do-banco-de-dados) |
| Modelagem UML (atividades, sequência, classes e casos de uso) | Fato (documentada; sem homologação localizada) | Capítulos 17–21 |
| O repositório tem diretórios de aplicação (`src/`, `tests/`, `package.json`) | Fato (presença) | Raiz do repositório; **não avaliados** nesta documentação |
| Funcionamento da aplicação, integrações e testes | Pendente | Fora do escopo; a integridade estrutural não comprova comportamento (L21) |
| Dados pessoais reais, retenção, segurança em produção, sessão e autenticação testadas, MySQL real, backups, controle clínico e agendamento com DST ambíguo | Pendente | Exigem testes e revisão de implantação ([capítulo 8](#8-suposições-e-dependências)) |
| Vulnerabilidades na CI do aplicativo | Fato (issue aberta) | Issue #135 (L34) |

### 9.2 Viabilidade operacional

| Item | Classificação | Evidência |
|---|---|---|
| Categorias e papéis definidos: Familiar (Principal, Apoio, Emergência), Profissional da Saúde e Pessoa Idosa somente leitura; Plantonista Atual como condição temporária | Fato | [Capítulo 6](#6-usuários-papéis-e-stakeholders) |
| A operação depende de rede constituída de forma atômica, com exatamente um Familiar Principal e ao menos um Profissional | Fato (regra V1) | [Capítulo 4](#4-concepção-do-sistema); [U-03](#u-03--cadastrar-perfil-da-pessoa-idosa) |
| Os lembretes de cuidado (N02) dependem de um responsável designado e elegível no horário, sem envio alternativo | Fato (regra V1) | DB-030 ([U-25](#u-25--registrar-posologia-e-horários)) |
| Fluxos de navegação documentados em parte das telas | Fato (parcial) | [Capítulo 15](#15-fluxos-do-protótipo) |
| Permissões de algumas operações (plantões, tarefas, compromissos, medicamentos, consultas e T16) não explícitas na matriz | Pendente | L13 |
| Adesão dos familiares e profissionais ao uso contínuo e aderência à rotina da cliente | Hipótese | Sem evidência; depende da validação com a cliente (L11) |

### 9.3 Viabilidade econômica

**Nenhum custo, orçamento, financiamento ou projeção foi estimado**, porque as fontes não trazem esses dados. Fatores que precisam ser avaliados:

- **Infraestrutura:** hospedagem da aplicação e banco de dados MySQL em produção.
- **Anexos:** armazenamento privado de documentos e imagens (RF23, DB-013).
- **Operação:** backups, monitoramento e política de retenção.
- **Pessoas:** desenvolvimento, manutenção e suporte.
- **Proteção de dados:** revisão de segurança e de privacidade.

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L15 (subitem L15-B)**
>
> **Insumo necessário:** dados econômicos reais (custos de infraestrutura, armazenamento, operação e equipe) ou a decisão de tratar a viabilidade econômica apenas qualitativamente, conforme o AVA.
>
> **Providência:** a equipe fornece os dados ou registra a decisão. Nenhum valor deve ser estimado sem fonte.
>
> **Critério de conclusão:** fatores econômicos avaliados com fonte, ou decisão registrada.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

### 9.4 Viabilidade legal e proteção de dados

- **Fato (documental):** os requisitos tratam dados pessoais e de saúde e exigem controle de acesso e rastreabilidade (RNF01, RN-007). A US-035 especifica que as tentativas negadas sejam bloqueadas e auditadas; é comportamento **especificado**, não implementação demonstrada.
- **Fato:** as fontes registram que a ratificação da V1 **não prova** conformidade com a LGPD, e que o prazo legal de retenção depende de revisão específica antes de produção ([capítulo 8](#8-suposições-e-dependências)).
- **Pendente:** revisão específica de segurança e de proteção de dados (LGPD). **Nenhuma conformidade jurídica é declarada** nesta documentação.

### 9.5 Riscos e condicionantes

| Condicionante | Classificação | Pendência |
|---|---|---|
| Validação dos requisitos com a cliente | Pendente | L11 |
| Definição das permissões não explícitas | Pendente | L13 |
| Conferência do protótipo com o Figma atual | Pendente | L16 |
| Testes de aplicação, integração e segurança | Pendente (fora do escopo documental) | L21 |
| Revisão de proteção de dados (LGPD) e política de retenção | Pendente | L15-B |
| Custos e recursos | Pendente | L15-B |
| Adesão dos usuários à rotina proposta | Hipótese | L11 |

### 9.6 Conclusão condicional

As evidências documentais mostram que o projeto tem uma **base documental estruturada**: requisitos e critérios canônicos, protótipo, modelo físico validado estruturalmente e UML documentada. A **consistência integral** dessa base e a **rastreabilidade ponta a ponta** ainda dependem das verificações e decisões pendentes (por exemplo, as ressalvas de requisitos, as lacunas dos casos de uso e os vínculos classe ↔ tabela ausentes; L09, L12 e L24). A viabilidade técnica de **implementação e operação** e as viabilidades econômica e legal **não podem ser afirmadas** com as fontes disponíveis. Elas dependem das pendências da seção 9.5. Esta conclusão é provisória e deve ser revista quando essas pendências forem encerradas.

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L15 (subitem L15-B)**
>
> **Insumo necessário:** encerramento das condicionantes da seção 9.5 e validação do estudo pela equipe.
>
> **Providência:** a equipe revisa o estudo e fornece os insumos pendentes.
>
> **Critério de conclusão:** estudo validado e conclusão revista com base nas evidências.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

## 10. Metodologia Kanban

**Situação: parcialmente documentado** (M3: missão M3-GITLAB-01, coleta de 28/11/2026, seções 10.1–10.5; semestre: coleta consolidada de 29/11/2026, seção 10.6, Rodada 4M). A coleta das evidências foi concluída; a regularização acadêmica das tarefas continua pendente (L25). Detalhe por tarefa da M3 em [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md).

### 10.1 Método e plataforma

- **Metodologia:** Kanban, exigido para a FS I (Diretrizes GERAIS §2, [R67](#25-referências)).
- **Plataforma:** GitLab institucional `fabrica-de-software-i-2026/projeto6`, obrigatório para comprovar o processo. O GitHub continua sendo a base técnica dos artefatos.
- **Coleta:** somente leitura, por GET autenticado, em 28/11/2026. Horários em America/Porto_Velho (UTC−4).

### 10.2 Fluxo real do board

- **Labels usadas:** `workflow::Backlog` → `workflow::Opened` → `workflow::Doing` → `workflow::Closed`. O fluxo mínimo exigido na FS I é To Do → Doing → Done (Diretrizes §6). `workflow::Backlog` está entre as labels de workflow obrigatórias (R67 §6.1). O board do GitLab mantém ainda as colunas fixas Open e Closed; a coluna Closed reúne só as issues fechadas nativamente (R67 §6; oficina da disciplina, [R70](#25-referências)).
- **Label ≠ estado nativo:** a label `workflow::Closed` **não** fecha a issue (Diretrizes §6). O fechamento nativo é um evento próprio do GitLab.
- **Situação em 28/11/2026:** nenhuma das 24 issues foi fechada nativamente. O DoD das issues prevê o fechamento nativo só depois do aceite da equipe, e as Diretrizes preveem correções obrigatórias após a monitoria (§3).

### 10.3 Cadastro e distribuição das 24 tarefas

- **Distribuição:** seis tarefas por integrante — David #255–#260, Ruan #261–#266, Henrique #267–#272 e Kauã #273–#278 —, todas na milestone "Milestone 3 (Final)".
- **Cadastro:** as 24 issues foram criadas pela conta de Kauã em 11/11/2026, entre 21:32 e 22:01 no horário local (12/11 em UTC), todas sem assignee e com `workflow::Backlog`.
- **Origem da decisão:** o cadastro administrativo pela conta de Kauã, sem assignee e com atribuição posterior, foi definido no *Manual V2* da equipe (documento recuperado pelo ChatGPT, não versionado neste repositório). A própria descrição de cada issue registra: "Não atribuir Assignee no cadastro. A criação será feita pela conta autenticada @kaua-fernandes".
- **Divergência a esclarecer com o professor:** a RFP §7 diz que "cada integrante cria e movimenta suas próprias issues". A decisão operacional explica a autoria concentrada, mas **não** substitui nem atende automaticamente essa exigência (L25).

### 10.4 Responsabilidade planejada × assignee × movimentação

| Integrante | Planejadas | Criadas | Assignee (atribuído por) | Movimentou no board | Label `Closed` | Fechadas nativamente |
|---|---:|---:|---|---:|---:|---:|
| David | 6 | 0 | 6 (David) | 6 | 6 | 0 |
| Ruan | 6 | 0 | 6 (Ruan) | 6 | 6 | 0 |
| Henrique | 6 | 0 | 6 (Henrique) | 6 | 6 | 0 |
| Kauã | 6 | 24 | 1 (Kauã) | 2 | 1 | 0 |

Cada integrante atribuiu a si mesmo e movimentou **apenas as próprias tarefas**. As #274–#278 continuam sem assignee, e as #275–#278 nunca saíram de `workflow::Backlog`.

### 10.5 Processo de aceite e validação

- **DoD das issues:** escopo conferido; entrega vinculada na issue; critérios checados; conclusão do revisor designado; comentário final do executor com links; aceite da equipe; só então `workflow::Closed` e fechamento nativo.
- **Situação observada:** 0 comentários de usuário e 0 merge requests nas 24 issues. Há 12 issues com label `Closed` e checklist 0/9 (#255–#258, #260 e #267–#273), além de checklists marcados sem os comentários que eles exigem (#261–#266).

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L25**
>
> **Insumo necessário:** regularização das tarefas pelos integrantes (comentários com links, pareceres dos revisores e checklists) e esclarecimento do professor sobre a criação concentrada.
>
> **Providência:** cada integrante segue as ações de [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md#ações-de-regularização-por-integrante). Nenhuma alteração é feita no GitLab por esta documentação.
>
> **Critério de conclusão:** tarefas regularizadas e validadas, com fechamento nativo registrado.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

### 10.6 Processo do semestre (M1–M3) — coleta consolidada de 29/11/2026

As seções 10.1–10.5 descrevem as 24 issues da M3 na coleta de 28/11/2026 e são mantidas como registro. Esta seção amplia a visão para o semestre inteiro.

- **Coleta:** somente leitura, por GET autenticado na API do GitLab (projeto 492), com paginação completa, em **29/11/2026 às 15:34** (America/Porto_Velho, UTC−4). Foram lidos issues em todos os estados, eventos de label, de estado e de milestone e notas. A exportação bruta não é publicada; os agregados estão no [acervo de métricas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.md) ([JSON](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.json)).
- **População:** **190 issues** (#21–#278, com lacunas na numeração), todas vinculadas a uma das três milestones de grupo do projeto. Nenhuma issue sem milestone e nenhuma transferida entre milestones, o que afasta dupla contagem.

| Milestone (GitLab) | Janela registrada | Issues | Cadastro | Label `workflow::Closed` em 29/11 | Fechadas nativamente em 29/11 |
|---|---|---:|---|---:|---:|
| Milestone 1 (id 33) | 21/07–15/09/2026 | 70 | 66 na semana de 24/08; 3 na semana seguinte; 1 em 09/09 | 70 | 0 |
| Milestone 2 (id 34) | 16/09–20/10/2026 | 96 | 96 em 13/10 | 96 | 0 |
| Milestone 3 (Final) (id 35) | 21/10–08/12/2026 | 24 | 24 em 11/11 | 20 | 0 |
| **Semestre** | — | **190** | Cadastro em lote no início de cada ciclo | **186** | **0** |

**Fechamento e reabertura:** houve um único evento de fechamento nativo no semestre: a #34 (M1) foi fechada em 09/09/2026 às 14:31:33 e reaberta 9 segundos depois pelo mesmo usuário. No momento da coleta, nenhuma issue estava fechada. O tratamento desse evento nas métricas está na [seção 23.7](#237-fechamento-nativo-reabertura-e-convenção-operacional).

**Organização do trabalho:** desde a M1, a equipe divide o trabalho em quatro frentes por domínio: David (rede e apoio), Ruan (organização operacional), Henrique (registros e saúde) e Kauã (controle e rastreabilidade). A Monitoria 1 distribuiu 35 User Stories por afinidade funcional (8 para Kauã e 9 para cada um dos demais), conforme os slides da monitoria no Figma (`5496:542`, `5496:675`).

**Dimensões da contribuição registrada** (contagens do GitLab, sem juízo de esforço):

| Milestone | Autoria das issues | Assignee | Movimentações registradas (adições de `Doing` e `Closed`) |
|---|---|---|---|
| M1 | Kauã 19 · David 18 · Ruan 17 · Henrique 16 | Kauã 20 · David 17 · Ruan 17 · Henrique 16 | Ruan 30 · Kauã 28 · David 26 · Henrique 26 |
| M2 | Kauã 96 | 24 por integrante | 44 por integrante |
| M3 | Kauã 24 | David 6 · Henrique 6 · Ruan 6 · Kauã 1 · sem assignee 5 | David 12 · Henrique 12 · Ruan 12 · Kauã 5 |

Essas colunas medem coisas diferentes e não se substituem:

- **autoria** é quem criou a issue;
- **atribuição** é o assignee;
- **movimentação** é quem moveu a issue no board;
- **conclusão pelo quadro** é a label `workflow::Closed` (aceite da equipe);
- **contribuição técnica** são os artefatos e commits no GitHub, **não medidos por integrante** nesta coleta;
- **validação acadêmica** é o fechamento nativo após validação, que **não ocorreu** em nenhuma issue.

No semestre, as 1.273 notas das issues são todas notas de sistema; **não há comentários de usuário**. Há um único merge request (edição de README, aberto), sem relação com o fluxo do board.

**Ponto de conformidade a esclarecer:** as Diretrizes dizem que "cada integrante é responsável por criar e movimentar suas próprias tarefas; não é permitido que apenas uma pessoa crie e mova todas as tarefas do grupo" (R67 §4; RFP §7). Na M1, a autoria está distribuída entre os quatro integrantes. Na M2 e na M3, **todas as issues foram criadas pela mesma conta**, enquanto a movimentação está distribuída. Na M3, a criação concentrada decorre de decisão operacional da equipe (seção 10.3). O fato é registrado como ponto a esclarecer com o professor (L25), **sem presumir irregularidade definitiva**.

**Evolução do processo:**

- Issues levadas a `Closed` sem passagem registrada por `Doing`: 32 de 70 na M1, 16 de 96 na M2 e 0 na M3. O uso da coluna `Doing` cresceu ao longo do semestre.
- As conclusões pelo quadro concentram-se nas semanas que antecedem cada milestone (seção 23.9).
- O WIP máximo foi 4 na M1 e na M2 e 5 na M3.

**Atualização das issues #274 e #275 (coleta de 29/11/2026):** às 15:01, antes da coleta, a #274 recebeu `workflow::Closed` e saiu de `workflow::Doing` (manteve também `workflow::Backlog`), e a #275 entrou em `workflow::Doing` (também com `workflow::Backlog`). As #276–#278 continuavam só com `workflow::Backlog`. A tabela 10.4 reflete a coleta de 28/11 e não foi reescrita.

**GitHub técnico × GitLab acadêmico:** o GitHub `webkauadev/rede-de-apoio` guarda requisitos, artefatos, PRs e a documentação; o GitLab `projeto6` é a plataforma acadêmica obrigatória do processo Kanban (R67 §4–§5). Commits e PRs do GitHub **não** foram usados como evidência do processo acadêmico nesta seção.

**Limitações das evidências individuais:** a coleta mostra eventos registrados, não esforço nem qualidade; a contribuição técnica por integrante no GitHub não foi medida; a validação acadêmica das tarefas não está registrada. As métricas do processo estão nas [seções 23.6–23.10](#236-coleta-consolidada-do-semestre-29112026).

## 11. Requisitos funcionais

Transcrição fiel dos 30 requisitos funcionais canônicos de [REQUIREMENTS_INDEX.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml), na ordem e com os identificadores originais. Títulos e descrições foram copiados literalmente da fonte, de forma automatizada.

- **Prioridade e estabilidade:** a fonte não registra esses atributos, e nenhum valor é atribuído aqui.
- **Análise de qualidade:** a análise documental das oito características (correção, precisão, completude, consistência, priorização, verificabilidade, modificabilidade e rastreabilidade) está em [caracteristicas_requisitos.md](caracteristicas_requisitos.md). Ela cobre RF, RNF e US e não é homologação.
- **Responsável:** a fonte grafa "Rhuan"; aqui se exibe a grafia correta, Ruan, com a forma original indicada.
- **Status `canonical_transversal`:** o requisito não tem User Story própria e não pode ser usado como segunda origem de uma US.

**Rodada 4P:**
- Ressalvas decididas: Q02 por D-08; Q01, Q03, Q04, Q06, Q07, Q08 e Q09 com interpretações registradas por D-10, sem alterar enunciados ([`caracteristicas_requisitos.md`, seção 7.3](caracteristicas_requisitos.md#73-interpretações-registradas-decisão-d-10-rodada-4p)).
- Classificação técnica preliminar de prioridade (MoSCoW) e estabilidade preparada por D-12, sem validação ([seção 8.1](caracteristicas_requisitos.md#81-classificação-técnica-preliminar-decisão-d-12-rodada-4p)).

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L11**
>
> **Insumo necessário:** validação do conjunto RF/RNF e da classificação preliminar com a cliente.
>
> **Providência:** registrar a validação, com data e forma.
>
> **Critério de conclusão:** validação registrada. Nenhuma prioridade é apresentada como acordada antes disso.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

### 11.1 Visão geral

| RF | Título | Status | User Stories |
|---|---|---|---|
| [RF01](#rf01--cadastrar-conta-de-acesso) | Cadastrar conta de acesso | `canonical` | US-001 |
| [RF02](#rf02--autenticar-se) | Autenticar-se | `canonical` | US-002 |
| [RF03](#rf03--manter-perfil-da-pessoa-idosa) | Manter perfil da pessoa idosa | `canonical` | US-003, US-004 |
| [RF04](#rf04--vinculardesvincular-membros) | Vincular/desvincular membros | `canonical` | US-005, US-006 |
| [RF05](#rf05--gerenciar-papéis-acumuláveis-e-permissões) | Gerenciar papéis acumuláveis e permissões | `canonical` | US-007 |
| [RF06](#rf06--gerenciar-plantões) | Gerenciar plantões | `canonical` | US-008 |
| [RF07](#rf07--consultar-calendário-e-histórico-diário) | Consultar calendário e histórico diário | `canonical` | US-009, US-010 |
| [RF08](#rf08--atribuir-plantonista) | Atribuir plantonista | `canonical` | US-011 |
| [RF09](#rf09--solicitarregistrar-troca-de-plantão) | Solicitar/registrar troca de plantão | `canonical` | US-012, US-013 |
| [RF10](#rf10--notificar-eventos-de-plantão) | Notificar eventos de plantão | `canonical` | US-014 |
| [RF11](#rf11--registrar-diário) | Registrar diário | `canonical` | US-015 |
| [RF12](#rf12--consultar-histórico) | Consultar histórico | `canonical` | US-016 |
| [RF13](#rf13--identificar-autoria-e-datahora) | Identificar autoria e data/hora | `canonical_transversal` | — (transversal) |
| [RF14](#rf14--cadastrar-medicamentos) | Cadastrar medicamentos | `canonical` | US-017 |
| [RF15](#rf15--registrar-posologia-e-horários) | Registrar posologia e horários | `canonical` | US-018 |
| [RF16](#rf16--registrar-administração-de-medicamento) | Registrar administração de medicamento | `canonical` | US-019 |
| [RF17](#rf17--lembrete-obrigatório-de-cuidado-programado-ao-plantonista) | Lembrete obrigatório de cuidado programado ao plantonista | `canonical` | US-020 |
| [RF18](#rf18--registrar-sintomas-e-intercorrências) | Registrar sintomas e intercorrências | `canonical` | US-021 |
| [RF19](#rf19--registrar-consultas-e-recomendações) | Registrar consultas e recomendações | `canonical` | US-022 |
| [RF20](#rf20--registrar-compromissos) | Registrar compromissos | `canonical` | US-023 |
| [RF21](#rf21--gerenciar-tarefas) | Gerenciar tarefas | `canonical` | US-024, US-025 |
| [RF22](#rf22--manter-contatos-importantes) | Manter contatos importantes | `canonical` | US-026 |
| [RF23](#rf23--anexar-documentos-e-imagens) | Anexar documentos e imagens | `canonical` | US-027 |
| [RF24](#rf24--consultar-informações-de-emergência) | Consultar informações de emergência | `canonical` | US-028 |
| [RF25](#rf25--notificar-registrosações-realizados) | Notificar registros/ações realizados | `canonical` | US-029 |
| [RF26](#rf26--alertar-atraso-após-15-minutos) | Alertar atraso após 15 minutos | `canonical` | US-030 |
| [RF27](#rf27--preferências-de-notificações-opcionais) | Preferências de notificações opcionais | `canonical` | US-031 |
| [RF28](#rf28--exportar-históricos-em-csv) | Exportar históricos em CSV | `canonical` | US-032 |
| [RF29](#rf29--consultar-log-de-auditoria) | Consultar log de auditoria | `canonical` | US-033 |
| [RF30](#rf30--permitir-acesso-de-consulta-à-pessoa-idosa) | Permitir acesso de consulta à Pessoa Idosa | `canonical` | US-036 |

### 11.2 Especificação

#### RF01 — Cadastrar conta de acesso

- **Descrição:** Permitir o cadastro de uma conta de acesso ao sistema para usuários autorizados. A conta deve permitir autenticação posterior e não deve expor informações sensíveis.
- **Issue de origem:** #5
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-001](#us-001--cadastrar-conta)
- **Status canônico:** `canonical`

#### RF02 — Autenticar-se

- **Descrição:** Permitir que um usuário com conta válida se autentique no aplicativo. Credenciais inválidas devem gerar feedback sem revelar dados sensíveis.
- **Issue de origem:** #6
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-002](#us-002--entrar)
- **Status canônico:** `canonical`

#### RF03 — Manter perfil da pessoa idosa

- **Descrição:** Permitir cadastrar e atualizar os dados do perfil da pessoa idosa vinculada à rede de cuidado.
- **Issue de origem:** #7
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-003](#us-003--cadastrar-pessoa-idosa), [US-004](#us-004--atualizar-perfil)
- **Status canônico:** `canonical`

#### RF04 — Vincular/desvincular membros

- **Descrição:** Permitir vincular e desvincular membros da rede de cuidado sem apagar o histórico de ações já registradas.
- **Issue de origem:** #8
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-005](#us-005--vincular-membro), [US-006](#us-006--desvincular-membro)
- **Status canônico:** `canonical`

#### RF05 — Gerenciar papéis acumuláveis e permissões

- **Descrição:** Permitir gerenciar os papéis familiares de Principal, Apoio e Emergência, respeitando a existência de exatamente um Principal ativo. A permissão efetiva resulta da união das permissões positivas dos papéis acumulados, preservadas condições contextuais e restrições explícitas.
- **Issue de origem:** #9
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-007](#us-007--gerenciar-papéis-acumuláveis)
- **Status canônico:** `canonical`

#### RF06 — Gerenciar plantões

- **Descrição:** Permitir criar, alterar e cancelar plantões.
- **Issue de origem:** #10
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **User Stories vinculadas:** [US-008](#us-008--criaralterarcancelar-plantão)
- **Status canônico:** `canonical`

#### RF07 — Consultar calendário e histórico diário

- **Descrição:** Permitir consultar a escala por calendário e acessar os detalhes/histórico de determinado dia.
- **Issue de origem:** #11
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **User Stories vinculadas:** [US-009](#us-009--consultar-escala-calendário), [US-010](#us-010--consultar-detalheshistórico-de-um-dia)
- **Status canônico:** `canonical`

#### RF08 — Atribuir plantonista

- **Descrição:** Permitir atribuir o responsável por um intervalo de plantão. Plantonista Atual é condição temporária, não papel permanente.
- **Issue de origem:** #12
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **User Stories vinculadas:** [US-011](#us-011--atribuir-plantonista)
- **Status canônico:** `canonical`

#### RF09 — Solicitar/registrar troca de plantão

- **Descrição:** Permitir solicitar, aceitar/recusar e registrar a troca de plantões entre usuários elegíveis.
- **Issue de origem:** #13
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **User Stories vinculadas:** [US-012](#us-012--solicitar-troca), [US-013](#us-013--responder-troca)
- **Status canônico:** `canonical`

#### RF10 — Notificar eventos de plantão

- **Descrição:** Notificar usuário afetado e Familiar Principal quando houver atribuição, alteração, cancelamento ou troca de plantão. A superfície é feedback transitório global com destino contextual em T04.
- **Issue de origem:** #14
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **User Stories vinculadas:** [US-014](#us-014--receber-avisos-de-mudanças-no-plantão)
- **Status canônico:** `canonical`

#### RF11 — Registrar diário

- **Descrição:** Permitir registrar ocorrências no Diário de Cuidados, com autoria, data/hora e preservação histórica.
- **Issue de origem:** #15
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-015](#us-015--registrar-ocorrência-no-diário)
- **Status canônico:** `canonical`

#### RF12 — Consultar histórico

- **Descrição:** Permitir consultar o histórico de registros de cuidado.
- **Issue de origem:** #16
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-016](#us-016--consultar-histórico)
- **Status canônico:** `canonical`

#### RF13 — Identificar autoria e data/hora

- **Descrição:** Todo registro relevante deve identificar autor e data/hora. É transversal e não deve ser usado como segunda origem de uma US.
- **Issue de origem:** #17
- **Responsável registrado:** Henrique
- **User Stories vinculadas:** — (requisito transversal, sem US própria)
- **Status canônico:** `canonical_transversal`

#### RF14 — Cadastrar medicamentos

- **Descrição:** Permitir cadastrar medicamentos relacionados ao cuidado.
- **Issue de origem:** #18
- **Responsável registrado:** Henrique
- **User Stories vinculadas:** [US-017](#us-017--cadastrar-medicamento)
- **Status canônico:** `canonical`

#### RF15 — Registrar posologia e horários

- **Descrição:** Permitir registrar posologia e horários previstos de medicamentos.
- **Issue de origem:** #19
- **Responsável registrado:** Henrique
- **User Stories vinculadas:** [US-018](#us-018--registrar-posologiahorários)
- **Status canônico:** `canonical`

#### RF16 — Registrar administração de medicamento

- **Descrição:** Permitir registrar uma administração de medicamento, incluindo executor e horário real quando aplicável.
- **Issue de origem:** #20
- **Responsável registrado:** Henrique
- **User Stories vinculadas:** [US-019](#us-019--registrar-administração-de-medicamento)
- **Status canônico:** `canonical`

#### RF17 — Lembrete obrigatório de cuidado programado ao plantonista

- **Descrição:** Enviar lembrete obrigatório no horário previsto ao usuário que estiver ocupando a condição de Plantonista Atual. A superfície é feedback transitório global com destino contextual em T05.
- **Issue de origem:** #21
- **Responsável registrado:** Henrique
- **User Stories vinculadas:** [US-020](#us-020--receber-lembrete-obrigatório)
- **Status canônico:** `canonical`

#### RF18 — Registrar sintomas e intercorrências

- **Descrição:** Permitir registrar sintomas e intercorrências espontâneas. Sintoma espontâneo não é classificado como atraso.
- **Issue de origem:** #22
- **Responsável registrado:** Henrique
- **User Stories vinculadas:** [US-021](#us-021--registrar-sintomaintercorrência)
- **Status canônico:** `canonical`

#### RF19 — Registrar consultas e recomendações

- **Descrição:** Permitir registrar consultas realizadas e recomendações relacionadas à saúde.
- **Issue de origem:** #23
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **User Stories vinculadas:** [US-022](#us-022--registrar-consultarecomendação)
- **Status canônico:** `canonical`

#### RF20 — Registrar compromissos

- **Descrição:** Permitir registrar compromissos planejados relacionados ao cuidado.
- **Issue de origem:** #24
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **User Stories vinculadas:** [US-023](#us-023--registrar-compromisso)
- **Status canônico:** `canonical`

#### RF21 — Gerenciar tarefas

- **Descrição:** Permitir criar, atribuir e concluir tarefas de cuidado.
- **Issue de origem:** #25
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **User Stories vinculadas:** [US-024](#us-024--criaratribuir-tarefa), [US-025](#us-025--concluir-tarefa)
- **Status canônico:** `canonical`

#### RF22 — Manter contatos importantes

- **Descrição:** Permitir cadastrar e manter contatos importantes relacionados ao cuidado.
- **Issue de origem:** #26
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-026](#us-026--manter-contatos-importantes)
- **Status canônico:** `canonical`

#### RF23 — Anexar documentos e imagens

- **Descrição:** Permitir anexar documentos/imagens de forma contextual. Não criar área principal Documentos.
- **Issue de origem:** #27
- **Responsável registrado:** Henrique
- **User Stories vinculadas:** [US-027](#us-027--anexar-documentoimagem)
- **Status canônico:** `canonical`

#### RF24 — Consultar informações de emergência

- **Descrição:** Permitir consultar rapidamente informações importantes em situação de emergência.
- **Issue de origem:** #28
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-028](#us-028--consultar-informações-de-emergência)
- **Status canônico:** `canonical`

#### RF25 — Notificar registros/ações realizados

- **Descrição:** Notificar que um cuidado/ação foi registrado. Familiar Principal obrigatório; demais elegíveis configuráveis. A superfície é feedback transitório global com destino contextual em T05 ou T07.
- **Issue de origem:** #29
- **Responsável registrado:** Kauã
- **User Stories vinculadas:** [US-029](#us-029--receber-notificação-de-cuidado-realizado)
- **Status canônico:** `canonical`

#### RF26 — Alertar atraso após 15 minutos

- **Descrição:** Alertar quando ação programada permanecer sem registro por 15 minutos. Sem registro não comprova que o cuidado não ocorreu. A superfície é feedback transitório global com destino contextual em T05 e pode refletir resumo operacional em T03.
- **Issue de origem:** #30
- **Responsável registrado:** Kauã
- **User Stories vinculadas:** [US-030](#us-030--receber-alerta-de-atraso-após-15-min)
- **Status canônico:** `canonical`

#### RF27 — Preferências de notificações opcionais

- **Descrição:** Permitir configurar apenas notificações opcionais. Eventos obrigatórios não podem ser desligados.
- **Issue de origem:** #31
- **Responsável registrado:** Kauã
- **User Stories vinculadas:** [US-031](#us-031--configurar-notificações-opcionais)
- **Status canônico:** `canonical`

#### RF28 — Exportar históricos em CSV

- **Descrição:** Permitir ao Familiar Principal exportar, de forma contextual em T07, o histórico autorizado da Pessoa Idosa selecionada em CSV. A exportação deve ser auditada.
- **Issue de origem:** #32
- **Responsável registrado:** Kauã
- **User Stories vinculadas:** [US-032](#us-032--exportar-históricos-csv)
- **Status canônico:** `canonical`

#### RF29 — Consultar log de auditoria

- **Descrição:** Permitir consultar o log de auditoria conforme permissão, registrando usuário, categoria/papéis, pessoa idosa, data/hora, operação, recurso e resultado.
- **Issue de origem:** #33
- **Responsável registrado:** Kauã
- **User Stories vinculadas:** [US-033](#us-033--consultar-log-de-auditoria)
- **Status canônico:** `canonical`

#### RF30 — Permitir acesso de consulta à Pessoa Idosa

- **Descrição:** Permitir que a Pessoa Idosa use a mesma autenticação do aplicativo e consulte, em modo somente leitura, informações autorizadas relacionadas ao próprio cuidado, sem papéis familiares, sem Plantonista Atual, sem escrita/administração e sem exportação CSV na primeira versão.
- **Issue de origem:** #34
- **Responsável registrado:** David
- **User Stories vinculadas:** [US-036](#us-036--acessar-informações-do-próprio-cuidado)
- **Status canônico:** `canonical`

## 12. Requisitos não funcionais

Transcrição fiel dos 3 requisitos não funcionais canônicos de [REQUIREMENTS_INDEX.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml). Valem as mesmas regras do [capítulo 11](#11-requisitos-funcionais): sem prioridade atribuída e com o responsável normalizado.

| RNF | Título | Status | User Story de origem |
|---|---|---|---|
| [RNF01](#rnf01--controle-de-acesso-a-dados-pessoais-e-de-saúde) | Controle de acesso a dados pessoais e de saúde | `canonical` | US-035 |
| [RNF02](#rnf02--imutabilidade-e-correção-versionada) | Imutabilidade e correção versionada | `canonical` | US-034 |
| [RNF03](#rnf03--trilha-de-auditoria-rastreável-e-preservada) | Trilha de auditoria rastreável e preservada | `canonical_transversal` | — (transversal) |

#### RNF01 — Controle de acesso a dados pessoais e de saúde

- **Descrição:** Garantir acesso a informações pessoais e de saúde somente por usuários autorizados; tentativas não autorizadas devem ser bloqueadas e registradas.
- **Issue de origem:** #35
- **Responsável registrado:** Kauã
- **User Stories vinculadas:** [US-035](#us-035--bloquear-e-registrar-acesso-não-autorizado)
- **Status canônico:** `canonical`

#### RNF02 — Imutabilidade e correção versionada

- **Descrição:** Registros de cuidado não são sobrescritos nem apagados; correções geram novo registro vinculado ao original, preservando autoria, data/hora e histórico.
- **Issue de origem:** #82
- **Responsável registrado:** Kauã
- **User Stories vinculadas:** [US-034](#us-034--corrigir-registro-sem-apagar-original)
- **Status canônico:** `canonical`

#### RNF03 — Trilha de auditoria rastreável e preservada

- **Descrição:** Operações relevantes produzem trilha de auditoria preservada e rastreável; influencia RF29/US-033 sem se tornar segunda origem.
- **Issue de origem:** #36
- **Responsável registrado:** Kauã
- **User Stories vinculadas:** — (requisito transversal, sem US própria)
- **Status canônico:** `canonical_transversal`
- **Caráter transversal:** RNF03 influencia outras histórias e critérios, mas **não** é origem de nenhuma US.

Detalhamento complementar do RNF02: [RNF02_IMUTABILIDADE_E_CORRECAO.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/RNF02_IMUTABILIDADE_E_CORRECAO.md).

## 13. User Stories

Transcrição fiel das 36 User Stories de [USER_STORIES_INDEX.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml) e de seus critérios de aceite. Cada US tem **exatamente um requisito de origem** (`origin_requirement`).

**Critérios de aceite:**

- [ACCEPTANCE_CRITERIA.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml) registra a aprovação: `status: canonical_approved`, `approval: explicit_human_project_approval`, P01/#73, de 2026-09-15.
- Ele define que os critérios aprovados são exatamente os de US-001–US-036 do snapshot [ACCEPTANCE_CRITERIA_DRAFT.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA_DRAFT.yaml) no commit `8cdb03f`.
- O nome "DRAFT" e o `status: pending_human_review` do arquivo são históricos.
- **Conferência desta rodada:** os critérios do arquivo atual são idênticos aos do snapshot `8cdb03f`, nas 36 US.
- Os critérios abaixo foram copiados literalmente, de forma automatizada, sem alteração de redação.

**Referências citadas no snapshot:** o campo `source` de cada US no snapshot lista primeiro a origem e depois as regras e requisitos transversais em que os critérios se apoiam (RN, RNF, N, RF13). Essas referências são reproduzidas como estão e **não** constituem segunda origem.

**Telas:** reproduzidas do campo `screens` do índice. US-012 e US-013 não têm telas registradas, e nenhuma tela foi inferida.

### 13.1 Visão geral

| US | Título | Origem | Responsável | Telas | Critérios |
|---|---|---|---|---|---|
| [US-001](#us-001--cadastrar-conta) | Cadastrar conta | RF01 | David | T02 | 3 |
| [US-002](#us-002--entrar) | Entrar | RF02 | David | T01 | 3 |
| [US-003](#us-003--cadastrar-pessoa-idosa) | Cadastrar pessoa idosa | RF03 | David | T12 | 3 |
| [US-004](#us-004--atualizar-perfil) | Atualizar perfil | RF03 | David | T12 | 3 |
| [US-005](#us-005--vincular-membro) | Vincular membro | RF04 | David | T13 | 3 |
| [US-006](#us-006--desvincular-membro) | Desvincular membro | RF04 | David | T13 | 3 |
| [US-007](#us-007--gerenciar-papéis-acumuláveis) | Gerenciar papéis acumuláveis | RF05 | David | T13 | 4 |
| [US-008](#us-008--criaralterarcancelar-plantão) | Criar/alterar/cancelar plantão | RF06 | Ruan | T04 | 4 |
| [US-009](#us-009--consultar-escala-calendário) | Consultar escala calendário | RF07 | Ruan | T04, T03 | 3 |
| [US-010](#us-010--consultar-detalheshistórico-de-um-dia) | Consultar detalhes/histórico de um dia | RF07 | Henrique | T05 | 3 |
| [US-011](#us-011--atribuir-plantonista) | Atribuir plantonista | RF08 | Ruan | T04, T13 | 4 |
| [US-012](#us-012--solicitar-troca) | Solicitar troca | RF09 | Ruan | — | 3 |
| [US-013](#us-013--responder-troca) | Responder troca | RF09 | Ruan | — | 3 |
| [US-014](#us-014--receber-avisos-de-mudanças-no-plantão) | Receber avisos de mudanças no plantão | RF10 | Ruan | T04 | 4 |
| [US-015](#us-015--registrar-ocorrência-no-diário) | Registrar ocorrência no diário | RF11 | Kauã | T06 | 4 |
| [US-016](#us-016--consultar-histórico) | Consultar histórico | RF12 | Henrique | T07 | 3 |
| [US-017](#us-017--cadastrar-medicamento) | Cadastrar medicamento | RF14 | Henrique | T08 | 3 |
| [US-018](#us-018--registrar-posologiahorários) | Registrar posologia/horários | RF15 | Henrique | T08 | 3 |
| [US-019](#us-019--registrar-administração-de-medicamento) | Registrar administração de medicamento | RF16 | Henrique | T08, T05 | 4 |
| [US-020](#us-020--receber-lembrete-obrigatório) | Receber lembrete obrigatório | RF17 | Henrique | T03, T08, T09 | 4 |
| [US-021](#us-021--registrar-sintomaintercorrência) | Registrar sintoma/intercorrência | RF18 | Henrique | T06, T05 | 4 |
| [US-022](#us-022--registrar-consultarecomendação) | Registrar consulta/recomendação | RF19 | Henrique | T10 | 3 |
| [US-023](#us-023--registrar-compromisso) | Registrar compromisso | RF20 | Ruan | T11, T05 | 3 |
| [US-024](#us-024--criaratribuir-tarefa) | Criar/atribuir tarefa | RF21 | Ruan | T09 | 4 |
| [US-025](#us-025--concluir-tarefa) | Concluir tarefa | RF21 | Ruan | T09, T05 | 3 |
| [US-026](#us-026--manter-contatos-importantes) | Manter contatos importantes | RF22 | David | T14 | 3 |
| [US-027](#us-027--anexar-documentoimagem) | Anexar documento/imagem | RF23 | Henrique | T06, T10 | 3 |
| [US-028](#us-028--consultar-informações-de-emergência) | Consultar informações de emergência | RF24 | David | T15 | 3 |
| [US-029](#us-029--receber-notificação-de-cuidado-realizado) | Receber notificação de cuidado realizado | RF25 | Kauã | T03 | 4 |
| [US-030](#us-030--receber-alerta-de-atraso-após-15-min) | Receber alerta de atraso após 15 min | RF26 | Kauã | T03, T05, T09 | 4 |
| [US-031](#us-031--configurar-notificações-opcionais) | Configurar notificações opcionais | RF27 | Kauã | T16 | 3 |
| [US-032](#us-032--exportar-históricos-csv) | Exportar históricos CSV | RF28 | Kauã | T07 | 4 |
| [US-033](#us-033--consultar-log-de-auditoria) | Consultar log de auditoria | RF29 | Kauã | T17 | 4 |
| [US-034](#us-034--corrigir-registro-sem-apagar-original) | Corrigir registro sem apagar original | RNF02 | Kauã | T06, T07 | 4 |
| [US-035](#us-035--bloquear-e-registrar-acesso-não-autorizado) | Bloquear e registrar acesso não autorizado | RNF01 | Kauã | T17 | 4 |
| [US-036](#us-036--acessar-informações-do-próprio-cuidado) | Acessar informações do próprio cuidado | RF30 | David | T01, T02, T12 | 5 |

Total: 36 User Stories e 125 critérios de aceite aprovados.

### 13.2 Especificação

#### US-001 — Cadastrar conta

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero cadastrar uma conta de acesso para utilizar o aplicativo conforme minhas permissões.
- **Requisito de origem (único):** RF01 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF01
- **Issue:** #37
- **Responsável registrado:** David
- **Telas registradas:** T02
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue cadastrar uma conta de acesso por T02.
2. A conta criada passa a utilizar a autenticação comum do aplicativo e não recebe acesso além das permissões atribuídas ao usuário.
3. O cadastro da conta não pode, por si só, conceder papel ou permissão não autorizada.

#### US-002 — Entrar

- **Ator:** usuário cadastrado
- **Enunciado:** Como usuário cadastrado, quero entrar no aplicativo para acessar os recursos permitidos da rede de cuidado.
- **Requisito de origem (único):** RF02 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF01
- **Issue:** #38
- **Responsável registrado:** David
- **Telas registradas:** T01
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário cadastrado consegue autenticar-se por T01.
2. Após autenticação válida, o usuário acessa somente os recursos permitidos para sua categoria, papéis e contexto.
3. Uma autenticação inválida ou sem autorização não concede acesso aos recursos protegidos.

#### US-003 — Cadastrar pessoa idosa

- **Ator:** Familiar Principal
- **Enunciado:** Como Familiar Principal, quero cadastrar a pessoa idosa para criar o contexto de cuidado da rede.
- **Requisito de origem (único):** RF03 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-001
- **Issue:** #39
- **Responsável registrado:** David
- **Telas registradas:** T12
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. O Familiar Principal consegue cadastrar a Pessoa Idosa em T12.
2. O perfil cadastrado passa a representar o contexto de cuidado ao qual a rede será vinculada.
3. A operação respeita a regra de existir exatamente um Familiar Principal ativo por rede.

#### US-004 — Atualizar perfil

- **Ator:** Familiar Principal
- **Enunciado:** Como Familiar Principal, quero atualizar o perfil da pessoa idosa para manter seus dados atuais.
- **Requisito de origem (único):** RF03 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF01
- **Issue:** #40
- **Responsável registrado:** David
- **Telas registradas:** T12
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. O Familiar Principal consegue atualizar os dados do perfil da Pessoa Idosa em T12.
2. Após a atualização, as consultas ao perfil refletem os dados atuais autorizados.
3. A atualização permanece sujeita ao controle de acesso do perfil correspondente.

#### US-005 — Vincular membro

- **Ator:** Familiar Principal
- **Enunciado:** Como Familiar Principal, quero vincular um membro à rede para que ele participe do cuidado conforme suas permissões.
- **Requisito de origem (único):** RF04 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-001, RN-002, RN-004
- **Issue:** #41
- **Responsável registrado:** David
- **Telas registradas:** T13
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. O Familiar Principal consegue vincular um membro à rede em T13.
2. O membro vinculado passa a integrar a rede com as permissões decorrentes de sua categoria/papéis e das restrições aplicáveis.
3. A vinculação não pode violar a existência de exatamente um Familiar Principal ativo nem misturar Profissional da Saúde com papéis familiares.

#### US-006 — Desvincular membro

- **Ator:** Familiar Principal
- **Enunciado:** Como Familiar Principal, quero desvincular um membro para retirar seu acesso futuro sem apagar seu histórico anterior.
- **Requisito de origem (único):** RF04 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF01, RN-008
- **Issue:** #42
- **Responsável registrado:** David
- **Telas registradas:** T13
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. O Familiar Principal consegue desvincular um membro da rede em T13.
2. Após o desvínculo, o membro deixa de possuir acesso futuro derivado daquele vínculo.
3. O desvínculo não apaga o histórico anterior de operações/registros associados ao membro.

#### US-007 — Gerenciar papéis acumuláveis

- **Ator:** Familiar Principal
- **Enunciado:** Como Familiar Principal, quero gerenciar os papéis familiares para controlar responsabilidades e permissões.
- **Requisito de origem (único):** RF05 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-001, RN-002
- **Issue:** #43
- **Responsável registrado:** David
- **Telas registradas:** T13
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. O Familiar Principal consegue gerenciar os papéis familiares acumuláveis em T13.
2. A permissão efetiva de papéis acumulados corresponde à união das permissões positivas, preservadas as restrições explícitas e condições contextuais.
3. Deve permanecer exatamente um Familiar Principal ativo; transferência de Principal é atômica.
4. Papéis acumulados não geram notificações duplicadas para a mesma pessoa pelo mesmo evento.

#### US-008 — Criar/alterar/cancelar plantão

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero criar, alterar ou cancelar um plantão para manter a escala atualizada.
- **Requisito de origem (único):** RF06 (`origin_status: confirmed`)
- **Issue:** #44
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** T04
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue criar um plantão em T04.
2. Um usuário autorizado consegue alterar um plantão existente em T04.
3. Um usuário autorizado consegue cancelar um plantão em T04.
4. A escala consultada passa a refletir a operação realizada.

#### US-009 — Consultar escala calendário

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero consultar a escala por calendário para visualizar os responsáveis por período.
- **Requisito de origem (único):** RF07 (`origin_status: confirmed`)
- **Issue:** #45
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** T04, T03
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue consultar a escala em visualização de calendário.
2. A consulta permite identificar os responsáveis pelos períodos apresentados.
3. A visualização respeita somente os dados de cuidado aos quais o usuário possui acesso.

#### US-010 — Consultar detalhes/histórico de um dia

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero consultar os detalhes de um dia para verificar plantões, cuidados planejados e execuções.
- **Requisito de origem (único):** RF07 (`origin_status: confirmed`)
- **Issue:** #46
- **Responsável registrado:** Henrique
- **Telas registradas:** T05
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue abrir o detalhamento de um dia em T05.
2. O dia consultado apresenta os plantões, cuidados planejados e execuções correspondentes que estejam autorizados ao usuário.
3. A consulta não concede permissão de escrita além daquela definida pelas regras de negócio.

#### US-011 — Atribuir plantonista

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero atribuir um responsável a um plantão para definir quem ficará responsável naquele intervalo.
- **Requisito de origem (único):** RF08 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-003, RN-004
- **Issue:** #47
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** T04, T13
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue atribuir um responsável a um plantão.
2. A atribuição fica associada ao intervalo do plantão correspondente.
3. Quando o intervalo estiver ativo, o responsável elegível ocupa temporariamente a condição de Plantonista Atual; a condição termina com o intervalo.
4. Profissional da Saúde permanece categoria independente de papéis familiares mesmo quando ocupa a condição de Plantonista Atual.

#### US-012 — Solicitar troca

- **Ator:** usuário vinculado
- **Enunciado:** Como usuário vinculado, quero solicitar uma troca de plantão para reorganizar uma responsabilidade atribuída.
- **Requisito de origem (único):** RF09 (`origin_status: confirmed`)
- **Issue:** #48
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** — (nenhuma tela registrada na fonte)
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário vinculado consegue solicitar troca de uma responsabilidade de plantão.
2. A solicitação permanece vinculada ao plantão/responsabilidade que se pretende reorganizar.
3. A solicitação pode ser posteriormente respondida pelo fluxo da US-013.

#### US-013 — Responder troca

- **Ator:** usuário envolvido
- **Enunciado:** Como usuário envolvido, quero aceitar ou recusar uma troca para confirmar a nova organização do plantão.
- **Requisito de origem (único):** RF09 (`origin_status: confirmed`)
- **Issue:** #49
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** — (nenhuma tela registrada na fonte)
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário envolvido consegue aceitar uma solicitação de troca.
2. Um usuário envolvido consegue recusar uma solicitação de troca.
3. Quando aceita, a organização do plantão passa a refletir a troca; quando recusada, a troca solicitada não é aplicada.

#### US-014 — Receber avisos de mudanças no plantão

- **Ator:** usuário afetado
- **Enunciado:** Como usuário afetado, quero ser avisado de mudanças no plantão para saber que minha escala foi alterada.
- **Requisito de origem (único):** RF10 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** N01
- **Issue:** #50
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** T04
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Atribuição, alteração, cancelamento ou troca de plantão dispara N01.
2. O usuário afetado e o Familiar Principal recebem N01 obrigatoriamente.
3. A notificação usa feedback transitório global no AppShell, sem criar Central de Notificações.
4. Quando houver ação de navegação, ela abre T04 no contexto correspondente.

#### US-015 — Registrar ocorrência no diário

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero registrar uma ocorrência no Diário de Cuidados para compartilhar informação relevante com a rede.
- **Requisito de origem (único):** RF11 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RF13, RN-005, RN-010
- **Issue:** #51
- **Responsável registrado:** Kauã
- **Telas registradas:** T06
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário com permissão efetiva de escrita consegue registrar uma ocorrência em T06.
2. O registro preserva autoria e data/hora.
3. Após criado, o registro não é apagado, sobrescrito nem alterado diretamente para correção.
4. Correções posteriores, quando permitidas, seguem RN-006/US-034.

#### US-016 — Consultar histórico

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero consultar o histórico de cuidados para acompanhar os registros ao longo do tempo.
- **Requisito de origem (único):** RF12 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-005, RN-006
- **Issue:** #52
- **Responsável registrado:** Henrique
- **Telas registradas:** T07
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue consultar o histórico de cuidados em T07.
2. A consulta apresenta registros autorizados ao longo do tempo sem alterar o conteúdo histórico.
3. Quando houver correção versionada, o original permanece preservado e a correção vinculada pode ser identificada no histórico.

#### US-017 — Cadastrar medicamento

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero cadastrar um medicamento para incluí-lo na rotina de cuidado.
- **Requisito de origem (único):** RF14 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-010
- **Issue:** #53
- **Responsável registrado:** Henrique
- **Telas registradas:** T08
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário com permissão efetiva consegue cadastrar um medicamento em T08.
2. O medicamento cadastrado passa a integrar a informação de medicação do cuidado correspondente.
3. A operação permanece sujeita ao escopo de escrita autorizado para o usuário.

#### US-018 — Registrar posologia/horários

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero registrar posologia e horários para planejar corretamente a administração do medicamento.
- **Requisito de origem (único):** RF15 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-010
- **Issue:** #54
- **Responsável registrado:** Henrique
- **Telas registradas:** T08
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário com permissão efetiva consegue registrar posologia de um medicamento.
2. Um usuário com permissão efetiva consegue registrar os horários associados ao medicamento.
3. Posologia e horários permanecem associados ao contexto do medicamento correspondente.

#### US-019 — Registrar administração de medicamento

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero registrar uma administração de medicamento para manter o histórico real do cuidado.
- **Requisito de origem (único):** RF16 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RF13, RN-005, RN-010
- **Issue:** #55
- **Responsável registrado:** Henrique
- **Telas registradas:** T08, T05
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário com permissão efetiva consegue registrar uma administração de medicamento.
2. O registro preserva autoria e data/hora.
3. A administração registrada passa a compor o histórico autorizado do cuidado.
4. O registro criado permanece imutável, admitindo somente correção versionada quando aplicável.

#### US-020 — Receber lembrete obrigatório

- **Ator:** usuário que ocupa a condição de Plantonista Atual
- **Enunciado:** Como usuário que ocupa a condição de Plantonista Atual, quero receber lembrete de cuidado programado para realizá-lo no horário previsto.
- **Requisito de origem (único):** RF17 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** N02, RN-003
- **Issue:** #56
- **Responsável registrado:** Henrique
- **Telas registradas:** T03, T08, T09
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. N02 dispara no horário previsto do cuidado programado.
2. Somente o usuário que estiver ocupando a condição de Plantonista Atual naquele momento recebe N02.
3. N02 é obrigatória e não pode ser desativada.
4. Quando houver ação de navegação, ela abre T05 no cuidado programado correspondente.

#### US-021 — Registrar sintoma/intercorrência

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero registrar sintoma/intercorrência para manter a rede informada.
- **Requisito de origem (único):** RF18 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RF13, RN-005
- **Issue:** #57
- **Responsável registrado:** Henrique
- **Telas registradas:** T06, T05
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário com permissão efetiva consegue registrar sintoma/intercorrência.
2. O registro preserva autoria e data/hora e passa a integrar o histórico autorizado do cuidado.
3. Sintomas/intercorrências espontâneas não são classificados como atrasados apenas por não possuírem registro em horário programado.
4. O registro permanece imutável após criação, sujeito a correção versionada quando aplicável.

#### US-022 — Registrar consulta/recomendação

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero registrar consultas e recomendações para preservar orientações relevantes.
- **Requisito de origem (único):** RF19 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RF13, RN-005
- **Issue:** #58
- **Responsável registrado:** Henrique
- **Telas registradas:** T10
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário com permissão efetiva consegue registrar consulta ou recomendação em T10.
2. O registro preserva autoria e data/hora.
3. A consulta/recomendação registrada permanece disponível no histórico/contexto autorizado sem sobrescrita direta.

#### US-023 — Registrar compromisso

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero registrar um compromisso para mantê-lo visível na rotina.
- **Requisito de origem (único):** RF20 (`origin_status: confirmed`)
- **Issue:** #59
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** T11, T05
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue registrar um compromisso.
2. O compromisso registrado passa a ficar visível na rotina autorizada em T11 e nos contextos de dia aplicáveis.
3. A operação não concede ao usuário permissões além das previstas para seu contexto.

#### US-024 — Criar/atribuir tarefa

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero criar e atribuir uma tarefa para organizar ações de cuidado.
- **Requisito de origem (único):** RF21 (`origin_status: confirmed`)
- **Issue:** #60
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** T09
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue criar uma tarefa em T09.
2. Um usuário autorizado consegue atribuir a tarefa a um responsável elegível.
3. A tarefa criada passa a ficar visível na organização de cuidados com o responsável atribuído.
4. A conclusão da tarefa é tratada separadamente pela US-025.

#### US-025 — Concluir tarefa

- **Ator:** usuário responsável
- **Enunciado:** Como usuário responsável, quero registrar uma tarefa como concluída para atualizar o histórico.
- **Requisito de origem (único):** RF21 (`origin_status: confirmed`)
- **Issue:** #61
- **Responsável registrado:** Ruan (registrado na fonte como "Rhuan")
- **Telas registradas:** T09, T05
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. O usuário responsável consegue registrar uma tarefa como concluída.
2. Após a conclusão, o estado da tarefa reflete que ela foi concluída.
3. A conclusão passa a compor o histórico/contexto de cuidado correspondente.

#### US-026 — Manter contatos importantes

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero consultar e manter contatos importantes para encontrá-los rapidamente.
- **Requisito de origem (único):** RF22 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF01
- **Issue:** #62
- **Responsável registrado:** David
- **Telas registradas:** T14
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue consultar contatos importantes em T14.
2. Um usuário com permissão de manutenção consegue incluir/alterar contatos importantes conforme seu contexto autorizado.
3. A consulta e manutenção permanecem restritas aos contatos da Pessoa Idosa/rede à qual o usuário possui acesso.

#### US-027 — Anexar documento/imagem

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero anexar documento/imagem a um registro compatível para preservar informação contextual.
- **Requisito de origem (único):** RF23 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF01
- **Issue:** #63
- **Responsável registrado:** Henrique
- **Telas registradas:** T06, T10
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário com permissão efetiva consegue anexar documento ou imagem a um registro compatível.
2. O anexo permanece associado ao registro ao qual foi incluído.
3. O acesso ao anexo segue as mesmas restrições de autorização do registro/contexto correspondente.

#### US-028 — Consultar informações de emergência

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero consultar informações de emergência para agir rapidamente quando necessário.
- **Requisito de origem (único):** RF24 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF01
- **Issue:** #64
- **Responsável registrado:** David
- **Telas registradas:** T15
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue consultar as informações de emergência em T15.
2. A consulta apresenta somente as informações de emergência autorizadas para a Pessoa Idosa correspondente.
3. A consulta não amplia permissões de alteração ou administração.

#### US-029 — Receber notificação de cuidado realizado

- **Ator:** membro elegível
- **Enunciado:** Como membro elegível, quero ser avisado quando um cuidado for registrado para acompanhar a execução da rotina.
- **Requisito de origem (único):** RF25 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** N03
- **Issue:** #65
- **Responsável registrado:** Kauã
- **Telas registradas:** T03
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Quando um cuidado é registrado como realizado, N03 é disparada.
2. O Familiar Principal recebe N03 obrigatoriamente; demais usuários elegíveis recebem conforme configuração permitida.
3. N03 usa feedback transitório global no AppShell, sem criar Central de Notificações.
4. Quando houver ação de navegação, ela abre T05 ou T07 conforme o registro apresentado.

#### US-030 — Receber alerta de atraso após 15 min

- **Ator:** membro elegível
- **Enunciado:** Como membro elegível, quero receber alerta quando um cuidado programado permanecer sem registro após 15 minutos para verificar a situação.
- **Requisito de origem (único):** RF26 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** N04
- **Issue:** #66
- **Responsável registrado:** Kauã
- **Telas registradas:** T03, T05, T09
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. N04 dispara quando uma ação programada com horário permanece sem registro após 15 minutos.
2. O Familiar Principal recebe N04 obrigatoriamente; demais usuários elegíveis recebem conforme configuração permitida.
3. Ausência de registro não é tratada como prova de que o cuidado não ocorreu e sintomas/intercorrências espontâneas não são classificados como atraso.
4. N04 usa feedback transitório global e, quando acionável, abre T05; o atraso pode também aparecer como resumo operacional em T03.

#### US-031 — Configurar notificações opcionais

- **Ator:** usuário autorizado
- **Enunciado:** Como usuário autorizado, quero configurar notificações opcionais para controlar alertas não obrigatórios.
- **Requisito de origem (único):** RF27 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** N01, N02, N03, N04
- **Issue:** #67
- **Responsável registrado:** Kauã
- **Telas registradas:** T16
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um usuário autorizado consegue configurar em T16 apenas as notificações definidas como opcionais para seu contexto.
2. A configuração não permite desativar entregas obrigatórias de N01-N04 aplicáveis ao usuário.
3. Alterar uma preferência opcional não cria nova área de notificações nem histórico próprio de notificações.

#### US-032 — Exportar históricos CSV

- **Ator:** Familiar Principal
- **Enunciado:** Como Familiar Principal, quero exportar um histórico autorizado em CSV para utilizar os dados permitidos fora do aplicativo.
- **Requisito de origem (único):** RF28 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-008, RN-011
- **Issue:** #68
- **Responsável registrado:** Kauã
- **Telas registradas:** T07
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Somente o Familiar Principal consegue iniciar exportação CSV na primeira versão.
2. A exportação ocorre em T07 e contém somente o histórico autorizado da Pessoa Idosa selecionada.
3. A operação de exportação é registrada na trilha de auditoria.
4. Apoio, Emergência, Profissional da Saúde e Pessoa Idosa não recebem permissão de exportação CSV na primeira versão.

#### US-033 — Consultar log de auditoria

- **Ator:** Familiar Principal autorizado
- **Enunciado:** Como Familiar Principal autorizado, quero consultar o log de auditoria para verificar operações realizadas na rede.
- **Requisito de origem (único):** RF29 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF03, RN-008
- **Issue:** #69
- **Responsável registrado:** Kauã
- **Telas registradas:** T17
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Um Familiar Principal autorizado consegue consultar o log de auditoria em T17.
2. A consulta respeita o escopo de dados autorizado ao usuário.
3. Eventos auditáveis registram, quando aplicável, usuário, categoria/papéis, Pessoa Idosa, data/hora, operação, recurso e resultado.
4. Exportações CSV e tentativas de acesso negadas podem ser verificadas na trilha quando registradas conforme as regras canônicas.

#### US-034 — Corrigir registro sem apagar original

- **Ator:** usuário com permissão efetiva para o tipo de registro
- **Enunciado:** Como usuário com permissão efetiva para o tipo de registro, quero registrar uma correção vinculada para corrigir informação sem apagar o original.
- **Requisito de origem (único):** RNF02 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RN-005, RN-006
- **Issue:** #70
- **Responsável registrado:** Kauã
- **Telas registradas:** T06, T07
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Somente usuário com permissão efetiva atual para produzir o mesmo tipo de registro consegue criar uma correção.
2. A correção cria novo registro vinculado ao original e não apaga, sobrescreve ou altera diretamente o original.
3. A correção preserva autoria, data/hora e histórico das versões.
4. Permissão apenas de leitura não concede permissão de correção.

#### US-035 — Bloquear e registrar acesso não autorizado

- **Ator:** responsável pela segurança da rede
- **Enunciado:** Como responsável pela segurança da rede, quero que acessos não autorizados sejam bloqueados e registrados para proteger os dados.
- **Requisito de origem (único):** RNF01 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF03, RN-007, RN-008
- **Issue:** #71
- **Responsável registrado:** Kauã
- **Telas registradas:** T17
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. Uma tentativa de acesso não autorizada é bloqueada antes de conceder acesso ao recurso protegido.
2. A tentativa negada é registrada na trilha de auditoria.
3. O evento de auditoria registra os campos aplicáveis definidos por RN-008, incluindo o resultado da operação.
4. O bloqueio não expõe ao usuário não autorizado dados sensíveis do recurso protegido.

#### US-036 — Acessar informações do próprio cuidado

- **Ator:** Pessoa Idosa
- **Enunciado:** Como Pessoa Idosa, quero acessar as informações relacionadas ao meu cuidado para acompanhar minha rotina e a rede responsável por mim sem alterar os registros existentes.
- **Requisito de origem (único):** RF30 (`origin_status: confirmed`)
- **Referências citadas no snapshot dos critérios (não são origem):** RNF01, RNF03, RN-009
- **Issue:** #72
- **Responsável registrado:** David
- **Telas registradas:** T01, T02, T12
- **Status:** conteúdo `complete`; critérios `approved`

**Critérios de aceite aprovados (P01/#73):**

1. A Pessoa Idosa utiliza a mesma autenticação do aplicativo com conta vinculada ao próprio perfil.
2. Após autenticada, consegue consultar somente o próprio cuidado nas superfícies T03-T15 autorizadas; T16 e T17 não ficam disponíveis nesse modo.
3. Ações de criação, correção, conclusão, edição, administração da rede/plantões/tarefas e exportação CSV permanecem indisponíveis.
4. Tentativas diretas de atingir recurso/rota não autorizada são bloqueadas e registradas conforme RNF01/RNF03.
5. A Pessoa Idosa não recebe papéis familiares, não é Plantonista Atual e não obtém acesso a dados de outra Pessoa Idosa por meio da própria conta.

### 13.3 Critérios complementares candidatos (Rodada 4P.2)

> **Separados da baseline.** A baseline continua com **125 critérios aprovados** em US-001–US-036 (P01/#73). Os critérios abaixo foram **autorizados individualmente pelo usuário** (D-02, D-08, DC-01) e integrados como **candidatos** ao bloco `complementary_criteria` de `docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml`. Não são aprovação coletiva nem validação da cliente.

| ID | US | Critério candidato | Regra |
|---|---|---|---|
| CC-01 | US-012 | O solicitante consegue cancelar a própria solicitação enquanto ela estiver pendente e o plantão não estiver encerrado; o plantão não é alterado | RC-01 |
| CC-02 | US-013 | Uma solicitação cuja versão do plantão deixou de ser válida, cujo plantão foi cancelado ou cujo plantão atingiu o horário final é invalidada e não pode mais ser aceita nem recusada; quem tentar responder recebe o resultado da invalidação | RC-02 |
| CC-03 | US-012 | Só o responsável designado do plantão pode solicitar a troca, indicando um destinatário com vínculo ativo na mesma rede | RC-07 |

**Contagem:** baseline de 125 aprovados + 3 candidatos = 128 na versão candidata à entrega, com a distinção preservada.

## 14. Prototipagem

Este capítulo apresenta o protótipo a partir do **snapshot versionado** no repositório. Ao longo do texto, distinguem-se quatro naturezas de informação:

- **Capturado:** existe como imagem PNG no snapshot de 2026-10-09.
- **Documentado:** descrito como estrutura ou comportamento no catálogo, no Site Map ou no arquivo de integridade, sem captura própria no snapshot.
- **TARGET:** arquitetura de navegação alvo declarada no Site Map.
- **Pendente de validação:** depende de conferência no Figma atual, que **não** foi acessado nesta rodada.

### 14.1 Arquivo e página do protótipo

- **Arquivo Figma:** `tcyj2fkTXei2CJbqaRxqCp`.
- **Página canônica:** `Fluxo Final` (`5926:1014`), [link de referência](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1014).
- **Owner pages:** as páginas por integrante (`david`, `rhuan`, `henrique`, `kaua`) e os frames `LEGADO —` são histórico ou fonte de migração, e não base do protótipo ([catálogo](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md)).
- **Figma ao vivo:** o arquivo não foi acessado nesta rodada. As informações abaixo vêm de fontes versionadas.

### 14.2 Snapshot versionado

| Item | Valor ([README do snapshot](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/README.md) e [índice JSON](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/SCREENSHOTS_INDEX.json)) |
|---|---|
| Data da captura | 2026-10-09 |
| Origem | Exportação direta dos frames canônicos da página `Fluxo Final` |
| Conteúdo | 17 baselines (T01–T17) e 9 estados críticos, 26 PNGs |
| Resolução de referência | 390×844 px |
| Finalidade registrada | `frozen_canonical_reference_for_github_only_codex` |

**Limitações declaradas pela própria fonte:**

- O snapshot é **estático**. Não captura todas as variações de estado, as transições e interações, os assets vetoriais, as bibliotecas ou a árvore editável do Figma.
- As imagens **não** autorizam funcionalidades nem medem propriedades exatas (radius, elevation, reações de navegação).
- Os dois estados da Pessoa Idosa exemplificam o modo somente leitura, mas não representam as 13 telas read-only.

**Limitações adicionais desta documentação:**

- O snapshot é de 2026-10-09. Correções visuais posteriores, como as do PR #127 (**não mesclado**), não estão refletidas nele.
- A conferência entre o snapshot e o Figma atual foi feita na Rodada 4L ([seção 14.7](#147-conferência-do-protótipo-com-o-figma-atual-rodada-4l)).

**No pacote acadêmico (Rodada 4K):** os 26 PNG do snapshot foram copiados, com SHA-256 idêntico, para [`img/prototipo/`](img/prototipo/), e o Site Map do Figma (frame `5003:42`) foi exportado para [`img/sitemap/`](img/sitemap/SiteMap_5003-42.png). As versões atuais e as variantes corrigidas estão descritas na seção 14.7. Detalhes em [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md).

![Site Map — Figma 5003:42](img/sitemap/SiteMap_5003-42.png)

**L16 resolvida com evidência na Rodada 4L:** ver a seção 14.7.

### 14.3 Telas, estados, elementos e notificações

Conforme as regras de leitura do [catálogo](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md) e do [Site Map](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SITEMAP.md):

| Conceito | Identificação | Significado |
|---|---|---|
| Tela | `T##` | Tela principal do Site Map (T01–T17). |
| Estado | `Txx / Estado` | Variação da mesma tela: `STATE = PAGE BASE + DELTA MÍNIMO`. Estado não é tela nova. |
| Elemento | `E##` | Ação ou elemento transversal (por exemplo, E03–E07 de plantão e troca na T04). Não é tela nova. |
| Notificação | `N##` | Evento de notificação (N01–N04), apresentado como feedback transitório global, sem Central de Notificações. |

Os cadastros operacionais contextuais (T06, T08, T09, T10 e T11) usam **Bottom Sheet**, na estrutura `PAGE BASE + SCRIM + BOTTOM SHEET`. Os formulários antigos em página inteira estão marcados como legado e superados.

### 14.4 Telas T01–T17

Nome e finalidade conforme o catálogo. A coluna "Estados documentados" lista os estados do catálogo, que **não** foram todos capturados. A coluna "Capturado" indica o baseline e os estados críticos presentes no snapshot.

| Tela | Nome | Finalidade (catálogo) | Node baseline | Estados documentados no catálogo | Capturado no snapshot |
|---|---|---|---|---|---|
| T01 | Login | Autentica uma conta válida, incluindo a Pessoa Idosa com conta própria (RF30/US-036). | `5926:1016` | Default, Credenciais inválidas, Loading | [baseline](img/prototipo/T01.png), [T01-CREDENCIAIS-INVALIDAS](img/prototipo/T01-CREDENCIAIS-INVALIDAS.png) |
| T02 | Cadastro de Conta | Cria a conta de acesso. | `5926:1070` | Default, Validation Error, Loading | [baseline](img/prototipo/T02.png) |
| T03 | Home / Visão Geral do Cuidado | Resumo operacional pós-autenticação. | `5926:1151` | Default, Loading, N02, N03, N04 | [baseline](img/prototipo/T03.png), [T03-PESSOA-IDOSA](img/prototipo/T03-PESSOA-IDOSA.png) |
| T04 | Calendário de Cuidados | Organiza e consulta a escala de cuidado/plantões. | `5926:1261` | Semana, Dia | [baseline](img/prototipo/T04.png) |
| T05 | Detalhamento do Dia | Consolida o planejado e o registrado em um dia. | `5926:1420` | Default, Empty, Loading, Atraso, Corrigido, Detalhe | [baseline](img/prototipo/T05.png) |
| T06 | Diário de Cuidados | Linha cronológica de ocorrências/registros de cuidado. | `5926:1542` | Normal, Empty, Loading, Success; overlays de novo registro e de validação | [baseline](img/prototipo/T06.png), [T06-NOVO-REGISTRO](img/prototipo/T06-NOVO-REGISTRO.png) |
| T07 | Histórico de Cuidados | Consulta o histórico preservado, abre detalhes, permite correção vinculada e exportação CSV contextual. | `5926:1712` | Default, Empty, Loading, Detalhe (E11), Correção (E12), Correção concluída, Exportando (E13), Exportação concluída | [baseline](img/prototipo/T07.png) |
| T08 | Medicamentos | Consulta e cadastra medicamentos/rotina. | `5926:1801` | Lista, Empty, Cadastrado; overlays de cadastro e de validação | [baseline](img/prototipo/T08.png), [T08-CADASTRAR-MEDICAMENTO](img/prototipo/T08-CADASTRAR-MEDICAMENTO.png) |
| T09 | Tarefas | Organiza tarefas de cuidado, criação/atribuição e conclusão. | `5926:1886` | Default, Empty, Loading, Tarefa criada, Tarefa concluída (E18); overlays de nova tarefa e de validação | [baseline](img/prototipo/T09.png), [T09-NOVA-TAREFA](img/prototipo/T09-NOVA-TAREFA.png) |
| T10 | Consultas e Recomendações | Registra consultas realizadas, recomendações de saúde e anexos contextuais (E10). | `5926:1993` | Default, Empty, Loading, Success; overlays de novo registro, validação e anexo | [baseline](img/prototipo/T10.png), [T10-NOVO-REGISTRO](img/prototipo/T10-NOVO-REGISTRO.png) |
| T11 | Compromissos | Consulta e registra compromissos planejados relacionados ao cuidado. | `5926:2060` | Default, Empty, Loading, Success; overlays de novo compromisso e de validação | [baseline](img/prototipo/T11.png), [T11-NOVO-COMPROMISSO](img/prototipo/T11-NOVO-COMPROMISSO.png) |
| T12 | Perfil da Pessoa Idosa | Cadastra, visualiza e edita o perfil da pessoa idosa; é ponto de configuração do acesso próprio da Pessoa Idosa (RF30/US-036). | `5926:2126` | Visualização, Cadastro, Edição, Success, Validation Error; acesso da Pessoa Idosa: não configurado, convite, convite enviado, ativo | [baseline](img/prototipo/T12.png) |
| T13 | Rede de Cuidado | Gerencia membros, papéis familiares acumuláveis e transferência do Familiar Principal. | `5926:2160` | Default, Loading, Vincular (E22), Validation Error, Vínculo concluído, Gerenciar papéis (E24), Papéis atualizados, Transferir Principal (E25), Transferência concluída, Desvincular (E23), Desvinculado | [baseline](img/prototipo/T13.png), [T13-PESSOA-IDOSA](img/prototipo/T13-PESSOA-IDOSA.png) |
| T14 | Contatos Importantes | — (o catálogo não traz descrição textual; registra US-026/RF22 e os estados) | `5926:2229` | Default, Empty, Loading, Success, Adicionar, Validation Error, Editar, Alteração salva | [baseline](img/prototipo/T14.png) |
| T15 | Informações de Emergência | Consulta rápida, não é área de edição livre. | `5926:2278` | Default, Loading, Empty | [baseline](img/prototipo/T15.png) |
| T16 | Preferências de Notificações | Configura somente notificações opcionais; eventos obrigatórios não podem ser desligados. | `5926:2310` | Default, Alteração salva | [baseline](img/prototipo/T16.png) |
| T17 | Auditoria | Exibe trilha de auditoria autorizada e representa bloqueio de acesso não autorizado. | `5926:2379` | Default, Loading, Empty, Detalhe, Forbidden (E27) | [baseline](img/prototipo/T17.png), [T17-ACESSO-NEGADO](img/prototipo/T17-ACESSO-NEGADO.png) |

O índice JSON usa títulos ligeiramente diferentes em dois casos: T02 ("Cadastro de conta") e T03 ("Home"). O Site Map abrevia T07 ("Histórico") e T16 ("Preferências"). Adota-se o nome do catálogo.

**Galeria dos baselines capturados (2026-10-09):**

| | | |
|---|---|---|
| ![T01 — Login](img/prototipo/T01.png)<br>T01 — Login | ![T02 — Cadastro de Conta](img/prototipo/T02.png)<br>T02 — Cadastro de Conta | ![T03 — Home / Visão Geral do Cuidado](img/prototipo/T03.png)<br>T03 — Home / Visão Geral do Cuidado |
| ![T04 — Calendário de Cuidados](img/prototipo/T04.png)<br>T04 — Calendário de Cuidados | ![T05 — Detalhamento do Dia](img/prototipo/T05.png)<br>T05 — Detalhamento do Dia | ![T06 — Diário de Cuidados](img/prototipo/T06.png)<br>T06 — Diário de Cuidados |
| ![T07 — Histórico de Cuidados](img/prototipo/T07.png)<br>T07 — Histórico de Cuidados | ![T08 — Medicamentos](img/prototipo/T08.png)<br>T08 — Medicamentos | ![T09 — Tarefas](img/prototipo/T09.png)<br>T09 — Tarefas |
| ![T10 — Consultas e Recomendações](img/prototipo/T10.png)<br>T10 — Consultas e Recomendações | ![T11 — Compromissos](img/prototipo/T11.png)<br>T11 — Compromissos | ![T12 — Perfil da Pessoa Idosa](img/prototipo/T12.png)<br>T12 — Perfil da Pessoa Idosa |
| ![T13 — Rede de Cuidado](img/prototipo/T13.png)<br>T13 — Rede de Cuidado | ![T14 — Contatos Importantes](img/prototipo/T14.png)<br>T14 — Contatos Importantes | ![T15 — Informações de Emergência](img/prototipo/T15.png)<br>T15 — Informações de Emergência |
| ![T16 — Preferências de Notificações](img/prototipo/T16.png)<br>T16 — Preferências de Notificações | ![T17 — Auditoria](img/prototipo/T17.png)<br>T17 — Auditoria |  |

### 14.5 Estados críticos capturados

Os 9 estados abaixo foram escolhidos e exportados no snapshot. Eles **não** cobrem todos os estados documentados no catálogo.

| Estado | Tela | Título (índice JSON) | Node de origem | Imagem |
|---|---|---|---|---|
| `T06-NOVO-REGISTRO` | T06 | Novo registro em Bottom Sheet | `5977:7182` | [PNG](img/prototipo/T06-NOVO-REGISTRO.png) |
| `T08-CADASTRAR-MEDICAMENTO` | T08 | Cadastrar medicamento em Bottom Sheet | `5967:6307` | [PNG](img/prototipo/T08-CADASTRAR-MEDICAMENTO.png) |
| `T09-NOVA-TAREFA` | T09 | Nova tarefa em Bottom Sheet | `5974:6252` | [PNG](img/prototipo/T09-NOVA-TAREFA.png) |
| `T10-NOVO-REGISTRO` | T10 | Nova consulta em Bottom Sheet | `5974:35902` | [PNG](img/prototipo/T10-NOVO-REGISTRO.png) |
| `T11-NOVO-COMPROMISSO` | T11 | Novo compromisso em Bottom Sheet | `5974:36062` | [PNG](img/prototipo/T11-NOVO-COMPROMISSO.png) |
| `T03-PESSOA-IDOSA` | T03 | Home da Pessoa Idosa (somente leitura) | `5948:5317` | [PNG](img/prototipo/T03-PESSOA-IDOSA.png) |
| `T13-PESSOA-IDOSA` | T13 | Rede de Cuidado da Pessoa Idosa (somente leitura) | `5948:6516` | [PNG](img/prototipo/T13-PESSOA-IDOSA.png) |
| `T01-CREDENCIAIS-INVALIDAS` | T01 | Credenciais inválidas | `5926:32076` | [PNG](img/prototipo/T01-CREDENCIAIS-INVALIDAS.png) |
| `T17-ACESSO-NEGADO` | T17 | Acesso negado à auditoria | `5926:37017` | [PNG](img/prototipo/T17-ACESSO-NEGADO.png) |

| | | |
|---|---|---|
| ![Novo registro em Bottom Sheet](img/prototipo/T06-NOVO-REGISTRO.png)<br>`T06-NOVO-REGISTRO` | ![Cadastrar medicamento em Bottom Sheet](img/prototipo/T08-CADASTRAR-MEDICAMENTO.png)<br>`T08-CADASTRAR-MEDICAMENTO` | ![Nova tarefa em Bottom Sheet](img/prototipo/T09-NOVA-TAREFA.png)<br>`T09-NOVA-TAREFA` |
| ![Nova consulta em Bottom Sheet](img/prototipo/T10-NOVO-REGISTRO.png)<br>`T10-NOVO-REGISTRO` | ![Novo compromisso em Bottom Sheet](img/prototipo/T11-NOVO-COMPROMISSO.png)<br>`T11-NOVO-COMPROMISSO` | ![Home da Pessoa Idosa (somente leitura)](img/prototipo/T03-PESSOA-IDOSA.png)<br>`T03-PESSOA-IDOSA` |
| ![Rede de Cuidado da Pessoa Idosa (somente leitura)](img/prototipo/T13-PESSOA-IDOSA.png)<br>`T13-PESSOA-IDOSA` | ![Credenciais inválidas](img/prototipo/T01-CREDENCIAIS-INVALIDAS.png)<br>`T01-CREDENCIAIS-INVALIDAS` | ![Acesso negado à auditoria](img/prototipo/T17-ACESSO-NEGADO.png)<br>`T17-ACESSO-NEGADO` |

### 14.6 Notificações N01–N04 no protótipo

Superfície e destino registrados no [arquivo de integridade](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml) (`approved_notification_states`) e no catálogo (T03, decisão P04/#76):

| Notificação | Tela de apresentação | Node | Destino (integridade) | Destino (catálogo) |
|---|---|---|---|---|
| N01 | — (não registrada) | — | T04 | T04 |
| N02 | T03 | `5941:5280` | T05 | T05 |
| N03 | T03 | `5941:5316` | T07 | T05/T07 |
| N04 | T03 | `5941:5352` | T05, com reflexo operacional em T03 | T05, com resumo possível em T03 |

Os estados N02–N04 da T03 estão **documentados** no catálogo e na integridade, mas **não** fazem parte dos 9 estados capturados no snapshot. O destino de N03 diverge entre as fontes: T07 na integridade e T05/T07 no catálogo. Ver a [seção 15.6](#156-limitações-e-divergências).

### 14.7 Conferência do protótipo com o Figma atual (Rodada 4L)

**Método:** em 28/11/2026, cada um dos 17 frames de tela e dos 9 estados do snapshot foi exportado do Figma (arquivo `tcyj2fkTXei2CJbqaRxqCp`, página `Fluxo Final`, `5926:1014`), só por leitura, no mesmo tamanho de 390×844, e comparado pixel a pixel com a captura de 09/10/2026 (diferença por canal acima de 24). As diferenças foram inspecionadas visualmente. **Nenhum teste de navegação foi executado**; a conferência é visual e estática.

**Resultado:** 11 dos 26 frames estão idênticos ao snapshot. Os outros 15 mudaram só nas fotografias ilustrativas da Pessoa Idosa (avatar e, na T03, uma foto de fundo); não há mudança de texto, estrutura ou componentes visível. As versões atuais dos frames alterados estão em [`img/prototipo/atual-2026-11-28/`](img/prototipo/atual-2026-11-28/); as capturas históricas foram preservadas em `img/prototipo/`.

| ID | Frame (Fluxo Final) | Versão histórica | Versão atual | Alteração observada | Estado de validação |
|---|---|---|---|---|---|
| T01 — Login | [`5926:1016`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1016) | [snapshot 09/10](img/prototipo/T01.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T02 — Cadastro de conta | [`5926:1070`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1070) | [snapshot 09/10](img/prototipo/T02.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T03 — Home | [`5926:1151`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1151) | [snapshot 09/10](img/prototipo/T03.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T03.png) | Foto do cabeçalho substituída e foto de fundo acrescentada atrás dos cartões; textos e estrutura iguais (38440 px) | Conferida; não homologada academicamente |
| T04 — Calendário de Cuidados | [`5926:1261`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1261) | [snapshot 09/10](img/prototipo/T04.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T04.png) | Foto da Pessoa Idosa no cabeçalho substituída (790 px) | Conferida; não homologada academicamente |
| T05 — Detalhamento do Dia | [`5926:1420`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1420) | [snapshot 09/10](img/prototipo/T05.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T06 — Diário de Cuidados | [`5926:1542`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1542) | [snapshot 09/10](img/prototipo/T06.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T06.png) | Foto da Pessoa Idosa no cabeçalho substituída (790 px) | Conferida; não homologada academicamente |
| T07 — Histórico de Cuidados | [`5926:1712`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1712) | [snapshot 09/10](img/prototipo/T07.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T07.png) | Foto da Pessoa Idosa no cabeçalho substituída (790 px) | Conferida; não homologada academicamente |
| T08 — Medicamentos | [`5926:1801`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1801) | [snapshot 09/10](img/prototipo/T08.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T08.png) | Foto da Pessoa Idosa no cabeçalho substituída (790 px) | Conferida; não homologada academicamente |
| T09 — Tarefas | [`5926:1886`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1886) | [snapshot 09/10](img/prototipo/T09.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T09.png) | Foto da Pessoa Idosa no cabeçalho substituída (790 px) | Conferida; não homologada academicamente |
| T10 — Consultas e Recomendações | [`5926:1993`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1993) | [snapshot 09/10](img/prototipo/T10.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T10.png) | Foto da Pessoa Idosa no cabeçalho substituída (790 px) | Conferida; não homologada academicamente |
| T11 — Compromissos | [`5926:2060`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-2060) | [snapshot 09/10](img/prototipo/T11.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T11.png) | Foto da Pessoa Idosa no cabeçalho substituída (790 px) | Conferida; não homologada academicamente |
| T12 — Perfil da Pessoa Idosa | [`5926:2126`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-2126) | [snapshot 09/10](img/prototipo/T12.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T12.png) | Foto de perfil da Pessoa Idosa substituída (5439 px) | Conferida; não homologada academicamente |
| T13 — Rede de Cuidado | [`5926:2160`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-2160) | [snapshot 09/10](img/prototipo/T13.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T13.png) | Foto da Pessoa Idosa no cartão de perfil substituída (1496 px) | Conferida; não homologada academicamente |
| T14 — Contatos Importantes | [`5926:2229`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-2229) | [snapshot 09/10](img/prototipo/T14.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T14.png) | Foto da Pessoa Idosa no cartão de contexto substituída (1237 px) | Conferida; não homologada academicamente |
| T15 — Informações de Emergência | [`5926:2278`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-2278) | [snapshot 09/10](img/prototipo/T15.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T15.png) | Foto da Pessoa Idosa no cartão de contexto substituída (1237 px) | Conferida; não homologada academicamente |
| T16 — Preferências de Notificações | [`5926:2310`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-2310) | [snapshot 09/10](img/prototipo/T16.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T17 — Auditoria | [`5926:2379`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-2379) | [snapshot 09/10](img/prototipo/T17.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T17.png) | Foto da Pessoa Idosa no cartão de contexto substituída (1237 px) | Conferida; não homologada academicamente |
| T06-NOVO-REGISTRO — Novo registro em Bottom Sheet | [`5977:7182`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5977-7182) | [snapshot 09/10](img/prototipo/T06-NOVO-REGISTRO.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T08-CADASTRAR-MEDICAMENTO — Cadastrar medicamento em Bottom Sheet | [`5967:6307`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5967-6307) | [snapshot 09/10](img/prototipo/T08-CADASTRAR-MEDICAMENTO.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T09-NOVA-TAREFA — Nova tarefa em Bottom Sheet | [`5974:6252`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5974-6252) | [snapshot 09/10](img/prototipo/T09-NOVA-TAREFA.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T10-NOVO-REGISTRO — Nova consulta em Bottom Sheet | [`5974:35902`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5974-35902) | [snapshot 09/10](img/prototipo/T10-NOVO-REGISTRO.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T11-NOVO-COMPROMISSO — Novo compromisso em Bottom Sheet | [`5974:36062`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5974-36062) | [snapshot 09/10](img/prototipo/T11-NOVO-COMPROMISSO.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T03-PESSOA-IDOSA — Home da Pessoa Idosa (somente leitura) | [`5948:5317`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5948-5317) | [snapshot 09/10](img/prototipo/T03-PESSOA-IDOSA.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T03-PESSOA-IDOSA.png) | Foto da Pessoa Idosa no cabeçalho substituída (790 px) | Conferida; não homologada academicamente |
| T13-PESSOA-IDOSA — Rede de Cuidado da Pessoa Idosa (somente leitura) | [`5948:6516`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5948-6516) | [snapshot 09/10](img/prototipo/T13-PESSOA-IDOSA.png) | [atual 28/11](img/prototipo/atual-2026-11-28/T13-PESSOA-IDOSA.png) | Foto da Pessoa Idosa no cartão de perfil substituída (1496 px) | Conferida; não homologada academicamente |
| T01-CREDENCIAIS-INVALIDAS — Credenciais inválidas | [`5926:32076`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-32076) | [snapshot 09/10](img/prototipo/T01-CREDENCIAIS-INVALIDAS.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |
| T17-ACESSO-NEGADO — Acesso negado à auditoria | [`5926:37017`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-37017) | [snapshot 09/10](img/prototipo/T17-ACESSO-NEGADO.png) | igual ao snapshot | Sem alteração (idêntica pixel a pixel) (0 px) | Conferida; não homologada academicamente |

**Página de correções e versões coexistentes:**

| Versão | Local | O que se observou | Situação registrada |
|---|---|---|---|
| A — Fluxo Final | Arquivo canônico, `5926:1014` | Descrita acima | Fonte visual vigente segundo o `CLAUDE.md`; sem homologação acadêmica |
| B — Correções (canônico) | Arquivo canônico, `6223:6270` | 15 das 17 telas idênticas à versão A. A T04 tem os botões "Solicitar troca" e "Responder troca" (E06/E07) e a T08 tem "Registrar administração" (E16); a página também tem uma seção "M2 · FECHAMENTO AUD-M2-013 — E06 E07 E16" e seções marcadas `LEGACY` e `NON-CANONICAL` | Nenhum registro de aprovação localizado; o `STATUS-CORRECOES-M2.md` da `main` (16/10) ainda diz que o AUD-M2-013 "não [foi] implementado no protótipo" |
| C — Correções (trabalho) | Arquivo `ljFSoPfNcvDgZtdR2sHmti`, `6223:6270` | Difere da versão B na T03 (sem foto de fundo), na T04 (botão "Gerenciar plantões" em vez de E06/E07) e na T08 (sem ação de administração) | "Homologado pelo solicitante para demonstração/entrega acadêmica, com ressalva", em 16/10/2026, segundo o PR #127 (**não mesclado**); não é homologação acadêmica |

As variantes T04 e T08 das versões B e C estão em [`img/prototipo/correcoes-auditoria/`](img/prototipo/correcoes-auditoria/) como **evidência**, não como versão final. Frames `LEGACY`, `NON-CANONICAL`, o rascunho CL-03 e o laboratório de navegação não foram incorporados. **Qual versão representa o protótipo final é decisão da equipe** (L17).

## 15. Fluxos do protótipo

Este capítulo descreve **apenas** o que as fontes versionadas comprovam: o [Site Map](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SITEMAP.md), as linhas "Wiring" do [catálogo](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md), o [arquivo de integridade](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml) e as [regras de estados](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md). O snapshot estático não registra transições. Quando a fonte não descreve o caminho completo, isso é indicado como limitação.

### 15.1 Mapa das telas

Árvore funcional conforme o [Site Map](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SITEMAP.md):

```text
Pré-autenticação
├── T01 Login
└── T02 Cadastro de Conta

Área autenticada — T03 Home
├── Agenda e Plantões
│   ├── T04 Calendário de Cuidados
│   └── T05 Detalhamento do Dia
├── Registros de Cuidado
│   ├── T06 Diário de Cuidados
│   └── T07 Histórico
├── Rotina e Saúde
│   ├── T08 Medicamentos
│   ├── T09 Tarefas
│   ├── T10 Consultas e Recomendações
│   └── T11 Compromissos
├── Rede e Apoio
│   ├── T12 Perfil da Pessoa Idosa
│   ├── T13 Rede de Cuidado
│   ├── T14 Contatos Importantes
│   └── T15 Informações de Emergência
└── Controle e Privacidade
    ├── T16 Preferências
    └── T17 Auditoria
```

O Site Map organiza as telas por área funcional. A árvore **não** descreve, sozinha, os cliques ou as transições entre telas.

### 15.2 Arquitetura de navegação TARGET

O [Site Map](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SITEMAP.md) declara uma seção "Arquitetura de navegação TARGET — revisão Material 3". Ela altera **como** as áreas são expostas na navegação, sem mudar a árvore funcional T01–T17:

| Nível | TARGET declarado |
|---|---|
| Navegação primária mobile | `Home · Agenda · Diário · Saúde`. Home usa T03 como entrada; Agenda tem T04 como referência; Diário usa T06; Saúde tem T08/T10 como telas irmãs. `Mais` deixa de fazer parte da navegação primária. |
| Navegação secundária | `AppHeader / Root → Configurações → Settings / Management Sheet`, com destinos T12–T17. |
| Headers | `AppHeader / Root` (título, contexto da Pessoa Idosa e ação de Configurações) e `AppHeader / Back` (voltar e título explícito). |

**Natureza:** o próprio Site Map registra que o mapeamento final do wiring "deve ser validado contra os frames atuais" e que a seção "define hierarquia visual/IA, não cria requisito funcional". O TARGET é, portanto, **planejado/documentado**; sua correspondência com o Figma atual está **pendente de validação**.

**Observação de terminologia:** na fonte, "TARGET" está associado à "revisão Material 3" (sistema de design), e não à Milestone 3. Esta documentação reproduz o rótulo da fonte sem reinterpretá-lo.

### 15.3 Fluxos documentados por área

Os fluxos abaixo reproduzem as linhas "Wiring" e as descrições do catálogo. "Sem wiring documentado" significa que o catálogo lista telas ou estados, mas não as transições entre eles.

**Entrada e autenticação**

- T01: `Entrar → Loading → T03`; `Criar conta → T02`.
- T02: ação primária → `Loading`; "Entrar" retorna à T01.
- O estado de credenciais inválidas da T01 está **capturado** (`T01-CREDENCIAIS-INVALIDAS`).
- A Pessoa Idosa usa a mesma autenticação (T01/T02).
- **Limitação:** o destino após o cadastro concluído na T02 não está descrito no wiring do catálogo.

**Navegação a partir da Home (T03)**

- Wiring documentado: `Plantonista atual → T04`; `Tarefa pendente → T09`; `Próximo compromisso → T11`.
- Notificações: ver a [seção 14.6](#146-notificações-n01n04-no-protótipo).
- **TARGET (seção 15.2):** a barra `Home · Agenda · Diário · Saúde` dá acesso a T03, T04, T06 e à área de Saúde (T08/T10).

**Agenda e plantões (T04, T05)**

- T04: `Semana ↔ Dia`. As ações E03–E07 (plantão e troca) pertencem à T04 e não são telas novas.
- O catálogo associa US-008, US-009, US-011, US-012, US-013 e US-014 à T04.
- T05 consolida o planejado e o registrado em um dia. Os estados estão documentados (Atraso, Corrigido, Detalhe, entre outros), **sem wiring documentado** entre T04 e T05.

**Registros de cuidado (T06, T07)**

- T06: os CTAs canônicos (`5926:1549`, `5926:32943`, `5926:33516`) abrem o overlay de novo registro em Bottom Sheet (`5977:7182`), que está **capturado** (`T06-NOVO-REGISTRO`).
- T07: estados de detalhe (E11), correção (E12) e exportação CSV (E13, Familiar Principal) estão documentados, **sem wiring documentado** entre eles.

**Saúde e rotina (T08–T11)**

- T08, T09, T10 e T11: os CTAs listados no catálogo abrem os overlays em Bottom Sheet.
- Overlays de cadastro **capturados:** `T08-CADASTRAR-MEDICAMENTO`, `T09-NOVA-TAREFA`, `T10-NOVO-REGISTRO` e `T11-NOVO-COMPROMISSO`.
- Overlays **documentados, mas não capturados:** os de validação e, na T10, o de anexo.
- Defeitos históricos de navegação dessas telas (FI-001 a FI-004) estão registrados como superados no `Fluxo Final`.

**Rede de cuidado (T12–T15)**

- Wiring do Settings na T12: `Rede de Cuidado → T13`; `Contatos → T14`; `Emergência → T15`.
- T13: ações E22 (vincular), E23 (desvincular), E24 (papéis) e E25 (transferir Principal), com estados documentados.
- T12: estados do acesso próprio da Pessoa Idosa documentados (não configurado, convite, convite enviado, ativo).
- O modo Pessoa Idosa da T13 está **capturado** (`T13-PESSOA-IDOSA`).

**Configurações, preferências e auditoria (T16, T17)**

- O acesso por `Settings / Management Sheet` substituiu a antiga área `Mais` (FI-006/FI-007, registrados como superados pela arquitetura de navegação).
- T16: "Salvar preferências" permanece dentro da T16 (FI-005).
- T17: o estado Forbidden (E27) está **capturado** (`T17-ACESSO-NEGADO`).
- **Pessoa Idosa:** T03–T15 em modo somente leitura; T16 e T17 não são destinos disponíveis. A Home desse modo está **capturada** (`T03-PESSOA-IDOSA`).

### 15.4 Estados e fluxo

Pela [regra de estados](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md), um estado é variante ou frame derivado da página base (`STATE = PAGE BASE + DELTA MÍNIMO`), e `Success` é sempre Toast, nunca tela. Portanto, as transições para Loading, Empty, Error e Success ocorrem **dentro** da mesma tela e não constituem navegação entre telas.

### 15.5 Integridade de navegação registrada

O [arquivo de integridade](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml) (`last_verified: 2026-09-14`) registra uma auditoria do `Fluxo Final` com estes resultados:

| Registro (`audit_2026_09_14`) | Valor |
|---|---|
| Ponto de partida | T01 (`5926:1016`) |
| T01–T17 alcançáveis a partir de T01 | `true` |
| Raízes alcançáveis antes das extensões aprovadas | 66 |
| Destinos de node quebrados | 0 |
| Navegações ou overlays nocivos entre páginas | 0 |

**Natureza da evidência:**

- É um **registro documental** de uma verificação do protótipo no Figma, feita em 2026-09-14. Ela **não** foi reexecutada nesta rodada.
- Essa verificação é anterior ao snapshot (2026-10-09) e às correções posteriores.
- Ela **não** é teste do aplicativo nem homologação.
- Os testes de navegação de encerramento da M2 estão no PR #137 (**não mesclado**) e não são usados aqui como evidência.

### 15.6 Limitações e divergências

| # | Ponto | Fontes | Situação |
|---|---|---|---|
| 1 | Destino de N03 | Integridade: T07; catálogo: T05/T07 | Divergência registrada, não resolvida. Na página de correções do arquivo canônico existe o estado `T03 — Home / notification_n03_registered`, um feedback transitório na Home, que não decide o destino. |
| 2 | Telas da US-012 e da US-013 | O catálogo associa as duas à T04 (E03–E07); o `USER_STORIES_INDEX.yaml` não registra tela para elas | Divergência entre fontes, **pendente**, registrada sem inferência de vínculo. Na Rodada 4L, a T04 da versão B (página de correções do arquivo canônico) mostra entradas para E06/E07, ausentes no Fluxo Final e na versão homologada no PR #127 (seção 14.7). Não corresponde à ressalva Q09, que trata da US-020 e da US-029 (destinos de navegação × campo `screens`). |
| 3 | Tabela de aplicação de estados | O [SCREEN_STATES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md) ainda marca T16/T17 como "pendente P08/P01" e as demais telas como "pendente P09"; a integridade registra que nenhum gate P01–P09 permanece aberto, e o catálogo lista estados para todas as telas | A tabela de `SCREEN_STATES.md` parece desatualizada. Prevalecem o catálogo e a integridade para o inventário de estados. Atualizar a fonte fica para decisão da equipe. |
| 4 | Transições completas (nenhum teste de navegação executado nesta documentação) | O snapshot é estático; o catálogo documenta wiring só para T01, T02, T03, T04, T12, T16 (permanência ao salvar) e para os CTAs de Bottom Sheet | As transições entre as demais telas e estados estão **pendentes de validação** no Figma atual. |
| 5 | Figma atual e versões | Conferido na Rodada 4L (seção 14.7) | Snapshot e Fluxo Final atual coincidem salvo fotos ilustrativas. Coexistem três versões (A, B e C); E06/E07 (T04) e E16 (T08) só aparecem na versão B, e o registro da `main` ainda diz que o AUD-M2-013 não foi implementado no protótipo. **Escolher a versão definitiva é decisão da equipe.** |
| 6 | Rótulo "TARGET" | O Site Map associa TARGET à "revisão Material 3" | Reproduzido sem reinterpretação como meta da Milestone 3. |

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L17 (parcial)**
>
> **Decidido na Rodada 4P (D-13):** versão B como candidata; destino de N03 já definido pela regra canônica; superfícies de US-012/US-013 em T04, E06 e E07; correções R4O-01 a R4O-10 no protótipo candidato ([seção 15.7](#157-protótipo-candidato--rodada-4p)).
>
> **Insumo necessário:** revisão e teste humano do protótipo candidato antes de oficializá-lo. Os estados candidatos já estão registrados em `SCREEN_STATES.md` na branch do PR #140 (Rodada 4P.2); falta a aprovação coletiva.
>
> **Critério de conclusão:** divergências decididas e registradas, com a versão definitiva oficializada.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

### 15.7 Protótipo candidato — Rodada 4P

Decisões D-09 e D-13, autorizadas pelo usuário. A versão B foi adotada como **candidata** à versão definitiva, **não oficial** até a revisão e o teste. Os PRs #127 e #137 não foram mesclados.

- **Onde:** arquivo Figma de trabalho `ljFSoPfNcvDgZtdR2sHmti`, página [`M3 — Protótipo Candidato · Rodada 4P` (`8098:3326`)](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8098-3326).
- **Origem:** página `Fluxo Final — CORREÇÕES AUDITORIA` desse arquivo (`6223:6270`), **preservada sem alteração**: os textos e as reações dos originais foram conferidos depois das edições.
- **O que não foi tocado:** o arquivo protegido `tcyj2fkTXei2CJbqaRxqCp`, inclusive o `Fluxo Final` canônico e a seção `6495:9547` (E06-P, E07-409, E16 do PR #137).
- **Escopo:** só as telas e estados necessários; 26 frames clonados e 2 estados novos; as 17 telas não foram redesenhadas.

| Achado | Correção executada (frame candidato) | Regra representada |
|---|---|---|
| R4O-01 | T06 (`8098:4621`): as categorias Mobilidade, Alimentação, Hidratação e Descanso passaram a "Diário". Formulário (`8098:4948`, `8098:5055`): "Tipo de registro" com Diário, Sintoma ou Intercorrência. T07 (`8098:5162`): "Medicação" deixou de ser registro de diário, com exemplo e correção reescritos | `ck_registro_tipo`; DB-011 (administração é `AdministracaoMedicamento`) |
| R4O-02 | T08 (`8098:5329`): selo "Uso contínuo" removido. Cadastro (`8098:5459`, `8098:5501`): campo "Observação" removido; "Apresentação · concentração" e "Apresentação · forma" formam o único atributo `apresentacao` | CL-03 C-C03; SQL `medicamento` sem atributo novo |
| R4O-03 | **Sem correção necessária.** A versão B já tem os estados `T08 — Posologia e horário / Medicamento A–C` e o overlay `T08 / E15 — Posologia e horário` (US-018). A ausência apontada na 4O vinha das exportações usadas, que não incluíam esses estados | US-018; `RegimeMedicamento`, `HorarioRegime` |
| R4O-04 | Nova tarefa (`8098:5731`, `8098:5794`): campo "Data prevista (opcional)". Novo compromisso (`8098:5976`, `8098:6064`): campo "Local (opcional)" | `Tarefa.previstoEm`; `Compromisso.local` |
| R4O-05 | Nova tarefa: "Responsável (opcional)" | DB-007; CL02-R04 `0..1` |
| R4O-06 | T10 (`8098:6153`): item identificado como "Recomendação". Formulários separados: "Registrar consulta" (`8098:6266`), com "Data e hora da consulta *", e "Registrar recomendação" (`8098:6299`), com ligação "pode existir sem consulta" | CL-03 C-C08/C-C09; DB-009 |
| R4O-07 | T15 (`8098:6332`): rótulos "Orientações" e "Observações", com o conteúdo em texto (alergias e tipo sanguíneo como texto informado) | SQL `informacao_emergencia.orientacoes`, `observacoes` |
| R4O-08 | T17 (`8098:6381`): categoria e papel do ator em cada evento (ex.: "Marina Souza · Familiar (Apoio)") | RF29; DB-024 (snapshot de categoria e papéis) |
| R4O-09 | E06 (`8098:3592`): campo "Justificativa (opcional)"; "Solicitante (responsável designado)", também no E07. O 409 aparece **só** como "Resultado da operação: conflito (409)", nunca como estado | SQL `justificativa`; RC-07; SQ-02 |
| R4O-10 | Estado "solicitação pendente" (`8098:3702`): ação "Cancelar solicitação" leva a "Solicitação cancelada pelo solicitante" (`8099:4437`), estado CANCELADA, sem N01. E07 (`8098:4105`): "Simular: plantão alterado antes da resposta" leva a "Resposta rejeitada: solicitação invalidada" (`8099:4571`), com resultado 409 e estado CANCELADA (invalidada) | RC-01, RC-02; MT-01 TR-4/TR-5 |

**Outros alinhamentos:**
- **N03:** o destino segue a regra canônica (T05 ou T07, conforme o registro); não houve mudança de tela.
- **US-012/US-013:** superfícies T04, E06 e E07 (versão B).
- **Catálogo de estados:** 28 frames na página, com nomes prefixados "[CANDIDATO 4P]".
- **Pontos de partida:** nove fluxos ("4P · Troca — solicitante", "4P · Troca — destinatária", Diário, Medicamentos, Tarefas, Compromissos, Consultas, Emergência e Auditoria).

**Testes (estruturais, por leitura das reações no Figma em 29/11/2026):**
- **Rotas:** 93 rotas internas, **0 destino quebrado**, nenhum frame inalcançável. T15 só tem "voltar", como no original.
- **Fluxo de troca:** troca recebida → E07 → aceitar, recusar ou simular invalidação → estado correspondente; solicitação → cancelar → CANCELADA.
- **Formulários:** salvar volta à tela base.
- **Alterações de rota:** 35 rotas para frames fora da página (barra de navegação, estados de sucesso não copiados) foram removidas; o "aceitar" passou a ir direto ao estado "Troca aceita", porque o estado de N01 da versão B não foi copiado.
- **Permissões e dados:** os formulários mostram só atributos existentes no CL e no SQL; as ações seguem a matriz O-01 a O-29 nos exemplos (solicitante = responsável designado; resposta pela destinatária).
- **Navegação ao vivo não executada:** não houve clique em modo de apresentação. Os testes são estruturais, não de uso.

**Limitações:**
- Os dados de pessoas, medicamentos e eventos são fictícios de demonstração; os papéis exibidos em T17 também.
- Os frames E06-P, E07-409 e E16 do PR #137 não existem no arquivo de trabalho e não foram copiados do arquivo protegido.
- A versão candidata depende de revisão e teste antes de ser oficializada (L17).

> **Atualização das Rodadas 4P.1 a 4P.4 (registro histórico acima preservado):** E07-409 e E16-H, E16-Co, E16-V e E16-N foram reconstruídos e a N01 no aceite foi restaurada (4P.1, seção 15.7.1); a jornada da Pessoa Idosa entrou com ponto de partida próprio (4P.2, seção 15.7.2); na 4P.4 os pontos de partida ficaram em **nove, um por jornada** (o duplicado "Flow 2" da Pessoa Idosa foi removido e o início foi nomeado), e as telas foram exportadas para consulta fora do Figma (seção 15.7.3).

#### 15.7.1 Recuperação das regressões (Rodada 4P.1)

A auditoria da Rodada 4P apontou regressões no protótipo candidato:
- 35 rotas removidas;
- perda da passagem pela N01 no aceite;
- ausência dos fluxos de administração, histórico e correção da administração do PR #137;
- ausência de estados existentes na versão B.

Ter todas as rotas restantes válidas **não** comprovava cobertura funcional.

**Recuperação executada (página `8098:3326`):**
- **Fecho de navegação:** o fecho da versão B a partir das 17 telas tem 173 frames. Os 147 que faltavam, mais 3 nós de apoio (inclusive o menu de configurações), foram copiados da versão B **do próprio arquivo de trabalho**: 150 frames ao todo.
- **Reações:** reconstruídas a partir dos originais, com destinos remapeados para a página candidata. As 35 rotas removidas na 4P foram restauradas.
- **Divergências herdadas:** as correções da 4P foram reaplicadas em 60 frames recuperados que as continham (categorias do diário, "Medicação" como registro, campo de observação do medicamento, responsável obrigatório na validação da tarefa, mistura de consulta e recomendação). Nenhuma divergência corrigida foi reintroduzida.
- **Frames reconstruídos:** E07-409, E16-H, E16-Co, E16-V e E16-N existem só no arquivo protegido (seção `6495:9547`, PR #137), e a ferramenta não copia entre arquivos. Foram reconstruídos sobre a folha E07 da página, com os textos lidos no arquivo protegido. No E07-409, o 409 aparece como **resultado da operação**.
- **Novas ligações:** E07 → "Simular resposta concorrente (C-T09)" → E07-409; E16 → "Simular acesso negado" → E16-N; "Administração registrada" → "Ver histórico" → E16-H → "Corrigir registro" → E16-Co → "Salvar correção" → E16-V.
- **Pontos de partida:** oito fluxos, entre eles "Entrada — T01 Login" e "Medicamentos e administração".

**Teste de regressão (estrutural, por leitura das reações em 30/11/2026):**

| Medida | Referência (versão B, fecho de 173 frames) | Protótipo da 4P | Protótipo da 4P.1 |
|---|---|---|---|
| Frames na página | 173 | 28 | 183 (178 copiados ou criados na 4P + 5 reconstruídos) |
| Arestas de navegação entre frames | 984 | 93 | 1002 |
| Arestas da referência preservadas | — | parcial (26 frames) | **984 de 984** (mapa explícito de IDs) |
| Arestas novas (regras da 4P/4P.1) | — | cancelamento, invalidação | 18: cancelamento, invalidação, conflito, cadeia E16-H/Co/V, acesso negado, versão corrigida |
| Destinos quebrados | 0 | 0 | 0 |

| # | Fluxo (origem → destino) | Comportamento esperado | Referência | 4P | 4P.1 | Evidência | Resultado |
|---|---|---|---|---|---|---|---|
| 1 | Barra de navegação entre T03–T11 | Home, Agenda, Diário e Saúde em todas as telas principais | Sim | Parcial (destinos fora da página removidos) | Sim | Reações remapeadas | Recuperado |
| 2 | Configurações → T12–T17 | Menu de gestão abre perfil, rede, contatos, emergência, preferências e auditoria | Sim | Ausente | Sim | `Settings / Management Sheet` copiado | Recuperado |
| 3 | T01 → T03 | Login válido leva à Home | Sim | Ausente | Sim | T01 e estados copiados | Recuperado |
| 4 | T04 → Gerenciar → E06 → solicitação enviada | Solicitar troca | Sim | Sim | Sim | Rotas 4P preservadas | Preservado |
| 5 | Troca recebida → E07 → Aceitar → **N01** → troca aceita | Aceite passa pela N01 | Sim | **Perdido** (ia direto) | Sim | `T04 — N01 / accepted` copiado; rota original restaurada | Recuperado |
| 6 | E07 → Recusar → troca recusada | Recusa sem N01 de aceite | Sim | Sim | Sim | — | Preservado |
| 7 | E07 → conflito 409 | Resposta concorrente rejeitada; 409 como resultado | Sim (PR #137, arquivo protegido) | Ausente | Sim (reconstruído) | E07-409 (`8106:12570`) | Recuperado, reconstruído |
| 8 | Solicitação enviada → Cancelar | CANCELADA, sem N01 (RC-01) | — (regra nova) | Sim | Sim | `8099:4437` | Preservado |
| 9 | E07 → solicitação invalidada | Resposta rejeitada; CANCELADA invalidada (RC-02) | — (regra nova) | Sim | Sim | `8099:4571` | Preservado |
| 10 | Gerenciar → E03–E05 → N01 de criação, alteração, atribuição e cancelamento | Avisos de mudança de plantão | Sim | Ausente | Sim | Estados `T04 — N01 / …` copiados | Recuperado |
| 11 | T08 → Detalhe → E16 → Administração registrada | Registrar administração como fato realizado | Sim | Ausente | Sim | Overlays E16 e estados copiados | Recuperado |
| 12 | Administração registrada → E16-H → E16-Co → E16-V | Histórico e correção versionada da administração | Sim (PR #137) | Ausente | Sim (reconstruído) | `8106:12637`, `8106:12704`, `8106:12771` | Recuperado, reconstruído |
| 13 | E16 → E16-N | Acesso negado, sem registro nem N03 | Sim (PR #137) | Ausente | Sim (reconstruído) | `8106:12838` | Recuperado, reconstruído |
| 14 | Detalhe → E15 → posologia e horário | Configurar o plano (US-018) | Sim | Ausente | Sim | Overlays E15 copiados | Recuperado |
| 15 | T06 → Corrigir → T07 → versão de correção | Correção versionada do diário | Sim | Ausente (rotas "Corrigir" removidas) | Sim | Estados de correção copiados, com categorias corrigidas | Recuperado |
| 16 | T09 → Concluir → tarefa concluída | Conclusão única | Sim | Ausente | Sim | Estados `completed_mask_*` copiados | Recuperado |
| 17 | Formulários → Salvar → estado de sucesso | Confirmação de gravação | Sim | Redirecionado à tela base | Sim | Estados `success` e `created` copiados e corrigidos | Recuperado |
| 18 | Destino de N03 | T05 ou T07, conforme o registro (regra canônica) | Sem estado próprio na versão B | — | — | Regra canônica | Sem alteração necessária |

**Natureza do teste:**
- **Estrutural:** leitura das reações no Figma e comparação das arestas por mapa explícito de IDs. **Nenhuma navegação ao vivo foi executada** no modo de apresentação.
- **Fora do fecho:** a seção "Pessoa Idosa — read only" e os estados não alcançáveis a partir das 17 telas continuam só na página de origem, preservada.

**Checklist curto para teste humano (antes de oficializar a versão candidata):**
1. Abrir o fluxo "Entrada — T01 Login", entrar e percorrer a barra de navegação nas quatro áreas.
2. Abrir Configurações e visitar T12–T17.
3. Como solicitante: T04 → Gerenciar → trocar → enviar → cancelar solicitação.
4. Como destinatária: troca recebida → E07 → aceitar (ver a N01) · recusar · simular invalidação · simular resposta concorrente.
5. T08 → Medicamento A → registrar administração → ver histórico → corrigir → histórico versionado; repetir com "simular acesso negado".
6. T06 → corrigir um registro → conferir a versão em T07.
7. T09 → concluir uma tarefa; criar uma tarefa sem responsável.
8. Registrar consulta (com data) e recomendação (sem consulta) em T10.

#### 15.7.2 Jornada da Pessoa Idosa e referência única por jornada (Rodada 4P.2)

**Pessoa Idosa (RF30/US-036):**
- **O que foi copiado:** a jornada somente leitura da versão B (seção `PESSOA IDOSA — READ ONLY`, 16 frames), mais um estado de leitura (versão corrigida do histórico), para a página candidata. Início em [`8113:27936`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8113-27936), ponto de partida "Pessoa Idosa — somente leitura".
- **Restrições de leitura:** as nove rotas de ações de escrita **ocultas** no original (exportar CSV, editar perfil, configurar acesso, vincular, gerenciar papéis, desvincular, adicionar contato) foram **removidas** na cópia. As 97 rotas restantes ficam todas dentro da jornada da Pessoa Idosa, sem nenhuma ligação com fluxos de escrita (verificado). Nenhuma ação de escrita visível foi encontrada.
- **Correções da 4P reaplicadas:** tipos do diário, ficha de emergência textual, apresentação do medicamento e recomendação.
- **Matriz de permissões:** T16 e T17 continuam indisponíveis à Pessoa Idosa.

**Referência única por jornada (versão candidata à entrega):** todas as jornadas ficam na página candidata (`8098:3326`), cada uma com seu ponto de partida. A página `Fluxo Final — CORREÇÕES AUDITORIA` (arquivo de trabalho) e o arquivo protegido continuam como **origem histórica**, não como referência de demonstração.

| Jornada | Ponto de partida (página candidata) | Frame inicial |
|---|---|---|
| Entrada e navegação principal | 4P.1 · Entrada — T01 Login | `8103:18210` |
| Troca — solicitante | 4P · Troca — solicitante | `8098:3328` |
| Troca — destinatária | 4P · Troca — destinatária | `8098:3909` |
| Medicamentos, posologia e administração | 4P.1 · Medicamentos e administração | `8098:5329` |
| Diário e correção | 4P · Diário | `8098:4621` |
| Tarefas | 4P · Tarefas | `8098:5544` |
| Consultas e recomendações | 4P · Consultas e recomendações | `8098:6153` |
| Auditoria | 4P · Auditoria | `8098:6381` |
| Pessoa Idosa — somente leitura | 4P.2 · Pessoa Idosa — somente leitura | `8113:27936` |

**Teste humano continua obrigatório** antes de oficializar a versão candidata (checklist da seção 15.7.1, mais um passo: abrir "Pessoa Idosa — somente leitura" e confirmar que nenhuma ação de escrita aparece).

#### 15.7.3 Exportações do protótipo candidato (Rodada 4P.4)

As 17 telas base e os estados relevantes das nove jornadas foram exportados em PNG 1× (390×844), para que o pacote permita consultar as alterações sem depender do Figma. O nome de cada arquivo termina no Node ID do frame na página `8098:3326`. **Não houve teste ao vivo**: as rotas foram conferidas estruturalmente (984/984 arestas na 4P.1) e o teste humano continua obrigatório (L17).

| Grupo | Arquivos | Exportações |
|---|---:|---|
| Telas base (T01–T17) | 17 | [T01](img/prototipo/candidato-4p4/T01_8103-18210.png) · [T02](img/prototipo/candidato-4p4/T02_8103-18239.png) · [T03](img/prototipo/candidato-4p4/T03_8103-18276.png) · [T04](img/prototipo/candidato-4p4/T04_8098-3328.png) · [T05](img/prototipo/candidato-4p4/T05_8103-18308.png) · [T06](img/prototipo/candidato-4p4/T06_8098-4621.png) · [T07](img/prototipo/candidato-4p4/T07_8098-5162.png) · [T08](img/prototipo/candidato-4p4/T08_8098-5329.png) · [T09](img/prototipo/candidato-4p4/T09_8098-5544.png) · [T10](img/prototipo/candidato-4p4/T10_8098-6153.png) · [T11](img/prototipo/candidato-4p4/T11_8098-5857.png) · [T12](img/prototipo/candidato-4p4/T12_8103-18375.png) · [T13](img/prototipo/candidato-4p4/T13_8103-18409.png) · [T14](img/prototipo/candidato-4p4/T14_8103-18444.png) · [T15](img/prototipo/candidato-4p4/T15_8098-6332.png) · [T16](img/prototipo/candidato-4p4/T16_8103-18463.png) · [T17](img/prototipo/candidato-4p4/T17_8098-6381.png) |
| J2 · Troca — solicitante | 3 | [J2-01-E06-solicitar-troca](img/prototipo/candidato-4p4/J2-01-E06-solicitar-troca_8098-3592.png) · [J2-02-troca-pendente](img/prototipo/candidato-4p4/J2-02-troca-pendente_8098-3702.png) · [J2-03-troca-cancelada-solicitante](img/prototipo/candidato-4p4/J2-03-troca-cancelada-solicitante_8099-4437.png) |
| J3 · Troca — destinatária (inclui N01, invalidação e 409) | 7 | [J3-01-troca-recebida](img/prototipo/candidato-4p4/J3-01-troca-recebida_8098-3909.png) · [J3-02-E07-responder](img/prototipo/candidato-4p4/J3-02-E07-responder_8098-4105.png) · [J3-03-troca-aceita](img/prototipo/candidato-4p4/J3-03-troca-aceita_8098-4215.png) · [J3-04-troca-recusada](img/prototipo/candidato-4p4/J3-04-troca-recusada_8098-4412.png) · [J3-05-N01-aceite](img/prototipo/candidato-4p4/J3-05-N01-aceite_8103-18748.png) · [J3-06-resposta-rejeitada-invalidada](img/prototipo/candidato-4p4/J3-06-resposta-rejeitada-invalidada_8099-4571.png) · [J3-07-E07-409-conflito](img/prototipo/candidato-4p4/J3-07-E07-409-conflito_8106-12570.png) |
| J4 · Medicamentos, posologia, administração e correção versionada | 8 | [J4-01-E15-posologia-horario](img/prototipo/candidato-4p4/J4-01-E15-posologia-horario_8103-20598.png) · [J4-02-E16-registrar-administracao](img/prototipo/candidato-4p4/J4-02-E16-registrar-administracao_8103-22395.png) · [J4-03-administracao-registrada](img/prototipo/candidato-4p4/J4-03-administracao-registrada_8103-22615.png) · [J4-04-E16-H-historico](img/prototipo/candidato-4p4/J4-04-E16-H-historico_8106-12637.png) · [J4-05-E16-Co-corrigir](img/prototipo/candidato-4p4/J4-05-E16-Co-corrigir_8106-12704.png) · [J4-06-E16-V-historico-versionado](img/prototipo/candidato-4p4/J4-06-E16-V-historico-versionado_8106-12771.png) · [J4-07-E16-N-acesso-negado](img/prototipo/candidato-4p4/J4-07-E16-N-acesso-negado_8106-12838.png) · [J4-08-form-medicamento-apresentacao](img/prototipo/candidato-4p4/J4-08-form-medicamento-apresentacao_8098-5501.png) |
| J5 · Diário e correção | 3 | [J5-01-form-diario-tipos](img/prototipo/candidato-4p4/J5-01-form-diario-tipos_8098-5055.png) · [J5-02-T07-corrigir-registro](img/prototipo/candidato-4p4/J5-02-T07-corrigir-registro_8103-19037.png) · [J5-03-T07-versao-corrigida](img/prototipo/candidato-4p4/J5-03-T07-versao-corrigida_8103-19051.png) |
| J6 · Tarefas e compromissos (formulários corrigidos) | 2 | [J6-01-form-nova-tarefa-responsavel-opcional](img/prototipo/candidato-4p4/J6-01-form-nova-tarefa-responsavel-opcional_8098-5794.png) · [J6-02-form-novo-compromisso](img/prototipo/candidato-4p4/J6-02-form-novo-compromisso_8098-6064.png) |
| J7 · Consultas e recomendações (formulários separados) | 2 | [J7-01-form-registrar-consulta](img/prototipo/candidato-4p4/J7-01-form-registrar-consulta_8098-6266.png) · [J7-02-form-registrar-recomendacao](img/prototipo/candidato-4p4/J7-02-form-registrar-recomendacao_8098-6299.png) |
| J8 · Auditoria | 1 | [J8-01-T17-auditoria-detalhe](img/prototipo/candidato-4p4/J8-01-T17-auditoria-detalhe_8103-19404.png) |
| J9 · Pessoa Idosa — somente leitura | 6 | [J9-01-PI-T03-inicio](img/prototipo/candidato-4p4/J9-01-PI-T03-inicio_8113-27936.png) · [J9-02-PI-T04-semana](img/prototipo/candidato-4p4/J9-02-PI-T04-semana_8113-27968.png) · [J9-03-PI-T08-medicamentos](img/prototipo/candidato-4p4/J9-03-PI-T08-medicamentos_8113-28302.png) · [J9-04-PI-T07-versao-corrigida-leitura](img/prototipo/candidato-4p4/J9-04-PI-T07-versao-corrigida-leitura_8113-28567.png) · [J9-05-PI-T15-emergencia](img/prototipo/candidato-4p4/J9-05-PI-T15-emergencia_8113-28492.png) · [J9-06-PI-T12-perfil](img/prototipo/candidato-4p4/J9-06-PI-T12-perfil_8113-28404.png) |

**Evidências cobertas:** cancelamento pelo solicitante e invalidação (J2-03, J3-06); conflito como resultado (J3-07, E07-409); N01 no aceite (J3-05); administração de medicamento (J4-02, J4-03); correção versionada (J4-05, J4-06, J5-02, J5-03); posologia e horários (J4-01); jornada da Pessoa Idosa (J9); formulários corrigidos (J4-08, J5-01, J6, J7). Registro estruturado: `docs/07_AI_CONTEXT/SCREEN_REGISTRY.yaml` (`candidate_prototype_4p4`) e `STATE_MATRIX.yaml` (`candidate_states_4p4`).

## 16. Modelo lógico e físico do banco de dados

> **Versões (Rodada 4P.4).** A **V1.1 candidata (MIG-01)** é a versão técnica candidata principal da entrega: 34 tabelas, 310 colunas, 81 FKs, 56 CHECKs, 156 índices, seis vistas EER e modelo Workbench sincronizado, validada em MySQL 8.0.46 e 8.4.11 (seção 16.6). A **V1** continua preservada como histórico (34 tabelas, 305 colunas, 79 FKs, 50 CHECKs), e as seções 16.1 a 16.5 descrevem essa versão. A adoção definitiva da V1.1 depende da aprovação coletiva (merge do PR #140).

Este capítulo usa exclusivamente artefatos já versionados. **Nenhum SQL, modelo `.mwb`, diagrama ou script foi alterado, e nenhum MySQL foi executado nesta documentação.** Hierarquia das fontes:

| Papel | Artefato |
|---|---|
| Modelo físico canônico | [01_schema_completo_v1.sql](arquivos/sql/01_schema_completo_v1.sql) |
| Modelo físico editável | [rede_de_apoio_v1.mwb](arquivos/workbench/rede_de_apoio_v1.mwb) |
| Resultados documentados | [Relatório SQL+EER](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_FINAL.md) e [relatório Workbench nativo](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_WORKBENCH_NATIVO.md) |
| Perspectiva lógica seletiva | DB-G ([DB-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/DB-G.md)) |
| Referência ao EER existente | EER-G ([EER-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/EER-G.md)) |
| Evidências históricas da M2 | [Manifesto da auditoria de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/MANIFESTO.json) |

### 16.1 Modelo físico

**Origem:** o [SQL consolidado](arquivos/sql/01_schema_completo_v1.sql) é o pacote único de importação. Conforme o [manifesto estrutural](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/02_manifest_estrutura.json), ele reúne as tabelas de quatro fontes em `database/mysql/`, que continuam preservadas: `001_rede_de_apoio_schema.sql` (30 tabelas), `003_convite_cadastro_cuidador.sql` (1 tabela), `004_cadastro_rate_limit.sql` (1 tabela), `005_sessoes_login.sql` (2 tabelas). O `002_validar_estrutura.sql` é um script de validação. O `001_rede_de_apoio_schema.sql` sozinho tem 30 tabelas e **não** representa o pacote completo. O manifesto exige MySQL `8.4.x`.

**Ambiente de validação** ([relatório SQL+EER](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_FINAL.md)):

- **Data:** 2026-10-13.
- **Banco:** MySQL **8.4.11** local e descartável, em contêiner Podman rootless novo (imagem oficial `mysql:8.4`), com porta restrita a 127.0.0.1 e host Fedora 44.
- **Importação:** uma única, em schema inexistente.
- **Engenharia reversa:** feita no MySQL Workbench 8.0.47, em contêiner próprio, também descartável.
- **Limpeza:** recursos removidos ao final; credenciais efêmeras mantidas fora do repositório.

**Estrutura e verificações:**

| Item | Registrado no relatório (2026-10-13) | Contagem textual no SQL (2026-11-28) |
|---|---|---|
| Tabelas | 34, todas InnoDB | 34 `CREATE TABLE`; 34 `ENGINE=InnoDB` |
| PRIMARY KEY | 34 | 34 |
| FOREIGN KEY | 79, com nomes, tabelas, colunas ordenadas e regras conferidos | 79 |
| CHECK | 50 | 50 ocorrências de `CHECK (` |
| UNIQUE secundárias | 44, além das 34 PK | 44 `UNIQUE KEY` (outras ocorrências da palavra estão só em comentários) |
| `CREATE VIEW` | — | 0 |
| Casos negativos estruturais | 8 PASS, com rollback; todas as 34 tabelas vazias ao final | — |

Mensagem do verificador registrada no relatório: `PASS MySQL 8.4.11: 34 tabelas, 34 PK, 79 FKs, todas UNIQUE/CHECK conferidas; somente leitura.`

Evidências: [validacao_sql_real.json](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/validacao_sql_real.json), [estrutura_fisica.json](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/estrutura_fisica.json), [testes_estruturais.json](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/testes_estruturais.json) e [evidencias_integridade.json](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/evidencias_integridade.json) (hashes SHA-256).

**Limites da validação estrutural:**

- O relatório declara: "A DDL e os casos negativos comprovam integridade estrutural, não autorização contextual nem comportamento clínico."
- Continuam sob contratos e testes de aplicação:
  - a exigência de ao menos um Principal e um Profissional;
  - a elegibilidade do bootstrap (DB-002);
  - a idempotência de serviços e a serialização de operações;
  - a expiração efetiva de sessões.
- O CHECK de sessão garante `expira_em > criado_em`, mas não certifica autenticação em runtime.
- O [manifesto](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/02_manifest_estrutura.json) registra: "estrutura SQL; nao comprova autorizacao de negocio ou EER Workbench".
- **Não comprova** regras de negócio, segurança em produção, desempenho ou funcionamento do aplicativo. Não há dados reais nem implantação.

### 16.2 Modelo EER editável

Cópias íntegras do SQL, do `.mwb` e das exportações nativas estão no pacote acadêmico ([`arquivos/`](arquivos/SHA256SUMS) e [`img/banco/`](img/banco/)); as fontes originais continuam em `entrega/sql-eer/`.

O [rede_de_apoio_v1.mwb](arquivos/workbench/rede_de_apoio_v1.mwb) contém as 34 tabelas, as 79 relações e **seis diagramas**. Esses diagramas são **vistas diagramáticas do Workbench, não `CREATE VIEW` do SQL**: o SQL tem 0 visões. Os diagramas temáticos repetem figuras das mesmas tabelas do catálogo, sem duplicar tabelas físicas.

**Reabertura nativa de 2026-10-16** ([relatório Workbench nativo](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_WORKBENCH_NATIVO.md)):

- **Ambiente:** MySQL Workbench CE 8.0.47 (build 5817297), Ubuntu 24.04.5, Xvfb. Nenhum servidor MySQL foi iniciado ou conectado.
- **Processo:** o modelo foi salvo e reaberto em processo independente, e as 12 exportações SVG/PNG retornaram 0.
- **Comparação SQL↔MWB:** 34 tabelas, 305 colunas, 79 FKs e 6 vistas, com `comparison_differences: []`.
- **Cardinalidades:** revisão das 79 FKs. `many=0` em 4 e `1` em 75; `mandatory=0` em 79; `referencedMandatory=1` em 58 e `0` em 21. Para `fk_rede_pessoa`, cada rede tem exatamente uma Pessoa Idosa, e a Pessoa Idosa tem zero ou uma rede.
- **CHECKs:** o modelo Workbench **não contém objetos CHECK**. Os 50 CHECKs devem ser consultados no SQL.
- **Limite:** nenhum forward engineering ou reconstrução de SQL a partir do `.mwb` foi certificado ([relatório SQL+EER](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_FINAL.md)).

| # | Diagrama | Tabelas / conexões | Exportação |
|---|---|---|---|
| 1 | Geral | 34 / 79 | [SVG](img/banco/diagrama_geral.svg) · [PNG](img/banco/diagrama_geral.png) |
| 2 | Identidade e rede | 10 / 14 | [SVG](img/banco/diagrama_identidade_rede.svg) · [PNG](img/banco/diagrama_identidade_rede.png) |
| 3 | Agenda e tarefas | 11 / 30 | [SVG](img/banco/diagrama_agenda_tarefas.svg) · [PNG](img/banco/diagrama_agenda_tarefas.png) |
| 4 | Medicação | 10 / 22 | [SVG](img/banco/diagrama_medicacao.svg) · [PNG](img/banco/diagrama_medicacao.png) |
| 5 | Diário e consultas | 11 / 25 | [SVG](img/banco/diagrama_diario_consultas.svg) · [PNG](img/banco/diagrama_diario_consultas.png) |
| 6 | Suporte técnico | 10 / 20 | [SVG](img/banco/diagrama_suporte_tecnico.svg) · [PNG](img/banco/diagrama_suporte_tecnico.png) |

Nomes e contagens conferidos com o relatório nativo e com o [workbench_vistas.json](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/workbench_vistas.json). As tabelas de cada diagrama temático são as listadas no campo `scope` desse arquivo. As quatro tabelas de contexto comum (`usuario`, `pessoa_idosa`, `rede_cuidado` e `membro_rede`) aparecem em todos os temáticos.

**Geral** (34 tabelas / 79 conexões): todas as 34 tabelas e 79 relações.

![Diagrama Workbench V1.1 candidata — Geral](img/banco/v1-1-candidata/diagrama_geral.png)

*Geral — exportação nativa do Workbench V1.1 candidata (81 conexões na V1.1 candidata); [SVG](img/banco/v1-1-candidata/diagrama_geral.svg). V1 histórica: [PNG](img/banco/diagrama_geral.png) · [SVG](img/banco/diagrama_geral.svg).*

**Identidade e rede** (10 tabelas / 14 conexões): `usuario`, `pessoa_idosa`, `rede_cuidado`, `membro_rede`, `atribuicao_papel_familiar`, `convite_cadastro_cuidador`, `habilitacao_acesso_idoso`, `sessao_usuario`, `cadastro_rate_limit`, `login_rate_limit`.

![Diagrama Workbench V1.1 candidata — Identidade e rede](img/banco/v1-1-candidata/diagrama_identidade_rede.png)

*Identidade e rede — exportação nativa do Workbench V1.1 candidata (14 conexões, iguais à V1); [SVG](img/banco/v1-1-candidata/diagrama_identidade_rede.svg). V1 histórica: [PNG](img/banco/diagrama_identidade_rede.png) · [SVG](img/banco/diagrama_identidade_rede.svg).*

**Agenda e tarefas** (11 tabelas / 30 conexões): `usuario`, `pessoa_idosa`, `rede_cuidado`, `membro_rede`, `plantao`, `solicitacao_troca_plantao`, `historico_plantao`, `tarefa`, `conclusao_tarefa`, `compromisso`, `ocorrencia_programada`.

![Diagrama Workbench V1.1 candidata — Agenda e tarefas](img/banco/v1-1-candidata/diagrama_agenda_tarefas.png)

*Agenda e tarefas — exportação nativa do Workbench V1.1 candidata (32 conexões na V1.1 candidata (+2 da MIG-01)); [SVG](img/banco/v1-1-candidata/diagrama_agenda_tarefas.svg). V1 histórica: [PNG](img/banco/diagrama_agenda_tarefas.png) · [SVG](img/banco/diagrama_agenda_tarefas.svg).*

**Medicação** (10 tabelas / 22 conexões): `usuario`, `pessoa_idosa`, `rede_cuidado`, `membro_rede`, `medicamento`, `regime_medicamento`, `horario_regime`, `ocorrencia_programada`, `administracao_medicamento`, `correcao_administracao_medicamento`.

![Diagrama Workbench V1.1 candidata — Medicação](img/banco/v1-1-candidata/diagrama_medicacao.png)

*Medicação — exportação nativa do Workbench V1.1 candidata (22 conexões, iguais à V1); [SVG](img/banco/v1-1-candidata/diagrama_medicacao.svg). V1 histórica: [PNG](img/banco/diagrama_medicacao.png) · [SVG](img/banco/diagrama_medicacao.svg).*

**Diário e consultas** (11 tabelas / 25 conexões): `usuario`, `pessoa_idosa`, `rede_cuidado`, `membro_rede`, `registro_cuidado`, `correcao_registro_cuidado`, `consulta`, `correcao_consulta`, `recomendacao`, `anexo`, `compromisso`.

![Diagrama Workbench V1.1 candidata — Diário e consultas](img/banco/v1-1-candidata/diagrama_diario_consultas.png)

*Diário e consultas — exportação nativa do Workbench V1.1 candidata (25 conexões, iguais à V1); [SVG](img/banco/v1-1-candidata/diagrama_diario_consultas.svg). V1 histórica: [PNG](img/banco/diagrama_diario_consultas.png) · [SVG](img/banco/diagrama_diario_consultas.svg).*

**Suporte técnico** (10 tabelas / 20 conexões): `usuario`, `pessoa_idosa`, `rede_cuidado`, `membro_rede`, `contato_importante`, `informacao_emergencia`, `preferencia_notificacao`, `entrega_tecnica_notificacao`, `auditoria`, `idempotencia_comando`.

![Diagrama Workbench V1.1 candidata — Suporte técnico](img/banco/v1-1-candidata/diagrama_suporte_tecnico.png)

*Suporte técnico — exportação nativa do Workbench V1.1 candidata (20 conexões, iguais à V1); [SVG](img/banco/v1-1-candidata/diagrama_suporte_tecnico.svg). V1 histórica: [PNG](img/banco/diagrama_suporte_tecnico.png) · [SVG](img/banco/diagrama_suporte_tecnico.svg).*

Os diagramas panorâmicos exigem zoom para leitura integral. Para inspeção técnica, prefira o SVG ou o `.mwb`.

### 16.3 Modelo lógico

**DB-G — recorte seletivo de persistência** ([DB-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/DB-G.md); Figma, frame [`6435:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6435-3326)):

- **Finalidade:** perspectiva didática com **17 das 34 tabelas** reais, PKs e FKs destacadas, em quatro agrupamentos:
  - Identidade e Rede: `usuario`, `pessoa_idosa`, `rede_cuidado`, `membro_rede`, `atribuicao_papel_familiar`;
  - Plantões e Tarefas: `plantao`, `solicitacao_troca_plantao`, `tarefa`, `conclusao_tarefa`;
  - Medicação e Programação: `medicamento`, `regime_medicamento`, `horario_regime`, `ocorrencia_programada`, `administracao_medicamento`;
  - Registro e Auditoria: `registro_cuidado`, `correcao_registro_cuidado`, `auditoria`.
- **Ligações:** 11 segmentos exemplificativos rotulados, sem pretensão de cardinalidade Crow's Foot. Não devem ser lidos como "11 FKs", porque um segmento agrupa duas FKs distintas.
- **Pontos de atenção da fonte:**
  - `rede_cuidado.pessoa_idosa_id` é UNIQUE (uma rede por Pessoa Idosa na V1);
  - FKs de contexto são frequentemente compostas;
  - a origem de `ocorrencia_programada` é exclusiva (XOR) e depende de CHECK;
  - a troca tem três FKs compostas com papéis distintos.
- **Não substitui** o modelo físico integral: a fonte manda validar cada PK/FK contra o SQL e não usar o DB-G para engenharia reversa.
- **Pendente,** segundo a fonte: legibilidade em projetor, ligações entre domínios representadas apenas em texto e comparação independente com o SQL V1 completo.

**EER-G — referência ao modelo nativo integral** ([EER-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/EER-G.md); Figma, frame [`6438:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6438-3326)):

- **Finalidade:** prancha-índice para localizar o EER geral e o `.mwb`.
- A fonte declara que a prancha "é um índice/acesso ao artefato original, **não** uma cópia do EER geral" e que "o EER canônico já existia antes da modelagem geral".
- O EER-G **não é um novo DER** nem um diagrama novo da M3; seu conteúdo é o diagrama Geral da seção 16.2.
- **Rubrica:** a pontuação conferida (R67 §9.1) não exige o EER embutido no Figma. Se a equipe ou o professor pedirem, importar a exportação original, sem redesenho.

**Fontes que não são promovidas a esquema homologado:**

- O [dicionário de dados](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/09_BANCO_DE_DADOS/03_DICIONARIO_DE_DADOS.md) e o diagrama em `docs/09_BANCO_DE_DADOS/` são **propostas** ([AGENTS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/AGENTS.md), §10) e precisam ser conferidos contra o SQL V1 antes de servir de base.
- O vínculo RN/RF/US ↔ tabelas está no PR #126 (Draft, **não mesclado**); foi conferido e reaproveitado como análise em [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md).

**Dicionário físico (Rodada 4J):** [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md) descreve as 34 tabelas a partir do SQL consolidado — 305 colunas com tipo, nulidade e padrão, 34 PKs, 79 FKs, 50 CHECKs, 44 UNIQUE secundárias e 71 índices declarados —, conferidas contra o `estrutura_fisica.json` extraído do MySQL. Registra também as responsabilidades que o DDL não garante e as divergências com o dicionário preliminar.

### 16.4 Evidências históricas da M2 (DB/EER)

Índice dos dez artefatos DB/EER registrados no [manifesto da auditoria](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/MANIFESTO.json) (captura de 2026-10-16, página Figma `6103:3636`):

- **DB-x:** recortes físicos editáveis no Figma.
- **EER-x:** incorporação das exportações do Workbench.

**As capturas são históricas e não são versões finais corrigidas.** Os frames EER receberam depois os SVGs nativos reexportados (correção técnica do AUD-M2-003), e os DB receberam ajustes de tipos e multiplicidades. Como as capturas originais da auditoria foram preservadas, elas **não refletem** essas correções ([seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)).

| ID | Domínio | Node ID | Figma | Captura histórica |
|---|---|---|---|---|
| DB-A | A | `6259:3484` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6259-3484) | [6259-3484.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6259-3484.png) |
| EER-A | A | `6238:3578` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6238-3578) | [6238-3578.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6238-3578.png) |
| DB-B | B | `6266:3484` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6266-3484) | [6266-3484.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6266-3484.png) |
| EER-B | B | `6268:3484` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6268-3484) | [6268-3484.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6268-3484.png) |
| DB-C1 | C | `6275:3484` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6275-3484) | [6275-3484.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6275-3484.png) |
| EER-C1 | C | `6278:3484` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6278-3484) | [6278-3484.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6278-3484.png) |
| DB-C2 | C | `6276:3484` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6276-3484) | [6276-3484.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6276-3484.png) |
| EER-C2 | C | `6278:3565` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6278-3565) | [6278-3565.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6278-3565.png) |
| DB-D | D | `6287:3485` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6287-3485) | [6287-3485.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6287-3485.png) |
| EER-D | D | `6288:3484` | [abrir frame](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6288-3484) | [6288-3484.png](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6288-3484.png) |

> **Correções visuais candidatas (complemento da Rodada 4P.4):** DB-A-C ([`PNG`](img/uml/m3-4p4/DB-A-C_8129-3326.png)), DB-C1-C ([`PNG`](img/uml/m3-4p4/DB-C1-C_8129-3414.png)) e DB-C2-C ([`PNG`](img/uml/m3-4p4/DB-C2-C_8129-3479.png)) reposicionam multiplicidades que se sobrepunham a tabelas ou eram atravessadas por conectores; sem mudança semântica. Inventário: [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).

Os domínios A, B e C são os mesmos dos capítulos 18–20. O domínio D reúne a governança e o suporte técnico. Nenhuma dessas capturas é usada como figura principal deste capítulo, porque as figuras da seção 16.2 vêm das exportações nativas vigentes.

### 16.5 Limitações e pendências

- Homologação acadêmica do modelo de dados: **não localizada** nas fontes consultadas.
- Revalidação das cardinalidades: **feita pelos agentes na Rodada 4N** ([revisão técnica, seção 5](REVISAO_TECNICA_UML_E_BANCO_M3.md#5-revalidação-das-79-chaves-estrangeiras-l23)). As 79 FKs têm SQL = `.mwb`, sem divergência nos recortes DB da M2, nos slides 13–17 e nas multiplicidades dos CL. Em `fk_conclusao_tarefa`, o Workbench mostra 0..*, mas a cardinalidade efetiva é 0..1 (`uq_conclusao_ciclo` + `ck_conclusao_ciclo`). Não é revisão docente.
- **Dicionário de dados (decisão D-14, Rodada 4P):** o dicionário preliminar fica classificado como **histórico**, e a referência do modelo físico atual é [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md). A conferência contra o SQL V1 foi concluída na Rodada 4J em [DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md). Divergências com o dicionário preliminar (proposta de 2026-10-09): 26 de 27 entidades com tabela de mesmo nome; a D18 com correspondência candidata nas três correções tipadas; 8 tabelas do SQL sem entidade de mesmo nome; 1 PK com nome diferente (C01); e identificadores do texto sem coluna de mesma grafia em 19 das 26 entidades com tabela. **Pendente:** decidir se o dicionário preliminar será atualizado ou aposentado, e se a análise do PR #126 será aceita.
- Vínculo RN/RF/US ↔ tabelas: análise do PR #126 conferida e reaproveitada em [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md); não é fonte canônica enquanto o PR não for decidido.
- Leitura dos diagramas panorâmicos em projetor: não verificada.
- As evidências de execução são de 2026-10-13 (MySQL) e 2026-10-16 (Workbench) e não foram reexecutadas nesta documentação. Apenas as contagens textuais foram reconferidas em 2026-11-28.

> ✅ **PENDÊNCIAS L22 e L23 — RESOLVIDAS COM EVIDÊNCIA (Rodada 4P):**
> - **L22:** dicionário preliminar classificado como histórico; `DICIONARIO_DE_DADOS_V1.md` é a referência física atual; PR #126 como fonte analítica, sem merge (D-14).
> - **L23:** cardinalidades revalidadas na Rodada 4N (79 FKs, auditadas pelo ChatGPT). A estrutura física V1 não mudou desde então; a MIG-01 gerou a V1.1 **candidata**, validada à parte (seção 16.6), sem alterar a V1.
> - A leitura em projetor fica na L29.

### 16.6 Versão física candidata V1.1 — MIG-01 (Rodadas 4P.2 e 4P.3)

**Por que é necessária:** a V1 não representa as regras de cancelamento e invalidação sem perda semântica. CANCELADA reúne quatro causas, e reutilizar `respondido_por_membro_id`/`respondida_em` misturaria encerramento com resposta. Daí o delta **MIG-01**, isolado em `entrega/sql-eer/v1-1-candidata-mig01/` e copiado para [`arquivos/sql/v1-1-candidata/`](arquivos/sql/v1-1-candidata/README.md). A V1 histórica (SQL e `.mwb`) **não foi alterada**.

| Medida | V1 histórica | V1.1 candidata |
|---|---:|---:|
| Tabelas | 34 | 34 |
| Chaves estrangeiras | 79 | 81 |
| CHECKs | 50 | 56 |
| Colunas de `solicitacao_troca_plantao` | 11 | 16 |

**Conteúdo do delta:**
- **Motivos:** `encerramento_motivo` (CANCELADA_SOLICITANTE, INVALIDADA_ALTERACAO, INVALIDADA_CANCELAMENTO, INVALIDADA_ENCERRAMENTO).
- **Origem e autoria:** `encerramento_origem` (HUMANA, SISTEMA), `encerrada_por_membro_id`, `encerrada_por_usuario_id`, `encerrada_em`.
- **Restrições:** seis CHECKs de domínio e coerência, escritos para que NULL não burle a regra, e duas FKs.

**Validação efetiva (Rodada 4P.3, 30/11/2026; a execução da 4P.2 fica preservada em [`validacao_mig01.json`](arquivos/sql/v1-1-candidata/validacao_mig01.json)):**
- **Ambientes:** MySQL **8.0.46** e **8.4.11** (a versão da V1, por tarball oficial), locais, descartáveis e sem rede.
- **Caminho de migração:** V1 → delta (34/79/50 → 34/81/56).
- **Estrutura efetiva:** a migração e a importação do zero foram comparadas por `information_schema` completo. Entraram 310 colunas com tipo, nulidade, default e charset, 156 índices, restrições, FKs com regras e as 56 cláusulas CHECK. Resultado: **0 diferenças**. As extrações de 8.0.46 e 8.4.11 também são idênticas.
- **Testes:** 20/20 de domínio (6 positivos e 14 negativos, inclusive NULL) e 2/2 de concorrência, nas duas versões.
- **Precondição (PC1):** num banco V1 com solicitação `CANCELADA` anterior, o delta é rejeitado (erro 3819) e o banco permanece na V1. A migração exige que não haja CANCELADAS anteriores, ou que elas sejam tratadas por decisão explícita; não se inventam metadados históricos.
- **Evidência:** [8.0.46](arquivos/sql/v1-1-candidata/validacao_mig01_4p3_mysql80.json), [8.4.11](arquivos/sql/v1-1-candidata/validacao_mig01_4p3_mysql84.json) e a extração física [`estrutura_fisica_v1_1.json`](arquivos/sql/v1-1-candidata/estrutura_fisica_v1_1.json).

**Modelo Workbench V1.1 (Rodada 4P.3):** [`rede_de_apoio_v1_1_candidata.mwb`](arquivos/workbench/v1-1-candidata/rede_de_apoio_v1_1_candidata.mwb).
- **Como foi gerado:** procedimento nativo da V1 (Workbench 8.0.47 em Xvfb isolado, sem sudo nem sessão gráfica do usuário), sobre uma cópia da V1. Foram acrescentados só os objetos da MIG-01.
- **Layout:** as seis vistas mantêm posição, largura e cor de todas as figuras. As duas novas relações aparecem na vista geral (79 → 81 conexões) e em `agenda_tarefas` (30 → 32).
- **Reabertura independente:** 0 diferenças contra a extração física em tabelas, colunas (tipo, nulidade, ordem), índices e FKs (colunas, referências, regras), e 81/81 cardinalidades corretas.
- **CHECKs:** os 56 não são representáveis no modelo Workbench e foram verificados diretamente no SQL.

| Vista V1.1 | Conexões | PNG | SVG |
|---|---:|---|---|
| Geral | 81 | [PNG](img/banco/v1-1-candidata/diagrama_geral.png) | [SVG](img/banco/v1-1-candidata/diagrama_geral.svg) |
| Agenda e tarefas | 32 | [PNG](img/banco/v1-1-candidata/diagrama_agenda_tarefas.png) | [SVG](img/banco/v1-1-candidata/diagrama_agenda_tarefas.svg) |
| Identidade e rede | 14 | [PNG](img/banco/v1-1-candidata/diagrama_identidade_rede.png) | [SVG](img/banco/v1-1-candidata/diagrama_identidade_rede.svg) |
| Medicação | 22 | [PNG](img/banco/v1-1-candidata/diagrama_medicacao.png) | [SVG](img/banco/v1-1-candidata/diagrama_medicacao.svg) |
| Diário e consultas | 25 | [PNG](img/banco/v1-1-candidata/diagrama_diario_consultas.png) | [SVG](img/banco/v1-1-candidata/diagrama_diario_consultas.svg) |
| Suporte técnico | 20 | [PNG](img/banco/v1-1-candidata/diagrama_suporte_tecnico.png) | [SVG](img/banco/v1-1-candidata/diagrama_suporte_tecnico.svg) |

**Preservado e limites:**
- **V1 histórica:** SQL, `.mwb`, `estrutura_fisica.json` e as seis exportações de `img/banco/` continuam descrevendo a V1 (34/79/50), sem alteração.
- **Recorte DB-B:** está no Figma protegido e continua sendo o recorte V1.
- **Aplicação:** não alterada.
- **Adoção:** a V1.1 substitui a V1 só após a aprovação coletiva.

> **Recortes relacionais candidatos (Rodada 4P.4):** DB-B ([`PNG`](img/uml/m3-4p4/DB-B-C_8120-3326.png), 5 colunas e 2 FKs da MIG-01), DB-G ([`PNG`](img/uml/m3-4p4/DB-G-C_8122-3326.png), 81 relações) e EER-G ([`PNG`](img/uml/m3-4p4/EER-G-C_8122-3453.png), 81 FKs e `.mwb` V1.1), no Figma de trabalho (página `8117:3326`). Multiplicidades das novas relações: `membro_rede` e `usuario` 0..1 — 0..* `solicitacao_troca_plantao` (colunas anuláveis), iguais às do Workbench V1.1.

## 17. Diagramas de atividades

### 17.1 Como ler as evidências UML (capítulos 17–20)

Os capítulos 17 a 20 apresentam **diagramas que já existem** no Figma do projeto. Nenhum diagrama foi criado ou redesenhado. Na Rodada 4K, os frames existentes foram **exportados do Figma, só por leitura**, para o pacote acadêmico. Para cada um, distinguem-se estas naturezas de evidência:

| Natureza | O que significa | Fonte |
|---|---|---|
| Existência no Figma | O frame existe e tem Node ID registrado. | [Índice da M2](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/implementacao-figma/INDICE-APRESENTACAO-MILESTONE-2.md) (19/19 artefatos, sequência 13–31) e [manifesto da Modelagem Geral](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/MANIFESTO-FIGMA.json) |
| Captura histórica (16/10/2026) | PNG do frame no momento da auditoria da M2. | [Manifesto da auditoria](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/MANIFESTO.json) e [README das evidências](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/README.md) |
| Correção técnica (16/10/2026) | Ajuste aplicado no Figma **depois** da auditoria. O registro diz que "as capturas originais da auditoria foram preservadas"; portanto, os PNGs **podem não refletir** essas correções. | [STATUS-CORRECOES-M2.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md) |
| Revisão da Modelagem Geral (27/10/2026) | Rodadas de auditoria interna e correções em AT-G, UC-G, SQ-G e CL-G; status `revisado_sem_homologacao` no manifesto. | [Manifesto da Modelagem Geral](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/MANIFESTO-FIGMA.json) |
| Aceite documental do solicitante (27/10/2026) | Homologação **documental e de versionamento, com ressalvas**, dos arquivos de `docs/uml/modelagem-geral/`. Não abrange os 19 artefatos anteriores. | [Termo de homologação documental](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/HOMOLOGACAO-DOCUMENTAL-2026-10-27.md) |
| Encerramento operacional da M2 (09/11/2026) | Registrado no PR #137, **não mesclado**; não é usado como evidência aqui. | PR #137 |
| Exportação atual (28/11/2026) | Render de cada frame no estado atual, feito por leitura do Figma: 6 pranchas gerais e 19 diagramas por domínio. Substitui as capturas históricas como representação do estado atual. | [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md) |
| Homologação acadêmica | **Não localizada.** Nenhuma das fontes consultadas registra parecer ou nota dos professores sobre os diagramas. | — |

O termo de 27/10/2026 declara expressamente que o aceite "não equivale a nota, avaliação ou parecer dos professores".

**Formato editável:** o único formato editável dos diagramas UML é o Figma (link do frame no [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md)). As capturas históricas de 16/10/2026 continuam em `docs/uml/auditoria-final/evidencias/`; as exportações atuais estão no pacote. As 19 pranchas da M2 têm 1920×1080; para leitura detalhada dos EER, use as exportações nativas do Workbench em [`img/banco/`](img/banco/).

**Exportações no pacote (estado atual em 28/11/2026):**

| Pranchas gerais (`img/uml/`) | Diagramas por domínio da M2 (`img/uml/m2/`) |
|---|---|
| [AT-G](img/uml/AT-G_6431-3326.png) · [UC-G](img/uml/UC-G_6432-3326.png) · [SQ-G](img/uml/SQ-G_6433-3326.png) · [CL-G](img/uml/CL-G_6434-3326.png) · [DB-G](img/uml/DB-G_6435-3326.png) · [EER-G](img/uml/EER-G_6438-3326.png) | [UC-01](img/uml/m2/UC-01_6250-3484.png) · [CL-01](img/uml/m2/CL-01_6255-3484.png) · [SQ-01](img/uml/m2/SQ-01_6257-3484.png) · [DB-A](img/uml/m2/DB-A_6259-3484.png) · [EER-A](img/uml/m2/EER-A_6238-3578.png) · [UC-02](img/uml/m2/UC-02_6262-3484.png) · [CL-02](img/uml/m2/CL-02_6263-3484.png) · [SQ-02](img/uml/m2/SQ-02_6265-3484.png) · [DB-B](img/uml/m2/DB-B_6266-3484.png) · [EER-B](img/uml/m2/EER-B_6268-3484.png) · [UC-03](img/uml/m2/UC-03_6270-3484.png) · [CL-03](img/uml/m2/CL-03_6272-3484.png) · [SQ-03](img/uml/m2/SQ-03_6273-3484.png) · [DB-C1](img/uml/m2/DB-C1_6275-3484.png) · [EER-C1](img/uml/m2/EER-C1_6278-3484.png) · [DB-C2](img/uml/m2/DB-C2_6276-3484.png) · [EER-C2](img/uml/m2/EER-C2_6278-3565.png) · [DB-D](img/uml/m2/DB-D_6287-3485.png) · [EER-D](img/uml/m2/EER-D_6288-3484.png) |

**Natureza dos artefatos visuais:**

| Tipo | Artefatos | Observação |
|---|---|---|
| Modelo conceitual (UML de classes de domínio) | CL-G, CL-01/02/03 | Recorte seletivo; não há uma classe para cada tabela |
| Outros diagramas UML | AT-G; UC-G, UC-01/02/03; SQ-G, SQ-01/02/03 | Comportamento e interação |
| Modelo lógico (visão seletiva) | DB-G, DB-A/B/C1/C2/D | O frame DB-G se intitula "modelo físico seletivo"; a seção 16.3 o usa como visão lógica |
| Modelo físico | SQL consolidado e `.mwb` (`arquivos/`); EER nativos (`img/banco/`) | Fonte estrutural; não comprova regras de negócio |
| Prancha de apresentação | 19 frames da M2 e EER-G | Organizam os diagramas para exibição |
| Exportação de evidência | Capturas históricas de 16/10/2026 (`docs/uml/auditoria-final/evidencias/`) | Registro da auditoria, não versão atual |

A L18 resolveu a recuperação das exportações; isso **não** é homologação dos diagramas. As revisões de cardinalidade (L23) e das pendências UML (L20) foram registradas nas Rodadas 4N–4P e encerradas na 4P; a leitura em projetor ficou com a L29.

**Natureza da UML nesta disciplina:** segundo o material de aula "UML — Modelagem do Sistema" (HTML fornecido pela equipe ao ChatGPT, não versionado neste repositório), a UML é usada como **esboço seletivo para comunicação**: um diagrama incompleto não é necessariamente defeituoso, desde que o conteúdo apresentado esteja correto e cumpra sua finalidade. Por isso, nenhuma classe foi criada só para representar tabelas do SQL, e ausência de classe de domínio não significa ausência de tabela física. O PDF e a transcrição da aula de UML continuam não localizados (L05).

**Revisão técnica da Rodada 4N:** UC-G, CL-G, SQ-G, AT-G e AUD-M2-013 foram revisados em [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md#3-revisão-uml-l20). Não há erro no que está desenhado. Lacunas: máquinas de estados (L19), cenário de replay idempotente sem sequência e conferência tela → atributo.

> ✅ **PENDÊNCIAS L20 e L32 — RESOLVIDAS COM EVIDÊNCIA (Rodada 4P):** a revisão das pendências UML está registrada (revisão técnica, seções 3, 9 e 14), e o formato editável foi decidido em D-16 (SQL, `.mwb`, PNG, links editáveis do Figma e SVG das pranchas da 4P; PNG não é editável). A confirmação do formato pelo professor é a pergunta P-05, e a leitura em projetor fica na L29.

### 17.2 AT-G — Atividades gerais do cuidado colaborativo

- **Modelo editável:** Figma, frame [`6431:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6431-3326), 3800×3920 px, página Modelagem Geral (`6430:3326`).
- **Especificação:** [AT-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/AT-G.md).
- **Situação no manifesto:** `revisado_sem_homologacao`.

**Objetivo e processo representado:** o fluxo vai da criação pendente do perfil até o acompanhamento e a eventual correção versionada de uma execução de cuidado. A especificação define o diagrama como "um recorte de processo" que "não equivale a todas as telas nem a ciclo de estados de um objeto".

**Partições:** Familiar Iniciador / Principal; Sistema / Serviços; Responsável Autorizado. O nome da primeira partição indica que o cadastro inicial (bootstrap) antecede a concessão persistida do papel Principal.

**Principais ações, decisões e caminhos** (3 partições, 10 ações principais, 3 decisões e 2 saídas alternativas, conforme a especificação):

| Etapa | Conteúdo |
|---|---|
| A01 | Cadastrar perfil pendente. |
| D01 | Mínimos de constituição? **Sim:** A02, constituir a rede operacional de forma atômica, com exatamente um Familiar Principal vigente e ao menos um Profissional. **Não:** E01, manter o perfil pendente e sem acesso ao cuidado (fim alternativo). |
| A03–A04 | Organizar plantões, tarefas e regime; gerar a programação validando horário e responsável. |
| A05 | Solicitar acesso ao detalhamento e à operação de registro; nenhum dado protegido é exibido antes da autorização. |
| D02 | Autorização e contexto válidos? **Sim:** A06, consultar o dia e informar a execução realizada. **Não:** E02, bloquear, negar e auditar, sem criar fato clínico (fim alternativo). |
| A07 | Revalidar o contexto de escrita no commit e persistir o original imutável, com autoria e tempo. |
| A08 | Acompanhar o histórico autorizado. |
| D03 | Correção necessária? **Não:** fim. **Sim:** A09, solicitar correção justificada com permissão efetiva atual para o mesmo tipo; A10, revalidar a escrita, persistir nova versão preservando o original e auditar. |

**Limitações da evidência:**

- Não há PNG versionado do AT-G; a evidência é a especificação e o frame no Figma.
- A especificação registra que o diagrama representa o fluxo principal "sem prometer" que todos os caminhos estão navegáveis no protótipo (AUD-M2-013).
- A trilha cobre a solicitação de **escrita**, não a consulta isolada da Pessoa Idosa.
- **Pendente,** segundo a própria fonte: validar com a equipe e o professor a semântica das raias, a distinção entre realização do cuidado e registro do fato, e a visibilidade em projetor.

### 17.3 Outros diagramas de atividades e máquinas de estados

- **Atividades:** o AT-G é o único diagrama de atividades do acervo. Entre os 19 artefatos da M2 não há diagrama de atividades, e o [índice da M2](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/implementacao-figma/INDICE-APRESENTACAO-MILESTONE-2.md) registra que "nenhum novo diagrama de atividades ou máquinas de estados está previsto".
- **Máquinas de estados (Rodada 4P, decisão D-01; revisadas na 4P.1):** quatro máquinas produzidas no Figma de trabalho, página `M3 — Complementação UML · Rodada 4P` (`8092:3326`), conforme as especificações finais da [revisão técnica §14](REVISAO_TECNICA_UML_E_BANCO_M3.md#14-especificações-finais-da-rodada-4p). O AT-G continua **não** sendo uma máquina de estados.

| Máquina | Classe · atributo | Estados representados | Frame | Exportações |
|---|---|---|---|---|
| MT-01 | `SolicitacaoTrocaPlantao.status` | PENDENTE, ACEITA, RECUSADA, CANCELADA (cancelamento manual e invalidação automática, RC-01/RC-02) | [`8093:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8093-3326) | [PNG](img/uml/m3-4p/MT-01_8093-3326.png) · [SVG](img/uml/m3-4p/MT-01_8093-3326.svg) |
| MT-02 | `Tarefa.status` | PENDENTE, CONCLUIDA, CANCELADA (só no contexto de DB-028) | [`8094:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8094-3326) | [PNG](img/uml/m3-4p/MT-02_8094-3326.png) · [SVG](img/uml/m3-4p/MT-02_8094-3326.svg) |
| MT-03 | `Plantao.situacao` | AGENDADO, CANCELADO; "encerrado" como condição derivada; CONCLUIDO reservado, não desenhado | [`8095:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8095-3326) | [PNG](img/uml/m3-4p/MT-03_8095-3326.png) · [SVG](img/uml/m3-4p/MT-03_8095-3326.svg) |
| MT-04 | `Anexo.estadoTecnico` | PENDENTE, VALIDADO, REJEITADO (estado técnico) | [`8095:3364`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8095-3364) | [PNG](img/uml/m3-4p/MT-04_8095-3364.png) · [SVG](img/uml/m3-4p/MT-04_8095-3364.svg) |

- **Ausências justificadas:** `RedeCuidado` tem um único estado alcançável na V1, porque ENCERRADA está reservado e fora do escopo (D-04). `Auditoria.resultado` classifica um evento imutável, sem transições.
- **Notação:** a transição inicial não tem gatilho nem guarda (pré-condições em nota, Rodada 4P.1); as demais setas têm evento, guarda e efeito; MT-01 TR-5 inclui o encerramento temporal (DC-01) em linha contínua; operações rejeitadas (409, 403, replay) ficam em nota, não como transições; não há estados inalcançáveis.
- **Natureza:** as regras candidatas estão em [DECISOES_E_REGRAS_CANDIDATAS_M3.md](DECISOES_E_REGRAS_CANDIDATAS_M3.md), autorizadas pelo usuário e **integradas como candidatas** na branch do PR #140 (Rodada 4P.2). Ainda **não** têm aprovação coletiva (merge após revisão). Os diagramas não são homologados.
- **Decisão tomada (Rodada 4P, D-01):** produzir as máquinas de troca, tarefa, plantão e anexo, em vez de registrar "não aplicável" (a antiga decisão D2 do PR #139, não mesclado, fica superada).
- **Fundamentação (Rodada 4N):** pela regra da aula (procurar `status`, `situacao` ou `estado`), seis classes têm atributo de ciclo de vida. A recomendação é produzir as máquinas de `SolicitacaoTrocaPlantao` e `Tarefa`, e a de `Plantao` depois que a equipe decidir o evento de CONCLUIDO, além de justificar `RedeCuidado`, `Anexo` e `Auditoria`. Detalhes em [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md#4-máquinas-de-estados-l19); nenhum diagrama foi criado.
- **Especificações preliminares (Rodada 4O):** estados, eventos, guardas, efeitos, autorização e origem de cada transição de troca (MT-01), tarefa (MT-02), plantão (MT-03, depois da decisão sobre CONCLUIDO) e anexo (MT-04), com a justificativa para rede e auditoria, em [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md#10-especificações-preliminares-das-máquinas-de-estados). Um 409 é tratado como operação rejeitada, sem transição. As decisões estão na pauta D-01 a D-05 de [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#g1-decisões-da-equipe).

> ✅ **PENDÊNCIA L19 — RESOLVIDA COM EVIDÊNCIA (Rodada 4P):** decisão D-01 registrada e máquinas MT-01 a MT-04 produzidas, com ausências justificadas. Leitura em projetor: L29.

## 18. Diagramas de sequência

Quatro diagramas de sequência: três por domínio, da M2, e um geral, da Modelagem Geral. Para a natureza das evidências, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720).

| ID | Domínio | Interação | Frame Figma | Evidência visual |
|---|---|---|---|---|
| SQ-01 | A — Pessoas, Identidade e Rede | Sequência — Autenticação e autorização | [`6257:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6257-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6257-3484.png) |
| SQ-02 | B — Organização dos Cuidados | Sequência — Troca de plantão | [`6265:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6265-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6265-3484.png) |
| SQ-03 | C — Registros e Acompanhamento | Sequência — Administração de medicamento | [`6273:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6273-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6273-3484.png) |
| SQ-G | Geral (todos os domínios) | Sequência integrada do registro do cuidado | [`6433:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6433-3326) | Sem PNG versionado; especificação em [SQ-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/SQ-G.md) |

### 18.1 SQ-01 — Autenticação e autorização

- **Domínio:** A — Pessoas, Identidade e Rede.
- **Título no índice da M2:** Sequência — Autenticação e autorização.
- **Modelo editável:** Figma, frame [`6257:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6257-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6257-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6257-3484.png), captura histórica de 2026-10-16.
- **Objetivo:** representar a interação de autenticação e autorização do domínio A.
- **Correções registradas depois da captura** ([STATUS](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md)):
  - AUD-M2-004: pontas de chamada fechadas e preenchidas.
  - AUD-M2-005: a autenticação permanece no serviço representado no SQ-01, e a operação `Usuario.autenticar()` foi removida do CL-01.
  - AUD-M2-010: a assinatura `Auditoria.registrarEvento(resultado, contextoSanitizado)` foi reconciliada com o SQ-01 no CL-03.
- **Situação:** correções técnicas registradas; homologação acadêmica não comprovada.

![SQ-01 — versão candidata corrigida (Rodada 4P.4)](img/uml/m3-4p4/SQ-01-C_8134-3326.png)

*SQ-01 — versão candidata da Rodada 4P.4, frame [`8134:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8134-3326) no Figma de trabalho; [SVG](img/uml/m3-4p4/SQ-01-C_8134-3326.svg) · [PNG](img/uml/m3-4p4/SQ-01-C_8134-3326.png); auditoria em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6257-3484.png?raw=true) (manifesto da auditoria M2; pode não refletir correções posteriores, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)) · [exportação do original M2](img/uml/m2/SQ-01_6257-3484.png).*

> **Correção visual candidata (complemento da Rodada 4P.4):** SQ-01-C, frame [`8134:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8134-3326) no Figma de trabalho, corrige sobreposições e conectores do original sem mudança semântica; exportações [`PNG`](img/uml/m3-4p4/SQ-01-C_8134-3326.png) e [`SVG`](img/uml/m3-4p4/SQ-01-C_8134-3326.svg). Inventário: [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).

### 18.2 SQ-02 — Troca de plantão

- **Domínio:** B — Organização dos Cuidados.
- **Título no índice da M2:** Sequência — Troca de plantão.
- **Modelo editável:** Figma, frame [`6265:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6265-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6265-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6265-3484.png), captura histórica de 2026-10-16.
- **Objetivo:** representar a troca de plantão, coerente com a decisão V1 de troca de responsável de um plantão (DB-006, ver [capítulo 4](#4-concepção-do-sistema)).
- **Correções registradas depois da captura** ([STATUS](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md)):
  - AUD-M2-004: pontas de chamada.
  - AUD-M2-006: revalidação de versão e contexto na resposta, e novo operando `alt` de conflito 409. Mantêm-se seis lifelines e a versão esperada.
- **Limitação declarada:** "validação ainda é de modelagem, não prova de concorrência de backend". A auditoria também não demonstrou um fluxo navegável de solicitar e responder troca no protótipo (AUD-M2-013).

![SQ-02 — versão candidata corrigida (Rodada 4P.4)](img/uml/m3-4p4/SQ-02-C_8119-3326.png)

*SQ-02 — versão candidata da Rodada 4P.4, frame [`8119:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8119-3326) no Figma de trabalho; [SVG](img/uml/m3-4p4/SQ-02-C_8119-3326.svg) · [PNG](img/uml/m3-4p4/SQ-02-C_8119-3326.png); auditoria em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6265-3484.png?raw=true) (manifesto da auditoria M2; pode não refletir correções posteriores, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)) · [exportação do original M2](img/uml/m2/SQ-02_6265-3484.png).*

> **Versão candidata (Rodada 4P.4):** guardas de aceite e recusa exigem a solicitação PENDENTE; o 409 vale para quem está autorizado e encontra a solicitação não pendente ou a versão obsoleta (devolve o estado atual); o 403 nega e audita quem não tem vínculo vigente, sem expor a solicitação; atualização condicional `WHERE status = PENDENTE` e nota de referência para cancelamento (RC-01) e invalidação (RC-02, DC-01). Frame [`8119:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8119-3326) no Figma de trabalho (página `8117:3326`); exportações [`PNG`](img/uml/m3-4p4/SQ-02-C_8119-3326.png) e [`SVG`](img/uml/m3-4p4/SQ-02-C_8119-3326.svg). O original permanece no Figma canônico; regras candidatas, sem aprovação coletiva.

### 18.3 SQ-03 — Administração de medicamento

- **Domínio:** C — Registros e Acompanhamento.
- **Título no índice da M2:** Sequência — Administração de medicamento.
- **Modelo editável:** Figma, frame [`6273:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6273-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6273-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6273-3484.png), captura histórica de 2026-10-16.
- **Objetivo:** representar o registro de administração de medicamento no domínio C.
- **Correções registradas depois da captura** ([STATUS](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md)):
  - AUD-M2-004: pontas de chamada.
  - AUD-M2-010: a assinatura `AdministracaoMedicamento.registrar(realizadaEm, autor)` foi reconciliada entre o CL-03 e o SQ-03.
- **Limitação:** a auditoria não demonstrou um fluxo navegável de registrar administração no protótipo (AUD-M2-013).

![SQ-03 — versão candidata corrigida (Rodada 4P.4)](img/uml/m3-4p4/SQ-03-C_8135-3326.png)

*SQ-03 — versão candidata da Rodada 4P.4, frame [`8135:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8135-3326) no Figma de trabalho; [SVG](img/uml/m3-4p4/SQ-03-C_8135-3326.svg) · [PNG](img/uml/m3-4p4/SQ-03-C_8135-3326.png); auditoria em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6273-3484.png?raw=true) (manifesto da auditoria M2; pode não refletir correções posteriores, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)) · [exportação do original M2](img/uml/m2/SQ-03_6273-3484.png).*

> **Correção visual candidata (complemento da Rodada 4P.4):** SQ-03-C, frame [`8135:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8135-3326) no Figma de trabalho, corrige sobreposições e conectores do original sem mudança semântica; exportações [`PNG`](img/uml/m3-4p4/SQ-03-C_8135-3326.png) e [`SVG`](img/uml/m3-4p4/SQ-03-C_8135-3326.svg). Inventário: [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).

### 18.4 SQ-G — Sequência integrada do registro do cuidado

- **Modelo editável:** Figma, frame [`6433:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6433-3326), 4850×3600 px.
- **Especificação:** [SQ-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/SQ-G.md). **Situação no manifesto:** `revisado_sem_homologacao`.
- **Cenário:** rede operacional e leitura do detalhamento do dia autorizada. É uma interação focal que atravessa agenda, autorização, administração de medicação e governança; não cobre a criação da rede nem todo o uso do sistema.
- **Estrutura:** 7 participantes, 15 mensagens (M01–M15) mais o retorno M09R, um fragmento `alt` (nova execução válida × acesso negado ou contexto inválido) e 9 barras de ativação.
- **Participantes:** Responsável autorizado (actor); Interface de Cuidados (boundary); Serviço de Agenda, Autorização Contextual, Serviço de Administração e Serviço de Auditoria (control, marcados como inferência); AdministraçãoMedicamento (entity).
- **Regras representadas:** o ramo negado não cria administração nem dispara N03; a negação é auditada mesmo se a transação de domínio for revertida (DB-038).

**Limitações da evidência:**

- Os serviços de controle são **inferência arquitetural**; não comprovam código implementado. Agenda, Autorização e Auditoria não constam como lifelines do SQ-03.
- **Pendente,** segundo a fonte: revisão independente de guardas, retornos e critérios Gherkin. Leitura negada, replay idempotente, 409 e indisponibilidade de auditoria são cenários não desenhados.
- **Replay idempotente (Rodada 4O):** especificação preliminar das alternativas (primeira execução, repetição, payload diferente, conflito e negação), com os limites das restrições SQL, em [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md#12-especificação-preliminar--sequência-de-replay-idempotente-e-conflito-de-payload). O diagrama depende da decisão D-06.
- A leitura em projetor não foi testada.
- Não há PNG versionado.

### 18.5 SQ-IDEM — Conclusão idempotente de tarefa (Rodada 4P)

- **Modelo editável:** Figma de trabalho, frame [`8096:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8096-3326), página `M3 — Complementação UML · Rodada 4P`.
- **Exportações:** [`img/uml/m3-4p/SQ-IDEM_8096-3326.png`](img/uml/m3-4p/SQ-IDEM_8096-3326.png) (4096 px no lado maior, limite do exportador) e [SVG](img/uml/m3-4p/SQ-IDEM_8096-3326.svg).
- **Especificação:** [revisão técnica §14.6](REVISAO_TECNICA_UML_E_BANCO_M3.md#146-sq-idem--conclusão-idempotente-de-tarefa); ordem harmonizada RC-06 (decisão D-06).
- **Estrutura:**
  - 7 participantes; Serviço de Tarefas como inferência; registro de idempotência como estrutura técnica.
  - 18 mensagens e três fragmentos `alt` aninhados: negação; replay legítimo; chave reutilizada; chave nova, com já concluída, conflito de versão e primeira execução.
- **Revisão da Rodada 4P.2:** o operando C1 passou a cobrir tarefa em estado final (CONCLUIDA **ou CANCELADA**), mesmo com versão esperada válida; a transação é encerrada em todos os ramos (A/B sem escrita, C1/C2 ROLLBACK, C3 COMMIT).
- **Revisão da Rodada 4P.1 (limites transacionais):** BEGIN em 6; reserva atômica da chave na mesma transação (9, proposta técnica); revalidação da autorização após o bloqueio (10); ROLLBACK nos ramos C1/C2, que desfaz a reserva, de modo que nenhum comando fica EM_ANDAMENTO por rejeição ordinária; COMMIT em 16 (ver [revisão técnica §15.4](REVISAO_TECNICA_UML_E_BANCO_M3.md#154-sq-idem--limites-transacionais)).
- **Regras representadas:**
  - a autorização vigente é revalidada **antes** de revelar o resultado armazenado;
  - o replay legítimo é detectado **antes** da rejeição por versão;
  - N03 só depois da confirmação;
  - negação auditada em transação separada (DB-038).
- **Limitações:** EM_ANDAMENTO concorrente, FALHOU, expiração e canonicalização do payload não são especificados, e o diagrama não inventa esse tratamento. HTTP e nomes de resposta são recomendações do doc. 33. Não homologado.

## 19. Diagramas de classes

Quatro diagramas de classes: três por domínio e um núcleo integrado. Nenhuma classe, associação ou multiplicidade foi acrescentada aqui. Os elementos citados são os confirmados nas fontes consultadas; o conteúdo integral de cada diagrama está no Figma e nas especificações por domínio, não reproduzidas nesta rodada.

| ID | Domínio | Perspectiva | Frame Figma | Evidência visual |
|---|---|---|---|---|
| CL-01 | A — Pessoas, Identidade e Rede | Classes — Pessoas, Identidade e Rede | [`6255:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6255-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6255-3484.png) |
| CL-02 | B — Organização dos Cuidados | Classes — Organização dos Cuidados | [`6263:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6263-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6263-3484.png) |
| CL-03 | C — Registros e Acompanhamento | Classes — Registros, Saúde e Rastreabilidade | [`6272:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6272-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6272-3484.png) |
| CL-G | Geral (todos os domínios) | Núcleo conceitual integrado de classes | [`6434:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6434-3326) | Sem PNG versionado; especificação em [CL-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/CL-G.md) |

### 19.1 CL-01 — Pessoas, Identidade e Rede

- **Domínio:** A — Pessoas, Identidade e Rede.
- **Título no índice da M2:** Classes — Pessoas, Identidade e Rede.
- **Modelo editável:** Figma, frame [`6255:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6255-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6255-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6255-3484.png), captura histórica de 2026-10-16.
- **Propósito:** modelo conceitual do domínio A.
- **Classes citadas nas fontes consultadas** (lista não exaustiva): `Usuario`, `PessoaIdosa`, `RedeCuidado`, `MembroRede` e `AtribuicaoPapelFamiliar`, pela coluna de origem CL01-R01 a CL01-R05 do CL-G; `ContatoImportante`, pelo AUD-M2-007.
- **Correções registradas depois da captura** ([STATUS](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md)):
  - AUD-M2-005: removida a operação inferida `Usuario.autenticar()`.
  - AUD-M2-007: `ContatoImportante.telefone: String` obrigatório.
  - AUD-M2-008: ajustes de rótulos.

![CL-01 — versão candidata corrigida (Rodada 4P.4)](img/uml/m3-4p4/CL-01-C_8126-3326.png)

*CL-01 — versão candidata da Rodada 4P.4, frame [`8126:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8126-3326) no Figma de trabalho; [SVG](img/uml/m3-4p4/CL-01-C_8126-3326.svg) · [PNG](img/uml/m3-4p4/CL-01-C_8126-3326.png); auditoria em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6255-3484.png?raw=true) (manifesto da auditoria M2; pode não refletir correções posteriores, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)) · [exportação do original M2](img/uml/m2/CL-01_6255-3484.png).*

> **Correção visual candidata (complemento da Rodada 4P.4):** CL-01-C, frame [`8126:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8126-3326) no Figma de trabalho, corrige sobreposições e conectores do original sem mudança semântica; exportações [`PNG`](img/uml/m3-4p4/CL-01-C_8126-3326.png) e [`SVG`](img/uml/m3-4p4/CL-01-C_8126-3326.svg). Inventário: [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).

### 19.2 CL-02 — Organização dos Cuidados

- **Domínio:** B — Organização dos Cuidados.
- **Título no índice da M2:** Classes — Organização dos Cuidados.
- **Modelo editável:** Figma, frame [`6263:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6263-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6263-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6263-3484.png), captura histórica de 2026-10-16.
- **Propósito:** modelo conceitual do domínio B.
- **Classes citadas nas fontes consultadas** (lista não exaustiva): `MembroRede`, `Plantao`, `SolicitacaoTrocaPlantao`, `Tarefa` e `ConclusaoTarefa`, pela coluna de origem CL02-R01 a CL02-R06 do CL-G.
- **Correção AUD-M2-001** ([STATUS](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md)): multiplicidades da troca. Solicitante e destinatário: `1` junto a MembroRede e `0..*` junto à Solicitação. Respondente: `0..1` junto a MembroRede e `0..*` junto à Solicitação. Houve também ajustes visuais (AUD-M2-008).

![CL-02 — versão candidata corrigida (Rodada 4P.4)](img/uml/m3-4p4/CL-02-C_8117-3327.png)

*CL-02 — versão candidata da Rodada 4P.4, frame [`8117:3327`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8117-3327) no Figma de trabalho; [SVG](img/uml/m3-4p4/CL-02-C_8117-3327.svg) · [PNG](img/uml/m3-4p4/CL-02-C_8117-3327.png); auditoria em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6263-3484.png?raw=true) (manifesto da auditoria M2; pode não refletir correções posteriores, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)) · [exportação do original M2](img/uml/m2/CL-02_6263-3484.png).*

> **Versão candidata (Rodada 4P.4):** `SolicitacaoTrocaPlantao` ganha os metadados e a autoria do encerramento `[0..1]` (MIG-01) e as operações `cancelar()` e `invalidar(motivo)`. Frame [`8117:3327`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8117-3327) no Figma de trabalho (página `8117:3326`); exportações [`PNG`](img/uml/m3-4p4/CL-02-C_8117-3327.png) e [`SVG`](img/uml/m3-4p4/CL-02-C_8117-3327.svg). O original permanece no Figma canônico; regras candidatas, sem aprovação coletiva.

### 19.3 CL-03 — Registros, Saúde e Rastreabilidade

- **Domínio:** C — Registros e Acompanhamento.
- **Título no índice da M2:** Classes — Registros, Saúde e Rastreabilidade.
- **Modelo editável:** Figma, frame [`6272:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6272-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6272-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6272-3484.png), captura histórica de 2026-10-16.
- **Propósito:** modelo conceitual do domínio C.
- **Classes citadas nas fontes consultadas** (lista não exaustiva): `Medicamento`, `RegimeMedicamento`, `HorarioRegime`, `OcorrenciaProgramada`, `AdministracaoMedicamento`, `RegistroCuidado` e `CorrecaoRegistro`, pela coluna de origem CL03-R01 a CL03-R05 do CL-G; `Auditoria`, pelo AUD-M2-010.
- **Correções registradas depois da captura** ([STATUS](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md)):
  - AUD-M2-010: assinaturas reconciliadas com SQ-01 e SQ-03.
  - AUD-M2-008: desalinhamentos residuais do CL-03 "ainda sujeitos a conferência".

![CL-03 — versão candidata corrigida (Rodada 4P.4)](img/uml/m3-4p4/CL-03-C_8127-3326.png)

*CL-03 — versão candidata da Rodada 4P.4, frame [`8127:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8127-3326) no Figma de trabalho; [SVG](img/uml/m3-4p4/CL-03-C_8127-3326.svg) · [PNG](img/uml/m3-4p4/CL-03-C_8127-3326.png); auditoria em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6272-3484.png?raw=true) (manifesto da auditoria M2; pode não refletir correções posteriores, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)) · [exportação do original M2](img/uml/m2/CL-03_6272-3484.png).*

> **Correção visual candidata (complemento da Rodada 4P.4):** CL-03-C, frame [`8127:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8127-3326) no Figma de trabalho, corrige sobreposições e conectores do original sem mudança semântica; exportações [`PNG`](img/uml/m3-4p4/CL-03-C_8127-3326.png) e [`SVG`](img/uml/m3-4p4/CL-03-C_8127-3326.svg). Inventário: [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).

### 19.4 CL-G — Núcleo conceitual integrado de classes

- **Modelo editável:** Figma, frame [`6434:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6434-3326), 4930×3780 px.
- **Especificação:** [CL-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/CL-G.md). **Situação no manifesto:** `revisado_sem_homologacao`.
- **Estrutura:** 16 classes, 18 associações e 36 valores de multiplicidade (13 relações preexistentes e 5 incluídas na quarta rodada de auditoria, em 27/10/2026).
- **Classes:** `Usuario`, `PessoaIdosa`, `RedeCuidado`, `MembroRede`, `AtribuicaoPapelFamiliar`, `Plantao`, `SolicitacaoTrocaPlantao`, `Tarefa`, `ConclusaoTarefa`, `Medicamento`, `RegimeMedicamento`, `HorarioRegime`, `OcorrenciaProgramada`, `AdministracaoMedicamento`, `RegistroCuidado` e `CorrecaoRegistro`.

**Associações registradas na especificação** (multiplicidades na ordem Classe 1 / Classe 2):

| ID | Associação | Multiplicidades | Origem |
|---|---|---|---|
| R01 | Usuario — PessoaIdosa | 0..1 / 0..1 | CL01-R01 |
| R02 | PessoaIdosa — RedeCuidado | 1 / 0..1 | CL01-R02 |
| R03 | RedeCuidado — MembroRede | 1 / 1..* (operacional) | CL01-R03 |
| R04 | MembroRede — AtribuicaoPapelFamiliar | 1 / 0..* | CL01-R05 |
| R05 | MembroRede — Plantao | 1 / 0..* | CL02-R01 |
| R06 | MembroRede — Tarefa | 0..1 / 0..* | CL02-R04 |
| R07 | Plantao — SolicitacaoTrocaPlantao | 1 / 0..* | CL02-R02 |
| R08 | Tarefa — ConclusaoTarefa | 1 / 0..1 | CL02-R05 |
| R09 | Medicamento — RegimeMedicamento | 1 / 0..* | CL03-R01 |
| R10 | RegimeMedicamento — HorarioRegime | 1 / 0..* | CL03-R02 |
| R11 | HorarioRegime — OcorrenciaProgramada | 0..1 / 0..* | CL03-R03 |
| R12 | OcorrenciaProgramada — AdministracaoMedicamento | 0..1 / 0..1 | CL03-R04 |
| R13 | RegistroCuidado — CorrecaoRegistro | 1 / 0..* | CL03-R05 |
| R14 | Usuario — MembroRede | 1 / 0..* | CL01-R04 |
| R15 | SolicitacaoTrocaPlantao — MembroRede (solicitante) | 0..* / 1 | CL02-R03a |
| R16 | SolicitacaoTrocaPlantao — MembroRede (destinatário) | 0..* / 1 | CL02-R03b |
| R17 | SolicitacaoTrocaPlantao — MembroRede (respondente) | 0..* / 0..1 | CL02-R03c |
| R18 | MembroRede — ConclusaoTarefa (executor) | 1 / 0..* | CL02-R06 |

**Limitações da evidência:**

- O modelo é **seletivo**: `ContatoImportante`, `Compromisso`, `Consulta`, `Anexo` e outras classes do catálogo original não foram incorporadas, e seus vínculos não são representados.
- A relação `Tarefa–OcorrenciaProgramada` depende de decisão de derivação conceitual (DB-029) e não foi desenhada.
- O diagrama de classes não é o DER; associações não foram criadas por coincidência de chave estrangeira.
- **Pendente,** segundo o termo e o README da Modelagem Geral: revisão acadêmica externa da semântica das multiplicidades e das classes omitidas do recorte.
- Não há PNG versionado.

> **Versão candidata (Rodada 4P.4):** só `SolicitacaoTrocaPlantao` muda (encerramento resumido, `cancelar()` e `invalidar()`); as 16 classes e 18 associações são preservadas. Frame [`8121:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8121-3326) no Figma de trabalho (página `8117:3326`); exportações [`PNG`](img/uml/m3-4p4/CL-G-C_8121-3326.png) e [`SVG`](img/uml/m3-4p4/CL-G-C_8121-3326.svg). O original permanece no Figma canônico; regras candidatas, sem aprovação coletiva.

## 20. Diagramas de casos de uso

Quatro diagramas de casos de uso: três por domínio e uma visão sistêmica. Este capítulo trata dos **diagramas**. A especificação textual dos casos de uso (fluxos, pré e pós-condições) é assunto do [capítulo 21](#21-especificação-dos-casos-de-uso), ainda pendente. Para a natureza das evidências, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720).

| ID | Domínio | Finalidade | Frame Figma | Evidência visual |
|---|---|---|---|---|
| UC-01 | A — Pessoas, Identidade e Rede | Casos de Uso — Pessoas, Identidade e Rede | [`6250:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6250-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6250-3484.png) |
| UC-02 | B — Organização dos Cuidados | Casos de Uso — Organização dos Cuidados | [`6262:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6262-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6262-3484.png) |
| UC-03 | C — Registros e Acompanhamento | Casos de Uso — Registros e Acompanhamento | [`6270:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6270-3484) | [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6270-3484.png) |
| UC-G | Geral (todos os domínios) | Visão sistêmica de casos de uso essenciais | [`6432:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6432-3326) | Sem PNG versionado; especificação em [UC-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/UC-G.md) |

### 20.1 UC-01 — Pessoas, Identidade e Rede

- **Domínio:** A — Pessoas, Identidade e Rede.
- **Título no índice da M2:** Casos de Uso — Pessoas, Identidade e Rede.
- **Modelo editável:** Figma, frame [`6250:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6250-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6250-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6250-3484.png), captura histórica de 2026-10-16.
- **Finalidade:** casos de uso do domínio A.
- **Origem documental:** contrato UC-01 em `docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/` (não reproduzido nesta rodada).
- **Correções registradas depois da captura:** nenhuma específica do UC-01 no STATUS.

![UC-01 — exportação atual do original M2](img/uml/m2/UC-01_6250-3484.png)

*UC-01 — exportação atual do frame da M2 (aprovado na auditoria individual, sem versão candidata); [PNG](img/uml/m2/UC-01_6250-3484.png). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6250-3484.png?raw=true) (manifesto da auditoria M2; ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)).*

### 20.2 UC-02 — Organização dos Cuidados

- **Domínio:** B — Organização dos Cuidados.
- **Título no índice da M2:** Casos de Uso — Organização dos Cuidados.
- **Modelo editável:** Figma, frame [`6262:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6262-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6262-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6262-3484.png), captura histórica de 2026-10-16.
- **Finalidade:** casos de uso do domínio B.
- **Origem documental:** contrato UC-02 em `docs/uml/especificacao-para-figma/dominio-B-organizacao/`.
- **Correção registrada depois da captura:** AUD-M2-008, correção visual dos desvios de UC02-C10 ([STATUS](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md)).
- **Uso posterior:** o UC-G usa o UC-02 como base para o caso *Solicitar troca de plantão*.

![UC-02 — versão candidata corrigida (Rodada 4P.4)](img/uml/m3-4p4/UC-02-C_8118-3326.png)

*UC-02 — versão candidata da Rodada 4P.4, frame [`8118:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8118-3326) no Figma de trabalho; [SVG](img/uml/m3-4p4/UC-02-C_8118-3326.svg) · [PNG](img/uml/m3-4p4/UC-02-C_8118-3326.png); auditoria em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6262-3484.png?raw=true) (manifesto da auditoria M2; pode não refletir correções posteriores, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)) · [exportação do original M2](img/uml/m2/UC-02_6262-3484.png).*

> **Versão candidata (Rodada 4P.4):** novo caso "Cancelar a própria solicitação pendente" (fluxo A-C1 de U-16; só o solicitante autorizado, RC-01) e a regra automática NT-02 (invalidação), que não é caso de uso. Frame [`8118:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8118-3326) no Figma de trabalho (página `8117:3326`); exportações [`PNG`](img/uml/m3-4p4/UC-02-C_8118-3326.png) e [`SVG`](img/uml/m3-4p4/UC-02-C_8118-3326.svg). O original permanece no Figma canônico; regras candidatas, sem aprovação coletiva.

### 20.3 UC-03 — Registros e Acompanhamento

- **Domínio:** C — Registros e Acompanhamento.
- **Título no índice da M2:** Casos de Uso — Registros e Acompanhamento.
- **Modelo editável:** Figma, frame [`6270:3484`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6270-3484), página da apresentação da M2 (`6103:3636`).
- **Evidência visual:** [`6270-3484.png`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6270-3484.png), captura histórica de 2026-10-16.
- **Finalidade:** casos de uso do domínio C.
- **Origem documental:** contrato UC-03 em `docs/uml/especificacao-para-figma/dominio-C-registros/`.
- **Correção registrada depois da captura:** AUD-M2-008, correção visual de quatro relações ([STATUS](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md)).

![UC-03 — versão candidata corrigida (Rodada 4P.4)](img/uml/m3-4p4/UC-03-C_8136-3326.png)

*UC-03 — versão candidata da Rodada 4P.4, frame [`8136:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8136-3326) no Figma de trabalho; [SVG](img/uml/m3-4p4/UC-03-C_8136-3326.svg) · [PNG](img/uml/m3-4p4/UC-03-C_8136-3326.png); auditoria em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Evidência histórica: [captura de 16/10/2026](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/6270-3484.png?raw=true) (manifesto da auditoria M2; pode não refletir correções posteriores, ver a [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)) · [exportação do original M2](img/uml/m2/UC-03_6270-3484.png).*

> **Correção visual candidata (complemento da Rodada 4P.4):** UC-03-C, frame [`8136:3326`](https://www.figma.com/design/ljFSoPfNcvDgZtdR2sHmti/?node-id=8136-3326) no Figma de trabalho, corrige sobreposições e conectores do original sem mudança semântica; exportações [`PNG`](img/uml/m3-4p4/UC-03-C_8136-3326.png) e [`SVG`](img/uml/m3-4p4/UC-03-C_8136-3326.svg). Inventário: [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md).

### 20.4 UC-G — Visão sistêmica de casos de uso essenciais

- **Modelo editável:** Figma, frame [`6432:3326`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=6432-3326), 5000×3540 px.
- **Especificação:** [UC-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/UC-G.md). **Situação no manifesto:** `revisado_sem_homologacao`.
- **Estrutura:** 4 atores selecionados e 16 casos de uso com 16 associações representativas.
- **Notação:** sem `include`, `extend` ou generalização; Plantonista Atual não é ator; N01–N04 são consequências, não casos de uso.

| Ator | Casos exemplificados (UC-G.md) |
|---|---|
| Familiar Principal | Cadastrar/manter perfil; constituir e gerir rede; gerenciar plantões; exportar histórico CSV |
| Familiar de Apoio / Emergência (com vínculo vigente e permissões contextuais) | Consultar calendário; solicitar troca de plantão conforme vínculo; registrar cuidado e corrigir registro somente quando a permissão efetiva para o tipo e a ação estiver satisfeita |
| Profissional da Saúde | Cadastrar medicamento; registrar administração; registrar consulta; anexar documento, sempre no domínio permitido |
| Pessoa Idosa | Consultar próprio perfil; consultar próprio cuidado; consultar histórico; consultar emergência — exclusivamente leitura |

**Limitações da evidência:**

- O posicionamento por linha não significa exclusividade.
- A prancha **não** substitui UC-01 a UC-03 e **não** cobre as 36 US: o termo de 27/10/2026 a descreve como "16 casos de uso executivos, não cobertura integral de 36 US".
- **Pendente,** segundo a fonte: validação completa das 16 associações e de sua cobertura RF/US.
- Não há PNG versionado.

> **Rodada 4P.4 — omissão didática justificada:** UC-G, SQ-G e AT-G não detalham a troca de plantão e não ganharam versão candidata; a troca está no UC-02, no SQ-02, no CL-02 candidatos e nas máquinas MT-01 e MT-03.

## 21. Especificação dos casos de uso

**Situação: documentado (32 de 32 casos especificados), com lacunas e pendências registradas.** A Rodada 4D.1 fez o **inventário e a rastreabilidade** dos casos de uso (seções 21.1–21.5). A Rodada 4D.2-A acrescentou a **especificação formal dos 11 casos do domínio A** ([seção 21.6](#216-especificação-formal--domínio-a-pessoas-identidade-e-rede)), a partir dos critérios de aceite aprovados (P01/#73) e das regras de negócio. A Rodada 4D.2-B acrescentou o domínio B ([seção 21.7](#217-especificação-formal--domínio-b-organização-dos-cuidados)). A Rodada 4D.2-C1 acrescentou a primeira parte do domínio C, U-22 a U-26 ([seção 21.8](#218-especificação-formal--domínio-c-parte-1-diário-histórico-e-medicamentos)). A Rodada 4D.2-C2 concluiu o domínio C, de U-28 a U-36 ([seção 21.9](#219-especificação-formal--domínio-c-parte-2-registros-e-governança)), e corrigiu duas formulações da seção 21.8 (U-24 e U-26). Os **32 casos inventariados estão formalmente especificados**. As lacunas da seção 21.5 e as pendências de cada caso continuam em aberto, e nada disso constitui implementação, teste ou homologação acadêmica.

### 21.1 Método

1. **Fontes:** os contratos dos diagramas de casos de uso por domínio, a visão sistêmica UC-G e os índices canônicos de RF/RNF/US. Todos os textos de identificação e objetivo foram copiados das fontes.
2. **Extração:** cada linha `U-XX` e cada nota `NT-XX` foi lida das tabelas dos três documentos de domínio. Os vínculos RF/US vêm **somente** da coluna de requisitos de cada linha. Os atores vêm das conexões explícitas ator → caso do próprio documento.
3. **Conferência automática:**
   - todo RF/RNF e toda US citados existem nos índices canônicos;
   - o RF citado é a origem canônica de ao menos uma US da mesma linha;
   - cada número `CA #` citado corresponde ao comentário de promoção da mesma US em `ACCEPTANCE_CRITERIA.yaml`.
4. **Sem inferência:** vínculos ausentes são registrados como "Não identificado na fonte". Os IDs `U-XX` não são sequenciais nem correspondem aos IDs `US-XXX`.

**Fontes:**

- UC-01: [UC-01.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md).
- UC-02: [UC-02.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md).
- UC-03: [UC-03.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md).
- UC-G: [UC-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/UC-G.md).
- Índices: [REQUIREMENTS_INDEX.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml), [USER_STORIES_INDEX.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml) e [ACCEPTANCE_CRITERIA.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml) (apenas o registro de promoção).

### 21.2 Inventário dos casos identificados

**32 casos de uso** catalogados: UC-01 11, UC-02 9 e UC-03 12. Não há IDs `U-XX` duplicados.

**IDs ausentes na numeração:** U-18, U-27, U-31, U-32. Os documentos não registram casos com esses identificadores, nem explicam a ausência. Nos catálogos de conexões, UC02-C07/C08 e UC03-C07/C11–C14 aparecem como "retiradas" porque a recepção de notificação é evento automático. A relação dessas retiradas com os IDs ausentes **não** está documentada.

| ID | Caso de uso | Domínio (diagrama) | Atores (conexões explícitas) | Objetivo e regras (texto da fonte) |
|---|---|---|---|---|
| U-01 | Cadastrar conta | UC-01 | Pessoa Elegível ao Cadastro (UC01-C01) | Criar conta para uso posterior; não concede papel/permissão por si. |
| U-02 | Autenticar-se | UC-01 | Usuário Cadastrado (UC01-C02); Pessoa Idosa (UC01-C03) | Validar identidade; acesso posterior continua limitado a categoria, vínculo, papel e contexto. |
| U-03 | Cadastrar perfil da Pessoa Idosa | UC-01 | Familiar Principal (UC01-C04) | Criar perfil/contexto; bootstrap segue decisão V1 B3, sem criar Principal antes da constituição válida. |
| U-04 | Atualizar perfil da Pessoa Idosa | UC-01 | Familiar Principal (UC01-C05) | Manter dados atuais autorizados. |
| U-05 | Vincular membro à rede | UC-01 | Familiar Principal (UC01-C06) | Criar vínculo sem violar Principal único ou misturar categoria Profissional e papéis familiares. |
| U-06 | Desvincular membro da rede | UC-01 | Familiar Principal (UC01-C07) | Revogar acesso futuro preservando histórico. |
| U-07 | Gerenciar papéis familiares | UC-01 | Familiar Principal (UC01-C08) | Atribuir/revogar papéis acumuláveis; preservar restrições e Principal único. |
| U-08 | Transferir Familiar Principal | UC-01 | Familiar Principal (UC01-C13) | Transferir a responsabilidade de Principal de forma atômica, mantendo exatamente um Principal ativo. É objetivo próprio de gestão, sem ponto de extensão documentado em U-07. |
| U-09 | Manter contato importante | UC-01 | Usuário Autorizado (UC01-C09) | Consultar e incluir/alterar contato segundo contexto autorizado. |
| U-10 | Consultar informações de emergência | UC-01 | Usuário Autorizado (UC01-C10); Pessoa Idosa (UC01-C11) | Consultar informação autorizada; não amplia edição/administração. |
| U-11 | Consultar o próprio cuidado | UC-01 | Pessoa Idosa (UC01-C12) | Consultar somente recursos autorizados do próprio perfil, sem escrita, administração ou CSV. |
| U-12 | Gerenciar plantões | UC-02 | Usuário Autorizado (UC02-C01) | Criar, alterar ou cancelar plantão; escala reflete operação. |
| U-13 | Consultar escala de cuidados | UC-02 | Usuário Autorizado (UC02-C02) | Ver responsáveis por período autorizado. |
| U-14 | Consultar detalhamento do dia | UC-02 | Usuário Autorizado (UC02-C03) | Ver plantões, cuidados planejados e execuções autorizadas. |
| U-15 | Atribuir responsável ao plantão | UC-02 | Usuário Autorizado (UC02-C04) | Associar responsável ao intervalo; condição Plantonista Atual existe só enquanto ativo. |
| U-16 | Solicitar troca de plantão | UC-02 | Usuário Vinculado (UC02-C05) | Solicitar reorganização de responsabilidade vinculada ao plantão. |
| U-17 | Responder troca de plantão | UC-02 | Usuário Envolvido (UC02-C06) | Aceitar ou recusar solicitação; só aceite aplica troca. |
| U-19 | Registrar compromisso | UC-02 | Usuário Autorizado (UC02-C09) | Registrar compromisso planejado do cuidado. |
| U-20 | Criar e atribuir tarefa | UC-02 | Usuário Autorizado (UC02-C10) | Criar tarefa e atribuir responsável elegível. |
| U-21 | Concluir tarefa | UC-02 | Usuário Responsável (UC02-C11) | Responsável registra conclusão. |
| U-22 | Registrar ocorrência no diário | UC-03 | Usuário com Permissão Efetiva (UC03-C01) | Registrar autoria/data-hora; original imutável. |
| U-23 | Consultar histórico de cuidados | UC-03 | Usuário Autorizado (UC03-C02); Pessoa Idosa (UC03-C03) | Consultar registros autorizados sem alterá-los. |
| U-24 | Cadastrar medicamento | UC-03 | Usuário com Permissão Efetiva (UC03-C04) | Incluir medicamento no cuidado autorizado. |
| U-25 | Registrar posologia e horários | UC-03 | Usuário com Permissão Efetiva (UC03-C05) | Associar posologia/horários a medicamento. |
| U-26 | Registrar administração de medicamento | UC-03 | Usuário com Permissão Efetiva (UC03-C06) | Registrar fato realizado com autoria/data-hora e imutabilidade. |
| U-28 | Registrar sintoma ou intercorrência | UC-03 | Usuário com Permissão Efetiva (UC03-C08) | Registrar fato espontâneo sem classificá-lo como atraso. |
| U-29 | Registrar consulta ou recomendação | UC-03 | Usuário com Permissão Efetiva (UC03-C09) | Registrar informação de saúde preservada. |
| U-30 | Anexar documento ou imagem | UC-03 | Usuário com Permissão Efetiva (UC03-C10) | Anexar a registro compatível com mesma autorização. |
| U-33 | Configurar notificações opcionais | UC-03 | Usuário Autorizado (UC03-C15) | Não desliga eventos obrigatórios. |
| U-34 | Exportar histórico em CSV | UC-03 | Familiar Principal (UC03-C16) | Exportar contexto autorizado, com auditoria. |
| U-35 | Consultar auditoria | UC-03 | Familiar Principal Autorizado (UC03-C17) | Consultar trilha no escopo permitido. |
| U-36 | Corrigir registro | UC-03 | Usuário com Permissão Efetiva (UC03-C18) | Criar nova versão vinculada, nunca sobrescrever. |

**Notas de sistema e de restrição (não são casos de uso):** os documentos registram eventos automáticos e obrigações transversais como notas UML. Eles **não** são objetivos escolhidos por um ator.

| Nota | Diagrama | Conteúdo (fonte) | RF/RNF | US |
|---|---|---|---|---|
| NT-01 | UC-02 | Nota de sistema: N01: Evento automático após atribuição, alteração, cancelamento ou troca, conforme destinatários obrigatórios; não é objetivo selecionado pelo destinatário. | RF10 | US-014 |
| NT-01 | UC-03 | Nota de sistema: N02: Evento automático no horário previsto ao responsável designado/elegível; não é objetivo escolhido pelo destinatário nem caso de uso. | RF17 | US-020 |
| NT-02 | UC-03 | Nota de sistema: N03: Evento automático após registro de cuidado realizado; Principal recebe obrigatoriamente e demais destinatários elegíveis seguem preferência. Não é caso de uso do destinatário. | RF25 | US-029 |
| NT-03 | UC-03 | Nota de sistema: N04: Evento automático após H+15 sem execução registrada confirmada; não prova omissão clínica. Não é caso de uso do destinatário. | RF26 | US-030 |
| NT-04 | UC-03 | Nota de restrição: bloquear e registrar acesso não autorizado: Antes de expor qualquer recurso protegido, bloquear contexto negado e auditar a negação. É obrigação interna transversal, não ator nem caso de uso. | RNF01 | US-035 |

**Colisão de identificador:** `NT-01` é usado em UC-02 e UC-03 para notas diferentes. Nesta documentação, as notas são sempre citadas com o diagrama de origem.

### 21.3 Relação com os diagramas UC-01, UC-02, UC-03 e UC-G

| Diagrama | Casos | Notas | Frame Figma | Capítulo |
|---|---|---|---|---|
| UC-01 | 11 (U-01–U-11) | — | `6250:3484` | [20.1](#201-uc-01--pessoas-identidade-e-rede) |
| UC-02 | 9 (U-12–U-17, U-19–U-21) | NT-01 | `6262:3484` | [20.2](#202-uc-02--organização-dos-cuidados) |
| UC-03 | 12 (U-22–U-26, U-28–U-30, U-33–U-36) | NT-01–NT-04 | `6270:3484` | [20.3](#203-uc-03--registros-e-acompanhamento) |
| UC-G | 16 objetivos executivos | — | `6432:3326` | [20.4](#204-uc-g--visão-sistêmica-de-casos-de-uso-essenciais) |

O título do contrato do UC-03 é "Registros, Acompanhamento e Governança"; o índice da M2 usa "Registros e Acompanhamento" ([capítulo 20](#20-diagramas-de-casos-de-uso)).

**UC-G — cobertura executiva, não integral.** O UC-G seleciona 16 objetivos para leitura executiva. A própria fonte declara que ele "não substitui UC-01–03", que o posicionamento "não significa exclusividade" e que a validação da cobertura RF/US está pendente. O próprio `UC-G.md` **não identifica os casos por `U-XX`**; sua única referência é que *Solicitar troca de plantão* foi "baseado em UC-02". Uma fonte complementar, a [MATRIZ-RASTREABILIDADE-2026-10-27.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md), **documenta a correspondência** entre os 16 objetivos e casos dos domínios ([seção 22.4](#224-casos-de-uso-e-notas)). Essa correspondência é DOCUMENTADA: não prova homologação acadêmica nem cobertura integral, e o posicionamento dos objetivos não implica herança, exclusividade de ator ou autorização automática. Nenhum caso foi acrescentado ao UC-G.

| Ator (UC-G) | Objetivos selecionados (texto da fonte) |
|---|---|
| Familiar Principal | Cadastrar/manter perfil; constituir e gerir rede; gerenciar plantões; exportar histórico CSV |
| Familiar de Apoio / Emergência (com vínculo vigente e permissões contextuais) | Consultar calendário; solicitar troca de plantão conforme vínculo; registrar cuidado e corrigir registro somente quando a permissão efetiva para o tipo e a ação estiver satisfeita |
| Profissional da Saúde | Cadastrar medicamento; registrar administração; registrar consulta; anexar documento, sempre no domínio permitido |
| Pessoa Idosa | Consultar próprio perfil; consultar próprio cuidado; consultar histórico; consultar emergência — exclusivamente leitura |

### 21.4 Matriz preliminar de rastreabilidade

`Caso de uso → Domínio → Atores → RF → US → Fonte`. Só aparecem vínculos expressamente documentados. As regras de negócio (RN) e as referências `CA #` citadas na fonte aparecem à parte.

| Caso | Domínio | Atores | RF/RNF | US | RN citadas | Fonte |
|---|---|---|---|---|---|---|
| U-01 Cadastrar conta | A — Pessoas, Identidade e Rede | Pessoa Elegível ao Cadastro | RF01 | US-001 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-02 Autenticar-se | A — Pessoas, Identidade e Rede | Usuário Cadastrado; Pessoa Idosa | RF02 | US-002, US-036 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-03 Cadastrar perfil da Pessoa Idosa | A — Pessoas, Identidade e Rede | Familiar Principal | RF03 | US-003 | RN-001, RN-004 | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-04 Atualizar perfil da Pessoa Idosa | A — Pessoas, Identidade e Rede | Familiar Principal | RF03 | US-004 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-05 Vincular membro à rede | A — Pessoas, Identidade e Rede | Familiar Principal | RF04 | US-005 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-06 Desvincular membro da rede | A — Pessoas, Identidade e Rede | Familiar Principal | RF04 | US-006 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-07 Gerenciar papéis familiares | A — Pessoas, Identidade e Rede | Familiar Principal | RF05 | US-007 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-08 Transferir Familiar Principal | A — Pessoas, Identidade e Rede | Familiar Principal | Não identificado na fonte | US-007 | RN-001 | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-09 Manter contato importante | A — Pessoas, Identidade e Rede | Usuário Autorizado | RF22 | US-026 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-10 Consultar informações de emergência | A — Pessoas, Identidade e Rede | Usuário Autorizado; Pessoa Idosa | RF24 | US-028, US-036 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-11 Consultar o próprio cuidado | A — Pessoas, Identidade e Rede | Pessoa Idosa | RF30 | US-036 | — | [UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |
| U-12 Gerenciar plantões | B — Organização dos Cuidados | Usuário Autorizado | RF06 | US-008 | — | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-13 Consultar escala de cuidados | B — Organização dos Cuidados | Usuário Autorizado | RF07 | US-009 | — | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-14 Consultar detalhamento do dia | B — Organização dos Cuidados | Usuário Autorizado | RF07 | US-010 | — | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-15 Atribuir responsável ao plantão | B — Organização dos Cuidados | Usuário Autorizado | RF08 | US-011 | RN-003 | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-16 Solicitar troca de plantão | B — Organização dos Cuidados | Usuário Vinculado | RF09 | US-012 | — | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-17 Responder troca de plantão | B — Organização dos Cuidados | Usuário Envolvido | RF09 | US-013 | — | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-19 Registrar compromisso | B — Organização dos Cuidados | Usuário Autorizado | RF20 | US-023 | — | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-20 Criar e atribuir tarefa | B — Organização dos Cuidados | Usuário Autorizado | RF21 | US-024 | — | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-21 Concluir tarefa | B — Organização dos Cuidados | Usuário Responsável | RF21 | US-025 | — | [UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| U-22 Registrar ocorrência no diário | C — Registros, Acompanhamento e Governança | Usuário com Permissão Efetiva | RF11 | US-015 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-23 Consultar histórico de cuidados | C — Registros, Acompanhamento e Governança | Usuário Autorizado; Pessoa Idosa | RF12 | US-016, US-036 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-24 Cadastrar medicamento | C — Registros, Acompanhamento e Governança | Usuário com Permissão Efetiva | RF14 | US-017 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-25 Registrar posologia e horários | C — Registros, Acompanhamento e Governança | Usuário com Permissão Efetiva | RF15 | US-018 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-26 Registrar administração de medicamento | C — Registros, Acompanhamento e Governança | Usuário com Permissão Efetiva | RF16 | US-019 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-28 Registrar sintoma ou intercorrência | C — Registros, Acompanhamento e Governança | Usuário com Permissão Efetiva | RF18 | US-021 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-29 Registrar consulta ou recomendação | C — Registros, Acompanhamento e Governança | Usuário com Permissão Efetiva | RF19 | US-022 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-30 Anexar documento ou imagem | C — Registros, Acompanhamento e Governança | Usuário com Permissão Efetiva | RF23 | US-027 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-33 Configurar notificações opcionais | C — Registros, Acompanhamento e Governança | Usuário Autorizado | RF27 | US-031 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-34 Exportar histórico em CSV | C — Registros, Acompanhamento e Governança | Familiar Principal | RF28 | US-032 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-35 Consultar auditoria | C — Registros, Acompanhamento e Governança | Familiar Principal Autorizado | RF29 | US-033 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| U-36 Corrigir registro | C — Registros, Acompanhamento e Governança | Usuário com Permissão Efetiva | RNF02 | US-034 | — | [UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |

**Conferência automática:**

- Todos os RF/RNF e US citados existem nos índices.
- Cada RF citado é a origem canônica de ao menos uma US da mesma linha.
- Os 20 números `CA #` citados nos casos correspondem ao comentário de promoção da respectiva US.

**Cobertura das User Stories:**

| Situação | US | Quantidade |
|---|---|---|
| Vinculadas a casos de uso | US-001, US-002, US-003, US-004, US-005, US-006, US-007, US-008, US-009, US-010, US-011, US-012, US-013, US-015, US-016, US-017, US-018, US-019, US-021, US-022, US-023, US-024, US-025, US-026, US-027, US-028, US-031, US-032, US-033, US-034, US-036 | 31 |
| Vinculadas apenas a notas de sistema/restrição | US-014 (NT-01 (UC-02)), US-020 (NT-01 (UC-03)), US-029 (NT-02 (UC-03)), US-030 (NT-03 (UC-03)), US-035 (NT-04 (UC-03)) | 5 |
| Sem correspondência explícita | — | 0 |

**US em mais de um caso:** US-036 → U-02, U-10, U-11, U-23; US-007 → U-07, U-08.

**Cobertura dos requisitos:**

| Situação | Requisitos | Quantidade |
|---|---|---|
| Citados em casos de uso | RF01, RF02, RF03, RF04, RF05, RF06, RF07, RF08, RF09, RF11, RF12, RF14, RF15, RF16, RF18, RF19, RF20, RF21, RF22, RF23, RF24, RF27, RF28, RF29, RF30, RNF02 | 26 |
| Citados apenas em notas | RF10, RF17, RF25, RF26, RNF01 | 5 |
| Não citados em nenhuma linha | RF13, RNF03 | 2 |

### 21.5 Lacunas a esclarecer antes da especificação completa

Lacunas registradas na Rodada 4D.1, **antes** da especificação formal. A especificação dos 32 casos foi concluída nas seções 21.6–21.9; a lacuna 8 foi tratada nelas, e as lacunas 1–7 foram **decididas na Rodada 4P** (decisão D-11; tabela abaixo).

| # | Lacuna | Evidência | O que esclarecer |
|---|---|---|---|
| 1 | IDs ausentes U-18, U-27, U-31, U-32 | Numeração dos três contratos | Confirmar se foram retirados, como as conexões "retiradas", ou reservados. |
| 2 | Colisão do ID de nota `NT-01` | UC-02 (N01) e UC-03 (N02) | Definir uma convenção única antes de citar notas na especificação. |
| 3 | Caso sem RF explícito: U-08 (Transferir Familiar Principal) | A linha cita apenas US-007 e RN-001. No índice, US-007 tem origem RF05, já vinculada à U-07. | Confirmar se U-08 deve ser rastreado a RF05 ou se permanece como objetivo de gestão apenas via US-007. |
| 4 | US sem caso de uso próprio: US-014, US-020, US-029, US-030, US-035 | Vinculadas apenas a notas de sistema/restrição | Decidir se a especificação as tratará como notas (consequências e restrições) ou exigirá outro artefato. Nenhum caso foi criado. |
| 5 | Requisitos transversais não citados: RF13, RNF03 | Aparecem só no cabeçalho de fontes do UC-03, em nenhuma linha | Manter como transversais, sem caso próprio, conforme o índice canônico. |
| 6 | Atores sem identificador em UC-02/UC-03 e ausência de A-05 no UC-01 | O UC-01 usa A-01–A-04 e A-06; UC-02/UC-03 nomeiam atores sem código | Definir se a especificação usará códigos de ator padronizados. |
| 7 | Correspondência UC-G ↔ U-XX | O `UC-G.md` não registra IDs. A matriz de 27/10 documenta a correspondência dos 16 objetivos ([seção 22.4](#224-casos-de-uso-e-notas)), com ressalvas: não prova cobertura integral nem homologação, e suas "lacunas conscientes" não coincidem com os casos sem objetivo pelo próprio mapeamento (divergência 7 da [seção 22.6](#226-lacunas-e-cobertura)). | Validar a correspondência documentada e a lista de lacunas conscientes, sem adicionar casos ao UC-G. |
| 8 | Fluxos, alternativas, exceções e pós-condições | Os contratos trazem objetivo e regras, não fluxos completos | **Tratada** nas seções 21.6–21.9 (Rodadas 4D.2-A a 4D.2-C2), a partir dos critérios aprovados e sem acrescentar comportamento. |

**Decisões D-11 (Rodada 4P, autorizadas pelo usuário):**

| # | Decisão | Efeito |
|---|---|---|
| 1 | U-18, U-27, U-31 e U-32 são **IDs retirados** e não devem ser reutilizados | A numeração de U-01 a U-36 tem lacunas intencionais; os 32 casos especificados continuam 32 |
| 2 | Convenção de notas por domínio: `UC-02/NT-01` ≡ **NT-B01** (N01); `UC-03/NT-01` ≡ **NT-C01** (N02); `UC-03/NT-02` ≡ NT-C02 (N03); `UC-03/NT-03` ≡ NT-C03 (N04); `UC-03/NT-04` ≡ NT-C04 (bloqueio auditado) | Elimina a colisão sem reescrever as fontes da M2; os identificadores antigos continuam válidos como aliases |
| 3 | U-08 (Transferir Familiar Principal) rastreado a **RF05** via US-007 | A rastreabilidade de U-08 fica explícita |
| 4 | As US-014, US-020, US-029, US-030 e US-035 continuam cobertas **por notas sistêmicas**, sem caso de uso artificial | Cobertura: 31 US com caso de uso e 5 só com nota |
| 5 | RF13 e RNF03 continuam **transversais**, sem caso próprio | Conforme o índice canônico |
| 6 | **Sem** padronização retroativa de códigos de ator | Os nomes de ator de UC-02 e UC-03 continuam como estão |
| 7 | A correspondência UC-G ↔ U-XX da matriz de 27/10 é **aceita com as ressalvas** já registradas (seção 22.4 e divergência 7 da seção 22.6) | Não prova cobertura integral nem homologação |

> ✅ **PENDÊNCIA L12 — RESOLVIDA COM EVIDÊNCIA (Rodada 4P):** lacunas 1–7 decididas (D-11). Nenhuma fonte canônica foi alterada.

### 21.6 Especificação formal — domínio A (Pessoas, Identidade e Rede)

Especificação dos 11 casos do UC-01 (Rodada 4D.2-A). Os domínios B e C estão nas seções 21.7–21.9.

**Convenções de fonte:**

| Marcação | Fonte |
|---|---|
| `[US-001 CA2]` | 2º critério de aceite aprovado da US-001, conforme o [capítulo 13](#13-user-stories) |
| `[RF01]`, `[RNF01]` | Descrição do requisito no [capítulo 11](#11-requisitos-funcionais) ou no [capítulo 12](#12-requisitos-não-funcionais) |
| `[RN-001]` … `[RN-011]` | [BUSINESS_RULES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/BUSINESS_RULES.md) |
| `[V1]` | [Ratificação operacional da V1](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/BUSINESS_RULES.md#ratificação-operacional-da-v1--2026-10-09), em `BUSINESS_RULES.md` |
| `[V1-bootstrap]` | [Exceção controlada de constituição inicial](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/BUSINESS_RULES.md#exceção-controlada-de-constituição-inicial--us-003rn-001), em `BUSINESS_RULES.md` |
| `[MP]` | [PERMISSIONS_MATRIX.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/PERMISSIONS_MATRIX.md) |
| `[UR]` | [USERS_AND_ROLES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/USERS_AND_ROLES.md) |
| `[EA]` | [ELDERLY_READ_ONLY_ACCESS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/ELDERLY_READ_ONLY_ACCESS.md) |
| `[UC-01]` | [Contrato UC-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) |

**Natureza do texto:**

- A **ordem numerada dos passos é uma sequência proposta** para organizar a especificação. O **conteúdo** de cada passo é documentado na fonte indicada.
- Quando a fonte define uma regra, mas não o resultado apresentado ao usuário (mensagem, tela, estado), registra-se "resultado de interface não especificado".
- Esta especificação não declara implementação nem testes.

#### U-01 — Cadastrar conta

| Campo | Especificação |
|---|---|
| Objetivo | Criar conta para uso posterior; não concede papel/permissão por si. `[UC-01]` |
| Ator principal | A-01 Pessoa Elegível ao Cadastro `[UC-01]`. A US-001 designa o ator como "usuário autorizado". |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O ator ainda não é uma conta autenticada `[UC-01]`. (2) O ator é elegível ou autorizado ao cadastro `[UC-01]` `[US-001 CA1]`. O critério de elegibilidade não está definido (ressalva Q01). |
| Evento de início | O ator inicia o cadastro de conta em T02 `[US-001 CA1]`. |
| RF/US | RF01 / US-001 |
| Critérios utilizados | US-001 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator cadastra uma conta de acesso em T02. `[US-001 CA1]` `[RF01]`
2. A conta criada passa a utilizar a autenticação comum do aplicativo. `[US-001 CA2]`
3. O cadastro não concede, por si só, papel ou permissão não autorizada. `[US-001 CA3]` `[UC-01]`

**Fluxos alternativos:** nenhum documentado nas fontes consultadas.

**Exceções:** não documentadas. As fontes não definem regras de validação nem falhas do cadastro.

**Pós-condições:**

- A conta existe e permite autenticação posterior (U-02). `[RF01]` `[US-001 CA2]`
- A conta não recebe acesso além das permissões atribuídas ao usuário. `[US-001 CA2]`
- A conta não expõe informações sensíveis. `[RF01]`

**Fontes e pendências:**

- **Q01:** quem autoriza o cadastro não está definido.
- **Conta da Pessoa Idosa:** a V1 prevê conta própria, com senha definida pelo titular por convite temporário de uso único `[V1]`, e a whitelist permite T02 "quando aplicável ao fluxo da própria conta" `[MP]`. O UC-01, porém, não associa a Pessoa Idosa (A-06) à U-01. O vínculo precisa ser confirmado.
- Os campos da conta não estão especificados.

#### U-02 — Autenticar-se

| Campo | Especificação |
|---|---|
| Objetivo | Validar identidade; acesso posterior continua limitado a categoria, vínculo, papel e contexto. `[UC-01]` |
| Ator principal | A-02 Usuário Cadastrado; A-06 Pessoa Idosa (conexões UC01-C02 e UC01-C03) `[UC-01]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O ator possui conta válida. `[RF02]` (2) Para a Pessoa Idosa, a conta é vinculada ao próprio perfil. `[US-036 CA1]` |
| Evento de início | O ator solicita autenticação em T01. `[US-002 CA1]` |
| RF/US | RF02 / US-002, US-036 |
| Critérios utilizados | US-002 CA1, CA2, CA3; US-036 CA1, CA2 |

**Fluxo principal:**

1. O ator se autentica por T01. `[US-002 CA1]` `[RF02]`
2. Com autenticação válida, o ator acessa somente os recursos permitidos para sua categoria, papéis e contexto. `[US-002 CA2]` `[UC-01]`

**Fluxos alternativos:**

- **A1 — Pessoa Idosa:** a Pessoa Idosa usa a mesma autenticação do aplicativo, com conta vinculada ao próprio perfil `[US-036 CA1]` `[RN-009]`. Após autenticada, segue para o modo somente leitura da U-11. `[US-036 CA2]`

**Exceções:**

- **X1 — Credenciais inválidas:** o sistema gera feedback sem revelar dados sensíveis `[RF02]`, e a autenticação inválida não concede acesso aos recursos protegidos. `[US-002 CA3]` O resultado de interface não é especificado.
- **X2 — Autenticação sem autorização:** não concede acesso aos recursos protegidos `[US-002 CA3]`. O login não obtém permissões sem vínculo vigente. `[UR]`

**Pós-condições:**

- O usuário autenticado acessa apenas o que sua categoria, papéis e contexto permitem. `[US-002 CA2]`
- A autenticação, por si só, não concede acesso ao cuidado. `[UC-01]` `[UR]`

**Fontes e pendências:** as fontes consultadas não especificam a forma do feedback, a política de tentativas nem a duração do acesso autenticado.

#### U-03 — Cadastrar perfil da Pessoa Idosa

| Campo | Especificação |
|---|---|
| Objetivo | Criar perfil/contexto; bootstrap segue decisão V1 B3, sem criar Principal antes da constituição válida. `[UC-01]` |
| Ator principal | A-03 Familiar Principal `[UC-01]` `[US-003]`. **No bootstrap**, o ator é o "cuidador autenticado que será o primeiro Principal" `[V1-bootstrap]`, chamado Familiar Iniciador na partição do AT-G ([seção 17.2](#172-at-g--atividades-gerais-do-cuidado-colaborativo)). Ele **não** é Familiar Principal até a constituição válida da rede. |
| Atores secundários | Nenhum documentado como ator. A constituição da rede exige ao menos um Profissional da Saúde `[V1]`, mas a fonte não o registra como ator deste caso. |
| Pré-condições | (1) O ator está autenticado (U-02). `[V1-bootstrap]` (2) No bootstrap, o vínculo operacional ainda não existe. `[V1-bootstrap]` |
| Evento de início | O ator inicia o cadastro da Pessoa Idosa em T12. `[US-003 CA1]` `[V1-bootstrap]` |
| RF/US | RF03 / US-003 |
| Critérios utilizados | US-003 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator cadastra a Pessoa Idosa em T12. `[US-003 CA1]` `[RF03]`
2. O perfil cadastrado passa a representar o contexto de cuidado ao qual a rede será vinculada. `[US-003 CA2]`
3. No bootstrap, o cadastro **não concede papel nem leitura de cuidado** ao ator; um perfil sem rede não é rede operacional. `[V1-bootstrap]`
4. O Familiar Principal efetivo **só surge na transação que cria a rede** junto com ao menos um Profissional, de forma atômica e sem estado operacional incompleto. `[V1-bootstrap]` `[V1]` `[RN-001]`
5. A operação respeita a existência de exatamente um Familiar Principal ativo por rede. `[US-003 CA3]` `[RN-001]`

**Fluxos alternativos:**

- **A1 — Perfil sem rede constituída:** o perfil pode existir antes da rede `[UR]` `[V1]`. Enquanto a rede não é constituída, o perfil não é rede operacional e o ator não tem papel nem leitura de cuidado. `[V1-bootstrap]`

**Exceções:**

- **X1 — Falha na constituição da rede:** ocorre rollback, sem estado operacional incompleto. `[V1]`
- **X2 — Violação do Principal único:** a operação não pode resultar em mais de um ou em nenhum Familiar Principal ativo na rede constituída. `[US-003 CA3]` `[RN-001]` O resultado de interface não é especificado.

**Pós-condições:**

- O perfil existe como contexto de cuidado. `[US-003 CA2]`
- Na V1, há uma única rede por perfil. `[V1]`
- Após a constituição válida, a rede tem exatamente um Familiar Principal ativo e ao menos um Profissional. `[RN-001]` `[V1]`
- Sem constituição, nenhum papel ou leitura é concedido. `[V1-bootstrap]`

**Fontes e pendências:**

- A **constituição atômica da rede** não aparece como caso de uso próprio no UC-01; é tratada apenas como condição.
- O UC-01 cita a "decisão V1 B3", cujo documento de origem (`DECISOES_V1_HOMOLOGADAS.md`) não foi consultado nesta rodada. Foi usada apenas a exceção registrada em `BUSINESS_RULES.md`.
- O CA1 da US-003 nomeia o ator como "Familiar Principal", enquanto a exceção de bootstrap o qualifica como o cuidador que **será** o primeiro Principal. Esta especificação segue a exceção, sem conceder o papel antes da constituição.
- Os campos do perfil não estão especificados.

#### U-04 — Atualizar perfil da Pessoa Idosa

| Campo | Especificação |
|---|---|
| Objetivo | Manter dados atuais autorizados. `[UC-01]` |
| Ator principal | A-03 Familiar Principal `[UC-01]` `[US-004]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O perfil da Pessoa Idosa existe (U-03). (2) O ator tem acesso ao perfil correspondente. `[US-004 CA3]` |
| Evento de início | O ator inicia a atualização do perfil em T12. `[US-004 CA1]` |
| RF/US | RF03 / US-004 |
| Critérios utilizados | US-004 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator atualiza os dados do perfil da Pessoa Idosa em T12. `[US-004 CA1]` `[RF03]`
2. A atualização permanece sujeita ao controle de acesso do perfil correspondente. `[US-004 CA3]` `[RNF01]`
3. As consultas ao perfil passam a refletir os dados atuais autorizados. `[US-004 CA2]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Ator sem acesso ao perfil:** o acesso negado é bloqueado e auditado. `[US-004 CA3]` `[MP]` `[RNF01]`
- **X2 — Pessoa Idosa:** a T12 é apenas leitura do próprio perfil, sem edição administrativa `[MP]` `[EA]`. Uma tentativa não autorizada é bloqueada e auditada. `[EA]`

**Pós-condições:** as consultas autorizadas ao perfil refletem os dados atualizados. `[US-004 CA2]`

**Fontes e pendências:** os campos editáveis e as validações não estão especificados.

#### U-05 — Vincular membro à rede

| Campo | Especificação |
|---|---|
| Objetivo | Criar vínculo sem violar Principal único ou misturar categoria Profissional e papéis familiares. `[UC-01]` |
| Ator principal | A-03 Familiar Principal `[UC-01]` `[US-005]` |
| Atores secundários | Nenhum documentado. O membro vinculado não é registrado como ator. |
| Pré-condições | (1) A rede existe. (2) O ator administra a própria rede; essa permissão é exclusiva do Familiar Principal. `[MP]` |
| Evento de início | O ator inicia a vinculação de um membro em T13. `[US-005 CA1]` |
| RF/US | RF04 / US-005 |
| Critérios utilizados | US-005 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator vincula um membro à rede em T13. `[US-005 CA1]` `[RF04]`
2. A vinculação respeita a existência de exatamente um Familiar Principal ativo e não mistura Profissional da Saúde com papéis familiares. `[US-005 CA3]` `[RN-001]` `[RN-004]`
3. O membro passa a integrar a rede com as permissões decorrentes de sua categoria e papéis e das restrições aplicáveis. `[US-005 CA2]` `[RN-002]`

**Fluxos alternativos:**

- **A1 — Reingresso de membro desvinculado:** o reingresso é um novo episódio; os papéis do episódio anterior não se reativam. `[UR]` `[V1]`

**Exceções:**

- **X1 — Violação de regra de composição:** uma vinculação que violaria o Principal único ou atribuiria papel familiar a Profissional da Saúde não pode ser realizada. `[US-005 CA3]` `[RN-001]` `[RN-004]` O resultado de interface não é especificado.
- **X2 — Ator sem permissão de administrar a rede:** o acesso negado é bloqueado e auditado. `[MP]`

**Pós-condições:**

- O membro integra a rede com permissões de sua categoria e papéis. `[US-005 CA2]`
- Permanece exatamente um Familiar Principal ativo. `[RN-001]`

**Fontes e pendências:** a forma de identificar ou convidar o membro não foi especificada nas fontes consultadas.

#### U-06 — Desvincular membro da rede

| Campo | Especificação |
|---|---|
| Objetivo | Revogar acesso futuro preservando histórico. `[UC-01]` |
| Ator principal | A-03 Familiar Principal `[UC-01]` `[US-006]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O membro está vinculado à rede. (2) O ator administra a própria rede. `[MP]` |
| Evento de início | O ator inicia o desvínculo de um membro em T13. `[US-006 CA1]` |
| RF/US | RF04 / US-006 |
| Critérios utilizados | US-006 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator desvincula um membro da rede em T13. `[US-006 CA1]` `[RF04]`
2. Não se desvincula o último Principal ou o último Profissional sem substituição atômica. `[V1]`
3. As pendências futuras de plantões e tarefas do membro são resolvidas expressamente antes da saída, sem atribuição silenciosa. `[V1]`
4. O membro deixa de possuir acesso futuro derivado daquele vínculo; o desvínculo revoga o acesso futuro e os papéis. `[US-006 CA2]` `[V1]`
5. O histórico anterior de operações e registros associados ao membro é preservado. `[US-006 CA3]` `[RF04]`

**Fluxos alternativos:** nenhum documentado. Um eventual retorno do membro segue U-05, fluxo A1.

**Exceções:**

- **X1 — Último Principal ou último Profissional:** o desvínculo sem substituição atômica não é permitido. `[V1]` O resultado de interface não é especificado.
- **X2 — Pendências futuras não resolvidas:** a fonte exige resolução expressa antes da saída `[V1]`, mas não detalha o tratamento operacional.
- **X3 — Ator sem permissão de administrar a rede:** o acesso negado é bloqueado e auditado. `[MP]`

**Pós-condições:**

- O membro não tem acesso futuro pelo vínculo encerrado. `[US-006 CA2]`
- O histórico anterior permanece. `[US-006 CA3]`

**Fontes e pendências:** o snapshot dos critérios da US-006 cita RN-008 (auditoria de operações relevantes). Se o desvínculo é registrado na trilha de auditoria, depende de RN-008 enumerar essa operação, o que corresponde à ressalva Q03.

#### U-07 — Gerenciar papéis familiares

| Campo | Especificação |
|---|---|
| Objetivo | Atribuir/revogar papéis acumuláveis; preservar restrições e Principal único. `[UC-01]` |
| Ator principal | A-03 Familiar Principal `[UC-01]` `[US-007]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O membro é da categoria Familiar e está vinculado à rede. `[RN-002]` (2) O ator administra a própria rede. `[MP]` |
| Evento de início | O ator inicia a gestão de papéis em T13. `[US-007 CA1]` |
| RF/US | RF05 / US-007 |
| Critérios utilizados | US-007 CA1, CA2, CA3, CA4 |

**Fluxo principal:**

1. O ator gerencia, em T13, os papéis familiares acumuláveis (Principal, Apoio e Emergência) de um membro Familiar. `[US-007 CA1]` `[RF05]` `[RN-002]`
2. A composição respeita as acumulações permitidas: o Principal pode acumular Apoio, e Emergência pode acumular Principal ou Apoio. `[RN-002]` `[UR]`
3. Permanece exatamente um Familiar Principal ativo. `[US-007 CA3]` `[RN-001]`
4. A permissão efetiva resulta da união das permissões positivas dos papéis acumulados, preservadas as restrições explícitas e as condições contextuais. `[US-007 CA2]` `[RN-002]` `[MP]`
5. Papéis acumulados não geram notificações duplicadas para a mesma pessoa pelo mesmo evento. `[US-007 CA4]`

**Fluxos alternativos:**

- **A1 — Mudança do titular do papel Principal:** segue U-08, que o UC-01 trata como objetivo próprio, sem ponto de extensão em U-07. `[UC-01]`

**Exceções:**

- **X1 — Resultado com zero ou dois Principais:** não é permitido. `[US-007 CA3]` `[RN-001]`
- **X2 — Papel familiar para Profissional da Saúde ou Pessoa Idosa:** não é permitido, porque essas categorias não recebem papéis familiares. `[RN-004]` `[RN-009]`

O resultado de interface das exceções não é especificado.

**Pós-condições:**

- Os papéis atualizados determinam a permissão efetiva por união. `[US-007 CA2]`
- Permanece exatamente um Principal ativo. `[US-007 CA3]`
- Não há notificação duplicada por acúmulo. `[US-007 CA4]`

**Fontes e pendências:** nenhuma específica além das gerais do domínio.

#### U-08 — Transferir Familiar Principal

| Campo | Especificação |
|---|---|
| Objetivo | Transferir a responsabilidade de Principal de forma atômica, mantendo exatamente um Principal ativo. É objetivo próprio de gestão, sem ponto de extensão documentado em U-07. `[UC-01]` |
| Ator principal | A-03 Familiar Principal, na condição de Principal vigente (conexão UC01-C13) `[UC-01]` |
| Atores secundários | Nenhum documentado. O Familiar que recebe o papel não é registrado como ator. |
| Pré-condições | (1) O ator é o Familiar Principal ativo da rede. `[RN-001]` (2) O destinatário pertence à categoria Familiar; Profissional da Saúde e Pessoa Idosa não recebem papéis familiares. `[RN-004]` `[RN-009]` |
| Evento de início | O ator inicia a transferência do papel Principal em T13. A gestão de papéis ocorre em T13 `[US-007 CA1]`, e a matriz lista "transferir Principal" entre as ações da T13 `[MP]`. |
| RF/US | RF: **Não identificado na fonte** (lacuna 3 da [seção 21.5](#215-lacunas-a-esclarecer-antes-da-especificação-completa)) / US-007 |
| Critérios utilizados | US-007 CA1, CA2 e CA3, compartilhados com U-07 |

**Fluxo principal:**

1. O ator indica o Familiar que assumirá o papel Principal. `[US-007 CA1]` `[RN-001]`
2. A transferência é atômica: não pode existir intervalo com dois Principais nem com nenhum Principal. `[RN-001]` `[UR]` `[US-007 CA3]`
3. Ao final, permanece exatamente um Familiar Principal ativo. `[US-007 CA3]`
4. A permissão efetiva de cada pessoa continua resultando da união das permissões positivas de seus papéis. `[US-007 CA2]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Transferência não atômica:** uma operação que deixaria intervalo com zero ou dois Principais não é aceita. `[RN-001]`
- **X2 — Destinatário não Familiar:** Profissional da Saúde ou Pessoa Idosa não podem receber o papel. `[RN-004]` `[RN-009]`

O resultado de interface das exceções não é especificado.

**Pós-condições:** a rede tem exatamente um Familiar Principal ativo, o destinatário. `[US-007 CA3]` `[RN-001]`

**Fontes e pendências:**

- O **RF não está identificado na fonte**. A US-007 tem origem canônica RF05, já vinculada à U-07, e a atribuição não foi feita por inferência.
- A situação do Principal anterior (se permanece membro ou se mantém outros papéis) não está documentada.
- Outros critérios de elegibilidade do destinatário, além da categoria, não estão documentados.

#### U-09 — Manter contato importante

| Campo | Especificação |
|---|---|
| Objetivo | Consultar e incluir/alterar contato segundo contexto autorizado. `[UC-01]` |
| Ator principal | A-04 Usuário Autorizado `[UC-01]` `[US-026]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator possui acesso à Pessoa Idosa e à rede dos contatos. `[US-026 CA3]` |
| Evento de início | O ator acessa os contatos importantes em T14. `[US-026 CA1]` |
| RF/US | RF22 / US-026 |
| Critérios utilizados | US-026 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator consulta os contatos importantes em T14. `[US-026 CA1]` `[RF22]`
2. A consulta fica restrita aos contatos da Pessoa Idosa e da rede às quais o ator tem acesso. `[US-026 CA3]`
3. Se o ator tiver permissão de manutenção, inclui ou altera contatos conforme seu contexto autorizado. `[US-026 CA2]`

**Fluxos alternativos:**

- **A1 — Somente consulta:** sem permissão de manutenção, o caso se encerra na consulta, nos passos 1–2. `[US-026 CA1]` `[US-026 CA2]`

**Exceções:**

- **X1 — Acesso fora do contexto autorizado:** é bloqueado e auditado. `[US-026 CA3]` `[MP]`

**Pós-condições:** os contatos incluídos ou alterados pertencem à Pessoa Idosa e à rede autorizadas. `[US-026 CA2]` `[US-026 CA3]`

**Fontes e pendências:**

- A matriz de permissões não define quem tem "permissão de manutenção" de contatos.
- A exclusão de contato não está documentada; o critério cita apenas incluir e alterar.
- A whitelist permite à Pessoa Idosa ler a T14, sem adicionar nem editar `[MP]` `[EA]`, mas o UC-01 não associa A-06 à U-09.

#### U-10 — Consultar informações de emergência

| Campo | Especificação |
|---|---|
| Objetivo | Consultar informação autorizada; não amplia edição/administração. `[UC-01]` |
| Ator principal | A-04 Usuário Autorizado; A-06 Pessoa Idosa (conexões UC01-C10 e UC01-C11) `[UC-01]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator está autenticado (U-02) e autorizado para a Pessoa Idosa correspondente. `[US-028 CA2]` |
| Evento de início | O ator acessa as informações de emergência em T15. `[US-028 CA1]` |
| RF/US | RF24 / US-028, US-036 |
| Critérios utilizados | US-028 CA1, CA2, CA3; US-036 CA2 |

**Fluxo principal:**

1. O ator consulta as informações de emergência em T15. `[US-028 CA1]` `[RF24]`
2. A consulta apresenta somente as informações autorizadas para a Pessoa Idosa correspondente. `[US-028 CA2]`
3. A consulta não amplia permissões de alteração ou administração. `[US-028 CA3]`

**Fluxos alternativos:**

- **A1 — Pessoa Idosa:** consulta a T15 em modo somente leitura do próprio cuidado, sem edição. `[US-036 CA2]` `[MP]` `[EA]`

**Exceções:**

- **X1 — Acesso não autorizado:** é bloqueado e auditado. `[RNF01]` `[MP]`

**Pós-condições:** nenhuma informação é alterada pela consulta. `[US-028 CA3]`

**Fontes e pendências:**

- Na V1, a edição da T15 é exclusiva do Familiar Principal vigente `[MP]`, mas o UC-01 não traz caso de uso de manutenção das informações de emergência; o RF24 trata apenas de consulta.
- "Rapidamente", no RF24, não é mensurável (ressalva Q06).

#### U-11 — Consultar o próprio cuidado

| Campo | Especificação |
|---|---|
| Objetivo | Consultar somente recursos autorizados do próprio perfil, sem escrita, administração ou CSV. `[UC-01]` |
| Ator principal | A-06 Pessoa Idosa (conexão UC01-C12) `[UC-01]` `[US-036]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) A conta é vinculada ao próprio perfil e usa a mesma autenticação do aplicativo. `[US-036 CA1]` (2) A senha é definida pelo próprio titular. `[EA]` `[UR]` |
| Evento de início | Após a autenticação (U-02), a Pessoa Idosa acessa as superfícies de leitura. `[US-036 CA2]` |
| RF/US | RF30 / US-036 |
| Critérios utilizados | US-036 CA1, CA2, CA3, CA4, CA5 |

**Fluxo principal:**

1. A Pessoa Idosa se autentica pela mesma autenticação do aplicativo. `[US-036 CA1]` `[RF30]`
2. Consulta somente o próprio cuidado nas superfícies autorizadas T03–T15. `[US-036 CA2]` `[EA]`
3. Na T13, consulta apenas quem compõe a própria rede. `[EA]`
4. Quando abertas no modo Pessoa Idosa, as Configurações exibem somente T12, T13, T14 e T15. `[EA]` `[MP]`
5. O controle de acesso filtra os dados para o próprio perfil e para os recursos autorizados. `[MP]` `[RNF01]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Rota ou recurso não autorizado,** inclusive T16 e T17: a tentativa direta é bloqueada e registrada. `[US-036 CA4]` `[EA]`
- **X2 — Ação de escrita:** criação, correção, conclusão, edição, administração da rede, plantões ou tarefas e exportação CSV permanecem indisponíveis. `[US-036 CA3]` `[EA]` `[MP]`
- **X3 — Auditoria:** o fato de a tentativa negada ser auditada não concede à Pessoa Idosa a consulta da auditoria. `[EA]`

**Pós-condições:**

- Nenhum registro é criado ou alterado. `[US-036 CA3]`
- A Pessoa Idosa não recebe papéis familiares, não é Plantonista Atual e não obtém acesso a dados de outra Pessoa Idosa. `[US-036 CA5]` `[RN-009]`

**Fontes e pendências:** nenhuma específica. A leitura por tela segue a whitelist `[MP]` `[EA]`.

#### Síntese — domínio A

| Caso | RF/US | Critérios usados | Pendências principais |
|---|---|---|---|
| U-01 | RF01 / US-001 | US-001 CA1–CA3 | Q01; vínculo da conta da Pessoa Idosa com U-01; campos |
| U-02 | RF02 / US-002, US-036 | US-002 CA1–CA3; US-036 CA1 | Feedback, tentativas e duração do acesso não especificados |
| U-03 | RF03 / US-003 | US-003 CA1–CA3 | Constituição da rede sem caso próprio; decisão B3 não consultada; campos |
| U-04 | RF03 / US-004 | US-004 CA1–CA3 | Campos e validações |
| U-05 | RF04 / US-005 | US-005 CA1–CA3 | Forma de identificar ou convidar o membro |
| U-06 | RF04 / US-006 | US-006 CA1–CA3 | Tratamento das pendências futuras; auditoria do desvínculo (Q03) |
| U-07 | RF05 / US-007 | US-007 CA1–CA4 | — |
| U-08 | Não identificado / US-007 | US-007 CA2–CA3 | RF ausente; situação do Principal anterior; elegibilidade do destinatário |
| U-09 | RF22 / US-026 | US-026 CA1–CA3 | Quem mantém contatos; exclusão; leitura da Pessoa Idosa sem associação |
| U-10 | RF24 / US-028, US-036 | US-028 CA1–CA3; US-036 CA2 | Edição da T15 sem caso de uso; Q06 |
| U-11 | RF30 / US-036 | US-036 CA1–CA5 | — |

### 21.7 Especificação formal — domínio B: Organização dos Cuidados

Especificação dos 9 casos do UC-02 (Rodada 4D.2-B). **Não existe U-18** na fonte ([seção 21.2](#212-inventário-dos-casos-identificados)). O domínio C está nas seções 21.8 e 21.9.

Valem as convenções e a natureza do texto da [seção 21.6](#216-especificação-formal--domínio-a-pessoas-identidade-e-rede). Marcações adicionais deste domínio:

| Marcação | Fonte |
|---|---|
| `[UC-02]` | [Contrato UC-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) |
| `[DB-005]`, `[DB-006]`, `[DB-007]`, `[DB-022]`, `[DB-032]` | Decisões em [DECISOES_V1_HOMOLOGADAS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) |
| `[N01]` | [NOTIFICATIONS_RULES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/NOTIFICATIONS_RULES.md), seção N01 |

**Regras transversais do domínio B:**

- **Plantões (RN-003, DB-005):** plantões de registros diferentes podem coincidir, e cada registro de plantão tem um responsável `[DB-005]` `[V1]`. A sobreposição **não** é tratada como conflito. A condição de Plantonista Atual é temporária e decorre do intervalo ativo; não é perfil nem papel `[RN-003]`. Pode haver de 0 a N Plantonistas Atuais na rede no mesmo instante `[DB-005]`.
- **N01:** evento automático em atribuição, alteração, cancelamento ou troca de plantão, com o usuário afetado e o Familiar Principal como destinatários obrigatórios `[N01]` `[US-014 CA1]` `[US-014 CA2]`. A superfície é o feedback transitório global, e a navegação, quando existir, abre a T04 `[US-014 CA3]` `[US-014 CA4]`. O UC-02 o registra como **nota de sistema NT-01**, não como caso de uso: receber N01 não é ação iniciada pelo destinatário `[UC-02]`.
- **Permissões:** os rótulos de ator do UC-02 ("Usuário Autorizado", "Usuário Vinculado", "Usuário Envolvido", "Usuário Responsável") **não** concedem autorização por si. A matriz de permissões não define explicitamente quem gerencia plantões, atribui responsáveis, registra compromissos ou cria tarefas; isso fica como pendência comum do domínio. A Pessoa Idosa não administra plantões nem tarefas `[RN-009]` e, em T04, T05, T09 e T11, tem apenas leitura `[MP]`.

#### U-12 — Gerenciar plantões

| Campo | Especificação |
|---|---|
| Objetivo | Criar, alterar ou cancelar plantão; escala reflete operação. `[UC-02]` |
| Ator principal | Usuário Autorizado (conexão UC02-C01) `[UC-02]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator está autenticado (U-02) e autorizado para a operação na rede. `[US-008 CA1]` A regra de autorização específica não está definida (pendência comum). |
| Evento de início | O ator inicia a criação, alteração ou cancelamento de um plantão em T04. `[US-008 CA1]` `[US-008 CA2]` `[US-008 CA3]` |
| RF/US | RF06 / US-008 |
| Critérios utilizados | US-008 CA1, CA2, CA3, CA4; referência à N01: US-014 CA1 |

**Fluxo principal (criação):**

1. O ator cria um plantão em T04. `[US-008 CA1]` `[RF06]`
2. O plantão pode coincidir com outros plantões da rede, sem conflito automático. `[DB-005]` `[V1]`
3. A escala consultada passa a refletir a operação. `[US-008 CA4]`

**Fluxos alternativos:**

- **A1 — Alterar plantão existente:** o ator altera um plantão em T04, e a escala reflete a alteração `[US-008 CA2]` `[US-008 CA4]`. A alteração dispara N01 `[N01]` `[US-014 CA1]`.
- **A2 — Cancelar plantão:** o ator cancela um plantão em T04, e a escala reflete o cancelamento `[US-008 CA3]` `[US-008 CA4]`. O cancelamento dispara N01 `[N01]` `[US-014 CA1]`.

**Exceções:**

- **X1 — Ator sem autorização:** o acesso negado é bloqueado e auditado. `[MP]` `[RNF01]`
- **X2 — Pessoa Idosa:** não cria nem administra plantão. `[RN-009]` `[MP]` `[EA]`

**Pós-condições:**

- A escala reflete a criação, a alteração ou o cancelamento. `[US-008 CA4]`
- As alterações efetivas de plantão são registradas em histórico próprio, append-only, separado da auditoria. `[DB-022]`

**Fontes e pendências:**

- Quem pode gerenciar plantões não está definido na matriz (pendência comum).
- A criação de plantão não consta entre os gatilhos de N01, salvo quando envolve atribuição (U-15).
- Campos do plantão e validações do intervalo não estão especificados.

#### U-13 — Consultar escala de cuidados

| Campo | Especificação |
|---|---|
| Objetivo | Ver responsáveis por período autorizado. `[UC-02]` |
| Ator principal | Usuário Autorizado (conexão UC02-C02) `[UC-02]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator tem acesso aos dados de cuidado da rede. `[US-009 CA3]` |
| Evento de início | O ator abre a escala em visualização de calendário. `[US-009 CA1]` |
| RF/US | RF07 / US-009 |
| Critérios utilizados | US-009 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator consulta a escala em visualização de calendário. `[US-009 CA1]` `[RF07]`
2. A consulta permite identificar os responsáveis pelos períodos apresentados. `[US-009 CA2]`
3. A visualização respeita somente os dados de cuidado aos quais o ator tem acesso. `[US-009 CA3]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Dados fora do acesso do ator:** não são apresentados `[US-009 CA3]`; uma tentativa de acesso negado é bloqueada e auditada `[MP]`.

**Pós-condições:** nenhuma alteração de dados; a consulta é de leitura. `[US-009 CA1]`

**Fontes e pendências:**

- As telas registradas são T04 e T03 (capítulo 13), mas o critério não nomeia a tela da visualização de calendário.
- A Pessoa Idosa tem leitura da T04 `[MP]` `[EA]`, mas o UC-02 não a associa à U-13.

#### U-14 — Consultar detalhamento do dia

| Campo | Especificação |
|---|---|
| Objetivo | Ver plantões, cuidados planejados e execuções autorizadas. `[UC-02]` |
| Ator principal | Usuário Autorizado (conexão UC02-C03) `[UC-02]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator tem autorização para os dados do dia consultado. `[US-010 CA2]` |
| Evento de início | O ator abre o detalhamento de um dia em T05. `[US-010 CA1]` |
| RF/US | RF07 / US-010 |
| Critérios utilizados | US-010 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator abre o detalhamento de um dia em T05. `[US-010 CA1]` `[RF07]`
2. O dia apresenta os plantões, cuidados planejados e execuções autorizados ao ator. `[US-010 CA2]`
3. A consulta não concede permissão de escrita além da definida pelas regras de negócio. `[US-010 CA3]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Conteúdo não autorizado:** não é apresentado `[US-010 CA2]`; uma tentativa de acesso negado é bloqueada e auditada `[MP]`.

**Pós-condições:** nenhuma alteração de dados nem ampliação de permissão de escrita. `[US-010 CA3]`

**Fontes e pendências:** a Pessoa Idosa tem leitura da T05, sem ação de escrita `[MP]` `[EA]`, mas o UC-02 não a associa à U-14.

#### U-15 — Atribuir responsável ao plantão

| Campo | Especificação |
|---|---|
| Objetivo | Associar responsável ao intervalo; condição Plantonista Atual existe só enquanto ativo. `[UC-02]` |
| Ator principal | Usuário Autorizado (conexão UC02-C04) `[UC-02]` |
| Atores secundários | Nenhum documentado. O responsável atribuído não é registrado como ator. |
| Pré-condições | (1) O plantão existe (U-12). (2) O ator está autorizado a atribuir; a regra específica não está definida (pendência comum). `[US-011 CA1]` |
| Evento de início | O ator inicia a atribuição de um responsável a um plantão. `[US-011 CA1]` |
| RF/US | RF08 / US-011 |
| Critérios utilizados | US-011 CA1, CA2, CA3, CA4; referência à N01: US-014 CA1, CA2 |

**Fluxo principal:**

1. O ator atribui um responsável a um plantão. `[US-011 CA1]` `[RF08]`
2. A atribuição fica associada ao intervalo do plantão. `[US-011 CA2]`
3. Cada registro de plantão tem um responsável. `[DB-005]` `[V1]`
4. A atribuição dispara N01 para o usuário afetado e o Familiar Principal. `[N01]` `[US-014 CA1]` `[US-014 CA2]`
5. Enquanto o intervalo estiver ativo, o responsável elegível ocupa temporariamente a condição de Plantonista Atual, que termina com o intervalo. `[US-011 CA3]` `[RN-003]`

**Fluxos alternativos:**

- **A1 — Profissional da Saúde como responsável:** o Profissional permanece categoria independente dos papéis familiares, mesmo ocupando a condição de Plantonista Atual. `[US-011 CA4]` `[RN-004]`

**Exceções:**

- **X1 — Ator sem autorização:** o acesso negado é bloqueado e auditado. `[MP]` `[RNF01]`
- **X2 — Pessoa Idosa:** não pode ser responsável nem Plantonista Atual. `[RN-009]` `[UR]`

**Pós-condições:**

- O plantão tem responsável associado ao intervalo. `[US-011 CA2]`
- A condição de Plantonista Atual existe só durante o intervalo ativo. `[US-011 CA3]`
- A alteração efetiva fica no histórico do plantão. `[DB-022]`

**Fontes e pendências:**

- Os critérios de "responsável elegível" além da categoria (US-011 CA3) não estão definidos nas fontes consultadas.
- A tela da atribuição não é nomeada no critério; as telas registradas são T04 e T13 (capítulo 13).

#### U-16 — Solicitar troca de plantão

| Campo | Especificação |
|---|---|
| Objetivo | Solicitar reorganização de responsabilidade vinculada ao plantão. `[UC-02]` |
| Ator principal | Usuário Vinculado (conexão UC02-C05) `[UC-02]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O ator é usuário vinculado à rede. `[US-012 CA1]` (2) Existe a responsabilidade de plantão a reorganizar. `[US-012 CA2]` |
| Evento de início | O ator solicita troca de uma responsabilidade de plantão. `[US-012 CA1]` |
| RF/US | RF09 / US-012 |
| Critérios utilizados | US-012 CA1, CA2, CA3; referência cruzada: US-013 CA3 |

**Fluxo principal:**

1. O ator solicita a troca de uma responsabilidade de plantão. `[US-012 CA1]` `[RF09]`
2. A solicitação permanece vinculada ao plantão ou à responsabilidade a reorganizar. `[US-012 CA2]`
3. Na V1, a troca é de **responsável de um plantão**: não há permuta bilateral entre plantões nem troca cruzada automática. `[DB-006]` `[V1]`
4. A solicitação fica disponível para resposta pela U-17. `[US-012 CA3]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Ator não vinculado ou sem autorização:** o acesso negado é bloqueado e auditado. `[MP]` `[RNF01]`
- **X2 — Pessoa Idosa:** não troca nem administra plantão. `[MP]` `[EA]`

**Pós-condições:**

- Existe uma solicitação pendente vinculada ao plantão. `[US-012 CA2]` `[US-012 CA3]`
- A organização do plantão **não** muda até a resposta (U-17). `[US-013 CA3]`

**Fontes e pendências:**

- **Elegibilidade (Q02, em aberto):** quem pode solicitar a troca e quem pode ser o novo responsável não está definido. DB-006 decide a natureza e o controle de versão, não a elegibilidade.
- A US-012 não tem tela registrada no índice de US (divergência registrada na [seção 15.6](#156-limitações-e-divergências)).

#### U-17 — Responder troca de plantão

| Campo | Especificação |
|---|---|
| Objetivo | Aceitar ou recusar solicitação; só aceite aplica troca. `[UC-02]` |
| Ator principal | Usuário Envolvido (conexão UC02-C06) `[UC-02]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | Existe uma solicitação de troca pendente (U-16). `[US-012 CA3]` |
| Evento de início | O ator escolhe aceitar ou recusar a solicitação. `[US-013 CA1]` `[US-013 CA2]` |
| RF/US | RF09 / US-013 |
| Critérios utilizados | US-013 CA1, CA2, CA3; referência cruzada: US-012 CA3; referência à N01: US-014 CA1, CA2 |

**Fluxo principal (aceite):**

1. O ator aceita a solicitação de troca. `[US-013 CA1]` `[RF09]`
2. O aceite é feito com a versão esperada da solicitação ou do plantão. `[DB-006]` `[V1]`
3. A organização do plantão passa a refletir a troca, com substituição do responsável do plantão. `[US-013 CA3]` `[DB-006]`
4. A troca dispara N01 para o usuário afetado e o Familiar Principal. `[N01]` `[US-014 CA1]` `[US-014 CA2]`

**Fluxos alternativos:**

- **A1 — Recusa:** o ator recusa a solicitação `[US-013 CA2]`, com a versão esperada `[DB-006]`, e a troca solicitada não é aplicada `[US-013 CA3]`.

**Exceções:**

- **X1 — Versão desatualizada:** uma resposta com versão desatualizada resulta em conflito 409, e a troca não é aplicada. `[DB-006]`
- **X2 — Ator sem autorização:** o acesso negado é bloqueado e auditado. `[MP]` `[RNF01]`

**Pós-condições:**

- No aceite, o plantão tem o novo responsável, e a alteração efetiva fica no histórico do plantão. `[US-013 CA3]` `[DB-022]`
- Na recusa ou no conflito, a organização do plantão não muda. `[US-013 CA3]` `[DB-006]`

**Fontes e pendências:**

- **Elegibilidade (Q02, em aberto):** quem é "usuário envolvido" apto a responder não está definido.
- Se a recusa dispara N01 não está documentado; N01 cita "troca" sem distinguir aceite de recusa.
- A US-013 não tem tela registrada no índice de US.

#### U-19 — Registrar compromisso

| Campo | Especificação |
|---|---|
| Objetivo | Registrar compromisso planejado do cuidado. `[UC-02]` |
| Ator principal | Usuário Autorizado (conexão UC02-C09) `[UC-02]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator está autorizado para o contexto do cuidado; a regra específica não está definida (pendência comum). `[US-023 CA3]` |
| Evento de início | O ator inicia o registro de um compromisso. `[US-023 CA1]` |
| RF/US | RF20 / US-023 |
| Critérios utilizados | US-023 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator registra um compromisso. `[US-023 CA1]` `[RF20]`
2. O compromisso passa a ficar visível na rotina autorizada em T11 e nos contextos de dia aplicáveis. `[US-023 CA2]`
3. A operação não concede ao ator permissões além das previstas para seu contexto. `[US-023 CA3]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Ator sem autorização:** o acesso negado é bloqueado e auditado. `[MP]` `[RNF01]`
- **X2 — Pessoa Idosa:** a T11 é só leitura, sem criar nem editar. `[MP]` `[EA]`

**Pós-condições:** o compromisso fica visível na T11 e nos contextos de dia aplicáveis. `[US-023 CA2]`

**Fontes e pendências:**

- Quem pode registrar compromissos não está definido; não está documentado se o compromisso é "registro" para fins da RN-010.
- Edição de compromisso não está documentada nesta US.
- O cadastro em T11 usa Bottom Sheet (capítulo 14), mas o critério não nomeia a tela de entrada.

#### U-20 — Criar e atribuir tarefa

| Campo | Especificação |
|---|---|
| Objetivo | Criar tarefa e atribuir responsável elegível. `[UC-02]` |
| Ator principal | Usuário Autorizado (conexão UC02-C10) `[UC-02]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator está autorizado a criar tarefas na rede; a regra específica não está definida (pendência comum). `[US-024 CA1]` |
| Evento de início | O ator inicia a criação de uma tarefa em T09. `[US-024 CA1]` |
| RF/US | RF21 / US-024 |
| Critérios utilizados | US-024 CA1, CA2, CA3, CA4 |

**Fluxo principal:**

1. O ator cria uma tarefa em T09. `[US-024 CA1]` `[RF21]`
2. O ator atribui a tarefa a um responsável elegível. `[US-024 CA2]`
3. A tarefa passa a ficar visível na organização de cuidados, com o responsável atribuído. `[US-024 CA3]`

**Fluxos alternativos:**

- **A1 — Tarefa ainda sem responsável:** na V1, a tarefa pode ter responsável opcional antes da atribuição `[DB-007]`. A atribuição posterior segue o passo 2 `[US-024 CA2]`.

**Exceções:**

- **X1 — Ator sem autorização:** o acesso negado é bloqueado e auditado. `[MP]` `[RNF01]`
- **X2 — Pessoa Idosa:** não cria nem atribui tarefa. `[MP]` `[EA]` `[RN-009]`

**Pós-condições:**

- A tarefa existe e, quando atribuída, está associada a um responsável. `[US-024 CA3]` `[DB-007]`
- A conclusão é tratada separadamente pela U-21. `[US-024 CA4]`

**Fontes e pendências:** os critérios de "responsável elegível" e os campos da tarefa não estão definidos.

#### U-21 — Concluir tarefa

| Campo | Especificação |
|---|---|
| Objetivo | Responsável registra conclusão. `[UC-02]` |
| Ator principal | Usuário Responsável (conexão UC02-C11) `[UC-02]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) A tarefa existe e tem o ator como responsável. `[US-025 CA1]` (2) A tarefa ainda não foi concluída, porque há uma única conclusão por tarefa. `[DB-007]` |
| Evento de início | O responsável registra a tarefa como concluída. `[US-025 CA1]` |
| RF/US | RF21 / US-025 |
| Critérios utilizados | US-025 CA1, CA2, CA3 |

**Fluxo principal:**

1. O usuário responsável registra a tarefa como concluída. `[US-025 CA1]` `[RF21]`
2. O sistema aceita um único commit de conclusão para a tarefa e o ciclo. `[DB-032]` `[DB-007]`
3. O estado da tarefa passa a refletir que ela foi concluída. `[US-025 CA2]`
4. A conclusão passa a compor o histórico ou contexto de cuidado correspondente. `[US-025 CA3]`

**Fluxos alternativos:**

- **A1 — Repetição idêntica (replay):** o reenvio do mesmo comando (mesmo ator, chave e payload) retorna o resultado já registrado, sem duplicar a conclusão. `[DB-032]` `[V1]`

**Exceções:**

- **X1 — Tentativa conflitante:** um segundo comando conflitante para a mesma tarefa resulta em 409, e a conclusão já registrada permanece única. `[DB-032]`
- **X2 — Reabertura:** não existe na V1; a tarefa concluída não reabre, e uma futura reabertura exige nova decisão. `[DB-007]` `[V1]`
- **X3 — Ator sem autorização ou Pessoa Idosa:** o acesso negado é bloqueado e auditado `[MP]`; a Pessoa Idosa não conclui tarefa `[RN-009]` `[EA]`.

**Pós-condições:**

- A tarefa fica concluída, com uma única conclusão. `[US-025 CA2]` `[DB-007]`
- A conclusão integra o histórico de cuidado. `[US-025 CA3]`

**Fontes e pendências:** o executor da conclusão é um papel próprio na modelagem (CL-G R18, [seção 19.4](#194-cl-g--núcleo-conceitual-integrado-de-classes)). Se outra pessoa além do responsável pode concluir não está documentado.

#### Síntese — domínio B

| Caso | RF/US | Critérios usados | Decisões aplicadas | Pendências principais |
|---|---|---|---|---|
| U-12 | RF06 / US-008 | US-008 CA1–CA4 | DB-005, DB-022, N01 | Quem gerencia plantões; criação fora dos gatilhos de N01; campos |
| U-13 | RF07 / US-009 | US-009 CA1–CA3 | — | Tela não nomeada no critério; leitura da Pessoa Idosa sem associação |
| U-14 | RF07 / US-010 | US-010 CA1–CA3 | — | Leitura da Pessoa Idosa sem associação |
| U-15 | RF08 / US-011 | US-011 CA1–CA4 | DB-005, DB-022, N01 | Elegibilidade do responsável; tela não nomeada |
| U-16 | RF09 / US-012 | US-012 CA1–CA3 | DB-006 | Q02 (elegibilidade); sem tela no índice |
| U-17 | RF09 / US-013 | US-013 CA1–CA3 | DB-006, DB-022, N01 | Q02; N01 na recusa; sem tela no índice |
| U-19 | RF20 / US-023 | US-023 CA1–CA3 | — | Quem registra; edição; tela de entrada |
| U-20 | RF21 / US-024 | US-024 CA1–CA4 | DB-007 | Elegibilidade do responsável; campos |
| U-21 | RF21 / US-025 | US-025 CA1–CA3 | DB-007, DB-032 | Quem além do responsável pode concluir |

**Pendência comum do domínio B:** a [matriz de permissões](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/PERMISSIONS_MATRIX.md) não atribui explicitamente as operações de gerenciar plantões, atribuir responsável, registrar compromisso e criar tarefa a categorias ou papéis. Os atores do UC-02 são rótulos e **não** foram convertidos em autorização universal.

**Rodada 4P (decisão D-07):** matriz de permissões por operação (O-01 a O-29) em [DECISOES_E_REGRAS_CANDIDATAS_M3.md, seção 4](DECISOES_E_REGRAS_CANDIDATAS_M3.md#4-matriz-de-permissões-por-operação-d-07). Os rótulos "Usuário Autorizado" deste capítulo correspondem às operações O-02 a O-17.

> ✅ **PENDÊNCIA L13 — RESOLVIDA COM EVIDÊNCIA (Rodada 4P.1):** matriz por operação O-01 a O-29 registrada, sem operação sensível pendente. DC-02 e DC-03 foram decididas pelo usuário (não conceder diário de rotina e compromissos genéricos ao Profissional; não conceder configuração do plano de medicação a Apoio/Emergência). A integração à matriz canônica segue por PR próprio, sem alterar o critério da pendência.

### 21.8 Especificação formal — domínio C, parte 1: Diário, histórico e medicamentos

Especificação de 5 dos 12 casos do UC-03 (Rodada 4D.2-C1): U-22 a U-26. Os casos U-28 a U-36 estão na [seção 21.9](#219-especificação-formal--domínio-c-parte-2-registros-e-governança). **Não existe U-27** na fonte ([seção 21.2](#212-inventário-dos-casos-identificados)).

Valem as convenções e a natureza do texto da [seção 21.6](#216-especificação-formal--domínio-a-pessoas-identidade-e-rede). Marcações adicionais desta parte:

| Marcação | Fonte |
|---|---|
| `[UC-03]` | [Contrato UC-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) |
| `[DB-010]`, `[DB-011]`, `[DB-021]`, `[DB-029]`, `[DB-030]`, `[DB-033]` | Decisões em [DECISOES_V1_HOMOLOGADAS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) |
| `[V1-med]` | Parágrafo "Medicação" de [DECISOES_V1_HOMOLOGADAS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) |
| `[N02]`, `[N03]`, `[N04]` | [NOTIFICATIONS_RULES.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/NOTIFICATIONS_RULES.md) |

**Regras transversais desta parte:**

- **Escrita (RN-010):**
  - O ator "Usuário com Permissão Efetiva" do UC-03 é um rótulo e **não** concede autorização universal.
  - Pela RN-010: o Familiar Principal cria registros compatíveis com o cuidado; Familiar de Apoio e de Emergência criam somente quando são Plantonista Atual ou têm responsabilidade operacional explicitamente atribuída; o Profissional da Saúde cria registros de saúde do seu domínio enquanto vinculado e autorizado. `[RN-010]` `[MP]`
  - Acumular papéis não elimina condições contextuais. `[RN-002]` `[MP]`
- **Leitura ≠ escrita:** permissão apenas de leitura não concede criação nem correção. `[RN-006]` `[MP]` A Pessoa Idosa tem somente leitura dos próprios dados autorizados; na T06 não há Novo Registro nem Corrigir, e na T08 não há cadastro nem edição. `[MP]` `[EA]` `[RN-009]`
- **Imutabilidade:** registros de cuidado não são apagados, sobrescritos nem alterados diretamente para correção `[RN-005]`. A correção gera novo registro vinculado ao original `[RN-006]` `[RNF02]`. A correção é o caso **U-36** (seção 21.9); aqui apenas se registra a relação.
- **Medicação, três fatos distintos:** o planejado, o realizado e o alerta N04 são fatos diferentes `[V1-med]`. Ausência de registro não comprova omissão de cuidado `[DB-011]` `[DB-029]` `[N04]`. As decisões V1 de medicação definem limites de software; **não são prescrição, instrução médica nem permissão para alterar dose** `[V1-med]`.
- **Notas de sistema:** no UC-03, `NT-01` é a **N02** (lembrete programado, junto da U-25) e `NT-02` é a **N03** (cuidado realizado, junto da U-26) `[UC-03]`. Não se confundem com `NT-01` do UC-02, que é a N01 ([seção 21.2](#212-inventário-dos-casos-identificados)). São eventos automáticos, não casos de uso.

#### U-22 — Registrar ocorrência no diário

| Campo | Especificação |
|---|---|
| Objetivo | Registrar autoria/data-hora; original imutável. `[UC-03]` |
| Ator principal | Usuário com Permissão Efetiva (conexão UC03-C01) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator tem permissão efetiva de escrita para o tipo de registro no contexto do cuidado. `[US-015 CA1]` `[RN-010]` |
| Evento de início | O ator inicia o registro de uma ocorrência em T06. `[US-015 CA1]` |
| RF/US | RF11 / US-015 |
| Critérios utilizados | US-015 CA1, CA2, CA3, CA4 |

**Fluxo principal:**

1. O ator registra uma ocorrência no Diário de Cuidados em T06. `[US-015 CA1]` `[RF11]`
2. O registro preserva autoria e data/hora. `[US-015 CA2]` `[RF13]`
3. Após criado, o registro não é apagado, sobrescrito nem alterado diretamente para correção. `[US-015 CA3]` `[RN-005]`

**Fluxos alternativos:**

- **A1 — Correção posterior:** quando permitida, segue a RN-006 e a US-034, ou seja, o caso U-36. `[US-015 CA4]` `[RN-006]`

**Exceções:**

- **X1 — Ator sem permissão efetiva de escrita** (por exemplo, Apoio ou Emergência fora da condição de Plantonista Atual e sem responsabilidade atribuída): o registro não é permitido, e o acesso negado é bloqueado e auditado. `[RN-010]` `[MP]` `[RNF01]`
- **X2 — Pessoa Idosa:** sem Novo Registro na T06. `[MP]` `[EA]`

**Pós-condições:**

- A ocorrência fica registrada com autoria e data/hora e preservada historicamente. `[US-015 CA2]` `[RF11]`
- A ocorrência é imutável. `[US-015 CA3]`

**Fontes e pendências:**

- Os campos da ocorrência não estão especificados.
- Se o registro de ocorrência no diário dispara N03 não está documentado. O UC-03 associa a N03 à U-26, e a US-029 fala em "cuidado registrado como realizado".

#### U-23 — Consultar histórico de cuidados

| Campo | Especificação |
|---|---|
| Objetivo | Consultar registros autorizados sem alterá-los. `[UC-03]` |
| Ator principal | Usuário Autorizado (conexão UC03-C02); Pessoa Idosa (conexão UC03-C03) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator está autenticado (U-02) e autorizado para o histórico do cuidado. `[US-016 CA1]` Para a Pessoa Idosa, vale só o próprio cuidado. `[US-036 CA2]` |
| Evento de início | O ator abre o histórico de cuidados em T07. `[US-016 CA1]` |
| RF/US | RF12 / US-016, US-036 |
| Critérios utilizados | US-016 CA1, CA2, CA3; US-036 CA2, CA3 |

**Fluxo principal:**

1. O ator consulta o histórico de cuidados em T07. `[US-016 CA1]` `[RF12]`
2. A consulta apresenta registros autorizados ao longo do tempo, sem alterar o conteúdo histórico. `[US-016 CA2]`
3. Quando há correção versionada, o original permanece preservado e a correção vinculada pode ser identificada no histórico. `[US-016 CA3]` `[RN-006]`

**Fluxos alternativos:**

- **A1 — Pessoa Idosa:** consulta somente o próprio cuidado, em leitura e detalhe, sem Corrigir e sem Exportar CSV. `[US-036 CA2]` `[US-036 CA3]` `[MP]` `[EA]`

**Exceções:**

- **X1 — Registros fora do acesso do ator:** não são apresentados `[US-016 CA2]`; uma tentativa de acesso negado é bloqueada e auditada `[MP]` `[RNF01]`.
- **X2 — Correção a partir da leitura:** a permissão apenas de leitura não concede correção. `[RN-006]` `[MP]`

**Pós-condições:** nenhum registro é alterado pela consulta. `[US-016 CA2]`

**Fontes e pendências:**

- A exportação CSV a partir da T07 é o caso U-34, e a correção é o U-36, ambos na seção 21.9.
- Filtros e ordenação do histórico não estão especificados.

#### U-24 — Cadastrar medicamento

| Campo | Especificação |
|---|---|
| Objetivo | Incluir medicamento no cuidado autorizado. `[UC-03]` |
| Ator principal | Usuário com Permissão Efetiva (conexão UC03-C04) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator tem permissão efetiva de escrita para o contexto de medicação do cuidado. `[US-017 CA1]` `[US-017 CA3]` `[RN-010]` |
| Evento de início | O ator inicia o cadastro de um medicamento em T08. `[US-017 CA1]` |
| RF/US | RF14 / US-017 |
| Critérios utilizados | US-017 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator cadastra um medicamento em T08. `[US-017 CA1]` `[RF14]`
2. A operação permanece sujeita ao escopo de escrita autorizado ao ator. `[US-017 CA3]` `[RN-010]`
3. O medicamento passa a integrar a informação de medicação do cuidado correspondente. `[US-017 CA2]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Ator sem permissão efetiva:** o cadastro não é permitido, e o acesso negado é bloqueado e auditado. `[US-017 CA3]` `[MP]`
- **X2 — Pessoa Idosa:** sem cadastrar nem editar na T08. `[MP]` `[EA]`

**Pós-condições:**

- O medicamento integra a informação de medicação do cuidado. `[US-017 CA2]`
- Os objetivos de registrar posologia e horários e de registrar a administração estão especificados separadamente, nas U-25 e U-26. `[UC-03]` Essa separação de objetivos **não** determina formulários diferentes nem impede uma interface integrada.

**Fontes e pendências:**

- Se cadastrar medicamento é "registro de saúde do domínio" do Profissional ou "registro compatível com o cuidado" do Principal (RN-010) não está explicitado; nenhuma exclusividade foi atribuída.
- Os campos do medicamento não estão especificados.
- A edição de medicamento cadastrado não está documentada nesta US.

#### U-25 — Registrar posologia e horários

| Campo | Especificação |
|---|---|
| Objetivo | Associar posologia/horários a medicamento. `[UC-03]` |
| Ator principal | Usuário com Permissão Efetiva (conexão UC03-C05) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O medicamento está cadastrado (U-24). `[US-018 CA3]` (2) O ator tem permissão efetiva de escrita. `[US-018 CA1]` `[RN-010]` |
| Evento de início | O ator inicia o registro de posologia ou horários de um medicamento. `[US-018 CA1]` `[US-018 CA2]` |
| RF/US | RF15 / US-018 |
| Critérios utilizados | US-018 CA1, CA2, CA3; referência à N02: US-020 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator registra a posologia de um medicamento. `[US-018 CA1]` `[RF15]`
2. O ator registra os horários associados ao medicamento. `[US-018 CA2]` `[RF15]`
3. Na V1, os horários são prescritos textualmente, com agenda diária ou semanal definida. O sistema **não** gera dose, unidade clínica ou intervalo ad hoc nem PRN automático, e a recorrência deve ser resolvida e validada pelo operador e pelo aplicativo. `[DB-010]`
4. Posologia e horários permanecem associados ao contexto do medicamento. `[US-018 CA3]`
5. As ocorrências programadas são persistidas de forma versionada por fonte e data, com origem exclusiva em tarefa ou em horário. `[DB-029]`

**Consequência automática (nota NT-01 do UC-03, N02):**

- No horário previsto, a N02 é disparada `[US-020 CA1]` `[N02]` ao responsável explicitamente designado para a ocorrência, desde que esteja elegível (vínculo e plantão ativo) naquele instante `[DB-030]`.
- A N02 é obrigatória e não pode ser desativada `[US-020 CA3]`.
- Na ausência de responsável elegível, **não** há envio a outro membro nem ao Familiar Principal como alternativa `[DB-030]`.
- Isso não é ação do destinatário nem caso de uso `[UC-03]`.

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Horário local ambíguo ou inexistente (DST):** impede a geração silenciosa de ocorrência; exige resolução explícita e auditoria, sem deslocamento automático da hora de medicação. `[DB-033]`
- **X2 — Ator sem permissão efetiva:** o acesso negado é bloqueado e auditado. `[MP]`
- **X3 — Pessoa Idosa:** sem cadastrar nem editar na T08. `[MP]` `[EA]`

**Pós-condições:**

- Posologia e horários ficam associados ao medicamento. `[US-018 CA3]`
- Existem ocorrências programadas que **não** constituem fato de execução: o planejado é distinto do realizado. `[DB-029]` `[V1-med]`

**Fontes e pendências:**

- Os campos e o formato da posologia não estão especificados. Nenhuma dose, unidade ou regra clínica foi definida.
- A designação do responsável por cada ocorrência não é especificada neste caso.
- A permissão para posologia segue a mesma pendência da U-24 (RN-010).

#### U-26 — Registrar administração de medicamento

| Campo | Especificação |
|---|---|
| Objetivo | Registrar fato realizado com autoria/data-hora e imutabilidade. `[UC-03]` |
| Ator principal | Usuário com Permissão Efetiva (conexão UC03-C06) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator tem permissão efetiva de escrita no contexto do cuidado. `[US-019 CA1]` `[RN-010]` |
| Evento de início | O ator informa que uma administração de medicamento foi realizada. `[US-019 CA1]` `[DB-011]` |
| RF/US | RF16 / US-019 |
| Critérios utilizados | US-019 CA1, CA2, CA3, CA4; referência à N03: US-029 CA1, CA2, CA3 |

**Fluxo principal:**

1. O ator registra uma administração de medicamento. `[US-019 CA1]` `[RF16]`
2. A administração é registrada **somente como fato realizado**, sem status clínico automático (omitida, parcial, adiada). `[DB-011]`
3. Quando ligada a uma ocorrência programada, há no máximo uma administração vinculada por ocorrência na V1. `[DB-011]` `[DB-021]`
4. O registro preserva autoria e data/hora. `[US-019 CA2]` `[RF13]`
5. A administração passa a compor o histórico autorizado do cuidado. `[US-019 CA3]`
6. O registro permanece imutável, admitindo somente correção versionada quando aplicável (U-36). `[US-019 CA4]` `[RN-005]` `[RN-006]`

**Consequência automática (nota NT-02 do UC-03, N03):**

- Quando o registro corresponde a um cuidado registrado como realizado, a N03 é disparada. `[US-029 CA1]`
- O Familiar Principal a recebe obrigatoriamente; os demais usuários elegíveis, conforme a configuração permitida. `[US-029 CA2]` `[N03]`
- A N03 usa feedback transitório global, sem Central de Notificações. `[US-029 CA3]`
- Não é caso de uso do destinatário `[UC-03]`, e não se estende a eventos que não constituem registro de cuidado realizado.

**Fluxos alternativos:**

- **A1 — Administração avulsa:** sem ocorrência programada, requer ação explícita e autorização, e nunca é gerada automaticamente nem transformada em dose extra por padrão. `[DB-021]` `[V1-med]`
- **A2 — Reenvio do mesmo pedido:** reprocessar o mesmo pedido não produz nova administração. `[DB-021]` `[V1-med]`

**Exceções:**

- **X1 — Segunda administração para a mesma ocorrência:** não é aceita na V1. `[DB-011]` `[DB-021]` A resposta apresentada ao usuário não é especificada.
- **X2 — Ator sem permissão efetiva:** o registro não é permitido, e o acesso negado é bloqueado e auditado `[RN-010]` `[MP]`. Na sequência SQ-G, o ramo negado não cria administração nem dispara N03 ([seção 18.4](#184-sq-g--sequência-integrada-do-registro-do-cuidado)).
- **X3 — Pessoa Idosa:** não cria registros. `[RN-009]` `[MP]`

**Pós-condições:**

- A administração realizada fica registrada, imutável, com autoria e data/hora, no histórico. `[US-019 CA2]` `[US-019 CA3]` `[US-019 CA4]`
- A ocorrência programada, se houver, tem no máximo uma administração confirmada. `[DB-011]` `[DB-021]`

**Fontes e pendências:**

- **Q04 (em aberto):** o RF16 cita "executor e horário real quando aplicável", e os critérios garantem "autoria e data/hora". A distinção entre executor e autor e entre horário real e horário do registro não foi resolvida.
- **Ausência de registro:** não comprova omissão `[DB-011]`, e a N04 (atraso após 15 minutos) não é diagnóstico clínico `[N04]`. A N04 pertence à US-030 (seção 21.9).
- A forma de selecionar a ocorrência programada, quando houver, não está especificada.

#### Síntese — domínio C, parte 1

| Caso | RF/US | Critérios usados | Decisões e notas | Pendências principais |
|---|---|---|---|---|
| U-22 | RF11 / US-015 | US-015 CA1–CA4 | RN-005, RN-006, RN-010 | Campos; N03 a partir do diário não documentado |
| U-23 | RF12 / US-016, US-036 | US-016 CA1–CA3; US-036 CA2–CA3 | RN-006 | Filtros; CSV (U-34) e correção (U-36) na seção 21.9 |
| U-24 | RF14 / US-017 | US-017 CA1–CA3 | RN-010, DB-010 | Categoria de escrita para medicamento; campos; edição |
| U-25 | RF15 / US-018 | US-018 CA1–CA3; US-020 CA1–CA3 (N02) | DB-010, DB-029, DB-030, DB-033, NT-01 (N02) | Formato da posologia; designação do responsável |
| U-26 | RF16 / US-019 | US-019 CA1–CA4 | DB-011, DB-021, RN-005, NT-02 (N03) | Q04; resposta à segunda administração; seleção da ocorrência |

### 21.9 Especificação formal — domínio C, parte 2: Registros e governança

Especificação dos 7 casos restantes do UC-03 (Rodada 4D.2-C2): U-28, U-29, U-30, U-33, U-34, U-35 e U-36. **Não existem U-27, U-31 nem U-32** na fonte ([seção 21.2](#212-inventário-dos-casos-identificados)). Com esta parte, os 32 casos inventariados estão especificados.

Valem as convenções da [seção 21.6](#216-especificação-formal--domínio-a-pessoas-identidade-e-rede) e as regras transversais de escrita, leitura e imutabilidade da [seção 21.8](#218-especificação-formal--domínio-c-parte-1-diário-histórico-e-medicamentos). Marcações adicionais desta parte:

| Marcação | Fonte |
|---|---|
| `[DB-008]`, `[DB-009]`, `[DB-013]`, `[DB-023]`, `[DB-024]`, `[DB-031]`, `[DB-036]` | Decisões em [DECISOES_V1_HOMOLOGADAS.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) |

**Notas transversais do UC-03 (não são casos de uso):**

- **NT-02 / N03 — cuidado registrado como realizado:**
  - Quando um cuidado é registrado como realizado, a N03 é disparada `[US-029 CA1]`.
  - O Familiar Principal a recebe obrigatoriamente; os demais usuários elegíveis, conforme a configuração permitida `[US-029 CA2]` `[N03]`.
  - Usa feedback transitório global, sem Central de Notificações, e a navegação abre T05 ou T07 `[US-029 CA3]` `[US-029 CA4]`.
- **NT-03 / N04 — atraso:**
  - Dispara quando uma ação programada com horário permanece sem registro após 15 minutos `[US-030 CA1]`, na borda H+15 **inclusive**, se ainda não houver execução registrada confirmada `[DB-031]`.
  - O Familiar Principal a recebe obrigatoriamente; os demais elegíveis, conforme a configuração permitida `[US-030 CA2]`.
  - A verificação é serializada por ocorrência, sem envio repetido. Um registro posterior não apaga o aviso histórico nem atesta omissão `[DB-031]`.
  - A ausência de registro não prova que o cuidado não ocorreu, e sintomas espontâneos não são atraso `[US-030 CA3]` `[N04]`.
  - Superfície: feedback transitório global, com abertura da T05 e resumo possível na T03 `[US-030 CA4]`.
- **NT-04 / RNF01–US-035 — bloquear e registrar acesso não autorizado:** é obrigação transversal, não caso de uso `[UC-03]`.
  - A tentativa não autorizada é bloqueada antes de conceder acesso `[US-035 CA1]`.
  - A tentativa negada é registrada na trilha de auditoria, com os campos aplicáveis da RN-008, incluindo o resultado `[US-035 CA2]` `[US-035 CA3]`.
  - O bloqueio não expõe dados sensíveis do recurso `[US-035 CA4]`.
  - Aplica-se a todos os recursos protegidos U-22 a U-36 `[UC-03]`.

#### U-28 — Registrar sintoma ou intercorrência

| Campo | Especificação |
|---|---|
| Objetivo | Registrar fato espontâneo sem classificá-lo como atraso. `[UC-03]` |
| Ator principal | Usuário com Permissão Efetiva (conexão UC03-C08) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator tem permissão efetiva de escrita no contexto do cuidado. `[US-021 CA1]` `[RN-010]` |
| Evento de início | O ator inicia o registro de um sintoma ou intercorrência. `[US-021 CA1]` |
| RF/US | RF18 / US-021 |
| Critérios utilizados | US-021 CA1, CA2, CA3, CA4; obrigação transversal NT-04: US-035 CA1, CA2 |

**Fluxo principal:**

1. O ator registra um sintoma ou intercorrência. `[US-021 CA1]` `[RF18]`
2. O registro preserva autoria e data/hora e passa a integrar o histórico autorizado do cuidado. `[US-021 CA2]` `[RF13]`
3. O sintoma ou intercorrência espontânea **não** é classificado como atrasado apenas por não ter registro em horário programado. `[US-021 CA3]` `[RF18]` `[N04]`
4. O registro permanece imutável após a criação. `[US-021 CA4]` `[RN-005]`

**Fluxos alternativos:**

- **A1 — Correção posterior:** quando aplicável, segue a correção versionada da U-36. `[US-021 CA4]` `[RN-006]`

**Exceções:**

- **X1 — Ator sem permissão efetiva:** o registro não é permitido, e a tentativa é bloqueada e auditada (NT-04). `[RN-010]` `[US-035 CA1]` `[US-035 CA2]`
- **X2 — Pessoa Idosa:** não cria registros. `[RN-009]` `[MP]`

**Pós-condições:**

- O fato espontâneo fica registrado com autoria e data/hora, no histórico, imutável. `[US-021 CA2]` `[US-021 CA4]`
- Nenhum status de atraso é atribuído ao fato. `[US-021 CA3]`

**Fontes e pendências:**

- O registro **não** constitui diagnóstico, triagem nem decisão clínica; nenhuma fonte atribui ao sistema essa função.
- Os campos do registro não estão especificados.
- Se a correção de sintoma usa a revisão tipada do Diário (DB-008) não está documentado.

#### U-29 — Registrar consulta ou recomendação

| Campo | Especificação |
|---|---|
| Objetivo | Registrar informação de saúde preservada. `[UC-03]` |
| Ator principal | Usuário com Permissão Efetiva (conexão UC03-C09) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator tem permissão efetiva de escrita no contexto autorizado. `[US-022 CA1]` `[RN-010]` |
| Evento de início | O ator inicia o registro de uma consulta ou recomendação em T10. `[US-022 CA1]` |
| RF/US | RF19 / US-022 |
| Critérios utilizados | US-022 CA1, CA2, CA3; obrigação transversal NT-04: US-035 CA1, CA2 |

**Fluxo principal:**

1. O ator registra uma consulta ou uma recomendação em T10. `[US-022 CA1]` `[RF19]`
2. O registro preserva autoria e data/hora. `[US-022 CA2]` `[RF13]`
3. A consulta ou recomendação fica disponível no histórico e contexto autorizados, sem sobrescrita direta. `[US-022 CA3]` `[RN-005]`

**Fluxos alternativos:**

- **A1 — Recomendação sem consulta:** a recomendação pode existir sem consulta vinculada. `[DB-009]`
- **A2 — Consulta sem compromisso:** a consulta é independente do compromisso (U-19); o vínculo entre eles é opcional e preserva o escopo da mesma rede. `[DB-009]`
- **A3 — Correção posterior:** consultas têm revisão tipada por domínio e seguem a U-36. `[DB-008]` `[RN-006]`

**Exceções:**

- **X1 — Ator sem permissão efetiva:** o registro não é permitido, e a tentativa é bloqueada e auditada (NT-04). `[RN-010]` `[US-035 CA1]` `[US-035 CA2]`
- **X2 — Pessoa Idosa:** T10 apenas leitura, sem novo registro nem anexo de escrita. `[MP]` `[EA]`

**Pós-condições:** a consulta ou recomendação fica registrada com autoria e data/hora, sem sobrescrita direta. `[US-022 CA2]` `[US-022 CA3]`

**Fontes e pendências:**

- A RN-010 atribui ao Profissional da Saúde os "registros de saúde do seu domínio"; a fonte não explicita se a consulta também pode ser registrada por familiares nas condições de escrita.
- Nenhum vínculo obrigatório entre consulta, compromisso e recomendação foi criado.
- Os campos não estão especificados.

#### U-30 — Anexar documento ou imagem

| Campo | Especificação |
|---|---|
| Objetivo | Anexar a registro compatível com mesma autorização. `[UC-03]` |
| Ator principal | Usuário com Permissão Efetiva (conexão UC03-C10) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) Existe um registro original compatível de cuidado, consulta ou administração. `[US-027 CA1]` `[DB-013]` (2) O ator tem permissão efetiva sobre esse registro e contexto. `[US-027 CA1]` `[US-027 CA3]` |
| Evento de início | O ator inicia a anexação de documento ou imagem a um registro compatível. `[US-027 CA1]` |
| RF/US | RF23 / US-027 |
| Critérios utilizados | US-027 CA1, CA2, CA3; obrigação transversal NT-04: US-035 CA1, CA2 |

**Fluxo principal:**

1. O ator anexa um documento ou imagem a um registro compatível. `[US-027 CA1]` `[RF23]`
2. O anexo é referenciado a um **único registro original** de cuidado, consulta ou administração; na V1, não se anexa a versões de correção. `[DB-013]` `[V1]`
3. O anexo permanece associado ao registro ao qual foi incluído. `[US-027 CA2]`
4. O upload é privado, com metadados, e o acesso segue a permissão atual. `[DB-013]`
5. O acesso ao anexo segue as mesmas restrições de autorização do registro e do contexto. `[US-027 CA3]` `[RNF01]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Anexação a uma versão de correção:** não prevista na V1. `[DB-013]`
- **X2 — Acesso ao anexo sem autorização:** bloqueado e auditado (NT-04). `[US-027 CA3]` `[US-035 CA1]` `[US-035 CA2]`
- **X3 — Pessoa Idosa:** sem anexo em contexto de escrita (T10). `[MP]` `[EA]`

**Pós-condições:** o anexo fica associado ao registro original, com acesso restrito à autorização desse registro e contexto. `[US-027 CA2]` `[US-027 CA3]`

**Fontes e pendências:**

- A RF23 determina a anexação contextual, sem área principal "Documentos".
- Os tipos e tamanhos de arquivo não estão especificados.
- Nenhuma política de armazenamento público, retenção ou compartilhamento foi criada.
- A correção de anexo exige nova decisão (DB-013, sem anexo a versões).

#### U-33 — Configurar notificações opcionais

| Campo | Especificação |
|---|---|
| Objetivo | Não desliga eventos obrigatórios. `[UC-03]` |
| Ator principal | Usuário Autorizado (conexão UC03-C15) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator está autenticado e tem acesso à T16; a T16 não está disponível à Pessoa Idosa. `[US-031 CA1]` `[MP]` `[EA]` |
| Evento de início | O ator abre as preferências de notificação em T16. `[US-031 CA1]` |
| RF/US | RF27 / US-031 |
| Critérios utilizados | US-031 CA1, CA2, CA3; referência ao modo Pessoa Idosa: US-036 CA4 |

**Fluxo principal:**

1. O ator configura, em T16, apenas as notificações definidas como opcionais para seu contexto. `[US-031 CA1]` `[RF27]`
2. A configuração não permite desativar entregas obrigatórias de N01 a N04 aplicáveis ao ator. `[US-031 CA2]` `[N03]` `[N04]`
3. A alteração não cria nova área de notificações nem histórico próprio de notificações. `[US-031 CA3]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Tentativa de desligar entrega obrigatória:** não permitida. `[US-031 CA2]` `[RF27]` O resultado de interface não é especificado.
- **X2 — Pessoa Idosa:** a T16 não está disponível; uma tentativa direta é bloqueada e auditada. `[EA]` `[US-036 CA4]`

**Pós-condições:**

- As preferências opcionais ficam atualizadas e as entregas obrigatórias permanecem ativas. `[US-031 CA1]` `[US-031 CA2]`
- Papéis acumulados não duplicam notificações. `[RN-002]`

**Fontes e pendências:**

- Quais notificações são opcionais por contexto não está enumerado nas fontes consultadas; N03 e N04 são configuráveis apenas para os "demais elegíveis".
- Quem é "usuário autorizado" para a T16 não está definido na matriz.
- N03 e N04 permanecem notas de sistema, não casos de uso.

#### U-34 — Exportar histórico em CSV

| Campo | Especificação |
|---|---|
| Objetivo | Exportar contexto autorizado, com auditoria. `[UC-03]` |
| Ator principal | Familiar Principal (conexão UC03-C16) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O ator é o Familiar Principal. `[US-032 CA1]` `[RN-011]` (2) Há uma Pessoa Idosa selecionada com histórico autorizado. `[US-032 CA2]` |
| Evento de início | O ator inicia a exportação CSV em T07. `[US-032 CA2]` |
| RF/US | RF28 / US-032 |
| Critérios utilizados | US-032 CA1, CA2, CA3, CA4; obrigação transversal NT-04: US-035 CA1, CA2 |

**Fluxo principal:**

1. O Familiar Principal inicia a exportação CSV em T07. `[US-032 CA1]` `[US-032 CA2]` `[RF28]`
2. A exportação contém somente o histórico autorizado da Pessoa Idosa selecionada. `[US-032 CA2]` `[RN-011]`
3. A operação é registrada na trilha de auditoria. `[US-032 CA3]` `[RN-008]` `[RN-011]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Ator que não é Familiar Principal** (Apoio, Emergência, Profissional da Saúde ou Pessoa Idosa): não recebe permissão de exportação na V1. `[US-032 CA4]` `[RN-011]` `[MP]` A tentativa é bloqueada e auditada (NT-04). `[US-035 CA1]` `[US-035 CA2]`

**Pós-condições:**

- O arquivo CSV contém apenas o histórico autorizado. `[US-032 CA2]`
- A exportação consta na trilha de auditoria. `[US-032 CA3]`

**Fontes e pendências:**

- As colunas, o formato e o período do CSV não estão especificados.
- A exportação por outro ator exige nova decisão (escopo V1).

#### U-35 — Consultar auditoria

| Campo | Especificação |
|---|---|
| Objetivo | Consultar trilha no escopo permitido. `[UC-03]` |
| Ator principal | Familiar Principal Autorizado (conexão UC03-C17) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | O ator é Familiar Principal autorizado para o escopo consultado. `[US-033 CA1]` `[US-033 CA2]` |
| Evento de início | O ator abre o log de auditoria em T17. `[US-033 CA1]` |
| RF/US | RF29 / US-033 |
| Critérios utilizados | US-033 CA1, CA2, CA3, CA4; obrigação transversal NT-04: US-035 CA1, CA2 |

**Fluxo principal:**

1. O Familiar Principal autorizado consulta o log de auditoria em T17. `[US-033 CA1]` `[RF29]`
2. A consulta respeita o escopo de dados autorizado ao ator. `[US-033 CA2]`
3. Os eventos apresentam, quando aplicável, usuário, categoria/papéis, Pessoa Idosa, data/hora, operação, recurso e resultado. `[US-033 CA3]` `[RN-008]`
4. Exportações CSV e tentativas de acesso negadas podem ser verificadas na trilha quando registradas conforme as regras canônicas. `[US-033 CA4]` `[RN-008]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Pessoa Idosa:** a T17 não está disponível, e o fato de sua tentativa negada ser auditada não lhe concede a consulta. `[EA]` `[MP]`
- **X2 — Ator sem autorização:** o acesso é bloqueado e auditado (NT-04). `[US-035 CA1]` `[US-035 CA2]`

**Pós-condições:** nenhum evento é alterado pela consulta. `[US-033 CA1]` `[RNF03]`

**Fontes e pendências:**

- A auditoria guarda um snapshot **mínimo** de categoria e papéis, sem conteúdo clínico, tokens, senha ou cópia integral de registros. `[DB-024]`
- A auditoria é retida sem expiração automática enquanto não houver política aprovada. `[DB-023]`
- **Q08 (em aberto):** o RF29 diz "conforme permissão", e o ator da US-033 é o Familiar Principal.
- Filtros e período da consulta não estão especificados.

#### U-36 — Corrigir registro

| Campo | Especificação |
|---|---|
| Objetivo | Criar nova versão vinculada, nunca sobrescrever. `[UC-03]` |
| Ator principal | Usuário com Permissão Efetiva (conexão UC03-C18) `[UC-03]` |
| Atores secundários | Nenhum documentado. |
| Pré-condições | (1) O registro original existe. `[US-034 CA2]` (2) O ator tem permissão efetiva **atual** para produzir o mesmo tipo de registro. `[US-034 CA1]` `[RN-006]` |
| Evento de início | O ator inicia a correção de um registro, a partir de T06 ou T07 (telas registradas na US-034). `[US-034 CA1]` |
| RF/US | RNF02 / US-034 |
| Critérios utilizados | US-034 CA1, CA2, CA3, CA4; referência cruzada: US-016 CA3; obrigação transversal NT-04: US-035 CA1, CA2 |

**Fluxo principal:**

1. O ator solicita a correção de um registro. `[US-034 CA1]` `[RNF02]`
2. O sistema exige permissão efetiva atual para produzir o mesmo tipo de registro. A correção **não** é restrita ao autor original. `[US-034 CA1]` `[RN-006]` `[MP]`
3. A correção cria um novo registro vinculado ao original e não apaga, sobrescreve nem altera diretamente o original. `[US-034 CA2]` `[RN-005]` `[RN-006]`
4. As revisões são tipadas por domínio (Diário, Consulta e Administração), e o fato original permanece protegido contra alteração e exclusão. `[DB-008]`
5. Na V1, a correção pode alterar descrição ou observação e o instante declarado, com justificativa. Não altera identidade, vínculo de rede, autor original nem regime ou ocorrência. `[DB-036]`
6. A correção preserva autoria, data/hora e histórico das versões. `[US-034 CA3]` `[RN-006]` `[V1]`

**Fluxos alternativos:** nenhum documentado.

**Exceções:**

- **X1 — Permissão apenas de leitura:** não concede correção. `[US-034 CA4]` `[RN-006]` `[MP]`
- **X2 — Ator sem permissão atual para o tipo de registro:** a correção é negada, e a tentativa é bloqueada e auditada (NT-04). `[US-034 CA1]` `[US-035 CA1]` `[US-035 CA2]`
- **X3 — Pessoa Idosa:** não corrige registros. `[RN-009]` `[MP]` `[EA]`

**Pós-condições:**

- O original permanece intacto, e a correção vinculada pode ser identificada no histórico. `[US-034 CA2]` `[US-016 CA3]`
- Autoria, data/hora e histórico das versões ficam preservados. `[US-034 CA3]`

**Fontes e pendências:**

- Se sintomas e intercorrências (U-28) usam a revisão tipada do Diário não está documentado.
- A correção de anexos exige nova decisão (DB-013).
- Os campos da justificativa não estão especificados.

#### Síntese — domínio C, parte 2

| Caso | RF/US | Critérios usados | Decisões e notas | Pendências principais |
|---|---|---|---|---|
| U-28 | RF18 / US-021 | US-021 CA1–CA4 | RN-005, RN-010, N04 (não é atraso) | Campos; revisão tipada do sintoma |
| U-29 | RF19 / US-022 | US-022 CA1–CA3 | DB-008, DB-009, RN-010 | Quem registra consulta além do Profissional; campos |
| U-30 | RF23 / US-027 | US-027 CA1–CA3 | DB-013 | Tipos e tamanhos de arquivo; correção de anexo |
| U-33 | RF27 / US-031 | US-031 CA1–CA3 | N01–N04 obrigatórias | Lista de opcionais por contexto; quem acessa a T16 |
| U-34 | RF28 / US-032 | US-032 CA1–CA4 | RN-008, RN-011 | Colunas e formato do CSV |
| U-35 | RF29 / US-033 | US-033 CA1–CA4 | RN-008, DB-023, DB-024 | Q08; filtros |
| U-36 | RNF02 / US-034 | US-034 CA1–CA4 | RN-005, RN-006, DB-008, DB-036 | Revisão do sintoma; anexos; justificativa |

#### Encerramento da especificação dos casos de uso

| Domínio | Seção | Casos especificados |
|---|---|---|
| A — Pessoas, Identidade e Rede | [21.6](#216-especificação-formal--domínio-a-pessoas-identidade-e-rede) | 11 (U-01–U-11) |
| B — Organização dos Cuidados | [21.7](#217-especificação-formal--domínio-b-organização-dos-cuidados) | 9 (U-12–U-17, U-19–U-21) |
| C — parte 1 | [21.8](#218-especificação-formal--domínio-c-parte-1-diário-histórico-e-medicamentos) | 5 (U-22–U-26) |
| C — parte 2 | 21.9 | 7 (U-28–U-30, U-33–U-36) |
| **Total** | | **32 de 32** |

A especificação formal cobre os 32 casos inventariados. As **lacunas da [seção 21.5](#215-lacunas-a-esclarecer-antes-da-especificação-completa)** e as pendências registradas em cada caso **continuam em aberto**. Esta especificação é documental: não declara implementação, testes nem homologação acadêmica, e não encerra as demais entregas da M3.

## 22. Matrizes de rastreabilidade

**Situação: parcialmente documentado.** A Rodada 4E.1 (seções 22.1–22.6) cobre a cadeia `Requisito ↔ User Story ↔ Tela/Estado ↔ Caso de Uso/Nota`. A Rodada 4E.2 (seções 22.7–22.9) acrescenta classes e banco, distinguindo vínculos documentados, candidatos e ausentes. Os vínculos diretos classe ↔ US/tabela e os componentes continuam sem comprovação.

### 22.1 Método e fontes

As matrizes foram geradas e conferidas automaticamente a partir das fontes abaixo. Cada vínculo é classificado pela natureza da fonte:

| Situação | Significado | Fontes |
|---|---|---|
| **APROVADO** | Vínculo canônico do GitHub | [REQUIREMENTS_INDEX.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml); [USER_STORIES_INDEX.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml) (origem e telas, declaradas canônicas no índice); [TRACEABILITY_MATRIX.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/TRACEABILITY_MATRIX.md) ("fonte canônica"); critérios aprovados (P01/#73) |
| **DOCUMENTADO** | Registrado em contrato ou matriz de modelagem, **sem aprovação canônica** | Contratos UC-01/02/03 (status "PRONTA PARA VALIDAÇÃO"), via [capítulo 21](#21-especificação-dos-casos-de-uso); [MATRIZ-RASTREABILIDADE-2026-10-27.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md) (aceite documental do solicitante, com ressalvas, e não homologação acadêmica) |
| **CANDIDATO** | Proposta de cobertura **a validar**, nunca promovida a vínculo aprovado | [matriz-rastreabilidade.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/matriz-rastreabilidade.md) ("'Candidato' é proposta de cobertura a validar") |
| **AUSENTE** | Não identificado na fonte | — |

**Bidirecionalidade:**

- Cada vínculo pode ser lido nos dois sentidos: a matriz direta parte das US (22.2), a reversa parte dos requisitos (22.3), e as 22.4 e 22.5 partem dos casos e das telas.
- **Conferências automáticas:**
  - o conjunto requisito → US do `REQUIREMENTS_INDEX.yaml` é idêntico ao do `TRACEABILITY_MATRIX.md`;
  - as 36 origens US → requisito batem com os 36 vínculos requisito → US;
  - a origem citada na matriz UML candidata é igual à origem canônica nas 36 US;
  - todo U-XX citado na matriz UC-G existe no inventário de 32 casos.
- **Não se inferem associações por semelhança de nomes.** Estados e ações `E-XX` e notificações `N-XX` não são telas.

### 22.2 Matriz direta: US → requisito → tela/estado → caso de uso

Colunas:

- **Origem** e **Telas (índice)**: APROVADO, do índice de US.
- **Tela/ação (TM)**: APROVADO, coluna do `TRACEABILITY_MATRIX.md` para o requisito de origem.
- **Caso/nota**: DOCUMENTADO, contratos via capítulo 21.
- **Caso candidato (UML)**: CANDIDATO, não homologado.

| US | Origem | Telas (índice) | Tela/ação (TM) | Caso de uso / nota | Caso candidato (UML) | Situação / ressalva |
|---|---|---|---|---|---|---|
| US-001 | RF01 | T02 | T02 | U-01 | Cadastrar conta | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-002 | RF02 | T01 | T01 | U-02 | Autenticar-se | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-003 | RF03 | T12 | T12 | U-03 | Cadastrar perfil da Pessoa Idosa | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-004 | RF03 | T12 | T12 | U-04 | Atualizar perfil | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-005 | RF04 | T13 | T13 | U-05 | Vincular membro | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-006 | RF04 | T13 | T13 | U-06 | Desvincular membro | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-007 | RF05 | T13 | T13/E24/E25 | U-07, U-08 | Gerenciar papéis familiares | Origem e telas APROVADAS; caso DOCUMENTADO; US em múltiplos casos; U-08 cita a US-007 sem RF explícito |
| US-008 | RF06 | T04 | T04 | U-12 | Gerenciar plantões | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-009 | RF07 | T04, T03 | T04, T05 | U-13 | Consultar calendário | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-010 | RF07 | T05 | T04, T05 | U-14 | Consultar detalhe do dia | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-011 | RF08 | T04, T13 | T04/E05 | U-15 | Atribuir responsável a plantão | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-012 | RF09 | AUSENTE no índice | E06, E07 | U-16 | Solicitar troca de plantão | Origem APROVADA; caso DOCUMENTADO; tela ausente no índice; o TM indica ação E06, E07 |
| US-013 | RF09 | AUSENTE no índice | E06, E07 | U-17 | Responder troca de plantão | Origem APROVADA; caso DOCUMENTADO; tela ausente no índice; o TM indica ação E06, E07 |
| US-014 | RF10 | T04 | N01 → T04 | Nota UC-02/NT-01 (N01) | Notificar mudança de plantão | Origem APROVADA; nota DOCUMENTADA; o candidato UML trata como caso; os contratos tratam como nota de sistema |
| US-015 | RF11 | T06 | T06 | U-22 | Registrar no diário | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-016 | RF12 | T07 | T07 | U-23 | Consultar histórico | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-017 | RF14 | T08 | T08 | U-24 | Cadastrar medicamento | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-018 | RF15 | T08 | T08 | U-25 | Definir posologia e horários | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-019 | RF16 | T08, T05 | T08/E16 | U-26 | Registrar administração | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-020 | RF17 | T03, T08, T09 | N02 → T05 | Nota UC-03/NT-01 (N02) | Receber lembrete programado | Origem APROVADA; nota DOCUMENTADA; o candidato UML trata como caso; os contratos tratam como nota de sistema |
| US-021 | RF18 | T06, T05 | T06/T05 | U-28 | Registrar sintoma/intercorrência | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-022 | RF19 | T10 | T10 | U-29 | Registrar consulta/recomendação | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-023 | RF20 | T11, T05 | T11 | U-19 | Registrar compromisso | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-024 | RF21 | T09 | T09 | U-20 | Gerenciar tarefas | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-025 | RF21 | T09, T05 | T09 | U-21 | Concluir tarefa | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-026 | RF22 | T14 | T14 | U-09 | Manter contato importante | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-027 | RF23 | T06, T10 | E10 | U-30 | Anexar documento/imagem | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-028 | RF24 | T15 | T15 | U-10 | Consultar emergência | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-029 | RF25 | T03 | N03 → T05/T07 | Nota UC-03/NT-02 (N03) | Notificar cuidado realizado | Origem APROVADA; nota DOCUMENTADA; o candidato UML trata como caso; os contratos tratam como nota de sistema |
| US-030 | RF26 | T03, T05, T09 | N04 → T05; resumo possível em T03 | Nota UC-03/NT-03 (N04) | Alertar atraso de cuidado | Origem APROVADA; nota DOCUMENTADA; o candidato UML trata como caso; os contratos tratam como nota de sistema |
| US-031 | RF27 | T16 | T16 | U-33 | Configurar preferências | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-032 | RF28 | T07 | T07/E13 — Familiar Principal | U-34 | Exportar histórico CSV | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-033 | RF29 | T17 | T17 | U-35 | Consultar auditoria | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-034 | RNF02 | T06, T07 | E12 | U-36 | Corrigir registro | Origem e telas APROVADAS; caso DOCUMENTADO |
| US-035 | RNF01 | T17 | E27/T17 | Nota UC-03/NT-04 (Bloqueio/auditoria (RNF01)) | Bloquear acesso não autorizado | Origem APROVADA; nota DOCUMENTADA; o candidato UML trata como caso; os contratos tratam como nota de sistema |
| US-036 | RF30 | T01, T02, T12 | T01/T02 + T12 + estados read-only autorizados | U-02, U-10, U-11, U-23 | Consultar próprio cuidado | Origem e telas APROVADAS; caso DOCUMENTADO; US em múltiplos casos |

### 22.3 Matriz reversa: requisito → US

O vínculo requisito → US é APROVADO e idêntico no índice de requisitos e no `TRACEABILITY_MATRIX.md`. Requisitos transversais **não** recebem US fictícia; as US que os citam aparecem só como referências do snapshot dos critérios (capítulo 13), **sem** constituir segunda origem.

| Requisito | Tipo | US de origem | Tela/ação (TM) | Casos de uso (via US) | Observação |
|---|---|---|---|---|---|
| RF01 | RF | US-001 | T02 | U-01 | — |
| RF02 | RF | US-002 | T01 | U-02 | — |
| RF03 | RF | US-003, US-004 | T12 | U-03, U-04 | — |
| RF04 | RF | US-005, US-006 | T13 | U-05, U-06 | — |
| RF05 | RF | US-007 | T13/E24/E25 | U-07, U-08 | o TM associa RF05 a E25 (Transferir Principal), mas o contrato não liga U-08 ao RF05 (ver 22.6) |
| RF06 | RF | US-008 | T04 | U-12 | — |
| RF07 | RF | US-009, US-010 | T04, T05 | U-13, U-14 | — |
| RF08 | RF | US-011 | T04/E05 | U-15 | — |
| RF09 | RF | US-012, US-013 | E06, E07 | U-16, U-17 | — |
| RF10 | RF | US-014 | N01 → T04 | Nota UC-02/NT-01 (N01) | — |
| RF11 | RF | US-015 | T06 | U-22 | — |
| RF12 | RF | US-016 | T07 | U-23 | — |
| RF13 | RF transversal | — (transversal) | todos os registros relevantes | — | Citado no snapshot dos critérios de US-015, US-019, US-021, US-022 (não é origem) |
| RF14 | RF | US-017 | T08 | U-24 | — |
| RF15 | RF | US-018 | T08 | U-25 | — |
| RF16 | RF | US-019 | T08/E16 | U-26 | — |
| RF17 | RF | US-020 | N02 → T05 | Nota UC-03/NT-01 (N02) | — |
| RF18 | RF | US-021 | T06/T05 | U-28 | — |
| RF19 | RF | US-022 | T10 | U-29 | — |
| RF20 | RF | US-023 | T11 | U-19 | — |
| RF21 | RF | US-024, US-025 | T09 | U-20, U-21 | — |
| RF22 | RF | US-026 | T14 | U-09 | — |
| RF23 | RF | US-027 | E10 | U-30 | — |
| RF24 | RF | US-028 | T15 | U-10 | — |
| RF25 | RF | US-029 | N03 → T05/T07 | Nota UC-03/NT-02 (N03) | — |
| RF26 | RF | US-030 | N04 → T05; resumo possível em T03 | Nota UC-03/NT-03 (N04) | — |
| RF27 | RF | US-031 | T16 | U-33 | — |
| RF28 | RF | US-032 | T07/E13 — Familiar Principal | U-34 | — |
| RF29 | RF | US-033 | T17 | U-35 | — |
| RF30 | RF | US-036 | T01/T02 + T12 + estados read-only autorizados | U-02, U-10, U-11, U-23 | — |
| RNF01 | RNF | US-035 | E27/T17 | Nota UC-03/NT-04 (Bloqueio/auditoria (RNF01)) | — |
| RNF02 | RNF | US-034 | E12 | U-36 | — |
| RNF03 | RNF transversal | — (transversal) | T17 / auditoria | — | Citado no snapshot dos critérios de US-033, US-035, US-036 (não é origem) |

### 22.4 Casos de uso e notas

**32 casos** (DOCUMENTADO) com seus vínculos e a correspondência com os objetivos do UC-G, segundo a [MATRIZ-RASTREABILIDADE-2026-10-27.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md). Essa matriz registra, para os 16 objetivos UCG-01 a UCG-16, os casos U-XX de origem.

| Caso | Diagrama | RF/RNF | US | Objetivo(s) UC-G | Especificação |
|---|---|---|---|---|---|
| U-01 Cadastrar conta | UC-01 | RF01 | US-001 | — (não exibido no UC-G) | 21.6 |
| U-02 Autenticar-se | UC-01 | RF02 | US-002, US-036 | — (não exibido no UC-G) | 21.6 |
| U-03 Cadastrar perfil da Pessoa Idosa | UC-01 | RF03 | US-003 | UCG-01 | 21.6 |
| U-04 Atualizar perfil da Pessoa Idosa | UC-01 | RF03 | US-004 | UCG-01 | 21.6 |
| U-05 Vincular membro à rede | UC-01 | RF04 | US-005 | UCG-02 | 21.6 |
| U-06 Desvincular membro da rede | UC-01 | RF04 | US-006 | UCG-02 | 21.6 |
| U-07 Gerenciar papéis familiares | UC-01 | RF05 | US-007 | UCG-02 | 21.6 |
| U-08 Transferir Familiar Principal | UC-01 | Não identificado na fonte | US-007 | UCG-02 | 21.6 |
| U-09 Manter contato importante | UC-01 | RF22 | US-026 | — (não exibido no UC-G) | 21.6 |
| U-10 Consultar informações de emergência | UC-01 | RF24 | US-028, US-036 | UCG-16 | 21.6 |
| U-11 Consultar o próprio cuidado | UC-01 | RF30 | US-036 | UCG-13, UCG-14 | 21.6 |
| U-12 Gerenciar plantões | UC-02 | RF06 | US-008 | UCG-03 | 21.7 |
| U-13 Consultar escala de cuidados | UC-02 | RF07 | US-009 | UCG-05 | 21.7 |
| U-14 Consultar detalhamento do dia | UC-02 | RF07 | US-010 | UCG-05 | 21.7 |
| U-15 Atribuir responsável ao plantão | UC-02 | RF08 | US-011 | — (não exibido no UC-G) | 21.7 |
| U-16 Solicitar troca de plantão | UC-02 | RF09 | US-012 | UCG-06 | 21.7 |
| U-17 Responder troca de plantão | UC-02 | RF09 | US-013 | — (não exibido no UC-G) | 21.7 |
| U-19 Registrar compromisso | UC-02 | RF20 | US-023 | — (não exibido no UC-G) | 21.7 |
| U-20 Criar e atribuir tarefa | UC-02 | RF21 | US-024 | — (não exibido no UC-G) | 21.7 |
| U-21 Concluir tarefa | UC-02 | RF21 | US-025 | — (não exibido no UC-G) | 21.7 |
| U-22 Registrar ocorrência no diário | UC-03 | RF11 | US-015 | UCG-07 | 21.8 |
| U-23 Consultar histórico de cuidados | UC-03 | RF12 | US-016, US-036 | UCG-15 | 21.8 |
| U-24 Cadastrar medicamento | UC-03 | RF14 | US-017 | UCG-09 | 21.8 |
| U-25 Registrar posologia e horários | UC-03 | RF15 | US-018 | — (não exibido no UC-G) | 21.8 |
| U-26 Registrar administração de medicamento | UC-03 | RF16 | US-019 | UCG-10 | 21.8 |
| U-28 Registrar sintoma ou intercorrência | UC-03 | RF18 | US-021 | UCG-07 | 21.9 |
| U-29 Registrar consulta ou recomendação | UC-03 | RF19 | US-022 | UCG-11 | 21.9 |
| U-30 Anexar documento ou imagem | UC-03 | RF23 | US-027 | UCG-12 | 21.9 |
| U-33 Configurar notificações opcionais | UC-03 | RF27 | US-031 | — (não exibido no UC-G) | 21.9 |
| U-34 Exportar histórico em CSV | UC-03 | RF28 | US-032 | UCG-04 | 21.9 |
| U-35 Consultar auditoria | UC-03 | RF29 | US-033 | — (não exibido no UC-G) | 21.9 |
| U-36 Corrigir registro | UC-03 | RNF02 | US-034 | UCG-08 | 21.9 |

**Notas de sistema e de restrição** (DOCUMENTADO; **não são casos de uso**):

| Nota | Evento ou obrigação | RF/RNF | US |
|---|---|---|---|
| UC-02/NT-01 | N01 | RF10 | US-014 |
| UC-03/NT-01 | N02 | RF17 | US-020 |
| UC-03/NT-02 | N03 | RF25 | US-029 |
| UC-03/NT-03 | N04 | RF26 | US-030 |
| UC-03/NT-04 | Bloqueio/auditoria (RNF01) | RNF01 | US-035 |

`UC-02/NT-01` (N01) e `UC-03/NT-01` (N02) são notas diferentes com o mesmo identificador local (lacuna 2 da seção 21.5).

**Objetivos UC-G e casos de origem** (DOCUMENTADO):

| Objetivo | Ator exibido | Objetivo exibido | Casos de origem | Ressalva da fonte |
|---|---|---|---|---|
| UCG-01 | Familiar Principal | Cadastrar / manter perfil | U-03, U-04 | Cadastro inicial exige bootstrap restrito DB-002; papel Principal ainda não existe na constituição prévia |
| UCG-02 | Familiar Principal | Constituir e gerir rede | U-05, U-06, U-07, U-08 | Caso resumido, não substitui vínculo, desvínculo, papel e transferência atômica em separado |
| UCG-03 | Familiar Principal | Gerenciar plantões | U-12 | UC02 define «Usuário Autorizado»: aqui é uma participação autorizada, não exclusividade do Principal |
| UCG-04 | Familiar Principal | Exportar histórico CSV | U-34 | Exclusivo do Principal vigente; auditar e limitar histórico |
| UCG-05 | Familiar Apoio/Emergência | Consultar calendário | U-13, U-14 | Só com vínculo e contexto de leitura autorizados |
| UCG-06 | Familiar Apoio/Emergência | Solicitar troca de plantão | U-16 | Deve ser Usuário Vinculado ao plantão do pedido; não é acesso irrestrito por categoria |
| UCG-07 | Familiar Apoio/Emergência | Registrar cuidado | U-22, U-28 | Exige Plantonista Atual ou atribuição operacional explícita e autorização ao tipo |
| UCG-08 | Familiar Apoio/Emergência | Corrigir registro | U-36 | Exige na hora da correção a permissão efetiva de produzir mesmo tipo |
| UCG-09 | Profissional da Saúde | Cadastrar medicamento | U-24 | Profissional precisa estar vinculado/autorizado e respeitar domínio do recurso |
| UCG-10 | Profissional da Saúde | Registrar administração | U-26 | Não inferir que só Profissional pode registrar; permissionamento é contextual |
| UCG-11 | Profissional da Saúde | Registrar consulta | U-29 | Caso integral é «consulta ou recomendação»; assinatura visual é abreviada |
| UCG-12 | Profissional da Saúde | Anexar documento | U-30 | Anexo a original compatível, um pai global e permissões do recurso |
| UCG-13 | Pessoa Idosa | Consultar próprio perfil | U-11 | Não há caso U-xx exclusivo «Consultar próprio perfil» em UC01; é refinamento seletivo da whitelist |
| UCG-14 | Pessoa Idosa | Consultar próprio cuidado | U-11 | Somente seu próprio contexto e leitura |
| UCG-15 | Pessoa Idosa | Consultar histórico | U-23 | Sem exportar nem corrigir |
| UCG-16 | Pessoa Idosa | Consultar emergência | U-10 | Somente leitura e escopo próprio |

**Casos sem objetivo UC-G correspondente**, pela coluna "Fonte verificável": U-01, U-02, U-09, U-15, U-17, U-19, U-20, U-21, U-25, U-33, U-35 (11).

A lista de "lacunas conscientes" da própria fonte (U-01, U-02, U-08, U-21, U-33 e U-35) **não coincide** com esse cálculo:

- a U-08 aparece como origem do UCG-02, um resumo de gestão da rede;
- U-09, U-15, U-17, U-19, U-20 e U-25 não são mencionados nas lacunas.

A fonte adverte: "Não usar UC-G para provar cobertura integral". O UC-G permanece **cobertura executiva**, e nenhum novo U-XX foi criado.

### 22.5 Rastreabilidade por telas e estados

**Telas principais T01–T17:**

| Tela | US (índice, APROVADO) | US (TM, APROVADO) | Casos via US (DOCUMENTADO) | Notificações com destino na tela | Divergência índice × TM |
|---|---|---|---|---|---|
| T01 | US-002, US-036 | US-002; autenticação compartilhada com US-036 | U-02, U-10, U-11, U-23 | — | — |
| T02 | US-001, US-036 | US-001; ativação/cadastro compartilhado com US-036 | U-01, U-02, U-10, U-11, U-23 | — | — |
| T03 | US-009, US-020, US-029, US-030 | US-009, US-020, US-029, US-030 | U-13 | N04 | — |
| T04 | US-008, US-009, US-011, US-014 | US-008, US-009, US-011, US-012, US-013, US-014 | U-12, U-13, U-15 | N01 | só no TM: US-012, US-013 |
| T05 | US-010, US-019, US-021, US-023, US-025, US-030 | US-010; contexto US-019, US-020, US-021, US-023, US-025, US-030, US-034 | U-14, U-19, U-21, U-26, U-28 | N02, N03, N04 | só no TM: US-020, US-034 |
| T06 | US-015, US-021, US-027, US-034 | US-015, US-021, US-027 | U-22, U-28, U-30, U-36 | — | só no índice: US-034 |
| T07 | US-016, US-032, US-034 | US-016, US-032, US-034 | U-23, U-34, U-36 | N03 | — |
| T08 | US-017, US-018, US-019, US-020 | US-017, US-018, US-019, US-020 | U-24, U-25, U-26 | — | — |
| T09 | US-020, US-024, US-025, US-030 | US-024, US-025; lembrete/atraso quando aplicável | U-20, U-21 | — | só no índice: US-020, US-030 |
| T10 | US-022, US-027 | US-022, US-027 | U-29, U-30 | — | — |
| T11 | US-023 | US-023 | U-19 | — | — |
| T12 | US-003, US-004, US-036 | US-003, US-004, US-036 | U-02, U-03, U-04, U-10, U-11, U-23 | — | — |
| T13 | US-005, US-006, US-007, US-011 | US-005, US-006, US-007; suporte US-011 | U-05, U-06, U-07, U-08, U-15 | — | — |
| T14 | US-026 | US-026 | U-09 | — | — |
| T15 | US-028 | US-028 | U-10 | — | — |
| T16 | US-031 | US-031 | U-33 | — | — |
| T17 | US-033, US-035 | US-033, US-035 | U-35 | — | — |

Destinos das notificações conforme as decisões P04 registradas no TM e no capítulo 14. As notificações são **eventos automáticos**, não telas.

**Estados e ações E01–E27** ([TRACEABILITY_MATRIX.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/TRACEABILITY_MATRIX.md), seção "Ações/estados não tratados como telas principais"): todos são ações ou estados dentro de telas existentes, **nunca telas independentes**. O vínculo com requisito só existe quando a tabela RF/RNF do TM cita o identificador.

| Estado/ação | Descrição (TM) | Requisito que o cita no TM | Situação |
|---|---|---|---|
| E01 | Credenciais inválidas | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E02 | Validação do cadastro | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E03 | Novo plantão | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E04 | Editar/cancelar plantão | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E05 | Atribuir plantonista | RF08 | APROVADO |
| E06 | Solicitar troca | RF09 | APROVADO |
| E07 | Aceitar/recusar troca | RF09 | APROVADO |
| E08 | Estados do dia | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E09 | Novo registro de cuidado | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E10 | Anexar documento/imagem | RF23 | APROVADO |
| E11 | Detalhe de registro | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E12 | Correção | RNF02 | APROVADO |
| E13 | Exportação CSV | RF28 | APROVADO |
| E14 | Cadastro de medicamento | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E15 | Posologia/horários | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E16 | Administração de medicamento | RF16 | APROVADO |
| E17 | Criar/atribuir tarefa | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E18 | Concluir tarefa | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E19 | Consulta/recomendação | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E20 | Compromisso | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E21 | Cadastrar/atualizar pessoa idosa | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E22 | Vincular membro | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E23 | Desvincular membro | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E24 | Gerenciar papéis | RF05 | APROVADO |
| E25 | Transferir Principal | RF05 | APROVADO |
| E26 | Manter contato | Não identificado na fonte | AUSENTE (sem requisito no TM) |
| E27 | Acesso negado | RNF01 | APROVADO |

Os estados de configuração do acesso da Pessoa Idosa (não configurado, convite, convite enviado e acesso ativo) são estados da T12, não telas (TM).

### 22.6 Lacunas e cobertura

**Contagens verificadas:**

| Item | Valor |
|---|---|
| RF / RNF / US / casos / telas | 30 / 3 / 36 / 32 / 17 |
| US na matriz direta | 36 de 36 |
| Requisitos na matriz reversa | 33 de 33 (30 RF + 3 RNF) |
| Estados/ações E-XX | 27 (nenhum tratado como tela) |

**Vínculos por situação:**

| Vínculo | APROVADO | DOCUMENTADO | CANDIDATO | AUSENTE |
|---|---:|---:|---:|---:|
| US → requisito de origem | 36 | — | — | 0 |
| Requisito → tela/ação (TM) | 33 | — | — | 0 |
| US → tela (índice) | 48 (em 34 US) | — | — | 2 US (US-012, US-013) |
| E-XX → requisito (TM) | 10 | — | — | 17 |
| Caso → US | — | 35 | — | 0 |
| Caso → RF | — | 31 | — | 1 (U-08) |
| Nota → US | — | 5 | — | 0 |
| Objetivo UC-G → caso | — | 22 (16 objetivos) | — | 0 |
| US → caso candidato (matriz UML) | — | — | 36 | — |
| US → classes, dados e cenários candidatos (matriz UML) | — | — | 36 linhas, não consolidadas | — |

**Divergências entre fontes** (registradas, não corrigidas):

| # | Divergência | Fontes | Tratamento |
|---|---|---|---|
| 1 | **Correspondência UC-G ↔ U-XX existe na fonte.** A seção 21.3 e a lacuna 7 da 21.5 dizem que o UC-G não registra correspondência, com base só no `UC-G.md`. A matriz de 27/10 a registra para os 16 objetivos. | `UC-G.md` × MATRIZ-RASTREABILIDADE-2026-10-27 | Adotada a matriz de 27/10 (DOCUMENTADO). Texto das seções 21.3 e 21.5 corrigido na Rodada 4E.2. |
| 2 | **US-012 e US-013 sem tela no índice**, mas o TM as associa à T04 (Tela → US) e às ações E06/E07. | Índice de US × TM | Mantidas como AUSENTE no índice e APROVADO no TM; sem inferência. |
| 3 | **Tela → US difere entre o índice e o TM** em 4 telas: T04: só TM US-012/US-013; T05: só TM US-020/US-034; T06: só índice US-034; T09: só índice US-020/US-030. | Índice de US × TM | Registrado. O TM inclui contextos ("suporte", "contexto") que o índice não lista, e vice-versa. |
| 4 | **RF05 ↔ transferência de Principal.** O TM associa RF05 a T13/E24/**E25 (Transferir Principal)**, enquanto o contrato UC-01 não cita RF para a U-08. | TM × UC-01 | Evidência **indireta** para resolver a lacuna 3 da 21.5. RF05 **não** foi atribuído à U-08 sem decisão. |
| 5 | **Notificações e bloqueio como casos candidatos.** A matriz UML lista US-014, US-020, US-029, US-030, US-035 com "caso de uso candidato", e os contratos os tratam como notas de sistema ou restrição. | Matriz UML × UC-02/UC-03 | Prevalecem os contratos; candidatos não promovidos. |
| 6 | **Destino de N03:** T07 na integridade do protótipo; T05/T07 no catálogo e no TM. | Seção 15.6 | Já registrada; mantida. |
| 7 | **Lacunas conscientes do UC-G** (U-01, U-02, U-08, U-21, U-33, U-35) × casos sem objetivo correspondente pelo mapeamento (U-01, U-02, U-09, U-15, U-17, U-19, U-20, U-21, U-25, U-33, U-35). | MATRIZ-RASTREABILIDADE-2026-10-27 | Registrada na 22.4; o UC-G não prova cobertura integral. |

**Vínculos candidatos que exigem validação:**

- Os 36 "casos de uso candidatos", as classes ou conceitos candidatos, os cenários de sequência, atividade ou estado candidatos e os dados persistentes candidatos da matriz UML.
- Nenhum desses vínculos foi promovido. A própria fonte adverte que a coluna de classes "não garante classe final, atributo, cardinalidade ou tabela" e que os dados candidatos precisam ser conferidos no modelo e no SQL vigentes.

**Limitações registradas na Rodada 4E.1 (classes, componentes e tabelas):** as seções 22.7–22.9 (Rodada 4E.2) trataram classes e banco; componentes e os vínculos diretos continuam pendentes (L24).

- **Classes:** não há matriz aprovada US ou caso → classe. O CL-G e os CL-0x são seletivos e de modelagem (capítulo 19).
- **Tabelas:** não há matriz aprovada US ou RN → tabela. O vínculo RN/RF/US ↔ tabelas está no PR #126 (Draft, não mesclado), e o DB-G é um recorte de 17 tabelas (capítulo 16).
- **Componentes:** a cadeia oficial do TM termina em "Componente"; o mapeamento semântico tela → componente foi consolidado na Rodada 4J em [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md).
- **Conclusão:** esta seção cobre requisito, US, tela/estado e caso/nota. Classes e banco estão nas seções 22.7–22.8, com vínculos ainda candidatos; a cobertura ponta a ponta está na [seção 22.9](#229-cobertura-e-lacunas-ponta-a-ponta) e **não** é completa.

### 22.7 Matriz de classes e conceitos

Fontes: [CL-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/CL-G.md) (DOCUMENTADO, 27/10/2026, aceite documental com ressalvas), [MATRIZ-RASTREABILIDADE-2026-10-27.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md) (DOCUMENTADO) e [matriz-rastreabilidade.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/matriz-rastreabilidade.md) (CANDIDATO).

O CL-G é um **recorte conceitual seletivo**, não o inventário de todas as classes do sistema ([seção 19.4](#194-cl-g--núcleo-conceitual-integrado-de-classes)). Nenhum atributo, operação, associação ou multiplicidade foi acrescentado.

**22.7.1 Classes do núcleo CL-G (16)**

| Classe | Relações CL-G | Diagramas de domínio de origem | RF/US/caso |
|---|---|---|---|
| `Usuario` | R01, R14 | CL-01 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `PessoaIdosa` | R01, R02 | CL-01 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `RedeCuidado` | R02, R03 | CL-01 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `MembroRede` | R03, R04, R05, R06, R14, R15, R16, R17, R18 | CL-01, CL-02 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `AtribuicaoPapelFamiliar` | R04 | CL-01 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `Plantao` | R05, R07 | CL-02 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `SolicitacaoTrocaPlantao` | R07, R15, R16, R17 | CL-02 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `Tarefa` | R06, R08 | CL-02 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `ConclusaoTarefa` | R08, R18 | CL-02 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `Medicamento` | R09 | CL-03 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `RegimeMedicamento` | R09, R10 | CL-03 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `HorarioRegime` | R10, R11 | CL-03 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `OcorrenciaProgramada` | R11, R12 | CL-03 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `AdministracaoMedicamento` | R12 | CL-03 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `RegistroCuidado` | R13 | CL-03 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |
| `CorrecaoRegistro` | R13 | CL-03 | DOCUMENTADO POR GRUPO na especificação CL-0x (Rodada 4J; ver [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md)) |

**22.7.2 Relações CL-G (18)**

Multiplicidades na ordem Classe 1 / Classe 2; em R14–R18, reproduzidas como na fonte, com o rótulo de cada extremidade. Evidência física **somente quando a própria fonte a cita**; a FK foi conferida no SQL pela coluna citada.

| Rel. | Associação | Multiplicidades | Contrato de origem | Limite registrado (matriz de 27/10) | Evidência física citada na fonte |
|---|---|---|---|---|---|
| R01 | Usuario — PessoaIdosa | 0..1 / 0..1 | CL01-R01 (CL-01) | Conta de titular idoso opcional | Não citada na fonte |
| R02 | PessoaIdosa — RedeCuidado | 1 / 0..1 | CL01-R02 (CL-01) | Perfil sem rede possível; rede aponta a um perfil | Não citada na fonte |
| R03 | RedeCuidado — MembroRede | 1 / 1..* operacional | CL01-R03 (CL-01) | 1..* **somente para rede operacional**; mínimo de Principal e Profissional é restrição de negócio, não capturável por essa multiplicidade | Não citada na fonte |
| R04 | MembroRede — AtribuicaoPapelFamiliar | 1 / 0..* | CL01-R05 (CL-01) | Apenas membro familiar recebe papel | Não citada na fonte |
| R05 | MembroRede — Plantao | 1 / 0..* | CL02-R01 (CL-02) | Responsável único por plantão; sobreposição entre plantões permitida | Não citada na fonte |
| R06 | MembroRede — Tarefa | 0..1 / 0..* | CL02-R04 (CL-02) | Responsável opcional antes de atribuição | Não citada na fonte |
| R07 | Plantao — SolicitacaoTrocaPlantao | 1 / 0..* | CL02-R02 (CL-02) | Uma solicitação refere-se a um plantão | Não citada na fonte |
| R08 | Tarefa — ConclusaoTarefa | 1 / 0..1 | CL02-R05 (CL-02) | Ciclo único da V1 | Não citada na fonte |
| R09 | Medicamento — RegimeMedicamento | 1 / 0..* | CL03-R01 (CL-03) | Um medicamento pode ter planos versionados | Não citada na fonte |
| R10 | RegimeMedicamento — HorarioRegime | 1 / 0..* | CL03-R02 (CL-03) | Zero ou mais horários prescritos | Não citada na fonte |
| R11 | HorarioRegime — OcorrenciaProgramada | 0..1 / 0..* | CL03-R03 (CL-03) | Quando origem é tarefa, horário ausente | Não citada na fonte |
| R12 | OcorrenciaProgramada — AdministracaoMedicamento | 0..1 / 0..1 | CL03-R04 (CL-03) | Avulsa permitida, vinculação em até uma ocorrência | Não citada na fonte |
| R13 | RegistroCuidado — CorrecaoRegistro | 1 / 0..* | CL03-R05 (CL-03) | Correção versão ligada ao original; não é composição | Não citada na fonte |
| R14 | Usuario — MembroRede | Usuario 1; MembroRede 0..* | CL01-R04 (CL-01) | Relação integrada na 4ª rodada (AG3-006) | `membro_rede.usuario_id` → `fk_membro_usuario_tipo` (DOCUMENTADO; FK conferida no SQL) |
| R15 | SolicitacaoTrocaPlantao — MembroRede (solicitante) | Solicitação 0..*; MembroRede 1 | CL02-R03a (CL-02) | Relação integrada na 4ª rodada (AG3-006) | `solicitacao_troca_plantao.solicitante_membro_id` → `fk_troca_solicitante` (DOCUMENTADO; FK conferida no SQL) |
| R16 | SolicitacaoTrocaPlantao — MembroRede (destinatário) | Solicitação 0..*; MembroRede 1 | CL02-R03b (CL-02) | Relação integrada na 4ª rodada (AG3-006) | `solicitacao_troca_plantao.destinatario_membro_id` → `fk_troca_destinatario` (DOCUMENTADO; FK conferida no SQL) |
| R17 | SolicitacaoTrocaPlantao — MembroRede (respondente) | Solicitação 0..*; MembroRede 0..1 | CL02-R03c (CL-02) | Relação integrada na 4ª rodada (AG3-006) | `solicitacao_troca_plantao.respondido_por_membro_id` → `fk_troca_respondente` (DOCUMENTADO; FK conferida no SQL) |
| R18 | MembroRede — ConclusaoTarefa (executor) | MembroRede 1; ConclusaoTarefa 0..* | CL02-R06 (CL-02) | Relação integrada na 4ª rodada (AG3-006) | `conclusao_tarefa.executor_membro_id` → `fk_conclusao_executor` (DOCUMENTADO; FK conferida no SQL) |

**Relação derivada, fora das 18:** `Tarefa — OcorrenciaProgramada` é suportada pelo SQL (`fk_ocorrencia_tarefa`, colunas `rede_id, tarefa_id`, com XOR de origem), mas "não é relação CL03-R03 e deve ser modelada conceitualmente como relação derivada" (matriz de 27/10). Não foi acrescentada ao CL-G; depende da decisão DB-029.

**Nota — as seis evidências físicas são FKs compostas.** A coluna citada na fonte serviu apenas para identificar a constraint. Nenhuma das seis é FK simples. Listas completas, conferidas no SQL:

| Relação | Constraint | Tabela filha (colunas) | Tabela pai (colunas referenciadas) |
|---|---|---|---|
| R14 | `fk_membro_usuario_tipo` | `membro_rede` (`usuario_id`, `tipo_usuario_exigido`) | `usuario` (`usuario_id`, `tipo_acesso`) |
| R15 | `fk_troca_solicitante` | `solicitacao_troca_plantao` (`rede_id`, `solicitante_membro_id`) | `membro_rede` (`rede_id`, `membro_id`) |
| R16 | `fk_troca_destinatario` | `solicitacao_troca_plantao` (`rede_id`, `destinatario_membro_id`) | `membro_rede` (`rede_id`, `membro_id`) |
| R17 | `fk_troca_respondente` | `solicitacao_troca_plantao` (`rede_id`, `respondido_por_membro_id`) | `membro_rede` (`rede_id`, `membro_id`) |
| R18 | `fk_conclusao_executor` | `conclusao_tarefa` (`rede_id`, `executor_membro_id`) | `membro_rede` (`rede_id`, `membro_id`) |
| Tarefa–Ocorrência (derivada) | `fk_ocorrencia_tarefa` | `ocorrencia_programada` (`rede_id`, `tarefa_id`) | `tarefa` (`rede_id`, `tarefa_id`) |

As tabelas e relações das seções 22.7.2 e 22.8 não foram alteradas, e nenhuma relação conceitual foi criada.

**Classes deliberadamente excluídas do CL-G** (matriz de 27/10): `ContatoImportante`, `InformacaoEmergencia`, `Compromisso`, `Consulta`, `Recomendacao`, `Anexo`, `Auditoria`. Suas relações não são representadas como se os nós estivessem presentes.

**22.7.3 Conceitos e dados candidatos por US** (CANDIDATO, não promovidos)

A [matriz-rastreabilidade.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/matriz-rastreabilidade.md) propõe, por US, "classes/conceitos candidatos" e "dados persistentes candidatos". A própria fonte adverte que a coluna de classes "não garante classe final, atributo, cardinalidade ou tabela" e que os dados devem ser conferidos no SQL vigente. Os termos abaixo são reproduzidos literalmente, **sem** correspondência automática com as classes do CL-G nem com as tabelas do SQL.

| US | Origem | Conceitos candidatos | Dados persistentes candidatos |
|---|---|---|---|
| US-001 | RF01 | Conta, Usuário, convite | usuário, convite, rate limit |
| US-002 | RF02 | Conta, Credencial, Sessão | usuário, sessão, rate limit |
| US-003 | RF03 | Pessoa Idosa, Rede, Membro | pessoa idosa, rede, membro |
| US-004 | RF03 | Pessoa Idosa | pessoa idosa, auditoria |
| US-005 | RF04 | Membro, vínculo, categoria, papel | membro, atribuição de papel |
| US-006 | RF04 | Membro, vínculo, plantão/tarefa futuros | membro, histórico/auditoria |
| US-007 | RF05 | Papel, atribuição, Membro | atribuição de papel, auditoria |
| US-008 | RF06 | Plantão, responsável, histórico | plantão, histórico plantão |
| US-009 | RF07 | Plantão, calendário | plantão |
| US-010 | RF07 | Plantão, tarefa, cuidado programado, execução | dados de agenda/cuidado |
| US-011 | RF08 | Plantão, Membro, condição temporal | plantão, histórico |
| US-012 | RF09 | Solicitação de troca, Plantão, Membro | solicitação de troca |
| US-013 | RF09 | Solicitação de troca, Plantão | solicitação, histórico plantão |
| US-014 | RF10 | Evento de notificação, Plantão | outbox técnica/auditoria candidata |
| US-015 | RF11 | Registro de Cuidado, Autor | registro cuidado, auditoria |
| US-016 | RF12 | Registro de Cuidado, correção | registros/correções |
| US-017 | RF14 | Medicamento, regime | medicamento, regime |
| US-018 | RF15 | Regime, Horário, ocorrência programada | regime, horário, ocorrência |
| US-019 | RF16 | Administração, ocorrência, Medicamento | administração, correção |
| US-020 | RF17 | Ocorrência, responsável designado, entrega técnica | ocorrência, outbox/auditoria |
| US-021 | RF18 | Registro de Cuidado | registro cuidado |
| US-022 | RF19 | Consulta, Recomendação | consulta, recomendação, correção |
| US-023 | RF20 | Compromisso | compromisso |
| US-024 | RF21 | Tarefa, responsável, conclusão | tarefa |
| US-025 | RF21 | Tarefa, Conclusão | conclusão, idempotência |
| US-026 | RF22 | Contato Importante | contato |
| US-027 | RF23 | Anexo, registro/consulta/administração | anexo/metadados |
| US-028 | RF24 | Informação de Emergência | informação emergência |
| US-029 | RF25 | Registro/Evento, entrega técnica | outbox/auditoria candidata |
| US-030 | RF26 | Ocorrência, alerta, entrega técnica | ocorrência, outbox/auditoria |
| US-031 | RF27 | Preferência de Notificação | preferências |
| US-032 | RF28 | Exportação, Registro, Auditoria | auditoria, dados exportados conforme política |
| US-033 | RF29 | Evento de Auditoria | auditoria |
| US-034 | RNF02 | Original, Correção, versão | correções tipadas, auditoria |
| US-035 | RNF01 | Autorização, Auditoria | auditoria de negação |
| US-036 | RF30 | Pessoa Idosa, Conta, autorização | conta, habilitação, auditoria |

### 22.8 Matriz de persistência e banco

Fontes: [02_manifest_estrutura.json](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/02_manifest_estrutura.json) e [01_schema_completo_v1.sql](arquivos/sql/01_schema_completo_v1.sql), conferidos por busca direcionada (DOCUMENTADO: SQL V1 ratificado pelo solicitante, não executado em produção e sem homologação acadêmica), além de [DB-G.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/DB-G.md) (DOCUMENTADO, recorte). O dicionário de dados de `docs/09_BANCO_DE_DADOS/` é proposta e **não** foi usado como prova.

**Workbench × SQL:** as seis "vistas" do `.mwb` são **diagramas do modelo** ([seção 16.2](#162-modelo-eer-editável)); o SQL tem 0 `CREATE VIEW`.

**22.8.1 Tabelas do modelo físico consolidado (34)**

Coluna "FKs (filha / pai)": quantas FKs a tabela declara e quantas a referenciam, segundo o manifesto. Coluna "Classe com evidência citada": somente as relações cuja fonte cita uma coluna física desta tabela.

| Tabela | Fonte SQL | PK | FKs (filha / pai) | Diagramas Workbench temáticos | DB-G | Classe com evidência citada |
|---|---|---|---|---|---|---|
| `administracao_medicamento` | `001_rede_de_apoio_schema.sql` | sim | 5 / 2 | Medicação | Medicação e Programação | — |
| `anexo` | `001_rede_de_apoio_schema.sql` | sim | 4 / 0 | Diário e consultas | — | — |
| `atribuicao_papel_familiar` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Identidade e rede | Identidade e Rede | — |
| `auditoria` | `001_rede_de_apoio_schema.sql` | sim | 3 / 0 | Suporte técnico | Registro e Auditoria | — |
| `cadastro_rate_limit` | `004_cadastro_rate_limit.sql` | sim | 0 / 0 | Identidade e rede | — | — |
| `compromisso` | `001_rede_de_apoio_schema.sql` | sim | 3 / 1 | Agenda e tarefas, Diário e consultas | — | — |
| `conclusao_tarefa` | `001_rede_de_apoio_schema.sql` | sim | 3 / 0 | Agenda e tarefas | Plantões e Tarefas | R18 |
| `consulta` | `001_rede_de_apoio_schema.sql` | sim | 3 / 3 | Diário e consultas | — | — |
| `contato_importante` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Suporte técnico | — | — |
| `convite_cadastro_cuidador` | `003_convite_cadastro_cuidador.sql` | sim | 1 / 0 | Identidade e rede | — | — |
| `correcao_administracao_medicamento` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Medicação | — | — |
| `correcao_consulta` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Diário e consultas | — | — |
| `correcao_registro_cuidado` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Diário e consultas | Registro e Auditoria | — |
| `entrega_tecnica_notificacao` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Suporte técnico | — | — |
| `habilitacao_acesso_idoso` | `001_rede_de_apoio_schema.sql` | sim | 3 / 0 | Identidade e rede | — | — |
| `historico_plantao` | `001_rede_de_apoio_schema.sql` | sim | 4 / 0 | Agenda e tarefas | — | — |
| `horario_regime` | `001_rede_de_apoio_schema.sql` | sim | 1 / 2 | Medicação | Medicação e Programação | — |
| `idempotencia_comando` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Suporte técnico | — | — |
| `informacao_emergencia` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Suporte técnico | — | — |
| `login_rate_limit` | `005_sessoes_login.sql` | sim | 0 / 0 | Identidade e rede | — | — |
| `medicamento` | `001_rede_de_apoio_schema.sql` | sim | 2 / 1 | Medicação | Medicação e Programação | — |
| `membro_rede` | `001_rede_de_apoio_schema.sql` | sim | 3 / 12 | Identidade e rede, Agenda e tarefas, Medicação, Diário e consultas, Suporte técnico | Identidade e Rede | R14 |
| `ocorrencia_programada` | `001_rede_de_apoio_schema.sql` | sim | 4 / 1 | Agenda e tarefas, Medicação | Medicação e Programação | Tarefa–Ocorrência (derivada) |
| `pessoa_idosa` | `001_rede_de_apoio_schema.sql` | sim | 2 / 3 | Identidade e rede, Agenda e tarefas, Medicação, Diário e consultas, Suporte técnico | Identidade e Rede | — |
| `plantao` | `001_rede_de_apoio_schema.sql` | sim | 3 / 2 | Agenda e tarefas | Plantões e Tarefas | — |
| `preferencia_notificacao` | `001_rede_de_apoio_schema.sql` | sim | 2 / 0 | Suporte técnico | — | — |
| `recomendacao` | `001_rede_de_apoio_schema.sql` | sim | 3 / 0 | Diário e consultas | — | — |
| `rede_cuidado` | `001_rede_de_apoio_schema.sql` | sim | 2 / 15 | Identidade e rede, Agenda e tarefas, Medicação, Diário e consultas, Suporte técnico | Identidade e Rede | — |
| `regime_medicamento` | `001_rede_de_apoio_schema.sql` | sim | 2 / 2 | Medicação | Medicação e Programação | — |
| `registro_cuidado` | `001_rede_de_apoio_schema.sql` | sim | 2 / 2 | Diário e consultas | Registro e Auditoria | — |
| `sessao_usuario` | `005_sessoes_login.sql` | sim | 1 / 0 | Identidade e rede | — | — |
| `solicitacao_troca_plantao` | `001_rede_de_apoio_schema.sql` | sim | 4 / 0 | Agenda e tarefas | Plantões e Tarefas | R15, R16, R17 |
| `tarefa` | `001_rede_de_apoio_schema.sql` | sim | 3 / 2 | Agenda e tarefas | Plantões e Tarefas | — |
| `usuario` | `001_rede_de_apoio_schema.sql` | sim | 0 / 31 | Identidade e rede, Agenda e tarefas, Medicação, Diário e consultas, Suporte técnico | Identidade e Rede | — |

Totais conferidos na V1 histórica: 34 tabelas (34 blocos `CREATE TABLE` no SQL = 34 do manifesto), 34 com `PRIMARY KEY`, 79 FKs no manifesto e 79 ocorrências de `FOREIGN KEY` no SQL. Na V1.1 candidata: 81 FKs (seção 16.6). Todas as tabelas aparecem no diagrama Geral.

**22.8.2 Recorte DB-G (17 tabelas)**

| Agrupamento (DB-G) | Tabelas |
|---|---|
| Identidade e Rede | `usuario`, `pessoa_idosa`, `rede_cuidado`, `membro_rede`, `atribuicao_papel_familiar` |
| Plantões e Tarefas | `plantao`, `solicitacao_troca_plantao`, `tarefa`, `conclusao_tarefa` |
| Medicação e Programação | `medicamento`, `regime_medicamento`, `horario_regime`, `ocorrencia_programada`, `administracao_medicamento` |
| Registro e Auditoria | `registro_cuidado`, `correcao_registro_cuidado`, `auditoria` |

- **Natureza seletiva:** 17 das 34 tabelas e 11 segmentos exemplificativos. Não equivalem a 11 FKs: um segmento agrupa duas FKs.
- **Não substitui o físico:** a fonte manda validar cada PK/FK contra o SQL e não usar o DB-G para engenharia reversa.
- **Fora do DB-G:** 17 tabelas: `anexo`, `cadastro_rate_limit`, `compromisso`, `consulta`, `contato_importante`, `convite_cadastro_cuidador`, `correcao_administracao_medicamento`, `correcao_consulta`, `entrega_tecnica_notificacao`, `habilitacao_acesso_idoso`, `historico_plantao`, `idempotencia_comando`, `informacao_emergencia`, `login_rate_limit`, `preferencia_notificacao`, `recomendacao`, `sessao_usuario`.

**22.8.3 Vínculos classe ↔ tabela**

- **DOCUMENTADO** (coluna física citada na fonte, FK conferida no SQL): as 5 relações R14–R18 da seção 22.7.2 e a relação derivada `Tarefa — OcorrenciaProgramada` (`fk_ocorrencia_tarefa`).
- **AUSENTE** (sem fonte explícita): a correspondência entre cada uma das 16 classes do CL-G e uma tabela. CL-G e DB-G selecionam recortes paralelos, com nomes semelhantes (por exemplo, `Plantao` e `plantao`, `CorrecaoRegistro` e `correcao_registro_cuidado`), mas **nenhuma fonte consultada declara essa correspondência** para todos os pares. A semelhança de nome não foi tratada como vínculo.
- **CANDIDATO:** os "dados persistentes candidatos" por US (22.7.3), em linguagem livre e sem nomes de tabela verificados.

### 22.9 Cobertura e lacunas ponta a ponta

| Elo | Situação verificável | Classificação |
|---|---|---|
| Requisito → US | 31 de 33 requisitos com US de origem; RF13 e RNF03 transversais, sem US | APROVADO |
| US → caso de uso ou nota sistêmica | 36 de 36: 31 em casos de uso, 5 só em notas sistêmicas | DOCUMENTADO |
| Caso → classe | 36 de 36 US ligadas a classes **por grupo** na especificação UML (`00-matriz-rastreabilidade.md`); nenhum vínculo item a item | DOCUMENTADO POR GRUPO (Rodada 4J) |
| US → conceitos candidatos | 36 linhas na matriz UML | CANDIDATO |
| Relações entre classes (CL-G) | 18 relações e 16 classes | DOCUMENTADO |
| Relação CL-G → FK física | 5 de 18 (R14–R18) com coluna citada na fonte e FK conferida; 13 sem evidência física citada | DOCUMENTADO / AUSENTE |
| Classe → tabela | 23 classes dos CL-01/02/03 (incluindo as 16 do CL-G) com tabela citada na própria especificação; 7 tabelas declaradas fora do modelo de domínio; 4 tabelas sem classe | DOCUMENTADO / NÃO APLICÁVEL / LACUNA (Rodada 4J) |
| Tabelas verificadas no SQL | 34 de 34 (CREATE TABLE, PK e manifesto); 79 FKs na V1, 81 na V1.1 candidata | DOCUMENTADO |
| US → tabela | 36 de 36 pelo requisito de origem, na análise do PR #126 conferida contra as fontes vigentes; 36 linhas de dados candidatos na matriz UML | ANALÍTICO (não canônico) / CANDIDATO |
| Requisito → classe → tabela, ponta a ponta | Cadeia montada por elos de naturezas diferentes (canônico, documentado por grupo, analítico); nenhuma cadeia aprovada | PARCIAL |
| Tela → componente | 17 de 17 telas com componentes semânticos (`COMPONENT_MAP.yaml`); IDs de instância não verificados | DOCUMENTADO (semântico, Rodada 4J) |

**Sem comprovação direta:**

- Qualquer cadeia completa requisito → US → caso → classe → tabela.
- O vínculo caso ↔ classe item a item: a fonte só agrupa.
- A aprovação dos vínculos classe ↔ tabela citados na especificação CL-0x, que está "pronta para validação".
- O vínculo RN/RF/US ↔ tabelas, que é análise do PR #126 (Draft, não mesclado), conferida mas não canônica.
- A ligação entre componentes de interface e classes ou tabelas: nenhuma fonte a registra.

**Limites:**

- A existência das 34 tabelas e das FKs (79 na V1, 81 na V1.1 candidata) comprova **estrutura física**. Não comprova que telas, serviços, autorização ou controles de acesso funcionam, nem que a implementação atende aos requisitos.
- As relações CL-G e DB-G são recortes documentados e **não** provam cobertura integral nem homologação acadêmica.
- A matriz do capítulo 22 continua **parcial**.

> ✅ **PENDÊNCIAS L24 e L28 — RESOLVIDAS COM EVIDÊNCIA (Rodada 4P):**
> - **Estrutura aprovada pelo usuário (D-15):** matriz por grupo, com justificativa individual das 4 tabelas sem classe e sem correspondência artificial classe ↔ tabela.
> - **Vínculos com fonte explícita:** FK ↔ associação (24/24) e tela → atributo (17/17 telas).
> - **Limites:** a aceitação da estrutura **não** homologa cada vínculo e não é aprovação coletiva da equipe.

### 22.10 Matriz técnica consolidada (Rodada 4J)

[MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md) reúne, para as 36 US, os elos requisito → US → caso → classe → tabela e tela → componente, com a natureza de cada vínculo: DOCUMENTADA, DOCUMENTADA POR GRUPO, ANALÍTICA (PR #126, conferida), CANDIDATA, NÃO APLICÁVEL ou LACUNA. Nenhum vínculo foi criado, e o PR #126 não foi promovido a fonte canônica.

- **Tabelas sem classe:** a UML da disciplina é esboço seletivo (ver [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720)); as quatro tabelas sem classe não recebem correspondência inventada.
- **Correção desta rodada:** as seções 22.7.1 e 22.9 diziam que não havia vínculo documentado caso → classe nem classe → tabela. A especificação UML da M2 (`docs/uml/especificacao-para-figma/`) os registra: por grupo, na matriz de elementos, e por classe, na coluna "Evidência" dos CL-01/02/03. Esses arquivos estão "prontos para validação", não homologados.
- **Cobertura:** US → caso de uso ou nota sistêmica 36/36, sendo **31 com caso de uso e 5 só com nota sistêmica** (US-014, US-020, US-029, US-030, US-035; redação corrigida na Rodada 4O); tela → atributo 17/17 telas (49 informações classificadas, [matriz técnica, seção 9](MATRIZ_RASTREABILIDADE_TECNICA.md#9-tela--atributo-rodada-4o)); US → classe 36/36 por grupo; tabela → classe 23/34, com 7 não aplicáveis e 4 lacunas; tela → componente 17/17.

### 22.11 Rastreabilidade dos artefatos da Rodada 4P

| Artefato | Requisitos e US | Casos de uso | Regras e decisões | SQL | Telas (protótipo candidato) |
|---|---|---|---|---|---|
| MT-01 · troca | RF09, RF10 · US-012, US-013 (+ CC-01 a CC-03 candidatos) | U-16, U-17 | DB-006, DB-022; RC-01, RC-02, RC-07 | `solicitacao_troca_plantao`, `ck_troca_status`; MIG-01 na V1.1 candidata (`ck_troca_enc_*`, `fk_troca_encerrada_*`) | T04, E06, E07, solicitação cancelada, resposta invalidada |
| MT-02 · tarefa | RF21 · US-024, US-025, US-006 | U-20, U-21, U-06 | DB-007, DB-028, DB-032; RC-05 | `tarefa`, `conclusao_tarefa`, `ck_tarefa_status` | T09, nova tarefa |
| MT-03 · plantão | RF06, RF08, RF10 · US-008, US-011, US-013 | U-12, U-15, U-17 | DB-005, DB-011, DB-022; RC-03; DC-01 (decidida) | `plantao`, `historico_plantao`, `ck_plantao_situacao` | T04 |
| MT-04 · anexo | RF23 · US-027 | U-30 | DB-013, DB-037 | `anexo`, `ck_anexo_estado`, `ck_anexo_pai` | T10, registrar consulta |
| SQ-IDEM | RF21 · US-025 | U-21 | DB-021, DB-032, DB-038; RC-06 | `idempotencia_comando`, `uq_conclusao_ciclo`, `uq_conclusao_comando` | T09 |
| Matriz O-01 a O-29 | RF05 e as US das operações | U-01 a U-36 (rótulos de ator) | RN-001–RN-011; D-05, D-07, D-08; DC-01 a DC-03 (decididas) | — | Superfícies da matriz canônica |

**Contagens:** baseline de 125 critérios aprovados (36 US), inalterada; 3 critérios candidatos (CC-01 a CC-03) contados à parte; 32 casos de uso especificados; 31 US com caso de uso e 5 com nota sistêmica.

### 22.12 Sincronização integral das fontes candidatas (Rodada 4P.4)

Cadeia completa das alterações introduzidas desde a Rodada 4P. Todas são candidatas: autorizadas individualmente pelo usuário, integradas na branch do PR #140, **sem** aprovação coletiva, validação da cliente ou homologação docente.

| Fonte | Requisito · US · critério | Caso de uso | Classe e comportamento | Persistência (V1.1) | Interface (protótipo candidato) |
|---|---|---|---|---|---|
| RC-01 · cancelamento pelo solicitante | RF09 · US-012 · CC-01 | U-16 (A-C1); UC-02 candidato | CL-02 candidato `cancelar()`; MT-01; SQ-02 candidato (nota ref) | `encerramento_motivo = CANCELADA_SOLICITANTE`, `ck_troca_enc_solicitante`, `fk_troca_encerrada_membro` | J2-03 (`8099:4437`) |
| RC-02 · invalidação por alteração ou cancelamento do plantão | RF09, RF10 · US-013 · CC-02 | U-17 (X-C2); NT-02 | `invalidar(motivo)`; MT-01 TR-5; MT-03 | `INVALIDADA_ALTERACAO/CANCELAMENTO`, `ck_troca_enc_comando`, `fk_troca_encerrada_usuario` | J3-06 (`8099:4571`) |
| DC-01 · encerramento temporal | RF09 · US-013 · CC-02 | NT-02 | MT-01 TR-5; MT-03 (condição derivada) | `INVALIDADA_ENCERRAMENTO`, `ck_troca_enc_temporal`; varredura testada só em SQL | — (bloqueio lógico; sem tela própria) |
| RC-03 · plantão encerrado é condição derivada | RF06, RF08 · US-008, US-011 | U-12, U-15 | MT-03 | `plantao.fim_em`, `ck_plantao_situacao` (CONCLUIDO reservado) | T04 ("Encerrado") |
| RC-04 · rede ENCERRADA reservada | RF05 | — | ausência justificada de máquina | `ck_rede_situacao` | — |
| RC-05 · cancelamento de tarefa só no desligamento | RF21 · US-006, US-025 | U-06, U-21 | MT-02 | `tarefa.status = CANCELADA` | J6-01 |
| RC-06 · ordem dos comandos idempotentes | RF21 · US-025 | U-21 | SQ-IDEM | `idempotencia_comando`, `uq_conclusao_comando` | T09 |
| RC-07 · elegibilidade do solicitante | RF09 · US-012 · CC-03 | U-16 (pré-condição) | MT-01 (nota de pré-condição) | FKs compostas com `rede_id` | J2-01 (`8098:3592`) |
| DC-02, DC-03 e matriz O-01 a O-29 | RF05 e US das operações | rótulos de ator dos casos | — | — | superfícies da matriz canônica |
| MIG-01 | RF09, RF10 | U-16, U-17 | CL-02, CL-G e DB-B candidatos | 5 colunas, 2 índices, 6 CHECKs, 2 FKs; Workbench V1.1 com 0 diferenças | — |

**Cobertura sem confusão:** 31 US estão vinculadas a casos de uso e 5 são cobertas por notas sistêmicas (seção 22.4); as fontes candidatas acima não mudam essa contagem. Baseline preservada: 30 RF, 3 RNF, 36 US, 125 critérios aprovados; 3 critérios complementares candidatos (CC-01 a CC-03) à parte. Matriz detalhada e situação atual dos achados tela × atributo: [MATRIZ_RASTREABILIDADE_TECNICA.md, seções 9.4 e 10](MATRIZ_RASTREABILIDADE_TECNICA.md#94-situação-atual-dos-achados-rodada-4p4).

## 23. Processos e métricas

**Situação: parcialmente documentado.** As seções 23.1–23.5 registram a coleta das 24 issues da M3 em 28/11/2026 (Rodada 4I) e são **preservadas como registro histórico**. As seções 23.6–23.10 trazem a coleta consolidada do semestre em 29/11/2026 (Rodada 4M), que **prevalece** para a M3 onde os números diferem. O Throughput por fechamentos definitivos e o WIP foram calculados; Lead Time e Cycle Time por fechamentos definitivos continuam indisponíveis (L26).

### 23.1 Fonte, período e população

- **Fonte dos dados:** GitLab `projeto6`, via eventos de label (`resource_label_events`), eventos de estado (`resource_state_events`) e notas das issues, por GET autenticado. A exportação bruta não é publicada.
- **Momento da coleta:** 28/11/2026, por volta das 15:31 (UTC−4); reconferida sem alterações na missão M3-GITLAB-02. O último evento de label registrado é de 28/11, 12:44.
- **Período:** 12/11/2026 até o momento da coleta, em America/Porto_Velho (UTC−4). As issues foram criadas em 11/11 no horário local, que corresponde a 12/11 em UTC.
- **População:** as 24 issues #255–#278 da milestone "Milestone 3 (Final)".

### 23.2 Definições operacionais e fontes

As Diretrizes GERAIS tornam as quatro métricas obrigatórias na FS I (R67 §2), mas só dão a regra de cálculo do Throughput. As fórmulas de Lead Time, Cycle Time e WIP vêm da oficina de Kanban da disciplina (R70), material da cópia arquivada do AVA; nenhuma fórmula é atribuída ao professor além do que essas fontes dizem.

| Métrica | Definição adotada | Fonte |
|---|---|---|
| Throughput | Issues fechadas nativamente por período (semana) | R67 §6: "é esse fechamento — não a label — que deve ser usado para calcular o Throughput"; R70 §5 |
| Lead Time | Fechamento nativo − criação da issue | R70 §5: "Data de criação até o fechamento" |
| Cycle Time | Fechamento nativo − entrada em `workflow::Doing` | R70 §5: "Data em que entrou em workflow::Doing até o fechamento". Nenhuma das 24 issues da M3 entrou em `Doing` mais de uma vez, então não há ambiguidade de data. No semestre, uma issue da M1 entrou duas vezes (seção 23.8). |
| WIP | Issues com `workflow::Doing` num dado momento | R67 §6 ("Doing — conta para o WIP"); R70 §5 |

### 23.3 Situação das issues no momento da coleta

| Item | Quantidade |
|---|---:|
| Issues | 24 |
| Abertas nativamente | 24 |
| Fechadas nativamente | 0 |
| Com `workflow::Closed` | 19 |
| Com `workflow::Doing` | 1 (#274, também com `workflow::Backlog`) |
| Só `workflow::Backlog` | 4 (#275–#278) |

Em 26/11/2026, às 23:59: 17 com `workflow::Closed`, 1 com `workflow::Doing` (#273) e 6 com `workflow::Backlog`.

### 23.4 Métricas oficiais

| Métrica | População | Resultado | Limitação |
|---|---|---|---|
| **Throughput** | 24 | **0** no período; semana ISO 46: 0, 47: 0, 48 (parcial): 0 | Nenhuma das 24 issues da M3 foi fechada nativamente (o único evento do semestre, revertido, é da M1; seção 23.7) |
| **Lead Time** | Issues fechadas nativamente (0) | **Indisponível** | Depende de fechamento nativo |
| **Cycle Time** | Issues fechadas nativamente (0) | **Indisponível** | Depende de fechamento nativo |
| **WIP no momento da coleta** | 24 | **1** (#274) | Valor de 28/11 às 15:31, não de fim de dia; a #274 tem duas labels de workflow |
| **WIP máximo nos recortes diários** | 24 | **5** (fim de 12/11, 16/11 e 18/11) | Recorte às 23:59 de cada dia, de 12/11 a 27/11 |
| **WIP máximo intradiário** | 24 | **5**, alcançado em 5 momentos, o primeiro em 12/11 às 19:16 | Calculado com todos os eventos de entrada e saída de `Doing`; o resultado não muda com a ordem de eventos simultâneos |

O fechamento nativo deve ocorrer só após a validação, por exemplo na monitoria (R67 §6), e o DoD das issues também o exige. **Throughput zero não constitui, isoladamente, prova de irregularidade.** Como referência, a oficina sugere limite de 4 a 6 itens em `Doing` para um grupo de 4 pessoas (R70 §4.1); a configuração de limite no board não foi verificada.

**WIP às 23:59 de cada dia (UTC−4):** 12/11 5, 13/11 4, 14/11 4, 15/11 4, 16/11 5, 17/11 3, 18/11 5, 19/11 3, 20/11 3, 21/11 3, 22/11 3, 23/11 2, 24/11 3, 25/11 2, 26/11 1, 27/11 1; 28/11 (no momento da coleta) 1.

### 23.5 Indicadores auxiliares (label `workflow::Closed`)

Medem o tempo até a **label** `workflow::Closed`, que **não** é fechamento nativo. **Não substituem** as métricas oficiais da seção 23.4; contar pela label "infla a métrica e esconde trabalho não validado" (R70 §5).

| Indicador | Fórmula | População | Resultado |
|---|---|---|---|
| Criação até a label `Closed` | Primeira adição de `workflow::Closed` − criação | 19 issues com a label | Média 8.99 dias; mediana 7.93; mínimo 1.89; máximo 16.62 |
| `Doing` até a label `Closed` | Primeira adição de `workflow::Closed` − adição de `workflow::Doing` | 19 issues com as duas labels | Média 2.64 dias; mediana 1.23; mínimo 0.21; máximo 15.96 |
| Labels `Closed` por semana ISO | Contagem por semana da primeira adição | 19 | Semana 46: 3; semana 47: 9; semana 48 (parcial, até 28/11): 7 |

**Limitações:** a label pode ser aplicada sem que o checklist esteja completo (há 12 issues com label `Closed` e checklist 0/9). Os indicadores refletem movimentação no board, não a conclusão validada da tarefa.

### 23.6 Coleta consolidada do semestre (29/11/2026)

- **Fonte:** GitLab `projeto6` (id 492), por GET autenticado com paginação completa: issues em todos os estados, `resource_label_events`, `resource_state_events`, `resource_milestone_events` e notas. A exportação bruta não é publicada.
- **Momento:** 29/11/2026, **15:34**, em America/Porto_Velho (UTC−4). Todas as datas e semanas ISO usam esse fuso, inclusive para a M1 e a M2.
- **População:** 190 issues: M1 70, M2 96 e M3 24 (seção 10.6).
- **Períodos:** as janelas das milestones no GitLab (M1 21/07–15/09, M2 16/09–20/10, M3 21/10–08/12/2026); a M3 está em andamento e foi medida até a coleta. O primeiro `workflow::Doing` do semestre é de 31/08/2026, 22:00.
- **Agregados publicados:** [METRICAS_CONSOLIDADAS_SEMESTRE.md](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.md) e [JSON](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.json), no acervo do repositório; a seção 9 desse documento traz as correções de 29/11.

### 23.7 Fechamento nativo, reabertura e convenção operacional

| Grandeza | Valor | Evidência |
|---|---:|---|
| Issues fechadas nativamente no momento da coleta | **0** de 190 | Estado `opened` em todas; `closed_at` vazio |
| Eventos históricos de fechamento nativo | **1** | #34 (M1), `closed` em 09/09/2026, 14:31:33 |
| Fechamentos posteriormente revertidos | **1** | A mesma #34, `reopened` às 14:31:42 (9 s depois) |
| Fechamentos definitivos elegíveis para cálculo | **0** | — |
| Conclusões pelo quadro (label `workflow::Closed`) | **186** de 190 | Eventos de label |

**Convenção operacional da equipe** (as fontes não tratam de reabertura; R67 §6 e R70 §5 falam só em "issues fechadas"; **não é determinação do professor**):

- o Throughput oficial conta apenas fechamentos vigentes;
- Lead Time e Cycle Time oficiais usariam o último fechamento vigente;
- no quadro, cada issue conta uma vez, na última adição de `workflow::Closed`.

Por essa convenção, o **Throughput por fechamentos definitivos é 0** no semestre, e **Lead Time e Cycle Time por fechamentos definitivos continuam indisponíveis**. Conclusão pelo quadro **não** é fechamento nativo.

### 23.8 Métricas por milestone e do semestre

| Indicador | M1 | M2 | M3 | Semestre |
|---|---:|---:|---:|---:|
| Issues | 70 | 96 | 24 | 190 |
| Com label `Closed` | 70 | 96 | 20 | 186 |
| Atualmente fechadas nativamente | 0 | 0 | 0 | 0 |
| Throughput por fechamentos definitivos | 0 | 0 | 0 | 0 |
| Lead Time e Cycle Time por fechamentos definitivos | indisponíveis | indisponíveis | indisponíveis | indisponíveis |
| **Lead Time auxiliar** (criação → `Closed`), mediana | **14,6 d** | **3,2 d** | **8,3 d** | **5,2 d** |
| Lead Time auxiliar: média · p25–p75 · máximo | 12,7 d · 7,7–15,8 d · 16,9 d | 3,6 d · 2,8–4,8 d · 6,1 d | 9,4 d · 5,9–13,7 d · 17,7 d | 7,6 d · 3,1–13,8 d · 17,7 d |
| Denominador do Lead Time auxiliar | 70 | 96 | 20 | **186** |
| **Cycle Time auxiliar** (`Doing` → `Closed`), mediana | **2,3 h** | **1,1 h** | **28,5 h** | **1,7 h** |
| Cycle Time auxiliar: média · p25–p75 · máximo | 10,4 h · 1,4–5,4 h · 167 h | 3,9 h · 0,7–3,3 h · 53 h | 61,4 h · 24–77 h · 383 h | 14,1 h · 0,8–12,2 h · 383 h |
| Denominador do Cycle Time auxiliar (elegíveis / com `Closed`) | 38 / 70 | 80 / 96 | 20 / 20 | **138 / 186** |
| WIP máximo | 4 | 4 | 5 | 5 |
| WIP médio ponderado no tempo | 0,29 | 0,37 | 1,29 | 0,90 |

**Metodologia dos indicadores auxiliares:**

- A conclusão é a **última** adição de `workflow::Closed` nas issues que ainda têm essa label. O início é a **primeira** entrada em `workflow::Doing` anterior a ela (uma issue da M1 entrou em `Doing` duas vezes).
- As **48 issues** concluídas sem passagem registrada por `Doing` (32 da M1 e 16 da M2) **não têm duração auxiliar calculável** e ficam fora do Cycle Time; elas não recebem duração zero.
- Os valores do semestre foram calculados sobre a população inteira, **não** como média das três milestones.
- O WIP médio usa a janela de cada milestone; o do semestre vai do primeiro `Doing` (31/08) até a coleta. A janela da M1 começa em 21/07, antes do primeiro `Doing`, o que reduz a média, mas não o máximo.

**Diferença em relação à seção 23.5:** a coleta de 28/11 usou a **primeira** adição da label e 19 issues; esta usa a **última** adição e 20 issues, com a mesma regra para as três milestones. Por isso a mediana do Lead Time auxiliar da M3 passa de 7,93 d para 8,3 d.

### 23.9 Throughput semanal pelo quadro e evolução do WIP

| Semana ISO (UTC−4) | S35 | S36 | S37 | S38 | S39 | S40 | S41 | S42 | S43 | S44 | S45 | S46 | S47 | S48* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Conclusões pelo quadro | 0 | 16 | 54 | 0 | 0 | 0 | 0 | 87 | 9 | 0 | 0 | 3 | 9 | 8 |
| WIP máximo no dia, maior valor da semana | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 4 | 3 | 0 | 0 | 5 | 5 | 3 |

\* S48 parcial, até a coleta (29/11, 15:34). Zero significa semana sem evento; da S49 em diante não há dados.

- **WIP:** máximo de **5**, atingido pela primeira vez em 12/11/2026 às 19:16; médio de **0,90** no semestre; **1** no momento da coleta (a #275).
- **Teto da oficina:** a oficina sugere "1 a 2 itens por integrante em Doing; grupo de 4 → limite entre 4 e 6" (R70), o que é um **teto**. O WIP nunca passou de 6 e superou 4 apenas nas semanas S46 e S47; na maior parte do semestre ficou abaixo de 4.
- **Comparação entre milestones:** a M1 e a M2 tiveram ciclos curtos e conclusões concentradas no fim do período, com muitas issues sem passagem por `Doing`. A M3 tem tarefas maiores de consolidação, Cycle Time mais longo e uso completo da coluna `Doing`.

### 23.10 Comparação com as métricas apresentadas e limitações

| Milestone | Apresentado na época | Recalculado em 29/11 | Situação |
|---|---|---|---|
| M1 (slide de métricas, Figma `6023:1166`) | 70 issues; Lead Time de 15 d; Cycle Time de 2 h (38/70); S36 16 e S37 54 | 70; 14,6 d; 2,3 h (38/70); 16 e 54 | Confere |
| M2 (slide 18 da narrativa, `6330:3456`) | 96 issues; Lead Time de 3 d; Cycle Time de 1 h; S42 77 e S43 19 | 96; 3,2 d; 1,1 h; **S42 87 e S43 9** | Diverge só no Throughput semanal |
| M3 (coleta de 28/11, seção 23.4) | 19 com `Closed`; WIP 1 (#274); máximo 5 | 20 com `Closed`; WIP 1 (#275); máximo 5 | Atualizado pela movimentação de 29/11, 15:01 |

**Divergência da M2:** o slide da M2 agrupou as semanas em UTC. As 10 issues #170, #190–#193, #206, #207 e #232–#234 receberam `Closed` no domingo, 18/10, entre 20:13 e 23:21 (UTC−4), que já é segunda-feira, 19/10, em UTC. Em UTC−4, a contagem fica 87/9. Nenhuma conclusão da M1 ou da M3 muda de semana com o fuso. Além disso, os slides da M1 e da M2 chamavam de "concluídas" issues que só tinham a label.

**Limitações:**

1. Não há fechamento definitivo, então as métricas oficiais de tempo estão indisponíveis no semestre inteiro.
2. Os indicadores pela label medem o aceite da equipe, não a validação acadêmica.
3. O Cycle Time auxiliar cobre 138 das 186 issues concluídas pelo quadro.
4. As issues foram cadastradas em lote; o Lead Time inclui o tempo em fila desde o cadastro.
5. A M3 está em andamento.
6. O WIP atual pode mudar até a apresentação.
7. A coleta de 28/11 (seções 23.1–23.5) continua válida como registro do estado daquele dia.

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L26**
>
> **Insumo necessário:** fechamentos nativos definitivos das tarefas validadas, para calcular Lead Time e Cycle Time oficiais e atualizar o Throughput (seções 23.7–23.8).
>
> **Providência:** recalcular as métricas por nova coleta somente leitura depois dos fechamentos nativos.
>
> **Critério de conclusão:** métricas oficiais calculadas com fonte e data.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).

## 24. Limitações e pendências

Este capítulo é um **registro de acompanhamento** das limitações e pendências já registradas nos capítulos anteriores e no README da entrega. **Não substitui** os capítulos acadêmicos incompletos, que têm seus próprios placeholders `🚧 EM CONSTRUÇÃO`. O controle central, com ações, tipos e checklist, está em [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md). Uma pendência só é dada como resolvida com evidência, e não foram atribuídos responsáveis nem prazos, porque as fontes não os registram.

Colunas das tabelas:

- **Fonte:** a seção deste documento onde a pendência está registrada.
- **Impacto:** o critério de avaliação da M3 afetado, conforme a pontuação conferida em [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md).
- **Condição de resolução:** a evidência objetiva que encerra a pendência.

### 24.1 Fontes acadêmicas

| ID | Pendência | Fonte | Impacto na M3 | Condição de resolução |
|---|---|---|---|---|
| L01 | **RESOLVIDA COM EVIDÊNCIA (Rodada 4H.1).** Critérios e pontuação da M3 conferidos nas Diretrizes GERAIS §9.1 (R67, cópia arquivada do AVA): Documentação do Projeto 40, Diagramas UML 20, Modelagem do Banco de Dados 10, Processos 5, Apresentação 15, Auto-avaliação 5, Nota do Cliente 5, total 100. Ressalva: a cópia arquivada pode não refletir alterações posteriores no AVA. | [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md); [README](README.md#objetivo-da-entrega-m3) | Todos os critérios | Conferência registrada em [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) |
| L02 | Datas conferidas no cronograma (R68): Monitoria 3 em 01/12/2026, Milestone 3 (Final) em 08/12/2026 e Avaliação da Fábrica em 15/12/2026. A própria fonte declara o calendário **não definitivo** ("Aguardando calendário definitivo"). | [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md); [README](README.md#situação-acadêmica) | Todos os critérios | Confirmação do calendário definitivo |
| L03 | Não foi localizada, nas fontes consultadas, comprovação de homologação acadêmica. Documentação redigida, aceite documental do solicitante (27/10/2026) e encerramento operacional da M2 (PR #137, não mesclado) **não** equivalem a parecer ou nota do professor. | [Seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720); [README](README.md#situação-acadêmica) | Documentação, UML, Banco | Parecer ou nota do professor registrado |
| L04 | O material de apresentação existente (índice e frames da M2) pertence à **M2**, e não à apresentação final da M3. **Rodada 4M:** a condição de fato foi superada, porque existe a apresentação consolidada da M3 (ver L29). Pelo critério original, a L04 é encerrada junto com a L29 e continua aberta. | [Seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720); [capítulos 18–20](#18-diagramas-de-sequência) | Apresentação | Ver L29 |
| L05 | As diretrizes UML deste documento derivam de um PDF de aula (`diagramas/Aula_UML_60_Slides_Integral.pdf`) e de sua transcrição (`Aula_UML_Transcricao.md`), que **não estão versionados** no repositório; usa-se o resumo [`diretrizes-professor.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/diretrizes-professor.md). Rodada 4N: a fonte original ("UML — Modelagem do Sistema", Unidade 4) foi recuperada pelo ChatGPT, mas continua indisponível localmente; orientações verificadas e divergências com o resumo em [REVISAO_TECNICA_UML_E_BANCO_M3.md](REVISAO_TECNICA_UML_E_BANCO_M3.md#1-fontes-e-orientação-acadêmica-l05). | [Capítulo 25](#25-referências) | UML | PDF original disponível ou resumo validado pela equipe |

### 24.2 Cliente e stakeholders

| ID | Pendência | Fonte | Impacto na M3 | Condição de resolução |
|---|---|---|---|---|
| L06 | A RFP foi **localizada** (cópia arquivada do AVA, R69) e registrada em [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md). Falta decidir se uma cópia será versionada no repositório e confirmar que corresponde à versão vigente no AVA. | [Capítulo 6](#6-usuários-papéis-e-stakeholders); [FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md) | Documentação, Cliente | Decisão registrada e correspondência com o AVA confirmada |
| L07 | A RFP identifica a cliente (**Giulia**, sem sobrenome ou contato) e o contexto dos cuidadores (filhos, cônjuges, cuidadores contratados), mas não lista os demais stakeholders. Dados completos da cliente e stakeholders continuam pendentes. Nenhum sobrenome, contato, nota ou assinatura foi registrado ou inventado. | [Capítulo 6](#6-usuários-papéis-e-stakeholders) | Documentação | Dados fornecidos e validados pela equipe com a cliente |
| L08 | 🚧 EM CONSTRUÇÃO — Não foi localizada evidência verificável da avaliação da cliente nas fontes consultadas. A equipe deve informar se a avaliação já ocorreu e apresentar o registro, ou providenciar sua realização. | [README](README.md#situação-acadêmica) | Cliente | Avaliação real, com data e autoria |

### 24.3 Requisitos e casos de uso

| ID | Pendência | Fonte | Impacto na M3 | Condição de resolução |
|---|---|---|---|---|
| L09 | Ressalvas documentais **em aberto:** Q01, Q02 (elegibilidade da troca), Q03, Q04, Q06, Q07, Q08 e Q09. A Q05 e a natureza da troca (Q02-N) já foram esclarecidas por DB-030 e DB-006. **Resolvida na Rodada 4P:** Q02 decidida por D-08 e as demais com interpretação registrada por D-10. | [caracteristicas_requisitos.md, seção 7](caracteristicas_requisitos.md#7-ressalvas-e-ambiguidades-identificadas) | Documentação | Decisão registrada no GitHub para cada ressalva, mantendo ou alterando o texto aprovado por PR próprio |
| L10 | Prioridade e estabilidade não estão atribuídas (D8). Nenhuma classificação foi criada. **Resolvida na Rodada 4P:** decisão D-12 registrada e classificação preliminar preparada; a validação continua com a L11. | [caracteristicas_requisitos.md, seção 8](caracteristicas_requisitos.md#8-pendências-de-priorização-e-estabilidade) | Documentação | Decisão expressa de Kauã registrada no GitHub |
| L11 | A **correção** dos requisitos (aderência à necessidade da cliente) não pode ser comprovada documentalmente. | [caracteristicas_requisitos.md, seção 5](caracteristicas_requisitos.md#5-matriz-de-qualidade-dos-30-rf-e-3-rnf) | Documentação, Cliente | Validação dos requisitos com a cliente, registrada |
| L12 | Restam 8 lacunas do inventário de casos de uso e as pendências registradas em cada especificação. Entre elas: IDs ausentes (U-18, U-27, U-31, U-32), colisão de `NT-01`, RF não identificado da U-08, cinco US só em notas, RF13 e RNF03 sem linha própria, códigos de ator e fluxos sem resultado de interface. **Resolvida na Rodada 4P:** lacunas 1–7 decididas (D-11, seção 21.5). | [Seção 21.5](#215-lacunas-a-esclarecer-antes-da-especificação-completa); [seções 21.6–21.9](#216-especificação-formal--domínio-a-pessoas-identidade-e-rede) | Documentação, UML | Decisão da equipe sobre cada lacuna; as que exigirem mudança de fonte, por PR próprio |
| L13 | A matriz de permissões não atribui explicitamente as operações de plantões, tarefas, compromissos, medicamentos, consultas e preferências (T16) a categorias ou papéis. Rodada 4P: matriz O-01 a O-29 registrada como candidata (D-07); DC-02 e DC-03 pendentes. **Resolvida na Rodada 4P.1:** DC-02 e DC-03 decididas; matriz O-01 a O-29 sem pendência sensível. | [Seção 21.7](#217-especificação-formal--domínio-b-organização-dos-cuidados); [seções 21.8–21.9](#218-especificação-formal--domínio-c-parte-1-diário-histórico-e-medicamentos) | Documentação | Regra de permissão registrada no GitHub |
| L14 | **RESOLVIDA COM EVIDÊNCIA (Rodada 4F.2).** A U-02 e a U-08 citavam `US-036 CA2` e `US-007 CA1` sem declará-los no campo "Critérios utilizados"; os dois campos da [seção 21.6](#216-especificação-formal--domínio-a-pessoas-identidade-e-rede) passaram a declará-los, sem alterar critérios nem fluxos. | Relatório da Rodada 4D.2-C2 (PR #140) | Documentação | Verificação automática: todos os critérios citados nos 32 casos estão declarados |
| L15 | Sistemas similares, viabilidade e suposições de negócio, em três subitens. **L15-A (sistemas similares):** três sistemas comparados com fontes oficiais (Lotsa Helping Hands, Caring Village e CaringBridge), aguardando validação da equipe. **L15-B (viabilidade):** parcial; partes técnica, operacional e legal documentadas, econômica sem dados. **L15-C (suposições de negócio):** aberta. | [Capítulo 7](#7-abrangência-e-sistemas-similares); [capítulo 8](#8-suposições-e-dependências); [capítulo 9](#9-estudo-de-viabilidade) | Documentação | Os três subitens encerrados com fontes e validação da equipe |

### 24.4 Protótipo e UML

| ID | Pendência | Fonte | Impacto na M3 | Condição de resolução |
|---|---|---|---|---|
| L16 | **Resolvida com evidência (Rodada 4L):** os 26 frames do snapshot foram conferidos pixel a pixel com o Figma atual; 11 iguais e 15 só com fotos ilustrativas trocadas. Versões atuais exportadas. | [Seção 14.7](#147-conferência-do-protótipo-com-o-figma-atual-rodada-4l) | Documentação | Conferência registrada e vinculada |
| L17 | Divergências do protótipo: **versão definitiva entre A, B e C (seção 14.7)**; destino de N03; telas de US-012/US-013; tabela desatualizada em `SCREEN_STATES.md`; transições não comprovadas; rótulo "TARGET". Rodada 4P: versão B como candidata e correções no protótipo candidato (seção 15.7); oficialização pendente. Rodada 4P.1: regressões recuperadas (984/984 arestas da versão B preservadas; fluxos do PR #137 reconstruídos), seção 15.7.1; a oficialização depende do teste humano. Rodada 4P.2: jornada da Pessoa Idosa incorporada e referência única por jornada (seção 15.7.2); continua dependente do teste humano. Rodada 4P.4: 49 exportações do protótipo candidato (seção 15.7.3), nove pontos de partida (um por jornada); teste humano pendente. | [Seção 15.6](#156-limitações-e-divergências) | Documentação | Decisão e correção das fontes por PR próprio |
| L18 | **Resolvida com evidência (Rodada 4K):** as 6 pranchas gerais e os 19 diagramas por domínio foram exportados do Figma no estado atual (28/11/2026) para `img/uml/`, com node, data e verificação no [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md). As capturas de 16/10/2026 continuam como registro histórico. | [Seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720) | UML | Evidência atual vinculada |
| L19 | Não há máquina de estados. A decisão D2 (escopo de atividades e estados) está pendente. A fundamentação técnica da Rodada 4N ([revisão técnica, seção 4](REVISAO_TECNICA_UML_E_BANCO_M3.md#4-máquinas-de-estados-l19)) identifica 6 classes com atributo de status, situação ou estado e recomenda máquinas para troca, tarefa e plantão. Rodada 4O: especificações preliminares MT-01 a MT-04 ([seção 10](REVISAO_TECNICA_UML_E_BANCO_M3.md#10-especificações-preliminares-das-máquinas-de-estados)); decisões D-01 a D-05. **Resolvida na Rodada 4P:** D-01 registrada e MT-01 a MT-04 produzidas (seção 17.3). | [Seção 17.3](#173-outros-diagramas-de-atividades-e-máquinas-de-estados) | UML | Decisão registrada, confrontada com o AVA |
| L20 | Pendências declaradas pelas fontes UML: leitura em projetor; cobertura RF/US do UC-G; cenários 409 e de idempotência no SQ-G; classes omitidas do CL-G; fluxos navegáveis de troca e administração (AUD-M2-013). Revisão técnica registrada na Rodada 4N ([seção 3](REVISAO_TECNICA_UML_E_BANCO_M3.md#3-revisão-uml-l20)): sem erro no que está desenhado; faltam projetor e validação. Rodada 4O: tela → atributo concluído (R4N-08) e SQ-IDEM especificado; falta a leitura em projetor. **Resolvida na Rodada 4P:** revisão registrada (4N/4O/4P) e SQ-IDEM produzido; leitura em projetor na L29. | [Capítulos 17–20](#17-diagramas-de-atividades) | UML, Apresentação | Revisão independente e validação da equipe ou do professor |

### 24.5 Banco de dados

| ID | Pendência | Fonte | Impacto na M3 | Condição de resolução |
|---|---|---|---|---|
| L21 | Existem o SQL consolidado (34 tabelas; 79 FKs na V1 e 81 na V1.1 candidata) e os modelos Workbench (6 diagramas cada). A integridade estrutural, porém, **não** comprova regras de negócio, autorização, segurança nem comportamento da aplicação. | [Seção 16.1](#161-modelo-físico); [seção 16.2](#162-modelo-eer-editável) | Banco | Fora do escopo documental; exige testes de aplicação |
| L22 | Dicionário físico das 34 tabelas produzido e conferido contra o SQL ([DICIONARIO_DE_DADOS_V1.md](DICIONARIO_DE_DADOS_V1.md), Rodada 4J), com as divergências do dicionário preliminar registradas. Falta decidir se o dicionário preliminar será atualizado ou aposentado e se a análise do PR #126 (Draft) será aceita. **Resolvida na Rodada 4P:** D-14 (dicionário preliminar histórico; PR #126 como fonte analítica). | [Seção 16.5](#165-limitações-e-pendências) | Banco | Decisão sobre o dicionário preliminar e o PR #126 registrada |
| L23 | Revalidação independente das cardinalidades e leitura dos diagramas em projetor não foram localizadas nas fontes consultadas, nem comprovação de homologação acadêmica do modelo de dados. Rodada 4N: as 79 FKs foram revalidadas pelos agentes, sem divergência ([seção 5](REVISAO_TECNICA_UML_E_BANCO_M3.md#5-revalidação-das-79-chaves-estrangeiras-l23)); a leitura em projetor e a homologação continuam pendentes. **Resolvida na Rodada 4P:** revisão das 79 FKs registrada e auditada; leitura em projetor na L29. Rodada 4P.2: versão física candidata V1.1 (MIG-01) validada em MySQL descartável (seção 16.6); a revisão das 79 FKs vale para a V1. Rodada 4P.3: modelo Workbench V1.1 e seis vistas sincronizados com o SQL V1.1 (0 diferenças; 81/81 cardinalidades), MIG-01 revalidada em 8.0.46 e 8.4.11 (seção 16.6). | [Seção 16.5](#165-limitações-e-pendências) | Banco | Revisão independente ou parecer docente |
| L24 | Vínculos consolidados em [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md): US → caso de uso ou nota sistêmica (36/36), US → classe por grupo (36/36), classe → tabela documentada na especificação CL-0x, US → tabela analítica (PR #126) e tela → componente (17/17). Faltam aprovação, vínculo caso → classe item a item e decisão sobre 4 tabelas sem classe. Rodada 4O: tela → atributo acrescentado ([matriz técnica, seção 9](MATRIZ_RASTREABILIDADE_TECNICA.md#9-tela--atributo-rodada-4o)); decisão D-15. **Resolvida na Rodada 4P:** estrutura aprovada pelo usuário (D-15), sem homologação de cada vínculo. | [Seção 22.9](#229-cobertura-e-lacunas-ponta-a-ponta); [seção 22.10](#2210-matriz-técnica-consolidada-rodada-4j) | Documentação, UML, Banco | Matriz aprovada pela equipe, com decisão sobre o PR #126 |

### 24.6 Processos e métricas

| ID | Pendência | Fonte | Impacto na M3 | Condição de resolução |
|---|---|---|---|---|
| L25 | **Coleta de evidências concluída** (M3-GITLAB-01, 28/11/2026): 24 issues criadas pela conta de Kauã (decisão operacional do Manual V2), 19 assignees definidos pelos próprios integrantes, cada um movimentando só as suas tarefas, 0 comentários e 0 fechamentos nativos. **Regularização acadêmica pendente:** comentários com links, pareceres dos revisores, checklists, atribuição das #274–#278 e esclarecimento do professor sobre a criação concentrada (RFP §7). **Rodada 4M:** no semestre, a autoria está distribuída na M1 e concentrada numa só conta na M2 e na M3, com movimentação distribuída; não há comentários de usuário em nenhuma das 190 issues (seção 10.6). | [Capítulo 10](#10-metodologia-kanban); [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md) | Processos | Tarefas regularizadas e validadas; criação concentrada esclarecida |
| L26 | **Métricas do semestre (coleta de 29/11/2026, seções 23.6–23.10):** 190 issues, 186 com label `Closed`, 0 fechadas nativamente; 1 fechamento nativo revertido (#34); Throughput por fechamentos definitivos = 0 (convenção operacional da equipe); indicadores auxiliares com denominadores (Lead Time 186; Cycle Time 138 de 186); WIP máximo 5, médio 0,90, atual 1. **Aguardam fechamento definitivo:** Lead Time e Cycle Time oficiais. Nenhum valor foi inventado. | [Capítulo 23](#23-processos-e-métricas) | Processos | Métricas oficiais recalculadas após fechamentos nativos definitivos |

### 24.7 Entregáveis finais

| ID | Pendência | Fonte | Impacto na M3 | Condição de resolução |
|---|---|---|---|---|
| L27 | Nenhum capítulo está sem redação. Os capítulos 6–10, 15–20, 22, 23 e 25 estão parcialmente documentados, e cada um tem suas pendências de origem. | [README](README.md#índice-e-situação-das-seções) | Documentação, UML, Banco, Processos | Pendências de origem encerradas |
| L28 | As matrizes de rastreabilidade (capítulo 22) são parciais. **Resolvida na Rodada 4P:** junto com a L24. | [Capítulo 22](#22-matrizes-de-rastreabilidade) | Documentação | Ver L24 |
| L29 | **Apresentação final da M3 (Rodada 4M):** a apresentação consolidada foi construída no Figma ([`Zd6KzeEU816Hubpjvr9nX3`, página `13:2`](https://www.figma.com/design/Zd6KzeEU816Hubpjvr9nX3/?node-id=13-2); reserva [`13:3`](https://www.figma.com/design/Zd6KzeEU816Hubpjvr9nX3/?node-id=13-3)): 23 slides principais e 15 de reserva, na identidade visual da M2 e da M3, com duração planejada de 14:10 e Henrique Bonatto como apresentador único. Há roteiro integral sincronizado com as notas ([roteiro](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md)), métricas do semestre (seções 23.6–23.10), demonstração do protótipo preparada com plano B oral e auditorias visuais e técnicas realizadas ([slides e notas](https://github.com/webkauadev/rede-de-apoio/blob/0a1c33fff36738f160bf88b66aa1d09b56290d2d/acervo/01-apresentacoes/m3-final-consolidada/TEXTOS_E_NOTAS.md)). Há também uma ferramenta privada de ensaio em HTML, aprovada pelo ChatGPT para uso em computador e não publicada, porque contém fotos da equipe. **Limitações:** duração não comprovada por ensaio; navegação do protótipo conferida só estruturalmente; sem teste em projetor; aprendizados reais da equipe ausentes (slide 22); responsividade limitada da ferramenta em celulares; apresentação não homologada. O [roteiro](APRESENTACAO_FINAL_M3_ROTEIRO.md) de 12 slides e o [HTML](APRESENTACAO_FINAL_M3.html) desta pasta são **versões históricas**. A exigência é a modelagem do banco de dados em 10 a 15 minutos, com descrição do produto, equipe, métricas, dificuldades e aprendizagem (R67 §8 e §8.3). Rodada 4P.4: apresentação atualizada (24 slides, 14:20 planejados), roteiro e HTML de ensaio regenerados; ensaio cronometrado e teste em projetor continuam pendentes. | [README](README.md#itens-fora-do-projetomd-pendentes) | Apresentação | Ensaio cronometrado dentro de 10–15 min, teste em projetor, aprendizados reais incorporados e aprovação da equipe registrados |
| L30 | **Autoavaliação:** a exigência é uma autoavaliação/avaliação 360° **coletiva** por milestone, refletindo aprendizagem, dificuldades e participação de cada membro (R67 §9). Não foi localizada nas fontes consultadas. Nenhum texto foi redigido em nome da equipe. | [README](README.md#itens-fora-do-projetomd-pendentes) | Autoavaliação | Avaliação 360° coletiva preenchida pela equipe e vinculada |
| L31 | **Avaliação da cliente:** ver L08. | [README](README.md#situação-acadêmica) | Cliente | Ver L08 |
| L32 | **Materiais editáveis e imagens:** `img/` e `arquivos/` criados na Rodada 4K, com 66 arquivos (cópias íntegras e exportações atuais) e `SHA256SUMS`; ver [MANIFESTO_ENTREGA_ACADEMICA.md](MANIFESTO_ENTREGA_ACADEMICA.md). Falta decidir o formato editável de entrega (D6): hoje, Figma (link) para protótipo e UML, e `.mwb` e SQL para o banco. **Resolvida na Rodada 4P:** formato decidido (D-16); confirmação docente em P-05. | [README](README.md#itens-fora-do-projetomd-pendentes); [seção 17.1](#171-como-ler-as-evidências-uml-capítulos-1720) | UML, Apresentação | Decisão sobre o formato registrada |
| L33 | **Licença:** indefinida. Não há `LICENSE`, e a licença MIT do modelo DoaÍ **não** se aplica a este projeto (D10). | [README](README.md#itens-fora-do-projetomd-pendentes) | Documentação | Decisão da equipe registrada |
| L34 | **Issue #135** (vulnerabilidades na CI do aplicativo) está aberta. É limitação fora do escopo documental. | Issue #135 no GitHub | — | Fora do escopo desta entrega |
| L35 | **Identificação da equipe:** nomes de exibição no GitLab institucional (David Balbino, Ruan Nogueira, Henrique Bonatto e Kauã Fernandes) registrados a partir dos dados de membros do projeto (coleta de 28/11/2026). Não foi confirmado que sejam os nomes completos; matrícula e contato não foram buscados nem inventados. | [README](README.md#equipe) | Documentação | Nomes completos confirmados pelos próprios integrantes |

### 24.8 Síntese

| Grupo | IDs rastreados | Abertos | Resolvidos com evidência |
|---|---:|---:|---:|
| Fontes acadêmicas | 5 | 4 | 1 (L01) |
| Cliente e stakeholders | 3 | 3 | 0 |
| Requisitos e casos de uso | 7 | 2 | 5 (L09, L10, L12, L13, L14) |
| Protótipo e UML | 5 | 1 | 4 (L16, L18, L19, L20) |
| Banco de dados | 4 | 1 | 3 (L22, L23, L24) |
| Processos e métricas | 2 | 2 | 0 |
| Entregáveis finais | 9 | 7 | 2 (L28, L32) |
| **Total** | **35** | **20** | **15** |

Os IDs são estáveis: L01, L14, L16 e L18, mais L09, L10, L12, L19, L20, L22, L23, L24, L28 e L32 (Rodada 4P) e L13 (Rodada 4P.1, com antes, depois e evidência em [PENDENCIAS_PARA_EQUIPE.md, seção H.3](PENDENCIAS_PARA_EQUIPE.md#h3-resultado-da-rodada-4p-29112026)), estão registradas com a situação "resolvida com evidência". A classificação operacional de cada pendência (categorias A–G), com próxima ação, dependências e prioridade, está em [PENDENCIAS_PARA_EQUIPE.md, seção F](PENDENCIAS_PARA_EQUIPE.md#f-classificação-operacional-rodada-4m) (Rodada 4M). L21 e L34 estão abertas como acompanhamento, fora do escopo documental. O controle de cada pendência está em [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md). As decisões D1–D10 do planejamento estão no [PR #139](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/DECISOES_E_BLOQUEIOS.md), ainda não mesclado.

## 25. Referências

**Situação: parcialmente documentado.** São listadas **somente** as fontes efetivamente usadas nesta documentação, sem duplicatas. A lista foi gerada a partir dos links dos documentos da entrega (`projeto.md`, `README.md`, `caracteristicas_requisitos.md`), e cada caminho foi conferido no repositório. Os títulos são os do próprio arquivo (primeiro cabeçalho ou nome do arquivo); não se acrescentaram autores, datas, versões nem páginas que as fontes não registram.

Os caminhos referem-se ao repositório [webkauadev/rede-de-apoio](https://github.com/webkauadev/rede-de-apoio), na `main` @ `51bb001`, base desta documentação. A formatação **não** declara conformidade com norma bibliográfica específica.

### 25.1 Governança

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R01 | AGENTS.md — Contrato de execução para agentes | [`AGENTS.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/AGENTS.md) | Contrato operacional do repositório | cap. 4, cap. 5, cap. 8, cap. 16 |
| R02 | CLAUDE.md — Rede de Apoio | [`CLAUDE.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/CLAUDE.md) | Contrato operacional do repositório | cap. 5 |
| R03 | Rede de Apoio — Context Pack | [`README.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/README.md) | README do repositório | cap. 5 |
| R04 | Rede de Apoio — Contexto do Projeto | [`docs/00_PROJECT_CONTEXT.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/00_PROJECT_CONTEXT.md) | Contexto do projeto | cap. 1, cap. 2 |

### 25.2 Requisitos

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R05 | ACCEPTANCE_CRITERIA.yaml | [`docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml) | Canônico: registro da aprovação P01/#73 | cap. 13, cap. 21, caracteristicas_requisitos.md |
| R06 | ACCEPTANCE_CRITERIA_DRAFT.yaml | [`docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA_DRAFT.yaml`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA_DRAFT.yaml) | Snapshot histórico do conjunto aprovado em P01/#73 | cap. 13, caracteristicas_requisitos.md |
| R07 | REQUIREMENTS_INDEX.yaml | [`docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml) | Canônico | cap. 11, cap. 12, cap. 21, cap. 22, caracteristicas_requisitos.md |
| R08 | RNF02 — Imutabilidade e correção versionada | [`docs/01_REQUIREMENTS/RNF02_IMUTABILIDADE_E_CORRECAO.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/RNF02_IMUTABILIDADE_E_CORRECAO.md) | Canônico | cap. 12 |
| R09 | USER_STORIES_INDEX.yaml | [`docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml) | Canônico | cap. 13, cap. 21, cap. 22, caracteristicas_requisitos.md |

### 25.3 Regras de negócio e permissões

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R10 | Business Rules — Rede de Apoio | [`docs/02_BUSINESS_RULES/BUSINESS_RULES.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/BUSINESS_RULES.md) | Canônico (inclui adendo de ratificação V1) | cap. 4, cap. 8, cap. 21, caracteristicas_requisitos.md |
| R11 | Acesso da Pessoa Idosa — Modo Somente Leitura | [`docs/02_BUSINESS_RULES/ELDERLY_READ_ONLY_ACCESS.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/ELDERLY_READ_ONLY_ACCESS.md) | Canônico (inclui adendo de ratificação V1) | cap. 21 |
| R12 | Notification Rules | [`docs/02_BUSINESS_RULES/NOTIFICATIONS_RULES.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/NOTIFICATIONS_RULES.md) | Canônico (inclui adendo de ratificação V1) | cap. 21, caracteristicas_requisitos.md |
| R13 | Matriz de Permissões | [`docs/02_BUSINESS_RULES/PERMISSIONS_MATRIX.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/PERMISSIONS_MATRIX.md) | Canônico (inclui adendo de ratificação V1) | cap. 21 |
| R14 | Users and Roles | [`docs/02_BUSINESS_RULES/USERS_AND_ROLES.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/USERS_AND_ROLES.md) | Canônico (inclui adendo de ratificação V1) | cap. 6, cap. 21 |

### 25.4 Arquitetura de informação e protótipo

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R15 | Catálogo de Telas T01–T17 — Estado Atual | [`docs/03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md) | Canônico | cap. 14, cap. 15 |
| R16 | Estados por Tela | [`docs/03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md) | Canônico; tabela de aplicação desatualizada (seção 15.6) | cap. 15 |
| R17 | Site Map Consolidado | [`docs/03_INFORMATION_ARCHITECTURE/SITEMAP.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/SITEMAP.md) | Canônico | cap. 14, cap. 15 |
| R18 | Matriz de Rastreabilidade | [`docs/03_INFORMATION_ARCHITECTURE/TRACEABILITY_MATRIX.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/03_INFORMATION_ARCHITECTURE/TRACEABILITY_MATRIX.md) | Canônico | cap. 22 |
| R19 | PROTOTYPE_INTEGRITY.yaml | [`docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml) | Registry do protótipo (verificação de 2026-09-14) | cap. 14, cap. 15 |
| R20 | SCREEN_REGISTRY.yaml | [`docs/07_AI_CONTEXT/SCREEN_REGISTRY.yaml`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/07_AI_CONTEXT/SCREEN_REGISTRY.yaml) | Registry canônico de telas | cap. 5 |
| R21 | Capturas canônicas do Figma no GitHub — base de implementação | [`docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/README.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/README.md) | Snapshot histórico de 2026-10-09 | cap. 14 |
| R22 | SCREENSHOTS_INDEX.json | [`docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/SCREENSHOTS_INDEX.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/FIGMA_SNAPSHOT/SCREENSHOTS_INDEX.json) | Snapshot histórico de 2026-10-09 | cap. 14 |

### 25.5 Decisões V1

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R23 | Ratificação V1 de arquitetura, SQL e autonomia do Codex | [`docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) | Ratificação interna do solicitante (2026-10-09); não é homologação acadêmica | cap. 21, caracteristicas_requisitos.md |

### 25.6 UML e modelagem

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R24 | Execução dos achados AUD-M2 — Milestone 2 | [`docs/uml/auditoria-final/STATUS-CORRECOES-M2.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md) | Registro histórico da auditoria da M2 (2026-10-16) | cap. 17, cap. 18, cap. 19, cap. 20 |
| R25 | MANIFESTO.json | [`docs/uml/auditoria-final/evidencias/MANIFESTO.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/MANIFESTO.json) | Registro histórico da auditoria da M2 (2026-10-16) | cap. 16, cap. 17 |
| R26 | Evidências de auditoria | [`docs/uml/auditoria-final/evidencias/README.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/evidencias/README.md) | Registro histórico da auditoria da M2 (2026-10-16) | cap. 17 |
| R27 | UC-01 — Casos de Uso: Pessoas, Identidade e Rede | [`docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md) | Contratos de domínio, "PRONTA PARA VALIDAÇÃO" (não homologados) | cap. 21 |
| R28 | UC-02 — Casos de Uso: Organização dos Cuidados | [`docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md) | Contratos de domínio, "PRONTA PARA VALIDAÇÃO" (não homologados) | cap. 21 |
| R29 | UC-03 — Casos de Uso: Registros, Acompanhamento e Governança | [`docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/UC-03.md) | Contratos de domínio, "PRONTA PARA VALIDAÇÃO" (não homologados) | cap. 21 |
| R30 | Índice de montagem da apresentação — Milestone 2 | [`docs/uml/implementacao-figma/INDICE-APRESENTACAO-MILESTONE-2.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/implementacao-figma/INDICE-APRESENTACAO-MILESTONE-2.md) | Registro histórico da M2 | cap. 17 |
| R31 | Matriz inicial de rastreabilidade UML | [`docs/uml/matriz-rastreabilidade.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/matriz-rastreabilidade.md) | CANDIDATO: proposta de cobertura a validar | cap. 22 |
| R32 | AT-G — Atividades gerais do cuidado colaborativo | [`docs/uml/modelagem-geral/AT-G.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/AT-G.md) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 17 |
| R33 | CL-G — Núcleo conceitual integrado de classes | [`docs/uml/modelagem-geral/CL-G.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/CL-G.md) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 19, cap. 22 |
| R34 | DB-G — Recorte seletivo de persistência | [`docs/uml/modelagem-geral/DB-G.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/DB-G.md) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 16, cap. 22 |
| R35 | EER-G — Modelo nativo integral | [`docs/uml/modelagem-geral/EER-G.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/EER-G.md) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 16 |
| R36 | Termo de homologação documental — Modelagem Geral Integrada | [`docs/uml/modelagem-geral/HOMOLOGACAO-DOCUMENTAL-2026-10-27.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/HOMOLOGACAO-DOCUMENTAL-2026-10-27.md) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 17 |
| R37 | MANIFESTO-FIGMA.json | [`docs/uml/modelagem-geral/MANIFESTO-FIGMA.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/MANIFESTO-FIGMA.json) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 17 |
| R38 | Matriz de rastreabilidade verificável — diagramas gerais | [`docs/uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 21, cap. 22 |
| R39 | SQ-G — Sequência integrada do registro do cuidado | [`docs/uml/modelagem-geral/SQ-G.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/SQ-G.md) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 18 |
| R40 | UC-G — Visão sistêmica de casos de uso essenciais | [`docs/uml/modelagem-geral/UC-G.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/modelagem-geral/UC-G.md) | Aceite documental do solicitante com ressalvas (2026-10-27); não é homologação acadêmica | cap. 20, cap. 21 |

### 25.7 Banco de dados

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R41 | 03 — Dicionário preliminar de dados | [`docs/09_BANCO_DE_DADOS/03_DICIONARIO_DE_DADOS.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/09_BANCO_DE_DADOS/03_DICIONARIO_DE_DADOS.md) | Proposta; não é a DDL | cap. 16 |
| R42 | 01_schema_completo_v1.sql | [`entrega/sql-eer/01_schema_completo_v1.sql`](arquivos/sql/01_schema_completo_v1.sql) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16, cap. 22 |
| R43 | 02_manifest_estrutura.json | [`entrega/sql-eer/02_manifest_estrutura.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/02_manifest_estrutura.json) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16, cap. 22 |
| R44 | Entrega SQL + EER — Issue #124 / PR #125 | [`entrega/sql-eer/RELATORIO_FINAL.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_FINAL.md) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 8, cap. 16 |
| R45 | AUD-M2-003 — abertura e reexportação nativas (2026-10-16) | [`entrega/sql-eer/RELATORIO_WORKBENCH_NATIVO.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_WORKBENCH_NATIVO.md) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16 |
| R46 | estrutura_fisica.json | [`entrega/sql-eer/estrutura_fisica.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/estrutura_fisica.json) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16 |
| R47 | evidencias_integridade.json | [`entrega/sql-eer/evidencias_integridade.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/evidencias_integridade.json) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16 |
| R48 | rede_de_apoio_v1.mwb | [`entrega/sql-eer/rede_de_apoio_v1.mwb`](arquivos/workbench/rede_de_apoio_v1.mwb) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16 |
| R49 | testes_estruturais.json | [`entrega/sql-eer/testes_estruturais.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/testes_estruturais.json) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16 |
| R50 | validacao_sql_real.json | [`entrega/sql-eer/validacao_sql_real.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/validacao_sql_real.json) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16 |
| R51 | workbench_vistas.json | [`entrega/sql-eer/workbench_vistas.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/workbench_vistas.json) | Artefatos SQL/EER V1 (evidências de 2026-10-13 e 2026-10-16); não executados em produção | cap. 16 |

### 25.8 Processo e milestones

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R52 | Métricas da Milestone — Snapshot com Fonte | [`docs/08_MILESTONE/METRICS_SNAPSHOT.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/08_MILESTONE/METRICS_SNAPSHOT.md) | Snapshot histórico (2026-09) | cap. 23 |

### 25.9 Fontes acadêmicas

| Ref. | Título (do próprio arquivo) | Caminho | Natureza / situação | Usado em |
|---|---|---|---|---|
| R53 | Diretrizes do professor — Unidade 4 UML | [`docs/uml/diretrizes-professor.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/diretrizes-professor.md) | Resumo das aulas de UML; PDF original não versionado | cap. 24 |

### 25.10 Fontes externas ao repositório e itens não versionados

| Ref. | Fonte | Localização | Natureza / situação |
|---|---|---|---|
| R54 | Repositório GitHub canônico | [github.com/webkauadev/rede-de-apoio](https://github.com/webkauadev/rede-de-apoio) | Fonte canônica de requisitos e artefatos técnicos |
| R55 | Arquivo Figma do projeto, página `Fluxo Final` (`5926:1014`) | [Figma `tcyj2fkTXei2CJbqaRxqCp`](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/?node-id=5926-1014) | Fonte visual; **não acessada** nesta documentação, que usa o snapshot de 2026-10-09 (capítulo 14) |
| R56 | Planejamento da M3 (PR #139) | [ARQUITETURA_DA_DOCUMENTACAO_FINAL.md](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/ARQUITETURA_DA_DOCUMENTACAO_FINAL.md) e [DECISOES_E_BLOQUEIOS.md](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/DECISOES_E_BLOQUEIOS.md), revisão `2936b8b` | **PR não mesclado** (Draft) |
| R57 | PRs citados como pendentes | [#126](https://github.com/webkauadev/rede-de-apoio/pull/126), [#127](https://github.com/webkauadev/rede-de-apoio/pull/127), [#137](https://github.com/webkauadev/rede-de-apoio/pull/137) | **Não mesclados**; não usados como evidência canônica |
| R58 | Issue de segurança da CI | [#135](https://github.com/webkauadev/rede-de-apoio/issues/135) | Aberta; fora do escopo documental |
| R59 | GitLab institucional | `fabrica-de-software-i-2026/projeto6` (id 492) | Evidência de processo; **consultado** em 28/11/2026, somente leitura (missões M3-GITLAB-01 e M3-GITLAB-02), nos capítulos 10 e 23 e em [RASTREABILIDADE_GITLAB_M3.md](RASTREABILIDADE_GITLAB_M3.md) |
| R60 | RFP da cliente | Ver R69 | Localizada na cópia arquivada do AVA (R69); não versionada neste repositório (L06) |
| R61 | Aula de UML (PDF e transcrição) | `diagramas/Aula_UML_60_Slides_Integral.pdf`; `Aula_UML_Transcricao.md` | Citados em `diretrizes-professor.md`; **não versionados** e não consultados diretamente |
| R62 | Modelo de documentação acadêmica (DoaÍ) | Fornecido pela equipe; não versionado | Usado **apenas como estrutura**; seus dados e sua licença MIT **não** se aplicam a este projeto |
| R63 | AVA da disciplina | Ver R67 e R68 | Exigências e datas conferidas na cópia arquivada (R67, R68); o ambiente oficial do AVA não foi acessado |

### 25.11 Sistemas similares (páginas oficiais consultadas em 2026-11-28)

| Ref. | Fonte | Localização | Natureza / situação |
|---|---|---|---|
| R64 | Lotsa Helping Hands — How It Works | [caregiver.lotsahelpinghands.com/how/](https://caregiver.lotsahelpinghands.com/how/) | Página oficial; lida e usada no capítulo 7 |
| R65 | Caring Village — Caregiver App for Families | [caringvillage.com/app/](https://caringvillage.com/app/) | Página oficial; lida e usada no capítulo 7 |
| R66 | CaringBridge — Free Online Tool for Sharing Health Updates | [support.caringbridge.org](https://support.caringbridge.org/) | Página oficial; fonte alternativa localizada e conferida pelo ChatGPT, lida e usada no capítulo 7 |

### 25.12 Fontes acadêmicas do AVA (cópia arquivada consultada em 2026-11-28)

| Ref. | Fonte | Localização | Natureza / situação |
|---|---|---|---|
| R67 | Diretrizes GERAIS de Trabalho em Equipe – Fábrica de Software | [`VitorBlan/AVA_offine` @ `de34036`, arquivo 150](https://github.com/VitorBlan/AVA_offine/blob/de340366f21ee1c3b7701f20b4fb71bd5012db01/FabricaDeSoftwareI_offline/arquivos/150_Diretrizes%20GERAIS%20de%20Trabalho%20em%20Equipe%20_%20Fa_brica%20de%20Software.html) | Cópia arquivada do AVA fornecida pela equipe; critérios, pontuação, apresentação, 360° e GitLab ([FONTES_ACADEMICAS_AVA_M3.md](FONTES_ACADEMICAS_AVA_M3.md)) |
| R68 | Cronograma de Atividades — Fábrica de Software I · 2026/2 | [`VitorBlan/AVA_offine` @ `de34036`, arquivo 151](https://github.com/VitorBlan/AVA_offine/blob/de340366f21ee1c3b7701f20b4fb71bd5012db01/FabricaDeSoftwareI_offline/arquivos/151_Cronograma%20de%20Atividades%20_%20Fa_brica%20de%20Software%20I%20_2026-2_.html) | Cópia arquivada; calendário declarado não definitivo pela própria fonte |
| R69 | RFP — Rede de Apoio a Cuidadores de Idosos · Fábrica de Software I | [`VitorBlan/AVA_offine` @ `de34036`, arquivo 155](https://github.com/VitorBlan/AVA_offine/blob/de340366f21ee1c3b7701f20b4fb71bd5012db01/FabricaDeSoftwareI_offline/arquivos/155_6%20RFP%20_%20Rede%20de%20Apoio%20a%20Cuidadores%20de%20Idosos.html) | Cópia arquivada; ponto de partida da elicitação, não define regras de negócio |
| R70 | Oficina de Kanban no GitLab (Fábrica de Software I) — guia e slides | [`VitorBlan/AVA_offine` @ `de34036`, arquivo `194451_oficina-01-kanban-gitlab.zip`](https://github.com/VitorBlan/AVA_offine/blob/de340366f21ee1c3b7701f20b4fb71bd5012db01/FabricaDeSoftwareI_offline/arquivos/194451_oficina-01-kanban-gitlab.zip) (blob `87dfd08`) | Cópia arquivada de material da disciplina; definições operacionais de Cycle Time, Lead Time, Throughput e WIP usadas no capítulo 23 |
| R71 | PR #126 — Auditoria V1: regras de negócio × modelo MySQL (`AUDITORIA_REGRAS_NEGOCIO.md`, `MATRIZ_RF_RNF_US_TABELAS.md`, `MATRIZ_RASTREABILIDADE.json`) | [PR #126 @ `2808cf9`](https://github.com/webkauadev/rede-de-apoio/tree/2808cf9ca9ab6142bd8ca70724c110eff02ff6d9/docs/09_BANCO_DE_DADOS/AUDITORIA_REGRAS_V1) | Draft, não mesclado; análise conferida e reaproveitada na Rodada 4J, não canônica |
| R72 | Especificação UML para Figma — matriz de elementos, mapeamento EER e CL-01/02/03 | [`docs/uml/especificacao-para-figma/`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/README.md) | Versionada; "pronta para validação"; usada na matriz técnica |
| R73 | Mapa de componentes | [`COMPONENT_MAP.yaml`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/04_DESIGN_SYSTEM/COMPONENT_MAP.yaml) | Versionado; mapeamento semântico tela → componente |

**Fonte tentada e não usada:** a página indicada inicialmente do CaringBridge (`caringbridge.org/resources/ways-to-support-someone-during-health-journey`) foi acessada em 2026-11-28, mas não forneceu texto legível e foi substituída pela fonte oficial R66.

**Referências não listadas:** normas e padrões apenas mencionados pelo modelo ou pelos registries (por exemplo, IEEE 830-1998 e Material Design 3) **não** foram consultados diretamente nesta documentação e, por isso, não aparecem como fontes utilizadas.

**Pendente para concluir o capítulo:** confirmar o material de aula (L05) e definir o padrão bibliográfico a adotar. As fontes do AVA, a RFP e a oficina de Kanban foram incorporadas como cópias arquivadas (R67–R70).

> 🚧 **EM CONSTRUÇÃO — PENDÊNCIA L05**
>
> **Insumo necessário:** PDF e transcrição da aula de UML e definição do padrão bibliográfico.
>
> **Providência:** fornecer o material e decidir o padrão.
>
> **Critério de conclusão:** referências confirmadas e localizáveis.
>
> **Controle:** [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md#b-registro-l01l35).
