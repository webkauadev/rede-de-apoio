# Versão física da M3 — V1.1 MIG-01

> **Adoção acadêmica.** A V1.1 MIG-01 é a versão física executável adotada pelo solicitante para a M3. As rodadas 4P.2 e 4P.3 registram sua origem e validação física. Os nomes com “candidata” preservam a procedência dos artefatos. A V1 constitui a base histórica preservada. A integração administrativa no PR #140, a autoridade das regras aprovadas, a homologação docente e a projeção da monitoria têm registros distintos.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `03_mig01_troca_encerramento.sql` | Delta: 5 colunas, 2 índices, 6 CHECKs e 2 FKs em `solicitacao_troca_plantao` |
| `01_schema_completo_v1_1_candidata.sql` | V1 histórica, sem alteração, seguida do delta (importação de banco novo) |
| `rede_de_apoio_v1_1_candidata.mwb` | **Modelo MySQL Workbench V1.1** (Rodada 4P.3): cópia da V1 com só os objetos da MIG-01 acrescentados |
| `diagramas/diagrama_*.{png,svg}` | As seis vistas EER exportadas nativamente do modelo V1.1 |
| `estrutura_fisica_v1_1.json` | Extração física da V1.1 a partir do MySQL (FKs, CHECKs, índices únicos, no formato de `../estrutura_fisica.json`, mais colunas e todos os índices) |
| `validar_mig01.py` | Validação descartável (mysqld temporário, sem rede): migração, estrutura efetiva, testes, concorrência e precondição |
| `validacao_mig01_4p3_mysql80.json` / `validacao_mig01_4p3_mysql84.json` | Resultado da Rodada 4P.3 em MySQL 8.0.46 e 8.4.11 |
| `validacao_mig01.json` | Resultado da Rodada 4P.2 (histórico, preservado) |
| `tools/` | Geração e verificação nativas do modelo Workbench (`run_workbench_v1_1.sh`, `workbench_v1_1_criar.py`, `workbench_v1_1_reabrir.py`, `wb_snapshot.py`) |
| `evidencias-workbench/` | Prova da criação e da reabertura independente, versão e logs (caminhos locais substituídos por marcadores) |

## Estrutura

| Medida | V1 histórica | V1.1 MIG-01 adotada |
|---|---:|---:|
| Tabelas | 34 | 34 |
| Colunas | 305 | 310 |
| Chaves estrangeiras | 79 | **81** (`fk_troca_encerrada_membro`, `fk_troca_encerrada_usuario`) |
| Índices (PK, únicos e comuns) | 154 | **156** (`ix_troca_encerrada_membro`, `ix_troca_encerrada_usuario`) |
| CHECKs (só no SQL) | 50 | **56** (`ck_troca_enc_motivo`, `_origem`, `_coerencia`, `_solicitante`, `_comando`, `_temporal`) |
| Colunas de `solicitacao_troca_plantao` | 11 | **16** |

**Colunas novas** (todas anuláveis, após `respondida_em`):
- `encerramento_motivo VARCHAR(32)`: `CANCELADA_SOLICITANTE`, `INVALIDADA_ALTERACAO`, `INVALIDADA_CANCELAMENTO` ou `INVALIDADA_ENCERRAMENTO`;
- `encerramento_origem VARCHAR(10)`: `HUMANA` ou `SISTEMA`;
- `encerrada_por_membro_id BIGINT UNSIGNED`, `encerrada_por_usuario_id BIGINT UNSIGNED` e `encerrada_em DATETIME(6)`.

**Novas relações:**

| FK | Colunas → referência | Índice | ON UPDATE / ON DELETE | Cardinalidade (Workbench) |
|---|---|---|---|---|
| `fk_troca_encerrada_membro` | `(rede_id, encerrada_por_membro_id)` → `membro_rede (rede_id, membro_id)` | `ix_troca_encerrada_membro` | NO ACTION / NO ACTION | `membro_rede` 0..1 — 0..* `solicitacao_troca_plantao` (many=1, mandatory=0, referencedMandatory=0) |
| `fk_troca_encerrada_usuario` | `encerrada_por_usuario_id` → `usuario (usuario_id)` | `ix_troca_encerrada_usuario` | NO ACTION / NO ACTION | `usuario` 0..1 — 0..* `solicitacao_troca_plantao` (many=1, mandatory=0, referencedMandatory=0) |

