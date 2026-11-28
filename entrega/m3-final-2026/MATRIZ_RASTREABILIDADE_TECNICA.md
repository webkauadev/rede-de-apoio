# Matriz de rastreabilidade técnica — V1

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Entrega:** Milestone 3 (Final), 2026 · **Rodada:** 4J (2026-11-28)

> **Natureza:** consolidação de vínculos já registrados em fontes versionadas. **Não** cria requisito, caso de uso, classe, regra ou critério, e **não** promove o PR #126 a fonte canônica. Complementa o [capítulo 22](projeto.md#22-matrizes-de-rastreabilidade) e o [dicionário físico](DICIONARIO_DE_DADOS_V1.md).

## 1. Classificação dos vínculos

| Classificação | Significado |
|---|---|
| **DOCUMENTADA** | Uma fonte versionada do repositório declara o vínculo explicitamente. Não significa homologação. |
| **DOCUMENTADA POR GRUPO** | A fonte declara o vínculo para um grupo de US, casos e classes, não item a item. |
| **ANALÍTICA** | Vínculo da análise do PR #126 (Draft, não mesclado), conferido nesta rodada contra as fontes vigentes. |
| **CANDIDATA** | Correspondência plausível que exige decisão ou validação; não é usada como vínculo. |
| **NÃO APLICÁVEL** | A fonte declara que o elemento não entra naquela camada. |
| **LACUNA** | Nenhuma fonte consultada sustenta o vínculo. |

## 2. Fontes e conferência do PR #126

