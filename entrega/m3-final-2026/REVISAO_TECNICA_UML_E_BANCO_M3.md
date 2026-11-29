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
- **Cobertura de requisitos e US:** a cobertura completa não é papel do UC-G. Ela está nos UC-01–UC-03 e nos 32 casos especificados no capítulo 21: **36/36 US têm caso de uso ou nota sistêmica** (matriz técnica, seção 22.2). As notificações N01–N04 aparecem como consequência, não como caso espontâneo, o que é comportamento sistêmico documentado e não funcionalidade sem modelagem.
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
| 1. Toda US tem caso de uso? | Sim: 36/36 com caso de uso ou nota sistêmica | Matriz técnica; capítulo 21 |
| 2. Todo dado do wireframe é atributo? | **Não verificado sistematicamente.** Os CL são seletivos e o vínculo tela → componente (17/17) não é tela → atributo | Achado R4N-08 |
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
| R4N-08 | Revisão cruzada (pergunta 2) | Nenhuma conferência sistemática tela → atributo | Acadêmico | Média | Rodada técnica: listar os dados exibidos nas 17 telas e mapear para atributos dos CL ou declarar omissão | Executável pelos agentes |
| R4N-09 | Fonte da aula (L05) | HTML original fora do ambiente local e não versionado; resumo baseado em outra fonte (PDF) | Acadêmico: rastreabilidade das diretrizes | Baixa | Disponibilizar o HTML localmente (sem publicar) e registrar a validação do resumo | Equipe; autorização para versionar |

## 7. Insumos novos para decisões

- **L22 — dicionário preliminar:** a revalidação confirmou que o dicionário físico (`DICIONARIO_DE_DADOS_V1.md`) cobre as 79 FKs e as UNIQUEs e CHECKs usados nos recortes, sem divergência. **Recomendação técnica:** marcar o dicionário preliminar como histórico, com remissão ao físico, em vez de atualizá-lo.
- **L24 / L28 — rastreabilidade:**
  - 24 das 79 FKs têm associação correspondente nos CL-01–CL-03 e as 24 conferem.
  - A ligação caso → classe item a item continua sem fonte.
  - **Recomendação técnica:** aprovar a matriz por grupo, como está, e acrescentar como evidência a correspondência FK ↔ associação desta revisão.
- **L32 — formatos editáveis:** a leitura direta do `.mwb` e do SQL bastou para revalidar toda a modelagem física; para o banco, o par SQL + `.mwb` é o formato editável completo. As 4 máquinas ou SQs eventualmente produzidos entrariam no Figma junto das demais pranchas, e a decisão D6 afeta só a exportação das pranchas.
