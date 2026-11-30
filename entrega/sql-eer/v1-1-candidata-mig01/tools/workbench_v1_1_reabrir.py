"""Run INSIDE MySQL Workbench 8.0.47 (--run-script), in a process separate from the creation.
Reopens the saved V1.1 model, verifies it against the physical extraction captured from MySQL
(RDA_FISICA = estrutura_fisica_v1_1.json), checks the 81 cardinalities and exports the six diagrams.
Env: RDA_WB_INPUT (V1.1 model), RDA_WB_OUTPUT (staging dir), RDA_FISICA."""
import grt, os, sys, json, hashlib, traceback
from pathlib import Path
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wb_snapshot import snapshot, col_type

out = Path(os.environ['RDA_WB_OUTPUT'])
proof = {'startedUtc': datetime.now(timezone.utc).isoformat(), 'separateProcess': True}
try:
    src = Path(os.environ['RDA_WB_INPUT'])
    proof['inputSha256'] = hashlib.sha256(src.read_bytes()).hexdigest()
    grt.modules.Workbench.openModel(str(src))
    proof['nativeOpenModel'] = True
    model = grt.root.wb.doc.physicalModels[0]
    fis = json.load(open(os.environ['RDA_FISICA']))
    tables = {t.name: t for s in model.catalog.schemata for t in s.tables}
    diffs = []
    # tables and columns (name, order, type, nullability)
    exp_cols = {}
    for c in fis['columns']:
        exp_cols.setdefault(c['table'], []).append([c['name'], c['type'].lower(), int(not c['nullable'])])
    if sorted(tables) != sorted(exp_cols):
        diffs.append({'tables': [sorted(tables), sorted(exp_cols)]})
    for tn, t in tables.items():
        got = [[c.name, col_type(c), int(c.isNotNull)] for c in t.columns]
        if got != exp_cols.get(tn):
            diffs.append({'columns': tn, 'workbench': got, 'sql': exp_cols.get(tn)})
    # foreign keys: columns, referenced table/columns, rules
    exp_fk = {}
    for r in fis['foreignKeys']:
        exp_fk.setdefault((r['child'], r['name']), []).append(r)
    got_fk = {(t.name, f.name): f for t in tables.values() for f in t.foreignKeys}
    if sorted(got_fk) != sorted(exp_fk):
        diffs.append({'foreignKeyNames': [sorted(set(got_fk) - set(exp_fk)), sorted(set(exp_fk) - set(got_fk))]})
    for k, f in got_fk.items():
        rows = sorted(exp_fk.get(k, []), key=lambda r: r['position'])
        if not rows:
            continue
        ok = (f.referencedTable.name == rows[0]['parent'] and [c.name for c in f.columns] == [r['childColumn'] for r in rows]
              and [c.name for c in f.referencedColumns] == [r['parentColumn'] for r in rows]
              and f.updateRule == rows[0]['updateRule'] and f.deleteRule == rows[0]['deleteRule'])
        if not ok:
            diffs.append({'foreignKey': k})
    # indexes (all, including non-unique): name, columns, uniqueness
    exp_ix = {}
    for r in fis['allIndexes']:
        exp_ix.setdefault((r['tableName'], r['name']), {'unique': r['unique'], 'cols': []})['cols'].append(r['columnName'])
    got_ix = {(t.name, 'PRIMARY' if i.isPrimary else i.name): {'unique': bool(i.unique or i.isPrimary), 'cols': [ic.referencedColumn.name for ic in i.columns]}
              for t in tables.values() for i in t.indices}
    if got_ix != exp_ix:
        diffs.append({'indexes': {'onlyWorkbench': sorted(map(list, set(got_ix) - set(exp_ix))), 'onlySql': sorted(map(list, set(exp_ix) - set(got_ix))),
                                  'different': sorted(list(k) for k in set(got_ix) & set(exp_ix) if got_ix[k] != exp_ix[k])}})
    proof['comparison_differences'] = diffs
    proof['counts'] = {'tables': len(tables), 'columns': sum(len(t.columns) for t in tables.values()), 'foreignKeys': len(got_fk),
                       'indexes': len(got_ix), 'diagrams': len(model.diagrams),
                       'sqlChecks': len(fis['checks'])}
    # CHECK constraints: does the native model hold them?
    try:
        n = sum(len(t.checks) for t in tables.values())
        proof['workbenchCheckObjects'] = n
    except Exception as e:
        proof['workbenchCheckObjects'] = 'not represented in this Workbench model (%s)' % type(e).__name__
    # cardinality rule (same as the V1 native correction)
    card = []
    for t in tables.values():
        unique = [{ic.referencedColumn.name for ic in i.columns} for i in t.indices if i.unique or i.isPrimary]
        for f in t.foreignKeys:
            cols = {c.name for c in f.columns}
            em = int(not any(u and u <= cols for u in unique))
            epm = int(all(c.isNotNull for c in f.columns))
            ok = (f.many, f.mandatory, f.referencedMandatory) == (em, 0, epm)
            card.append({'table': t.name, 'foreignKey': f.name, 'many': f.many, 'mandatory': f.mandatory, 'referencedMandatory': f.referencedMandatory, 'ok': bool(ok)})
    proof['cardinalities'] = card
    proof['cardinalitiesOk'] = all(c['ok'] for c in card)
    proof['snapshot'] = snapshot(model)
    proof['exports'] = []
    for i, d in enumerate(model.diagrams):
        suffix = 'geral' if i == 0 else d.name
        grt.modules.Workbench.activateDiagram(d)
        row = {'name': d.name, 'figures': len(d.figures), 'connections': len(d.connections)}
        for ext, fn in [('svg', grt.modules.Workbench.exportSVG), ('png', grt.modules.Workbench.exportPNG)]:
            path = out / ('diagrama_' + suffix + '.' + ext)
            row[ext] = {'returnCode': fn(str(path)), 'bytes': path.stat().st_size, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
        proof['exports'].append(row)
    proof['status'] = 'PASS' if (not diffs and proof['cardinalitiesOk'] and len(tables) == 34 and len(got_fk) == 81) else 'FAIL'
except Exception:
    proof['status'] = 'FAIL'
    proof['traceback'] = traceback.format_exc()
finally:
    proof['finishedUtc'] = datetime.now(timezone.utc).isoformat()
    (out / 'workbench_v1_1_reabertura.json').write_text(json.dumps(proof, indent=1, default=str))
