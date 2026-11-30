# Revisão técnica UML e banco de dados — M3 (Rodada 4N)

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Disciplina:** Fábrica de Software I — IFRO · **Data:** 2026-11-29 · **Base:** branch `docs/m3-documentacao-base-20261128` (PR #140, Draft)

> **Natureza:** revisão técnica feita pelos agentes a partir das fontes do repositório e de leitura do Figma (sem edição). **Não é** homologação, parecer docente, aprovação da equipe nem teste em projetor. Nenhum requisito, regra, diagrama, protótipo, SQL ou modelo Workbench foi alterado. Controle das pendências: [PENDENCIAS_PARA_EQUIPE.md](PENDENCIAS_PARA_EQUIPE.md).

## 1. Fontes e orientação acadêmica (L05)

**Material de aula "UML — Modelagem do Sistema"** (Unidade 4 — UML · Engenharia de Software · CST em ADS · IFRO · 2026/2):

- **Situação:** a fonte original foi recuperada pelo ChatGPT, mas **não está disponível no ambiente local** dos agentes nem versionada. Os agentes **não leram o HTML integralmente**.
- **Uso nesta revisão:** apenas as orientações verificadas diretamente no original pelo ChatGPT e transmitidas pelo usuário em 29/11/2026.
- **Reprodução:** nenhum trecho além de citações curtas é publicado; o material completo depende de autorização para ser versionado.

| Seção do material | Orientação (verificada pelo ChatGPT) | Uso nesta revisão |
|---|---|---|
| 1 — Para que serve modelar | "Nesta disciplina, UML é esboço. Isso significa que diagrama incompleto não é defeito — desde que o que está lá esteja correto e responda a alguma pergunta." | Critério geral: omissão didática ≠ defeito; erro no que está desenhado = defeito |
| 5.5 — Qual cenário merece um diagrama? | Um diagrama de sequência por cenário relevante, especialmente quando a ordem das mensagens não é óbvia; não modelar todos os cenários | Avaliação do SQ-G e dos cenários sem sequência (seção 3.3) |
| 6.2 — Máquina de estados | "Procure no seu diagrama de classes um atributo chamado status, situacao ou estado. Se existe, aquela classe tem ciclo de vida — e merece o diagrama. Se nenhuma classe tem, provavelmente o sistema não precisa de um." Atributo booleano sem ordem obrigatória de transição não justifica, necessariamente, uma máquina | Inventário da L19 (seção 4) |
| 7 — Fechando a malha | Revisão cruzada da Monitoria 2: (1) toda User Story tem caso de uso? (2) todo dado do wireframe existe como atributo? (3) todo cenário principal tem sequência? (4) toda classe com atributo de status tem máquina de estados? Exige justificar classes e casos de uso sem correspondência | Seção 3.6 |

**Confronto com [`diretrizes-professor.md`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/diretrizes-professor.md):**

- **Convergências:** esboço seletivo; regra de status/situação/estado para máquinas de estados ("há máquina se as regras dependem do estado atual e existe ciclo de vida", compatível com a ressalva do material sobre atributos booleanos); revisão cruzada antes da monitoria.
- **Divergências:**
  - *Fonte:* o resumo declara como fonte um PDF de 60 slides e uma transcrição, não o HTML da Unidade 4; as referências são por slide, não por seção.
  - *Revisão cruzada:* o resumo lista cinco perguntas (inclui "toda classe aparece em tela ou sequência"), enquanto o material verificado traz quatro perguntas mais a exigência de justificar classes e casos de uso sem correspondência.
  - *Escopo:* o resumo não menciona explicitamente a seção 5.5; o material verificado diz que a revisão cruzada é da Monitoria 2.
- **Leitura para a L05:** a fonte original existe e foi verificada pelo ChatGPT. O critério da L05 ("fonte disponível ou validação registrada") fica **parcialmente atendido**, porque a fonte não está no ambiente local nem versionada e o resumo não foi formalmente validado pela equipe.

## 2. Resumo dos resultados

| Pendência | Resultado técnico | Situação após a rodada |
|---|---|---|
| L05 | Fonte original recuperada externamente; orientações-chave confrontadas com o resumo | ABERTA — parcialmente atendida |
| L19 | Seis classes com atributo de status/situação/estado nos diagramas de classe; recomendação fundamentada de 3 máquinas prioritárias | ABERTA — decisão da equipe |
| L20 | UC-G, CL-G, SQ-G e AT-G sem erro no que está desenhado; lacunas: máquinas de estados e cenário de idempotência sem diagrama; AUD-M2-013 consolidado | ABERTA — revisão técnica concluída; falta projetor e validação |
| L23 | 79/79 FKs com SQL = `.mwb`; 0 divergência de cardinalidade nos recortes; 0 erro de modelagem | ABERTA — revisão de cardinalidades concluída; falta leitura em projetor |

## 3. Revisão UML (L20)

Fontes: frames do Figma lidos em 29/11/2026 (UC-G `6432:3326`, CL-G `6434:3326`, SQ-G `6433:3326`, AT-G `6431:3326`), especificações em `docs/uml/modelagem-geral/` e `docs/uml/especificacao-para-figma/`, índices canônicos de requisitos e User Stories, [MATRIZ_RASTREABILIDADE_TECNICA.md](MATRIZ_RASTREABILIDADE_TECNICA.md) e as decisões DB-001–DB-038.

### 3.1 UC-G — casos de uso essenciais

- **Conteúdo conferido:** 4 atores (Familiar Principal; Familiar de Apoio / Emergência; Profissional da Saúde; Pessoa Idosa), 16 objetivos e a nota "RECORTE SELETIVO: 16 objetivos exemplificados, não todas as US. Login (U-02) e outros casos não aparecem".
- **Cobertura de requisitos e US:** a cobertura completa não é papel do UC-G. Ela está nos UC-01–UC-03 e nos 32 casos especificados no capítulo 21: **36/36 US têm caso de uso ou nota sistêmica**: 31 com caso de uso e 5 só com nota sistêmica (US-014, US-020, US-029, US-030, US-035; correção de linguagem da Rodada 4O, [matriz técnica, seção 9.3](MATRIZ_RASTREABILIDADE_TECNICA.md#93-cobertura-de-casos-de-uso-linguagem-corrigida)). As notificações N01–N04 aparecem como consequência, não como caso espontâneo, o que é comportamento sistêmico documentado e não funcionalidade sem modelagem.
- **Atores:** Plantonista Atual não é ator (condição, não papel); Pessoa Idosa só com objetivos de leitura (RF30/US-036); "Exportar histórico CSV" só com o Familiar Principal. Todos estão conformes com as regras.
- **Resultado:** **conforme como esboço seletivo.** Nenhum erro no que está desenhado. Omissão aceitável: "Responder troca" e outros objetivos estão nos UC por domínio.

### 3.2 CL-G — classes centrais

- **Conteúdo conferido:** 16 classes e 18 associações com multiplicidades nos extremos, iguais à especificação `CL-G.md` e às origens CL01-R01…R05, CL02-R01…R06 e CL03-R01…R05. As 18 associações foram confrontadas com as FKs físicas na seção 5, sem divergência; `RedeCuidado — MembroRede 1..*` é multiplicidade conceitual da rede operacional, garantida pela aplicação (DB-002).
- **Omissões didáticas declaradas:** `ContatoImportante`, `InformacaoEmergencia`, `Compromisso`, `Consulta`, `Recomendacao`, `Anexo` e `Auditoria` (presentes nos CL-01–CL-03) e a ligação `Tarefa — OcorrenciaProgramada` (XOR sem contrato visual). Nenhuma correspondência classe ↔ tabela é exigida.
- **Ponto de atenção:** quatro classes do CL-G têm atributo de ciclo de vida (`RedeCuidado.situacao`, `Plantao.situacao`, `SolicitacaoTrocaPlantao.status`, `Tarefa.status`), o que aciona a pergunta 4 da revisão cruzada (seção 4).
- **Resultado:** **conforme** no que está desenhado.

### 3.3 SQ-G e sequências por domínio

| Tema | Onde está modelado | Avaliação |
|---|---|---|
| Autorização contextual | SQ-G: `verificarLeitura(contexto)` antes da exposição e `verificarEscritaEContexto()` com retorno `resultadoAutorizacao`, que alimenta o `alt`; SQ-01 | Conforme |
| Negação auditada | SQ-G: ramo negado com `registrarEvento(NEGADO, …)` e `acessoNegado()`, sem criar administração nem N03 (DB-038) | Conforme |
| Aceite e recusa | SQ-02 (M2): `alt` aceitar (`aceitar()` + `atribuirResponsavel(destinatario)` + N01) e `alt` recusar | Conforme; fora do SQ-G por recorte declarado |
| Conflito de versão 409 | SQ-02: `alt [versão obsoleta OU contexto inválido]` → `CONFLITO 409`, sem N01 (DB-006) | Conforme; o SQ-G declara "Replay e 409 fora deste cenário" |
| Idempotência / replay | **Nenhum diagrama de sequência** (SQ-01–03 e SQ-G não a modelam). Especificada em DB-021 e DB-032 e no SQL (`idempotencia_comando`, `uq_*_comando`) | **Lacuna de modelagem** (achado R4N-06); especificação existe fora da UML |
| Notificações | N01 no SQ-02 (só no aceite); N03 como nota no SQ-G (só após sucesso) | Conforme |
| Consistência com as regras | Administração como fato realizado (DB-011), auditoria fora do rollback (DB-038) | Conforme |

**Cenários sem sequência:** há diagramas para autenticação (SQ-01), troca (SQ-02), administração (SQ-03) e o fluxo integrado (SQ-G). Pela seção 5.5 do material, não é preciso um diagrama por cenário. Registrar correção, concluir tarefa e constituir a rede têm a ordem coberta pelo AT-G ou por regras e decisões. O único cenário em que a ordem das mensagens **não é óbvia** e que não tem diagrama é o replay idempotente com conflito de payload (DB-032).

### 3.4 AT-G — atividades

- **Conteúdo conferido:**
  - 3 partições (Familiar Iniciador / Principal; Sistema / Serviços; Responsável Autorizado);
  - nó inicial com pré-condição;
  - 10 ações e 3 decisões com guardas (`[sim: mínimos satisfeitos]` / `[não]`; `[sim]` / `[não]`), fins alternativos para perfil pendente e acesso negado, e nota de rodapé (RNF01/RNF03, DB-002, RNF02, N02/N04).
- **Conformidade:** autorização antes da exposição e da escrita, constituição atômica da rede (DB-002), correção versionada (RNF02) e negação auditada, de acordo com as decisões.
- **Confronto com a aula:** o resumo `diretrizes-professor.md` pede ações, decisões com guardas, partições e "ação não é estado"; o AT-G atende. A seção 6.1 do material original **não foi verificada** (não está entre as orientações transmitidas), então o confronto com o original fica limitado.
- **Pendência declarada que continua:** validar a semântica das raias e a distinção "realizar cuidado × registrar fato" com a equipe ou o professor; leitura em projetor.
- **Resultado:** **conforme** no que está desenhado.

### 3.5 AUD-M2-013 — fluxos E06, E07 e E16

| Dimensão | Evidência | Situação |
|---|---|---|
| Controles visíveis | T04 semanal e diária com "Solicitar troca" e "Responder troca"; T08 com "Registrar administração"; frames E06, E06-P, E07-R, E07, E07-A, E07-D, E07-409, E16, E16-S, E16-H, E16-Co, E16-V, E16-N e T04 após o aceite | Existem na página `Fluxo Final — CORREÇÕES AUDITORIA` (`6223:6270`, seção `6495:9547`) |
| Transições configuradas | 09/11/2026: 10/10 verificações estruturais (PR #137, `TESTES-NAVEGACAO-M2-2026-11-09.md`). 29/11/2026: leitura das reações `ON_CLICK` confirmou a cadeia de 12 cliques T04 → E06 → E06-P → E07-R → E07 → E07-A → T04 → T08 → E16 → E16-S → E16-H → E16-Co → E16-V e os ramos E07-D, E07-409 e E16-N | Estruturalmente configuradas |
| Navegação testada | Não há registro de teste com clique ao vivo; o aceite de 09/11 é declaratório | **Não testada** |
| Versões | `Fluxo Final` canônico (`5926:1014`) **sem** E06/E07/E16 (verificado em 29/11); página de correções (PR #127/#137, não mesclados); laboratório M3 (`6480:3326`, simulação) | Versão definitiva não decidida (L17) |
| Limitações | Nomes de exemplo divergentes da narrativa (Juliana / Bruno Lima); sem back-end; o [status das correções](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/uml/auditoria-final/STATUS-CORRECOES-M2.md) na `main` ainda registra o AUD-M2-013 como "não implementado no protótipo", anterior ao PR #137 (achado R4N-01) | — |

### 3.6 Revisão cruzada (seção 7 do material)

| Pergunta | Resposta | Evidência |
|---|---|---|
| 1. Toda US tem caso de uso? | **Não estritamente**: 31/36 com caso de uso; as 5 restantes (notificações N01–N04 e bloqueio auditado) estão cobertas por notas sistêmicas, sem caso de uso próprio (redação corrigida na Rodada 4O) | Matriz técnica, seção 9.3; capítulo 21; lacuna 4 da seção 21.5 |
| 2. Todo dado do wireframe é atributo? | **Verificado na Rodada 4O:** das 49 informações das 17 telas, 33 correspondem diretamente; as demais são omissões didáticas, lacunas já registradas, correspondências parciais, quatro divergências (R4O-01 em duas telas, R4O-05 e R4O-09) e um dado sem atributo (R4O-02) | [Matriz técnica, seção 9](MATRIZ_RASTREABILIDADE_TECNICA.md#9-tela--atributo-rodada-4o) |
| 3. Todo cenário principal tem sequência? | Sim para os cenários principais (autenticação, troca, administração, fluxo integrado); falta o replay idempotente | Seção 3.3; R4N-06 |
| 4. Toda classe com status tem máquina? | **Não.** Seis classes com atributo de status, situação ou estado e nenhuma máquina | Seção 4; R4N-05 |
| Classes e casos sem correspondência justificados? | Parcial: as omissões dos CL estão declaradas; as quatro tabelas sem classe aguardam decisão (L24) | Seções 17.1 e 22.9 do `projeto.md` |

## 4. Máquinas de estados (L19)

**Regra aplicada** (material, seção 6.2; resumo, slide 47): procurar `status`, `situacao` ou `estado` nas classes; havendo ciclo de vida com regras dependentes do estado, a classe merece o diagrama. Atributo booleano ou carimbo de tempo sem ordem obrigatória de transição não justifica a máquina por si só. **Estado de domínio ≠ estado de interface:** os estados de tela (carregando, vazio, erro, etc.) do protótipo não entram nesta análise.

**Fontes dos estados:** CHECKs do SQL V1 e valores padrão do dicionário físico. **Fontes das transições:** User Stories e critérios aprovados, decisões DB-001–DB-038, SQ-02 e documentos de planejamento do banco. Nenhum estado ou transição foi inventado; o que não está documentado aparece como **lacuna**.

### 4.1 Classes com atributo de ciclo de vida nos diagramas de classe

| # | Classe · atributo (fonte) | Estados (CHECK) · inicial (padrão SQL) | Eventos e guardas documentados | Transições não documentadas ou proibidas | Finais | RF / US | Cobertura atual | Necessidade |
|---|---|---|---|---|---|---|---|---|
| 1 | `SolicitacaoTrocaPlantao.status` (CL-02, CL-G; `ck_troca_status`) | PENDENTE, ACEITA, RECUSADA, CANCELADA · inicial **PENDENTE** | `aceitar()` [versão válida ∧ autorizado] / `atribuirResponsavel(destinatario)`, N01 → ACEITA; `recusar()` [versão válida ∧ autorizado] → RECUSADA; resposta com versão obsoleta ou contexto inválido → conflito 409, **permanece PENDENTE** (SQ-02; DB-006; US-013 CA1–CA3) | **CANCELADA:** existe no CHECK, mas o evento não está em US, critério ou decisão (o planejamento marca cancelamento e expiração como pendentes); retorno de ACEITA ou RECUSADA não documentado | ACEITA, RECUSADA (CANCELADA, se decidida) | RF09 · US-012, US-013; RF10 · US-014 | CL-02 (atributo), SQ-02 (aceite, recusa, 409), protótipo E06/E07 | **Sim, prioridade 1:** guardas, efeito colateral e conflito dependem do estado atual |
| 2 | `Tarefa.status` (CL-02, CL-G; `ck_tarefa_status`) | PENDENTE, CONCLUIDA, CANCELADA · inicial **PENDENTE** | `concluir()` → CONCLUIDA (US-025 CA1–CA2: "o estado da tarefa reflete que ela foi concluída"); segunda conclusão conflitante → 409, sem segunda gravação (DB-032); cancelamento explícito exigido antes de desligar o responsável (DB-028) → CANCELADA; `atribuirResponsavel()` não muda o status | **Reabertura proibida na V1** (DB-007: "não reabre"; `ck_tarefa_ciclo`, `ck_conclusao_ciclo`) | CONCLUIDA, CANCELADA | RF21 · US-024, US-025 | CL-02 (atributo e operação), sem sequência | **Sim, prioridade 2:** o diagrama torna explícita a regra "não reabre" e o conflito |
| 3 | `Plantao.situacao` (CL-02, CL-G; `ck_plantao_situacao`) | AGENDADO, CANCELADO, CONCLUIDO · inicial **AGENDADO** | `cancelar()` → CANCELADO (US-008 CA3); `alterar()` e troca aceita mantêm AGENDADO e incrementam a versão (`historico_plantao`, `ck_historico_plantao_versao`, DB-022) | **CONCLUIDO:** o evento não está documentado (US-008 cobre criar, alterar e cancelar; não se sabe se a conclusão é temporal ou explícita); efeito do cancelamento sobre trocas pendentes não documentado | CANCELADO, CONCLUIDO | RF06 · US-008; RF08 · US-011; RF09 · US-013 | CL-02 (atributo e operações), SQ-02 (`atribuirResponsavel`) | **Sim, prioridade 3, depois de decidir o evento de CONCLUIDO** |
| 4 | `RedeCuidado.situacao` (CL-01, CL-G; `ck_rede_situacao`) | OPERACIONAL, ENCERRADA · inicial **OPERACIONAL** (DB-002: a rede nasce operacional; o "perfil pendente" é da pessoa sem rede, não um estado da rede) | Nenhum evento de encerramento documentado | **ENCERRADA:** evento e consequências não documentados | ENCERRADA | RF03 · US-003; RF04 · US-005 | CL-01 (atributo); AT-G cobre a constituição | **Opcional:** dois estados e uma transição não documentada; decidir o evento ou registrar justificativa |
| 5 | `Anexo.estadoTecnico` (CL-03; `ck_anexo_estado`) | PENDENTE, VALIDADO, REJEITADO · inicial **PENDENTE** | Validação de conteúdo e rejeição de arquivos inválidos (DB-037); eventos não nomeados | Estado **técnico** do armazenamento, não regra de negócio do cuidado | VALIDADO, REJEITADO | RF23 · US-027 | CL-03 (atributo) | **Opcional:** a regra da aula o capta pelo nome do atributo; recomenda-se justificativa explícita como estado técnico ou máquina mínima |
| 6 | `Auditoria.resultado` (CL-03; `ck_auditoria_resultado`) | PERMITIDO, NEGADO, ERRO | Classificação de um evento imutável; não há transição | — | — | RF29 · RNF03 | CL-03 | **Não:** não é ciclo de vida (justificar) |

### 4.2 Candidatos sem atributo de status

| Classe | O que existe | Conclusão |
|---|---|---|
| `OcorrenciaProgramada` | `previstoEm`, `canceladaEm [0..1]`; geração versionada (DB-029) | **Não:** DB-011 proíbe status clínico automático (omitida, parcial, adiada), e "ausência de registro ≠ não execução". Uma máquina criaria estados vedados |
| `RegimeMedicamento` | `versaoPlano`, vigência (`inicioVigencia`, `fimVigencia [0..1]`) | **Não:** versionamento e vigência, não ciclo de vida |
| `MembroRede` | `vinculadoEm`, `desvinculadoEm [0..1]`; reingresso cria novo episódio (DB-003, DB-027) | **Não:** vigente ou encerrado, sem ordem de estados; caso típico da ressalva sobre atributos booleanos |
| `AtribuicaoPapelFamiliar` | `concedidoEm`, `revogadoEm [0..1]` | **Não:** mesma razão |
| Tabelas técnicas (`entrega_tecnica_notificacao.estado_transporte`, `idempotencia_comando.estado`, habilitação, convite e sessão) | Estados ou carimbos técnicos no SQL | **Fora da regra:** não são classes dos diagramas de domínio; podem orientar a implementação |

### 4.3 Recomendação (a decisão é da equipe)

1. **Produzir**, quando autorizado:
   - a máquina de `SolicitacaoTrocaPlantao`;
   - a máquina de `Tarefa`;
   - a máquina de `Plantao`, **depois** que a equipe decidir o evento de CONCLUIDO.

   As três esclarecem regras de negócio (guardas, conflito 409, efeito no responsável, "não reabre").
2. **Decidir antes de desenhar:**
   - o evento de CANCELADA da troca (ou retirá-la do diagrama, com nota);
   - o evento de CONCLUIDO do plantão;
   - o encerramento da rede.

   São decisões funcionais, não de notação.
3. **Registrar justificativa** para `RedeCuidado` e `Anexo` (ou produzir máquinas mínimas, se a equipe preferir) e para `Auditoria.resultado`.
4. **Não registrar "não aplicável" de forma genérica:** a regra da aula se aplica, e há pelo menos três classes com ciclo de vida que governa regras.

Nenhum diagrama foi criado nesta rodada.

## 5. Revalidação das 79 chaves estrangeiras (L23)

### 5.1 Método

| Etapa | Fonte | Verificação |
|---|---|---|
| FKs, colunas e ordem | `entrega/sql-eer/estrutura_fisica.json` (extração do MySQL 8.4.11) | 79 FKs, colunas por posição e regras de exclusão |
| Nulidade e unicidade | SQL V1 e extração da comparação SQL↔MWB (`sql-mwb-comparacao.json`) | Colunas anuláveis; índices UNIQUE e PK contidos nas colunas da FK |
| Workbench | `rede_de_apoio_v1.mwb`, lido diretamente do XML do modelo (sem abrir nem salvar) | Flags `many`, `mandatory` e `referencedMandatory` de cada FK |
| Recortes e classes | Figma (leitura): conectores e rótulos dos DB-A, DB-B, DB-C1, DB-C2 e DB-D; slides 13–17 da apresentação consolidada; catálogos CL01-R01…R07, CL02-R01…R07 e CL03-R01…R09 | Cardinalidade exibida × física |
| Nomes físicos | Slides, notas, `projeto.md` e dicionário | 245 identificadores `uq_`, `ck_`, `fk_` e `ix_` citados, todos existentes no SQL |

**Regra de derivação:**

- **Lado do pai:** 1 se todas as colunas da FK forem NOT NULL; 0..1 se alguma for anulável (semântica MATCH SIMPLE do MySQL).
- **Lado do filho:** 0..1 se uma UNIQUE ou PK estiver contida nas colunas da FK; 0..* nos demais casos.
- **Exceção explícita:** a cardinalidade efetiva de `fk_conclusao_tarefa`, limitada por UNIQUE composta e CHECK.
- **Leitura do Workbench** (renderer oficial, `RELATORIO_WORKBENCH_NATIVO.md`): `many` é o máximo do lado filho, `mandatory` o mínimo do filho e `referencedMandatory` o mínimo do pai.
- **Classes × tabelas:** multiplicidades conceituais não foram comparadas mecanicamente com as físicas; diferenças explicadas por invariante da aplicação estão anotadas.

### 5.2 Resultado

| Item | Resultado |
|---|---|
| FKs revalidadas | **79** |
| SQL × `.mwb` (colunas, destino e as três flags) | **79/79 iguais**: `many=0` em 4, `referencedMandatory=1` em 58, `mandatory=0` em 79 |
| Cardinalidades físicas | 1 : 0..* em 56; 0..1 : 0..* em 19; 0..1 : 0..1 em 2; 1 : 0..1 em 2 (e `fk_conclusao_tarefa` com 1 : 0..1 efetiva) |
| Classificação | **Conforme: 44** (representadas em pelo menos um recorte ou diagrama de classes, com cardinalidade igual) · **Omissão didática justificada: 35** (autoria, criação, contexto ou técnicas; presentes no EER nativo e no dicionário físico) · Divergência documental: 0 · Erro de modelagem: 0 · Dependente de decisão funcional: 0 · Evidência insuficiente: 0 |
| Correções necessárias no SQL ou no Workbench | **Nenhuma** |
| Observações relevantes | `fk_conclusao_tarefa`: o Workbench mostra 0..*, enquanto DB-B e CL-02 mostram 0..1. Ambos estão corretos em seus níveis: a FK não contém chave única, mas `uq_conclusao_ciclo` + `ck_conclusao_ciclo` limitam a uma conclusão na V1. `fk_membro_rede`: o 1..* do CL-01 é conceitual, e o mínimo é garantido pela aplicação (DB-002) |

**Limites:** a revisão é técnica e reprodutível, mas feita pelos agentes; não substitui parecer docente. A **leitura dos diagramas em projetor** continua não verificada. Os diagramas DB-G e EER-G declaram não representar cardinalidade Crow's Foot e não foram comparados.

### 5.3 Matriz

Legenda: "Colunas anuláveis" lista as colunas da FK que aceitam nulo. A cardinalidade está no formato **pai : filho**. "Workbench" mostra `many/mandatory/referencedMandatory`. "≠" marcaria divergência (nenhuma ocorrência).

| # | FK | Origem (colunas) → destino (colunas) | Colunas anuláveis | UNIQUE que limita o filho | Cardinalidade física (pai : filho) | Workbench many/mandatory/refMand | Representação nos artefatos | Classificação | Observação |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `fk_administracao_autor` | `administracao_medicamento` (autor_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 2 | `fk_administracao_executor` | `administracao_medicamento` (rede_id, executor_membro_id) → `membro_rede` (rede_id, membro_id) | executor_membro_id | — | `0..1 : 0..*` | 1/0/0 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 3 | `fk_administracao_horario` | `administracao_medicamento` (rede_id, regime_id, horario_regime_id) → `horario_regime` (rede_id, regime_id, horario_id) | horario_regime_id | — | `0..1 : 0..*` | 1/0/0 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 4 | `fk_administracao_ocorrencia` | `administracao_medicamento` (rede_id, horario_regime_id, ocorrencia_id) → `ocorrencia_programada` (rede_id, horario_regime_id, ocorrencia_id) | horario_regime_id, ocorrencia_id | uq_administracao_ocorrencia_v1 | `0..1 : 0..1` | 0/0/0 | DB-C1 FK05 `0..1 : 0..1`; M3 slide 15 `0..1 : 0..1`; CL03-R04 `0..1 : 0..1` | Conforme | uq_administracao_ocorrencia_v1 (rede_id, ocorrencia_id) e ck_administracao_ocorrencia; NULL = administração avulsa (DB-011, DB-021) |
| 5 | `fk_administracao_regime` | `administracao_medicamento` (rede_id, regime_id) → `regime_medicamento` (rede_id, regime_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-C1 FK04 `1 : 0..*`; M3 slide 15 (FK exibida, sem cardinalidade) | Conforme | — |
| 6 | `fk_anexo_administracao` | `anexo` (rede_id, administracao_id) → `administracao_medicamento` (rede_id, administracao_id) | administracao_id | — | `0..1 : 0..*` | 1/0/0 | M3 slide 16 `0..1 : 0..*`; CL03-R09 `0..1 : 0..*` | Conforme | ck_anexo_pai: exatamente um pai (DB-013) |
| 7 | `fk_anexo_autor` | `anexo` (enviado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 8 | `fk_anexo_consulta` | `anexo` (rede_id, consulta_id) → `consulta` (rede_id, consulta_id) | consulta_id | — | `0..1 : 0..*` | 1/0/0 | DB-C2 `0..1 : 0..*`; M3 slide 16 `0..1 : 0..*`; CL03-R08 `0..1 : 0..*` | Conforme | ck_anexo_pai: exatamente um pai (DB-013) |
| 9 | `fk_anexo_registro` | `anexo` (rede_id, registro_id) → `registro_cuidado` (rede_id, registro_id) | registro_id | — | `0..1 : 0..*` | 1/0/0 | DB-C2 `0..1 : 0..*`; M3 slide 16 `0..1 : 0..*`; CL03-R07 `0..1 : 0..*` | Conforme | ck_anexo_pai: exatamente um pai (DB-013) |
| 10 | `fk_papel_concedente` | `atribuicao_papel_familiar` (concedido_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 11 | `fk_papel_membro_familiar` | `atribuicao_papel_familiar` (rede_id, membro_id, categoria_exigida) → `membro_rede` (rede_id, membro_id, categoria) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-A R04 `1 : 0..*`; M3 slide 13 `1 : 0..*`; CL01-R05 `1 : 0..*` | Conforme | FK inclui categoria_exigida (papel só para FAMILIAR, DB-026); uq_papel_principal_rede sobre coluna gerada limita a 1 Principal ativo por rede (DB-004) |
| 12 | `fk_auditoria_ator` | `auditoria` (ator_usuario_id) → `usuario` (usuario_id) | ator_usuario_id | — | `0..1 : 0..*` | 1/0/0 | DB-D `0..1 : 0..*`; M3 slide 17 `0..1 : 0..*` | Conforme | — |
| 13 | `fk_auditoria_pessoa` | `auditoria` (pessoa_idosa_id) → `pessoa_idosa` (pessoa_idosa_id) | pessoa_idosa_id | — | `0..1 : 0..*` | 1/0/0 | M3 slide 17 `0..1 : 0..*` | Conforme | — |
| 14 | `fk_auditoria_rede` | `auditoria` (rede_id) → `rede_cuidado` (rede_id) | rede_id | — | `0..1 : 0..*` | 1/0/0 | DB-D `0..1 : 0..*`; M3 slide 17 `0..1 : 0..*` | Conforme | — |
| 15 | `fk_compromisso_contexto` | `compromisso` (rede_id, pessoa_idosa_id) → `rede_cuidado` (rede_id, pessoa_idosa_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 16 | `fk_compromisso_criador` | `compromisso` (criado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 17 | `fk_compromisso_responsavel` | `compromisso` (rede_id, responsavel_membro_id) → `membro_rede` (rede_id, membro_id) | responsavel_membro_id | — | `0..1 : 0..*` | 1/0/0 | CL02-R07 `0..1 : 0..*` | Conforme | — |
| 18 | `fk_conclusao_autor` | `conclusao_tarefa` (autor_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 19 | `fk_conclusao_executor` | `conclusao_tarefa` (rede_id, executor_membro_id) → `membro_rede` (rede_id, membro_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | CL02-R06 `1 : 0..*` | Conforme | — |
| 20 | `fk_conclusao_tarefa` | `conclusao_tarefa` (rede_id, tarefa_id) → `tarefa` (rede_id, tarefa_id) | NOT NULL | uq_conclusao_ciclo + CHECK | `1 : 0..1` | 1/0/1 | DB-B `1 : 0..1`; CL02-R05 `1 : 0..1` | Conforme | uq_conclusao_ciclo (rede_id, tarefa_id, ciclo_numero) + ck_conclusao_ciclo (ciclo_numero = 1): no máximo 1 conclusão por tarefa na V1 (DB-007, DB-032); o Workbench mostra 0..* porque a UNIQUE inclui ciclo_numero |
| 21 | `fk_consulta_autor` | `consulta` (autor_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 22 | `fk_consulta_compromisso` | `consulta` (rede_id, compromisso_id) → `compromisso` (rede_id, compromisso_id) | compromisso_id | — | `0..1 : 0..*` | 1/0/0 | M3 slide 16 (FK exibida, sem cardinalidade) | Conforme | Consulta independente do compromisso (DB-009) |
| 23 | `fk_consulta_contexto` | `consulta` (rede_id, pessoa_idosa_id) → `rede_cuidado` (rede_id, pessoa_idosa_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | M3 slide 16 (FK exibida, sem cardinalidade) | Conforme | — |
| 24 | `fk_contato_autor` | `contato_importante` (registrado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 25 | `fk_contato_contexto` | `contato_importante` (rede_id, pessoa_idosa_id) → `rede_cuidado` (rede_id, pessoa_idosa_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-A R05 `1 : 0..*`; CL01-R06 `1 : 0..*` | Conforme | — |
| 26 | `fk_convite_cuidador_emitente` | `convite_cadastro_cuidador` (emitido_por_usuario_id) → `usuario` (usuario_id) | emitido_por_usuario_id | — | `0..1 : 0..*` | 1/0/0 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 27 | `fk_correcao_administracao` | `correcao_administracao_medicamento` (rede_id, administracao_id) → `administracao_medicamento` (rede_id, administracao_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 28 | `fk_correcao_administracao_autor` | `correcao_administracao_medicamento` (autor_correcao_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 29 | `fk_correcao_consulta` | `correcao_consulta` (rede_id, consulta_id) → `consulta` (rede_id, consulta_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-C2 R02 `1 : 0..*` | Conforme | — |
| 30 | `fk_correcao_consulta_autor` | `correcao_consulta` (autor_correcao_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 31 | `fk_correcao_registro` | `correcao_registro_cuidado` (rede_id, registro_id) → `registro_cuidado` (rede_id, registro_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-C2 R01 `1 : 0..*`; M3 slide 16 `1 : 0..*`; CL03-R05 `1 : 0..*` | Conforme | — |
| 32 | `fk_correcao_registro_autor` | `correcao_registro_cuidado` (autor_correcao_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 33 | `fk_entrega_destinatario` | `entrega_tecnica_notificacao` (usuario_destinatario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-D `1 : 0..*`; M3 slide 17 `1 : 0..*` | Conforme | — |
| 34 | `fk_entrega_rede` | `entrega_tecnica_notificacao` (rede_id) → `rede_cuidado` (rede_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-D `1 : 0..*`; M3 slide 17 `1 : 0..*` | Conforme | — |
| 35 | `fk_habilitacao_pessoa_titular` | `habilitacao_acesso_idoso` (pessoa_idosa_id, usuario_titular_id) → `pessoa_idosa` (pessoa_idosa_id, usuario_titular_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 36 | `fk_habilitacao_solicitante` | `habilitacao_acesso_idoso` (solicitada_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 37 | `fk_habilitacao_titular` | `habilitacao_acesso_idoso` (usuario_titular_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 38 | `fk_historico_ator` | `historico_plantao` (operado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 39 | `fk_historico_membro_antes` | `historico_plantao` (rede_id, membro_anterior_id) → `membro_rede` (rede_id, membro_id) | membro_anterior_id | — | `0..1 : 0..*` | 1/0/0 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 40 | `fk_historico_membro_depois` | `historico_plantao` (rede_id, membro_novo_id) → `membro_rede` (rede_id, membro_id) | membro_novo_id | — | `0..1 : 0..*` | 1/0/0 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 41 | `fk_historico_plantao` | `historico_plantao` (rede_id, plantao_id) → `plantao` (rede_id, plantao_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-B `1 : 0..*` | Conforme | Histórico append-only (DB-022) |
| 42 | `fk_horario_regime` | `horario_regime` (rede_id, regime_id) → `regime_medicamento` (rede_id, regime_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-C1 FK02 `1 : 0..*`; M3 slide 15 `1 : 0..*`; CL03-R02 `1 : 0..*` | Conforme | — |
| 43 | `fk_idempotencia_ator` | `idempotencia_comando` (ator_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-D `1 : 0..*`; M3 slide 17 `1 : 0..*` | Conforme | — |
| 44 | `fk_idempotencia_rede` | `idempotencia_comando` (rede_id) → `rede_cuidado` (rede_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-D `1 : 0..*`; M3 slide 17 `1 : 0..*` | Conforme | — |
| 45 | `fk_emergencia_autor` | `informacao_emergencia` (atualizado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 46 | `fk_emergencia_contexto` | `informacao_emergencia` (rede_id, pessoa_idosa_id) → `rede_cuidado` (rede_id, pessoa_idosa_id) | NOT NULL | uq_emergencia_ficha | `1 : 0..1` | 0/0/1 | DB-A R06 `1 : 0..1`; CL01-R07 `1 : 0..1` | Conforme | uq_emergencia_ficha: uma ficha vigente por rede (DB-012) |
| 47 | `fk_medicamento_autor` | `medicamento` (cadastrado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 48 | `fk_medicamento_contexto` | `medicamento` (rede_id, pessoa_idosa_id) → `rede_cuidado` (rede_id, pessoa_idosa_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | M3 slide 15 (FK exibida, sem cardinalidade) | Conforme | — |
| 49 | `fk_membro_rede` | `membro_rede` (rede_id) → `rede_cuidado` (rede_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-A R03 `1 : 0..*`; M3 slide 13 `1 : 0..*`; CL01-R03 `1 : 1..* (operacional)` | Conforme | Mínimo de membros (Principal = 1 e Profissional ≥ 1) é invariante da aplicação (DB-002, DB-020, DB-028); a multiplicidade 1..* do CL-01 é conceitual |
| 50 | `fk_membro_usuario_tipo` | `membro_rede` (usuario_id, tipo_usuario_exigido) → `usuario` (usuario_id, tipo_acesso) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-A R07 `1 : 0..*`; CL01-R04 `1 : 0..*` | Conforme | tipo_usuario_exigido impede conta Pessoa Idosa como membro (DB-025); uq_membro_usuario_ativo limita a 1 vínculo ativo por usuário e rede |
| 51 | `fk_membro_vinculador` | `membro_rede` (vinculado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 52 | `fk_ocorrencia_designado` | `ocorrencia_programada` (rede_id, responsavel_membro_id) → `membro_rede` (rede_id, membro_id) | responsavel_membro_id | — | `0..1 : 0..*` | 1/0/0 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 53 | `fk_ocorrencia_horario` | `ocorrencia_programada` (rede_id, horario_regime_id) → `horario_regime` (rede_id, horario_id) | horario_regime_id | — | `0..1 : 0..*` | 1/0/0 | DB-C1 FK03 `0..1 : 0..*`; M3 slide 15 `0..1 : 0..*`; CL03-R03 `0..1 : 0..*` | Conforme | ck_ocorrencia_origem: exatamente uma origem, tarefa XOR horário (DB-029) |
| 54 | `fk_ocorrencia_rede` | `ocorrencia_programada` (rede_id) → `rede_cuidado` (rede_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 55 | `fk_ocorrencia_tarefa` | `ocorrencia_programada` (rede_id, tarefa_id) → `tarefa` (rede_id, tarefa_id) | tarefa_id | — | `0..1 : 0..*` | 1/0/0 | M3 slide 15 `0..1 : 0..*` | Conforme | ck_ocorrencia_origem: tarefa XOR horário (DB-029) |
| 56 | `fk_pessoa_cadastrante` | `pessoa_idosa` (cadastrado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 57 | `fk_pessoa_conta_tipo` | `pessoa_idosa` (usuario_titular_id, tipo_titular_exigido) → `usuario` (usuario_id, tipo_acesso) | usuario_titular_id | uq_pessoa_titular | `0..1 : 0..1` | 0/0/0 | DB-A R01 `0..1 : 0..1`; CL01-R01 `0..1 : 0..1` | Conforme | uq_pessoa_titular: uma conta titular para no máximo um perfil (DB-025) |
| 58 | `fk_plantao_criador` | `plantao` (criado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 59 | `fk_plantao_membro` | `plantao` (rede_id, membro_responsavel_id) → `membro_rede` (rede_id, membro_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | M3 slide 14 `1 : 0..*`; CL02-R01 `1 : 0..*` | Conforme | — |
| 60 | `fk_plantao_rede` | `plantao` (rede_id) → `rede_cuidado` (rede_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | M3 slide 14 (FK exibida, sem cardinalidade) | Conforme | — |
| 61 | `fk_preferencia_rede` | `preferencia_notificacao` (rede_id) → `rede_cuidado` (rede_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-D `1 : 0..*` | Conforme | — |
| 62 | `fk_preferencia_usuario` | `preferencia_notificacao` (usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-D `1 : 0..*` | Conforme | — |
| 63 | `fk_recomendacao_autor` | `recomendacao` (autor_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 64 | `fk_recomendacao_consulta` | `recomendacao` (rede_id, consulta_id) → `consulta` (rede_id, consulta_id) | consulta_id | — | `0..1 : 0..*` | 1/0/0 | DB-C2 `0..1 : 0..*` | Conforme | Recomendação pode existir sem consulta (DB-009) |
| 65 | `fk_recomendacao_contexto` | `recomendacao` (rede_id, pessoa_idosa_id) → `rede_cuidado` (rede_id, pessoa_idosa_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 66 | `fk_rede_criador` | `rede_cuidado` (criada_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 67 | `fk_rede_pessoa` | `rede_cuidado` (pessoa_idosa_id) → `pessoa_idosa` (pessoa_idosa_id) | NOT NULL | uq_rede_idoso_v1 | `1 : 0..1` | 0/0/1 | DB-A R02 `1 : 0..1`; M3 slide 13 `1 : 0..1`; CL01-R02 `1 : 0..1` | Conforme | uq_rede_idoso_v1: no máximo 1 rede por pessoa idosa (DB-001) |
| 68 | `fk_regime_autor` | `regime_medicamento` (criado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 69 | `fk_regime_medicamento` | `regime_medicamento` (rede_id, medicamento_id) → `medicamento` (rede_id, medicamento_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-C1 FK01 `1 : 0..*`; M3 slide 15 `1 : 0..*`; CL03-R01 `1 : 0..*` | Conforme | — |
| 70 | `fk_registro_autor` | `registro_cuidado` (autor_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | M3 slide 16 (FK exibida, sem cardinalidade) | Conforme | — |
| 71 | `fk_registro_contexto` | `registro_cuidado` (rede_id, pessoa_idosa_id) → `rede_cuidado` (rede_id, pessoa_idosa_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | M3 slide 16 (FK exibida, sem cardinalidade) | Conforme | — |
| 72 | `fk_sessao_usuario` | `sessao_usuario` (usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 73 | `fk_troca_destinatario` | `solicitacao_troca_plantao` (rede_id, destinatario_membro_id) → `membro_rede` (rede_id, membro_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | M3 slide 14 (FK exibida, sem cardinalidade); CL02-R03b `1 : 0..*` | Conforme | — |
| 74 | `fk_troca_plantao` | `solicitacao_troca_plantao` (rede_id, plantao_id) → `plantao` (rede_id, plantao_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | DB-B `1 : 0..*`; M3 slide 14 `1 : 0..*`; CL02-R02 `1 : 0..*` | Conforme | — |
| 75 | `fk_troca_respondente` | `solicitacao_troca_plantao` (rede_id, respondido_por_membro_id) → `membro_rede` (rede_id, membro_id) | respondido_por_membro_id | — | `0..1 : 0..*` | 1/0/0 | M3 slide 14 (FK exibida, sem cardinalidade); CL02-R03c `0..1 : 0..*` | Conforme | Anulável até a resposta; quem pode responder é regra do serviço (DB-006) |
| 76 | `fk_troca_solicitante` | `solicitacao_troca_plantao` (rede_id, solicitante_membro_id) → `membro_rede` (rede_id, membro_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | M3 slide 14 (FK exibida, sem cardinalidade); CL02-R03a `1 : 0..*` | Conforme | — |
| 77 | `fk_tarefa_criador` | `tarefa` (criado_por_usuario_id) → `usuario` (usuario_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 78 | `fk_tarefa_rede` | `tarefa` (rede_id) → `rede_cuidado` (rede_id) | NOT NULL | — | `1 : 0..*` | 1/0/1 | EER nativo; dicionário | Omissão didática justificada | FK de autoria, criação, contexto ou técnica: representada no EER nativo e no dicionário físico; omitida dos recortes |
| 79 | `fk_tarefa_responsavel` | `tarefa` (rede_id, responsavel_membro_id) → `membro_rede` (rede_id, membro_id) | responsavel_membro_id | — | `0..1 : 0..*` | 1/0/0 | CL02-R04 `0..1 : 0..*` | Conforme | — |

## 6. Achados

| ID | Artefato | Evidência | Impacto | Gravidade | Correção recomendada | Dependências |
|---|---|---|---|---|---|---|
| R4N-01 | `docs/uml/auditoria-final/STATUS-CORRECOES-M2.md` (`main`) | Registra o AUD-M2-013 como "não implementado no protótipo" (16/10), mas o PR #137 (09/11, não mesclado) registra E06/E07/E16 com 10/10 verificações estruturais, confirmadas por leitura em 29/11 | Documental: fonte desatualizada | Baixa | Atualizar a nota no PR #137 ou num PR próprio; a documentação acadêmica já registra o estado correto (seção 3.5) | Decisão sobre os PRs #127/#137 (L17) |
| R4N-02 | Regra de negócio da troca | `ck_troca_status` admite CANCELADA; nenhuma US, critério ou decisão define o evento | Funcional: estado sem transição definida | Média | Decidir quem cancela e quando (ou retirar o estado num PR próprio do SQL) | Equipe (L09/L13); não alterar o SQL sem decisão |
| R4N-03 | Regra de negócio do plantão | `ck_plantao_situacao` admite CONCLUIDO; US-008 cobre só criar, alterar e cancelar | Funcional: evento de conclusão indefinido (temporal ou explícito) | Média | Decidir o evento antes da máquina de estados | Equipe |
| R4N-04 | Regra de negócio da rede | `ck_rede_situacao` admite ENCERRADA; evento não documentado | Funcional; baixo impacto na V1 | Baixa | Decidir o encerramento ou registrar como fora do escopo da V1 | Equipe |
| R4N-05 | UML (pergunta 4 da revisão cruzada) | Seis classes com status, situação ou estado e nenhuma máquina de estados | Acadêmico: critério UML (20) | Média | Produzir as máquinas de `SolicitacaoTrocaPlantao` e `Tarefa`; `Plantao` depois de R4N-03; justificar `RedeCuidado`, `Anexo` e `Auditoria` | Decisão da equipe (L19); autorização para editar o Figma |
| R4N-06 | UML (sequência) | Replay idempotente e conflito de payload sem diagrama; especificados em DB-021 e DB-032 e no SQL | Acadêmico, baixo (seção 5.5 não exige todos os cenários) | Baixa | Opcional: um SQ curto do replay ou justificativa no capítulo 18 | Equipe |
| R4N-07 | Leitura da cardinalidade de `conclusao_tarefa` | Workbench 0..* × DB-B e CL-02 0..1 | Documental: pode confundir na defesa | Baixa | Explicação registrada na matriz e no capítulo 16 (feito nesta rodada) | — |
| R4N-08 | Revisão cruzada (pergunta 2) | Nenhuma conferência sistemática tela → atributo | Acadêmico | Média | Rodada técnica: listar os dados exibidos nas 17 telas e mapear para atributos dos CL ou declarar omissão | Executável pelos agentes. **Resolvido tecnicamente na Rodada 4O** ([seção 9](#9-tela--atributo)) |
| R4N-09 | Fonte da aula (L05) | HTML original fora do ambiente local e não versionado; resumo baseado em outra fonte (PDF) | Acadêmico: rastreabilidade das diretrizes | Baixa | Disponibilizar o HTML localmente (sem publicar) e registrar a validação do resumo | Equipe; autorização para versionar |

## 7. Insumos novos para decisões

- **L22 — dicionário preliminar:** a revalidação confirmou que o dicionário físico (`DICIONARIO_DE_DADOS_V1.md`) cobre as 79 FKs e as UNIQUEs e CHECKs usados nos recortes, sem divergência. **Recomendação técnica:** marcar o dicionário preliminar como histórico, com remissão ao físico, em vez de atualizá-lo.
- **L24 / L28 — rastreabilidade:**
  - 24 das 79 FKs têm associação correspondente nos CL-01–CL-03 e as 24 conferem.
  - A ligação caso → classe item a item continua sem fonte.
  - **Recomendação técnica:** aprovar a matriz por grupo, como está, e acrescentar como evidência a correspondência FK ↔ associação desta revisão.
- **L32 — formatos editáveis:** a leitura direta do `.mwb` e do SQL bastou para revalidar toda a modelagem física; para o banco, o par SQL + `.mwb` é o formato editável completo. As 4 máquinas ou SQs eventualmente produzidos entrariam no Figma junto das demais pranchas, e a decisão D6 afeta só a exportação das pranchas.

---

# Rodada 4O — fechamento das lacunas técnicas (29/11/2026)

> A Rodada 4N foi auditada pelo ChatGPT e aprovada como **revisão técnica, sem homologação acadêmica**. As seções abaixo são **especificações preliminares e análises**: nenhum diagrama foi desenhado no Figma, nenhuma decisão funcional foi tomada e nenhuma fonte canônica, SQL ou protótipo foi alterado.

## 8. Resumo da Rodada 4O

| Item | Resultado |
|---|---|
| R4N-08 (tela → atributo) | **Resolvido tecnicamente**: 17/17 telas e 49 informações classificadas ([matriz técnica, seção 9](MATRIZ_RASTREABILIDADE_TECNICA.md#9-tela--atributo-rodada-4o)); falta validação humana |
| Cobertura de casos de uso | Linguagem corrigida: 31 US com caso de uso e 5 só com nota sistêmica |
| Máquinas de estados | Especificações preliminares: troca, tarefa e anexo prontas para desenho; plantão só depois da decisão D-03; rede não desenhada; auditoria justificada |
| Propostas de decisão | Três propostas do ChatGPT analisadas, **não aprovadas**: nenhuma contradiz regra canônica, mas a da troca e a da rede exigem critério ou requisito novo; a do plantão é compatível se tratada como derivação temporal |
| Idempotência | Especificação preliminar suficiente para um diagrama das cinco alternativas, com lacunas registradas como nota |
| Achados novos | R4O-01 a R4O-14 ([seção 13](#13-achados-da-rodada-4o)) |

## 9. Tela × atributo

Matriz completa em [MATRIZ_RASTREABILIDADE_TECNICA.md, seção 9](MATRIZ_RASTREABILIDADE_TECNICA.md#9-tela--atributo-rodada-4o).

- **Resposta à pergunta 2 da revisão cruzada:** os dados persistidos exibidos têm atributo de classe na maior parte (33 de 49 informações correspondem diretamente). Elementos de interface, derivados e contextuais foram separados e **não** exigem atributo.
- **Divergências reais:**
  - categorias do diário fora de `TipoRegistro` (R4O-01);
  - observação do medicamento sem atributo (R4O-02);
  - posologia e horários sem tela (R4O-03);
  - campo único de consulta e recomendação (R4O-06).

## 10. Especificações preliminares das máquinas de estados

**Convenções:**
- Estados e valores vêm dos CHECKs do SQL V1; o estado inicial é o valor padrão da coluna.
- Transições usam a forma da aula: `evento [guarda] / efeito`.
- "Autorização" cita a fonte; quando a matriz de permissões não define a operação, aparece "L13".
- **Operação rejeitada ≠ transição:** um 409, um 403 ou um replay não mudam o estado; o objeto permanece no estado **efetivamente existente**, que não é necessariamente o inicial.
- Estados sem evento documentado **não** são desenhados.

### 10.1 MT-01 — `SolicitacaoTrocaPlantao.status` (produzir)

**Estados a desenhar:** `PENDENTE` (inicial), `ACEITA` (final), `RECUSADA` (final). **`CANCELADA` não é desenhado** enquanto a decisão D-02 estiver aberta: está no CHECK, mas não tem evento documentado.

| ID | Transição | Evento | Guarda | Efeito | Autorização | Origem |
|---|---|---|---|---|---|---|
| TR-1 | ● → PENDENTE | `solicitar(plantao, destinatario, justificativa?)` | Solicitante vinculado; plantão existe na rede; destinatário com vínculo aplicável | Grava `versaoPlantaoEsperada = plantao.versao` e `solicitadaEm`; plantão inalterado | "Usuário vinculado" (US-012); elegibilidade **indefinida** (Q02) | US-012 CA1–CA3; SQ-02 M-01–M-06; DB-006 |
| TR-2 | PENDENTE → ACEITA | `aceitar()` | Respondente = destinatário elegível ∧ `status = PENDENTE` ∧ `versaoPlantaoEsperada = plantao.versao` ∧ contexto autorizado, revalidados atomicamente | Plantão recebe o destinatário como responsável; `plantao.versao + 1`; `historico_plantao` (`TROCA_ACEITA`); respondente e `respondidaEm`; auditoria; N01 **após** o COMMIT | "Usuário envolvido" (US-013) | US-013 CA1 e CA3; SQ-02 F-01; DB-006; DB-022; DEC-S03 (doc. 33, §3) |
| TR-3 | PENDENTE → RECUSADA | `recusar()` | A mesma guarda de TR-2 (o SQ-02 exige versão válida também na recusa) | Plantão inalterado; respondente e `respondidaEm`; **sem** N01 | US-013 | US-013 CA2 e CA3; SQ-02 F-01 |

**Operações rejeitadas (sem transição):**

| Caso | Resultado | Estado após a operação | Origem |
|---|---|---|---|
| Resposta com versão obsoleta ou contexto inválido | Conflito 409; nada é aplicado, sem N01 | O estado existente **não muda**. Se a troca ainda estava PENDENTE, continua PENDENTE, porque o conflito veio de outra alteração do plantão | SQ-02 F-01 e nota sobre a versão |
| Duas respostas concorrentes à mesma troca | Uma confirma; a outra recebe conflito | A troca está **ACEITA** (ou RECUSADA), não PENDENTE | Doc. 34 C-T09; doc. 33 CI03 |
| Resposta a troca já ACEITA ou RECUSADA | Rejeitada, sem efeito | Inalterado (final) | Doc. 34 C-T14 e C-T15 |
| Repetição exata (mesma chave e payload) | Resultado anterior, sem N01 duplicado | Inalterado | Doc. 34 C-T11 |
| Mesma chave com destinatário diferente | Erro de reutilização | Inalterado | Doc. 34 C-T12 |
| Respondente fora do escopo | Negado e auditado em transação separada | Inalterado | Doc. 34 C-T16; DB-038 |

**Lacunas:**
- **L-TR1 (crítica, R4O-10):** se o plantão muda de versão depois do pedido (alteração, nova atribuição ou cancelamento), a troca PENDENTE **nunca mais pode ser aceita nem recusada**, porque as duas operações exigem versão válida. Ela fica num estado sem saída. A máquina de estados expõe essa não terminação. Quem resolve é a decisão D-02.
- **L-TR2:** os documentos de planejamento chamam o estado inicial de SOLICITADA ou SOLICITADO; o SQL usa PENDENTE. Prevalece o nome do SQL.
- **L-TR3:** a elegibilidade de solicitante e destinatário não está definida (Q02).
- **Interface:** o estado E07-409 mostra "Status · 409", o que confunde o resultado da operação com o estado da troca (R4O-09).

### 10.2 MT-02 — `Tarefa.status` (produzir)

**Estados:** `PENDENTE` (inicial), `CONCLUIDA` (final), `CANCELADA` (final; origem só em DB-028).

| ID | Transição | Evento | Guarda | Efeito | Autorização | Origem |
|---|---|---|---|---|---|---|
| TA-1 | ● → PENDENTE | `criar(titulo, …, responsavel?)` | Contexto autorizado; responsável opcional | Tarefa no ciclo 1, `versao = 1` | "Usuário autorizado" (US-024); operação não explícita na matriz (L13) | US-024 CA1; DB-007; `ck_tarefa_ciclo` |
| TA-i | PENDENTE → PENDENTE (transição interna) | `atribuirResponsavel(membro)` | Responsável elegível | Responsável definido; o estado **não** muda | US-024 CA2; L13 | US-024 CA2 e CA3; CL02-R04 |
| TA-2 | PENDENTE → CONCLUIDA | `concluir()` | Usuário responsável ou autorizado ∧ `status = PENDENTE` ∧ sem conclusão no ciclo 1 ∧ versão esperada confere | Insere **uma** `ConclusaoTarefa` (`concluidaEm`, executor CL02-R06, autor); `versao + 1`; auditoria; N03 **após** o COMMIT | "Usuário responsável" (US-025); L13 | US-025 CA1–CA3; DB-007; DB-032; doc. 33 §4 |
| TA-3 | PENDENTE → CANCELADA | Cancelamento explícito | Membro responsável será desligado (único contexto documentado) | Tarefa não é mais concluível; histórico preservado | **Não definida** | DB-028 ("tarefas futuras devem ser reatribuídas ou canceladas explicitamente antes do desligamento") |

**Operações rejeitadas:**
- `concluir()` de tarefa já CONCLUIDA retorna JA_CONCLUIDA ou 409, sem segunda gravação e sem segundo N03 (DB-032; doc. 33 §4.6; C-T22).
- Repetição exata devolve o resultado original.
- Mesma chave com payload diferente é erro.
- Reabertura é **proibida na V1** (DB-007; `ck_tarefa_ciclo`; `ck_conclusao_ciclo`).

**Lacunas:**
- **R4O-12:** CANCELADA tem origem só em decisão homologada. Não há RF (RF21 cobre criar, atribuir e concluir), US, critério nem tela de cancelamento de tarefa. Também não está documentado o que acontece ao concluir uma tarefa CANCELADA ou ao cancelar uma CONCLUIDA; o mais provável é rejeição, mas isso não está escrito. Recomendação: desenhar TA-3 com uma nota "origem DB-028; sem US".

### 10.3 MT-03 — `Plantao.situacao` (produzir após D-03)

| ID | Transição | Evento | Guarda | Efeito | Autorização | Origem |
|---|---|---|---|---|---|---|
| PL-1 | ● → AGENDADO | `criar(inicio, fim)` | `inicio < fim` (`ck_plantao_periodo`); plantões podem coincidir (DB-005) | `versao = 1`; histórico `CRIADO` | "Usuário autorizado" (US-008); L13 | US-008 CA1; DB-022 |
| PL-i1 | AGENDADO → AGENDADO (interna) | `alterar(...)` | Versão esperada confere | `versao + 1`; histórico `ALTERADO`; N01 | US-008; L13 | US-008 CA2; DEC-S03 |
| PL-i2 | AGENDADO → AGENDADO (interna) | `atribuirResponsavel(membro)` | Versão confere; membro elegível | `versao + 1`; histórico `ATRIBUIDO`; N01 | US-011; L13 | US-011 CA1–CA2 |
| PL-i3 | AGENDADO → AGENDADO (interna) | Troca aceita (TR-2) | Versão confere | Novo responsável; `versao + 1`; histórico `TROCA_ACEITA`; N01 | US-013 | SQ-02 |
| PL-2 | AGENDADO → CANCELADO | `cancelar()` | Versão confere | `versao + 1`; histórico `CANCELADO`; N01; deixa de existir Plantonista Atual por esse plantão | US-008; L13 | US-008 CA3; RF10; doc. 26 L-T04 |

**Rejeitadas:** comando baseado em versão antiga retorna conflito 409, e o plantão continua no estado existente (C-T10, C-T18). Permuta bilateral não existe na V1 (DB-006).

**Lacunas:**
- **R4O-11:** `CONCLUIDO` está no CHECK, mas não tem evento documentado. `historico_plantao.tipo_evento` não inclui CONCLUIDO, e `ck_historico_plantao_versao` exige versão incrementada a cada evento.
- O efeito do cancelamento ou da alteração sobre as trocas pendentes não está documentado (L-TR1).
- Alterar ou cancelar um plantão que já terminou também não está documentado.
- O rótulo "Encerrado" da T04 é derivado do horário, não da `situacao`.

### 10.4 Rede (`RedeCuidado.situacao`) — não desenhar

- **Estados no SQL:** `OPERACIONAL`, que é inicial: DB-002 diz que a rede nasce operacional, e `ativada_em` registra a ativação. `ENCERRADA` não tem evento.
- **O que falta:** nenhum RF, US, critério ou tela trata de encerrar a rede. O SQL não tem coluna `encerrada_em`.
- **Conclusão:** uma máquina hoje teria um único estado alcançável. Depende da decisão D-04.

### 10.5 MT-04 — `Anexo.estadoTecnico` (máquina mínima)

Um estado técnico também tem ciclo de vida. A máquina é pequena, mas tem guardas documentadas.

| ID | Transição | Evento | Guarda | Efeito | Autorização | Origem |
|---|---|---|---|---|---|---|
| AN-1 | ● → PENDENTE | `anexar(arquivo)` | Permissão efetiva sobre o original compatível; exatamente um pai (`ck_anexo_pai`); não anexar a versões | Metadados gravados (`nomeSanitizado`, `mimeValidado`, `tamanhoBytes`, checksum) | US-027 CA1 e CA3 | US-027; DB-013 |
| AN-2 | PENDENTE → VALIDADO | Validação técnica aprovada | Tipo validado no conteúdo, tamanho, verificação de malware | Arquivo acessível conforme a permissão atual do registro pai | Sistema (sem ator humano) | DB-037; doc. 10 (uploads); doc. 31 (ACL exige arquivo validado) |
| AN-3 | PENDENTE → REJEITADO | Validação técnica reprovada | Arquivo inválido | Arquivo não disponibilizado | Sistema | DB-037 ("rejeição de arquivos inválidos") |

**Lacunas:**
- Não está documentado se a validação é síncrona; nesse caso, PENDENTE seria transitório e talvez nem fosse persistido.
- Também não se sabe se REJEITADO fica gravado ou se o arquivo é descartado.
- Nenhuma tela mostra o estado.
- A revisão de anexo está fora da V1 (DB-037).

Recomendação: desenhar com a nota "estado técnico; sem estado de interface".

### 10.6 `Auditoria.resultado` — justificar a ausência

- **O que o atributo é:** `PERMITIDO`, `NEGADO` e `ERRO` classificam um **evento** no momento em que ele é gravado. O registro é evidência imutável (RNF03; DB-038), então não existe evento que mude o resultado depois.
- **Por que não há máquina:** sem transições, não há ciclo de vida. Pela seção 6.2 do material, essa é uma exceção justificada.
- **Texto proposto para o capítulo 17:** "`Auditoria.resultado` registra o desfecho de uma operação e não sofre transições; por isso não tem máquina de estados."

### 10.7 Lista de verificação para o desenho futuro

1. Desenhar MT-01, MT-02 e MT-04; desenhar MT-03 depois de D-03.
2. Cada seta com evento; guardas entre colchetes; efeitos depois de `/`.
3. Transições internas (atribuir, alterar) como transições internas, não como setas para outro estado.
4. Operações rejeitadas (409, 403, replay) **não** viram setas: vão para nota ou tabela de transições.
5. Não desenhar CANCELADA (troca), CONCLUIDO (plantão) nem ENCERRADA (rede) sem decisão.
6. Estados finais marcados; L-TR1 como nota até D-02.

## 11. Análise das propostas de decisão funcional (não aprovadas)

As três propostas são do ChatGPT. Esta seção as confronta com as fontes. **Nenhuma foi registrada como decisão**; quem decide é a equipe (pauta D-02 a D-04 em [PENDENCIAS_PARA_EQUIPE.md, seção G.1](PENDENCIAS_PARA_EQUIPE.md#g1-decisões-da-equipe)).

### 11.1 Troca CANCELADA: cancelamento pelo solicitante enquanto pendente, mediante autorização

| Fonte | Confronto |
|---|---|
| RF09 | "Solicitar, aceitar/recusar e registrar a troca": o cancelamento **não** está no texto |
| US-012 e US-013 | Critérios aprovados não preveem cancelamento → seria critério novo, aprovado no GitHub. O CLAUDE.md proíbe inventar funcionalidade fora do escopo |
| Permissões | A matriz não trata troca. A elegibilidade (Q02) está aberta |
| SQL | CHECK já admite CANCELADA. Não há colunas para quem cancelou nem quando; reutilizar `respondido_por_membro_id` e `respondida_em` mistura cancelamento com resposta. A auditoria cobre a autoria |
| Protótipo | E06-P (troca solicitada) só oferece "Fechar" e "Ver solicitações": faltaria um delta de tela |
| Notificações | RF10 notifica mudanças de plantão. Cancelar o pedido não muda o plantão, então N01 não se aplica, salvo decisão em contrário |
| Concorrência | O cancelamento não altera o plantão, logo **não** precisa da guarda de versão. Precisa de `status = PENDENTE` revalidado atomicamente, para não competir com um aceite (como em C-T09) |

- **Contradições:** nenhuma com regra canônica, mas a proposta amplia o comportamento aprovado.
- **Impacto principal:** sozinha, **não resolve L-TR1**. Uma troca que ficou obsoleta porque o plantão mudou continuaria PENDENTE até o solicitante agir.
- **Alternativa complementar a considerar:** o sistema cancela ou invalida automaticamente as trocas pendentes quando o plantão é alterado ou cancelado.

### 11.2 Plantão CONCLUIDO: conclusão temporal ao término do período, sem comprovação automática dos cuidados

| Fonte | Confronto |
|---|---|
| RF06, US-008 | Criar, alterar e cancelar; nada sobre concluir. Uma conclusão **explícita** seria funcionalidade nova; uma conclusão **temporal** não acrescenta ação de usuário |
| US-011 CA3 | "A condição [de Plantonista Atual] termina com o intervalo": a regra já é temporal e derivada, coerente com a proposta |
| DB-011 | "Ausência de registro ≠ não execução": a parte "sem comprovação automática" é coerente |
| SQL | CONCLUIDO existe no CHECK, mas **não há** `tipo_evento` CONCLUIDO em `historico_plantao`, e `ck_historico_plantao_versao` exige versão incrementada por evento. Persistir a transição exigiria uma rotina agendada (não especificada) e mudança no histórico ou aceitar uma transição sem histórico |
| Protótipo | A T04 já mostra "Encerrado" como rótulo derivado do horário |

- **Contradições:** nenhuma.
- **Alternativa sem impacto estrutural:** tratar "concluído" como **condição derivada** (`fim_em < agora ∧ situacao = AGENDADO`), sem transição persistida. MT-03 ficaria com AGENDADO → CANCELADO e uma nota sobre o encerramento temporal. O valor CONCLUIDO do SQL passaria a ser reservado ou não usado, e retirá-lo exigiria um PR próprio.
- **Impactos comuns às duas alternativas:**
  - definir se um plantão encerrado ainda pode ser alterado ou cancelado;
  - definir o destino das trocas pendentes ao fim do período (L-TR1).

### 11.3 Rede ENCERRADA: preservação do histórico e bloqueio de novas operações de cuidado

| Fonte | Confronto |
|---|---|
| RF03, RF04 | Nenhum requisito trata de encerrar a rede → exigiria **RF e US novos**; enquanto não existirem, `migration_required` |
| DB-001 (A1) | Uma rede histórica por pessoa idosa, sem R2 para o mesmo perfil. Encerrar seria **definitivo** para aquela pessoa, salvo uma reativação, que também não está definida (doc. 42, questão 5) |
| DB-018 | Sem exclusão automática de dado clínico: "preservar histórico" é coerente |
| DB-028 | Proíbe a saída do último Principal ou Profissional. O encerramento seria a única via para uma rede sem esses mínimos e precisa de regra própria |
| RF30 e regra do CSV | Indefinidos após o encerramento: leitura pela Pessoa Idosa, exportação CSV pelo Principal e consulta da auditoria |
| SQL | ENCERRADA existe no CHECK; **não há** `encerrada_em` nem autor do encerramento (só `ativada_em`) |
| Protótipo | Nenhuma tela ou ação |

- **Contradições:** nenhuma, mas há forte interação com DB-001 e DB-028.
- **Impacto:** é a proposta de maior alcance: requisito novo, permissões, leitura pós-encerramento, SQL e telas.
- **Alternativa mínima:** registrar ENCERRADA como **estado reservado, fora do escopo da V1**, sem transição e sem máquina.

## 12. Especificação preliminar — sequência de replay idempotente e conflito de payload

**Cenário escolhido:** concluir tarefa (US-025). É o comando com a idempotência mais documentada: DB-032; doc. 33 §2, §4 e §5; doc. 34 C-T11, C-T12 e C-T22; e o exemplo de execução da US-025. A administração de medicamento (DB-021, `uq_administracao_comando`) segue o mesmo padrão e pode ser citada em nota.

**Participantes:**
- **Já existentes no SQ-G:** «actor» Responsável autorizado; «boundary» Interface (T09); Autorização Contextual; «entity» `ConclusaoTarefa`/`Tarefa`; Serviço de Auditoria.
- **Serviço de Tarefas:** controlador, inferência arquitetural; marcar como `[INFERÊNCIA]`, como no SQ-G.
- **Registro de idempotência:** tabela `idempotencia_comando`. Não é classe dos CL (omissão declarada em `00-mapeamento-eer.md`); usar o estereótipo «entity» com a nota "estrutura técnica".

**Contrato existente (sem acréscimos):**
- **Comando:** `CONCLUIR_TAREFA` com identidade derivada da sessão, rede e recurso validados pelo servidor, `versao_esperada` e `idempotency_key` (doc. 33 §2).
- **Respostas de domínio:** OK, REPLAY_OK, CONFLITO_DESATUALIZADO/409, JA_CONCLUIDA/409, CHAVE_REUTILIZADA_INDEVIDAMENTE, FORBIDDEN/403 e ERRO_TRANSITORIO (doc. 33 §5).
- **Ressalva do próprio documento:** "Status HTTP e mensagens são recomendações de implementação, não novos critérios aprovados."

> **Substituído na Rodada 4P:** a ordem abaixo foi harmonizada em RC-06 (seção 14.6). O replay legítimo é detectado **antes** da rejeição por versão, depois de revalidar a autorização vigente.

**Ordem registrada na Rodada 4O (histórica; doc. 33 §3, passos 1–4):**
1. Autenticar e conferir rede, autor e escopo.
2. Abrir transação e bloquear o recurso.
3. Revalidar a autorização **vigente** e comparar a versão.
4. Só então verificar a repetição.

Consequência: um usuário que perdeu o acesso **não** recebe replay; recebe FORBIDDEN.

| Alternativa (`alt`) | Guarda | Mensagens e efeito | Origem |
|---|---|---|---|
| A — primeira execução | Autorizado ∧ chave nova para (rede, ator) ∧ tarefa PENDENTE no ciclo 1 ∧ versão confere | Registrar comando (`EM_ANDAMENTO`, `payload_sha256`); inserir `ConclusaoTarefa`; tarefa CONCLUIDA, `versao + 1`; comando `CONCLUIDO` com `resultado_minimo`; auditoria; COMMIT; N03 só depois da confirmação | DB-032; doc. 33 §4 passos 2–5; SQL `idempotencia_comando` |
| B — repetição do mesmo comando | Autorizado ∧ mesma chave ∧ mesmo `payload_sha256` ∧ comando `CONCLUIDO` | Retorna o **resultado previamente registrado** (`resultado_minimo`): REPLAY_OK. Sem nova conclusão, sem N03, sem repetir a animação | Doc. 33 §4.7 e §5; C-T11; CI05; exemplo US-025 ("mesmo resultado lógico, sem nova conclusão") |
| C — mesma chave, payload diferente | Autorizado ∧ mesma chave ∧ `payload_sha256` diferente | CHAVE_REUTILIZADA_INDEVIDAMENTE; nada é alterado; o resultado anterior **não** é reutilizado | Doc. 33 §2 e §5; C-T12; CI06; exemplo US-025 |
| D — outro comando sobre tarefa já concluída | Autorizado ∧ chave nova ∧ tarefa já CONCLUIDA | JA_CONCLUIDA/409 com dados mínimos atuais; sem segunda gravação nem N03. **Isto é concorrência, não idempotência** | Doc. 33 §4.6; C-T22; `uq_conclusao_ciclo` |
| E — sem autorização vigente | Autorização negada | FORBIDDEN/403; auditoria em transação separada; nenhum dado protegido exposto; sem replay | Doc. 33 §5; DB-038 |

**Limites das restrições SQL:**

| Restrição | O que garante | O que **não** garante |
|---|---|---|
| `uq_idempotencia_ator_chave` (rede, ator, chave) | Uma linha por chave de cada ator | Não compara payloads; não devolve o resultado anterior |
| `payload_sha256` NOT NULL | Que o hash seja gravado | A comparação e a canonicalização do payload são da aplicação |
| `uq_conclusao_comando` (rede, autor, `chave_idempotencia`) | Uma conclusão por chave | `chave_idempotencia` é **anulável**: com NULL, a UNIQUE não restringe |
| `uq_conclusao_ciclo` + `ck_conclusao_ciclo` | Uma conclusão por tarefa na V1, mesmo com chaves diferentes | Não diferencia replay (B) de conflito (D); quem distingue é a aplicação |
| `ck_idempotencia_estado` | Estados `EM_ANDAMENTO`, `CONCLUIDO`, `FALHOU` | Não define as transições entre eles |
| Todas | Integridade estrutural | Não garantem a ordem autorização → replay nem a emissão única de N03 (L21) |

**Lacunas (vão como nota no diagrama; R4O-13):**
- repetição concorrente enquanto o comando está `EM_ANDAMENTO`;
- se uma chave em `FALHOU` pode ser reutilizada;
- expiração ou retenção das chaves;
- regra de canonicalização do payload;
- relação entre `idempotencia_comando` e as colunas `chave_idempotencia` das tabelas de domínio (dois mecanismos coexistem sem documento que os relacione).

**Suficiência:** a especificação existente basta para desenhar as alternativas A a E sem inventar contrato. **Recomendação:** produzir o diagrama ("SQ-IDEM"), com as lacunas em nota, quando a equipe autorizar a edição do Figma.

## 13. Achados da Rodada 4O

Correções que envolvem requisito, regra, diagrama, protótipo ou SQL são **propostas**; nenhuma foi executada.

| ID | Artefato | Evidência | Impacto | Gravidade | Correção recomendada | Dependências |
|---|---|---|---|---|---|---|
| R4O-01 | Protótipo T06/T07 × `RegistroCuidado.tipo` | Categorias "Mobilidade", "Alimentação", "Hidratação", "Descanso" e "Medicação" × `ck_registro_tipo` (`DIARIO`, `SINTOMA`, `INTERCORRENCIA`); medicação é `AdministracaoMedicamento` (DB-011) | Dado de tela sem domínio correspondente; "Medicação" no diário confunde dois fatos | Média | Escolher: (a) protótipo usa os três tipos do domínio; (b) categoria vira atributo novo (CL e SQL); (c) rótulos tratados como texto livre, não persistidos | D-09; PR de protótipo ou SQL |
| R4O-02 | T08 × `Medicamento` | "Observação/Uso contínuo" sem atributo; "Concentração" e "Forma" num único `apresentacao` | Dado digitado sem destino no modelo | Baixa | Retirar o campo da tela ou acrescentar atributo; documentar que `apresentacao` reúne concentração e forma | D-09 |
| R4O-03 | US-018 × telas | Nenhuma exportação mostra posologia ou horários (`RegimeMedicamento`, `HorarioRegime`); o SQ-03 os abstrai | US sem evidência de tela para o que define | Média | Verificar se existe estado de T08 com posologia; se não, registrar como lacuna do protótipo | D-13 (L17) |
| R4O-04 | T09, T11 | Agrupamento por data sem campo de data no formulário de tarefa; `local` do compromisso exibido em T05 sem campo em T11 | Dados exibidos sem entrada correspondente | Baixa | Registrar como simplificação do protótipo ou acrescentar campos | D-13 (L17) |
| R4O-05 | T09 × DB-007 | "Responsável *" obrigatório × responsável opcional (DB-007; CL02-R04 `0..1`) | Interface mais restritiva que a regra | Baixa | Tornar o campo opcional ou registrar a restrição de interface | D-09 |
| R4O-06 | T10 × CL-03 | Campo único "Consulta ou recomendação"; `Consulta.realizadaEm` não capturado; lista com textos genéricos | Não distingue duas classes nem captura a data da consulta | Média | Separar consulta de recomendação no formulário ou documentar a convenção | D-09; D-13 (L17) |
| R4O-07 | T15 × `InformacaoEmergencia` | Campos estruturados na tela × um texto no CL (`informacao`) e dois no SQL (`orientacoes`, `observacoes`) | Correspondência parcial; nomes divergentes entre CL e SQL | Baixa | Declarar que os rótulos formatam o conteúdo textual, ou estruturar | D-09 |
| R4O-08 | T17 × RF29 | Categoria e papéis do ator exigidos por RF29 não aparecem em T17 nem no CL-03 (existem no SQL) | Requisito parcialmente visível | Baixa | Acrescentar à T17 ou registrar limitação | D-13 (L17) |
| R4O-09 | E06/E07-409 × CL-02 | "Motivo (opcional)" corresponde a `justificativa` (SQL), ausente no CL-02; E07-409 mostra "Status 409" | Omissão de atributo; rótulo mistura resultado da operação com estado | Baixa | Nota no CL-02; rótulo "Resultado: conflito 409" | D-13 (L17) |
| R4O-10 | Regra da troca (SQ-02 × DB-006) | Aceite e recusa exigem versão válida; com o plantão em `v+1`, a troca PENDENTE não tem saída | Estado sem terminação; pedidos obsoletos acumulados | **Alta** | Decidir o cancelamento ou a invalidação (D-02) | D-02 |
| R4O-11 | Plantão × SQL | CONCLUIDO sem evento; `historico_plantao` sem `tipo_evento` CONCLUIDO | Estado inalcançável no desenho atual | Média | D-03: derivado (recomendado) ou persistido com mudança no SQL | D-03 |
| R4O-12 | Tarefa CANCELADA | Origem só em DB-028; sem RF, US, critério nem tela | Transição sem superfície | Baixa | Nota na máquina; decidir se exige US | D-05 |
| R4O-13 | Idempotência | Lacunas de EM_ANDAMENTO, FALHOU, expiração, canonicalização e relação entre os dois mecanismos | Diagrama precisa de nota | Baixa | Registrar no SQ-IDEM; decidir na implementação | — |
| R4O-14 | Linguagem de cobertura | "36/36 com caso de uso ou nota" podia ser lido como 36 casos de uso | Leitura imprecisa na monitoria | Baixa | **Corrigido nesta rodada** (31 + 5) | — |

---

# Rodada 4P — execução das decisões autorizadas

## 14. Especificações finais da Rodada 4P

Derivadas das decisões D-01 a D-08 autorizadas pelo usuário e das regras candidatas RC-01 a RC-07 ([DECISOES_E_REGRAS_CANDIDATAS_M3.md](DECISOES_E_REGRAS_CANDIDATAS_M3.md)). **Estas especificações substituem as das seções 10 e 12** onde forem diferentes; as seções anteriores ficam como registro histórico. Os diagramas da seção 15 seguem esta seção literalmente.

### 14.1 MT-01 — `SolicitacaoTrocaPlantao.status`

| ID | Transição | Evento [guarda] / efeito | Origem |
|---|---|---|---|
| TR-1 | ● → PENDENTE | `solicitar(destinatario, justificativa?)` [solicitante = responsável designado ∧ destinatário com vínculo ativo na mesma rede ∧ plantão AGENDADO e não encerrado] / grava `versaoPlantaoEsperada`, `solicitadaEm` | US-012; RC-07; SQ-02 |
| TR-2 | PENDENTE → ACEITA | `aceitar()` [respondente = destinatário ∧ PENDENTE ∧ versão esperada = versão atual] / plantão recebe novo responsável e `versao + 1`; histórico `TROCA_ACEITA`; outras pendentes invalidadas (TR-5); N01 após o COMMIT | US-013 CA1/CA3; DB-006; DB-022; RC-02 |
| TR-3 | PENDENTE → RECUSADA | `recusar()` [respondente = destinatário ∧ PENDENTE ∧ versão esperada = versão atual] / plantão inalterado; sem N01 | US-013 CA2/CA3; SQ-02 |
| TR-4 | PENDENTE → CANCELADA | `cancelar()` [ator = solicitante ∧ PENDENTE] / motivo "cancelada pelo solicitante", autor e instante; plantão inalterado; sem N01 | RC-01 (D-02) |
| TR-5 | PENDENTE → CANCELADA | `plantaoAlterado` (sistema) [versão esperada ≠ nova versão do plantão] / motivo "invalidada por alteração" ou "por cancelamento"; mesma transação da alteração; sem N01 próprio | RC-02 (D-02) |

- **Operações rejeitadas (sem transição; ficam em nota):** resposta ou cancelamento sobre estado final; resposta perdedora numa disputa concorrente (C-T09); replay (resultado anterior); chave reutilizada com outro payload; ator sem autorização (403 auditado).
- **O que é o 409:** o **resultado da operação rejeitada**. O objeto continua no estado efetivamente existente.
- **Lacuna em nota:** DC-01 (solicitação pendente de plantão encerrado pelo horário).

### 14.2 MT-02 — `Tarefa.status`

| ID | Transição | Evento [guarda] / efeito | Origem |
|---|---|---|---|
| TA-1 | ● → PENDENTE | `criar(titulo, responsavel?)` [ator = Familiar Principal] / ciclo 1, `versao = 1` | US-024; DB-007; O-08 |
| TA-i | interna em PENDENTE | `atribuirResponsavel(m)` [m com vínculo ativo] / responsável definido; o estado não muda | US-024 CA2 |
| TA-2 | PENDENTE → CONCLUIDA | `concluir()` [ator = Familiar Principal ou responsável atribuído ∧ sem conclusão no ciclo 1 ∧ versão confere] / uma `ConclusaoTarefa`; `versao + 1`; auditoria; N03 após o COMMIT | US-025; DB-007; DB-032; O-09 |
| TA-3 | PENDENTE → CANCELADA | `cancelarNoDesligamento()` [dentro da transação de US-006 ∧ tarefa futura do membro desligado não reatribuída ∧ ator = Familiar Principal] / tarefa encerrada; histórico preservado | DB-028; RC-05; O-10 |

**Em nota:** reabertura proibida (ciclo único, `ck_tarefa_ciclo`); segunda conclusão retorna JA_CONCLUIDA/409, sem segunda gravação; operações sobre estado final são rejeitadas.

### 14.3 MT-03 — `Plantao.situacao`

| ID | Transição | Evento [guarda] / efeito | Origem |
|---|---|---|---|
| PL-1 | ● → AGENDADO | `criar(inicio, fim)` [ator = Familiar Principal ∧ inicio < fim] / `versao = 1`; histórico `CRIADO` | US-008 CA1; O-02 |
| PL-i1 | interna | `alterar()` [versão confere] / `versao + 1`; histórico `ALTERADO`; invalida pendentes (RC-02); N01 | US-008 CA2 |
| PL-i2 | interna | `atribuirResponsavel(m)` [versão confere ∧ m elegível] / `versao + 1`; histórico `ATRIBUIDO`; invalida pendentes; N01 | US-011 |
| PL-i3 | interna | `trocaAceita` [TR-2] / novo responsável; `versao + 1`; histórico `TROCA_ACEITA`; N01 | US-013 |
| PL-2 | AGENDADO → CANCELADO (final) | `cancelar()` [versão confere] / `versao + 1`; histórico `CANCELADO`; invalida pendentes; N01; deixa de existir Plantonista Atual por esse plantão | US-008 CA3; RF10 |

**Em nota:**
- "Encerrado" é condição **derivada** (`fim_em ≤ agora ∧ AGENDADO`), não estado persistido.
- CONCLUIDO é valor físico reservado, sem transição na V1 (RC-03).
- O encerramento não comprova cuidados (DB-011).
- Operações sobre plantão encerrado: DC-01.
- Comando com versão antiga retorna conflito, sem transição.

### 14.4 MT-04 — `Anexo.estadoTecnico`

| ID | Transição | Evento [guarda] / efeito | Origem |
|---|---|---|---|
| AN-1 | ● → PENDENTE | `anexar(arquivo)` [permissão efetiva sobre o original ∧ exatamente um pai] / metadados gravados | US-027; DB-013; O-18 |
| AN-2 | PENDENTE → VALIDADO | `validacaoAprovada` (sistema) [tipo validado no conteúdo ∧ tamanho ∧ verificação de malware] / arquivo disponível, acesso herdado do registro pai | DB-037; US-027 CA3 |
| AN-3 | PENDENTE → REJEITADO | `validacaoReprovada` (sistema) [arquivo inválido] / arquivo não disponibilizado | DB-037 |

**Lacunas em nota:** não se sabe se a validação é síncrona ou assíncrona, nem se REJEITADO é gravado. Nenhuma tela mostra o estado técnico.

### 14.5 Ausências justificadas

- **`RedeCuidado`:** um único estado alcançável na V1 (OPERACIONAL); ENCERRADA está reservado e fora do escopo (RC-04, D-04).
- **`Auditoria.resultado`:** classifica um evento imutável, sem transições.

### 14.6 SQ-IDEM — conclusão idempotente de tarefa

**Participantes:**
- «actor» Responsável autorizado;
- «boundary» Interface de Tarefas (T09);
- «control» Serviço de Tarefas `[INFERÊNCIA]`;
- «control» Autorização Contextual;
- «entity» Registro de idempotência (`idempotencia_comando`, estrutura técnica);
- «entity» Tarefa / ConclusaoTarefa;
- «control» Serviço de Auditoria.

**Mensagens comuns:**
1. `concluirTarefa(tarefaId, versaoEsperada, chave)`.
2. `CONCLUIR_TAREFA(sessão, rede, tarefaId, versaoEsperada, chave, payload)`.
3. `verificarAutorizacaoVigente(ator, rede, tarefa)`.

**Fragmento `alt` externo:**
- **[negada]:** `registrarEvento(NEGADO)` em transação separada → `FORBIDDEN (403)`. Nenhum resultado armazenado é revelado.
- **[autorizada]:** `buscarComando(rede, ator, chave)`, seguido do `alt` interno.

**`alt` interno:**

| Operando | Guarda | Mensagens |
|---|---|---|
| A — replay legítimo | chave existe ∧ mesmo `payload_sha256` ∧ CONCLUIDO | `resultadoArmazenado` → `REPLAY_OK`; sem nova conclusão, sem N03 |
| B — chave reutilizada | chave existe ∧ hash diferente | `CHAVE_REUTILIZADA_INDEVIDAMENTE`; nada é alterado |
| C — chave nova | — | `registrarComando(EM_ANDAMENTO, hash)`, `bloquearTarefa()`, `validarEstadoEVersao()` e o `alt` C1–C3 |

**`alt` C1–C3:**
- **C1 [tarefa já CONCLUIDA]:** `JA_CONCLUIDA (409)`.
- **C2 [versão esperada ≠ atual]:** `CONFLITO_DESATUALIZADO (409)`.
- **C3 [PENDENTE ∧ versão confere]:** `inserirConclusao()`, `tarefa → CONCLUIDA, versao + 1`, `comando → CONCLUIDO (resultado_minimo)`, `registrarEvento(PERMITIDO)`, COMMIT → `OK`, com a nota "N03 só depois da confirmação".

**Notas:**
- **Restrições físicas** (`uq_idempotencia_ator_chave`, `uq_conclusao_ciclo`, `ck_conclusao_ciclo`, `uq_conclusao_comando` com chave anulável) × **garantias do serviço** (comparação do hash, ordem autorização → replay, emissão única de N03).
- HTTP e nomes de resposta vêm do doc. 33 §5 e são **recomendações**.
- Não especificados: EM_ANDAMENTO concorrente, FALHOU, expiração e canonicalização.
- O que diverge da seção 12: a seção 12 colocava o replay **depois** da comparação de versão; prevalece a ordem harmonizada de RC-06.

---

# Rodada 4P.1 — saneamento das regressões

## 15. Especificações revisadas (Rodada 4P.1)

Prevalecem sobre a seção 14 onde forem diferentes. Decisões DC-01 a DC-03 autorizadas pelo usuário em 30/11/2026 ([DECISOES_E_REGRAS_CANDIDATAS_M3.md §2.1](DECISOES_E_REGRAS_CANDIDATAS_M3.md#21-decisões-complementares-dc-01-a-dc-03-autorizadas-pelo-usuário-na-rodada-4p1)).

### 15.1 Notação da transição inicial (MT-01 a MT-04)

A transição que parte do pseudoestado inicial **não tem gatilho nem guarda** (UML 2.5, §14.2.3). TR-1, TA-1, PL-1 e AN-1 passaram a exibir só o efeito (`/ …`). As condições de criação aparecem como **nota de pré-condições externas** da operação que cria o objeto (`solicitar`, `criar`, `anexar`). As regras funcionais não mudaram.

### 15.2 MT-01 — alterações

| Item | Antes (§14.1) | Depois |
|---|---|---|
| TR-1 | `solicitar(...) [guarda] / efeito` | Transição inicial `/ grava versaoPlantaoEsperada e solicitadaEm` + nota de pré-condições |
| TR-2, TR-3, TR-4 | Guardas sem o encerramento temporal | Guarda acrescida de `plantão não encerrado` (DC-01) |
| TR-5 | Linha tracejada; gatilho só por alteração | **Linha contínua**; gatilhos `plantaoAlterado, plantaoCancelado, when(plantão.fim_em ≤ agora)` `[status = PENDENTE]`; efeito com motivo conforme o gatilho: INVALIDADA_ALTERACAO, INVALIDADA_CANCELAMENTO ou INVALIDADA_ENCERRAMENTO; origem sistêmica; sem N01 próprio |
| CANCELADA | "motivo, autor e instante (MIG-01 proposto)" | "motivo e origem distinguem TR-4 de TR-5 (MIG-01: proposta, não implementada)" |

O 409 continua representado só em nota, como resultado de operação rejeitada.

### 15.3 MT-02, MT-03 e MT-04 — alterações

- **MT-02:** só a notação inicial; os guardas de TA-2 e TA-3 já citam O-09 e O-10 da matriz, coerentes com a matriz revisada.
- **MT-03:** notação inicial. Guarda `plantão não encerrado` em `alterar()`, `atribuirResponsavel()` e `cancelar()`. Nota derivada com DC-01: ao atingir `fim_em`, operações ordinárias são bloqueadas e as solicitações pendentes são invalidadas (MT-01 TR-5). **Nenhuma transição do plantão é persistida**, e CONCLUIDO continua valor reservado.
- **MT-04:** só a notação inicial; estados e lacunas preservados.

### 15.4 SQ-IDEM — limites transacionais

| Passo | Mensagem revisada | Fundamento |
|---|---|---|
| Autorização | 3 · `verificarAutorizacaoVigente` **fora** da transação; negação audita em transação separada (4) e retorna 403 sem revelar resultado armazenado | DB-038; RC-06 |
| Início | 6 · `BEGIN; buscarComando(rede, ator, chave)` com bloqueio da chave | Doc. 33 §3, passo 2 |
| Replay legítimo | 7 · encerra a transação sem escrita → `REPLAY_OK (resultado_minimo)`, antes de qualquer comparação de versão | DB-032; C-T11; RC-06 |
| Chave reutilizada | 8 · encerra a transação sem escrita → `CHAVE_REUTILIZADA_INDEVIDAMENTE` | C-T12; CI06 |
| Reserva | 9 · `reservarChave(EM_ANDAMENTO, payload_sha256)`, inserção atômica **na mesma transação** (`uq_idempotencia_ator_chave`) — **proposta técnica** | RC-06 (complemento) |
| Bloqueio e revalidação | 10 · `bloquearTarefa(); revalidarAutorizacao(); validarEstadoEVersao()`; se a revalidação falhar: ROLLBACK, 403 e auditoria separada (nota) | Doc. 33 §3, passo 3 |
| Rejeições ordinárias | 11 e 12 · `ROLLBACK` (desfaz a reserva) → `JA_CONCLUIDA (409)` ou `CONFLITO_DESATUALIZADO (409)` | Doc. 33 §3, passo 4; §4.6 |
| Sucesso | 13–15 e 16 · `COMMIT`: conclusão + comando CONCLUIDO + auditoria PERMITIDO | DB-032 |
| Notificação | N03 só depois do COMMIT | Doc. 33 §4.5; RF25 |

**Consequência:** com a reserva na mesma transação, uma rejeição ordinária desfaz a reserva, e **nenhum comando fica EM_ANDAMENTO** por causa dela. Continuam **não especificados**, e não foram inventados: EM_ANDAMENTO persistido por outras causas, reutilização de chave em FALHOU, expiração ou retenção da chave, canonicalização do payload.

### 15.5 Pranchas atualizadas

Os mesmos frames (`8093:3326`, `8094:3326`, `8095:3326`, `8095:3364`, `8096:3326`) foram editados e reexportados em PNG e SVG em 30/11/2026, com checksums atualizados. As pranchas anteriores à Rodada 4P não foram alteradas.

---

# Rodada 4P.2 — integração final

## 16. Correções e validações da Rodada 4P.2

### 16.1 SQ-IDEM — tarefa CANCELADA

O operando C1 tratava só a tarefa CONCLUIDA; uma tarefa CANCELADA com versão esperada válida não caía em nenhum ramo (C3 exige PENDENTE). C1 passou a ser `[tarefa em estado final: CONCLUIDA ou CANCELADA (mesmo com versão esperada válida)]` → `ROLLBACK → 409: JA_CONCLUIDA (concluída) ou rejeição por tarefa cancelada`.

| Verificação | Resultado |
|---|---|
| Tarefa CANCELADA rejeitada mesmo com versão válida | C1 |
| Transação encerrada em todos os ramos | Negação fora da transação; A e B encerram sem escrita; C1 e C2 ROLLBACK; falha de revalidação ROLLBACK (nota); C3 COMMIT |
| Autorização vigente antes de revelar resultado armazenado | Mensagens 3 e 4–5, antes de 6 |
| Replay legítimo antes da rejeição por versão | A, antes de C2 |
| Reserva atômica da chave | 9 (proposta técnica) |
| ROLLBACK nos conflitos | 11 e 12 |
| N03 só depois do sucesso confirmado | Nota após 16 |

Prancha `8096:3326` reexportada (PNG e SVG).

### 16.2 MIG-01 validada

Ver `entrega/sql-eer/v1-1-candidata-mig01/README.md` e `projeto.md` §16.6:
- 34/79/50 → 34/81/56;
- 20/20 testes de domínio e 2/2 de concorrência em MySQL 8.0.46 descartável;
- NULL não burla os CHECKs (N13, N14);
- a FK composta do autor membro é redundante e não é violável isoladamente (N10 é barrado pelo CHECK).

## 17. Sincronização física e congelamento (Rodada 4P.3)

| Verificação | Resultado |
|---|---|
| Modelo Workbench V1.1 | Produzido pelo procedimento nativo (Workbench 8.0.47, Xvfb isolado, sem sudo), sobre cópia da V1 |
| Layout das seis vistas | Posição, largura e cor de todas as figuras iguais às da V1; +2 conexões na geral (81) e em `agenda_tarefas` (32) |
| SQL × Workbench | 34 tabelas, 310 colunas, 156 índices e 81 FKs (colunas, referências, regras): 0 diferenças |
| Novas relações | `fk_troca_encerrada_membro` e `fk_troca_encerrada_usuario`: many=1, mandatory=0, referencedMandatory=0 (pai 0..1, filho 0..*); colunas anuláveis; índices `ix_troca_encerrada_*` |
| CHECKs | 56, verificados só no SQL; não representáveis no modelo Workbench |
| Migração × importação do zero | Estrutura efetiva idêntica (`information_schema` completo), em 8.0.46 e 8.4.11 |
| Testes | 20/20 de domínio, 2/2 de concorrência e precondição PC1, nas duas versões |

Fonte: `entrega/sql-eer/v1-1-candidata-mig01/README.md` e `projeto.md` §16.6.

## 18. Sincronização UML e relacional (Rodada 4P.4)

| Diagrama | Situação | Alteração | Frame (Figma de trabalho) |
|---|---|---|---|
| CL-02 | Versão candidata | Encerramento e autoria `[0..1]`; `cancelar()`, `invalidar(motivo)`; CL02-R07 rebaixada para não cruzar a classe | `8117:3327` |
| UC-02 | Versão candidata | Caso "Cancelar solicitação de troca"; NT-02 (regra automática) | `8118:3326` |
| SQ-02 | Versão candidata | Rejeição 409 de solicitação não pendente; atualização condicional; nota ref para RC-01, RC-02, DC-01 | `8119:3326` |
| DB-B | Versão candidata | 5 colunas e 2 FKs da MIG-01; multiplicidades 0..1 — 0..* na nota | `8120:3326` |
| CL-G | Versão candidata | Só `SolicitacaoTrocaPlantao` | `8121:3326` |
| DB-G | Versão candidata | V1.1, 81 relações; linha de FKs de encerramento | `8122:3326` |
| EER-G | Versão candidata | 81 FKs; `.mwb` V1.1; validação em 8.0.46 e 8.4.11 | `8122:3453` |
| AT-G, SQ-G, UC-G | Omissão didática justificada | Não detalham a troca; cobertura no UC-02, SQ-02 e MT-01/MT-03 | — |

**Multiplicidades das duas novas relações físicas:** conferidas contra o Workbench V1.1 (many=1, mandatory=0, referencedMandatory=0): pai 0..1, filho 0..*. **Método:** os frames foram lidos do Figma canônico (somente leitura) e reconstruídos camada a camada no arquivo de trabalho; os originais não foram tocados. **Contagens:** os números de 79 FKs e 50 CHECKs nas seções 5 e anteriores referem-se à V1 histórica.

## 19. Auditoria individual dos diagramas (complemento da Rodada 4P.4)

Inventário completo em [AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md](AUDITORIA_INDIVIDUAL_DIAGRAMAS_4P4.md). Pontos semânticos alterados:

- **SQ-02 candidato:** guardas com PENDENTE; o 409 vale só para quem está autorizado (não pendente ou versão obsoleta, com o estado atual); o 403 cobre quem não está autorizado (negado e auditado, sem expor a solicitação).
- **UC-02 candidato:** só o solicitante autorizado cancela a própria solicitação pendente.
- **DB-B candidato:** a cardinalidade efetiva 0..1 por ciclo (`uq_conclusao_ciclo`) fica distinguida da cardinalidade física 0..* da FK.
- **Correções visuais:** sem mudança semântica, em CL-01, CL-03, SQ-01, SQ-03, UC-03, DB-A, DB-C1, DB-C2, CL-G e SQ-IDEM.
