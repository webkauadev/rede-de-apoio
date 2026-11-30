# Matriz de Permissões

Esta matriz registra as regras canônicas aprovadas em 2026-09-14 para P03, P05, P06 e RF30/US-036.

| Categoria / papel efetivo | Consultar | Criar registros | Corrigir registro (RN-006) | Administrar rede | Exportar CSV |
|---|---|---|---|---|---|
| Pessoa Idosa | Sim, somente informações autorizadas do próprio cuidado e somente nas superfícies autorizadas | Não | Não | Não | Não |
| Familiar Principal | Sim | Sim, para registros compatíveis com o cuidado | Sim, quando possuir permissão efetiva para produzir o mesmo tipo de registro | Sim, na própria rede | Sim, somente histórico autorizado da Pessoa Idosa selecionada |
| Familiar de Apoio | Sim, conforme vínculo | Sim, somente quando for Plantonista Atual ou possuir responsabilidade operacional explicitamente atribuída | Sim, somente se a condição de escrita para o mesmo tipo de registro estiver satisfeita | Não | Não |
| Familiar de Emergência | Sim, conforme vínculo | Sim, somente quando for Plantonista Atual ou possuir responsabilidade operacional explicitamente atribuída | Sim, somente se a condição de escrita para o mesmo tipo de registro estiver satisfeita | Não | Não |
| Profissional da Saúde | Sim, conforme vínculo e autorização ao recurso | Sim, para registros de saúde do seu domínio enquanto vinculado e autorizado | Sim, para o mesmo tipo de registro de saúde quando mantiver a permissão efetiva correspondente | Não | Não |

## Regras de composição de papéis familiares

- Principal, Apoio e Emergência são papéis acumuláveis de uma mesma categoria **Familiar**.
- A permissão efetiva é a **união das permissões positivas** concedidas pelos papéis acumulados.
- Restrições explícitas de segurança, privacidade, escopo do recurso e condições operacionais prevalecem sobre a união.
- Acumular papéis não elimina uma condição contextual. Ex.: se a operação exige ser Plantonista Atual ou possuir responsabilidade operacional atribuída, essa condição continua obrigatória.
- Não duplicar notificações quando a mesma pessoa se qualificar por mais de um papel.
- Deve existir exatamente um Familiar Principal ativo por rede.

## Correção versionada

- Correção nunca sobrescreve nem apaga o registro original.
- Pode corrigir quem possuir, no momento da correção, permissão efetiva para produzir o mesmo tipo de registro.
- A correção gera novo registro vinculado ao original e preserva autoria, data/hora e histórico.
- Permissão apenas de leitura não concede permissão de correção.

## Exportação CSV

- Na primeira versão, somente o **Familiar Principal** pode exportar CSV.
- A exportação é contextual em T07 e limitada ao histórico autorizado da Pessoa Idosa selecionada.
- Toda exportação deve ser auditada conforme RF29/RNF03.

## Pessoa Idosa

RF30/US-036 estão aprovados canonicamente.

- usa a mesma autenticação do aplicativo;
- acessa somente informações autorizadas do próprio cuidado;
- possui acesso somente leitura;
- não recebe papéis familiares;
- não é Plantonista Atual;
- não cria, corrige, conclui ou altera registros;
- não administra a rede;
- não exporta CSV.

### Whitelist de leitura por tela

A whitelist abaixo é a superfície máxima de UI que pode ser apresentada à Pessoa Idosa. Dentro dessas telas, o backend/controle de acesso continua filtrando para o próprio perfil e para os recursos autorizados por RNF01.

| Tela | Pessoa Idosa | Restrições no modo read-only |
|---|---|---|
| T01 Login | Permitido | Autenticação compartilhada com o restante do app |
| T02 Cadastro | Permitido quando aplicável ao fluxo da própria conta | Não concede papel familiar |
| T03 Home | Leitura | Sem CTA administrativo |
| T04 Calendário | Leitura | Sem criar, trocar ou administrar plantão |
| T05 Detalhamento do Dia | Leitura | Sem ação de escrita |
| T06 Diário | Leitura | Sem Novo Registro e sem Corrigir |
| T07 Histórico | Leitura/detalhe | Sem Corrigir e sem Exportar CSV |
| T08 Medicamentos | Leitura | Sem cadastrar/editar |
| T09 Tarefas | Leitura | Sem criar, atribuir ou concluir |
| T10 Consultas e Recomendações | Leitura | Sem novo registro/anexo de escrita |
| T11 Compromissos | Leitura | Sem criar/editar |
| T12 Perfil da Pessoa Idosa | Leitura do próprio perfil | Sem edição administrativa |
| T13 Rede de Cuidado | Leitura da composição da própria rede | Sem vincular/desvincular/gerenciar papéis/transferir Principal |
| T14 Contatos Importantes | Leitura | Sem adicionar/editar |
| T15 Informações de Emergência | Leitura | Sem edição |
| T16 Preferências de Notificações | Não disponível | Configuração fora do modo estritamente read-only |
| T17 Auditoria | Não disponível | RF30/US-036 não concedem consulta de logs |

### Navegação no modo Pessoa Idosa

- a Navigation Bar continua `Home · Agenda · Diário · Saúde`;
- Configurações não vira uma área separada: quando aberta no contexto Pessoa Idosa, expõe somente T12, T13, T14 e T15;
- T16 e T17 devem ficar ausentes/inacessíveis nesse contexto;
- qualquer tentativa de atingir rota não autorizada deve ser bloqueada e auditada conforme RNF01/RNF03.

## Regras gerais

- Plantonista Atual é condição operacional temporária, não categoria de usuário.
- Profissional da Saúde é categoria independente dos familiares.
- Acesso negado deve ser bloqueado e auditado.

## Restrição V1 complementar homologada

Para **T15 — Informações de Emergência**, a ação de editar é exclusiva do **Familiar Principal vigente** da rede na V1. Familiares Apoio/Emergência, Profissional e Pessoa Idosa consultam somente conforme direito efetivo de leitura, sem inferir edição por terem permissão de criar outros tipos de registro. Demais regras P03/P05/P06 e RN-010 permanecem intactas. Fonte: [ratificação V1](../10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md).

## Matriz por operação — integração candidata (Rodada 4P.2)

> **Integração candidata — Rodada 4P.2 (2026-11-30).** Conteúdo integrado na branch `docs/m3-documentacao-base-20261128` (PR #140, Draft) a partir das decisões D-01–D-19 e DC-01–DC-03 e das regras RC-01–RC-07, **autorizadas individualmente pelo usuário (Kauã Fernandes)**. **Não** é aprovação coletiva da equipe, validação da cliente nem homologação docente; a baseline aprovada acima permanece inalterada. Origem e justificativa: [`entrega/m3-final-2026/DECISOES_E_REGRAS_CANDIDATAS_M3.md`](../../entrega/m3-final-2026/DECISOES_E_REGRAS_CANDIDATAS_M3.md).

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
