# Inventário de fontes e lacunas — M3 2026

Base auditada: `origin/main` em `51bb001d925aa1962a56772caf6618a6a05d48f1` (2026-11-28). Caminhos relativos a este arquivo.

## Legenda

| Classificação | Significado |
|---|---|
| **BASE EXISTENTE** | Há conteúdo versionado aproveitável, mas ainda não no formato/capítulo final da M3. |
| **REVISÃO PENDENTE** | Há conteúdo, porém com ressalvas registradas, divergência ou necessidade de conferência antes do uso. |
| **EVIDÊNCIA AUSENTE** | Não foi encontrada fonte verificável no repositório. |
| **NÃO APLICÁVEL JUSTIFICADO** | O item não se aplica, com justificativa registrada. |
| **CONFORME COM EVIDÊNCIA** | O item atende ao critério da M3 com fonte verificável. |

**Nenhuma linha está classificada como CONFORME COM EVIDÊNCIA**: os critérios oficiais do AVA não foram consultados, e o documento final da M3 ainda não existe. Conformidade só pode ser declarada contra a exigência confirmada.

Valores entre crases foram conferidos diretamente nos arquivos nesta rodada. Itens que dependem do GitLab estão marcados **PENDENTE DE AUDITORIA**.

## 1. Documentação do Projeto — 40 pontos

