# Características dos Requisitos — Rede de Apoio a Cuidadores de Idosos

**Disciplina:** Fábrica de Software I — IFRO · **Entrega:** Milestone 3 (Final), 2026
**Equipe:** David, Ruan, Henrique e Kauã Fernandes
**Versão:** em elaboração, 2026-11-28 (Rodada 3B)

> **Análise documental, não homologação.** Este documento avalia como os requisitos canônicos estão **escritos e vinculados** nas fontes do repositório. Ele não testa o produto, não aprova requisitos e não substitui a validação da cliente ou do professor. Nenhum requisito, User Story ou critério de aceite foi alterado.

## Sumário

1. [Objetivo e escopo da análise](#1-objetivo-e-escopo-da-análise)
2. [Referências e metodologia](#2-referências-e-metodologia)
3. [Definição das oito características](#3-definição-das-oito-características)
4. [Evidências documentais disponíveis](#4-evidências-documentais-disponíveis)
5. [Matriz de qualidade dos 30 RF e 3 RNF](#5-matriz-de-qualidade-dos-30-rf-e-3-rnf)
6. [Relação das 36 US com rastreabilidade e verificabilidade](#6-relação-das-36-us-com-rastreabilidade-e-verificabilidade)
7. [Ressalvas e ambiguidades identificadas](#7-ressalvas-e-ambiguidades-identificadas)
8. [Pendências de priorização e estabilidade](#8-pendências-de-priorização-e-estabilidade)
9. [Recomendações de revisão humana](#9-recomendações-de-revisão-humana)
10. [Conclusão limitada às evidências](#10-conclusão-limitada-às-evidências)

## 1. Objetivo e escopo da análise

Avaliar a qualidade documental dos requisitos do projeto segundo as oito características indicadas pela equipe: correção, precisão, completude, consistência, priorização, verificabilidade, modificabilidade e rastreabilidade.

- **Escopo:** 30 requisitos funcionais (RF01–RF30), 3 não funcionais (RNF01–RNF03), 36 User Stories (US-001–US-036) e seus 125 critérios de aceite aprovados.
- **Fora do escopo:** execução de testes, validação com a cliente, conformidade legal (LGPD), comportamento do aplicativo e dados do GitLab.
- O texto integral dos itens está nos [capítulos 11–13 do projeto](projeto.md#11-requisitos-funcionais) e **não** é repetido aqui.

## 2. Referências e metodologia

**Fontes canônicas consultadas:**

- [REQUIREMENTS_INDEX.yaml](../../docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml): RF e RNF.
- [USER_STORIES_INDEX.yaml](../../docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml): User Stories.
- [ACCEPTANCE_CRITERIA.yaml](../../docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml): registro da aprovação (P01/#73, 2026-09-15).
- [ACCEPTANCE_CRITERIA_DRAFT.yaml](../../docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA_DRAFT.yaml): textos dos critérios. É o snapshot `8cdb03f` apontado pela aprovação; o conteúdo atual é idêntico.

**Referência conceitual:** as oito características seguem o modelo de documentação fornecido pela equipe, que adota as boas práticas da IEEE 830-1998 para especificação de requisitos. O modelo não está versionado neste repositório.

**Método:**

1. **Verificações automáticas** sobre os YAML: contagens, unicidade de identificadores, rastreabilidade nos dois sentidos, origem única, telas, critérios e correspondência das issues com o registro de aprovação.
2. **Leitura dirigida** das 33 descrições de RF/RNF e dos critérios das US ligadas a termos amplos.
3. **Classificação** de cada requisito em cada característica, com uma das quatro categorias abaixo.

| Código | Categoria | Uso |
|---|---|---|
| VD | `VERIFICADO DOCUMENTALMENTE` | A propriedade pode ser constatada nas fontes versionadas. Não significa teste nem aprovação. |
| RI | `RESSALVA IDENTIFICADA` | Há um ponto concreto de dúvida, descrito na [seção 7](#7-ressalvas-e-ambiguidades-identificadas). |
| PE | `PENDENTE DE EVIDÊNCIA` | A propriedade depende de evidência ou decisão humana inexistente nas fontes. |
| NA | `NÃO APLICÁVEL — JUSTIFICADO` | A característica não se aplica ao item, com justificativa. |

**Limite:** critérios de aceite existentes são evidência de **especificação** verificável, não de testes executados.

## 3. Definição das oito características

| Característica | Definição adotada | Como foi avaliada aqui |
|---|---|---|
| Correção | O requisito expressa uma necessidade real da cliente e dos usuários. | Não pode ser constatada só por documentos: depende da validação com a cliente. Por isso é **PE** em todos os itens. |
| Precisão | O texto tem uma única interpretação. | Leitura dirigida em busca de termos amplos sem definição no próprio requisito ou nos critérios. |
| Completude | O item tem as informações necessárias para ser entendido e verificado. | Presença de descrição, issue, responsável, status e US com critérios (ou transversalidade justificada); cobertura dos elementos da descrição pelos critérios. |
| Consistência | O item não contradiz outros requisitos, histórias ou decisões registradas. | Comparação entre descrição, enunciados e critérios das US vinculadas, e com as decisões V1 citadas no [capítulo 4 do projeto](projeto.md#4-concepção-do-sistema). |
| Priorização | O item tem importância relativa definida. | As fontes não registram prioridade. Por isso é **PE** em todos os itens (D8). |
| Verificabilidade | Existe forma objetiva de confirmar o atendimento. | Comportamento observável e critérios de aceite aprovados associados. |
| Modificabilidade | O item pode ser alterado de forma localizada, sem ambiguidade de versão. | Identificador único, uma entrada canônica no YAML e uma issue própria. |
| Rastreabilidade | Há vínculos nos dois sentidos com a origem e com os artefatos derivados. | Verificação automática requisito ↔ US ↔ critérios ↔ telas. |

## 4. Evidências documentais disponíveis

Resultado das verificações automáticas sobre as fontes canônicas:

| Verificação | Resultado |
|---|---|
| Requisitos funcionais / não funcionais / User Stories | 30 / 3 / 36, sem identificadores duplicados |
| Vínculos requisito → US e US → origem | 36 e 36; os dois conjuntos são **idênticos** (rastreabilidade bidirecional sem divergência) |
| US com exatamente um requisito de origem válido | 36/36 |
| US com critérios aprovados | 36/36; 125 critérios, com issue idêntica entre índice de US e registro de aprovação |
| US com telas registradas | 34/36; 48 vínculos US → tela, cobrindo T01–T17 |
| US sem telas registradas | US-012, US-013: a chave `screens` não existe nessas entradas, que registram apenas `elements` (E06 e E07) |
| Requisitos sem US própria | RF13, RNF03, ambos com status `canonical_transversal` |
| US que citam RF13 nas referências do snapshot | US-015, US-019, US-021, US-022 |
| US que citam RNF03 nas referências do snapshot | US-033, US-035, US-036 |
| Prioridade ou estabilidade registradas | Nenhuma |

## 5. Matriz de qualidade dos 30 RF e 3 RNF

Legenda: **VD** verificado documentalmente · **RI** ressalva identificada (código da [seção 7](#7-ressalvas-e-ambiguidades-identificadas)) · **PE** pendente de evidência · **NA** não aplicável — justificado. Critérios contados pelas US vinculadas.

| Req. | Correção | Precisão | Completude | Consistência | Priorização | Verificabilidade | Modificabilidade | Rastreabilidade | US / critérios |
|---|---|---|---|---|---|---|---|---|---|
| RF01 | PE | RI (Q01) | VD | VD | PE | VD | VD | VD | US-001 / 3 |
| RF02 | PE | VD | VD | VD | PE | VD | VD | VD | US-002 / 3 |
| RF03 | PE | VD | VD | VD | PE | VD | VD | VD | US-003, US-004 / 6 |
| RF04 | PE | VD | VD | VD | PE | VD | VD | VD | US-005, US-006 / 6 |
| RF05 | PE | VD | VD | VD | PE | VD | VD | VD | US-007 / 4 |
| RF06 | PE | VD | VD | VD | PE | VD | VD | VD | US-008 / 4 |
| RF07 | PE | VD | VD | VD | PE | VD | VD | VD | US-009, US-010 / 6 |
| RF08 | PE | VD | VD | VD | PE | VD | VD | VD | US-011 / 4 |
| RF09 | PE | RI (Q02) | VD | RI (Q02) | PE | VD | VD | VD | US-012, US-013 / 6 |
| RF10 | PE | VD | VD | VD | PE | VD | VD | VD | US-014 / 4 |
| RF11 | PE | VD | VD | VD | PE | VD | VD | VD | US-015 / 4 |
| RF12 | PE | VD | VD | VD | PE | VD | VD | VD | US-016 / 3 |
| RF13 | PE | RI (Q03) | VD | VD | PE | RI (Q03) | VD | VD | transversal; citado por US-015, US-019, US-021, US-022 / 0 |
| RF14 | PE | VD | VD | VD | PE | VD | VD | VD | US-017 / 3 |
| RF15 | PE | VD | VD | VD | PE | VD | VD | VD | US-018 / 3 |
| RF16 | PE | VD | RI (Q04) | VD | PE | RI (Q04) | VD | VD | US-019 / 4 |
| RF17 | PE | VD | VD | RI (Q05) | PE | VD | VD | VD | US-020 / 4 |
| RF18 | PE | VD | VD | VD | PE | VD | VD | VD | US-021 / 4 |
| RF19 | PE | VD | VD | VD | PE | VD | VD | VD | US-022 / 3 |
| RF20 | PE | VD | VD | VD | PE | VD | VD | VD | US-023 / 3 |
| RF21 | PE | VD | VD | VD | PE | VD | VD | VD | US-024, US-025 / 7 |
| RF22 | PE | VD | VD | VD | PE | VD | VD | VD | US-026 / 3 |
| RF23 | PE | VD | VD | VD | PE | VD | VD | VD | US-027 / 3 |
| RF24 | PE | RI (Q06) | VD | VD | PE | RI (Q06) | VD | VD | US-028 / 3 |
| RF25 | PE | RI (Q07) | VD | VD | PE | VD | VD | VD | US-029 / 4 |
| RF26 | PE | VD | VD | VD | PE | VD | VD | VD | US-030 / 4 |
| RF27 | PE | VD | VD | VD | PE | VD | VD | VD | US-031 / 3 |
| RF28 | PE | VD | VD | VD | PE | VD | VD | VD | US-032 / 4 |
| RF29 | PE | RI (Q08) | VD | RI (Q08) | PE | VD | VD | VD | US-033 / 4 |
| RF30 | PE | VD | VD | VD | PE | VD | VD | VD | US-036 / 5 |
| RNF01 | PE | VD | VD | VD | PE | VD | VD | VD | US-035 / 4 |
| RNF02 | PE | VD | VD | VD | PE | VD | VD | VD | US-034 / 4 |
| RNF03 | PE | RI (Q03) | VD | VD | PE | RI (Q03) | VD | VD | transversal; citado por US-033, US-035, US-036 / 0 |

**Justificativas comuns:**

- **Correção — PE (todos):** o status canônico registra a aceitação do requisito no GitHub, mas não comprova que ele corresponde à necessidade da cliente. Isso exige validação com a cliente Giulia, ainda não registrada.
- **Priorização — PE (todos):** nenhuma prioridade está registrada nas fontes ([seção 8](#8-pendências-de-priorização-e-estabilidade), D8).
- **Completude — VD:** cada item tem descrição, issue, responsável e status. Os não transversais têm US com critérios aprovados; RF13 e RNF03 justificam a ausência de US própria pela transversalidade declarada no próprio texto.
- **Modificabilidade — VD (todos):** identificador único, entrada própria no YAML e issue própria. Há cópias derivadas (issues, `projeto.md`), o que exige propagar qualquer alteração futura a partir do YAML canônico.
- **Rastreabilidade — VD (todos):** vínculos bidirecionais confirmados; os transversais são rastreados pelas referências do snapshot dos critérios, sem virar origem.
- **Verificabilidade — VD:** há comportamento observável e critérios aprovados associados. Isso é especificação verificável, não resultado de teste.

**Totais:** 15 marcações RI em 9 requisitos; 66 marcações PE (correção e priorização em todos os 33 itens); nenhuma marcação NA.

## 6. Relação das 36 US com rastreabilidade e verificabilidade

Rastreabilidade: origem única válida, issue e critérios aprovados. Telas: campo `screens` do índice. Verificabilidade: critérios aprovados com comportamento observável.

| US | Origem | Issue | Telas registradas | Critérios | Rastreabilidade | Vínculo com telas | Verificabilidade |
|---|---|---|---|---|---|---|---|
| US-001 | RF01 | #37 | T02 | 3 | VD | VD | VD |
| US-002 | RF02 | #38 | T01 | 3 | VD | VD | VD |
| US-003 | RF03 | #39 | T12 | 3 | VD | VD | VD |
| US-004 | RF03 | #40 | T12 | 3 | VD | VD | VD |
| US-005 | RF04 | #41 | T13 | 3 | VD | VD | VD |
| US-006 | RF04 | #42 | T13 | 3 | VD | VD | VD |
| US-007 | RF05 | #43 | T13 | 4 | VD | VD | VD |
| US-008 | RF06 | #44 | T04 | 4 | VD | VD | VD |
| US-009 | RF07 | #45 | T04, T03 | 3 | VD | VD | VD |
| US-010 | RF07 | #46 | T05 | 3 | VD | VD | VD |
| US-011 | RF08 | #47 | T04, T13 | 4 | VD | VD | VD |
| US-012 | RF09 | #48 | — | 3 | VD | PE — sem `screens` no índice (registra `E06`) | VD |
| US-013 | RF09 | #49 | — | 3 | VD | PE — sem `screens` no índice (registra `E07`) | VD |
| US-014 | RF10 | #50 | T04 | 4 | VD | VD | VD |
| US-015 | RF11 | #51 | T06 | 4 | VD | VD | VD |
| US-016 | RF12 | #52 | T07 | 3 | VD | VD | VD |
| US-017 | RF14 | #53 | T08 | 3 | VD | VD | VD |
| US-018 | RF15 | #54 | T08 | 3 | VD | VD | VD |
| US-019 | RF16 | #55 | T08, T05 | 4 | VD | VD | RI (Q04) |
| US-020 | RF17 | #56 | T03, T08, T09 | 4 | VD | RI (Q09) — destino T05 nos critérios, fora de `screens` | RI (Q05) |
| US-021 | RF18 | #57 | T06, T05 | 4 | VD | VD | VD |
| US-022 | RF19 | #58 | T10 | 3 | VD | VD | VD |
| US-023 | RF20 | #59 | T11, T05 | 3 | VD | VD | VD |
| US-024 | RF21 | #60 | T09 | 4 | VD | VD | VD |
| US-025 | RF21 | #61 | T09, T05 | 3 | VD | VD | VD |
| US-026 | RF22 | #62 | T14 | 3 | VD | VD | VD |
| US-027 | RF23 | #63 | T06, T10 | 3 | VD | VD | VD |
| US-028 | RF24 | #64 | T15 | 3 | VD | VD | VD |
| US-029 | RF25 | #65 | T03 | 4 | VD | RI (Q09) — destino T05/T07 nos critérios, fora de `screens` | VD |
| US-030 | RF26 | #66 | T03, T05, T09 | 4 | VD | VD | VD |
| US-031 | RF27 | #67 | T16 | 3 | VD | VD | VD |
| US-032 | RF28 | #68 | T07 | 4 | VD | VD | VD |
| US-033 | RF29 | #69 | T17 | 4 | VD | VD | RI (Q08) |
| US-034 | RNF02 | #70 | T06, T07 | 4 | VD | VD | VD |
| US-035 | RNF01 | #71 | T17 | 4 | VD | VD | VD |
| US-036 | RF30 | #72 | T01, T02, T12 | 5 | VD | VD | VD |

**Cobertura:**

- 36/36 US com origem única e critérios aprovados.
- 34/36 US com tela registrada.
- Vínculos pendentes: US-012 e US-013, sem tela no índice. **Nenhum vínculo foi inferido.**

## 7. Ressalvas e ambiguidades identificadas

Cada ressalva cita o texto que a motiva, explica a dúvida e sugere o que esclarecer. **Nenhum requisito ou critério foi modificado.** As ressalvas são pontos de revisão, não defeitos confirmados.

| Código | Itens | Base textual | Dúvida concreta | O que esclarecer |
|---|---|---|---|---|
| Q01 | RF01 | RF01 permite o cadastro de conta "para usuários autorizados", e os critérios de US-001 repetem "usuário autorizado". | O requisito não diz quem ou o que autoriza um usuário a se cadastrar antes de existir conta. | Indicar a fonte da autorização (por exemplo, a decisão V1 sobre convites, se aplicável) por referência explícita. |
| Q02 | RF09 | RF09 fala em "troca de plantões entre usuários elegíveis"; US-012 e US-013 tratam de "troca de uma responsabilidade de plantão" entre usuário vinculado e usuário envolvido. | "Elegíveis" não é definido. "Troca de plantões entre usuários" admite a leitura de permuta bilateral, enquanto as histórias descrevem a reorganização de uma responsabilidade. | Definir quem é elegível e confirmar, por referência às decisões V1, se a troca é de responsável de um plantão ou permuta entre dois plantões. |
| Q03 | RF13, RNF03 | RF13: "Todo registro relevante deve identificar autor e data/hora". RNF03: "Operações relevantes produzem trilha de auditoria". | "Relevante" não é enumerado nos requisitos. Sem US própria, a verificação depende dos critérios das US que os citam (RF13: US-015, US-019, US-021, US-022; RNF03: US-033, US-035, US-036). | Listar, por referência às regras de auditoria, quais registros e operações são "relevantes", ou declarar que o conjunto é o coberto pelas US citadas. |
| Q04 | RF16 | RF16 inclui "executor e horário real quando aplicável"; os critérios de US-019 garantem "autoria e data/hora" do registro. | Executor (quem administrou) e autor (quem registrou) podem ser pessoas diferentes, e o horário real da administração pode diferir da data/hora do registro. "Quando aplicável" não define a condição. | Confirmar se executor e horário real são exigidos e em quais casos, e se os critérios atuais os cobrem. |
| Q05 | RF17 | RF17 e US-020 determinam o envio a "o usuário que estiver ocupando a condição de Plantonista Atual" (singular). As decisões V1 resumidas no capítulo 4 do projeto admitem plantões sobrepostos, cada um com um responsável. | Com plantões simultâneos pode haver mais de um Plantonista Atual. O texto não diz se todos recebem N02 ou só o responsável pelo cuidado programado. | Esclarecer o destinatário de N02 quando houver sobreposição de plantões. |
| Q06 | RF24 | RF24: "consultar **rapidamente** informações importantes em situação de emergência". | "Rapidamente" não é mensurável, e os critérios de US-028 não definem tempo ou número de passos. | Definir uma medida observável (por exemplo, número máximo de interações a partir de T03) ou declarar que "rapidamente" é uma diretriz de design, não um critério. |
| Q07 | RF25 | RF25: "Familiar Principal obrigatório; demais elegíveis configuráveis". | "Demais elegíveis" não é definido no requisito. Os critérios de US-029 repetem o termo. | Indicar, por referência às regras de notificação, quem são os elegíveis para N03. |
| Q08 | RF29 | RF29: "consultar o log de auditoria **conforme permissão**"; US-033 tem como ator "Familiar Principal autorizado". | O requisito sugere acesso por permissão (possivelmente mais de um perfil); a história e os critérios tratam apenas do Familiar Principal. | Confirmar, por referência à matriz de permissões, se só o Familiar Principal consulta T17. |
| Q09 | US-020, US-029 | Nos critérios, a navegação de N02 abre T05 (US-020) e a de N03 abre T05 ou T07 (US-029). O campo `screens` registra T03, T08, T09 (US-020) e T03 (US-029). | O índice não define se `screens` lista as superfícies onde a história ocorre ou também os destinos de navegação. Não é contradição confirmada, mas impede usar o campo como cobertura completa de telas. | Definir a semântica do campo `screens` antes de montar a matriz de rastreabilidade do [capítulo 22](projeto.md#22-matrizes-de-rastreabilidade). |

**Observação (não é ressalva de qualidade):** quatro US têm responsável diferente do responsável pelo seu requisito de origem:

- RF07 (Ruan) → US-010 (Henrique)
- RF11 (David) → US-015 (Kauã)
- RF12 (David) → US-016 (Henrique)
- RF19 (Ruan) → US-022 (Henrique)

As duas atribuições estão registradas separadamente nas fontes e foram mantidas. Cabe à equipe confirmar se a divisão é intencional.

## 8. Pendências de priorização e estabilidade

**Pendência D8:** os requisitos canônicos não têm prioridade nem estabilidade atribuídas. **Nenhuma classificação foi atribuída nesta análise.** Ela depende de decisão expressa de Kauã, registrada no GitHub.

**Escalas recomendadas pelo modelo acadêmico:**

| Prioridade | Significado |
|---|---|
| Essencial | Sem o requisito, o sistema não cumpre seu objetivo; deve estar na primeira versão. |
| Condicional | Agrega valor relevante, mas o sistema é aceitável sem ele. |
| Opcional | Desejável; pode ser adiado sem prejuízo ao objetivo. |

| Estabilidade | Significado |
|---|---|
| Alta | Baixa probabilidade de mudança. |
| Média | Pode mudar com o refinamento do projeto. |
| Baixa | Depende de decisões ainda abertas ou de validação externa. |

**Método proposto para futura classificação pela equipe:**

1. Validar o conjunto RF/RNF com a cliente (Giulia), registrando a data e a forma da validação.
2. Classificar a prioridade usando critérios explícitos: dependência funcional (por exemplo, autenticação e rede como pré-requisitos), risco de segurança e privacidade (RNF01–RNF03) e valor declarado pela cliente.
3. Classificar a estabilidade usando as ressalvas da [seção 7](#7-ressalvas-e-ambiguidades-identificadas) e as decisões ainda abertas: itens com ressalva tendem a ter estabilidade menor até serem esclarecidos.
4. Registrar a decisão em issue do GitHub e, só depois, acrescentar os campos ao `REQUIREMENTS_INDEX.yaml` por PR próprio, com revisão humana.
5. Propagar a classificação para o `projeto.md` a partir da fonte canônica.

## 9. Recomendações de revisão humana

| # | Recomendação | Responsável sugerido |
|---|---|---|
| 1 | Validar o conjunto de requisitos com a cliente (correção). | Equipe, com a cliente Giulia |
| 2 | Decidir sobre prioridade e estabilidade (D8). | Kauã |
| 3 | Responder às ressalvas Q01–Q08, mantendo o texto aprovado ou abrindo decisão explícita no GitHub para alterá-lo. | Responsáveis pelos requisitos |
| 4 | Definir a semântica do campo `screens` (Q09) e decidir como registrar US-012/US-013 (que têm `E06`/`E07`). | Equipe |
| 5 | Confirmar a divisão de responsáveis entre RF e US nos quatro casos listados na [seção 7](#7-ressalvas-e-ambiguidades-identificadas). | Equipe |
| 6 | Revisar esta análise antes de usá-la como base da apresentação. | Revisor indicado pela equipe |

## 10. Conclusão limitada às evidências

- **Estrutura documental:** os 33 requisitos e as 36 User Stories têm identificadores únicos, issue própria e status registrado. A rastreabilidade requisito ↔ US é bidirecional e sem divergência. Cada US tem exatamente uma origem e critérios de aceite aprovados (125 no total).
- **Ressalvas:** 9 requisitos têm ressalvas de precisão, consistência, completude ou verificabilidade (Q01–Q08), e as US-020 e US-029 têm uma ressalva sobre o campo `screens` (Q09). Nenhuma foi tratada como defeito confirmado, e nenhuma justifica alterar o texto aprovado sem decisão da equipe.
- **Fora do que os documentos podem demonstrar:** a correção (validação com a cliente), a priorização e a estabilidade (D8) e qualquer resultado de teste.
- **Limite:** esta análise **não** é aprovação, teste nem homologação dos requisitos ou do produto.
