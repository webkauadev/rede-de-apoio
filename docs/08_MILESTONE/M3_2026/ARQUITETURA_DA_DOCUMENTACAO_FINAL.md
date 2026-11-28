# Arquitetura da documentação final — proposta

**Status:** proposta para revisão. A pasta `entrega/m3-final-2026/` **não foi criada** nesta rodada.
A estrutura segue o modelo fornecido pela equipe (apenas sua organização) e deve ser ajustada quando as exigências do AVA forem confirmadas ([D1](DECISOES_E_BLOQUEIOS.md#d1--diretrizes-específicas-do-ava)).

## 1. Organização proposta

```text
entrega/m3-final-2026/
├── README.md                       # Apresentação, equipe, índice, como navegar
├── projeto.md                      # Documento principal (capítulos 1–25)
├── caracteristicas_requisitos.md   # Qualidade dos requisitos aplicada ao projeto
├── img/
│   ├── prototipo/                  # Cópias ou links dos 26 PNGs do FIGMA_SNAPSHOT
│   ├── uml/                        # Exportações das pranchas (AT-G, UC-G, CL-G, SQ-G, DB-G, M2)
│   └── banco/                      # Cópias ou links dos SVG/PNG nativos do Workbench
└── arquivos/
    ├── INDICE_DE_ANEXOS.md         # Tabela: anexo → caminho canônico → SHA/commit
    └── (sem cópias de SQL/MWB por padrão — ver §4)
```

Não haverá `LICENSE` nessa pasta até a decisão [D10](DECISOES_E_BLOQUEIOS.md#d10--licenciamento-do-projeto).

## 2. Capítulos do `projeto.md` e fontes

| # | Capítulo | Fontes canônicas | Critério acadêmico |
|---|---|---|---|
| 1 | Resumo do projeto | [00_PROJECT_CONTEXT.md](../../00_PROJECT_CONTEXT.md), [README.md](../../../README.md) | Documentação |
| 2 | Introdução | idem + [contextualizacao-projeto.md](../../uml/contextualizacao-projeto.md) | Documentação |
| 3 | Propósito do documento | Este planejamento + exigências do AVA | Documentação |
| 4 | Concepção do sistema | [00_PROJECT_CONTEXT.md](../../00_PROJECT_CONTEXT.md), [BUSINESS_RULES.md](../../02_BUSINESS_RULES/BUSINESS_RULES.md) | Documentação |
| 5 | Descrição geral | [SITEMAP.md](../../03_INFORMATION_ARCHITECTURE/SITEMAP.md), [SCREENS_CATALOG.md](../../03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md) | Documentação |
| 6 | Usuários e stakeholders | [USERS_AND_ROLES.md](../../02_BUSINESS_RULES/USERS_AND_ROLES.md), [PERMISSIONS_MATRIX.md](../../02_BUSINESS_RULES/PERMISSIONS_MATRIX.md); cliente Giulia (RFP anteriormente fornecida; fonte ainda não versionada); demais stakeholders **ausentes** | Documentação |
| 7 | Abrangência e sistemas similares | **Ausente** — pesquisa da equipe | Documentação |
| 8 | Suposições e dependências | [DECISOES_E_LIMITES.md](../../../database/mysql/DECISOES_E_LIMITES.md), [GATES_DE_IMPLANTACAO_V1.md](../../10_IMPLEMENTACAO/GATES_DE_IMPLANTACAO_V1.md) | Documentação |
| 9 | Estudo de viabilidade | **Ausente** — elaboração da equipe | Documentação |
| 10 | Metodologia Kanban | GitLab institucional, obrigatório para comprovação do processo (dados **PENDENTE DE AUDITORIA**), [WORKFLOW.md](../../06_GITHUB/WORKFLOW.md) | Processos |
| 11 | Requisitos funcionais | [REQUIREMENTS_INDEX.yaml](../../01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml) | Documentação |
| 12 | Requisitos não funcionais | idem, [RNF02_IMUTABILIDADE_E_CORRECAO.md](../../01_REQUIREMENTS/RNF02_IMUTABILIDADE_E_CORRECAO.md) | Documentação |
| 13 | User Stories | [USER_STORIES_INDEX.yaml](../../01_REQUIREMENTS/USER_STORIES_INDEX.yaml), [ACCEPTANCE_CRITERIA.yaml](../../01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml) | Documentação |
| 14 | Prototipagem | [FIGMA_REGISTRY.yaml](../../05_FIGMA/FIGMA_REGISTRY.yaml), [FIGMA_SNAPSHOT](../../10_IMPLEMENTACAO/FIGMA_SNAPSHOT/README.md), Figma `Fluxo Final` | Documentação |
| 15 | Fluxos do protótipo | [PROTOTYPE_INTEGRITY.yaml](../../05_FIGMA/PROTOTYPE_INTEGRITY.yaml), [SCREEN_STATES.md](../../03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md) | Documentação |
| 16 | Modelo lógico e físico do banco | [DB-G.md](../../uml/modelagem-geral/DB-G.md), [EER-G.md](../../uml/modelagem-geral/EER-G.md), [SQL](../../../entrega/sql-eer/01_schema_completo_v1.sql), [MWB](../../../entrega/sql-eer/rede_de_apoio_v1.mwb) | Banco |
| 17 | Diagramas de atividades | [AT-G.md](../../uml/modelagem-geral/AT-G.md) | UML |
| 18 | Diagramas de sequência | [SQ-G.md](../../uml/modelagem-geral/SQ-G.md), SQ-01/02/03 | UML |
| 19 | Diagramas de classes | [CL-G.md](../../uml/modelagem-geral/CL-G.md), CL-01/02/03 | UML |
| 20 | Diagramas de casos de uso | [UC-G.md](../../uml/modelagem-geral/UC-G.md), UC-01/02/03 | UML |
| 21 | Especificação dos casos de uso | **Ausente** — derivar de US, critérios e SQ sem criar comportamento | UML/Documentação |
| 22 | Matrizes de rastreabilidade | [TRACEABILITY_MATRIX.md](../../03_INFORMATION_ARCHITECTURE/TRACEABILITY_MATRIX.md), [MATRIZ-RASTREABILIDADE-2026-10-27.md](../../uml/modelagem-geral/MATRIZ-RASTREABILIDADE-2026-10-27.md) | Documentação |
| 23 | Processos e métricas | GitLab (**PENDENTE DE AUDITORIA**) | Processos |
| 24 | Limitações e pendências | [DECISOES_E_BLOQUEIOS.md](DECISOES_E_BLOQUEIOS.md), [STATUS-CORRECOES-M2.md](../../uml/auditoria-final/STATUS-CORRECOES-M2.md) | Documentação |
| 25 | Referências | [diretrizes-professor.md](../../uml/diretrizes-professor.md) + normas citadas | Documentação |

Capítulos possíveis caso o AVA exija: máquina de estados (ver D2), apresentação, autoavaliação e avaliação do cliente como anexos próprios.

O `caracteristicas_requisitos.md` aplicará os oito atributos (correção, precisão, completude, consistência, priorização, verificabilidade, modificabilidade, rastreabilidade bidirecional) **aos identificadores canônicos** RF01–RF30, RNF01–RNF03 e US-001–US-036, sem renumerar nem reescrever o conteúdo aprovado.

## 3. Estratégia de referências e anexos

- **Linkar, não duplicar**: a fonte de verdade permanece em `docs/` e `entrega/sql-eer/`. O `projeto.md` cita o caminho e, nos anexos, o commit de referência.
- **Transcrição controlada**: RF, RNF, US e critérios entram no `projeto.md` como transcrição fiel do YAML canônico; qualquer divergência detectada vira pendência, não correção silenciosa.
- **Congelamento**: na entrega, registrar o SHA da `main` usado; links para o GitHub apontam para esse SHA (permalink), não para a branch.
- **Figma**: citar `fileKey` e `node-id`; imagens exportadas acompanham data e origem.
- **Material não mesclado** (PRs #126, #127, #137, #138) só entra se for mesclado na `main` antes do congelamento ou se a equipe decidir citá-lo explicitamente como pendente.

## 4. Imagens e modelos editáveis

| Conteúdo | Fonte editável | Exportação para `img/` | Observação |
|---|---|---|---|
| Telas T01–T17 e estados | Figma `Fluxo Final` (`5926:1014`) | PNGs do `FIGMA_SNAPSHOT` (2026-10-09) ou nova exportação (D6) | Snapshot pode não refletir o PR #127. |
| AT-G, UC-G, CL-G, SQ-G, DB-G | Figma, página Modelagem Geral (`6430:3326`) | Exportação PNG/SVG a fazer | Nenhuma exportação das pranchas gerais está versionada na `main`. |
| 19 artefatos M2 | Figma (nodes em `MATRIZ-VALIDACAO-19-ARTEFATOS.md`) | PNGs em `docs/uml/auditoria-final/evidencias/` | São evidências de auditoria; avaliar se servem como figura final. |
| EER | `rede_de_apoio_v1.mwb` | SVG/PNG nativos em `entrega/sql-eer/` | Não redesenhar; não contar como diagrama novo. |
| SQL | `01_schema_completo_v1.sql` | — | Referenciar; não copiar para evitar duas versões. |

## 5. Autoria e licenciamento

- Autoria: David, Ruan, Henrique e Kauã Fernandes (grafia "Ruan" nos novos documentos).
- Contribuições individuais devem ser comprovadas pelo GitLab/GitHub, não declaradas.
- Não reproduzir textos, requisitos, integrantes, copyright ou licença do modelo DoaÍ.
- Conteúdo de terceiros (Material 3, bibliotecas, slides da aula) é citado com referência; imagens de terceiros só com licença compatível.
- Conteúdo produzido com apoio de IA deve seguir a política da disciplina (confirmar no AVA).
- Licença do projeto: **indefinida** até decisão D10.

## 6. Critérios de conclusão por seção

Uma seção só pode ser marcada como **CONFORME COM EVIDÊNCIA** quando:

1. a exigência correspondente do AVA estiver confirmada;
2. todo dado tiver fonte versionada (caminho + SHA) ou link estável;
3. nenhum RF/RNF/US/critério tiver sido criado, renumerado ou alterado;
4. números (RF, US, tabelas, FKs, issues, métricas) tiverem sido conferidos na fonte na data de congelamento;
5. lacunas estiverem explícitas como pendência ou NÃO APLICÁVEL com justificativa;
6. houver revisão humana registrada (Kauã + revisor indicado).

Critérios específicos:

| Seção | Concluída quando |
|---|---|
| Requisitos (11–13) | Transcrição fiel e completa (30 RF, 3 RNF, 36 US, critérios), com origem única por US e checklist de qualidade preenchido. |
| Prototipagem (14–15) | 17 telas com imagem, node-id e US; fluxo principal navegável descrito. |
| Banco (16) | Lógico e físico apresentados; contagens conferidas; limites das evidências declarados. |
| UML (17–21) | Cada diagrama com imagem, fonte editável, rastreabilidade e ressalvas, distinguindo achados históricos (matriz de 16/10/2026), correções posteriores e homologação acadêmica (não comprovada); especificações de UC derivadas apenas de fontes aprovadas. |
| Rastreabilidade (22) | Matriz bidirecional sem órfãos não justificados. |
| Processos (10, 23) | Board e métricas com dados reais, fonte, data e comando/consulta. |
| Autoavaliação / cliente | Documentos reais assinados/identificados pelos autores; nenhum texto gerado em nome de terceiros. |