| Camada | Fonte | Classificação |
|---|---|---|
| US → requisito de origem, telas | [USER_STORIES_INDEX.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml) | Canônica |
| US → caso de uso | Contratos UC-01/02/03, via [seção 22.2](projeto.md#222-matriz-direta-us--requisito--telaestado--caso-de-uso) | DOCUMENTADA |
| US/caso → classe | [00-matriz-rastreabilidade.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/00-matriz-rastreabilidade.md) (especificação UML da M2) | DOCUMENTADA POR GRUPO |
| Classe → tabela | Coluna "Evidência" de [CL-01](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-A-pessoas-rede/CL-01.md), [CL-02](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-B-organizacao/CL-02.md) e [CL-03](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/dominio-C-registros/CL-03.md); exclusões em [00-mapeamento-eer.md](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/especificacao-para-figma/00-mapeamento-eer.md) | DOCUMENTADA / NÃO APLICÁVEL |
| Requisito/US → tabela; RN e DB-xxx → tabela | [PR #126](https://github.com/webkauadev/rede-de-apoio/pull/126) @ `2808cf9`: `MATRIZ_RASTREABILIDADE.json`, `MATRIZ_RF_RNF_US_TABELAS.md`, `AUDITORIA_REGRAS_NEGOCIO.md` | ANALÍTICA |
| Tela → componente | `screen_component_discovery` de [COMPONENT_MAP.yaml](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/04_DESIGN_SYSTEM/COMPONENT_MAP.yaml) | DOCUMENTADA (semântica; a própria fonte manda inspecionar o frame atual para IDs exatos) |

**Conferência do PR #126 nesta rodada:**

- **Base:** o PR foi feito sobre `4712047` (13/10/2026). Requisitos, regras de negócio, decisões V1 e o SQL consolidado **não mudaram** entre essa base e a `main` atual (`git diff` vazio), então os vínculos não estão defasados.
- **Requisito → US:** os 33 requisitos do PR têm exatamente as US de origem do índice canônico (0 divergências). RF13 e RNF03 continuam sem US de origem.
- **Tabelas citadas:** todas existem entre as 34 do SQL.
- **Constraints citadas nos mecanismos das 38 decisões DB-xxx:** 7 decisões citam constraints, todas existentes no SQL; 0 citam nomes inexistentes.
- **Limite:** "Tabelas relacionadas não significam que toda US esteja implementada" (o próprio PR). A matriz requisito → tabela é **justificativa de persistência**, não prova de comportamento.

## 3. Matriz por User Story (36 IDs oficiais)

| US | Origem | Telas | Caso de uso / nota sistêmica (DOCUMENTADA) | Classes do grupo (DOCUMENTADA POR GRUPO) | Tabelas do requisito de origem (ANALÍTICA) |
|---|---|---|---|---|---|
| US-001 | RF01 | T02 | U-01 | C-A01 `Usuario` | `usuario`, `convite_cadastro_cuidador`, `cadastro_rate_limit`, `auditoria` |
| US-002 | RF02 | T01 | U-02 | C-A01 `Usuario` | `usuario`, `sessao_usuario`, `login_rate_limit`, `auditoria` |
| US-003 | RF03 | T12 | U-03 | C-A02 `PessoaIdosa`, C-A03 `RedeCuidado`, C-A04 `MembroRede`, C-A05 `AtribuicaoPapelFamiliar` | `pessoa_idosa`, `usuario`, `rede_cuidado`, `auditoria` |
| US-004 | RF03 | T12 | U-04 | C-A02 `PessoaIdosa`, C-A03 `RedeCuidado`, C-A04 `MembroRede`, C-A05 `AtribuicaoPapelFamiliar` | `pessoa_idosa`, `usuario`, `rede_cuidado`, `auditoria` |
| US-005 | RF04 | T13 | U-05 | C-A02 `PessoaIdosa`, C-A03 `RedeCuidado`, C-A04 `MembroRede`, C-A05 `AtribuicaoPapelFamiliar` | `rede_cuidado`, `membro_rede`, `atribuicao_papel_familiar`, `auditoria` |
| US-006 | RF04 | T13 | U-06 | C-A02 `PessoaIdosa`, C-A03 `RedeCuidado`, C-A04 `MembroRede`, C-A05 `AtribuicaoPapelFamiliar` | `rede_cuidado`, `membro_rede`, `atribuicao_papel_familiar`, `auditoria` |
| US-007 | RF05 | T13 | U-07, U-08 | C-A02 `PessoaIdosa`, C-A03 `RedeCuidado`, C-A04 `MembroRede`, C-A05 `AtribuicaoPapelFamiliar` | `membro_rede`, `atribuicao_papel_familiar` |
| US-008 | RF06 | T04 | U-12 | C-B01 `Plantao`, C-B02 `SolicitacaoTrocaPlantao` | `plantao`, `historico_plantao` |
| US-009 | RF07 | T04, T03 | U-13 | C-B01 `Plantao`, C-B02 `SolicitacaoTrocaPlantao` | `plantao`, `tarefa`, `ocorrencia_programada`, `compromisso`, `registro_cuidado`, `administracao_medicamento` |
| US-010 | RF07 | T05 | U-14 | C-B01 `Plantao`, C-B02 `SolicitacaoTrocaPlantao` | `plantao`, `tarefa`, `ocorrencia_programada`, `compromisso`, `registro_cuidado`, `administracao_medicamento` |
| US-011 | RF08 | T04, T13 | U-15 | C-B01 `Plantao`, C-B02 `SolicitacaoTrocaPlantao` | `plantao`, `membro_rede` |
| US-012 | RF09 | — | U-16 | C-B01 `Plantao`, C-B02 `SolicitacaoTrocaPlantao` | `solicitacao_troca_plantao`, `plantao`, `historico_plantao` |
| US-013 | RF09 | — | U-17 | C-B01 `Plantao`, C-B02 `SolicitacaoTrocaPlantao` | `solicitacao_troca_plantao`, `plantao`, `historico_plantao` |
| US-014 | RF10 | T04 | Nota UC-02/NT-01 (N01) | C-B01 `Plantao`, C-B02 `SolicitacaoTrocaPlantao` | `plantao`, `historico_plantao`, `entrega_tecnica_notificacao` |
| US-015 | RF11 | T06 | U-22 | C-C01 `RegistroCuidado`, C-C02 `CorrecaoRegistro` | `registro_cuidado`, `usuario` |
| US-016 | RF12 | T07 | U-23 | C-C01 `RegistroCuidado`, C-C02 `CorrecaoRegistro` | `registro_cuidado`, `correcao_registro_cuidado`, `consulta`, `administracao_medicamento` |
| US-017 | RF14 | T08 | U-24 | C-C03 `Medicamento`, C-C04 `RegimeMedicamento`, C-C05 `HorarioRegime`, C-C06 `OcorrenciaProgramada`, C-C07 `AdministracaoMedicamento` | `medicamento` |
| US-018 | RF15 | T08 | U-25 | C-C03 `Medicamento`, C-C04 `RegimeMedicamento`, C-C05 `HorarioRegime`, C-C06 `OcorrenciaProgramada`, C-C07 `AdministracaoMedicamento` | `regime_medicamento`, `horario_regime`, `ocorrencia_programada` |
| US-019 | RF16 | T08, T05 | U-26 | C-C03 `Medicamento`, C-C04 `RegimeMedicamento`, C-C05 `HorarioRegime`, C-C06 `OcorrenciaProgramada`, C-C07 `AdministracaoMedicamento` | `administracao_medicamento`, `ocorrencia_programada` |
| US-020 | RF17 | T03, T08, T09 | Nota UC-03/NT-01 (N02) | C-C03 `Medicamento`, C-C04 `RegimeMedicamento`, C-C05 `HorarioRegime`, C-C06 `OcorrenciaProgramada`, C-C07 `AdministracaoMedicamento` | `ocorrencia_programada`, `plantao`, `membro_rede`, `entrega_tecnica_notificacao` |
| US-021 | RF18 | T06, T05 | U-28 | C-C01 `RegistroCuidado`, C-C02 `CorrecaoRegistro` | `registro_cuidado` |
| US-022 | RF19 | T10 | U-29 | C-C08 `Consulta`, C-C09 `Recomendacao`, C-C10 `Anexo` | `consulta`, `recomendacao` |
| US-023 | RF20 | T11, T05 | U-19 | C-B03 `Tarefa`, C-B04 `ConclusaoTarefa`, C-B05 `Compromisso` | `compromisso` |
| US-024 | RF21 | T09 | U-20 | C-B03 `Tarefa`, C-B04 `ConclusaoTarefa`, C-B05 `Compromisso` | `tarefa`, `conclusao_tarefa`, `ocorrencia_programada` |
| US-025 | RF21 | T09, T05 | U-21 | C-B03 `Tarefa`, C-B04 `ConclusaoTarefa`, C-B05 `Compromisso` | `tarefa`, `conclusao_tarefa`, `ocorrencia_programada` |
| US-026 | RF22 | T14 | U-09 | C-A06 `ContatoImportante`, C-A07 `InformacaoEmergencia` | `contato_importante` |
| US-027 | RF23 | T06, T10 | U-30 | C-C08 `Consulta`, C-C09 `Recomendacao`, C-C10 `Anexo` | `anexo`, `registro_cuidado`, `consulta`, `administracao_medicamento` |
| US-028 | RF24 | T15 | U-10 | C-A06 `ContatoImportante`, C-A07 `InformacaoEmergencia` | `informacao_emergencia` |
| US-029 | RF25 | T03 | Nota UC-03/NT-02 (N03) | C-C11 `Auditoria` | `entrega_tecnica_notificacao`, `preferencia_notificacao`, `registro_cuidado`, `administracao_medicamento`, `conclusao_tarefa` |
| US-030 | RF26 | T03, T05, T09 | Nota UC-03/NT-03 (N04) | C-C11 `Auditoria` | `ocorrencia_programada`, `entrega_tecnica_notificacao`, `preferencia_notificacao` |
| US-031 | RF27 | T16 | U-33 | C-C11 `Auditoria` | `preferencia_notificacao` |
| US-032 | RF28 | T07 | U-34 | C-C11 `Auditoria` | `auditoria`, `registro_cuidado`, `correcao_registro_cuidado` |
| US-033 | RF29 | T17 | U-35 | C-C11 `Auditoria` | `auditoria` |
| US-034 | RNF02 | T06, T07 | U-36 | C-C11 `Auditoria` | `registro_cuidado`, `correcao_registro_cuidado`, `consulta`, `correcao_consulta`, `administracao_medicamento`, `correcao_administracao_medicamento` |
| US-035 | RNF01 | T17 | Nota UC-03/NT-04 (Bloqueio/auditoria (RNF01)) | C-C11 `Auditoria` | `usuario`, `membro_rede`, `atribuicao_papel_familiar`, `auditoria` |
| US-036 | RF30 | T01, T02, T12 | U-02, U-10, U-11, U-23 | C-A06 `ContatoImportante`, C-A07 `InformacaoEmergencia` | `usuario`, `pessoa_idosa`, `habilitacao_acesso_idoso`, `membro_rede`, `auditoria` |

**Leitura:** a coluna de classes repete as classes do grupo da fonte; ela **não** afirma que cada US use todas as classes do grupo. US-036 aparece no grupo de C-A06/C-A07 porque a fonte agrupa RF22/RF24/RF30; o acesso da Pessoa Idosa usa também `Usuario` e `PessoaIdosa` (CL01-R01), vínculo que a fonte registra na relação, não no grupo.

## 4. Classe → tabela

A especificação UML cita, para cada classe, a tabela em que ela se apoia. Isso **não** é correspondência 1:1: o CL-0x omite PK/FK, autor técnico e campos de armazenamento (00-mapeamento-eer), e várias tabelas não têm classe.

| Classe | Diagrama | Situação da fonte | Tabela citada | Evidência na fonte |
|---|---|---|---|---|
| C-A01 `Usuario` | CL-01 | PRONTA PARA VALIDAÇÃO | `usuario` | RF01/RF02/RF30; `usuario`. |
| C-A02 `PessoaIdosa` | CL-01 | PRONTA PARA VALIDAÇÃO | `pessoa_idosa` | RF03/RF30; `pessoa_idosa`. |
| C-A03 `RedeCuidado` | CL-01 | PRONTA PARA VALIDAÇÃO | `rede_cuidado` | RF03/RF04; V1 DB-001/002; `rede_cuidado`. |
| C-A04 `MembroRede` | CL-01 | PRONTA PARA VALIDAÇÃO | `membro_rede` | RF04/RN-004; `membro_rede`. |
| C-A05 `AtribuicaoPapelFamiliar` | CL-01 | PRONTA PARA VALIDAÇÃO | `atribuicao_papel_familiar` | RF05/RN-001/RN-002; `atribuicao_papel_familiar`. |
| C-A06 `ContatoImportante` | CL-01 | PRONTA PARA VALIDAÇÃO | `contato_importante` | RF22/US-026; `contato_importante`. |
| C-A07 `InformacaoEmergencia` | CL-01 | PRONTA PARA VALIDAÇÃO | `informacao_emergencia` | RF24; V1 DB-012/019; `informacao_emergencia`. |
| C-B01 `Plantao` | CL-02 | PRONTA PARA VALIDAÇÃO | `plantao` | RF06/RF08; `plantao`. |
| C-B02 `SolicitacaoTrocaPlantao` | CL-02 | PRONTA PARA VALIDAÇÃO | `solicitacao_troca_plantao` | RF09; V1 DB-006; `solicitacao_troca_plantao`. |
| C-B03 `Tarefa` | CL-02 | PRONTA PARA VALIDAÇÃO | `tarefa` | RF21/US-024/025; `tarefa`. |
| C-B04 `ConclusaoTarefa` | CL-02 | PRONTA PARA VALIDAÇÃO | `conclusao_tarefa` | US-025; V1 DB-007/032; `conclusao_tarefa`. |
| C-B05 `Compromisso` | CL-02 | PRONTA PARA VALIDAÇÃO | `compromisso` | RF20/US-023; `compromisso`. |
| C-B06 `MembroRede` | CL-02 | PRONTA PARA VALIDAÇÃO | — (referência a CL-01) | CL-01/RN-003. |
| C-C01 `RegistroCuidado` | CL-03 | PRONTA PARA VALIDAÇÃO | `registro_cuidado` | RF11/RF18/RNF02; `registro_cuidado`. |
| C-C02 `CorrecaoRegistro` | CL-03 | PRONTA PARA VALIDAÇÃO | `correcao_registro_cuidado` | RN-006/US-034; `correcao_registro_cuidado`. |
| C-C03 `Medicamento` | CL-03 | PRONTA PARA VALIDAÇÃO | `medicamento` | RF14; `medicamento`. |
| C-C04 `RegimeMedicamento` | CL-03 | PRONTA PARA VALIDAÇÃO | `regime_medicamento` | RF15; `regime_medicamento`. |
| C-C05 `HorarioRegime` | CL-03 | PRONTA PARA VALIDAÇÃO | `horario_regime` | RF15/V1 DB-010/015; `horario_regime`. |
| C-C06 `OcorrenciaProgramada` | CL-03 | PRONTA PARA VALIDAÇÃO | `ocorrencia_programada` | RF17/RF26; `ocorrencia_programada`. |
| C-C07 `AdministracaoMedicamento` | CL-03 | PRONTA PARA VALIDAÇÃO | `administracao_medicamento` | RF16/RNF02; `administracao_medicamento`. |
| C-C08 `Consulta` | CL-03 | PRONTA PARA VALIDAÇÃO | `consulta` | RF19/RNF02; `consulta`. |
| C-C09 `Recomendacao` | CL-03 | PRONTA PARA VALIDAÇÃO | `recomendacao` | RF19; `recomendacao`. |
| C-C10 `Anexo` | CL-03 | PRONTA PARA VALIDAÇÃO | `anexo` | RF23; `anexo`. |
| C-C11 `Auditoria` | CL-03 | PRONTA PARA VALIDAÇÃO | `auditoria` | RF29/RNF03; `auditoria`. |

### Tabelas sem classe

A UML desta disciplina é esboço seletivo para comunicação (material "UML — Modelagem do Sistema", ver [seção 17.1](projeto.md#171-como-ler-as-evidências-uml-capítulos-1720)). Ausência de classe de domínio não é ausência de tabela física, e nenhuma classe é criada só para cobrir o SQL.

| Tabela | Classificação | Motivo |
|---|---|---|
| `cadastro_rate_limit` | NÃO APLICÁVEL | rate limit fora do CL-01 |
| `convite_cadastro_cuidador` | NÃO APLICÁVEL | CL-01 não reproduz convites (00-mapeamento-eer) |
| `correcao_administracao_medicamento` | LACUNA | Correção tipada; sem classe própria no CL-03 |
| `correcao_consulta` | LACUNA | Correção tipada; o CL-03 mostra só a operação `criarCorrecao()` em `Consulta` |
| `entrega_tecnica_notificacao` | NÃO APLICÁVEL | "entrega técnica/outbox não é Central de Notificações nem classe de domínio" |
| `habilitacao_acesso_idoso` | LACUNA | Ativação da conta da Pessoa Idosa; nenhuma classe a cita |
| `historico_plantao` | NÃO APLICÁVEL | CL-02 não mostra histórico técnico |
| `idempotencia_comando` | NÃO APLICÁVEL | CL-02 não mostra idempotência |
| `login_rate_limit` | NÃO APLICÁVEL | rate limit fora do CL-01 |
| `preferencia_notificacao` | LACUNA | Preferências N03/N04 (US-031); nenhuma classe a cita |
| `sessao_usuario` | NÃO APLICÁVEL | CL-01 não reproduz sessão |

## 5. Tabela → requisitos (reversa, ANALÍTICA)

| Tabela | Classe (DOCUMENTADA) | Requisitos que a citam no PR #126 |
|---|---|---|
| `administracao_medicamento` | C-C07 `AdministracaoMedicamento` | RF07, RF12, RF13, RF16, RF23, RF25, RNF02 |
| `anexo` | C-C10 `Anexo` | RF23 |
| `atribuicao_papel_familiar` | C-A05 `AtribuicaoPapelFamiliar` | RF04, RF05, RNF01 |
| `auditoria` | C-C11 `Auditoria` | RF01, RF02, RF03, RF04, RF13, RF28, RF29, RF30, RNF01, RNF03 |
| `cadastro_rate_limit` | — | RF01 |
| `compromisso` | C-B05 `Compromisso` | RF07, RF20 |
| `conclusao_tarefa` | C-B04 `ConclusaoTarefa` | RF13, RF21, RF25 |
| `consulta` | C-C08 `Consulta` | RF12, RF13, RF19, RF23, RNF02 |
| `contato_importante` | C-A06 `ContatoImportante` | RF22 |
| `convite_cadastro_cuidador` | — | RF01 |
| `correcao_administracao_medicamento` | — | RNF02 |
| `correcao_consulta` | — | RNF02 |
| `correcao_registro_cuidado` | C-C02 `CorrecaoRegistro` | RF12, RF28, RNF02 |
| `entrega_tecnica_notificacao` | — | RF10, RF17, RF25, RF26 |
| `habilitacao_acesso_idoso` | — | RF30 |
| `historico_plantao` | — | RF06, RF09, RF10 |
| `horario_regime` | C-C05 `HorarioRegime` | RF15 |
| `idempotencia_comando` | — | — |
| `informacao_emergencia` | C-A07 `InformacaoEmergencia` | RF24 |
| `login_rate_limit` | — | RF02 |
| `medicamento` | C-C03 `Medicamento` | RF14 |
| `membro_rede` | C-A04 `MembroRede` | RF04, RF05, RF08, RF17, RF30, RNF01 |
| `ocorrencia_programada` | C-C06 `OcorrenciaProgramada` | RF07, RF15, RF16, RF17, RF21, RF26 |
| `pessoa_idosa` | C-A02 `PessoaIdosa` | RF03, RF30 |
| `plantao` | C-B01 `Plantao` | RF06, RF07, RF08, RF09, RF10, RF17 |
| `preferencia_notificacao` | — | RF25, RF26, RF27 |
| `recomendacao` | C-C09 `Recomendacao` | RF19 |
| `rede_cuidado` | C-A03 `RedeCuidado` | RF03, RF04, RNF03 |
| `regime_medicamento` | C-C04 `RegimeMedicamento` | RF15 |
| `registro_cuidado` | C-C01 `RegistroCuidado` | RF07, RF11, RF12, RF13, RF18, RF23, RF25, RF28, RNF02 |
| `sessao_usuario` | — | RF02 |
| `solicitacao_troca_plantao` | C-B02 `SolicitacaoTrocaPlantao` | RF09 |
| `tarefa` | C-B03 `Tarefa` | RF07, RF21 |
| `usuario` | C-A01 `Usuario` | RF01, RF02, RF03, RF11, RF30, RNF01, RNF03 |

## 6. Regras de negócio → tabelas e garantia estrutural (ANALÍTICA)

A coluna "Constraints citadas" lista os nomes que o PR #126 cita como garantia; cada um foi conferido no SQL. A natureza da garantia é a classificação do PR: o DDL cobre parte da regra, e o restante depende da aplicação.

| Regra | Tabelas | Constraints citadas (conferidas no SQL) | Natureza da garantia |
|---|---|---|---|
| RN-001 | `rede_cuidado`, `membro_rede`, `atribuicao_papel_familiar` | `uq_papel_principal_rede` | SQL parcial + transação |
| RN-002 | `membro_rede`, `atribuicao_papel_familiar`, `entrega_tecnica_notificacao` | — | SQL parcial + autorização |
| RN-003 | `plantao`, `membro_rede`, `historico_plantao` | — | SQL parcial + consulta temporal |
| RN-004 | `usuario`, `membro_rede`, `atribuicao_papel_familiar`, `rede_cuidado` | — | SQL parcial + transação |
| RN-005 | `registro_cuidado`, `consulta`, `administracao_medicamento`, `correcao_registro_cuidado`, `correcao_consulta`, `correcao_administracao_medicamento` | — | Modelo físico + segurança operacional |
| RN-006 | `registro_cuidado`, `consulta`, `administracao_medicamento`, `correcao_registro_cuidado`, `correcao_consulta`, `correcao_administracao_medicamento`, `usuario` | — | SQL parcial + serviço |
| RN-007 | `usuario`, `pessoa_idosa`, `rede_cuidado`, `membro_rede`, `registro_cuidado`, `consulta`, `administracao_medicamento`, `anexo`, `auditoria` | — | SQL parcial + autorização/LGPD |
| RN-008 | `auditoria`, `usuario`, `pessoa_idosa`, `rede_cuidado` | — | Tabela de suporte + serviços |
| RN-009 | `usuario`, `pessoa_idosa`, `habilitacao_acesso_idoso`, `membro_rede`, `atribuicao_papel_familiar`, `auditoria` | — | SQL parcial + autorização |
| RN-010 | `usuario`, `membro_rede`, `atribuicao_papel_familiar`, `plantao`, `tarefa`, `registro_cuidado`, `consulta`, `administracao_medicamento`, `auditoria` | — | Serviço de autorização |
| RN-011 | `registro_cuidado`, `correcao_registro_cuidado`, `consulta`, `administracao_medicamento`, `atribuicao_papel_familiar`, `auditoria` | — | Operação de aplicação + auditoria |

## 7. Tela → componente

| Tela | Componentes semânticos observados | Situação da fonte |
|---|---|---|
| T01 | `input`, `button` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T02 | `input`, `button` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T03 | `card`, `badge`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T04 | `button`, `date_picker`, `card`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T05 | `card`, `badge`, `skeleton`, `empty_state`, `care_record_card`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T06 | `t06_header_person`, `care_record_card`, `button`, `select`, `textarea`, `date_picker`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T07 | `care_record_card`, `button`, `skeleton`, `empty_state`, `toast`, `local_subnav_diary`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T08 | `input`, `button`, `card`, `empty_state` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T09 | `button`, `card`, `skeleton`, `empty_state`, `local_subnav_health`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T10 | `button`, `card`, `input`, `textarea`, `skeleton`, `empty_state`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T11 | `button`, `card`, `input`, `date_picker`, `skeleton`, `empty_state`, `local_subnav_health`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T12 | `button`, `input`, `card`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T13 | `button`, `card`, `dialog`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T14 | `button`, `input`, `card`, `skeleton`, `empty_state`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T15 | `card`, `skeleton`, `empty_state`, `bottom_navigation` | `semantic_mapped`; IDs de instância: `inspect_current_frame` |
| T16 | `switch`, `toast`, `local_subnav_control_privacy` | `migrated_semantic_mapped`; IDs de instância: `inspect_migrated_frame` |
| T17 | `card`, `skeleton`, `empty_state`, `local_subnav_control_privacy` | `migrated_semantic_mapped`; IDs de instância: `inspect_migrated_frame` |

## 8. Cobertura e lacunas

| Elo | Cobertura | Classificação |
|---|---|---|
| US → requisito de origem | 36/36 | Canônica |
| US → caso de uso ou nota sistêmica | 36/36 | DOCUMENTADA (seção 22.2) |
| US → classe | 36/36 por grupo | DOCUMENTADA POR GRUPO; não há vínculo item a item |
| Classe → tabela | 23/24 entradas de classe (23 classes distintas; `MembroRede` aparece em CL-01 e CL-02) | DOCUMENTADA |
| Tabela → classe | 23/34 com classe; 7 não aplicáveis; 4 lacunas | DOCUMENTADA / NÃO APLICÁVEL / LACUNA |
| Requisito/US → tabela | 33/33 requisitos com tabela (RF13 e RNF03 como transversais); 36/36 US pelo requisito de origem | ANALÍTICA |
| Tela → componente | 17/17 telas | DOCUMENTADA (semântica) |
| Caso de uso → classe item a item | — | LACUNA: a fonte só agrupa |
| Componente → classe ou tabela | — | LACUNA: nenhuma fonte liga componentes de interface a classes ou tabelas; a FS I não avalia implementação |

**O que continua dependendo de decisão humana:** aprovar ou não a matriz analítica do PR #126 como fonte (L22, L24); decidir se os vínculos por grupo bastam ou se haverá vínculo item a item; decidir as quatro tabelas sem classe (lacunas acima). Nenhum desses vínculos foi promovido nesta rodada.
