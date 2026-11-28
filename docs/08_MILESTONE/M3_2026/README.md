# M3 2026 — Auditoria e arquitetura da documentação final

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Disciplina:** Fábrica de Software I — IFRO
**Equipe:** David, Ruan, Henrique e Kauã Fernandes
**Rodada:** 1 — auditoria documental e arquitetura (2026-11-28)
**Base auditada:** `origin/main` em `51bb001d925aa1962a56772caf6618a6a05d48f1`

> Este lote é **planejamento e inventário**. Não cria requisitos, não altera SQL/Workbench/Figma/GitLab, não declara tarefas concluídas e não constitui homologação acadêmica.

## 1. Objetivo acadêmico da M3

Produzir a documentação final do projeto, avaliada nos critérios abaixo (pontuação informada pela equipe; **confirmar no AVA**):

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

A Fábrica de Software I prioriza análise, documentação, requisitos, modelagem e processo. Implementação de aplicativo, API, frontend, backend ou deploy **não faz parte** desta missão.

Datas informadas (a confirmar no AVA): monitoria em 01/12/2026; entrega/apresentação final em 08/12/2026. O cronograma interno das 24 tarefas (12/11 a 26/11) é referência de planejamento, não evidência de execução.

## 2. Situação documental conhecida (verificada em `origin/main`)

