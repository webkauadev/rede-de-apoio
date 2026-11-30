# Índice para agentes de IA

> Objetivo: permitir que um novo agente (ou integrante) recupere o contexto do projeto **sem depender de conversas anteriores**. Este índice só aponta caminhos; ele não cria regra nova nem muda a hierarquia das fontes. Atualizado em 2026-11-29 (ACERVO-01), baseline `9fb41a1`.

## 1. Ordem de leitura

1. [`AGENTS.md`](../AGENTS.md) — contrato operacional comum entre agentes.
2. [`CLAUDE.md`](../CLAUDE.md) — regras fundamentais (escopo, papéis, Pessoa Idosa, imutabilidade, CSV, N01–N04, gates).
3. [`docs/07_AI_CONTEXT/CURRENT_PROJECT_STATE.md`](../docs/07_AI_CONTEXT/CURRENT_PROJECT_STATE.md) e [`PROJECT_DECISIONS.md`](../docs/07_AI_CONTEXT/PROJECT_DECISIONS.md).
4. Para design/Figma: [`docs/07_AI_CONTEXT/AI_DESIGN_CONTRACT.md`](../docs/07_AI_CONTEXT/AI_DESIGN_CONTRACT.md) e os registries YAML (seção 3).
5. Para a entrega da M3: [`entrega/m3-final-2026/README.md`](../entrega/m3-final-2026/README.md) e [`projeto.md`](../entrega/m3-final-2026/projeto.md) (documento consolidado em 25 capítulos, congelado no PR #140).
6. Este acervo: [README](README.md), [CATALOGO_DIAGRAMAS](CATALOGO_DIAGRAMAS.md), [CATALOGO_APRESENTACOES](CATALOGO_APRESENTACOES.md).

## 2. Onde encontrar cada coisa

| Assunto | Onde |
|---|---|
| **Requisitos (RF/RNF)** | [`docs/01_REQUIREMENTS/REQUIREMENTS.md`](../docs/01_REQUIREMENTS/REQUIREMENTS.md), [`REQUIREMENTS_INDEX.yaml`](../docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml); `projeto.md` cap. 11–12 |
| **User Stories e critérios de aceite** | [`USER_STORIES_INDEX.yaml`](../docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml), [`ACCEPTANCE_CRITERIA.yaml`](../docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml); `projeto.md` cap. 13 |
| **Regras de negócio, papéis e permissões** | [`docs/02_BUSINESS_RULES/`](../docs/02_BUSINESS_RULES/BUSINESS_RULES.md) (`PERMISSIONS_MATRIX.md`, `USERS_AND_ROLES.md`, `NOTIFICATIONS_RULES.md`, `AUDIT_RULES.md`, `ELDERLY_READ_ONLY_ACCESS.md`) |
| **Domínios A, B, C e D** | A — Pessoas, identidade e rede; B — Organização (plantões, trocas, tarefas, compromissos); C — Registros e saúde (C1 medicação/programação, C2 diário/consultas/anexos); D — Governança transversal (auditoria, entrega técnica de avisos, idempotência). Especificação: [`docs/uml/especificacao-para-figma/`](../docs/uml/especificacao-para-figma/README.md) (pastas `dominio-A…C`, `00-governanca-transversal.md`) |
| **Classes** | CL-G (prancha geral) e CL-01…03 — [catálogo, seções 1 e 2](CATALOGO_DIAGRAMAS.md); contratos em `especificacao-para-figma/dominio-*/CL-0x.md`; `projeto.md` cap. 19 |
| **Casos de uso** | UC-G e UC-01…03 — [catálogo](CATALOGO_DIAGRAMAS.md); especificação dos casos de uso em `projeto.md` cap. 20–21 |
| **Diagramas de sequência** | SQ-G, SQ-01…03 e SQ-IDEM (Rodada 4P) — [catálogo](CATALOGO_DIAGRAMAS.md); `projeto.md` cap. 18 |
| **Máquinas de estados** | MT-01 (troca), MT-02 (tarefa), MT-03 (plantão) e MT-04 (anexo), da Rodada 4P — [catálogo, seção 6](CATALOGO_DIAGRAMAS.md); especificação em `entrega/m3-final-2026/REVISAO_TECNICA_UML_E_BANCO_M3.md` §14; regras candidatas em `DECISOES_E_REGRAS_CANDIDATAS_M3.md` (não integradas às fontes canônicas) |
| **Banco V1.1 candidata (MIG-01)** | `entrega/sql-eer/v1-1-candidata-mig01/`: SQL, `rede_de_apoio_v1_1_candidata.mwb`, `estrutura_fisica_v1_1.json` e seis vistas em `diagramas/` (34 tabelas, 81 FKs, 56 CHECKs; SQL↔Workbench com 0 diferenças; validada em MySQL 8.0.46 e 8.4.11 na Rodada 4P.3; [catálogo, seção 7](CATALOGO_DIAGRAMAS.md)). Candidata sujeita à aprovação coletiva; o SQL V1 e o `.mwb` V1 continuam a referência histórica (34/79/50) |
| **Protótipo candidato** | Figma de trabalho `ljFSoPfNcvDgZtdR2sHmti`, página `M3 — Protótipo Candidato · Rodada 4P` (`8098:3326`): cópia isolada e corrigida da versão B, com as regressões recuperadas na Rodada 4P.1 (fecho de navegação completo e fluxos do PR #137 reconstruídos); candidata, não oficial (`projeto.md` §15.7 e §15.7.1) |
| **Diagramas de atividades** | Só AT-G (prancha geral); `projeto.md` cap. 17 |
| **Diagramas candidatos (4P.4)** | CL-02, UC-02, SQ-02, DB-B, CL-G, DB-G e EER-G — [catálogo, seção 8](CATALOGO_DIAGRAMAS.md); Figma de trabalho, página `8117:3326`; exportações em `entrega/m3-final-2026/img/uml/m3-4p4/` |
| **Exportações do protótipo candidato** | 49 PNG em `entrega/m3-final-2026/img/prototipo/candidato-4p4/` ([04-prototipo](04-prototipo/README.md)) |
| **Apresentação vigente** | Figma `Zd6KzeEU816Hubpjvr9nX3`, páginas `13:2` (24 slides) e `13:3` (R01–R31); [m3-final-4p4](01-apresentacoes/m3-final-4p4/TEXTOS_E_NOTAS.md); roteiro em [05-roteiros](05-roteiros/ROTEIRO_HENRIQUE_M3_FINAL.md) |
| **Cardinalidades** | Físicas: SQL V1 (histórico; 79 FKs) e V1.1 candidata (81 FKs; `entrega/sql-eer/v1-1-candidata-mig01/README.md`) + [`DICIONARIO_DE_DADOS_V1.md`](../entrega/m3-final-2026/DICIONARIO_DE_DADOS_V1.md) + `projeto.md` cap. 16 (revisão das 79 FKs); conceituais: CL-0x e `especificacao-para-figma/00-mapeamento-eer.md`; recortes explicados: [notas da M3, slides 06–10](01-apresentacoes/m3-final/TEXTOS_E_NOTAS.md) |
| **SQL** | [`entrega/sql-eer/01_schema_completo_v1.sql`](../entrega/sql-eer/01_schema_completo_v1.sql) (V1 histórica: 34 tabelas, 305 colunas, 79 FK, 50 CHECK, 44 UNIQUE secundárias) e `entrega/sql-eer/v1-1-candidata-mig01/01_schema_completo_v1_1_candidata.sql` (V1.1 candidata: 310 colunas, 81 FK, 56 CHECK); índice completo em [03-banco-de-dados](03-banco-de-dados/README.md) |
| **Decisões do banco** | [`docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md`](../docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) (DB-001…DB-035) |
| **Diagramas completos** | EER nativos legíveis com zoom: `entrega/sql-eer/diagrama_*.svg`; pranchas UML: Figma `6430:3326` e `entrega/m3-final-2026/img/uml/` |
| **Rastreabilidade** | [`MATRIZ_RASTREABILIDADE_TECNICA.md`](../entrega/m3-final-2026/MATRIZ_RASTREABILIDADE_TECNICA.md); `projeto.md` cap. 22; análise RN/RF/US × tabelas no PR #126 (não mesclado, ANALÍTICO) |
| **Protótipo** | Figma `tcyj2fkTXei2CJbqaRxqCp`, página `Fluxo Final` (`5926:1014`); registries `docs/05_FIGMA/FIGMA_REGISTRY.yaml`, `docs/07_AI_CONTEXT/SCREEN_REGISTRY.yaml`, `STATE_MATRIX.yaml`; [04-prototipo](04-prototipo/README.md) |
| **Apresentações** | [CATALOGO_APRESENTACOES.md](CATALOGO_APRESENTACOES.md); versão de trabalho vigente: Figma `Zd6KzeEU816Hubpjvr9nX3`, página `13:2` (23 slides) — ver [m3-final-consolidada](01-apresentacoes/m3-final-consolidada/TEXTOS_E_NOTAS.md) |
| **Notas dos apresentadores** | M3: [01-apresentacoes/m3-final/TEXTOS_E_NOTAS.md](01-apresentacoes/m3-final/TEXTOS_E_NOTAS.md); M2: [01-apresentacoes/m2-narrativa/TEXTOS_E_NOTAS.md](01-apresentacoes/m2-narrativa/TEXTOS_E_NOTAS.md) |
| **Roteiros e apresentador** | [05-roteiros](05-roteiros/README.md) — Henrique Bonatto é o único apresentador da M3 (2026-11-29) |
| **Exigências acadêmicas** | [`FONTES_ACADEMICAS_AVA_M3.md`](../entrega/m3-final-2026/FONTES_ACADEMICAS_AVA_M3.md) e [06-fontes-academicas](06-fontes-academicas/README.md) (R67 §8.3: apresentação de 10 a 15 min; pontuação da M3) |
| **Métricas do semestre (M1–M3)** | [08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.md](08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.md) (seção 9 prevalece) |
| **Processo e métricas (GitLab)** | [`RASTREABILIDADE_GITLAB_M3.md`](../entrega/m3-final-2026/RASTREABILIDADE_GITLAB_M3.md); `projeto.md` cap. 10 e 23. O GitLab é só consulta: nenhuma escrita é autorizada |
| **Pendências** | [`PENDENCIAS_PARA_EQUIPE.md`](../entrega/m3-final-2026/PENDENCIAS_PARA_EQUIPE.md); `projeto.md` cap. 24 |

## 3. Registries e contexto operacional

[`docs/07_AI_CONTEXT/SCREEN_REGISTRY.yaml`](../docs/07_AI_CONTEXT/SCREEN_REGISTRY.yaml) · [`STATE_MATRIX.yaml`](../docs/07_AI_CONTEXT/STATE_MATRIX.yaml) · [`docs/05_FIGMA/FIGMA_REGISTRY.yaml`](../docs/05_FIGMA/FIGMA_REGISTRY.yaml) · [`PROTOTYPE_INTEGRITY.yaml`](../docs/05_FIGMA/PROTOTYPE_INTEGRITY.yaml). Validação: `python scripts/validate_agent_context.py`.

## 4. Hierarquia

Em caso de divergência, prevalece (do mais forte para o mais fraco):

1. **GitHub `webkauadev/rede-de-apoio` — documentos canônicos em `docs/` e decisões registradas em Issues/PRs aprovados**: requisitos, regras, critérios, decisões. Se uma informação funcional não está no GitHub, ela não é canônica.
2. **Banco físico:** `entrega/sql-eer/01_schema_completo_v1.sql` e `rede_de_apoio_v1.mwb` prevalecem sobre recortes, dicionários preliminares (`docs/09_BANCO_DE_DADOS/`) e diagramas desenhados.
3. **Visual/protótipo:** Figma `Fluxo Final` (`5926:1014`) quando houver equivalente final; frames `LEGADO —` não são base.
4. **Documento consolidado da M3** (`entrega/m3-final-2026/`, congelado): síntese acadêmica; não cria requisito.
5. **Este acervo:** índice e cópias auxiliares. Nunca prevalece sobre as fontes acima.

Exigências acadêmicas: prevalece o AVA oficial; a cópia `AVA_offine` é arquivada. Conteúdo ausente vira `migration_required`; não consultar trackers externos para completar lacunas.

## 5. Regras para quem continuar

- Não editar os arquivos Figma originais (`tcyj2fkTXei2CJbqaRxqCp`, `ljFSoPfNcvDgZtdR2sHmti`) sem missão explícita; alterações de design terminam em PR para revisão humana.
- Não modificar o pacote congelado (`entrega/m3-final-2026/`), os requisitos, as regras, o SQL ou os diagramas originais sem autorização.
- Não publicar nada no GitLab.
- Não versionar fotografias da equipe nem dados pessoais desnecessários (repositório público).
- Não declarar homologação inexistente: todos os artefatos da M2/M3 marcados como NÃO HOMOLOGADO continuam assim até decisão registrada.

## Hierarquia de fontes da branch candidata da M3 (Rodada 4P.4)

Nesta branch (`docs/m3-documentacao-base-20261128`, PR #140 em Draft) as fontes valem nesta ordem:

1. **Baseline histórica preservada:** requisitos, US e critérios aprovados; SQL e `.mwb` V1; `Fluxo Final` canônico; artefatos da M2.
2. **Decisões autorizadas individualmente pelo usuário:** D-01–D-19 e DC-01–DC-03, em `entrega/m3-final-2026/DECISOES_E_REGRAS_CANDIDATAS_M3.md`.
3. **Fontes integradas como candidatas nesta branch:** seções "Rodada 4P.2" em `docs/` (regras RC-01–RC-07, matriz O-01–O-29, UC-02, contrato de concorrência, estados) e o bloco `complementary_criteria` (CC-01–CC-03).
4. **Artefatos da V1.1 candidata:** `entrega/sql-eer/v1-1-candidata-mig01/` (SQL, Workbench, extração, vistas EER); diagramas e protótipo candidatos no Figma de trabalho `ljFSoPfNcvDgZtdR2sHmti` (páginas `8092:3326`, `8098:3326`, `8117:3326`); registros `candidate_*_4p4` nos YAML de contexto.
5. **Aprovações humanas pendentes:** aprovação coletiva (merge do PR #140), teste humano do protótipo, validação da cliente e manifestação do professor.

Ao trabalhar nesta branch, não use só as fontes anteriores à Rodada 4P: consulte os itens 2–4 e trate-os como candidatos. Não promova a versão candidata à `main` nem a declare aprovada sem aprovação coletiva registrada. Inventário completo: `entrega/m3-final-2026/SINCRONIZACAO_ENTREGAVEIS_4P4.md`.