| Seção prevista | Fonte documental | Caminho | Estado | Lacunas | Ação necessária |
|---|---|---|---|---|---|
| Resumo, introdução, propósito, concepção | Contexto do projeto; README | [00_PROJECT_CONTEXT.md](../../00_PROJECT_CONTEXT.md), [README.md](../../../README.md), [contextualizacao-projeto.md](../../uml/contextualizacao-projeto.md) | BASE EXISTENTE | Texto curto e orientado a agentes; sem resumo acadêmico. `00_PROJECT_CONTEXT.md` ainda chama a Pessoa Idosa de "extensão em formalização", superado pela aprovação de RF30/US-036 em 2026-09-14. | Redigir capítulos acadêmicos a partir das fontes; registrar a divergência textual sem alterar o arquivo de origem. |
| Descrição geral, usuários | Papéis e permissões | [USERS_AND_ROLES.md](../../02_BUSINESS_RULES/USERS_AND_ROLES.md), [PERMISSIONS_MATRIX.md](../../02_BUSINESS_RULES/PERMISSIONS_MATRIX.md), [ELDERLY_READ_ONLY_ACCESS.md](../../02_BUSINESS_RULES/ELDERLY_READ_ONLY_ACCESS.md) | BASE EXISTENTE | — | Consolidar em linguagem de documento final. |
| Stakeholders | RFP anteriormente fornecida pela equipe (externa ao repositório) | Nenhuma ocorrência de "stakeholder" ou "partes interessadas" em `docs/`; RFP não versionada | REVISÃO PENDENTE | Cliente: **Giulia** — identificada na RFP anteriormente fornecida; fonte ainda não versionada neste repositório. Dados completos da cliente e demais stakeholders não documentados. | Versionar a RFP (ou trecho autorizado), validar os dados e listar demais stakeholders (D7). |
| Abrangência e sistemas similares | — | Nenhum estudo de sistemas similares encontrado | EVIDÊNCIA AUSENTE | Pesquisa não realizada ou não versionada. | Equipe realizar pesquisa com fontes citáveis. |
| Suposições e dependências | Limites técnicos do banco/V1 | [DECISOES_E_LIMITES.md](../../../database/mysql/DECISOES_E_LIMITES.md), [GATES_DE_IMPLANTACAO_V1.md](../../10_IMPLEMENTACAO/GATES_DE_IMPLANTACAO_V1.md) | BASE EXISTENTE | Só cobre suposições técnicas; faltam suposições de negócio/operação. | Extrair e complementar com decisão da equipe. |
| Estudo de viabilidade | — | Nenhuma ocorrência de "viabilidade" em `docs/` | EVIDÊNCIA AUSENTE | — | Equipe elaborar (técnica, operacional, econômica, legal/LGPD). |
| Metodologia Kanban | Workflow GitHub; PR #138 (não mesclado) | [WORKFLOW.md](../../06_GITHUB/WORKFLOW.md) | REVISÃO PENDENTE | Kanban institucional no GitLab, de uso obrigatório para comprovação acadêmica (decisão da equipe). Estado do board **PENDENTE DE AUDITORIA**. | Descrever o processo real após auditoria do board. |
| Requisitos funcionais | Índice canônico | [REQUIREMENTS_INDEX.yaml](../../01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml), [REQUIREMENTS.md](../../01_REQUIREMENTS/REQUIREMENTS.md) | BASE EXISTENTE | `30` RF (RF01–RF30) com issue, owner e US. **Sem campo de prioridade** no índice. | Apresentar sem renumerar; decidir se haverá priorização (D8). |
| Requisitos não funcionais | Índice canônico | [REQUIREMENTS_INDEX.yaml](../../01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml), [RNF02_IMUTABILIDADE_E_CORRECAO.md](../../01_REQUIREMENTS/RNF02_IMUTABILIDADE_E_CORRECAO.md) | BASE EXISTENTE | `3` RNF (RNF01–RNF03). [RNF_PROPOSTA.md](../../01_REQUIREMENTS/RNF_PROPOSTA.md) é proposta, não canônico. | Usar apenas os 3 canônicos; não promover propostas. |
| User Stories e critérios | Índices canônicos | [USER_STORIES_INDEX.yaml](../../01_REQUIREMENTS/USER_STORIES_INDEX.yaml), [ACCEPTANCE_CRITERIA.yaml](../../01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml) | BASE EXISTENTE | `36` US com critérios aprovados em 2026-09-15. | Transcrever com rastreabilidade; não editar critérios. |
| Regras de negócio | Regras e decisões | [BUSINESS_RULES.md](../../02_BUSINESS_RULES/BUSINESS_RULES.md), [NOTIFICATIONS_RULES.md](../../02_BUSINESS_RULES/NOTIFICATIONS_RULES.md), [AUDIT_RULES.md](../../02_BUSINESS_RULES/AUDIT_RULES.md), [DECISOES_V1_HOMOLOGADAS.md](../../10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) | BASE EXISTENTE | — | Consolidar. |
| Qualidade dos requisitos (correção, precisão, completude, consistência, priorização, verificabilidade, modificabilidade, rastreabilidade) | — | Nenhuma análise de qualidade versionada | EVIDÊNCIA AUSENTE | Priorização inexistente; rastreabilidade bidirecional parcial (abaixo). | Produzir checklist de qualidade por RF/US sem alterar o conteúdo aprovado. |
| Prototipagem | Registries + snapshot | [SCREENS_CATALOG.md](../../03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md), [FIGMA_REGISTRY.yaml](../../05_FIGMA/FIGMA_REGISTRY.yaml), [FIGMA_SNAPSHOT](../../10_IMPLEMENTACAO/FIGMA_SNAPSHOT/README.md), [Figma](https://www.figma.com/design/tcyj2fkTXei2CJbqaRxqCp/) | BASE EXISTENTE | Snapshot de `26` PNGs data de 2026-10-09; correções posteriores (PR #127, aberto) não estão na `main`. | Decidir se o snapshot é suficiente ou se haverá nova exportação (D6). |
| Fluxos do protótipo | Sitemap, estados, integridade | [SITEMAP.md](../../03_INFORMATION_ARCHITECTURE/SITEMAP.md), [SCREEN_STATES.md](../../03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md), [PROTOTYPE_INTEGRITY.yaml](../../05_FIGMA/PROTOTYPE_INTEGRITY.yaml) | BASE EXISTENTE | Testes de navegação da M2 estão no PR #137 (não mesclado). | Referenciar a `main`; citar #137 apenas como pendente. |
| Matrizes de rastreabilidade | Matrizes existentes | [TRACEABILITY_MATRIX.md](../../03_INFORMATION_ARCHITECTURE/TRACEABILITY_MATRIX.md), [matriz-rastreabilidade.md](../../uml/matriz-rastreabilidade.md), [MATRIZ-RASTREABILIDADE-2026-10-27.md](../../uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md) | REVISÃO PENDENTE | Três matrizes em datas distintas; checklist da Modelagem Geral mantém aberta a "correspondência integral de UC-G com papéis/US". | Unificar em matriz RF ↔ US ↔ Tela ↔ UC ↔ Classe ↔ Tabela, bidirecional. |
| Limitações e pendências | Pendências e ressalvas | [PENDENCIAS_DOCUMENTAIS.md](../../01_REQUIREMENTS/PENDENCIAS_DOCUMENTAIS.md), [STATUS-CORRECOES-M2.md](../../uml/auditoria-final/STATUS-CORRECOES-M2.md), [HOMOLOGACAO-DOCUMENTAL-2026-10-27.md](../../uml/modelagem-geral/HOMOLOGACAO-DOCUMENTAL-2026-10-27.md) | BASE EXISTENTE | Issue #135 (vulnerabilidades CI) aberta — fora do escopo documental, mas é limitação. | Consolidar ressalvas sem convertê-las em aprovação. |
| Referências | — | Modelo usa IEEE 830-1998; nenhuma lista de referências do projeto encontrada | EVIDÊNCIA AUSENTE | — | Montar referências (aula UML, IEEE 830/ISO 29148, Material 3, MySQL etc.). |

## 2. Diagramas UML — 20 pontos

| Tipo | Fonte | Caminho | Estado | Lacunas | Ação |
|---|---|---|---|---|---|
| Diretrizes de notação | Aula UML | [diretrizes-professor.md](../../uml/diretrizes-professor.md) | BASE EXISTENTE | O PDF original (`diagramas/Aula_UML_60_Slides_Integral.pdf`) não está na `main`. | Usar como critério de revisão. |
| Casos de uso | UC-01/02/03 + UC-G | [UC-01](../../uml/especificacao-para-figma/dominio-A-pessoas-rede/UC-01.md), [UC-02](../../uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md), [UC-03](../../uml/especificacao-para-figma/dominio-C-registros/UC-03.md), [UC-G](../../uml/modelagem-geral/UC-G.md) | REVISÃO PENDENTE | Matriz histórica de 16/10/2026: UC-02 e UC-03 com FAIL de apresentação (situação atual não reavaliada); UC-G com revisão de correspondência em aberto. | Revisar contra as diretrizes. |
| Especificação de casos de uso | — | Os UC-*.md listam atores, casos e conexões; não há fluxo principal/alternativo, pré/pós-condições | EVIDÊNCIA AUSENTE | Seção exigida pelo modelo inexistente. | Redigir a partir de US, critérios aprovados e SQ, sem criar comportamento. |
| Classes | CL-01/02/03 + CL-G | [CL-G.md](../../uml/modelagem-geral/CL-G.md) e especificações por domínio | REVISÃO PENDENTE | Matriz histórica de 16/10/2026: CL-01, CL-02, CL-03 com FAIL; correções posteriores registradas (CL-03 no PR #137, não mesclado). Revisão externa de multiplicidades em aberto. | Revisar; aguardar decisão sobre #137. |
| Sequência | SQ-01/02/03 + SQ-G | [SQ-G.md](../../uml/modelagem-geral/SQ-G.md) | REVISÃO PENDENTE | Matriz histórica de 16/10/2026: SQ-01/02/03 com FAIL (situação atual não reavaliada); SQ-G com revisão independente em aberto. | Revisar. |
| Atividades | AT-G | [AT-G.md](../../uml/modelagem-geral/AT-G.md) | REVISÃO PENDENTE | Apenas **1** diagrama de atividades (geral); nenhum entre os 19 da M2. | Decidir se basta (D2). |
| Máquina de estados | — | Nenhum artefato encontrado | REVISÃO PENDENTE | Aula manda criar quando houver `status`/ciclo de vida (plantão, troca, ocorrência têm). Pode ser NÃO APLICÁVEL só com justificativa. | Decisão da equipe (D2). |
| Matriz de validação M2 | Auditoria interna | [MATRIZ-VALIDACAO-19-ARTEFATOS.md](../../uml/auditoria-final/MATRIZ-VALIDACAO-19-ARTEFATOS.md) | REVISÃO PENDENTE | Matriz de **16/10/2026** (fotografia histórica): 1 PASS, 18 FAIL. Correções posteriores registradas na `main` ([STATUS-CORRECOES-M2.md](../../uml/auditoria-final/STATUS-CORRECOES-M2.md), 16/10, "homologação ainda NÃO aprovada"; [Modelagem Geral](../../uml/modelagem-geral/README.md), 27/10) e encerramento operacional de 09/11 no PR #137 (não mesclado). A situação atual dos 19 artefatos **não foi reavaliada** nesta rodada; homologação acadêmica não comprovada. | Distinguir no documento final: achados históricos (16/10), correções posteriores e homologação acadêmica (não comprovada). Reconciliar após decisão sobre #137. |
| Arquivos editáveis | Figma | Pranchas na página Modelagem Geral (`6430:3326`) e frames da M2 | REVISÃO PENDENTE | Nenhum `.drawio`/`.puml`/export editável no repositório; apenas Figma + PNG/JSON de evidência. | Decidir formato editável de entrega (D6). |

## 3. Modelagem do Banco de Dados — 10 pontos

| Item | Fonte | Caminho | Estado | Lacunas | Ação |
|---|---|---|---|---|---|
| SQL consolidado | DDL V1 | [01_schema_completo_v1.sql](../../../entrega/sql-eer/01_schema_completo_v1.sql) | BASE EXISTENTE | `34` tabelas, `79` FKs (contagem direta); manifest informa `50` CHECK e `44` UNIQUE. Evidências MySQL são de 2026-10-13. | Referenciar sem alterar. |
| Modelo editável Workbench | `.mwb` | [rede_de_apoio_v1.mwb](../../../entrega/sql-eer/rede_de_apoio_v1.mwb) | BASE EXISTENTE | 6 diagramas (geral + 5 temáticos). | Referenciar. |
| Diagramas exportados | SVG/PNG nativos | [diagrama_geral.svg](../../../entrega/sql-eer/diagrama_geral.svg) e 5 temáticos | BASE EXISTENTE | — | Usar como figuras. |
| Evidências | Relatórios/JSON | [RELATORIO_FINAL.md](../../../entrega/sql-eer/RELATORIO_FINAL.md), [RELATORIO_WORKBENCH_NATIVO.md](../../../entrega/sql-eer/RELATORIO_WORKBENCH_NATIVO.md), [evidencias_integridade.json](../../../entrega/sql-eer/evidencias_integridade.json) | BASE EXISTENTE | Não comprovam regras de negócio (o próprio manifest declara). | Citar com o mesmo limite. |
| Modelo lógico | DB-G + dicionário | [DB-G.md](../../uml/modelagem-geral/DB-G.md), [03_DICIONARIO_DE_DADOS.md](../../09_BANCO_DE_DADOS/03_DICIONARIO_DE_DADOS.md) | REVISÃO PENDENTE | DB-G é recorte de 17 tabelas; dicionário em `09_BANCO_DE_DADOS` é marcado como **proposta**. A matriz histórica de 16/10/2026 registrou FAIL de cardinalidade gráfica nos DB/EER da M2 (situação atual não reavaliada). | Confirmar dicionário contra o SQL V1. |
| Vínculo RN/RF/US ↔ tabelas | PR #126 (Draft) | — | REVISÃO PENDENTE | Auditoria RN/RF/US × 34 tabelas não está na `main`. | Decidir uso do #126 (D4). |
| EER-G | Prancha indexadora | [EER-G.md](../../uml/modelagem-geral/EER-G.md) | NÃO APLICÁVEL JUSTIFICADO (como diagrama novo) | Referencia modelo preexistente; **não conta como diagrama novo da M3**. | Apresentar como referência. |

## 4. Processos — 5 pontos

| Item | Fonte | Estado | Lacunas | Ação |
|---|---|---|---|---|
| 24 issues M3 (#255–#278) | GitLab `projeto6` | **PENDENTE DE AUDITORIA** | 24 tarefas aprovadas pela equipe, 6 por integrante (David #255–#260, Ruan #261–#266, Henrique #267–#272, Kauã #273–#278); cadastro informado como concluído em 12/11/2026, inicialmente sem assignee e com `workflow::Backlog`. Substituem o planejamento preliminar de 16 tarefas do PR #138. Estado atual, responsáveis, movimentações e conclusões não confirmados. | Auditoria do GitLab por pessoa com acesso. |
| Board/labels Kanban | GitLab | **PENDENTE DE AUDITORIA** | `workflow::Backlog` sem coluna própria; coluna Open ≠ `workflow::Opened`. | Registrar estrutura real do board. |
| Métricas (Lead/Cycle Time, Throughput, WIP) | GitLab | EVIDÊNCIA AUSENTE | Nenhum dado coletado. [METRICS_SNAPSHOT.md](../METRICS_SNAPSHOT.md) é snapshot GitHub de 2026-09-16, não da M3. | Coletar com comando/data/fonte após auditoria. |
| Histórico GitHub | Git/PRs | BASE EXISTENTE | Snapshots antigos ([MILESTONE_STATUS.md](../MILESTONE_STATUS.md), [DELIVERY_EVIDENCE.md](../DELIVERY_EVIDENCE.md)) são de setembro. | Usar como histórico, não como status da M3. |

## 5. Apresentação — 15 pontos

| Item | Estado | Lacunas | Ação |
|---|---|---|---|
| Material de apresentação M3 | EVIDÊNCIA AUSENTE | Nenhum slide/roteiro M3 versionado. Índice M2 atualizado só no PR #137. | Definir formato após AVA (D1). |

## 6. Autoavaliação — 5 pontos

| Item | Estado | Lacunas | Ação |
|---|---|---|---|
| Autoavaliação individual/equipe | EVIDÊNCIA AUSENTE | Nenhum registro; formato não definido. | Cada integrante produz a sua; agente não redige por eles (D9). |

## 7. Avaliação do Cliente — 5 pontos

| Item | Estado | Lacunas | Ação |
|---|---|---|---|
| Avaliação do cliente | EVIDÊNCIA AUSENTE | Cliente: Giulia — identificada na RFP anteriormente fornecida; fonte ainda não versionada neste repositório. Nenhuma avaliação registrada. O "aceite do solicitante" de 27/10 é interno, não da cliente. | Versionar a fonte, validar os dados e obter a avaliação efetiva da cliente (D7). |

## 8. Itens transversais

| Item | Estado | Observação |
|---|---|---|
| LICENSE | EVIDÊNCIA AUSENTE | Não existe na raiz. O MIT do modelo pertence a outros autores e não pode ser copiado (D10). |
| Modelo de documentação (DoaÍ) | BASE EXISTENTE (só estrutura) | Cópia local inspecionada contém `README.md`, `projeto.md`, `caracteristicas_requisitos.md` e `LICENSE`; **não contém `img/` nem `arquivos/`**. Não versionado neste repositório. |
| Nome do integrante | — | Grafia confirmada pela equipe: **Ruan** (novos documentos). Registros históricos com "Rhuan" (registries, validador) são preservados. |