| Item | Valor verificado | Fonte |
|---|---|---|
| Requisitos funcionais | 30 (RF01–RF30) | [REQUIREMENTS_INDEX.yaml](../../01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml) |
| Requisitos não funcionais | 3 (RNF01–RNF03) | [REQUIREMENTS_INDEX.yaml](../../01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml) |
| User Stories | 36 (US-001–US-036) | [USER_STORIES_INDEX.yaml](../../01_REQUIREMENTS/USER_STORIES_INDEX.yaml) |
| Critérios de aceite aprovados | 36 US cobertas; aprovação de 2026-09-15 (P01/#73) | [ACCEPTANCE_CRITERIA.yaml](../../01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml) |
| Telas | 17 (T01–T17) | [SCREEN_REGISTRY.yaml](../../07_AI_CONTEXT/SCREEN_REGISTRY.yaml), [SCREENS_CATALOG.md](../../03_INFORMATION_ARCHITECTURE/SCREENS_CATALOG.md) |
| Snapshot visual versionado | 26 PNGs (17 baselines + 9 estados) | [FIGMA_SNAPSHOT](../../10_IMPLEMENTACAO/FIGMA_SNAPSHOT/README.md) |
| Artefatos UML detalhados da M2 | 19 (UC/CL/SQ/DB/EER por domínio); a matriz de 16/10/2026 (1 PASS, 18 FAIL) é fotografia histórica anterior às correções da M2 | [MATRIZ-VALIDACAO-19-ARTEFATOS.md](../../uml/auditoria-final/MATRIZ-VALIDACAO-19-ARTEFATOS.md) |
| Perspectivas gerais | 6: AT-G, UC-G, CL-G, SQ-G, DB-G (novas) + EER-G (indexadora de modelo preexistente) | [modelagem-geral/README.md](../../uml/modelagem-geral/README.md) |
| Tabelas / FKs no SQL consolidado | 34 `CREATE TABLE` / 79 `FOREIGN KEY` (contagem direta no arquivo) | [01_schema_completo_v1.sql](../../../entrega/sql-eer/01_schema_completo_v1.sql), [02_manifest_estrutura.json](../../../entrega/sql-eer/02_manifest_estrutura.json) |
| "Seis vistas" | São **6 diagramas do `.mwb`** (geral + 5 temáticos), **não** `CREATE VIEW` em SQL (0 ocorrências) | [RELATORIO_FINAL.md](../../../entrega/sql-eer/RELATORIO_FINAL.md), [RELATORIO_WORKBENCH_NATIVO.md](../../../entrega/sql-eer/RELATORIO_WORKBENCH_NATIVO.md) |
| Modelo editável | `rede_de_apoio_v1.mwb` | [rede_de_apoio_v1.mwb](../../../entrega/sql-eer/rede_de_apoio_v1.mwb) |
| Tarefas da M3 | 24 aprovadas pela equipe (6 por integrante), issues #255–#278 informadas como cadastradas em 12/11/2026; estado atual **PENDENTE DE AUDITORIA** | GitLab institucional (não consultado) |
| Cliente | Giulia — identificada na RFP anteriormente fornecida; fonte ainda não versionada neste repositório | — |
| LICENSE do projeto | **Inexistente** na raiz | — |

Estado dos PRs relevantes, consultado em 2026-11-28 via `gh pr view`:

| PR | Estado | Observação |
|---|---|---|
| #136 | CLOSED, não mesclado | **Excluído** como fonte desta M3 |
| #137 | OPEN (não Draft) | Encerramento operacional da M2 (09/11/2026); aceite operacional da equipe, não homologação do professor; não mesclado |
| #138 | OPEN, Draft | Preparação da M3; seu planejamento preliminar de 16 tarefas foi substituído pelas 24 tarefas aprovadas; não mesclado |

O conteúdo de #137 e #138 **não está na `main`** e, portanto, não foi tratado como base canônica neste lote.

## 3. Fontes de verdade

- **GitHub `webkauadev/rede-de-apoio` (`main`)**: requisitos, US, critérios, regras, rastreabilidade, UML documental, SQL e Workbench ([AGENTS.md](../../../AGENTS.md) §1).
- **Figma `tcyj2fkTXei2CJbqaRxqCp`**: design visual/prototípico (`Fluxo Final`, `5926:1014`) e pranchas UML (página Modelagem Geral, `6430:3326`).
- **GitLab institucional** (`fabrica-de-software-i-2026/projeto6`): uso **obrigatório**, por decisão da equipe, para a comprovação acadêmica dos processos da FS I (issues, board, métricas). Não substitui o GitHub como fonte de requisitos. **Não consultado nesta rodada**: o estado das 24 issues e as métricas reais estão PENDENTE DE AUDITORIA ([D5](DECISOES_E_BLOQUEIOS.md#d5--estado-atual-das-24-issues-e-métricas-do-kanban)).
- **AVA**: diretrizes, prazos e formato oficiais — **não consultado**.

## 4. Documentos deste lote

1. [INVENTARIO_DE_FONTES_E_LACUNAS.md](INVENTARIO_DE_FONTES_E_LACUNAS.md) — matriz critério → fonte → estado → lacuna → ação.
2. [ARQUITETURA_DA_DOCUMENTACAO_FINAL.md](ARQUITETURA_DA_DOCUMENTACAO_FINAL.md) — proposta de `entrega/m3-final-2026/` (não criada).
3. [DECISOES_E_BLOQUEIOS.md](DECISOES_E_BLOQUEIOS.md) — pendências, conflitos e o que resolve cada um.

## 5. Restrições

- Não alterar `main`, não mesclar PRs, não alterar #137/#138, não reutilizar #136.
- Não criar nem renumerar RF/RNF/US/critérios; preservar identificadores canônicos.
- Não alterar SQL, `.mwb`, Figma, GitLab ou código da aplicação.
- Não inventar métricas, testes, homologação ou evidência retroativa.
- Não criar `LICENSE` sem decisão da equipe; não copiar dados, autores ou licença do modelo DoaÍ.
- Grafia confirmada pela equipe: **Ruan**, usada nos novos documentos. Registros históricos com "Rhuan" (registries, validador) são preservados.

## 6. Próximos passos (somente após revisão deste PR)

1. Revisão do PR pelo ChatGPT (auditoria) e aprovação de Kauã.
2. Resolução das decisões pendentes (D1–D10, exceto as já registradas como resolvidas) em [DECISOES_E_BLOQUEIOS.md](DECISOES_E_BLOQUEIOS.md).
3. Auditoria do GitLab (issues #255–#278, board, labels) por quem tem acesso.
4. Somente então: criação de `entrega/m3-final-2026/` e redação dos capítulos.
