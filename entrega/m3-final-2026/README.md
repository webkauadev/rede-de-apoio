# Rede de Apoio a Cuidadores de Idosos — Documentação Final (M3)

> **Material em elaboração.** Este diretório reúne a documentação acadêmica da Milestone 3. Ele **não** foi homologado pelo professor nem avaliado pela cliente. Nenhuma seção deve ser lida como aprovada sem a evidência indicada nela.

## Identificação

| Item | Valor |
|---|---|
| Projeto | Rede de Apoio a Cuidadores de Idosos |
| Disciplina | Fábrica de Software I — IFRO |
| Entrega | Milestone 3 (Final), 2026 |
| Repositório canônico | [webkauadev/rede-de-apoio](https://github.com/webkauadev/rede-de-apoio) |
| Processo acadêmico (Kanban) | GitLab institucional `fabrica-de-software-i-2026/projeto6` |
| Cliente | Giulia — identificada na RFP anteriormente fornecida pela equipe; essa fonte ainda não está versionada neste repositório |
| Base documental desta versão | `main` @ `51bb001d925aa1962a56772caf6618a6a05d48f1` |
| Data desta versão | 2026-11-28 |

## Equipe

| Integrante |
|---|
| David |
| Ruan |
| Henrique |
| Kauã Fernandes |

Os registros históricos do repositório (registries, issues e validador) grafam "Rhuan". A grafia correta, confirmada pela equipe, é **Ruan**, e é a usada nesta documentação.

## Objetivo da entrega M3

Consolidar em um documento acadêmico único a análise, os requisitos, a prototipagem, a modelagem UML, a modelagem do banco de dados e o processo do projeto. Isso atende aos critérios de avaliação da M3 informados pela equipe, que ainda precisam ser confirmados no AVA:

| Critério | Pontos |
|---|---:|
| Documentação do Projeto | 40 |
| Diagramas UML | 20 |
| Modelagem do Banco de Dados | 10 |
| Processos | 5 |
| Apresentação | 15 |
| Autoavaliação | 5 |
| Avaliação do Cliente | 5 |
| **Total** | **100** |

A Fábrica de Software I prioriza análise, documentação, requisitos, modelagem e processo. A implementação do aplicativo não faz parte desta entrega.

## Relação com as fontes canônicas

- **Este documento não é fonte de requisitos.** RF, RNF, User Stories, critérios de aceite e regras de negócio continuam canônicos em `docs/` na `main`. O `projeto.md` os apresenta e referencia, sem criá-los, alterá-los, reclassificá-los ou renumerá-los.
- Em caso de divergência entre este documento e a fonte canônica, **prevalece a fonte canônica**, e a divergência deve ser registrada como pendência.
- O **GitHub** é a fonte dos requisitos e dos artefatos técnicos (UML documental, SQL, Workbench).
- O **Figma** (`tcyj2fkTXei2CJbqaRxqCp`) é a fonte do protótipo visual e das pranchas UML.
- O **GitLab institucional** é obrigatório para comprovar academicamente o processo Kanban. Os dados dele ainda estão **pendentes de auditoria**.
- O planejamento desta documentação está no PR #139 ([arquitetura](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/ARQUITETURA_DA_DOCUMENTACAO_FINAL.md) e [decisões e bloqueios](https://github.com/webkauadev/rede-de-apoio/blob/2936b8b347e3aa99403e2e6181840d9692e4eed1/docs/08_MILESTONE/M3_2026/DECISOES_E_BLOQUEIOS.md), revisão `2936b8b`). Esse PR **ainda não está mesclado** à `main`.

## Índice e situação das seções

Legenda:

- **Documentada:** redigida a partir de fontes versionadas.
- **Parcialmente documentada:** há texto sustentado por fontes, mas falta parte do conteúdo previsto.
- **Pendente:** apenas a pendência e as fontes previstas estão identificadas.

"Documentada" não significa aprovada.

| # | Capítulo | Situação |
|---|---|---|
| 1 | [Resumo do projeto](projeto.md#1-resumo-do-projeto) | Documentada |
| 2 | [Introdução](projeto.md#2-introdução) | Documentada |
| 3 | [Propósito do documento](projeto.md#3-propósito-do-documento) | Documentada |
| 4 | [Concepção do sistema](projeto.md#4-concepção-do-sistema) | Documentada |
| 5 | [Descrição geral](projeto.md#5-descrição-geral) | Documentada |
| 6 | [Usuários, papéis e stakeholders](projeto.md#6-usuários-papéis-e-stakeholders) | Parcialmente documentada (faltam os stakeholders) |
| 7 | [Abrangência e sistemas similares](projeto.md#7-abrangência-e-sistemas-similares) | Pendente |
| 8 | [Suposições e dependências](projeto.md#8-suposições-e-dependências) | Parcialmente documentada (faltam as suposições de negócio) |
| 9 | [Estudo de viabilidade](projeto.md#9-estudo-de-viabilidade) | Pendente |
| 10 | [Metodologia Kanban](projeto.md#10-metodologia-kanban) | Pendente (auditoria do GitLab) |
| 11 | [Requisitos funcionais](projeto.md#11-requisitos-funcionais) | Documentada (transcrição integral; análise de qualidade em [caracteristicas_requisitos.md](caracteristicas_requisitos.md)) |
| 12 | [Requisitos não funcionais](projeto.md#12-requisitos-não-funcionais) | Documentada (transcrição integral; análise de qualidade em [caracteristicas_requisitos.md](caracteristicas_requisitos.md)) |
| 13 | [User Stories](projeto.md#13-user-stories) | Documentada (transcrição integral de 36 US e 125 critérios aprovados; análise de qualidade em [caracteristicas_requisitos.md](caracteristicas_requisitos.md)) |
| 14 | [Prototipagem](projeto.md#14-prototipagem) | Documentada (base: snapshot de 2026-10-09 com 17 telas e 9 estados; Figma atual não verificado) |
| 15 | [Fluxos do protótipo](projeto.md#15-fluxos-do-protótipo) | Parcialmente documentada (wiring documentado em parte das telas; transições completas pendentes de validação no Figma atual) |
| 16 | [Modelo lógico e físico do banco de dados](projeto.md#16-modelo-lógico-e-físico-do-banco-de-dados) | Parcialmente documentada (modelo físico, EER editável com 6 diagramas, DB-G/EER-G e índice DB/EER da M2 documentados; validação acadêmica, dicionário e vínculo RN/RF/US ↔ tabelas pendentes) |
| 17 | [Diagramas de atividades](projeto.md#17-diagramas-de-atividades) | Parcialmente documentada (AT-G documentado; sem PNG versionado; validação acadêmica e decisão sobre máquina de estados pendentes) |
| 18 | [Diagramas de sequência](projeto.md#18-diagramas-de-sequência) | Parcialmente documentada (SQ-01/02/03 com capturas históricas de 16/10/2026; SQ-G sem PNG; validação pendente) |
| 19 | [Diagramas de classes](projeto.md#19-diagramas-de-classes) | Parcialmente documentada (CL-01/02/03 com capturas históricas de 16/10/2026; CL-G sem PNG; validação pendente) |
| 20 | [Diagramas de casos de uso](projeto.md#20-diagramas-de-casos-de-uso) | Parcialmente documentada (UC-01/02/03 com capturas históricas de 16/10/2026; UC-G sem PNG; validação pendente) |
| 21 | [Especificação dos casos de uso](projeto.md#21-especificação-dos-casos-de-uso) | Documentada (inventário e matriz preliminar; **32 de 32 casos formalmente especificados**: domínio A 11, B 9, C 12; lacunas da seção 21.5 e pendências por caso em aberto) |
| 22 | [Matrizes de rastreabilidade](projeto.md#22-matrizes-de-rastreabilidade) | Parcialmente documentada (requisito ↔ US ↔ tela/estado ↔ caso/nota; classes CL-G e banco documentados em 22.7–22.9; vínculos diretos classe ↔ US/tabela, componentes e homologação pendentes) |
| 23 | [Processos e métricas](projeto.md#23-processos-e-métricas) | Pendente (auditoria do GitLab) |
| 24 | [Limitações e pendências](projeto.md#24-limitações-e-pendências) | Documentada (inventário de 34 pendências L01–L34 com fonte, impacto e condição de resolução; nenhuma resolvida) |
| 25 | [Referências](projeto.md#25-referências) | Parcialmente documentada (63 referências: 53 do repositório, conferidas, e 10 externas ou não versionadas; fontes acadêmicas do AVA, RFP e material de aula pendentes) |

Resumo: **11** documentadas, **10** parcialmente documentadas e **4** pendentes. Os capítulos 11–13 foram transcritos dos YAML canônicos na Rodada 3A e verificados automaticamente contra a fonte. Os capítulos 14–15 foram redigidos na Rodada 4A a partir do snapshot e da documentação versionada. Os capítulos 17–20 foram redigidos na Rodada 4B a partir dos manifestos e das especificações UML; nenhum diagrama foi criado ou redesenhado. O capítulo 16 foi completado na Rodada 4C a partir dos artefatos SQL/EER versionados, sem alterar SQL nem `.mwb`. O capítulo 21 recebeu, na Rodada 4D.1, o inventário e a rastreabilidade dos casos de uso e, nas Rodadas 4D.2-A a 4D.2-C2, a especificação formal dos 32 casos (32 de 32), com as lacunas e pendências preservadas. O capítulo 22 recebeu, nas Rodadas 4E.1 e 4E.2, a matriz de rastreabilidade bidirecional e a rastreabilidade de classes e banco, com os vínculos ainda sem comprovação direta explicitados. Os capítulos 24 e 25 foram redigidos na Rodada 4F.1.

## Artefatos complementares

| Artefato | Conteúdo | Situação |
|---|---|---|
| [caracteristicas_requisitos.md](caracteristicas_requisitos.md) | Análise documental da qualidade dos 30 RF, 3 RNF e 36 US segundo as oito características; ressalvas Q01–Q09; pendência D8 (priorização e estabilidade) | Documentada (Rodada 3B); análise documental, não homologação |

## Itens fora do `projeto.md` (pendentes)

- Apresentação, autoavaliações e avaliação da cliente: formato a confirmar no AVA. Nenhum desses materiais existe ainda.
- Diretórios `img/` e `arquivos/` previstos na arquitetura: **não criados** nesta rodada.
- Licença: **indefinida**. Não há `LICENSE` no repositório, e a licença do modelo de documentação usado como referência não se aplica a este projeto.

## Situação acadêmica

- Nenhuma homologação acadêmica foi obtida ou presumida.
- O "aceite documental do solicitante" de 27/10/2026 e o encerramento operacional da M2 de 09/11/2026 (PR #137, não mesclado) são registros internos da equipe, **não** nota nem parecer do professor.
- A avaliação da cliente ainda não foi realizada nem registrada.
- As datas de monitoria (01/12/2026) e de entrega (08/12/2026) foram informadas pela equipe e ainda precisam ser confirmadas no AVA.
