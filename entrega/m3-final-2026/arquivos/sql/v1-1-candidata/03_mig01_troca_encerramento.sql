-- MIG-01 — Metadados de encerramento da solicitação de troca (versão física candidata V1.1)
-- Rodada 4P.2 (2026-11-30). Delta isolado: o SQL V1 (01_schema_completo_v1.sql) e o
-- modelo rede_de_apoio_v1.mwb permanecem inalterados.
-- Regras de origem (candidatas aprovadas pelo usuário, não aprovação coletiva):
--   RC-01 (cancelamento pelo solicitante), RC-02 (invalidação por alteração ou
--   cancelamento do plantão), DC-01 (invalidação por encerramento temporal).
-- Semântica de CHECK no MySQL 8: a restrição só é violada quando a expressão é FALSE;
-- expressões NULL (UNKNOWN) são aceitas. Por isso todas as condições abaixo usam
-- IS NULL / IS NOT NULL e comparações sobre colunas já garantidas como NOT NULL.

ALTER TABLE solicitacao_troca_plantao
  ADD COLUMN encerramento_motivo VARCHAR(32) NULL AFTER respondida_em,
  ADD COLUMN encerramento_origem VARCHAR(10) NULL AFTER encerramento_motivo,
  ADD COLUMN encerrada_por_membro_id BIGINT UNSIGNED NULL AFTER encerramento_origem,
  ADD COLUMN encerrada_por_usuario_id BIGINT UNSIGNED NULL AFTER encerrada_por_membro_id,
  ADD COLUMN encerrada_em DATETIME(6) NULL AFTER encerrada_por_usuario_id,
  ADD KEY ix_troca_encerrada_membro (rede_id, encerrada_por_membro_id),
  ADD KEY ix_troca_encerrada_usuario (encerrada_por_usuario_id),
  ADD CONSTRAINT ck_troca_enc_motivo CHECK (
    encerramento_motivo IS NULL OR encerramento_motivo IN
      ('CANCELADA_SOLICITANTE','INVALIDADA_ALTERACAO','INVALIDADA_CANCELAMENTO','INVALIDADA_ENCERRAMENTO')),
  ADD CONSTRAINT ck_troca_enc_origem CHECK (
    encerramento_origem IS NULL OR encerramento_origem IN ('HUMANA','SISTEMA')),
  -- Estado × metadados: CANCELADA exige motivo, origem e instante e não tem dados de resposta;
  -- qualquer outro estado não tem metadados de encerramento.
  ADD CONSTRAINT ck_troca_enc_coerencia CHECK (
    (status = 'CANCELADA'
       AND encerramento_motivo IS NOT NULL AND encerramento_origem IS NOT NULL
       AND encerrada_em IS NOT NULL
       AND respondido_por_membro_id IS NULL AND respondida_em IS NULL)
    OR
    (status <> 'CANCELADA'
       AND encerramento_motivo IS NULL AND encerramento_origem IS NULL
       AND encerrada_em IS NULL
       AND encerrada_por_membro_id IS NULL AND encerrada_por_usuario_id IS NULL)),
  -- RC-01: cancelamento humano pelo próprio solicitante.
  ADD CONSTRAINT ck_troca_enc_solicitante CHECK (
    encerramento_motivo IS NULL OR encerramento_motivo <> 'CANCELADA_SOLICITANTE'
    OR (encerramento_origem = 'HUMANA'
        AND encerrada_por_membro_id IS NOT NULL
        AND encerrada_por_membro_id = solicitante_membro_id
        AND encerrada_por_usuario_id IS NULL)),
  -- RC-02: invalidação sistêmica disparada por comando humano sobre o plantão (autor registrado).
  ADD CONSTRAINT ck_troca_enc_comando CHECK (
    encerramento_motivo IS NULL
    OR encerramento_motivo NOT IN ('INVALIDADA_ALTERACAO','INVALIDADA_CANCELAMENTO')
    OR (encerramento_origem = 'SISTEMA'
        AND encerrada_por_usuario_id IS NOT NULL
        AND encerrada_por_membro_id IS NULL)),
  -- DC-01: invalidação puramente temporal, sem autor humano.
  ADD CONSTRAINT ck_troca_enc_temporal CHECK (
    encerramento_motivo IS NULL OR encerramento_motivo <> 'INVALIDADA_ENCERRAMENTO'
    OR (encerramento_origem = 'SISTEMA'
        AND encerrada_por_usuario_id IS NULL
        AND encerrada_por_membro_id IS NULL)),
  ADD CONSTRAINT fk_troca_encerrada_membro FOREIGN KEY (rede_id, encerrada_por_membro_id)
    REFERENCES membro_rede (rede_id, membro_id),
  ADD CONSTRAINT fk_troca_encerrada_usuario FOREIGN KEY (encerrada_por_usuario_id)
    REFERENCES usuario (usuario_id);
