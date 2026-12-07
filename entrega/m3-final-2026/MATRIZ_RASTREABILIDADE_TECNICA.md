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

**Situação (D-15, Rodada 4P):** as quatro lacunas acima são **aceitas como omissões do esboço seletivo**, com a justificativa individual da coluna "Motivo". Nenhuma classe foi criada para cobrir o SQL.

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
| Caso → requisito (RF/RNF) | 32/32, incluindo U-08 → US-007 → RF05 | DOCUMENTADA, com D-11 para U-08 |
| US → caso de uso ou nota sistêmica | 36/36: **31 com caso de uso** e **5 só com nota sistêmica** (US-014, US-020, US-029, US-030, US-035) | DOCUMENTADA (seção 22.2); ver [9.3](#93-cobertura-de-casos-de-uso-linguagem-corrigida) |
| US → classe | 36/36 por grupo | DOCUMENTADA POR GRUPO; não há vínculo item a item |
| Classe → tabela | 23/24 entradas de classe (23 classes distintas; `MembroRede` aparece em CL-01 e CL-02) | DOCUMENTADA |
| Tabela → classe | 23/34 com classe; 7 não aplicáveis; 4 omissões justificadas | DOCUMENTADA / NÃO APLICÁVEL / OMISSÃO ACEITA (D-15) |
| Requisito/US → tabela | 33/33 requisitos com tabela (RF13 e RNF03 como transversais); 36/36 US pelo requisito de origem | ANALÍTICA |
| Tela → componente | 17/17 telas | DOCUMENTADA (semântica) |
| Caso de uso → classe | Relação por agrupamento, conforme a especificação UML | DOCUMENTADA POR GRUPO (D-15) |
| Tela → atributo | 17/17 telas; 49 informações: 33 correspondem, 2 omissões didáticas, 2 lacunas registradas, 6 parciais, 4 divergências, 1 sem correspondência e 1 sem tela | DIAGNÓSTICO HISTÓRICO (4O), com tratamento por achado na seção 9.4 |
| Componente → classe ou tabela | — | FORA DA GRANULARIDADE ACORDADA: a fonte documenta tela → componente semântico |

**Cobertura documental e granularidade.** D-14 estabelece a procedência das fontes físicas e o caráter analítico das relações do PR #126. D-15 aceita vínculos caso → classe por agrupamento. Das 34 tabelas, 23 têm classe documentada, 7 são não aplicáveis à modelagem de domínio e 4 têm omissão individualmente justificada no esboço seletivo. A tabela preserva a classificação de cada vínculo e o alcance da sua evidência.

**Decisões da Rodada 4P (autorizadas pelo usuário):**
- **D-14:** o PR #126 é usado como **fonte analítica**, sem merge.
- **D-15:** a estrutura por grupo está aceita, com a justificativa individual das 4 tabelas sem classe da seção 4 (`correcao_administracao_medicamento`, `correcao_consulta`, `habilitacao_acesso_idoso`, `preferencia_notificacao`, aceitas como omissões do esboço seletivo) e sem vínculo caso → classe item a item.
- **Rodada 4P.1:** DC-01 a DC-03 decididas (permissões e encerramento temporal) e refletidas na seção 22.11 do `projeto.md`; o protótipo candidato recuperou a cobertura funcional da versão B (984/984 arestas).
- **Limites:** a aceitação da estrutura **não** homologa cada vínculo e preserva a classificação de cada vínculo após a aprovação da equipe. Rastreabilidade dos artefatos da 4P: [`projeto.md`, seção 22.11](projeto.md#2211-rastreabilidade-dos-artefatos-da-rodada-4p).

## 9. Tela → atributo (Rodada 4O)

Responde à pergunta 2 da revisão cruzada do material de aula ("todo dado do wireframe existe como atributo de alguma classe?") e resolve tecnicamente o achado R4N-08 da revisão técnica.

**Fontes:**

- **Telas:** os 17 frames base do Figma `Fluxo Final` (`5926:1014`), lidos em 29/11/2026, sem edição, e conferidos com as exportações do pacote. 13 telas estão em `img/prototipo/atual-2026-11-28/`; T01, T02, T05 e T16 não mudaram desde o snapshot de `img/prototipo/`.
- **Formulários:** os estados de formulário T06, T08, T09, T10 e T11 do snapshot.
- **Fluxos de troca e administração:** os estados E06/E07/E16 da página de correções (versão B).
- **Classes:** catálogos de classes do CL-01, CL-02, CL-03 e do CL-G. As colunas SQL são citadas só como evidência complementar.
- **Requisitos e US:** campo `screens` do índice canônico de User Stories.

**Natureza da informação.** A classificação usa o conceito persistido, a associação ou a coluna pertinente. O esboço seletivo pode omitir atributos cuja persistência está sustentada pelo SQL:

| Natureza | Significado | Exige atributo? |
|---|---|---|
| Persistido | Valor gravado e exibido | Requer base de persistência. Classe ou atributo podem ser omitidos do recorte didático conforme a seção 4 |
| Derivado | Calculado a partir de atributos ou associações (contagem, rótulo temporal, condição) | Não; exige os atributos de origem |
| Contextual | Identifica o contexto (pessoa idosa, rede, usuário) | Não; vem de associação |
| Interface | Navegação, ação, ajuda, rótulo fixo, credencial digitada | Não |
| Fictício | Valor de demonstração (nomes de pessoas, "Medicamento A", "arquivo.pdf") | O valor, não; o campo, sim |

**Situação:** `Corresponde`; `Omissão didática` (o atributo ou associação existe no SQL, mas o recorte do CL não o desenha); `Lacuna registrada` (tabela sem classe já registrada na seção 4); `Parcial`; `Divergência`; `Sem correspondência`.

### 9.1 Matriz

> **Diagnóstico histórico da Rodada 4O (preservado).** As linhas abaixo descrevem o protótipo de referência daquela rodada. A situação atual de cada achado, com a evidência de resolução no protótipo candidato, está na [seção 9.4](#94-situação-atual-dos-achados-rodada-4p4).

| Tela (US) | Informação exibida | Natureza | Classe · atributo | Fonte | Situação |
|---|---|---|---|---|---|
| T01 (US-002, US-036) | E-mail | Persistido | `Usuario.email` | CL-01 C-A01; `usuario.email_normalizado` | Corresponde |
| T01 | Senha | Interface (credencial) | — (autenticação em serviço) | CL-01 C-A01: "sem operação de autenticação na entidade"; `usuario.senha_hash` | Corresponde: segredo fora do modelo de domínio |
| T02 (US-001, US-036) | Nome completo; e-mail | Persistido | `Usuario.nome`; `Usuario.email` | CL-01 C-A01 | Corresponde |
| T02 | Senha; confirmar senha | Interface | — | CL-01 C-A01 | Corresponde |
| T03, T05–T15 | "Clodoaldo Oliveira" no cabeçalho | Contextual | `PessoaIdosa.nome` | CL-01 C-A02 | Corresponde |
| T03 (US-009, US-020, US-029, US-030) | "Plantonista atual · Juliana Ferreira · 10:00–14:00" | Derivado (condição temporária) | `Plantao.inicioEm`, `fimEm` + responsável (CL02-R01) + `Usuario.nome` | CL-02 C-B01; US-011 CA3 | Corresponde: Plantonista Atual não é atributo, como manda a regra |
| T03, T05 | "Próximo cuidado · Hidratação · 12:00 · Programado"; "Aferir pressão arterial · horário previsto 12:00" | Derivado | `OcorrenciaProgramada.previstoEm` + origem `Tarefa.titulo` | CL-03 C-C06; CL-02 C-B03; DB-029 | Corresponde: "Programado" indica ocorrência futura, não status clínico (DB-011) |
| T03, T05, T09 | Tarefa "Separar documentos…", "Pendente", "Responsável: Rafael Lima" | Persistido | `Tarefa.titulo`, `Tarefa.status`; responsável (CL02-R04) | CL-02 C-B03 | Corresponde |
| T03, T05, T11 | Compromisso, data e hora; "Clínica São Lucas" | Persistido | `Compromisso.titulo`, `inicioEm`, `local` | CL-02 C-B05 | Corresponde |
| T03, T05, T06 | Registro "Bebeu um copo de água", hora | Persistido | `RegistroCuidado.descricaoOriginal`, `ocorridoEm` | CL-03 C-C01 | Corresponde |
| T03, T05, T06, T07, T17 | Nome de quem registrou | Persistido (associação) | Autoria → `Usuario.nome` | RF13; FKs `fk_*_autor` (omissões didáticas da revisão das 79 FKs) | Omissão didática |
| T04 (US-008, US-009, US-011, US-014) | Intervalos "06:00–10:00" etc. e responsável | Persistido | `Plantao.inicioEm`, `fimEm`; responsável (CL02-R01) | CL-02 C-B01 | Corresponde |
| T04, T13 | "Familiar Principal", "Familiar de Apoio", "Profissional da Saúde" | Persistido (associação) | `MembroRede.categoria`; `AtribuicaoPapelFamiliar.papel` | CL-01 C-A04/C-A05 | Corresponde |
| T04 | "Encerrado", "PLANTONISTA ATUAL · até 14:00", "Próximo" | Derivado (horário) | `Plantao.inicioEm`, `fimEm` | — | Corresponde: rótulo temporal, **não** `Plantao.situacao` (ver análise da decisão sobre plantão CONCLUIDO na revisão técnica) |
| T04 | Dias da semana, "Hoje", seletor Dia/Semana | Interface | — | — | Corresponde |
| T05 (US-010, US-019, US-021, US-023, US-025, US-030) | "08:05 · Medicação · Concluído · Losartana 50 mg · Administração registrada por Marina Souza · 08:07" | Persistido + derivado | `AdministracaoMedicamento.realizadaEm` (08:05), `registradaEm` (08:07); `Medicamento.nome`, `apresentacao`; "Concluído" deriva da administração vinculada à ocorrência | CL-03 C-C07, C-C03, CL03-R04 | Corresponde: o rótulo não é status clínico (DB-011) |
| T05 | "Sintoma · Relatou leve tontura…" | Persistido | `RegistroCuidado.tipo = SINTOMA`, `descricaoOriginal` | CL-03 C-C01; `ck_registro_tipo` | Corresponde |
| T06 (US-015, US-021, US-027, US-034) | Categorias "Mobilidade", "Alimentação", "Hidratação", "Descanso" | Persistido (esperado) | `RegistroCuidado.tipo: TipoRegistro` | `ck_registro_tipo`: `DIARIO`, `SINTOMA`, `INTERCORRENCIA` | **Divergência** (R4O-01): os rótulos não pertencem ao domínio do atributo |
| T06 | "Hoje · 4 registros", agrupamento por dia | Derivado | `RegistroCuidado.ocorridoEm` | — | Corresponde |
| T06 (formulário) | Categoria; Descrição; Data; Hora | Persistido | `tipo`; `descricaoOriginal`; `ocorridoEm` | CL-03 C-C01 | Corresponde, salvo os valores da categoria (R4O-01) |
| T06, T07 | Aviso "Registros não podem ser editados ou excluídos…", ação "Corrigir" | Interface | Operação `criarCorrecao()` | CL-03 C-C01; RNF02 | Corresponde |
| T07 (US-016, US-032, US-034) | Categoria "Medicação" num registro do diário | Persistido (esperado) | `RegistroCuidado.tipo` | `ck_registro_tipo`; DB-011 (administração é `AdministracaoMedicamento`) | **Divergência** (R4O-01) |
| T07 | "Corrigido", "Ver correção das 11:20" | Derivado | Existência de `CorrecaoRegistro` (CL03-R05) | CL-03 C-C02 | Corresponde |
| T07 | Texto e hora da correção | Persistido | `CorrecaoRegistro.descricaoCorrigida`, `corrigidoEm` | CL-03 C-C02 | Corresponde |
| T07 | "Exportar histórico em CSV" | Interface (ação) | — (exportação auditada → `Auditoria`) | RF28/US-032; RN-011 | Corresponde |
| T08 (US-017, US-018, US-019, US-020) | "Medicamento A/B/C" | Persistido · fictício | `Medicamento.nome` | CL-03 C-C03 | Corresponde |
| T08 | "Comprimido", "Cápsula"; no formulário, "Concentração 50 mg" e "Forma" | Persistido | `Medicamento.apresentacao` (um único atributo) | CL-03 C-C03; `medicamento.apresentacao` | Parcial (R4O-02): dois campos de tela para um atributo |
| T08 | "Uso contínuo" (campo "Observação" do formulário) | Persistido (esperado) | — | CL-03 C-C03 e SQL `medicamento` sem observação | **Sem correspondência** (R4O-02) |
| T08 | Posologia e horários (US-018) | Persistido (esperado) | `RegimeMedicamento.posologiaTextual`; `HorarioRegime.horaLocal` | CL-03 C-C04/C-C05 | **Sem tela** (R4O-03): nenhuma exportação mostra posologia ou horários |
| T09 (US-020, US-024, US-025, US-030) | "Concluído · concluída às 09:10" | Persistido | `Tarefa.status = CONCLUIDA`; `ConclusaoTarefa.concluidaEm` | CL-02 C-B03/C-B04 | Corresponde |
| T09 | Grupos "Hoje" e "Amanhã" | Derivado | `Tarefa.previstoEm` ou `prazoEm` | CL-02 C-B03 | Parcial (R4O-04): o formulário não captura data |
| T09 (formulário) | "Tarefa *"; "Responsável *" | Persistido | `Tarefa.titulo`; responsável (CL02-R04 `0..1`) | CL-02; DB-007 ("responsável opcional antes da atribuição") | Divergência leve (R4O-05): a tela torna obrigatório o que a regra permite omitir |
| T10 (US-022, US-027) | "Registro", "Orientação registrada.", "Registrado recentemente" | Fictício genérico | `Consulta.observacaoOriginal` ou `Recomendacao.descricao`; `registradaEm` | CL-03 C-C08/C-C09 | Parcial (R4O-06): a tela não distingue consulta de recomendação |
| T10 | "arquivo.pdf · Documento" | Persistido · fictício | `Anexo.nomeSanitizado`; tipo derivado de `mimeValidado` | CL-03 C-C10 | Corresponde |
| T10 (formulário) | Campo único "Consulta ou recomendação"; "Autoria e data/hora serão registradas automaticamente"; "Anexar documento/imagem" | Persistido | `Consulta`/`Recomendacao`; `registradaEm`; `Anexo` | CL-03 | Parcial (R4O-06): não captura `Consulta.realizadaEm` |
| T11 (formulário) | "Compromisso *"; "Data *"; "Horário *" | Persistido | `Compromisso.titulo`; `inicioEm` | CL-02 C-B05 | Corresponde; `local`, exibido em T05, não tem campo (R4O-04) |
| T12 (US-003, US-004, US-036) | Nome completo; data de nascimento | Persistido | `PessoaIdosa.nome`, `dataNascimento` | CL-01 C-A02 | Corresponde |
| T12 | "Acesso ao aplicativo · Configurar acesso somente leitura" | Persistido (esperado) | — | `habilitacao_acesso_idoso` (SQL); RF30 | Lacuna registrada (tabela sem classe, seção 4) |
| T13 (US-005, US-006, US-007, US-011) | Membros por categoria; papéis Principal, Apoio, Emergência; ações Vincular, Desvincular, Gerenciar | Persistido; interface | `MembroRede.categoria`; `AtribuicaoPapelFamiliar.papel`; operações `vincularMembro()`, `desvincularMembro()`, `revogar()` | CL-01 | Corresponde |
| T14 (US-026) | Nome; "Filha", "Médico"; telefone | Persistido | `ContatoImportante.nome`, `tipo`, `telefone` | CL-01 C-A06 (no SQL, `relacao`) | Corresponde (nome do atributo diverge entre CL e SQL) |
| T15 (US-028) | "Alergias: Penicilina, Amendoim"; "Tipo sanguíneo: O Positivo" | Persistido · fictício | `InformacaoEmergencia.informacao: String` | CL-01 C-A07; SQL `orientacoes`, `observacoes` | Parcial (R4O-07): a tela é estruturada, o modelo é textual |
| T16 (US-031) | Notificações obrigatórias (mudanças de plantão; lembretes no plantão) | Interface (regra fixa) | — | RF27: obrigatórias não podem ser desligadas | Corresponde |
| T16 | Notificações opcionais (cuidados registrados; cuidados em atraso) e "Salvar preferências" | Persistido | — | `preferencia_notificacao.tipo_evento` (`N03`, `N04`), `receber` | Lacuna registrada (tabela sem classe, seção 4) |
| T17 (US-033, US-035) | "8 set · 14:32"; "Realizada" ou "Acesso negado"; "Registro criado", "Tarefa concluída", "Acesso bloqueado"; "Diário de Cuidados" | Persistido | `Auditoria.dataHora`, `resultado` (PERMITIDO/NEGADO), `operacao`, `recurso` | CL-03 C-C11 | Corresponde |
| T17 | Categoria e papéis do ator (exigidos por RF29) | Persistido (esperado) | — | SQL `categoria_snapshot`, `papeis_snapshot`; CL-03 não os desenha | Parcial (R4O-08): não exibidos e não desenhados |
| E06 (versão B) | "Motivo (opcional)" | Persistido | — | SQL `solicitacao_troca_plantao.justificativa`; CL-02 C-B02 sem o atributo | Omissão didática (R4O-09) |
| E07, E07-A/D | "#TR-001 · PENDENTE"; "versão v4"; solicitante; destinatário | Persistido | `SolicitacaoTrocaPlantao.status`, `versaoPlantaoEsperada`; CL02-R03a/b | CL-02 C-B02 | Corresponde |
| E07-409 | "Status · 409 · versão obsoleta" | Interface | — | SQ-02 F-01: o 409 é resultado da operação | Divergência de rótulo (R4O-09): mistura resultado com estado |
| E16, E16-S | Medicamento; ocorrência prevista; realizada em; autoria | Persistido | `Medicamento.nome`; `OcorrenciaProgramada.previstoEm`; `AdministracaoMedicamento.realizadaEm`; autoria | CL-03 | Corresponde |

**Totais das 49 linhas:**
- 33 Corresponde;
- 2 Omissão didática;
- 2 Lacuna registrada (já registradas na seção 4);
- 6 Parcial;
- 4 Divergência, das quais 1 leve e 1 de rótulo;
- 1 Sem correspondência;
- 1 Sem tela.

As 17 telas foram conferidas. Os achados R4O-01 a R4O-09 estão na revisão técnica.

### 9.4 Situação atual dos achados (Rodada 4P.4)

> A tabela registra a disposição de cada achado com capturas da Rodada 4P.4, na página de trabalho 8098:3326, vigente para a demonstração. A seção 9.1 conserva o diagnóstico da baseline de novembro. A seção 15.8 do projeto registra o alcance da inspeção posterior.

| Achado | Diagnóstico (4O) | Situação atual | Evidência exportada |
|---|---|---|---|
| R4O-01 | Categorias do diário fora do domínio de `tipo` | Resolvido no protótipo candidato (D-09 a): tipo Diário, Sintoma ou Intercorrência; "Medicação" deixou de ser registro de diário | J5-01 · T06_ · T07_ |
| R4O-02 | Observação do medicamento sem atributo; dois campos para `apresentacao` | Resolvido (D-09 c, ajustado): campo "Observação" e selo "Uso contínuo" removidos; os dois campos formam o único atributo `apresentacao` | J4-08 · T08_ |
| R4O-03 | Posologia e horários sem tela | Sem divergência real: os estados E15 já existiam na versão B e agora estão exportados | J4-01 |
| R4O-04 | Formulários sem data prevista e sem local | Resolvido: "Data prevista (opcional)" na tarefa e "Local (opcional)" no compromisso | J6-01 · J6-02 |
| R4O-05 | Responsável obrigatório na tarefa | Resolvido (D-09 a): "Responsável (opcional)" | J6-01 |
| R4O-06 | Consulta e recomendação indistintas | Resolvido (D-09 a): formulários separados; consulta com data e hora | J7-01 · J7-02 |
| R4O-07 | Ficha de emergência estruturada × modelo textual | Resolvido (D-09 c): "Orientações" e "Observações" em texto | T15_ |
| R4O-08 | Categoria e papéis do ator ausentes na auditoria | Resolvido: categoria e papel em cada evento (snapshot, DB-024) | T17_ · J8-01 |
| R4O-09 | Justificativa omitida; 409 como estado | Resolvido: "Justificativa (opcional)"; 409 só como resultado da operação | J2-01 · J3-07 |
| R4O-10 | Cancelamento e invalidação sem tela | Resolvido (RC-01, RC-02): estados "cancelada pelo solicitante" e "resposta rejeitada: invalidada" | J2-03 · J3-06 |

**Disposição das 49 linhas históricas.** Das 12 com divergência, correspondência parcial, ausência de campo ou de tela, as capturas 4P.4 evidenciam os ajustes de categorias, apresentação, formulários, ficha de emergência, auditoria e resultado 409. R4O-03 nasceu da ausência de exportação do E15, que já existia na versão B. As duas omissões didáticas (autoria e justificativa) têm suporte físico. As duas linhas T12 e T16 representam habilitação e preferências persistidas sem classe no esboço seletivo, omissões aceitas em D-15. A inspeção posterior verificou ligações selecionadas de troca e medicação e mudanças pontuais da UX-02. Ela não revalidou interativamente as 49 linhas.

### 9.2 Correspondência inversa: classes × telas e sequências

| Classe | Telas (17 base e estados) | Sequências | Avaliação |
|---|---|---|---|
| `Usuario` | T01, T02 e nomes em várias telas | SQ-01 | Exibida |
| `PessoaIdosa` | T12 e cabeçalhos | — | Exibida |
| `RedeCuidado` | T13 (contexto); `situacao` e `versao` não exibidos | — | Exibida como contexto; atributos de controle internos (justificado) |
| `MembroRede`, `AtribuicaoPapelFamiliar` | T13, T04 | SQ-02 (vínculo) | Exibidas |
| `ContatoImportante` | T14 | — | Exibida |
| `InformacaoEmergencia` | T15 | — | Orientações e observações textuais, conforme evidência R4O-07 da 4P.4 |
| `Plantao` | T03, T04, T05 | SQ-02 | Exibida |
| `SolicitacaoTrocaPlantao` | T04/E06/E07 e estados de cancelamento, invalidação e 409, na página de trabalho | SQ-02 | Exibida por estado, sem tela base própria |
| `Tarefa`, `ConclusaoTarefa` | T03, T05, T09 | — | Exibidas |
| `Compromisso` | T03, T05, T11 | — | Exibida |
| `RegistroCuidado`, `CorrecaoRegistro` | T03, T05, T06, T07 | — | Exibidas |
| `Medicamento` | T05, T08, E16 | SQ-03 | Exibida |
| `RegimeMedicamento`, `HorarioRegime` | T08/E15, posologia e horários | SQ-03 abstrai as duas linhas de vida | Exibidas nos estados da versão B e da página de trabalho. R4O-03 era lacuna de exportação |
| `OcorrenciaProgramada` | T03, T05, E16 (como "programado"/"previsto") | SQ-G (`obterDia`); abstraída no SQ-03 | Exibida (derivada); gerada pelo sistema (DB-029) |
| `AdministracaoMedicamento` | T05, E16 | SQ-03, SQ-G | Exibida |
| `Consulta`, `Recomendacao` | T10, formulários separados | — | Exibidas em fluxos distintos, conforme evidência R4O-06 da 4P.4 |
| `Anexo` | T10 | — | Exibida; `estadoTecnico` interno (justificado) |
| `Auditoria` | T17 | SQ-G | Exibida |

A evidência por tela abrange os estados de posologia e horários. Elementos de controle internos e abstrações do SQ-03 permanecem justificados pelas fontes de modelagem.

### 9.3 Cobertura de casos de uso: linguagem corrigida

| Vínculo | US | Quantidade |
|---|---|---|
| Caso de uso (U-XX) | US-001–US-013, US-015–US-019, US-021–US-028, US-031–US-034, US-036 | **31** |
| Apenas nota sistêmica | US-014 (N01), US-020 (N02), US-029 (N03), US-030 (N04), US-035 (bloqueio e auditoria, RNF01) | **5** |

A forma "36/36 com caso de uso ou nota sistêmica" está correta, mas **não** responde "sim" à pergunta "toda US tem caso de uso?". As 5 US cobertas por nota descrevem consequências ou restrições do sistema, sem objetivo iniciado por ator (lacuna 4 da [seção 21.5](projeto.md#215-lacunas-a-esclarecer-antes-da-especificação-completa)). Nenhum caso de uso foi criado.

<a id="10-fontes-candidatas-requisito--interface-rodada-4p4"></a>

## 10. Decisões aprovadas: requisito → interface

> Regras e decisões aprovadas pela equipe, conforme declaração do responsável, integradas na branch do PR #140. A avaliação institucional e a homologação docente têm registros próprios. Baseline preservada: 30 RF, 3 RNF, 36 US, 125 critérios aprovados; CC-01 a CC-03 são complementares aprovados pela equipe, contados à parte.

| Fonte | Requisito · US · critério | Caso de uso | Classe e comportamento | Persistência (V1.1) | Interface (protótipo candidato) |
|---|---|---|---|---|---|
| RC-01 · cancelamento pelo solicitante | RF09 · US-012 · CC-01 | U-16 (A-C1); revisão 4P.4 de UC-02 | revisão 4P.4 de CL-02 `cancelar()`; MT-01; revisão 4P.4 de SQ-02 (nota ref) | `encerramento_motivo = CANCELADA_SOLICITANTE`, `ck_troca_enc_solicitante`, `fk_troca_encerrada_membro` | J2-03  |
| RC-02 · invalidação por alteração ou cancelamento do plantão | RF09, RF10 · US-013 · CC-02 | U-17 (X-C2); NT-02 | `invalidar(motivo)`; MT-01 TR-5; MT-03 | `INVALIDADA_ALTERACAO/CANCELAMENTO`, `ck_troca_enc_comando`, `fk_troca_encerrada_usuario` | J3-06  |
| DC-01 · encerramento temporal | RF09 · US-013 · CC-02 | NT-02 | MT-01 TR-5; MT-03 (condição derivada) | `INVALIDADA_ENCERRAMENTO`, `ck_troca_enc_temporal`; varredura testada só em SQL | — (bloqueio lógico; sem tela própria) |
| RC-03 · plantão encerrado é condição derivada | RF06, RF08 · US-008, US-011 | U-12, U-15 | MT-03 | `plantao.fim_em`, `ck_plantao_situacao` (CONCLUIDO reservado) | T04 ("Encerrado") |
| RC-04 · rede ENCERRADA reservada | RF05 | — | ausência justificada de máquina | `ck_rede_situacao` | — |
| RC-05 · cancelamento de tarefa só no desligamento | RF21 · US-006, US-025 | U-06, U-21 | MT-02 | `tarefa.status = CANCELADA` | J6-01 |
| RC-06 · ordem dos comandos idempotentes | RF21 · US-025 | U-21 | SQ-IDEM | `idempotencia_comando`, `uq_conclusao_comando` | T09 |
| RC-07 · elegibilidade do solicitante | RF09 · US-012 · CC-03 | U-16 (pré-condição) | MT-01 (nota de pré-condição) | FKs compostas com `rede_id` | J2-01  |
| DC-02, DC-03 e matriz O-01 a O-29 | RF05 e US das operações | rótulos de ator dos casos | — | — | superfícies da matriz canônica |
| MIG-01 | RF09, RF10 | U-16, U-17 | revisões 4P.4 de CL-02, CL-G e DB-B | 5 colunas, 2 índices, 6 CHECKs, 2 FKs; Workbench V1.1 com 0 diferenças | — |

**Cobertura:** 31 US vinculadas a casos de uso e 5 cobertas por notas sistêmicas (os complementos aprovados pela equipe preservam a contagem). Diagramas adotados: CL-02, UC-02, SQ-02, DB-B, CL-G, DB-G, EER-G (`img/uml/m3-4p4/`) e MT-01 a MT-04, SQ-IDEM (`img/uml/m3-4p/`). Persistência: V1.1 MIG-01 adotada para a M3 (`arquivos/sql/v1-1-candidata/`).


A [matriz de conformidade com o DoaÍ](CONFORMIDADE_TEMPLATE.md) registra a estrutura conferida diretamente. As tabelas de RF e RNF no documento principal exibem a classificação técnica D-12, sem modificar requisitos ou vínculos canônicos.

## 11. Leitura ponta a ponta na entrega

1. A [RFP e o acervo acadêmico](FONTES_ACADEMICAS_AVA_M3.md) estabelecem o contexto do problema. Os capítulos [11](projeto.md#11-requisitos-funcionais) e [12](projeto.md#12-requisitos-não-funcionais) registram o escopo formal e a procedência dos 30 RF e 3 RNF. RF30 segue sua aprovação específica no GitHub.
2. A tabela por User Story desta matriz liga cada uma das 36 histórias ao requisito do índice. O [capítulo 13](projeto.md#13-user-stories) apresenta os 125 critérios promovidos, com os três critérios complementares aprovados pela equipe em seção própria.
3. O [capítulo 21](projeto.md#21-especificação-dos-casos-de-uso) liga os 32 casos a critérios, regras, atores e tela, conforme aplicável. As autorizações O-24, O-02, O-03, O-08, O-09 e O-17 estão nas especificações e sínteses, com origem na matriz aprovada pela equipe. U-16 documenta A-C1 como fluxo de RC-01 e CC-01, sem contá-lo como novo caso de uso. O [capítulo 22](projeto.md#22-matrizes-de-rastreabilidade) registra os vínculos transversais.
4. Nas matrizes de classes, tabelas e regras, o tipo de vínculo identifica a diferença entre origem documentada, associação analítica e proposta candidata. A modelagem confirma o suporte estrutural nas versões indicadas. O [capítulo 16](projeto.md#16-modelo-lógico-e-físico-do-banco-de-dados) identifica o DDL executável V1.1 e a projeção da revisão discutida na monitoria.
