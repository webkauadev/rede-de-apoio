#!/usr/bin/env python3
"""Validação descartável da MIG-01 (Rodada 4P.2). Instância mysqld local temporária, sem rede."""
import json, os, shutil, subprocess, sys, tempfile, time, threading
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent  # entrega/sql-eer
V1 = REPO / '01_schema_completo_v1.sql'
DELTA = REPO / 'v1-1-candidata-mig01/03_mig01_troca_encerramento.sql'
COMB = REPO / 'v1-1-candidata-mig01/01_schema_completo_v1_1_candidata.sql'
OUT = REPO / 'v1-1-candidata-mig01/validacao_mig01.json'

work = Path(tempfile.mkdtemp(prefix='rda-mig01-'))
data, sock, pid, log = work / 'data', work / 'mysqld.sock', work / 'mysqld.pid', work / 'error.log'
proc = None
R = {'executado_em': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'instancia': {}, 'contagens': {}, 'testes': [], 'concorrencia': [], 'resultado': None}


def mysql(sql, db='rede_de_apoio', check=False, stdin=None):
    args = ['mysql', '--no-defaults', '-uroot', f'--socket={sock}', '-N', '-B']
    if db:
        args.append(db)
    if stdin is None:
        args += ['-e', sql]
        p = subprocess.run(args, capture_output=True, text=True)
    else:
        p = subprocess.run(args, input=Path(stdin).read_text(), capture_output=True, text=True)
    if check and p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p


def one(sql):
    return mysql(sql, check=True).stdout.strip()


def counts():
    q = lambda s: int(one(s))
    return {
        'tabelas': q("SELECT COUNT(*) FROM information_schema.TABLES WHERE TABLE_SCHEMA='rede_de_apoio' AND TABLE_TYPE='BASE TABLE'"),
        'fks': q("SELECT COUNT(*) FROM information_schema.REFERENTIAL_CONSTRAINTS WHERE CONSTRAINT_SCHEMA='rede_de_apoio'"),
        'checks': q("SELECT COUNT(*) FROM information_schema.CHECK_CONSTRAINTS WHERE CONSTRAINT_SCHEMA='rede_de_apoio'"),
        'colunas_troca': q("SELECT COUNT(*) FROM information_schema.COLUMNS WHERE TABLE_SCHEMA='rede_de_apoio' AND TABLE_NAME='solicitacao_troca_plantao'"),
    }


def expect(name, sql, ok=True, code=None):
    p = mysql(sql)
    got_ok = p.returncode == 0
    err = p.stderr.strip().splitlines()[-1] if p.stderr.strip() else ''
    passed = (got_ok == ok) and (code is None or (code in err))
    R['testes'].append({'teste': name, 'esperado': 'aceito' if ok else f'rejeitado ({code})', 'obtido': 'aceito' if got_ok else err[:160], 'resultado': 'PASS' if passed else 'FAIL'})
    return passed


