# Decisões autorizadas e regras candidatas — M3 (Rodada 4P)

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Disciplina:** Fábrica de Software I — IFRO · **Data:** 2026-11-29 · **Base:** branch `docs/m3-documentacao-base-20261128` (PR #140, Draft)

> **Natureza deste documento.** Registra a autorização do usuário (Kauã Fernandes, papel de aprovador neste fluxo de trabalho) sobre as recomendações da pauta D-01–D-19 da Rodada 4O e as regras derivadas dessa autorização.
>
> - **Não** é aprovação coletiva da equipe, homologação docente nem validação da cliente.
> - **Não** altera retroativamente requisitos, User Stories ou critérios aprovados: a baseline continua em `docs/01_REQUIREMENTS/` e no capítulo 13 do [`projeto.md`](projeto.md).
> - As regras abaixo são **candidatas aprovadas pelo usuário**. Na Rodada 4P.2 foram **integradas como candidatas** às fontes de trabalho, na branch do PR #140 (§7), com aviso em cada destino. A **aprovação coletiva** (revisão e merge do PR) continua pendente; até lá, a `main` mantém só a baseline.

## 1. Registro da autorização

| Item | Registro |
|---|---|
| Data | 2026-11-29 (mensagem da Rodada 4P) |
| Quem autorizou | O usuário, em nome próprio |
| Escopo | Recomendações do ChatGPT para os grupos A (modelagem e regras), B (requisitos e permissões), C (protótipo) e D (documentação) da pauta D-01–D-19, sem ressalvas |
| O que autoriza | Executar as complementações técnicas da Rodada 4P na branch do PR #140 e no arquivo Figma de trabalho `ljFSoPfNcvDgZtdR2sHmti` (páginas novas e isoladas) |
| O que **não** autoriza | Merge; alteração da `main`, do Figma protegido `tcyj2fkTXei2CJbqaRxqCp`, do SQL V1 ou do `.mwb`; qualquer ação no GitLab; integração das regras candidatas às fontes canônicas |
| Autorização complementar (Rodada 4P.1, 2026-11-30) | O usuário aprovou expressamente as recomendações do ChatGPT para DC-01, DC-02 e DC-03 (seção 2.1). As regras derivadas continuam **candidatas** até a integração autorizada às fontes canônicas |
| O que continua pendente | Integração coletiva das regras candidatas; esclarecimentos acadêmicos (pauta G.2 de [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md)); validação e avaliação da cliente; licenciamento |

**Categorias usadas:**
- **Decisão autorizada:** escolha do usuário entre alternativas.
- **Recomendação técnica:** proposta dos agentes, ainda sem escolha.
- **Especificação derivada:** consequência técnica de uma decisão.
- **Decisão coletiva pendente:** depende da equipe.
- **Informação da cliente pendente:** depende da cliente.
- **Esclarecimento acadêmico pendente:** depende do professor.

## 2. Decisões D-01–D-19

| ID | Decisão autorizada | Especificação derivada (onde) | Ainda pendente | Categoria do pendente |
|---|---|---|---|---|
| D-01 | Produzir MT-01 (troca), MT-02 (tarefa), MT-03 (plantão) e MT-04 (anexo); justificar a ausência de máquina para `RedeCuidado` e `Auditoria` | [Revisão técnica, seção 14](REVISAO_TECNICA_UML_E_BANCO_M3.md#14-especificações-finais-da-rodada-4p); pranchas no Figma de trabalho | Leitura das pranchas em projetor (L29) | Decisão coletiva pendente |
| D-02 | Combinar o cancelamento manual pelo solicitante com a invalidação automática das solicitações pendentes | RC-01 e RC-02 (seção 3); MT-01; delta MIG-01 (seção 6) | DC-01 decidida (Rodada 4P.1); integração por PR | Decisão coletiva pendente |
| D-03 | Encerramento temporal **derivado** do intervalo; CONCLUIDO fica como valor físico reservado, sem transição na V1 | RC-03; MT-03 | DC-01 decidida (Rodada 4P.1) | — |
| D-04 | Encerramento da rede fora do escopo funcional da V1; ENCERRADA fica reservado, sem operação de usuário | RC-04; justificativa no capítulo 17 | — | — |
| D-05 | Cancelamento de tarefa restrito ao contexto de DB-028 | RC-05; MT-02; matriz de permissões | — | — |
| D-06 | Produzir o SQ-IDEM | RC-06 (ordem harmonizada); prancha SQ-IDEM | Integração da harmonização ao documento 33 por PR | Decisão coletiva pendente |
| D-07 | Completar a matriz de permissões por operação, com menor privilégio | Seção 4 | — (DC-02 e DC-03 decididas na Rodada 4P.1) | — |
| D-08 | Solicita o responsável **designado** do plantão; destinatário com vínculo ativo na mesma rede e elegível | RC-07; MT-01 | — | — |
| D-09 | Adequar o protótipo às regras canônicas, preservando o modelo físico | Correções no protótipo candidato (seção 5) | Revisão e teste do protótipo candidato | Decisão coletiva pendente |
| D-10 | Manter os requisitos aprovados; registrar as interpretações de Q01, Q03, Q04, Q06, Q07, Q08 e Q09 | [`caracteristicas_requisitos.md`, seção 7](caracteristicas_requisitos.md) | — | — |
| D-11 | Aplicar as soluções documentais da Rodada 4O às lacunas 1–7 da seção 21.5 | [`projeto.md`, seção 21.5](projeto.md#215-lacunas-a-esclarecer-antes-da-especificação-completa) | — | — |
| D-12 | Preparar uma classificação técnica de prioridade (MoSCoW) e de estabilidade, em dimensões separadas | [`caracteristicas_requisitos.md`, seção 8](caracteristicas_requisitos.md) | Validação das classificações pela equipe e pela cliente | Decisão coletiva pendente; informação da cliente pendente |
| D-13 | Versão B (`Fluxo Final — CORREÇÕES AUDITORIA`) como **candidata** à versão definitiva; não mesclar os PRs #127 e #137 | Página "M3 — Protótipo Candidato · Rodada 4P" no Figma de trabalho | Revisão e teste antes de oficializar | Decisão coletiva pendente |
| D-14 | Dicionário preliminar classificado como histórico; `DICIONARIO_DE_DADOS_V1.md` como referência física atual; PR #126 como fonte analítica, sem merge | `projeto.md` 16.5; [`DICIONARIO_DE_DADOS_V1.md`](DICIONARIO_DE_DADOS_V1.md) | — | — |
| D-15 | Aceitar a matriz por grupo, com justificativa individual das 4 tabelas sem classe; sem correspondência artificial classe ↔ tabela | [`MATRIZ_RASTREABILIDADE_TECNICA.md`, seção 4](MATRIZ_RASTREABILIDADE_TECNICA.md#tabelas-sem-classe) | A aceitação da estrutura **não** homologa cada vínculo | — |
| D-16 | Formatos: SQL, `.mwb`, PNG, links editáveis do Figma e SVG quando necessário; PNG não é editável | [`MANIFESTO_ENTREGA_ACADEMICA.md`](MANIFESTO_ENTREGA_ACADEMICA.md) | Confirmação do formato pelo professor (P-05) | Esclarecimento acadêmico pendente |
| D-17 | Não criar licença aberta; a decisão sobre licenciamento segue pendente | — | Titularidade e autorização dos integrantes | Decisão coletiva pendente |
| D-18 | Manter a referência à RFP arquivada, sem republicar o material integral | [`FONTES_ACADEMICAS_AVA_M3.md`](FONTES_ACADEMICAS_AVA_M3.md) | Correspondência com o AVA vigente (P-06) | Esclarecimento acadêmico pendente |
| D-19 | Análise de viabilidade qualitativa e fundamentada, sem inventar dados | Capítulo 9 do `projeto.md` (sem alteração de dados) | Validação da comparação (L15-A); suposições de negócio fornecidas pela equipe (L15-C) | Decisão coletiva pendente |

### 2.1 Decisões complementares DC-01 a DC-03 (autorizadas pelo usuário na Rodada 4P.1)

| ID | Decisão autorizada | Regras e artefatos afetados |
|---|---|---|
| DC-01 | Ao atingir `fim_em`, termina a condição de Plantonista Atual; o plantão encerrado pelo horário **não admite** novas solicitações de troca, aceite, recusa, alteração ordinária nem cancelamento ordinário; as solicitações ainda pendentes são **invalidadas** com motivo próprio (plantão encerrado); o encerramento não comprova cuidados; CONCLUIDO não é persistido na V1; o histórico é preservado | RC-02, RC-03, RC-07; MT-01 (TR-5 com gatilho temporal), MT-03; O-02 a O-07; MIG-01 revisada |
| DC-02 | O Profissional da Saúde **não** registra entradas de diário de rotina (`DIARIO`) nem compromissos genéricos; continua registrando sintomas, intercorrências, consultas, recomendações, medicamentos e administração no domínio autorizado | O-11, O-15 |
| DC-03 | Familiares de Apoio e de Emergência **não** cadastram medicamentos nem definem posologia ou horários do plano; continuam registrando a **administração realizada** quando forem Plantonista Atual ou responsáveis designados da ocorrência (DB-030). Configurar o plano ≠ registrar um fato realizado | O-12, O-13, O-14 |

#### Efetivação da invalidação temporal (DC-01)

| Aspecto | Especificação |
|---|---|
| Garantia lógica (imediata) | A partir de `fim_em`, toda operação de domínio que avalie a solicitação (aceitar, recusar, cancelar) ou o plantão (alterar, atribuir, cancelar, solicitar troca) aplica a guarda `plantão não encerrado` e é **rejeitada**, mesmo que a linha ainda esteja com `status = PENDENTE`. A interface apresenta a solicitação como encerrada pelo mesmo predicado. O bloqueio não depende de nenhuma escrita prévia |
| Efetivação física (proposta técnica) | (1) **Varredura agendada idempotente:** um processo do servidor seleciona solicitações `PENDENTE` de plantões com `fim_em ≤ agora` e, numa transação por solicitação (ou lote), grava `status = CANCELADA` e o motivo de invalidação por encerramento, com origem sistêmica e instante; repetir a varredura não altera linhas já canceladas. (2) **Efetivação oportunista:** a primeira operação que tocar uma solicitação nessa situação grava a mesma transição na sua própria transação antes de rejeitar o comando. Assim, a solicitação fica efetivada mesmo que ninguém acesse o sistema depois do término |
| Distinção explícita | Bloqueio imediato da operação inválida ≠ atualização física já executada do estado. Entre `fim_em` e a efetivação, a linha pode continuar `PENDENTE` no banco, mas é logicamente não respondível |
| Limitações | A frequência da varredura, o mecanismo de agendamento e o tratamento de falhas da rotina **não** estão definidos nas fontes (dependem da implementação). A varredura foi testada só em SQL (teste C2 da MIG-01, idempotente); o agendamento na aplicação não foi implementado nem testado. O registro físico do motivo depende da MIG-01, validada como V1.1 candidata na Rodada 4P.2 (não aplicada à V1) |

## 3. Regras candidatas consolidadas (4P-B)

Cada regra é **candidata aprovada pelo usuário** e não altera os enunciados aprovados. "Critério candidato" (CC) é um complemento proposto, contado separadamente da baseline de **125 critérios aprovados em 36 US**.

### RC-01 — Cancelamento manual de solicitação de troca (D-02)

| Campo | Conteúdo |
|---|---|
| Decisão de origem | D-02 |
| Regra anterior | Nenhuma: o CHECK admite CANCELADA, mas nenhuma fonte define o evento; os documentos 06 e 23 marcavam o cancelamento como pendente |
| Regra proposta | O solicitante (RC-07), com vínculo ativo, pode cancelar a própria solicitação enquanto ela estiver PENDENTE. O estado é revalidado atomicamente; não há guarda de versão do plantão, porque o cancelamento não altera o plantão. Efeito: CANCELADA, com motivo "cancelada pelo solicitante", autor e instante; o plantão não muda; **sem N01**, porque RF10 notifica eventos de plantão, não de pedido; auditoria |
| Requisitos | RF09 (complemento, sem alterar o enunciado) |
| US e critérios | US-012: **CC-01** "O solicitante consegue cancelar a própria solicitação enquanto ela estiver pendente; o plantão não é alterado" |
| Permissões | Seção 4, operação O-07 |
| Casos de uso | U-16 (Solicitar troca): fluxo alternativo candidato "cancelar solicitação" |
| Diagramas | MT-01 (TR-4); SQ-02 sem alteração (o recorte continua solicitar e responder) |
| Telas | E06-P com a ação "Cancelar solicitação" e o resultado E06-C (protótipo candidato) |
| Impacto físico | Registrar motivo, autor e instante sem reutilizar campos de resposta → MIG-01 |
| Testes | Cancelar pendente → CANCELADA; cancelar ACEITA, RECUSADA ou CANCELADA → rejeitado, sem transição; aceite e cancelamento concorrentes → um confirma e o outro recebe o estado atual |

### RC-02 — Invalidação automática de solicitações pendentes (D-02)

| Campo | Conteúdo |
|---|---|
| Decisão de origem | D-02 |
| Regra anterior | O SQ-02 exige versão válida para aceitar e para recusar. Com o plantão em `v+1`, a solicitação ficava PENDENTE sem saída (R4O-10) |
| Regra proposta | Na **mesma transação** que incrementa a versão do plantão (alteração, atribuição, troca aceita de outra solicitação ou cancelamento), toda solicitação PENDENTE desse plantão com `versaoPlantaoEsperada` diferente da nova versão passa a CANCELADA, com motivo "invalidada por alteração do plantão" ou "invalidada por cancelamento do plantão". **Acrescido por DC-01:** ao atingir `fim_em`, as solicitações PENDENTE do plantão passam a CANCELADA com motivo "invalidada por encerramento do plantão", com bloqueio lógico imediato e efetivação física por varredura agendada ou pela primeira operação que as tocar (seção 2.1). Autoria: a do comando que alterou o plantão, com marca de origem sistêmica; no encerramento temporal, só origem sistêmica. Sem N01 próprio |
| Requisitos | RF09, RF06, RF08 (complemento) |
| US e critérios | US-013: **CC-02** "Uma solicitação cuja versão do plantão deixou de ser válida é invalidada e não pode mais ser aceita nem recusada; quem tentar responder recebe o resultado da invalidação" |
| Permissões | Operação do sistema, sem ator humano |
| Diagramas | MT-01 (TR-5); MT-03 (efeito das transições internas e do cancelamento) |
| Telas | E07-INV, resultado de resposta a uma solicitação invalidada (protótipo candidato) |
| Impacto físico | MIG-01 (motivo e origem); nenhuma mudança no CHECK |
| Testes | Alterar plantão com solicitação pendente → CANCELADA (invalidada); responder depois → rejeitado com o resultado "invalidada"; solicitação de outro plantão → não afetada; após `fim_em`, responder ou cancelar → rejeitado imediatamente, e a varredura grava CANCELADA com motivo de encerramento |
| Observação | Um conflito 409 é **resultado de uma operação rejeitada**, não estado. Depois de RC-02, quem responde a uma solicitação invalidada a encontra CANCELADA |

### RC-03 — Encerramento temporal derivado do plantão (D-03)

| Campo | Conteúdo |
|---|---|
| Regra anterior | CONCLUIDO no CHECK, sem evento (R4O-11) |
| Regra proposta | "Encerrado" é uma **condição derivada** (`fim_em ≤ agora ∧ situacao = AGENDADO`), sem transição persistida. CONCLUIDO continua como valor físico **reservado**, sem uso na V1. A condição de Plantonista Atual termina com o intervalo (US-011 CA3). O encerramento **não** comprova cuidados realizados, administração de medicamentos nem conclusão de tarefas (DB-011) |
| Requisitos e US | RF06, RF07, RF08; US-008, US-009, US-011 (sem critério novo) |
| Diagramas | MT-03 sem estado CONCLUIDO; nota "encerrado (derivado)" |
| Telas | T04 já mostra "Encerrado" pelo horário: sem mudança |
| Impacto físico | Nenhum (o valor reservado continua no CHECK) |
| Decidido (DC-01) | Plantão encerrado não admite alteração, atribuição, troca nem cancelamento ordinários; solicitações pendentes são invalidadas (RC-02). Nenhuma transição do plantão é persistida |
| Testes | Plantão com `fim_em` passado e `situacao = AGENDADO` aparece "Encerrado"; ninguém é Plantonista Atual por ele; nenhum registro de histórico é criado pelo simples término |

### RC-04 — Encerramento da rede fora da V1 (D-04)

ENCERRADA continua reservado no CHECK, sem operação de usuário, RF, US ou tela. Não há máquina de estados, porque `RedeCuidado` tem um único estado alcançável na V1 (OPERACIONAL, DB-002). Sem impacto físico.

### RC-05 — Cancelamento de tarefa restrito a DB-028 (D-05)

O cancelamento só ocorre **dentro da transação de desligamento** de membro (US-006), executada pelo Familiar Principal vigente, para as tarefas futuras do membro que não forem reatribuídas (DB-028). Não há cancelamento genérico de tarefa na V1; RF21 e US-024/025 não mudam. Concluir uma tarefa CANCELADA ou cancelar uma CONCLUIDA é rejeitado, porque a tarefa está em estado final. Sem impacto físico.

### RC-06 — Ordem harmonizada da idempotência (D-06)

| Campo | Conteúdo |
|---|---|
| Fontes confrontadas | DB-021; DB-032 ("replay igual retorna resultado"); doc. 33 §3, passos 3–4 (revalidar a autorização e comparar a versão; depois, "repetição do mesmo comando confirmado e payload compatível: retornar resultado anterior"; "tentativa diferente com versão antiga: conflito"); doc. 33 §4, passos 2 e 7; doc. 34 C-T11 e C-T22 |
| Divergência | No §4 do doc. 33, o passo 2 (validar que a tarefa não foi concluída e que a versão confere) vem **antes** do passo 7 (replay). Lida literalmente, essa ordem rejeitaria como JA_CONCLUIDA a repetição legítima de um comando já concluído, porque a própria execução anterior mudou a versão. Isso contradiz DB-032, C-T11 e o §3 do mesmo documento |
| Proposta de harmonização | (1) autenticar; (2) revalidar a **autorização vigente**, antes de revelar qualquer resultado armazenado; (3) procurar a chave (rede, ator, chave): se existe com o mesmo `payload_sha256` e está CONCLUIDO → REPLAY_OK com o resultado mínimo armazenado; se existe com outro hash → CHAVE_REUTILIZADA_INDEVIDAMENTE; (4) só para chave nova: bloquear o recurso e validar estado e versão → JA_CONCLUIDA ou CONFLITO_DESATUALIZADO, ou execução |
| Natureza | O doc. 33 é "modelo proposto para implementação"; a harmonização **não** altera DB-021 nem DB-032. Integrada ao doc. 33 como harmonização candidata na branch do PR #140 (Rodada 4P.2), sem aprovação coletiva |
| Não especificado (sem invenção) | Repetição concorrente com o comando EM_ANDAMENTO; reutilização de chave em FALHOU; expiração da chave; canonicalização do payload |
| Diagrama | SQ-IDEM |

### RC-07 — Elegibilidade da troca (D-08)

| Campo | Conteúdo |
|---|---|
| Regra proposta | **Solicitante:** o membro designado como responsável do plantão (`plantao.membro_responsavel_id`), com vínculo ativo na mesma rede. Responsável designado ≠ Plantonista Atual: a solicitação pode ser feita para um plantão **futuro**, antes de a condição existir. **Destinatário:** outro membro com vínculo ativo na mesma rede, Familiar ou Profissional da Saúde (US-011 CA3–CA4), diferente do solicitante. A Pessoa Idosa nunca é elegível (RN-009) |
| Requisitos e US | RF09 · US-012 (**CC-03** "Só o responsável designado do plantão pode solicitar a troca, indicando um destinatário com vínculo ativo na mesma rede") |
| Casos validados | Troca futura: permitida enquanto o plantão estiver AGENDADO e não encerrado; após `fim_em`, solicitar e responder são bloqueados e as pendentes invalidadas (DC-01). Concorrência: RC-01/RC-02 e C-T09. Desligamento do solicitante ou do destinatário: DB-028 exige reatribuir ou cancelar antes do desligamento, e a reatribuição altera a versão → a solicitação é invalidada (RC-02). Conflito de versão: RC-02 |
| Impacto físico | Nenhum: as FKs `fk_troca_solicitante` e `fk_troca_destinatario` já exigem membro da mesma rede; a regra "solicitante = responsável" é invariante de aplicação |

**Contagem:** a baseline continua com **125 critérios aprovados**; há **3 critérios candidatos** (CC-01 a CC-03), integrados na branch como bloco separado `complementary_criteria` (Rodada 4P.2), fora da baseline e sem aprovação coletiva.

## 4. Matriz de permissões por operação (D-07)

**Fontes:** [matriz canônica de permissões](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/PERMISSIONS_MATRIX.md) (MP), [regras de negócio](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/02_BUSINESS_RULES/BUSINESS_RULES.md) (RN), decisões DB, atores do índice de US e decisões D-05, D-07 e D-08.

**Regras gerais (todas da fonte):**
- Toda operação exige conta autenticada, vínculo ativo na **mesma rede** e episódio vigente (DB-027).
- Negação: bloqueio sem expor dados (RNF01) e auditoria em transação separada (DB-038), com resultado NEGADO.
- Plantonista Atual é condição temporária, não papel (RN-003). Papéis familiares acumulam permissões positivas, preservadas as condições contextuais (RN-002).
- Pessoa Idosa: só leitura do próprio cuidado, dentro da whitelist da MP (RN-009, RF30).

Legenda das colunas: **FP** Familiar Principal vigente · **FA/FE** Familiar de Apoio ou de Emergência · **PS** Profissional da Saúde · **PI** Pessoa Idosa. "Cond." indica condição contextual obrigatória.

| ID | Operação (US) | FP | FA/FE | PS | PI | Condição e restrições | Fonte |
|---|---|---|---|---|---|---|---|
| O-01 | Consultar calendário e dia (US-009, US-010) | Sim | Sim | Sim | Leitura | Só dados autorizados ao ator (US-010 CA2) | MP; RN-009 |
| O-02 | Criar, alterar e cancelar plantão (US-008) | Sim | Não | Não | Não | Versão esperada (DEC-S03); nova versão dispara RC-02; alteração e cancelamento ordinários bloqueados após `fim_em` (DC-01) | D-07; MP "administrar rede"; DC-01 |
| O-03 | Atribuir responsável ao plantão (US-011) | Sim | Não | Não | Não | Responsável com vínculo ativo, Familiar ou Profissional (US-011 CA3–CA4); bloqueado após `fim_em` (DC-01) | D-07; US-011 |
| O-04 | Solicitar troca (US-012) | Cond. | Cond. | Cond. | Não | Só o responsável **designado** do plantão (RC-07); plantão AGENDADO e não encerrado (DC-01) | D-08; DC-01 |
| O-05 | Aceitar ou recusar troca (US-013) | Cond. | Cond. | Cond. | Não | Só o destinatário; status PENDENTE, versão válida e plantão não encerrado, revalidados atomicamente | D-08; DB-006; SQ-02; DC-01 |
| O-06 | Invalidar solicitação | — | — | — | — | Sistema: na transação que altera ou cancela o plantão, ou pelo encerramento temporal (varredura ou primeira operação), RC-02 | D-02; DC-01 |
| O-07 | Cancelar solicitação de troca | Cond. | Cond. | Cond. | Não | Só o solicitante; status PENDENTE e plantão não encerrado | D-02 (RC-01); DC-01 |
| O-08 | Criar e atribuir tarefa (US-024) | Sim | Não | Não | Não | Responsável opcional (DB-007) e, se informado, com vínculo ativo | D-07 |
| O-09 | Concluir tarefa (US-025) | Sim | Cond. | Cond. | Não | FA/FE e PS: só quando forem o responsável atribuído da tarefa; conclusão única, sem reabertura (DB-007, DB-032) | US-025 ("usuário responsável"); RN-010 |
| O-10 | Cancelar tarefa | Cond. | Não | Não | Não | Só dentro do desligamento de membro (US-006, DB-028) | D-05 |
| O-11 | Registrar compromisso (US-023) | Sim | Cond. | Não (DC-02) | Não | FA/FE: Plantonista Atual ou responsabilidade atribuída; PS não registra compromissos genéricos | RN-010; DC-02 |
| O-12 | Cadastrar medicamento (US-017) | Sim | Não (DC-03) | Cond. | Não | PS: vinculado e autorizado ao recurso; FA/FE não configuram o plano | RN-010; MP; DC-03 |
| O-13 | Definir posologia e horários (US-018) | Sim | Não (DC-03) | Cond. | Não | PS: vinculado e autorizado; sem dose ou intervalo automático (DB-010); DST explícito (DB-033) | RN-010; DB-010; DC-03 |
| O-14 | Registrar administração (US-019) | Sim | Cond. | Cond. | Não | FA/FE: Plantonista Atual ou responsável designado da ocorrência (DB-030); PS: autorizado ao recurso; fato realizado (DB-011); permitido a FA/FE mesmo sem configurar o plano (DC-03) | RN-010; DB-030 |
| O-15 | Registrar diário `DIARIO` (US-015) | Sim | Cond. | Não (DC-02) | Não | FA/FE: Plantonista Atual ou responsabilidade atribuída; PS registra no domínio de saúde (O-16), não diário de rotina | RN-010; DC-02 |
| O-16 | Registrar sintoma ou intercorrência (US-021) | Sim | Cond. | Cond. | Não | PS: domínio autorizado | RN-010 |
| O-17 | Registrar consulta ou recomendação (US-022) | Sim | Cond. | Cond. | Não | FA/FE: Plantonista Atual ou responsabilidade atribuída; PS: domínio autorizado | RN-010 |
| O-18 | Anexar documento ou imagem (US-027) | Cond. | Cond. | Cond. | Não | Quem pode criar o registro pai do mesmo tipo; acesso herda a autorização do pai (US-027 CA3; DB-013) | US-027; DB-013 |
| O-19 | Corrigir registro (US-034) | Cond. | Cond. | Cond. | Não | Permissão efetiva atual para produzir o mesmo tipo de registro (RN-006); leitura não concede correção | MP; RN-006 |
| O-20 | Consultar histórico (US-016) | Sim | Sim | Sim | Leitura | Dados autorizados | MP |
| O-21 | Exportar CSV (US-032) | Sim | Não | Não | Não | Histórico autorizado; auditado | RN-011 |
| O-22 | Cadastrar e atualizar perfil da pessoa idosa (US-003, US-004) | Sim | Não | Não | Leitura do próprio perfil | Constituição inicial conforme DB-002 | US-003/004 (ator) |
| O-23 | Vincular, desvincular e gerenciar papéis (US-005–US-007) | Sim | Não | Não | Leitura da composição | 1 Principal ativo (RN-001); DB-028 no desligamento | US-005/006/007 (ator) |
| O-24 | Manter contatos importantes (US-026) | Sim | Não | Não | Leitura | Restrição a FP por menor privilégio: "usuário autorizado" sem fonte de ampliação | D-07 |
| O-25 | Editar ficha de emergência (RF24) | Sim | Não | Não | Não | Exclusivo do FP vigente (restrição V1 da MP; DB-019) | MP; DB-019 |
| O-26 | Consultar ficha de emergência (US-028) | Sim | Sim | Sim | Leitura | Conforme direito efetivo de leitura | MP; DB-019 |
| O-27 | Configurar preferências opcionais (US-031) | Próprias | Próprias | Próprias | Indisponível | Só N03/N04 do próprio usuário; obrigatórias não desligam (RF27) | RF27; MP (T16) |
| O-28 | Consultar auditoria (US-033) | Sim | Não | Não | Indisponível | Interpretação Q08 (D-10) | US-033 (ator); MP (T17) |
| O-29 | Habilitar acesso da Pessoa Idosa (RF30) | Sim | Não | Não | Define a própria senha | Convite de uso único (DB-017); Familiar não define a senha | DB-017; DB-016 |

**Princípios aplicados:**
- Nenhum Familiar de Apoio ou de Emergência recebe poder administrativo (O-02, O-03, O-08, O-23, O-24, O-25).
- Nenhum Profissional da Saúde altera dados de saúde fora do domínio autorizado.
- Preferências pertencem ao próprio usuário.
- As permissões antes sem fonte suficiente foram decididas por DC-02 e DC-03 (Rodada 4P.1): **não concedidas**. Não resta operação sensível pendente na matriz candidata.

## 5. Correções do protótipo candidato (D-09, D-13)

Executadas na página "M3 — Protótipo Candidato · Rodada 4P" do arquivo de trabalho. A versão de origem (página `Fluxo Final — CORREÇÕES AUDITORIA` desse arquivo) foi preservada. Detalhes, Node IDs e testes estruturais: [`projeto.md`, seção 15.7](projeto.md#157-protótipo-candidato--rodada-4p).

## 6. Delta físico — versão física candidata V1.1

**MIG-01 (revisada na Rodada 4P.1) — Metadados de encerramento da solicitação de troca** (RC-01, RC-02, DC-01):

| Item | Proposta |
|---|---|
| Motivo | CANCELADA reúne **quatro** causas: cancelamento pelo solicitante e três invalidações sistêmicas (alteração, cancelamento e encerramento temporal do plantão). Sem metadados, a distinção só existiria na auditoria. Reutilizar `respondido_por_membro_id` e `respondida_em` misturaria encerramento com resposta |
| Colunas candidatas | `encerramento_motivo VARCHAR(32) NULL` com CHECK (`CANCELADA_SOLICITANTE`, `INVALIDADA_ALTERACAO`, `INVALIDADA_CANCELAMENTO`, `INVALIDADA_ENCERRAMENTO`); `encerramento_origem VARCHAR(10) NULL` com CHECK (`HUMANA`, `SISTEMA`); `encerrada_por_membro_id BIGINT UNSIGNED NULL`; `encerrada_por_usuario_id BIGINT UNSIGNED NULL` (autor do comando que alterou ou cancelou o plantão, quando houver); `encerrada_em DATETIME(6) NULL` |
| CHECKs de coerência | (a) `status = 'CANCELADA'` ⇔ `encerramento_motivo`, `encerramento_origem` e `encerrada_em` NOT NULL; (b) `CANCELADA_SOLICITANTE` ⇒ origem `HUMANA` ∧ `encerrada_por_membro_id` NOT NULL (igual ao solicitante, invariante de aplicação); (c) `INVALIDADA_ALTERACAO` e `INVALIDADA_CANCELAMENTO` ⇒ origem `SISTEMA` ∧ `encerrada_por_usuario_id` NOT NULL; (d) `INVALIDADA_ENCERRAMENTO` ⇒ origem `SISTEMA` ∧ autores NULL; (e) status ≠ CANCELADA ⇒ todos NULL |
| FKs candidatas | `(rede_id, encerrada_por_membro_id)` → `membro_rede (rede_id, membro_id)`, no padrão de `fk_troca_respondente`; `encerrada_por_usuario_id` → `usuario (usuario_id)` |
| Artefatos reconciliados | **Rodada 4P.3:** SQL V1.1 (nova versão; V1 congelada), `.mwb` V1.1, extração física V1.1, seis vistas EER V1.1, dicionário (anexo) e capítulo 16 (§16.6). O recorte DB-B está no Figma protegido e continua sendo o recorte V1 histórico |
| Situação | **Rodada 4P.2:** delta produzido e **validado em MySQL 8.0.46 descartável** (20/20 testes de domínio, 2/2 de concorrência), isolado em `entrega/sql-eer/v1-1-candidata-mig01/` (V1.1 candidata: 34 tabelas, 81 FKs, 56 CHECKs). A FK composta do autor membro é redundante com `fk_troca_solicitante` (o CHECK exige igualdade ao solicitante). SQL V1 e `.mwb` V1 inalterados. **Rodada 4P.3:** `.mwb` V1.1 produzido pelo procedimento nativo (Xvfb isolado), com 0 diferenças contra o SQL; MIG-01 revalidada em 8.0.46 e 8.4.11 com comparação da estrutura efetiva e teste da precondição (sem CANCELADAS anteriores) |

**Sem delta:** RC-03 (CONCLUIDO reservado), RC-04 (ENCERRADA reservado), RC-05, RC-06 e RC-07.

## 7. Integração nas fontes de trabalho (Rodada 4P.2)

Integração **rastreável** na branch do PR #140, por autorização individual do usuário. Cada destino traz o aviso "Integração candidata — Rodada 4P.2" e remete a este documento; a baseline aprovada foi preservada (30 RF, 3 RNF, 36 US, 125 critérios).

| Conteúdo | Destino na branch |
|---|---|
| RC-01 a RC-07 e efetivação de DC-01 | `docs/02_BUSINESS_RULES/BUSINESS_RULES.md` (seção final) |
| Matriz por operação O-01 a O-29 (DC-02, DC-03) | `docs/02_BUSINESS_RULES/PERMISSIONS_MATRIX.md` (seção final) |
| CC-01 a CC-03 | `docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml`, bloco `complementary_criteria` (`status: candidate_user_authorized`) |
| Fluxos candidatos de U-16 e U-17 | `docs/uml/especificacao-para-figma/dominio-B-organizacao/UC-02.md` |
| Ordem da idempotência, limites transacionais, cancelamento e invalidação | `docs/09_BANCO_DE_DADOS/33_CONTRATO_CONCORRENCIA_ATOMICA.md` |
| Estados do protótipo candidato | `docs/03_INFORMATION_ARCHITECTURE/SCREEN_STATES.md` |
| Referências UML (MT-01 a MT-04, SQ-IDEM) | `docs/uml/modelagem-geral/README.md` |
| Estrutura física (MIG-01) | `entrega/sql-eer/v1-1-candidata-mig01/` |

**Não integrado nesta rodada:** `REQUIREMENTS_INDEX.yaml` e `USER_STORIES_INDEX.yaml` (nenhum RF ou US muda); `SCREEN_REGISTRY.yaml` e `STATE_MATRIX.yaml` (registros validados por script, mantidos na baseline); issues do GitHub e do GitLab (nenhuma ação externa). O merge segue dependente de revisão humana.
