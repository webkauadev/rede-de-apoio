"""Run INSIDE MySQL Workbench 8.0.47 (--run-script). No database connection.
Opens a COPY of the historical V1 model, adds ONLY the MIG-01 objects to solicitacao_troca_plantao,
creates connections for the two new FKs in the diagrams that already show both ends, and saves V1.1.
Env: RDA_WB_INPUT (V1 copy), RDA_WB_OUTPUT (staging dir)."""
import grt, os, sys, json, hashlib, traceback
from pathlib import Path
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wb_snapshot import snapshot

out = Path(os.environ['RDA_WB_OUTPUT'])
proof = {'startedUtc': datetime.now(timezone.utc).isoformat()}
try:
    src = Path(os.environ['RDA_WB_INPUT'])
    proof['inputSha256'] = hashlib.sha256(src.read_bytes()).hexdigest()
    grt.modules.Workbench.openModel(str(src))
    model = grt.root.wb.doc.physicalModels[0]
    before = snapshot(model)
    tables = {t.name: t for s in model.catalog.schemata for t in s.tables}
    assert len(tables) == 34 and sum(len(t.foreignKeys) for t in tables.values()) == 79 and len(model.diagrams) == 6
    t = tables['solicitacao_troca_plantao']
    assert [c.name for c in t.columns][-1] == 'respondida_em' and len(t.columns) == 11
    types = model.catalog.simpleDatatypes
    newcols = {}
    for name, typ, unsigned in [('encerramento_motivo', 'VARCHAR(32)', False), ('encerramento_origem', 'VARCHAR(10)', False),
                                ('encerrada_por_membro_id', 'BIGINT', True), ('encerrada_por_usuario_id', 'BIGINT', True),
                                ('encerrada_em', 'DATETIME(6)', False)]:
        c = grt.classes.db_mysql_Column()
        c.name = name
        c.owner = t
        assert c.setParseType(typ, types) == 1, typ
        if unsigned:
            c.flags.append('UNSIGNED')
        c.isNotNull = 0
        t.addColumn(c)
        newcols[name] = c
    cols = {c.name: c for c in t.columns}
    newidx = {}
    for name, cnames in [('ix_troca_encerrada_membro', ['rede_id', 'encerrada_por_membro_id']), ('ix_troca_encerrada_usuario', ['encerrada_por_usuario_id'])]:
        ix = grt.classes.db_mysql_Index()
        ix.name = name
        ix.owner = t
        ix.indexType = 'INDEX'
        for cn in cnames:
            ic = grt.classes.db_mysql_IndexColumn()
            ic.owner = ix
            ic.referencedColumn = cols[cn]
            ix.columns.append(ic)
        t.addIndex(ix)
        newidx[name] = ix
    newfks = []
    for name, parent, cnames, pnames, ixname in [
            ('fk_troca_encerrada_membro', 'membro_rede', ['rede_id', 'encerrada_por_membro_id'], ['rede_id', 'membro_id'], 'ix_troca_encerrada_membro'),
            ('fk_troca_encerrada_usuario', 'usuario', ['encerrada_por_usuario_id'], ['usuario_id'], 'ix_troca_encerrada_usuario')]:
        p = tables[parent]
        pcols = {c.name: c for c in p.columns}
        fk = grt.classes.db_mysql_ForeignKey()
        fk.name = name
        fk.owner = t
        fk.referencedTable = p
        for cn in cnames:
            fk.columns.append(cols[cn])
        for pn in pnames:
            fk.referencedColumns.append(pcols[pn])
        fk.updateRule = 'NO ACTION'
        fk.deleteRule = 'NO ACTION'
        fk.index = newidx[ixname]
        # same rule as the V1 native correction: child end many unless a unique key covers the FK columns;
        # child end never mandatory; parent end mandatory only when every FK column is NOT NULL.
        fk.many = 1
        fk.mandatory = 0
        fk.referencedMandatory = 0
        t.foreignKeys.append(fk)
        newfks.append(fk)
    # Workbench's own FK listener creates the relationship figure in every diagram that already
    # shows both tables; only create it explicitly if that did not happen.
    conns = []
    for d in model.diagrams:
        shown = {f.table.name for f in d.figures if hasattr(f, 'table') and f.table}
        for fk in newfks:
            if 'solicitacao_troca_plantao' in shown and fk.referencedTable.name in shown:
                auto = any(c.foreignKey == fk for c in d.connections)
                if not auto:
                    d.createConnectionForForeignKey(fk)
                conns.append({'diagram': d.name, 'foreignKey': fk.name, 'createdByWorkbenchListener': auto,
                              'present': any(c.foreignKey == fk for c in d.connections)})
    proof['connectionsAdded'] = conns
    # The main diagram's title states the relationship count; it is the only other representation affected.
    main = model.diagrams[0]
    assert main.name == 'V1 - 34 tabelas e 79 relacionamentos'
    main.name = 'V1.1 candidata - 34 tabelas e 81 relacionamentos'
    proof['mainDiagramRenamed'] = ['V1 - 34 tabelas e 79 relacionamentos', main.name]
    after = snapshot(model)
    proof['before'] = before
    proof['after'] = after
    proof['nativeSaveReturnCode'] = grt.modules.Workbench.saveModelAs(str(out / 'rede_de_apoio_v1_1_candidata.mwb'))
    proof['status'] = 'PASS'
except Exception:
    proof['status'] = 'FAIL'
    proof['traceback'] = traceback.format_exc()
finally:
    proof['finishedUtc'] = datetime.now(timezone.utc).isoformat()
    (out / 'workbench_v1_1_criacao.json').write_text(json.dumps(proof, indent=1, default=str))
