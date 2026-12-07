# Dicionário de dados físico — V1

**Projeto:** Rede de Apoio a Cuidadores de Idosos · **Entrega:** Milestone 3 (Final), 2026 · **Rodada:** 4J (2026-11-28)

> **Natureza:** documentação gerada do [SQL consolidado](arquivos/sql/01_schema_completo_v1.sql) (`main` @ `51bb001`; arquivo inalterado desde `a5ca4aa`, 13/10/2026). **Não** altera o SQL, o modelo Workbench nem o [dicionário preliminar](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/09_BANCO_DE_DADOS/03_DICIONARIO_DE_DADOS.md), que continua como registro histórico. A estrutura descrita é a do DDL; ela **não** comprova autorização, regras de negócio nem comportamento da aplicação ([seção 16.1](projeto.md#161-modelo-físico)).

> **Referência atual (decisão D-14, Rodada 4P):** este dicionário documenta a V1 histórica e o delta MIG-01. A V1.1 MIG-01 é a versão física adotada para a entrega e sua extração integral consta no capítulo 16. D-14 classifica o dicionário preliminar como referência histórica.

## 1. Fontes e método

| Fonte | Uso | Situação |
|---|---|---|
| [`01_schema_completo_v1.sql`](arquivos/sql/01_schema_completo_v1.sql) | Colunas, tipos, nulidade, padrões, PK, FK, UNIQUE, CHECK, índices e comentários | Pacote único de importação, validado em MySQL 8.4.11 em 13/10/2026 ([relatório](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/RELATORIO_FINAL.md)) |
| [`estrutura_fisica.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/estrutura_fisica.json) | Conferência das FKs (colunas e ordem), dos CHECKs e dos índices PK/UNIQUE | Extraído do MySQL real na validação de 13/10/2026 |
| [`02_manifest_estrutura.json`](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/entrega/sql-eer/02_manifest_estrutura.json) | Lista de tabelas, arquivo SQL de origem e UNIQUE secundárias | Manifesto estrutural |
| [Decisões V1](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/10_IMPLEMENTACAO/DECISOES_V1_HOMOLOGADAS.md) (DB-001–DB-038) | Responsabilidades que o DDL não garante | Canônico |
| [PR #126](https://github.com/webkauadev/rede-de-apoio/pull/126) @ `2808cf9` (Draft, não mesclado) | Finalidade de negócio por tabela e vínculos DB-xxx → tabela | **Análise**, não fonte canônica; base `4712047`, com SQL idêntico ao atual |

**Método:** o DDL foi lido por script, sem execução de SQL. Cada tabela foi isolada pelo `CREATE TABLE`, e seus itens foram classificados em coluna, PK, UNIQUE, índice, CHECK e FK. As FKs foram conferidas coluna a coluna e na ordem contra o `estrutura_fisica.json`; os CHECKs, pelo nome; as UNIQUE, contra o manifesto.

| Item | SQL (contagem do script) | Conferência |
|---|---:|---|
| Tabelas | 34 | = manifesto (34) |
| Colunas | 305 | = comparação SQL↔MWB (305, [seção 16.2](projeto.md#162-modelo-eer-editável)) |
| Colunas geradas (`GENERATED ALWAYS AS`) | 6 | — |
| PRIMARY KEY | 34 | = `estrutura_fisica.json` |
| FOREIGN KEY | 79 | = `estrutura_fisica.json`, colunas e ordem idênticas |
| CHECK | 50 | = `estrutura_fisica.json`, nomes idênticos |
| UNIQUE secundárias | 44 | = manifesto |
| Índices não únicos declarados (`KEY`) | 71 | O MySQL cria também índices implícitos para FKs, não listados aqui |

**Legenda das colunas:** "Nulo" = SIM quando a coluna aceita `NULL`. "Padrão" reproduz o `DEFAULT` do DDL. "Observação" reúne `AUTO_INCREMENT`, a expressão de colunas geradas e o comentário do SQL, sem tradução. Nomes de CHECK, FK e índices são os do DDL.

## 2. Responsabilidades fora do DDL (todas as tabelas)

O próprio SQL e as decisões V1 registram o que a estrutura **não** garante. Essas responsabilidades são da aplicação e não foram testadas nesta documentação:

- **Bootstrap da rede (DB-002):** criar a rede com exatamente um Principal e ao menos um Profissional na mesma transação; "DDL nao consegue assegurar minimo" (cabeçalho do SQL).
- **Principal único (DB-004):** o DDL indexa no máximo um Principal ativo; a existência mínima e a serialização dependem da transação do backend.
- **Destinatário da N02 (DB-030):** só o membro designado que estiver de plantão, sem fallback.
- **Imutabilidade (RN-005, DB-008/034/035):** não há triggers nem permissões no SQL ("No grants, triggers, stored procedures"); impedir `UPDATE`/`DELETE` nos originais é responsabilidade da aplicação e da operação do banco.
- **Autorização contextual e auditoria de negações:** "Esquema nao substitui autorizacao atual e auditabilidade na API" (cabeçalho do SQL).
- **LGPD, horário de verão e auditabilidade em ambiente real (DB-018/033/038):** exigem validação antes de dados pessoais reais.

## 3. Índice das tabelas

Agrupamento e finalidade de negócio do PR #126 (análise); comentário de tabela do SQL.

| # | Tabela | Grupo (PR #126) | Arquivo SQL de origem | Colunas | FKs | CHECKs | UNIQUE | Comentário do SQL |
|---|---|---|---|---:|---:|---:|---:|---|
| 1 | [`usuario`](#usuario) | Identidade, acesso e rede | `001_rede_de_apoio_schema.sql` | 8 | 0 | 1 | 2 | — |
| 2 | [`convite_cadastro_cuidador`](#convite_cadastro_cuidador) | Identidade, acesso e rede | `003_convite_cadastro_cuidador.sql` | 11 | 1 | 6 | 3 | — |
| 3 | [`cadastro_rate_limit`](#cadastro_rate_limit) | Identidade, acesso e rede | `004_cadastro_rate_limit.sql` | 3 | 0 | 0 | 0 | — |
| 4 | [`sessao_usuario`](#sessao_usuario) | Identidade, acesso e rede | `005_sessoes_login.sql` | 6 | 1 | 1 | 0 | — |
| 5 | [`login_rate_limit`](#login_rate_limit) | Identidade, acesso e rede | `005_sessoes_login.sql` | 3 | 0 | 0 | 0 | — |
| 6 | [`pessoa_idosa`](#pessoa_idosa) | Identidade, acesso e rede | `001_rede_de_apoio_schema.sql` | 8 | 2 | 1 | 2 | — |
| 7 | [`rede_cuidado`](#rede_cuidado) | Identidade, acesso e rede | `001_rede_de_apoio_schema.sql` | 8 | 2 | 2 | 2 | V1: no maximo uma rede por pessoa. Bootstrap completo na transacao (Principal+Profissional) |
| 8 | [`membro_rede`](#membro_rede) | Identidade, acesso e rede | `001_rede_de_apoio_schema.sql` | 9 | 3 | 3 | 3 | — |
| 9 | [`atribuicao_papel_familiar`](#atribuicao_papel_familiar) | Identidade, acesso e rede | `001_rede_de_apoio_schema.sql` | 10 | 2 | 3 | 2 | — |
| 10 | [`habilitacao_acesso_idoso`](#habilitacao_acesso_idoso) | Identidade, acesso e rede | `001_rede_de_apoio_schema.sql` | 10 | 3 | 4 | 2 | — |
| 11 | [`plantao`](#plantao) | Escala e atividades | `001_rede_de_apoio_schema.sql` | 10 | 3 | 3 | 1 | — |
| 12 | [`solicitacao_troca_plantao`](#solicitacao_troca_plantao) | Escala e atividades | `001_rede_de_apoio_schema.sql` | 11 | 4 | 2 | 0 | V1: troca de responsavel de um unico plantao, sem permuta bilateral |
| 13 | [`historico_plantao`](#historico_plantao) | Escala e atividades | `001_rede_de_apoio_schema.sql` | 11 | 4 | 2 | 1 | Historico append only de escala distinto da auditoria de seguranca |
| 14 | [`tarefa`](#tarefa) | Escala e atividades | `001_rede_de_apoio_schema.sql` | 12 | 3 | 2 | 1 | — |
| 15 | [`conclusao_tarefa`](#conclusao_tarefa) | Escala e atividades | `001_rede_de_apoio_schema.sql` | 10 | 3 | 1 | 2 | — |
| 16 | [`compromisso`](#compromisso) | Escala e atividades | `001_rede_de_apoio_schema.sql` | 11 | 3 | 1 | 1 | — |
| 17 | [`medicamento`](#medicamento) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 8 | 2 | 0 | 1 | — |
| 18 | [`regime_medicamento`](#regime_medicamento) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 9 | 2 | 2 | 2 | Atualizacoes de regime criam novo registro/versionamento do plano |
| 19 | [`horario_regime`](#horario_regime) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 9 | 1 | 1 | 2 | — |
| 20 | [`ocorrencia_programada`](#ocorrencia_programada) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 9 | 4 | 2 | 4 | — |
| 21 | [`administracao_medicamento`](#administracao_medicamento) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 11 | 5 | 1 | 3 | — |
| 22 | [`registro_cuidado`](#registro_cuidado) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 8 | 2 | 1 | 1 | RN-005/006: registro de cuidado original preservado |
| 23 | [`correcao_registro_cuidado`](#correcao_registro_cuidado) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 9 | 2 | 1 | 1 | — |
| 24 | [`consulta`](#consulta) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 8 | 3 | 0 | 1 | V1: consulta pode ser independente de compromisso |
| 25 | [`recomendacao`](#recomendacao) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 7 | 3 | 0 | 0 | — |
| 26 | [`correcao_consulta`](#correcao_consulta) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 9 | 2 | 1 | 1 | — |
| 27 | [`correcao_administracao_medicamento`](#correcao_administracao_medicamento) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 9 | 2 | 1 | 1 | — |
| 28 | [`anexo`](#anexo) | Saúde e histórico | `001_rede_de_apoio_schema.sql` | 13 | 4 | 2 | 1 | V1: anexo aponta para exatamente um registro original, nunca para correcao |
| 29 | [`contato_importante`](#contato_importante) | Apoio e emergência | `001_rede_de_apoio_schema.sql` | 10 | 2 | 1 | 0 | — |
| 30 | [`informacao_emergencia`](#informacao_emergencia) | Apoio e emergência | `001_rede_de_apoio_schema.sql` | 7 | 2 | 0 | 1 | — |
| 31 | [`preferencia_notificacao`](#preferencia_notificacao) | Infraestrutura e governança | `001_rede_de_apoio_schema.sql` | 6 | 2 | 1 | 1 | Preferencia dos receptores opcionais, NAO desliga N01/N02/N03/N04 obrigatorios |
| 32 | [`entrega_tecnica_notificacao`](#entrega_tecnica_notificacao) | Infraestrutura e governança | `001_rede_de_apoio_schema.sql` | 10 | 2 | 2 | 1 | — |
| 33 | [`idempotencia_comando`](#idempotencia_comando) | Infraestrutura e governança | `001_rede_de_apoio_schema.sql` | 9 | 2 | 1 | 1 | Comparar payload hash no servico e serializar recurso para no duplicate effect |
| 34 | [`auditoria`](#auditoria) | Infraestrutura e governança | `001_rede_de_apoio_schema.sql` | 13 | 3 | 1 | 0 | — |

## 4. Tabelas

### usuario

- **Finalidade (PR #126, análise):** Identidade autenticável, email normalizado, categoria CUIDADOR/PESSOA_IDOSA, hash de senha. Distinção registrada: identidade não atribui papel.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF01, RF02, RF03, RF11, RF30, RNF01, RNF03; DB-016, DB-017, DB-020, DB-024, DB-025, DB-038.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `usuario_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `nome` | `VARCHAR(160)` | NÃO | — | — |
| `email_normalizado` | `VARCHAR(254)` | NÃO | — | — |
| `senha_hash` | `VARCHAR(255)` | SIM | — | Argon2id; NULL enquanto conta por convite nao for ativada |
| `tipo_acesso` | `VARCHAR(16)` | NÃO | `'CUIDADOR'` | — |
| `telefone` | `VARCHAR(32)` | SIM | — | — |
| `ativo` | `BOOLEAN` | NÃO | `TRUE` | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `usuario_id`
- **FKs:** nenhuma.
- **UNIQUE:** `uq_usuario_email` (`email_normalizado`); `uq_usuario_tipo` (`usuario_id, tipo_acesso`)
- **Índices:** nenhum índice não único declarado.
- **CHECKs:**
  - `ck_usuario_tipo`: `tipo_acesso IN ('CUIDADOR','PESSOA_IDOSA')`

### convite_cadastro_cuidador

- **Finalidade (PR #126, análise):** Convite individual para criar conta CUIDADOR, de uso único e token em hash. Distinção registrada: convite ≠ autorização de cuidado.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF01; nenhuma decisão DB-xxx associada.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `convite_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `email_normalizado` | `VARCHAR(254)` | NÃO | — | — |
| `token_hash` | `CHAR(64) ascii/ascii_bin` | NÃO | — | SHA-256 hexadecimal do token aleatorio; nunca token em claro |
| `origem_emissao` | `VARCHAR(24)` | NÃO | — | — |
| `emitido_por_usuario_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `expira_em` | `DATETIME(6)` | NÃO | — | — |
| `usado_em` | `DATETIME(6)` | SIM | — | — |
| `revogado_em` | `DATETIME(6)` | SIM | — | — |
| `email_convite_aberto` | `VARCHAR(254)` | SIM | — | gerada (STORED): `CASE WHEN usado_em IS NULL AND revogado_em IS NULL THEN email_normalizado ELSE NULL END` |
| `bootstrap_aberto` | `TINYINT` | SIM | — | gerada (STORED): `CASE WHEN origem_emissao = 'OPERADOR_BOOTSTRAP' AND usado_em IS NULL AND revogado_em IS NULL THEN 1 ELSE NULL END` |

- **PK:** `convite_id`
- **FKs:**
  - `fk_convite_cuidador_emitente`: (`emitido_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_convite_cuidador_token` (`token_hash`); `uq_convite_cuidador_email_aberto` (`email_convite_aberto`); `uq_convite_cuidador_bootstrap_aberto` (`bootstrap_aberto`)
- **Índices:** `ix_convite_cuidador_emitente` (`emitido_por_usuario_id`); `ix_convite_cuidador_email_historico` (`email_normalizado, criado_em`)
- **CHECKs:**
  - `ck_convite_cuidador_origem`: `origem_emissao IN ('OPERADOR_BOOTSTRAP', 'PRINCIPAL')`
  - `ck_convite_cuidador_emitente`: `(origem_emissao = 'OPERADOR_BOOTSTRAP' AND emitido_por_usuario_id IS NULL) OR (origem_emissao = 'PRINCIPAL' AND emitido_por_usuario_id IS NOT NULL)`
  - `ck_convite_cuidador_expiracao`: `expira_em > criado_em`
  - `ck_convite_cuidador_uso`: `usado_em IS NULL OR usado_em >= criado_em`
  - `ck_convite_cuidador_revogacao`: `revogado_em IS NULL OR revogado_em >= criado_em`
  - `ck_convite_cuidador_exclusividade`: `usado_em IS NULL OR revogado_em IS NULL`

### cadastro_rate_limit

- **Finalidade (PR #126, análise):** Contador técnico de tentativas no cadastro. Distinção registrada: não é domínio clínico.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF01; DB-016.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `chave` | `CHAR(64) ascii/ascii_bin` | NÃO | — | — |
| `janela_em` | `DATETIME(6)` | NÃO | — | — |
| `tentativas` | `INT UNSIGNED` | NÃO | — | — |

- **PK:** `chave`
- **FKs:** nenhuma.
- **UNIQUE:** nenhuma secundária.
- **Índices:** nenhum índice não único declarado.
- **CHECKs:** nenhum.

### sessao_usuario

- **Finalidade (PR #126, análise):** Sessão temporária, hash de token, expiração e revogação. Distinção registrada: cookie seguro no app.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF02; DB-016.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `token_hash` | `CHAR(64) ascii/ascii_bin` | NÃO | — | — |
| `usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `credencial_hash` | `CHAR(64) ascii/ascii_bin` | NÃO | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | — | — |
| `expira_em` | `DATETIME(6)` | NÃO | — | — |
| `revogado_em` | `DATETIME(6)` | SIM | — | — |

- **PK:** `token_hash`
- **FKs:**
  - `fk_sessao_usuario`: (`usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** nenhuma secundária.
- **Índices:** `ix_sessao_usuario` (`usuario_id, revogado_em, expira_em`); `ix_sessao_expira` (`expira_em`)
- **CHECKs:**
  - `ck_sessao_expira`: `expira_em > criado_em`

### login_rate_limit

- **Finalidade (PR #126, análise):** Contador técnico de tentativas de login. Distinção registrada: bloqueio no servidor.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF02; DB-016.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `chave` | `CHAR(64) ascii/ascii_bin` | NÃO | — | — |
| `janela_em` | `DATETIME(6)` | NÃO | — | — |
| `tentativas` | `INT UNSIGNED` | NÃO | — | — |

- **PK:** `chave`
- **FKs:** nenhuma.
- **UNIQUE:** nenhuma secundária.
- **Índices:** `ix_login_janela` (`janela_em`)
- **CHECKs:** nenhum.

### pessoa_idosa

- **Finalidade (PR #126, análise):** Perfil da pessoa cuidada, possível vínculo a conta própria. Distinção registrada: pode preceder rede.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF03, RF30; DB-001, DB-002, DB-017, DB-025.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `usuario_titular_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `tipo_titular_exigido` | `VARCHAR(16)` | NÃO | `'PESSOA_IDOSA'` | — |
| `nome` | `VARCHAR(160)` | NÃO | — | — |
| `data_nascimento` | `DATE` | SIM | — | — |
| `ativo` | `BOOLEAN` | NÃO | `TRUE` | — |
| `cadastrado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `pessoa_idosa_id`
- **FKs:**
  - `fk_pessoa_conta_tipo`: (`usuario_titular_id, tipo_titular_exigido`) → `usuario` (`usuario_id, tipo_acesso`)
  - `fk_pessoa_cadastrante`: (`cadastrado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_pessoa_titular` (`usuario_titular_id`); `uq_pessoa_titular_par` (`pessoa_idosa_id, usuario_titular_id`)
- **Índices:** `ix_pessoa_cadastrante` (`cadastrado_por_usuario_id`)
- **CHECKs:**
  - `ck_pessoa_titular_tipo`: `tipo_titular_exigido = 'PESSOA_IDOSA'`

### rede_cuidado

- **Finalidade (PR #126, análise):** Unidade de contexto do cuidado; uma por pessoa na V1. Distinção registrada: estado operacional mínimo depende de transação.
- **Comentário do SQL:** V1: no maximo uma rede por pessoa. Bootstrap completo na transacao (Principal+Profissional)
- **Requisitos e decisões associados (PR #126, análise):** RF03, RF04, RNF03; DB-001, DB-002, DB-004, DB-012, DB-020, DB-038.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `nome` | `VARCHAR(160)` | NÃO | — | — |
| `situacao` | `VARCHAR(20)` | NÃO | `'OPERACIONAL'` | — |
| `versao` | `INT UNSIGNED` | NÃO | `1` | — |
| `criada_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `criada_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `ativada_em` | `DATETIME(6)` | SIM | — | — |

- **PK:** `rede_id`
- **FKs:**
  - `fk_rede_pessoa`: (`pessoa_idosa_id`) → `pessoa_idosa` (`pessoa_idosa_id`)
  - `fk_rede_criador`: (`criada_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_rede_pessoa` (`rede_id, pessoa_idosa_id`); `uq_rede_idoso_v1` (`pessoa_idosa_id`)
- **Índices:** `ix_rede_pessoa_situacao` (`pessoa_idosa_id, situacao`); `ix_rede_criador` (`criada_por_usuario_id`)
- **CHECKs:**
  - `ck_rede_situacao`: `situacao IN ('OPERACIONAL','ENCERRADA')`
  - `ck_rede_versao`: `versao >= 1`

### membro_rede

- **Finalidade (PR #126, análise):** Participação/episódio de CUIDADOR na rede, categoria e vigência. Distinção registrada: não confundir pessoa com vínculo.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF04, RF05, RF08, RF17, RF30, RNF01; DB-002, DB-003, DB-004, DB-005, DB-020, DB-025, DB-026, DB-027, DB-028, DB-030.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `membro_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `tipo_usuario_exigido` | `VARCHAR(16)` | NÃO | `'CUIDADOR'` | — |
| `categoria` | `VARCHAR(24)` | NÃO | — | — |
| `vinculado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `desvinculado_em` | `DATETIME(6)` | SIM | — | — |
| `vinculado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `usuario_vinculado_ativo` | `BIGINT UNSIGNED` | SIM | — | gerada (STORED): `CASE WHEN desvinculado_em IS NULL THEN usuario_id ELSE NULL END` |

- **PK:** `membro_id`
- **FKs:**
  - `fk_membro_rede`: (`rede_id`) → `rede_cuidado` (`rede_id`)
  - `fk_membro_usuario_tipo`: (`usuario_id, tipo_usuario_exigido`) → `usuario` (`usuario_id, tipo_acesso`)
  - `fk_membro_vinculador`: (`vinculado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_membro_escopo` (`rede_id, membro_id`); `uq_membro_escopo_categoria` (`rede_id, membro_id, categoria`); `uq_membro_usuario_ativo` (`rede_id, usuario_vinculado_ativo`)
- **Índices:** `ix_membro_usuario_hist` (`usuario_id, rede_id, vinculado_em`); `ix_membro_registrador` (`vinculado_por_usuario_id`)
- **CHECKs:**
  - `ck_membro_tipo_usuario`: `tipo_usuario_exigido = 'CUIDADOR'`
  - `ck_membro_categoria`: `categoria IN ('FAMILIAR','PROFISSIONAL_SAUDE')`
  - `ck_membro_periodo`: `desvinculado_em IS NULL OR desvinculado_em >= vinculado_em`

### atribuicao_papel_familiar

- **Finalidade (PR #126, análise):** Concessão de papéis familiares por vínculo, com histórico e Principal único vigente. Distinção registrada: FK bloqueia papel de profissional.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF04, RF05, RNF01; DB-002, DB-003, DB-004, DB-019, DB-026, DB-027, DB-028.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `atribuicao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `membro_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `categoria_exigida` | `VARCHAR(24)` | NÃO | `'FAMILIAR'` | — |
| `papel` | `VARCHAR(16)` | NÃO | — | — |
| `concedido_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `revogado_em` | `DATETIME(6)` | SIM | — | — |
| `concedido_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `principal_ativo_rede` | `BIGINT UNSIGNED` | SIM | — | gerada (STORED): `CASE WHEN papel = 'PRINCIPAL' AND revogado_em IS NULL THEN rede_id ELSE NULL END` |
| `papel_ativo_membro` | `BIGINT UNSIGNED` | SIM | — | gerada (STORED): `CASE WHEN revogado_em IS NULL THEN membro_id ELSE NULL END` |

- **PK:** `atribuicao_id`
- **FKs:**
  - `fk_papel_membro_familiar`: (`rede_id, membro_id, categoria_exigida`) → `membro_rede` (`rede_id, membro_id, categoria`)
  - `fk_papel_concedente`: (`concedido_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_papel_principal_rede` (`principal_ativo_rede`); `uq_papel_vigente_membro` (`rede_id, papel, papel_ativo_membro`)
- **Índices:** `ix_papel_membro_hist` (`rede_id, membro_id, concedido_em`); `ix_papel_concedente` (`concedido_por_usuario_id`)
- **CHECKs:**
  - `ck_papel_categoria`: `categoria_exigida = 'FAMILIAR'`
  - `ck_papel_tipo`: `papel IN ('PRINCIPAL','APOIO','EMERGENCIA')`
  - `ck_papel_periodo`: `revogado_em IS NULL OR revogado_em >= concedido_em`

### habilitacao_acesso_idoso

- **Finalidade (PR #126, análise):** Convite de ativação da conta titular, separada da conta CUIDADOR. Distinção registrada: senha pelo próprio titular.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF30; DB-017.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `habilitacao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `usuario_titular_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `solicitada_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `token_hash` | `CHAR(64)` | NÃO | — | Somente SHA-256 do token de alta entropia; nunca texto em claro |
| `criada_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `expira_em` | `DATETIME(6)` | NÃO | — | — |
| `usada_em` | `DATETIME(6)` | SIM | — | — |
| `revogada_em` | `DATETIME(6)` | SIM | — | — |
| `convite_corrente_pessoa_id` | `BIGINT UNSIGNED` | SIM | — | gerada (STORED): `CASE WHEN usada_em IS NULL AND revogada_em IS NULL THEN pessoa_idosa_id ELSE NULL END` |

- **PK:** `habilitacao_id`
- **FKs:**
  - `fk_habilitacao_pessoa_titular`: (`pessoa_idosa_id, usuario_titular_id`) → `pessoa_idosa` (`pessoa_idosa_id, usuario_titular_id`)
  - `fk_habilitacao_titular`: (`usuario_titular_id`) → `usuario` (`usuario_id`)
  - `fk_habilitacao_solicitante`: (`solicitada_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_habilitacao_token_hash` (`token_hash`); `uq_convite_aberto_pessoa` (`convite_corrente_pessoa_id`)
- **Índices:** `ix_habilitacao_titular` (`usuario_titular_id`); `ix_habilitacao_autor` (`solicitada_por_usuario_id`)
- **CHECKs:**
  - `ck_habilitacao_prazo`: `expira_em > criada_em`
  - `ck_habilitacao_usada`: `usada_em IS NULL OR usada_em >= criada_em`
  - `ck_habilitacao_revogada`: `revogada_em IS NULL OR revogada_em >= criada_em`
  - `ck_habilitacao_nao_ambos`: `usada_em IS NULL OR revogada_em IS NULL`

### plantao

- **Finalidade (PR #126, análise):** Escala, intervalo, responsável, versão e situação. Distinção registrada: sobreposição permitida.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF06, RF07, RF08, RF09, RF10, RF17; DB-005, DB-006, DB-015, DB-022, DB-028, DB-030.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `plantao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `membro_responsavel_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `inicio_em` | `DATETIME(6)` | NÃO | — | — |
| `fim_em` | `DATETIME(6)` | NÃO | — | — |
| `situacao` | `VARCHAR(16)` | NÃO | `'AGENDADO'` | — |
| `versao` | `INT UNSIGNED` | NÃO | `1` | — |
| `criado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `atualizado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `plantao_id`
- **FKs:**
  - `fk_plantao_rede`: (`rede_id`) → `rede_cuidado` (`rede_id`)
  - `fk_plantao_membro`: (`rede_id, membro_responsavel_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_plantao_criador`: (`criado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_plantao_escopo` (`rede_id, plantao_id`)
- **Índices:** `ix_plantao_rede_tempo` (`rede_id, inicio_em, fim_em`); `ix_plantao_responsavel` (`rede_id, membro_responsavel_id, inicio_em`); `ix_plantao_criador` (`criado_por_usuario_id`)
- **CHECKs:**
  - `ck_plantao_periodo`: `inicio_em < fim_em`
  - `ck_plantao_versao`: `versao >= 1`
  - `ck_plantao_situacao`: `situacao IN ('AGENDADO','CANCELADO','CONCLUIDO')`

### solicitacao_troca_plantao

- **Finalidade (PR #126, análise):** Pedido/resposta de mudança de responsável e versão esperada. Distinção registrada: aceitar/refusar é serviço transacional.
- **Comentário do SQL:** V1: troca de responsavel de um unico plantao, sem permuta bilateral
- **Requisitos e decisões associados (PR #126, análise):** RF09; DB-006.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `troca_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `plantao_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `versao_plantao_esperada` | `INT UNSIGNED` | NÃO | — | — |
| `solicitante_membro_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `destinatario_membro_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `respondido_por_membro_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `status` | `VARCHAR(16)` | NÃO | `'PENDENTE'` | — |
| `justificativa` | `TEXT` | SIM | — | — |
| `solicitada_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `respondida_em` | `DATETIME(6)` | SIM | — | — |

- **PK:** `troca_id`
- **FKs:**
  - `fk_troca_plantao`: (`rede_id, plantao_id`) → `plantao` (`rede_id, plantao_id`)
  - `fk_troca_solicitante`: (`rede_id, solicitante_membro_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_troca_destinatario`: (`rede_id, destinatario_membro_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_troca_respondente`: (`rede_id, respondido_por_membro_id`) → `membro_rede` (`rede_id, membro_id`)
- **UNIQUE:** nenhuma secundária.
- **Índices:** `ix_troca_plantao_status` (`rede_id, plantao_id, status`); `ix_troca_solicitante` (`rede_id, solicitante_membro_id`); `ix_troca_destinatario` (`rede_id, destinatario_membro_id`); `ix_troca_respondente` (`rede_id, respondido_por_membro_id`)
- **CHECKs:**
  - `ck_troca_status`: `status IN ('PENDENTE','ACEITA','RECUSADA','CANCELADA')`
  - `ck_troca_versao`: `versao_plantao_esperada >= 1`

### historico_plantao

- **Finalidade (PR #126, análise):** Histórico de alterações efetivas dos plantões. Distinção registrada: fato de negócio ≠ log técnico.
- **Comentário do SQL:** Historico append only de escala distinto da auditoria de seguranca
- **Requisitos e decisões associados (PR #126, análise):** RF06, RF09, RF10; DB-006, DB-022.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `evento_plantao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `plantao_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `membro_anterior_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `membro_novo_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `versao_anterior` | `INT UNSIGNED` | NÃO | — | — |
| `versao_nova` | `INT UNSIGNED` | NÃO | — | — |
| `tipo_evento` | `VARCHAR(22)` | NÃO | — | — |
| `operado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `ocorrido_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `operacao_correlacao_id` | `CHAR(36)` | SIM | — | — |

- **PK:** `evento_plantao_id`
- **FKs:**
  - `fk_historico_plantao`: (`rede_id, plantao_id`) → `plantao` (`rede_id, plantao_id`)
  - `fk_historico_membro_antes`: (`rede_id, membro_anterior_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_historico_membro_depois`: (`rede_id, membro_novo_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_historico_ator`: (`operado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_historico_plantao_versao` (`rede_id, plantao_id, versao_nova`)
- **Índices:** `ix_historico_plantao` (`rede_id, plantao_id, ocorrido_em`); `ix_historico_membro_antes` (`rede_id, membro_anterior_id`); `ix_historico_membro_depois` (`rede_id, membro_novo_id`); `ix_historico_ator` (`operado_por_usuario_id`)
- **CHECKs:**
  - `ck_historico_plantao_evento`: `tipo_evento IN ('CRIADO','ATRIBUIDO','ALTERADO','CANCELADO','TROCA_ACEITA')`
  - `ck_historico_plantao_versao`: `versao_anterior >= 0 AND versao_nova = versao_anterior + 1`

### tarefa

- **Finalidade (PR #126, análise):** Tarefa de cuidado com responsável opcional e dados de programação. Distinção registrada: não reabre na V1.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF07, RF21; DB-007, DB-028, DB-029, DB-032.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `tarefa_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `responsavel_membro_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `titulo` | `VARCHAR(180)` | NÃO | — | — |
| `descricao` | `TEXT` | SIM | — | — |
| `previsto_em` | `DATETIME(6)` | SIM | — | — |
| `prazo_em` | `DATETIME(6)` | SIM | — | — |
| `status` | `VARCHAR(16)` | NÃO | `'PENDENTE'` | — |
| `ciclo_atual` | `INT UNSIGNED` | NÃO | `1` | — |
| `versao` | `INT UNSIGNED` | NÃO | `1` | — |
| `criado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `tarefa_id`
- **FKs:**
  - `fk_tarefa_rede`: (`rede_id`) → `rede_cuidado` (`rede_id`)
  - `fk_tarefa_responsavel`: (`rede_id, responsavel_membro_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_tarefa_criador`: (`criado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_tarefa_escopo` (`rede_id, tarefa_id`)
- **Índices:** `ix_tarefa_rede_prazo` (`rede_id, prazo_em, status`); `ix_tarefa_responsavel` (`rede_id, responsavel_membro_id`); `ix_tarefa_criador` (`criado_por_usuario_id`)
- **CHECKs:**
  - `ck_tarefa_status`: `status IN ('PENDENTE','CONCLUIDA','CANCELADA')`
  - `ck_tarefa_ciclo`: `ciclo_atual = 1 AND versao >= 1`

### conclusao_tarefa

- **Finalidade (PR #126, análise):** Fato imutável de conclusão, executor e ciclo único. Distinção registrada: UNIQUE impede dupla conclusão.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF13, RF21, RF25; DB-007, DB-032.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `conclusao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `tarefa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `ciclo_numero` | `INT UNSIGNED` | NÃO | — | — |
| `executor_membro_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `autor_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `concluida_em` | `DATETIME(6)` | NÃO | — | — |
| `registrada_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `observacao` | `TEXT` | SIM | — | — |
| `chave_idempotencia` | `VARCHAR(100)` | SIM | — | — |

- **PK:** `conclusao_id`
- **FKs:**
  - `fk_conclusao_tarefa`: (`rede_id, tarefa_id`) → `tarefa` (`rede_id, tarefa_id`)
  - `fk_conclusao_executor`: (`rede_id, executor_membro_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_conclusao_autor`: (`autor_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_conclusao_ciclo` (`rede_id, tarefa_id, ciclo_numero`); `uq_conclusao_comando` (`rede_id, autor_usuario_id, chave_idempotencia`)
- **Índices:** `ix_conclusao_executor` (`rede_id, executor_membro_id`); `ix_conclusao_autor` (`autor_usuario_id`)
- **CHECKs:**
  - `ck_conclusao_ciclo`: `ciclo_numero = 1`

### compromisso

- **Finalidade (PR #126, análise):** Evento de agenda vinculado à rede, independente de consulta. Distinção registrada: não é sempre consulta.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF07, RF20; DB-009.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `compromisso_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `responsavel_membro_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `titulo` | `VARCHAR(180)` | NÃO | — | — |
| `detalhes` | `TEXT` | SIM | — | — |
| `local` | `VARCHAR(240)` | SIM | — | — |
| `inicio_em` | `DATETIME(6)` | NÃO | — | — |
| `fim_em` | `DATETIME(6)` | SIM | — | — |
| `criado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `compromisso_id`
- **FKs:**
  - `fk_compromisso_contexto`: (`rede_id, pessoa_idosa_id`) → `rede_cuidado` (`rede_id, pessoa_idosa_id`)
  - `fk_compromisso_responsavel`: (`rede_id, responsavel_membro_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_compromisso_criador`: (`criado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_compromisso_escopo` (`rede_id, compromisso_id`)
- **Índices:** `ix_compromisso_pessoa_tempo` (`rede_id, pessoa_idosa_id, inicio_em`); `ix_compromisso_responsavel` (`rede_id, responsavel_membro_id`); `ix_compromisso_criador` (`criado_por_usuario_id`)
- **CHECKs:**
  - `ck_compromisso_periodo`: `fim_em IS NULL OR inicio_em < fim_em`

### medicamento

- **Finalidade (PR #126, análise):** Cadastro contextual de medicamento da pessoa idosa. Distinção registrada: não é prescrição automatizada.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF14; DB-010.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `medicamento_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `nome` | `VARCHAR(180)` | NÃO | — | — |
| `apresentacao` | `VARCHAR(180)` | SIM | — | — |
| `ativo` | `BOOLEAN` | NÃO | `TRUE` | — |
| `cadastrado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `cadastrado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `medicamento_id`
- **FKs:**
  - `fk_medicamento_contexto`: (`rede_id, pessoa_idosa_id`) → `rede_cuidado` (`rede_id, pessoa_idosa_id`)
  - `fk_medicamento_autor`: (`cadastrado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_medicamento_escopo` (`rede_id, medicamento_id`)
- **Índices:** `ix_medicamento_pessoa` (`rede_id, pessoa_idosa_id, ativo`); `ix_medicamento_autor` (`cadastrado_por_usuario_id`)
- **CHECKs:** nenhum.

### regime_medicamento

- **Finalidade (PR #126, análise):** Plano/posologia textual com versões e vigência. Distinção registrada: vigência do regime.
- **Comentário do SQL:** Atualizacoes de regime criam novo registro/versionamento do plano
- **Requisitos e decisões associados (PR #126, análise):** RF15; DB-010.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `regime_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `medicamento_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `versao_plano` | `INT UNSIGNED` | NÃO | `1` | — |
| `posologia_textual` | `TEXT` | NÃO | — | — |
| `inicio_vigencia` | `DATE` | NÃO | — | — |
| `fim_vigencia` | `DATE` | SIM | — | — |
| `criado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `regime_id`
- **FKs:**
  - `fk_regime_medicamento`: (`rede_id, medicamento_id`) → `medicamento` (`rede_id, medicamento_id`)
  - `fk_regime_autor`: (`criado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_regime_escopo` (`rede_id, regime_id`); `uq_regime_versao` (`rede_id, medicamento_id, versao_plano`)
- **Índices:** `ix_regime_medicamento` (`rede_id, medicamento_id, inicio_vigencia`); `ix_regime_autor` (`criado_por_usuario_id`)
- **CHECKs:**
  - `ck_regime_vigencia`: `fim_vigencia IS NULL OR fim_vigencia >= inicio_vigencia`
  - `ck_regime_versao`: `versao_plano >= 1`

### horario_regime

- **Finalidade (PR #126, análise):** Recorrência e fuso IANA de horários de medicamento. Distinção registrada: DST validado fora do DDL.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF15; DB-010, DB-015, DB-029, DB-033.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `horario_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `regime_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `hora_local` | `TIME` | NÃO | — | — |
| `fuso_iana` | `VARCHAR(64)` | NÃO | — | — |
| `regra_recorrencia` | `VARCHAR(255)` | SIM | — | — |
| `inicio_data` | `DATE` | NÃO | — | — |
| `fim_data` | `DATE` | SIM | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `horario_id`
- **FKs:**
  - `fk_horario_regime`: (`rede_id, regime_id`) → `regime_medicamento` (`rede_id, regime_id`)
- **UNIQUE:** `uq_horario_escopo` (`rede_id, horario_id`); `uq_horario_regime_triplo` (`rede_id, regime_id, horario_id`)
- **Índices:** `ix_horario_regime` (`rede_id, regime_id, hora_local`)
- **CHECKs:**
  - `ck_horario_vigencia`: `fim_data IS NULL OR fim_data >= inicio_data`

### ocorrencia_programada

- **Finalidade (PR #126, análise):** Ocorrência prevista de tarefa OU regime, com responsável e geração. Distinção registrada: planejamento ≠ realização.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF07, RF15, RF16, RF17, RF21, RF26; DB-010, DB-011, DB-015, DB-021, DB-029, DB-030, DB-031, DB-033.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `ocorrencia_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `tarefa_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `horario_regime_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `responsavel_membro_id` | `BIGINT UNSIGNED` | SIM | — | N02 V1 somente ao designado elegivel; NULL exige auditoria e nenhum envio |
| `previsto_em` | `DATETIME(6)` | NÃO | — | Instante absoluto UTC; converter a partir da agenda civil |
| `geracao_origem` | `INT UNSIGNED` | NÃO | `1` | — |
| `cancelada_em` | `DATETIME(6)` | SIM | — | — |
| `criada_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `ocorrencia_id`
- **FKs:**
  - `fk_ocorrencia_rede`: (`rede_id`) → `rede_cuidado` (`rede_id`)
  - `fk_ocorrencia_tarefa`: (`rede_id, tarefa_id`) → `tarefa` (`rede_id, tarefa_id`)
  - `fk_ocorrencia_horario`: (`rede_id, horario_regime_id`) → `horario_regime` (`rede_id, horario_id`)
  - `fk_ocorrencia_designado`: (`rede_id, responsavel_membro_id`) → `membro_rede` (`rede_id, membro_id`)
- **UNIQUE:** `uq_ocorrencia_escopo` (`rede_id, ocorrencia_id`); `uq_ocorrencia_medicacao_triplo` (`rede_id, horario_regime_id, ocorrencia_id`); `uq_ocorrencia_tarefa` (`rede_id, tarefa_id, previsto_em, geracao_origem`); `uq_ocorrencia_horario` (`rede_id, horario_regime_id, previsto_em, geracao_origem`)
- **Índices:** `ix_ocorrencia_rede_previsto` (`rede_id, previsto_em`); `ix_ocorrencia_designado` (`rede_id, responsavel_membro_id`)
- **CHECKs:**
  - `ck_ocorrencia_origem`: `(tarefa_id IS NOT NULL AND horario_regime_id IS NULL) OR (tarefa_id IS NULL AND horario_regime_id IS NOT NULL)`
  - `ck_ocorrencia_geracao`: `geracao_origem >= 1`

### administracao_medicamento

- **Finalidade (PR #126, análise):** Registro de fato realmente informado, com executor e horário real. Distinção registrada: ausência não prova omissão.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF07, RF12, RF13, RF16, RF23, RF25, RNF02; DB-008, DB-011, DB-013, DB-015, DB-018, DB-021, DB-031, DB-037.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `administracao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `regime_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `horario_regime_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `ocorrencia_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `executor_membro_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `autor_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `realizada_em` | `DATETIME(6)` | NÃO | — | Instante declarado da execucao; nao e instante do alerta |
| `registrada_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `observacao_original` | `TEXT` | SIM | — | — |
| `chave_idempotencia` | `VARCHAR(100)` | SIM | — | — |

- **PK:** `administracao_id`
- **FKs:**
  - `fk_administracao_regime`: (`rede_id, regime_id`) → `regime_medicamento` (`rede_id, regime_id`)
  - `fk_administracao_horario`: (`rede_id, regime_id, horario_regime_id`) → `horario_regime` (`rede_id, regime_id, horario_id`)
  - `fk_administracao_ocorrencia`: (`rede_id, horario_regime_id, ocorrencia_id`) → `ocorrencia_programada` (`rede_id, horario_regime_id, ocorrencia_id`)
  - `fk_administracao_executor`: (`rede_id, executor_membro_id`) → `membro_rede` (`rede_id, membro_id`)
  - `fk_administracao_autor`: (`autor_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_administracao_escopo` (`rede_id, administracao_id`); `uq_administracao_ocorrencia_v1` (`rede_id, ocorrencia_id`); `uq_administracao_comando` (`rede_id, autor_usuario_id, chave_idempotencia`)
- **Índices:** `ix_administracao_regime` (`rede_id, regime_id, realizada_em`); `ix_administracao_horario_fk` (`rede_id, regime_id, horario_regime_id`); `ix_administracao_ocorrencia_fk` (`rede_id, horario_regime_id, ocorrencia_id`); `ix_administracao_executor` (`rede_id, executor_membro_id`); `ix_administracao_autor` (`autor_usuario_id`)
- **CHECKs:**
  - `ck_administracao_ocorrencia`: `ocorrencia_id IS NULL OR horario_regime_id IS NOT NULL`

### registro_cuidado

- **Finalidade (PR #126, análise):** Diário, sintoma e intercorrência com autor e tempo. Distinção registrada: sem atraso para sintoma espontâneo.
- **Comentário do SQL:** RN-005/006: registro de cuidado original preservado
- **Requisitos e decisões associados (PR #126, análise):** RF07, RF11, RF12, RF13, RF18, RF23, RF25, RF28, RNF02; DB-008, DB-013, DB-018, DB-037.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `registro_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `tipo` | `VARCHAR(20)` | NÃO | — | — |
| `descricao_original` | `TEXT` | NÃO | — | — |
| `ocorrido_em` | `DATETIME(6)` | NÃO | — | — |
| `registrado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `autor_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |

- **PK:** `registro_id`
- **FKs:**
  - `fk_registro_contexto`: (`rede_id, pessoa_idosa_id`) → `rede_cuidado` (`rede_id, pessoa_idosa_id`)
  - `fk_registro_autor`: (`autor_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_registro_escopo` (`rede_id, registro_id`)
- **Índices:** `ix_registro_historico` (`rede_id, pessoa_idosa_id, ocorrido_em`); `ix_registro_autor` (`autor_usuario_id`)
- **CHECKs:**
  - `ck_registro_tipo`: `tipo IN ('DIARIO','SINTOMA','INTERCORRENCIA')`

### correcao_registro_cuidado

- **Finalidade (PR #126, análise):** Nova versão de registro de cuidado, com justificativa. Distinção registrada: preserva original.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF12, RF28, RNF02; DB-008, DB-034, DB-035, DB-036.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `correcao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `registro_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `numero_versao` | `INT UNSIGNED` | NÃO | — | — |
| `descricao_corrigida` | `TEXT` | NÃO | — | — |
| `ocorrido_em_corrigido` | `DATETIME(6)` | NÃO | — | — |
| `justificativa` | `TEXT` | NÃO | — | — |
| `autor_correcao_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `corrigido_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `correcao_id`
- **FKs:**
  - `fk_correcao_registro`: (`rede_id, registro_id`) → `registro_cuidado` (`rede_id, registro_id`)
  - `fk_correcao_registro_autor`: (`autor_correcao_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_correcao_registro_versao` (`rede_id, registro_id, numero_versao`)
- **Índices:** `ix_correcao_registro_autor` (`autor_correcao_usuario_id`)
- **CHECKs:**
  - `ck_correcao_registro_versao`: `numero_versao >= 1`

### consulta

- **Finalidade (PR #126, análise):** Consulta realizada com possível compromisso de origem. Distinção registrada: independente de compromisso.
- **Comentário do SQL:** V1: consulta pode ser independente de compromisso
- **Requisitos e decisões associados (PR #126, análise):** RF12, RF13, RF19, RF23, RNF02; DB-008, DB-009, DB-013, DB-018, DB-037.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `consulta_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `compromisso_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `realizada_em` | `DATETIME(6)` | NÃO | — | — |
| `observacao_original` | `TEXT` | SIM | — | — |
| `autor_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `registrada_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `consulta_id`
- **FKs:**
  - `fk_consulta_contexto`: (`rede_id, pessoa_idosa_id`) → `rede_cuidado` (`rede_id, pessoa_idosa_id`)
  - `fk_consulta_compromisso`: (`rede_id, compromisso_id`) → `compromisso` (`rede_id, compromisso_id`)
  - `fk_consulta_autor`: (`autor_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_consulta_escopo` (`rede_id, consulta_id`)
- **Índices:** `ix_consulta_pessoa_data` (`rede_id, pessoa_idosa_id, realizada_em`); `ix_consulta_compromisso` (`rede_id, compromisso_id`); `ix_consulta_autor` (`autor_usuario_id`)
- **CHECKs:** nenhum.

### recomendacao

- **Finalidade (PR #126, análise):** Recomendação de saúde, opcionalmente ligada à consulta. Distinção registrada: pode existir sem consulta.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF19; DB-009.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `recomendacao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `consulta_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `descricao` | `TEXT` | NÃO | — | — |
| `autor_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `registrada_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `recomendacao_id`
- **FKs:**
  - `fk_recomendacao_contexto`: (`rede_id, pessoa_idosa_id`) → `rede_cuidado` (`rede_id, pessoa_idosa_id`)
  - `fk_recomendacao_consulta`: (`rede_id, consulta_id`) → `consulta` (`rede_id, consulta_id`)
  - `fk_recomendacao_autor`: (`autor_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** nenhuma secundária.
- **Índices:** `ix_recomendacao_consulta` (`rede_id, consulta_id`); `ix_recomendacao_pessoa` (`rede_id, pessoa_idosa_id`); `ix_recomendacao_autor` (`autor_usuario_id`)
- **CHECKs:** nenhum.

### correcao_consulta

- **Finalidade (PR #126, análise):** Correções tipadas do fato consulta. Distinção registrada: versão mantém FK de original.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RNF02; DB-008, DB-034, DB-035, DB-036.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `correcao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `consulta_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `numero_versao` | `INT UNSIGNED` | NÃO | — | — |
| `realizada_em_corrigida` | `DATETIME(6)` | NÃO | — | — |
| `observacao_corrigida` | `TEXT` | SIM | — | — |
| `justificativa` | `TEXT` | NÃO | — | — |
| `autor_correcao_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `corrigido_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `correcao_id`
- **FKs:**
  - `fk_correcao_consulta`: (`rede_id, consulta_id`) → `consulta` (`rede_id, consulta_id`)
  - `fk_correcao_consulta_autor`: (`autor_correcao_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_correcao_consulta_versao` (`rede_id, consulta_id, numero_versao`)
- **Índices:** `ix_correcao_consulta_autor` (`autor_correcao_usuario_id`)
- **CHECKs:**
  - `ck_correcao_consulta_versao`: `numero_versao >= 1`

### correcao_administracao_medicamento

- **Finalidade (PR #126, análise):** Correções tipadas de administração. Distinção registrada: não muda regime de origem.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RNF02; DB-008, DB-034, DB-035, DB-036.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `correcao_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `administracao_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `numero_versao` | `INT UNSIGNED` | NÃO | — | — |
| `realizada_em_corrigida` | `DATETIME(6)` | NÃO | — | — |
| `observacao_corrigida` | `TEXT` | SIM | — | — |
| `justificativa` | `TEXT` | NÃO | — | — |
| `autor_correcao_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `corrigido_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `correcao_id`
- **FKs:**
  - `fk_correcao_administracao`: (`rede_id, administracao_id`) → `administracao_medicamento` (`rede_id, administracao_id`)
  - `fk_correcao_administracao_autor`: (`autor_correcao_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_correcao_administracao_versao` (`rede_id, administracao_id, numero_versao`)
- **Índices:** `ix_correcao_administracao_autor` (`autor_correcao_usuario_id`)
- **CHECKs:**
  - `ck_correcao_administracao_versao`: `numero_versao >= 1`

### anexo

- **Finalidade (PR #126, análise):** Metadados do arquivo privado com FK para exatamente um fato original. Distinção registrada: arquivo físico fica fora do SQL.
- **Comentário do SQL:** V1: anexo aponta para exatamente um registro original, nunca para correcao
- **Requisitos e decisões associados (PR #126, análise):** RF23; DB-013, DB-018, DB-037.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `anexo_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `registro_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `consulta_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `administracao_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `enviado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `nome_sanitizado` | `VARCHAR(240)` | NÃO | — | — |
| `mime_validado` | `VARCHAR(120)` | NÃO | — | — |
| `tamanho_bytes` | `BIGINT UNSIGNED` | NÃO | — | — |
| `checksum_sha256` | `CHAR(64)` | NÃO | — | — |
| `storage_key_opaca` | `VARCHAR(500)` | NÃO | — | — |
| `estado_tecnico` | `VARCHAR(16)` | NÃO | `'PENDENTE'` | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `anexo_id`
- **FKs:**
  - `fk_anexo_registro`: (`rede_id, registro_id`) → `registro_cuidado` (`rede_id, registro_id`)
  - `fk_anexo_consulta`: (`rede_id, consulta_id`) → `consulta` (`rede_id, consulta_id`)
  - `fk_anexo_administracao`: (`rede_id, administracao_id`) → `administracao_medicamento` (`rede_id, administracao_id`)
  - `fk_anexo_autor`: (`enviado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_anexo_storage` (`storage_key_opaca`)
- **Índices:** `ix_anexo_registro` (`rede_id, registro_id`); `ix_anexo_consulta` (`rede_id, consulta_id`); `ix_anexo_administracao` (`rede_id, administracao_id`); `ix_anexo_autor` (`enviado_por_usuario_id`)
- **CHECKs:**
  - `ck_anexo_pai`: `(registro_id IS NOT NULL) + (consulta_id IS NOT NULL) + (administracao_id IS NOT NULL) = 1`
  - `ck_anexo_estado`: `estado_tecnico IN ('PENDENTE','VALIDADO','REJEITADO')`

### contato_importante

- **Finalidade (PR #126, análise):** Contatos úteis de referência para a rede. Distinção registrada: contato não exige conta.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF22; nenhuma decisão DB-xxx associada.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `contato_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `nome` | `VARCHAR(160)` | NÃO | — | — |
| `relacao` | `VARCHAR(100)` | SIM | — | — |
| `telefone` | `VARCHAR(32)` | NÃO | — | — |
| `prioridade` | `INT UNSIGNED` | NÃO | `1` | — |
| `ativo` | `BOOLEAN` | NÃO | `TRUE` | — |
| `registrado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `atualizado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `contato_id`
- **FKs:**
  - `fk_contato_contexto`: (`rede_id, pessoa_idosa_id`) → `rede_cuidado` (`rede_id, pessoa_idosa_id`)
  - `fk_contato_autor`: (`registrado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** nenhuma secundária.
- **Índices:** `ix_contato_pessoa` (`rede_id, pessoa_idosa_id, prioridade`); `ix_contato_autor` (`registrado_por_usuario_id`)
- **CHECKs:**
  - `ck_contato_prioridade`: `prioridade >= 1`

### informacao_emergencia

- **Finalidade (PR #126, análise):** Ficha rápida de emergência única por rede/idoso. Distinção registrada: edição Principal atual.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF24; DB-012, DB-019.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `emergencia_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `orientacoes` | `TEXT` | NÃO | — | — |
| `observacoes` | `TEXT` | SIM | — | — |
| `atualizado_por_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `atualizado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `emergencia_id`
- **FKs:**
  - `fk_emergencia_contexto`: (`rede_id, pessoa_idosa_id`) → `rede_cuidado` (`rede_id, pessoa_idosa_id`)
  - `fk_emergencia_autor`: (`atualizado_por_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_emergencia_ficha` (`rede_id, pessoa_idosa_id`)
- **Índices:** `ix_emergencia_autor` (`atualizado_por_usuario_id`)
- **CHECKs:** nenhum.

### preferencia_notificacao

- **Finalidade (PR #126, análise):** Configuração de eventos opcionais N03/N04 por usuário/rede. Distinção registrada: N01/N02 não são desligáveis.
- **Comentário do SQL:** Preferencia dos receptores opcionais, NAO desliga N01/N02/N03/N04 obrigatorios
- **Requisitos e decisões associados (PR #126, análise):** RF25, RF26, RF27; nenhuma decisão DB-xxx associada.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `preferencia_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `tipo_evento` | `VARCHAR(3)` | NÃO | — | — |
| `receber` | `BOOLEAN` | NÃO | `TRUE` | — |
| `atualizado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |

- **PK:** `preferencia_id`
- **FKs:**
  - `fk_preferencia_rede`: (`rede_id`) → `rede_cuidado` (`rede_id`)
  - `fk_preferencia_usuario`: (`usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_preferencia_notificacao` (`rede_id, usuario_id, tipo_evento`)
- **Índices:** `ix_preferencia_usuario` (`usuario_id`)
- **CHECKs:**
  - `ck_preferencia_tipo`: `tipo_evento IN ('N03','N04')`

### entrega_tecnica_notificacao

- **Finalidade (PR #126, análise):** Outbox/deduplicação técnica N01–N04, não inbox. Distinção registrada: sem central de notificações.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF10, RF17, RF25, RF26; DB-014, DB-023, DB-030, DB-031.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `entrega_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `usuario_destinatario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `tipo_evento` | `VARCHAR(3)` | NÃO | — | — |
| `chave_evento` | `CHAR(64)` | NÃO | — | — |
| `estado_transporte` | `VARCHAR(16)` | NÃO | `'PENDENTE'` | — |
| `tentativas` | `INT UNSIGNED` | NÃO | `0` | — |
| `disponivel_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `entregue_em` | `DATETIME(6)` | SIM | — | — |
| `expira_em` | `DATETIME(6)` | SIM | — | — |

- **PK:** `entrega_id`
- **FKs:**
  - `fk_entrega_rede`: (`rede_id`) → `rede_cuidado` (`rede_id`)
  - `fk_entrega_destinatario`: (`usuario_destinatario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_entrega_evento_destinatario` (`rede_id, tipo_evento, chave_evento, usuario_destinatario_id`)
- **Índices:** `ix_entrega_fila` (`estado_transporte, disponivel_em`); `ix_entrega_destinatario` (`usuario_destinatario_id`)
- **CHECKs:**
  - `ck_entrega_tipo`: `tipo_evento IN ('N01','N02','N03','N04')`
  - `ck_entrega_estado`: `estado_transporte IN ('PENDENTE','PROCESSANDO','ENTREGUE','CANCELADA','FALHA')`

### idempotencia_comando

- **Finalidade (PR #126, análise):** Chave/resultado técnico de comando para evitar replay. Distinção registrada: não substitui transação.
- **Comentário do SQL:** Comparar payload hash no servico e serializar recurso para no duplicate effect
- **Requisitos e decisões associados (PR #126, análise):** —; DB-032.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `comando_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `ator_usuario_id` | `BIGINT UNSIGNED` | NÃO | — | — |
| `chave_cliente` | `VARCHAR(100)` | NÃO | — | — |
| `payload_sha256` | `CHAR(64)` | NÃO | — | — |
| `estado` | `VARCHAR(16)` | NÃO | `'EM_ANDAMENTO'` | — |
| `resultado_minimo` | `JSON` | SIM | — | — |
| `criado_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `finalizado_em` | `DATETIME(6)` | SIM | — | — |

- **PK:** `comando_id`
- **FKs:**
  - `fk_idempotencia_rede`: (`rede_id`) → `rede_cuidado` (`rede_id`)
  - `fk_idempotencia_ator`: (`ator_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** `uq_idempotencia_ator_chave` (`rede_id, ator_usuario_id, chave_cliente`)
- **Índices:** `ix_idempotencia_criado` (`criado_em`)
- **CHECKs:**
  - `ck_idempotencia_estado`: `estado IN ('EM_ANDAMENTO','CONCLUIDO','FALHOU')`

### auditoria

- **Finalidade (PR #126, análise):** Trilha auditável mínima para ações e negações. Distinção registrada: registro da negação em transação separada.
- **Comentário do SQL:** —
- **Requisitos e decisões associados (PR #126, análise):** RF01, RF02, RF03, RF04, RF13, RF28, RF29, RF30, RNF01, RNF03; DB-003, DB-018, DB-019, DB-022, DB-023, DB-024, DB-030, DB-033, DB-038.

| Coluna | Tipo | Nulo | Padrão | Observação |
|---|---|---|---|---|
| `auditoria_id` | `BIGINT UNSIGNED` | NÃO | — | AUTO_INCREMENT |
| `rede_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `pessoa_idosa_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `ator_usuario_id` | `BIGINT UNSIGNED` | SIM | — | — |
| `evento_em` | `DATETIME(6)` | NÃO | `CURRENT_TIMESTAMP(6)` | — |
| `operacao` | `VARCHAR(80)` | NÃO | — | — |
| `recurso_tipo` | `VARCHAR(70)` | SIM | — | — |
| `recurso_id_opaco` | `VARCHAR(120)` | SIM | — | — |
| `categoria_snapshot` | `VARCHAR(32)` | SIM | — | — |
| `papeis_snapshot` | `JSON` | SIM | — | — |
| `resultado` | `VARCHAR(12)` | NÃO | — | — |
| `correlacao_id` | `CHAR(36)` | SIM | — | — |
| `detalhe_sanitizado` | `VARCHAR(500)` | SIM | — | — |

- **PK:** `auditoria_id`
- **FKs:**
  - `fk_auditoria_rede`: (`rede_id`) → `rede_cuidado` (`rede_id`)
  - `fk_auditoria_pessoa`: (`pessoa_idosa_id`) → `pessoa_idosa` (`pessoa_idosa_id`)
  - `fk_auditoria_ator`: (`ator_usuario_id`) → `usuario` (`usuario_id`)
- **UNIQUE:** nenhuma secundária.
- **Índices:** `ix_auditoria_rede_tempo` (`rede_id, evento_em`); `ix_auditoria_pessoa_tempo` (`pessoa_idosa_id, evento_em`); `ix_auditoria_ator_tempo` (`ator_usuario_id, evento_em`); `ix_auditoria_correlacao` (`correlacao_id`)
- **CHECKs:**
  - `ck_auditoria_resultado`: `resultado IN ('PERMITIDO','NEGADO','ERRO')`

## 5. Divergências entre o dicionário preliminar e o SQL consolidado

O [dicionário preliminar](https://github.com/webkauadev/rede-de-apoio/blob/51bb001d925aa1962a56772caf6618a6a05d48f1/docs/09_BANCO_DE_DADOS/03_DICIONARIO_DE_DADOS.md) (proposta de 2026-10-09) declara que nomes e atributos são "hipóteses técnicas a confirmar". As divergências abaixo são **registro**, não erro do SQL nem do dicionário: o SQL ratificado é posterior e prevalece como estrutura física.

**Comparação automática por texto:** para cada entidade, a PK citada e os identificadores com sublinhado (`snake_case`) citados no texto foram procurados entre as colunas da tabela de mesmo nome. Palavras sem sublinhado (por exemplo, `nome`, `ativo`) não foram comparadas.

| Entidade | Tabela no SQL | PK no dicionário | PK no SQL | Identificadores do dicionário sem coluna de mesmo nome no SQL |
|---|---|---|---|---|
| D01 `usuario` | `usuario` | `usuario_id` | `usuario_id` | `hash_credencial_ou_id_provedor` |
| D02 `pessoa_idosa` | `pessoa_idosa` | `pessoa_idosa_id` | `pessoa_idosa_id` | `cadastrado_por` |
| D03 `rede_cuidado` | `rede_cuidado` | `rede_id` | `rede_id` | `criador_id`, `estado_operacional` |
| D04 `membro_rede` | `membro_rede` | `membro_id` | `membro_id` | `estado_vinculo`, `fim_vinculo`, `inicio_vinculo`, `vinculado_por` |
| D05 `atribuicao_papel_familiar` | `atribuicao_papel_familiar` | `atribuicao_id` | `atribuicao_id` | `concedido_por` |
| D06 `plantao` | `plantao` | `plantao_id` | `plantao_id` | `alterado_em`, `criado_por` |
| D07 `solicitacao_troca_plantao` | `solicitacao_troca_plantao` | `troca_id` | `troca_id` | nenhum |
| D08 `tarefa` | `tarefa` | `tarefa_id` | `tarefa_id` | `criado_por`, `horario_previsto` |
| D09 `conclusao_tarefa` | `conclusao_tarefa` | `conclusao_id` | `conclusao_id` | nenhum |
| D10 `compromisso` | `compromisso` | `compromisso_id` | `compromisso_id` | `criado_por` |
| D11 `consulta` | `consulta` | `consulta_id` | `consulta_id` | nenhum |
| D12 `recomendacao` | `recomendacao` | `recomendacao_id` | `recomendacao_id` | nenhum |
| D13 `medicamento` | `medicamento` | `medicamento_id` | `medicamento_id` | `cadastrado_por` |
| D14 `regime_medicamento` | `regime_medicamento` | `regime_id` | `regime_id` | nenhum |
| D15 `horario_regime` | `horario_regime` | `horario_id` | `horario_id` | `dia_semana`, `horario_local` |
| D16 `administracao_medicamento` | `administracao_medicamento` | `administracao_id` | `administracao_id` | `executor_usuario_id`, `horario_id`, `prevista_em`, `registro_base_id` |
| D17 `registro_cuidado` | `registro_cuidado` | `registro_id` | `registro_id` | nenhum |
| D18 `correcao_registro` | **sem tabela de mesmo nome**; correspondência candidata: `correcao_registro_cuidado`, `correcao_consulta`, `correcao_administracao_medicamento` (correções tipadas, DB-008/034/035) | `correcao_id` | — | — |
| D19 `anexo` | `anexo` | `anexo_id` | `anexo_id` | `enviado_por`, `mime_verificado`, `recurso_pai` |
| D20 `contato_importante` | `contato_importante` | `contato_id` | `contato_id` | `modificado_em` |
| D21 `informacao_emergencia` | `informacao_emergencia` | `emergencia_id` | `emergencia_id` | `anotacoes_autorizadas`, `modificado_em` |
| D22 `preferencia_notificacao` | `preferencia_notificacao` | `preferencia_id` | `preferencia_id` | `alterado_em`, `tipo_evento_opcional` |
| D23 `auditoria` | `auditoria` | `auditoria_id` | `auditoria_id` | `correlacao_operacao`, `papeis_snapshot_minimos`, `usuario_ator_id` |
| C01 `historico_plantao` | `historico_plantao` | `evento_id` | `evento_plantao_id` | `ator_id`, `evento_id`, `tipo_alteracao` |
| C02 `habilitacao_acesso_idoso` | `habilitacao_acesso_idoso` | `habilitacao_id` | `habilitacao_id` | `token_convite_hash` |
| C03 `entrega_tecnica_notificacao` | `entrega_tecnica_notificacao` | `entrega_id` | `entrega_id` | `chave_deduplicacao`, `estado_de_transporte`, `evento_referente` |
| C04 `ocorrencia_programada` | `ocorrencia_programada` | `ocorrencia_id` | `ocorrencia_id` | nenhum |

- **PK com nome diferente:** 1 entidade(s): C01 (`evento_id` → `evento_plantao_id`).
- **Tabelas do SQL sem entidade de mesmo nome no dicionário (8):** `cadastro_rate_limit`, `convite_cadastro_cuidador`, `correcao_administracao_medicamento`, `correcao_consulta`, `correcao_registro_cuidado`, `idempotencia_comando`, `login_rate_limit`, `sessao_usuario`.
- **Contagem:** o dicionário fala em 27 entidades candidatas (23 núcleos e 4 extensões condicionais); o SQL tem 34 tabelas. As quatro extensões condicionais (C01–C04) foram todas criadas.
- **Tratamento (D-14):** o dicionário preliminar integra o histórico. O dicionário físico e a extração da versão adotada documentam os artefatos da entrega.

<a id="anexo--v11-candidata-solicitacao_troca_plantao-mig-01-rodadas-4p2-e-4p3"></a>

## Anexo — V1.1 MIG-01: `solicitacao_troca_plantao` (Rodadas 4P.2 e 4P.3)

> Vale **só** para a versão física candidata V1.1 (`arquivos/sql/v1-1-candidata/`). O dicionário acima continua descrevendo a V1 histórica (34 tabelas, 79 FKs, 50 CHECKs).

| Coluna nova | Tipo | Nulo | Domínio / regra |
|---|---|---|---|
| `encerramento_motivo` | `VARCHAR(32)` | SIM | `CANCELADA_SOLICITANTE`, `INVALIDADA_ALTERACAO`, `INVALIDADA_CANCELAMENTO`, `INVALIDADA_ENCERRAMENTO` (`ck_troca_enc_motivo`) |
| `encerramento_origem` | `VARCHAR(10)` | SIM | `HUMANA`, `SISTEMA` (`ck_troca_enc_origem`) |
| `encerrada_por_membro_id` | `BIGINT UNSIGNED` | SIM | Autor do cancelamento manual; igual a `solicitante_membro_id` (`ck_troca_enc_solicitante`); FK `fk_troca_encerrada_membro` → `membro_rede (rede_id, membro_id)` |
| `encerrada_por_usuario_id` | `BIGINT UNSIGNED` | SIM | Autor do comando que alterou ou cancelou o plantão (`ck_troca_enc_comando`); FK `fk_troca_encerrada_usuario` → `usuario` |
| `encerrada_em` | `DATETIME(6)` | SIM | Instante do encerramento |

**CHECK de coerência (`ck_troca_enc_coerencia`):** `status = 'CANCELADA'` ⇔ motivo, origem e instante preenchidos e dados de resposta nulos; nos demais estados, todos os campos de encerramento são nulos. A invalidação temporal (`ck_troca_enc_temporal`) não tem autor humano. **Índices novos:** `ix_troca_encerrada_membro`, `ix_troca_encerrada_usuario`. **Contagem V1.1:** 34 tabelas, 310 colunas, 156 índices, 81 FKs, 56 CHECKs.

| Relação nova | Cardinalidade | ON UPDATE / ON DELETE |
|---|---|---|
| `fk_troca_encerrada_membro` | `membro_rede` 0..1 — 0..* `solicitacao_troca_plantao` (FK anulável) | NO ACTION / NO ACTION |
| `fk_troca_encerrada_usuario` | `usuario` 0..1 — 0..* `solicitacao_troca_plantao` (FK anulável) | NO ACTION / NO ACTION |

**Fontes físicas (Rodada 4P.3):**
- [extração física V1.1](arquivos/sql/v1-1-candidata/estrutura_fisica_v1_1.json);
- [modelo Workbench V1.1](arquivos/workbench/v1-1-candidata/rede_de_apoio_v1_1_candidata.mwb), com 0 diferenças em colunas, índices e FKs; os CHECKs existem só no SQL.

**Precondição da migração:** não pode haver solicitações `CANCELADA` anteriores. O teste PC1 mostra que o delta é rejeitado nesse caso, e o delta não inventa metadados históricos.
