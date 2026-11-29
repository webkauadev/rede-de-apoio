# Decisões autorizadas e regras candidatas — M3 (Rodada 4P)

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Disciplina:** Fábrica de Software I — IFRO · **Data:** 2026-11-29 · **Base:** branch `docs/m3-documentacao-base-20261128` (PR #140, Draft)

> **Natureza deste documento.** Registra a autorização do usuário (Kauã Fernandes, papel de aprovador neste fluxo de trabalho) sobre as recomendações da pauta D-01–D-19 da Rodada 4O e as regras derivadas dessa autorização.
>
> - **Não** é aprovação coletiva da equipe, homologação docente nem validação da cliente.
> - **Não** altera retroativamente requisitos, User Stories ou critérios aprovados: a baseline continua em `docs/01_REQUIREMENTS/` e no capítulo 13 do [`projeto.md`](projeto.md).
> - As regras abaixo são **candidatas aprovadas pelo usuário**, isoladas das fontes canônicas até que haja autorização específica de integração por PR próprio.

## 1. Registro da autorização

| Item | Registro |
|---|---|
| Data | 2026-11-29 (mensagem da Rodada 4P) |
| Quem autorizou | O usuário, em nome próprio |
| Escopo | Recomendações do ChatGPT para os grupos A (modelagem e regras), B (requisitos e permissões), C (protótipo) e D (documentação) da pauta D-01–D-19, sem ressalvas |
| O que autoriza | Executar as complementações técnicas da Rodada 4P na branch do PR #140 e no arquivo Figma de trabalho `ljFSoPfNcvDgZtdR2sHmti` (páginas novas e isoladas) |
| O que **não** autoriza | Merge; alteração da `main`, do Figma protegido `tcyj2fkTXei2CJbqaRxqCp`, do SQL V1 ou do `.mwb`; qualquer ação no GitLab; integração das regras candidatas às fontes canônicas |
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
| D-02 | Combinar o cancelamento manual pelo solicitante com a invalidação automática das solicitações pendentes | RC-01 e RC-02 (seção 3); MT-01; delta MIG-01 (seção 6) | DC-01 (solicitações pendentes de plantão encerrado pelo horário); integração por PR | Decisão coletiva pendente |
| D-03 | Encerramento temporal **derivado** do intervalo; CONCLUIDO fica como valor físico reservado, sem transição na V1 | RC-03; MT-03 | DC-01 (operações sobre plantão encerrado) | Decisão coletiva pendente |
| D-04 | Encerramento da rede fora do escopo funcional da V1; ENCERRADA fica reservado, sem operação de usuário | RC-04; justificativa no capítulo 17 | — | — |
| D-05 | Cancelamento de tarefa restrito ao contexto de DB-028 | RC-05; MT-02; matriz de permissões | — | — |
| D-06 | Produzir o SQ-IDEM | RC-06 (ordem harmonizada); prancha SQ-IDEM | Integração da harmonização ao documento 33 por PR | Decisão coletiva pendente |
| D-07 | Completar a matriz de permissões por operação, com menor privilégio | Seção 4 | DC-02 e DC-03 (permissões sem fonte suficiente) | Decisão coletiva pendente |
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

### 2.1 Decisões complementares necessárias (não presumidas)

| ID | Questão | Por que não está determinada | Recomendação técnica (não decidida) |
|---|---|---|---|
| DC-01 | O que acontece com um plantão depois do término do intervalo: alterar, cancelar, atribuir, solicitar ou responder troca; e o destino das solicitações ainda pendentes | D-03 torna o encerramento derivado, sem mudança de versão, então a invalidação por versão (RC-02) não alcança esse caso. Nenhuma fonte trata operações sobre plantão passado | Bloquear novas solicitações e respostas depois de `fim_em`; ao avaliar uma solicitação pendente de plantão encerrado, cancelá-la com o motivo "plantão encerrado", na mesma transação da operação que a avaliou; manter alteração e cancelamento de plantão passado proibidos, salvo correção futura aprovada |
| DC-02 | Profissional da Saúde: registrar entrada do tipo `DIARIO` e registrar compromisso | RN-010 concede ao Profissional "registros de saúde do seu domínio". `DIARIO` (rotina) e compromissos não são registros de saúde por definição | Não conceder até decisão; continuar permitindo `SINTOMA` e `INTERCORRENCIA` |
| DC-03 | Familiar de Apoio ou de Emergência: cadastrar medicamento e definir posologia e horários | RN-010 trata de registros; cadastrar o plano de medicação não é registro de cuidado realizado | Não conceder até decisão; continuar permitindo o registro de administração quando for Plantonista Atual ou responsável designado da ocorrência (DB-030) |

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
| Regra proposta | Na **mesma transação** que incrementa a versão do plantão (alteração, atribuição, troca aceita de outra solicitação ou cancelamento), toda solicitação PENDENTE desse plantão com `versaoPlantaoEsperada` diferente da nova versão passa a CANCELADA. O motivo é "invalidada por alteração do plantão" ou "invalidada por cancelamento do plantão"; a autoria é a do comando que alterou o plantão, com marca de origem sistêmica. Sem N01 próprio: a N01 do evento de plantão continua valendo quando aplicável |
| Requisitos | RF09, RF06, RF08 (complemento) |
| US e critérios | US-013: **CC-02** "Uma solicitação cuja versão do plantão deixou de ser válida é invalidada e não pode mais ser aceita nem recusada; quem tentar responder recebe o resultado da invalidação" |
| Permissões | Operação do sistema, sem ator humano |
| Diagramas | MT-01 (TR-5); MT-03 (efeito das transições internas e do cancelamento) |
| Telas | E07-INV, resultado de resposta a uma solicitação invalidada (protótipo candidato) |
| Impacto físico | MIG-01 (motivo e origem); nenhuma mudança no CHECK |
| Testes | Alterar plantão com solicitação pendente → CANCELADA (invalidada); responder depois → rejeitado com o resultado "invalidada"; solicitação de outro plantão → não afetada |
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
| Pendente | DC-01 (operações sobre plantão encerrado) |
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
| Natureza | O doc. 33 é "modelo proposto para implementação"; a harmonização **não** altera DB-021 nem DB-032. Integração ao doc. 33 só por PR próprio |
| Não especificado (sem invenção) | Repetição concorrente com o comando EM_ANDAMENTO; reutilização de chave em FALHOU; expiração da chave; canonicalização do payload |
| Diagrama | SQ-IDEM |

### RC-07 — Elegibilidade da troca (D-08)

| Campo | Conteúdo |
|---|---|
| Regra proposta | **Solicitante:** o membro designado como responsável do plantão (`plantao.membro_responsavel_id`), com vínculo ativo na mesma rede. Responsável designado ≠ Plantonista Atual: a solicitação pode ser feita para um plantão **futuro**, antes de a condição existir. **Destinatário:** outro membro com vínculo ativo na mesma rede, Familiar ou Profissional da Saúde (US-011 CA3–CA4), diferente do solicitante. A Pessoa Idosa nunca é elegível (RN-009) |
| Requisitos e US | RF09 · US-012 (**CC-03** "Só o responsável designado do plantão pode solicitar a troca, indicando um destinatário com vínculo ativo na mesma rede") |
| Casos validados | Troca futura: permitida enquanto o plantão estiver AGENDADO e não encerrado (DC-01). Concorrência: RC-01/RC-02 e C-T09. Desligamento do solicitante ou do destinatário: DB-028 exige reatribuir ou cancelar antes do desligamento, e a reatribuição altera a versão → a solicitação é invalidada (RC-02). Conflito de versão: RC-02 |
| Impacto físico | Nenhum: as FKs `fk_troca_solicitante` e `fk_troca_destinatario` já exigem membro da mesma rede; a regra "solicitante = responsável" é invariante de aplicação |

**Contagem:** a baseline continua com **125 critérios aprovados**; há **3 critérios candidatos** (CC-01 a CC-03), não integrados.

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
| O-02 | Criar, alterar e cancelar plantão (US-008) | Sim | Não | Não | Não | Versão esperada (DEC-S03); nova versão dispara RC-02; plantão encerrado: DC-01 | D-07; MP "administrar rede" |
| O-03 | Atribuir responsável ao plantão (US-011) | Sim | Não | Não | Não | Responsável com vínculo ativo, Familiar ou Profissional (US-011 CA3–CA4) | D-07; US-011 |
| O-04 | Solicitar troca (US-012) | Cond. | Cond. | Cond. | Não | Só o responsável **designado** do plantão (RC-07); plantão AGENDADO e não encerrado | D-08 |
| O-05 | Aceitar ou recusar troca (US-013) | Cond. | Cond. | Cond. | Não | Só o destinatário; status PENDENTE e versão válida, revalidados atomicamente | D-08; DB-006; SQ-02 |
| O-06 | Invalidar solicitação | — | — | — | — | Sistema, dentro da transação que altera o plantão (RC-02) | D-02 |
| O-07 | Cancelar solicitação de troca | Cond. | Cond. | Cond. | Não | Só o solicitante; status PENDENTE | D-02 (RC-01) |
| O-08 | Criar e atribuir tarefa (US-024) | Sim | Não | Não | Não | Responsável opcional (DB-007) e, se informado, com vínculo ativo | D-07 |
| O-09 | Concluir tarefa (US-025) | Sim | Cond. | Cond. | Não | FA/FE e PS: só quando forem o responsável atribuído da tarefa; conclusão única, sem reabertura (DB-007, DB-032) | US-025 ("usuário responsável"); RN-010 |
| O-10 | Cancelar tarefa | Cond. | Não | Não | Não | Só dentro do desligamento de membro (US-006, DB-028) | D-05 |
| O-11 | Registrar compromisso (US-023) | Sim | Cond. | **Pendente** (DC-02) | Não | FA/FE: Plantonista Atual ou responsabilidade atribuída | RN-010 |
| O-12 | Cadastrar medicamento (US-017) | Sim | **Pendente** (DC-03) | Cond. | Não | PS: vinculado e autorizado ao recurso | RN-010; MP |
| O-13 | Definir posologia e horários (US-018) | Sim | **Pendente** (DC-03) | Cond. | Não | PS: vinculado e autorizado; sem dose ou intervalo automático (DB-010); DST explícito (DB-033) | RN-010; DB-010 |
| O-14 | Registrar administração (US-019) | Sim | Cond. | Cond. | Não | FA/FE: Plantonista Atual ou responsável designado da ocorrência (DB-030); PS: autorizado ao recurso; fato realizado (DB-011) | RN-010; DB-030 |
| O-15 | Registrar diário `DIARIO` (US-015) | Sim | Cond. | **Pendente** (DC-02) | Não | FA/FE: Plantonista Atual ou responsabilidade atribuída | RN-010 |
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
- As três permissões sem fonte suficiente ficam **não concedidas e pendentes** (DC-02, DC-03).

## 5. Correções do protótipo candidato (D-09, D-13)

Executadas na página "M3 — Protótipo Candidato · Rodada 4P" do arquivo de trabalho. A versão de origem (página `Fluxo Final — CORREÇÕES AUDITORIA` desse arquivo) foi preservada. Detalhes, Node IDs e testes estruturais: [`projeto.md`, seção 15.7](projeto.md#157-protótipo-candidato--rodada-4p).

## 6. Delta físico proposto (não aplicado)

**MIG-01 — Metadados de encerramento da solicitação de troca** (RC-01, RC-02):

| Item | Proposta |
|---|---|
| Motivo | CANCELADA reúne três causas (cancelada pelo solicitante, invalidada por alteração do plantão, invalidada por cancelamento do plantão). Sem metadados, a distinção só existiria na auditoria. Reutilizar `respondido_por_membro_id` e `respondida_em` misturaria cancelamento com resposta |
| Colunas candidatas | `motivo_encerramento VARCHAR(32) NULL` com CHECK (`CANCELADA_SOLICITANTE`, `INVALIDADA_ALTERACAO`, `INVALIDADA_CANCELAMENTO`); `cancelada_por_membro_id BIGINT UNSIGNED NULL` (NULL quando a origem é sistêmica); `cancelada_em DATETIME(6) NULL`; CHECK de coerência: os três campos só preenchidos com `status = 'CANCELADA'` |
| FK candidata | `(rede_id, cancelada_por_membro_id)` → `membro_rede (rede_id, membro_id)`, no padrão de `fk_troca_respondente` |
| Artefatos a reconciliar depois | SQL V1 (congelado: nova versão), `.mwb`, `estrutura_fisica.json`, dicionário físico, recorte DB-B, capítulo 16 e a revisão das FKs (de 79 para 80) |
| Situação | **Proposta isolada**: SQL V1 e Workbench não foram alterados |

**Sem delta:** RC-03 (CONCLUIDO reservado), RC-04 (ENCERRADA reservado), RC-05, RC-06 e RC-07.