A ponta do pai é opcional porque a coluna da FK é anulável: só a solicitação encerrada tem autor, e a invalidação temporal não tem nenhum. A regra é a mesma usada na correção nativa das 79 FKs da V1.

**Semântica de NULL:** no MySQL 8, um CHECK só falha quando a expressão é FALSE. Todas as condições usam `IS NULL`/`IS NOT NULL` e comparações sobre colunas obrigatórias. Os testes N13 e N14 comprovam que NULL não burla a regra.

**Redundância declarada:** no cancelamento pelo solicitante, o CHECK exige `encerrada_por_membro_id = solicitante_membro_id`. Por isso a FK composta `fk_troca_encerrada_membro` é redundante com `fk_troca_solicitante` e não é violável isoladamente (teste N10). Foi mantida como defesa estrutural.

## Modelo Workbench V1.1 (Rodada 4P.3)

- **Procedimento:** o mesmo procedimento nativo da V1 (`../tools/run_native_workbench.sh`). O Xvfb 21.1.12 é extraído do pacote oficial do Ubuntu num diretório temporário (só socket Unix, sem TCP). O MySQL Workbench CE 8.0.47 (build 5817297) roda com HOME e locale próprios. Não houve sudo, instalação no sistema nem uso da sessão gráfica do usuário, e nenhum servidor MySQL foi conectado.
- **Criação** (`workbench_v1_1_criar.py`): abre uma **cópia** da V1 (SHA-256 `985efe84…`, igual ao arquivo histórico) e acrescenta pela API GRT só as 5 colunas, os 2 índices e as 2 FKs, com as cardinalidades. O próprio Workbench criou as conexões nas duas vistas que já mostram as duas pontas: a geral e `agenda_tarefas`. O título da vista geral passou de "V1 - 34 tabelas e 79 relacionamentos" para "V1.1 candidata - 34 tabelas e 81 relacionamentos". O modelo é salvo com `saveModelAs`.
- **Layout preservado:** em todas as seis vistas, posição, largura, cor e expansão das figuras são idênticas às da V1. Só `solicitacao_troca_plantao` cresce na renderização, sem sobrepor outra figura. Nenhuma conexão existente foi perdida. Conexões: geral 79 → 81, `agenda_tarefas` 30 → 32; as outras quatro vistas não mudaram (14, 22, 25 e 20). Nenhuma outra tabela mudou.
- **Reabertura independente** (`workbench_v1_1_reabrir.py`, outro processo): o `inputSha256` corresponde ao `.mwb` entregue (`32fef2ef…`). O modelo é comparado com `estrutura_fisica_v1_1.json`, as 81 cardinalidades são conferidas e as seis vistas exportadas (retorno 0 nas 12 exportações).
- **Reprodução:** `tools/run_workbench_v1_1.sh STAGING`, executado de ponta a ponta nesta rodada. O snapshot do modelo reproduzido é idêntico ao entregue.

## Correspondência SQL × Workbench

| Elemento | SQL V1.1 (MySQL) | Workbench V1.1 | Resultado |
|---|---:|---:|---|
| Tabelas | 34 | 34 | Iguais |
| Colunas: nome, ordem, tipo e nulidade | 310 | 310 | 0 diferenças |
| Índices: nome, colunas, unicidade | 156 | 156 | 0 diferenças |
| FKs: colunas, tabela e colunas referenciadas, ON UPDATE e ON DELETE | 81 | 81 | 0 diferenças |
| Cardinalidades gráficas (regra de unicidade e nulidade) | — | 81 | 81/81 corretas |
| CHECKs | 56 | não representados | Verificados só no SQL |

**Representável no Workbench:** tabelas, colunas (tipo, nulidade, ordem), chaves primárias, índices, FKs com regras e cardinalidade gráfica.

