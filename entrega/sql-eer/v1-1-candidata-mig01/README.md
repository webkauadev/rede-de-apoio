# Versão física candidata V1.1 — MIG-01 (Rodada 4P.2)

> **Natureza:** delta físico **candidato**, isolado da V1 histórica. Os arquivos `../01_schema_completo_v1.sql` e `../rede_de_apoio_v1.mwb` **não foram alterados**. As regras de origem (RC-01, RC-02, DC-01) são candidatas aprovadas pelo usuário: não são aprovação coletiva nem validação da cliente.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `03_mig01_troca_encerramento.sql` | Delta: 5 colunas, 2 índices, 6 CHECKs e 2 FKs em `solicitacao_troca_plantao` |
| `01_schema_completo_v1_1_candidata.sql` | V1 histórica, sem alteração, seguida do delta (importação de banco novo) |
| `validar_mig01.py` | Executor da validação descartável (mysqld temporário, sem rede) |
| `validacao_mig01.json` | Resultado da última execução: contagens, 20 testes, 2 testes de concorrência e `SHOW CREATE TABLE` |

## Estrutura

| Medida | V1 histórica | V1.1 candidata |
|---|---:|---:|
| Tabelas | 34 | 34 |
| Chaves estrangeiras | 79 | **81** (`fk_troca_encerrada_membro`, `fk_troca_encerrada_usuario`) |
| CHECKs | 50 | **56** (`ck_troca_enc_motivo`, `_origem`, `_coerencia`, `_solicitante`, `_comando`, `_temporal`) |
| Colunas de `solicitacao_troca_plantao` | 11 | **16** |

**Colunas novas:**
- `encerramento_motivo`: `CANCELADA_SOLICITANTE`, `INVALIDADA_ALTERACAO`, `INVALIDADA_CANCELAMENTO` ou `INVALIDADA_ENCERRAMENTO`;
- `encerramento_origem`: `HUMANA` ou `SISTEMA`;
- `encerrada_por_membro_id`, `encerrada_por_usuario_id` e `encerrada_em`.

**Semântica de NULL:** no MySQL 8, um CHECK só falha quando a expressão é FALSE. Todas as condições usam `IS NULL`/`IS NOT NULL` e comparações sobre colunas obrigatórias, e os testes N13 e N14 comprovam que NULL não burla a regra.

**Redundância declarada:** no cancelamento pelo solicitante, o CHECK exige `encerrada_por_membro_id = solicitante_membro_id`. Por isso a FK composta `fk_troca_encerrada_membro` é redundante com `fk_troca_solicitante` e não é violável isoladamente (teste N10). Foi mantida como defesa estrutural.

## Validação executada (2026-11-30)

- **Ambiente:** `mysqld` local **8.0.46** em diretório temporário, somente socket, sem rede, removido ao final. A V1 foi validada originalmente em **8.4.11**; as regras de CHECK e FK usadas são as mesmas nas duas versões, mas a diferença de versão fica registrada.
- **Caminho de migração:** V1 importada (34/79/50) → delta aplicado (34/81/56).
- **Importação do zero:** esquema combinado importado em banco novo, com contagens idênticas à migração.
- **Testes de domínio:**
  - 6 positivos: os quatro motivos, a solicitação pendente e o aceite;
  - 14 negativos: coerência entre estado e metadados, autoria, origem, domínios, dados de resposta, FK de usuário, instante e NULL.
  - Resultado: **20/20 PASS**.
- **Concorrência (2/2 PASS):**
  - **C1:** cancelamento confirmado primeiro; o aceite concorrente com `WHERE status='PENDENTE'` aguardou o bloqueio e afetou 0 linhas.
  - **C2:** a varredura temporal afetou só plantões encerrados e, repetida, afetou 0 linhas (idempotente).

Reproduzir: `python3 validar_mig01.py` (requer `mysqld` e `mysql` locais; não usa rede nem dados reais).

## Não atualizado (bloqueio)

- **Modelo Workbench V1.1:** não produzido. O Workbench 8.0.47 local exige display gráfico; o único disponível é a sessão de desktop do usuário, e o procedimento nativo do projeto (`../tools/run_native_workbench.sh`) depende de baixar pacotes e de um Xvfb isolado, não disponíveis nesta execução. Executar a GUI na sessão do usuário não foi autorizado.
- **Também não atualizados:** extração física (`../estrutura_fisica.json`), diagramas EER e recorte DB-B, que continuam descrevendo a **V1** (34/79/50). As contagens da V1.1 valem só para esta pasta.
- **Aplicação:** não alterada. A efetivação física da invalidação temporal (varredura agendada) continua proposta técnica, sem frequência definida.
