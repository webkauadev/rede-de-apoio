"""Shared helper (imported by the Workbench scripts): deterministic snapshot of a native model."""


def col_type(c):
    t = c.formattedType.lower()
    return t + (' unsigned' if 'UNSIGNED' in list(c.flags) else '')


def snapshot(model):
    tables = sorted((t for s in model.catalog.schemata for t in s.tables), key=lambda t: t.name)
    snap = {'tables': {}, 'diagrams': []}
    for t in tables:
        snap['tables'][t.name] = {
            'columns': [[c.name, col_type(c), int(c.isNotNull)] for c in t.columns],
            'indices': sorted([[i.name, i.indexType, int(i.unique), int(i.isPrimary), [ic.referencedColumn.name for ic in i.columns]] for i in t.indices]),
            'foreignKeys': sorted([[f.name, f.referencedTable.name, [c.name for c in f.columns], [c.name for c in f.referencedColumns],
                                    f.updateRule, f.deleteRule, f.index.name if f.index else None, int(f.many), int(f.mandatory), int(f.referencedMandatory)]
                                   for f in t.foreignKeys]),
        }
    for d in model.diagrams:
        figs = sorted([[f.table.name, f.left, f.top, f.width, f.color, int(f.expanded)] for f in d.figures if hasattr(f, 'table') and f.table], key=lambda x: x[0])
        conns = sorted(c.foreignKey.owner.name + '.' + c.foreignKey.name for c in d.connections if c.foreignKey)
        snap['diagrams'].append({'name': d.name, 'figures': figs, 'heights': {f.table.name: f.height for f in d.figures if hasattr(f, 'table') and f.table}, 'connections': conns})
    return snap