**Verificado diretamente no SQL:**
- os 56 CHECKs, inclusive os seis da MIG-01: o modelo Workbench 8.0.47 não guarda objetos CHECK;
- a semântica de NULL nos CHECKs;
- a igualdade do autor ao solicitante;
- a concorrência por atualização condicional;
- a precondição da migração.

## Validação física

- **Ambientes:** `mysqld` **8.0.46** local e **8.4.11**, a versão em que a V1 foi validada. O 8.4.11 vem do tarball oficial `mysql-8.4.11-linux-glibc2.28-x86_64-minimal.tar.xz` (SHA-256 `383f54e1…`, MD5 igual ao publicado pela Oracle), com `libaio1t64` do Ubuntu extraído localmente. As duas instâncias rodaram em diretório temporário, só por socket, sem rede, e foram removidas ao final.
- **Caminho de migração:** V1 importada (34/79/50) → delta aplicado (34/81/56).
- **Estrutura efetiva, não só contagens:** a V1 com o delta e o esquema combinado importado do zero foram comparados por `information_schema` completo. Entraram tabelas, as 310 colunas (tipo, nulidade, default, charset, collation), 275 linhas de índice, 215 restrições, 125 linhas de FK com regras e as 56 cláusulas CHECK. Resultado: **0 diferenças** nas duas versões.
- **Entre versões:** a extração física de 8.0.46 e a de 8.4.11 são idênticas. As 50 cláusulas CHECK e as FKs da V1 são iguais às de `../estrutura_fisica.json`.
- **Testes de domínio:** 20/20 PASS nas duas versões.
  - 6 positivos: os quatro motivos, a solicitação pendente e o aceite.
  - 14 negativos: coerência entre estado e metadados, autoria, origem, domínios, dados de resposta, FK de usuário, instante e NULL.
- **Concorrência:** 2/2 PASS nas duas versões.
  - **C1:** cancelamento confirmado primeiro; o aceite concorrente com `WHERE status='PENDENTE'` aguardou o bloqueio e afetou 0 linhas.
  - **C2:** a varredura temporal afetou só plantões encerrados e, repetida, afetou 0 linhas.

Reproduzir:
- 8.0.46: `RDA_OUT=validacao_mig01_4p3_mysql80.json RDA_EXTRACAO=estrutura_fisica_v1_1.json python3 validar_mig01.py`;
- 8.4.11: o mesmo comando, com `RDA_MYSQLD` e `RDA_MYSQL` apontando para os binários extraídos.

Não usa rede nem dados reais.

## Precondição da migração

O banco acadêmico usa só dados fictícios, e o SQL entregue não traz DML. Mesmo assim, a MIG-01 tem uma precondição explícita.

- **Teste PC1** (PASS em 8.0.46 e 8.4.11): num banco V1 com uma solicitação `CANCELADA` anterior, sem metadados de encerramento, o delta é **rejeitado** por `ck_troca_enc_coerencia` (erro 3819). O banco continua na V1 (34/79/50, 11 colunas) e a linha fica intacta.
- **Precondição:** não pode haver solicitações `CANCELADA` anteriores à migração. Se houver, elas precisam ser tratadas antes, por decisão explícita da equipe.
- **Sem metadados inventados:** o delta não atribui motivo, origem, autor nem instante históricos.

## Limites

- **Recorte DB-B (Figma protegido):** continua sendo o recorte V1 histórico. A apresentação e o capítulo 16 registram a MIG-01. A vista EER nativa da V1.1 consta dos artefatos desta pasta.
- **Aplicação:** não alterada. A efetivação física da invalidação temporal (varredura agendada) continua proposta técnica, sem frequência definida.
- **Adoção acadêmica:** o solicitante adotou a V1.1 MIG-01 como versão executável da entrega. O PR #140 é o registro administrativo da integração. A revisão apresentada na monitoria permanece uma projeção, conforme o [capítulo 16](../../../projeto.md#16-modelo-lógico-e-físico-do-banco-de-dados).
