# Decisões e bloqueios — M3 2026

Registro de 2026-11-28 (base `origin/main` `51bb001`). Cada item informa **o que resolve** a pendência. Nenhum item foi resolvido por suposição.

Responsáveis pela decisão: Kauã Fernandes (aprovação) e ChatGPT (arquitetura/auditoria), salvo indicação.

## Decisões já registradas pela equipe (Rodada 1B)

| Tema | Decisão | Pendente apenas |
|---|---|---|
| GitLab | GitHub permanece fonte canônica de requisitos e artefatos técnicos; GitLab institucional é **obrigatório** para comprovação acadêmica dos processos da FS I. | Auditoria das 24 issues e extração das métricas reais (D5). |
| Tarefas da M3 | 24 tarefas aprovadas, 6 por integrante; issues #255–#278 informadas como cadastradas em 12/11/2026. O planejamento preliminar de 16 tarefas do PR #138 foi substituído. | Estado atual, responsáveis, movimentações e conclusões (D5). |
| Nome do integrante | Grafia correta confirmada: **Ruan**. Registros antigos com "Rhuan" são preservados historicamente. | Nada nesta rodada (registries e validador não alterados). |
| Cliente | Giulia — identificada na RFP anteriormente fornecida; fonte ainda não versionada neste repositório. | Versionamento da fonte, dados completos e avaliação efetiva (D7). |

## Decisões pendentes

### D1 — Diretrizes específicas do AVA
- **Situação:** AVA não consultado. Estrutura de capítulos baseada no modelo da equipe, não em exigência oficial confirmada.
- **Resolve:** cópia ou transcrição das orientações oficiais da M3 (formato, capítulos obrigatórios, formato da apresentação, onde entregar) versionada ou anexada ao PR.

### D2 — Escopo dos diagramas UML na M3
- **Situação:** há 1 diagrama de atividades (AT-G) e nenhuma máquina de estados. A aula (slide 6) cita "atividades/estados"; o slide 47 manda criar máquina de estados quando houver ciclo de vida.
- **Resolve:** decisão da equipe sobre (a) se AT-G basta e (b) criar máquina(s) de estado ou registrar NÃO APLICÁVEL com justificativa — confirmada contra o AVA.

### D3 — Datas oficiais
- **Situação:** monitoria 01/12/2026 e entrega 08/12/2026 são informações repassadas, não confirmadas.
- **Resolve:** print ou link da agenda do AVA.

### D4 — PRs abertos (#137, #138, #126, #127)
- **Situação:** #137 (encerramento operacional da M2 em 09/11/2026, OPEN, não Draft) e #138 (preparação M3, Draft; seu planejamento de 16 tarefas já foi substituído) não estão na `main`. Também abertos: #126 (Draft, auditoria RN/RF/US × tabelas), #127 (correções Figma) e #123 (Draft, código US-003, fora do escopo).
- **Resolve:** revisão humana decidindo, para cada PR, mesclar, manter aberto como referência pendente ou desconsiderar. Até lá, nenhum conteúdo deles é base canônica.

### D5 — Estado atual das 24 issues e métricas do Kanban
- **Situação:** 24 tarefas aprovadas (6 por integrante); issues #255–#278 informadas como cadastradas em 12/11/2026, inicialmente sem assignee e com `workflow::Backlog`. O uso do GitLab já está decidido; **PENDENTE DE AUDITORIA** apenas o estado atual, responsáveis, movimentações e conclusões. Nenhuma métrica (Lead Time, Cycle Time, Throughput, WIP) coletada.
- **Resolve:** auditoria do GitLab `fabrica-de-software-i-2026/projeto6` por quem tem acesso, registrando por issue: assignee, labels, milestone, estado, datas de criação/movimentação/fechamento; exportação do board com data da coleta.

### D6 — Diagramas e imagens editáveis
- **Situação:** pranchas UML e telas só existem como editáveis no Figma; não há exportação das pranchas gerais na `main`. Snapshot de telas é de 2026-10-09.
- **Resolve:** decisão sobre formato de entrega (link Figma, exportação PNG/SVG, arquivo `.fig`) e se haverá nova exportação após o PR #127.

### D7 — Dados da cliente, stakeholders e avaliação do cliente
- **Situação:** cliente Giulia — identificada na RFP anteriormente fornecida; fonte ainda não versionada neste repositório. Dados completos, demais stakeholders e avaliação não registrados. O aceite de 27/10/2026 é do solicitante interno.
- **Resolve:** versionamento da RFP (ou trecho autorizado), validação dos dados da cliente e avaliação efetiva, com data e autoria. Não inventar sobrenome, contato, nota, assinatura ou avaliação.

