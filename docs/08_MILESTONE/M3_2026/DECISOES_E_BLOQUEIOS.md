# Decisões e bloqueios — M3 2026

Registro de 2026-11-28 (base `origin/main` `51bb001`). Cada item informa **o que resolve** a pendência. Nenhum item foi resolvido por suposição.

Responsáveis pela decisão: Kauã Fernandes (aprovação) e ChatGPT (arquitetura/auditoria), salvo indicação.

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
- **Situação:** #137 (encerramento M2, OPEN, não Draft) e #138 (preparação M3, Draft) não estão na `main`. Também abertos: #126 (Draft, auditoria RN/RF/US × tabelas), #127 (correções Figma) e #123 (Draft, código US-003, fora do escopo).
- **Resolve:** revisão humana decidindo, para cada PR, mesclar, manter aberto como referência pendente ou desconsiderar. Até lá, nenhum conteúdo deles é base canônica.

### D5 — Estado atual das 24 issues e métricas do Kanban
- **Situação:** issues #255–#278 informadas como cadastradas em 12/11/2026, sem assignee, `workflow::Backlog`. **PENDENTE DE AUDITORIA**. Nenhuma métrica (Lead Time, Cycle Time, Throughput, WIP) coletada.
- **Resolve:** auditoria do GitLab `fabrica-de-software-i-2026/projeto6` por quem tem acesso, registrando por issue: assignee, labels, milestone, estado, datas de criação/movimentação/fechamento; exportação do board com data da coleta.

### D6 — Diagramas e imagens editáveis
- **Situação:** pranchas UML e telas só existem como editáveis no Figma; não há exportação das pranchas gerais na `main`. Snapshot de telas é de 2026-10-09.
- **Resolve:** decisão sobre formato de entrega (link Figma, exportação PNG/SVG, arquivo `.fig`) e se haverá nova exportação após o PR #127.

### D7 — Cliente, stakeholders e avaliação do cliente
- **Situação:** cliente não identificado no repositório; nenhuma avaliação registrada. O aceite de 27/10/2026 é do solicitante interno.
- **Resolve:** identificação do cliente pela equipe e avaliação real, com data e autoria.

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

### C1 — Papel do GitLab
- [METRICS_SNAPSHOT.md](../METRICS_SNAPSHOT.md) (2026-09-16) diz: "Não há GitLab neste projeto" e trata o GitLab como "tracker legado descartado". [CLAUDE.md](../../../CLAUDE.md) proíbe consultar trackers externos para completar lacunas.
- A missão da M3 define o GitLab institucional como **fonte de comprovação acadêmica do processo**.
- O validador (`scripts/validate_agent_context.py`) só bloqueia "gitlab"/"fslab" em seis arquivos operacionais (AGENTS.md, CLAUDE.md, README.md, dois arquivos de `docs/07_AI_CONTEXT/` e o template de PR); estes documentos de M3 não estão nessa lista.
- **Leitura adotada sem resolver o conflito:** GitHub continua fonte dos requisitos; GitLab só como evidência de processo, nunca para completar requisitos.
- **Resolve:** decisão de Kauã registrando o papel do GitLab na M3. Não alterar os arquivos operacionais nem o validador.

### C2 — Número de tarefas da M3
- PR #138 planeja **16 tarefas candidatas**; a missão informa **24 issues** cadastradas no GitLab.
- **Resolve:** auditoria D5 e decisão sobre qual planejamento vale.

### C3 — Grafia "Rhuan" × "Ruan"
- Registries, `AGENTS.md` e o validador (`EXPECTED_STORY_OWNERS`) usam "Rhuan". Novos documentos usam "Ruan".
- **Resolve:** nada a alterar nesta rodada; se a equipe quiser unificar, exige PR próprio que atualize registries e validador juntos.

### C4 — Pessoa Idosa em `00_PROJECT_CONTEXT.md`
- O arquivo chama o acesso da Pessoa Idosa de "extensão em formalização"; RF30/US-036 foram aprovados em 2026-09-14 ([AGENTS.md](../../../AGENTS.md) §7).
- **Resolve:** prevalece a aprovação canônica; correção textual, se desejada, em PR próprio.

### C5 — "Seis vistas"
- Na missão, "seis vistas" poderia ser lido como SQL `VIEW`. O SQL não contém `CREATE VIEW`; as seis são diagramas do `.mwb`.
- **Resolve:** usar a terminologia "6 diagramas Workbench" nos documentos finais.

### C6 — Status de correções M2
- [STATUS-CORRECOES-M2.md](../../uml/auditoria-final/STATUS-CORRECOES-M2.md) na `main` difere da versão modificada no PR #137.
- **Resolve:** D4.

## Bloqueios desta rodada

| Bloqueio | Efeito |
|---|---|
| GitLab não consultado | Processos e métricas sem dados; nenhuma tarefa declarada em andamento ou concluída. |
| AVA não consultado | Nenhuma seção pode ser marcada CONFORME COM EVIDÊNCIA. |
| PRs #137/#138 não mesclados | Encerramento M2 e kickoff M3 não são base canônica. |