try:
    subprocess.run(['mysqld', '--no-defaults', '--initialize-insecure', f'--datadir={data}', f'--log-error={log}'], check=True, capture_output=True)
    proc = subprocess.Popen(['mysqld', '--no-defaults', f'--datadir={data}', f'--socket={sock}', f'--pid-file={pid}', f'--log-error={log}', '--skip-networking', '--mysqlx=OFF', '--innodb-lock-wait-timeout=10'])
    for _ in range(120):
        if sock.exists() and mysql('SELECT 1', db=None).returncode == 0:
            break
        time.sleep(0.5)
    R['instancia'] = {'versao': mysql('SELECT VERSION()', db=None, check=True).stdout.strip(), 'rede': 'desativada (somente socket local)', 'diretorio': 'temporário, removido ao final'}

    # 1) V1 histórica
    p = mysql('', db=None, stdin=V1)
    assert p.returncode == 0, p.stderr
    R['contagens']['v1'] = counts()
    # 2) delta MIG-01 sobre a V1 (caminho de migração)
    p = mysql('', stdin=DELTA)
    assert p.returncode == 0, p.stderr
    R['contagens']['v1_mais_mig01'] = counts()

    # semente
    seed = """
    INSERT INTO usuario(nome,email_normalizado,tipo_acesso) VALUES
      ('Fixture A','mig01-a@example.invalid','CUIDADOR'),('Fixture B','mig01-b@example.invalid','CUIDADOR'),
      ('Fixture C','mig01-c@example.invalid','CUIDADOR'),('Fixture D','mig01-d@example.invalid','CUIDADOR');
    INSERT INTO pessoa_idosa(nome,cadastrado_por_usuario_id) VALUES ('Perfil sintético 1',1),('Perfil sintético 2',1);
    INSERT INTO rede_cuidado(pessoa_idosa_id,nome,criada_por_usuario_id) VALUES (1,'Rede 1',1),(2,'Rede 2',1);
    INSERT INTO membro_rede(rede_id,usuario_id,categoria,vinculado_por_usuario_id) VALUES
      (1,1,'FAMILIAR',1),(1,2,'FAMILIAR',1),(1,3,'PROFISSIONAL_SAUDE',1),(2,4,'FAMILIAR',1);
    INSERT INTO plantao(rede_id,membro_responsavel_id,inicio_em,fim_em,criado_por_usuario_id) VALUES
      (1,1,NOW(6)+INTERVAL 1 DAY,NOW(6)+INTERVAL 1 DAY+INTERVAL 4 HOUR,1),
      (1,1,NOW(6)-INTERVAL 1 DAY,NOW(6)-INTERVAL 1 DAY+INTERVAL 4 HOUR,1);
    """
    mysql(seed, check=True)
    ins = lambda pl=1: f"INSERT INTO solicitacao_troca_plantao(rede_id,plantao_id,versao_plantao_esperada,solicitante_membro_id,destinatario_membro_id) VALUES (1,{pl},1,1,2)"
    upd = lambda tid, s: f"UPDATE solicitacao_troca_plantao SET {s} WHERE troca_id={tid}"
    newid = lambda pl=1: (mysql(ins(pl), check=True), int(one('SELECT MAX(troca_id) FROM solicitacao_troca_plantao')))[1]

    # positivos
    expect('P1 solicitação PENDENTE sem metadados', ins())
    t = newid(); expect('P2 cancelamento pelo solicitante (RC-01)', upd(t, "status='CANCELADA',encerramento_motivo='CANCELADA_SOLICITANTE',encerramento_origem='HUMANA',encerrada_por_membro_id=1,encerrada_em=NOW(6)"))
    t = newid(); expect('P3 invalidação por alteração do plantão (RC-02)', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ALTERACAO',encerramento_origem='SISTEMA',encerrada_por_usuario_id=1,encerrada_em=NOW(6)"))
    t = newid(); expect('P4 invalidação por cancelamento do plantão (RC-02)', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_CANCELAMENTO',encerramento_origem='SISTEMA',encerrada_por_usuario_id=1,encerrada_em=NOW(6)"))
    t = newid(2); expect('P5 invalidação por encerramento temporal (DC-01)', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ENCERRAMENTO',encerramento_origem='SISTEMA',encerrada_em=NOW(6)"))
    t = newid(); expect('P6 aceite com dados de resposta e sem metadados de encerramento', upd(t, "status='ACEITA',respondido_por_membro_id=2,respondida_em=NOW(6)"))
    # negativos
    C, F = '3819', '1452'
    t = newid(); expect('N1 CANCELADA sem motivo', upd(t, "status='CANCELADA',encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N2 PENDENTE com motivo preenchido', upd(t, "encerramento_motivo='INVALIDADA_ALTERACAO',encerramento_origem='SISTEMA',encerrada_por_usuario_id=1,encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N3 cancelamento "pelo solicitante" feito por outro membro', upd(t, "status='CANCELADA',encerramento_motivo='CANCELADA_SOLICITANTE',encerramento_origem='HUMANA',encerrada_por_membro_id=2,encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N4 cancelamento do solicitante com origem SISTEMA', upd(t, "status='CANCELADA',encerramento_motivo='CANCELADA_SOLICITANTE',encerramento_origem='SISTEMA',encerrada_por_membro_id=1,encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N5 invalidação por alteração sem autor do comando', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ALTERACAO',encerramento_origem='SISTEMA',encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N6 invalidação temporal com autor humano', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ENCERRAMENTO',encerramento_origem='SISTEMA',encerrada_por_usuario_id=1,encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N7 motivo fora do domínio', upd(t, "status='CANCELADA',encerramento_motivo='EXPIRADA',encerramento_origem='SISTEMA',encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N8 origem fora do domínio', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ENCERRAMENTO',encerramento_origem='MANUAL',encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N9 CANCELADA com dados de resposta', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ENCERRAMENTO',encerramento_origem='SISTEMA',encerrada_em=NOW(6),respondida_em=NOW(6)"), False, C)
    t = newid(); expect('N10 autor membro de outra rede: barrado pela igualdade ao solicitante (a FK composta fk_troca_encerrada_membro é redundante com fk_troca_solicitante e não é violável isoladamente)', upd(t, "status='CANCELADA',encerramento_motivo='CANCELADA_SOLICITANTE',encerramento_origem='HUMANA',encerrada_por_membro_id=4,encerrada_em=NOW(6)"), False, '3819')
    t = newid(); expect('N11 autor usuário inexistente (FK)', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ALTERACAO',encerramento_origem='SISTEMA',encerrada_por_usuario_id=999,encerrada_em=NOW(6)"), False, F)
    t = newid(); expect('N12 CANCELADA sem instante', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ENCERRAMENTO',encerramento_origem='SISTEMA'"), False, C)
    t = newid(); expect('N13 NULL não burla o CHECK: cancelamento do solicitante sem autor', upd(t, "status='CANCELADA',encerramento_motivo='CANCELADA_SOLICITANTE',encerramento_origem='HUMANA',encerrada_em=NOW(6)"), False, C)
    t = newid(); expect('N14 NULL não burla o CHECK: CANCELADA com origem NULL', upd(t, "status='CANCELADA',encerramento_motivo='INVALIDADA_ENCERRAMENTO',encerrada_em=NOW(6)"), False, C)

    # concorrência: atualização condicional atômica (cancelamento × aceite)
    t = newid()
    a_sql = f"START TRANSACTION; UPDATE solicitacao_troca_plantao SET status='CANCELADA',encerramento_motivo='CANCELADA_SOLICITANTE',encerramento_origem='HUMANA',encerrada_por_membro_id=1,encerrada_em=NOW(6) WHERE troca_id={t} AND status='PENDENTE'; SELECT ROW_COUNT(); SELECT SLEEP(3); COMMIT;"
    b_sql = f"UPDATE solicitacao_troca_plantao SET status='ACEITA',respondido_por_membro_id=2,respondida_em=NOW(6) WHERE troca_id={t} AND status='PENDENTE'; SELECT ROW_COUNT();"
    res = {}
    def run(k, s):
        res[k] = mysql(s)
    th = threading.Thread(target=run, args=('A', a_sql)); th.start(); time.sleep(1)
    t0 = time.time(); run('B', b_sql); waited = round(time.time() - t0, 1); th.join()
    a_rows = res['A'].stdout.split()[0]; b_rows = res['B'].stdout.split()[-1]
    final = one(f"SELECT status FROM solicitacao_troca_plantao WHERE troca_id={t}")
    ok = a_rows == '1' and b_rows == '0' and final == 'CANCELADA' and waited >= 1.0
    R['concorrencia'].append({'teste': 'C1 cancelamento confirmado primeiro; aceite concorrente com WHERE status=PENDENTE', 'linhas_A': a_rows, 'linhas_B': b_rows, 'B_aguardou_s': waited, 'estado_final': final, 'resultado': 'PASS' if ok else 'FAIL'})
    # varredura temporal idempotente (DC-01)
    newid(2); newid(2)
    sweep = "UPDATE solicitacao_troca_plantao s JOIN plantao p ON p.rede_id=s.rede_id AND p.plantao_id=s.plantao_id SET s.status='CANCELADA',s.encerramento_motivo='INVALIDADA_ENCERRAMENTO',s.encerramento_origem='SISTEMA',s.encerrada_em=NOW(6) WHERE s.status='PENDENTE' AND p.fim_em <= NOW(6); SELECT ROW_COUNT();"
    r1 = mysql(sweep, check=True).stdout.split()[-1]; r2 = mysql(sweep, check=True).stdout.split()[-1]
    pend_future = one("SELECT COUNT(*) FROM solicitacao_troca_plantao s JOIN plantao p ON p.plantao_id=s.plantao_id WHERE s.status='PENDENTE' AND p.fim_em > NOW(6)")
    ok = r1 == '2' and r2 == '0' and int(pend_future) >= 1
    R['concorrencia'].append({'teste': 'C2 varredura temporal idempotente (só plantões encerrados)', 'primeira_execucao': r1, 'segunda_execucao': r2, 'pendentes_de_plantoes_futuros_preservadas': pend_future, 'resultado': 'PASS' if ok else 'FAIL'})

    # 3) esquema combinado V1.1 importado do zero
    mysql('DROP DATABASE rede_de_apoio', db=None, check=True)
    p = mysql('', db=None, stdin=COMB)
    assert p.returncode == 0, p.stderr
    R['contagens']['v1_1_combinado_do_zero'] = counts()
    R['contagens']['v1_1_combinado_igual_a_migracao'] = R['contagens']['v1_1_combinado_do_zero'] == R['contagens']['v1_mais_mig01']
    R['show_create'] = mysql('SHOW CREATE TABLE solicitacao_troca_plantao\\G', check=True).stdout
    allp = all(x['resultado'] == 'PASS' for x in R['testes'] + R['concorrencia']) and R['contagens']['v1_1_combinado_igual_a_migracao']
    R['resultado'] = 'PASS' if allp else 'FAIL'
finally:
    if proc:
        proc.terminate()
        try:
            proc.wait(timeout=30)
        except Exception:
            proc.kill()
    shutil.rmtree(work, ignore_errors=True)
    R['limpeza'] = 'instância encerrada e diretório temporário removido'
    OUT.write_text(json.dumps(R, ensure_ascii=False, indent=2) + '\n')
    print(R['resultado'], json.dumps(R['contagens'], ensure_ascii=False))
    for x in R['testes'] + R['concorrencia']:
        if x['resultado'] != 'PASS':
            print('FAIL', x)