### D8 — Priorização dos requisitos
- **Situação:** `REQUIREMENTS_INDEX.yaml` não possui prioridade. O modelo lista priorização como atributo de qualidade.
- **Resolve:** decisão explícita da equipe registrada no GitHub (critério de priorização) **ou** registro de que a priorização não será atribuída. Atribuir prioridade sem essa decisão seria criar dado novo.

### D9 — Autoavaliações
- **Situação:** nenhuma autoavaliação; formato desconhecido.
- **Resolve:** formato do AVA + texto produzido por cada integrante. O agente não redige em nome de integrantes.

### D10 — Licenciamento do projeto
- **Situação:** não existe `LICENSE`. O modelo traz MIT com copyright de outros autores, que não pode ser copiado.
- **Resolve:** decisão da equipe (licença escolhida, titulares, ano) ou registro de que não haverá licença aberta; verificar política do IFRO.

## Conflitos entre fontes

### C1 — Papel do GitLab — RESOLVIDO
- **Decisão da equipe (Rodada 1B):** GitLab institucional obrigatório para comprovação acadêmica dos processos; GitHub segue como fonte canônica. Registro histórico do conflito abaixo.
- [METRICS_SNAPSHOT.md](../METRICS_SNAPSHOT.md) (2026-09-16) diz: "Não há GitLab neste projeto" e trata o GitLab como "tracker legado descartado". [CLAUDE.md](../../../CLAUDE.md) proíbe consultar trackers externos para completar lacunas.
- A missão da M3 define o GitLab institucional como **fonte de comprovação acadêmica do processo**.
- O validador (`scripts/validate_agent_context.py`) só bloqueia "gitlab"/"fslab" em seis arquivos operacionais (AGENTS.md, CLAUDE.md, README.md, dois arquivos de `docs/07_AI_CONTEXT/` e o template de PR); estes documentos de M3 não estão nessa lista.
- **Situação:** resolvido pela decisão acima; GitLab nunca é usado para completar requisitos. Arquivos operacionais e validador não foram alterados.

### C2 — Número de tarefas da M3 — RESOLVIDO
- PR #138 contém planejamento preliminar de **16 tarefas**; a equipe aprovou depois **24 tarefas**, 6 por integrante, que substituem aquela distribuição.
- **Situação:** resolvido; resta apenas a auditoria do estado das issues (D5).

### C3 — Grafia "Rhuan" × "Ruan" — RESOLVIDO
- Grafia correta confirmada pela equipe: **Ruan**, usada nos novos documentos.
- Registries, `AGENTS.md` e o validador (`EXPECTED_STORY_OWNERS`) contêm "Rhuan" e são preservados como registro histórico; não alterados nesta rodada.

### C4 — Pessoa Idosa em `00_PROJECT_CONTEXT.md`
- O arquivo chama o acesso da Pessoa Idosa de "extensão em formalização"; RF30/US-036 foram aprovados em 2026-09-14 ([AGENTS.md](../../../AGENTS.md) §7).
- **Resolve:** prevalece a aprovação canônica; correção textual, se desejada, em PR próprio.

### C5 — "Seis vistas"
- Na missão, "seis vistas" poderia ser lido como SQL `VIEW`. O SQL não contém `CREATE VIEW`; as seis são diagramas do `.mwb`.
- **Resolve:** usar a terminologia "6 diagramas Workbench" nos documentos finais.

### C6 — Resultados da auditoria M2 e status de correções
- [MATRIZ-VALIDACAO-19-ARTEFATOS.md](../../uml/auditoria-final/MATRIZ-VALIDACAO-19-ARTEFATOS.md) (1 PASS, 18 FAIL) é de **16/10/2026**: fotografia histórica, anterior às correções da M2. Não representa a situação atual comprovada.
- Correções posteriores: [STATUS-CORRECOES-M2.md](../../uml/auditoria-final/STATUS-CORRECOES-M2.md) (16/10, "homologação ainda NÃO aprovada"), Modelagem Geral (27/10) e encerramento operacional de 09/11 no PR #137 (não mesclado), cuja versão de `STATUS-CORRECOES-M2.md` difere da `main`.
- O aceite operacional da equipe **não é** nota nem homologação do professor; homologação acadêmica permanece não comprovada.
- **Resolve:** D4 e, se necessário, reavaliação atual dos 19 artefatos.

## Bloqueios desta rodada

| Bloqueio | Efeito |
|---|---|
| GitLab não consultado | Processos e métricas sem dados; nenhuma tarefa declarada em andamento ou concluída. |
| AVA não consultado | Nenhuma seção pode ser marcada CONFORME COM EVIDÊNCIA. |
| PRs #137/#138 não mesclados | Encerramento M2 e kickoff M3 não são base canônica. |
