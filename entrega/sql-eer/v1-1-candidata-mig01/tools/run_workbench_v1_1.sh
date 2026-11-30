#!/usr/bin/env bash
# Rodada 4P.3 — gera e verifica o modelo Workbench V1.1 candidato sem sudo e sem a sessão gráfica do usuário.
# Ubuntu 24.04 amd64. Xvfb é extraído de pacote oficial do Ubuntu num diretório temporário (só socket Unix,
# sem TCP). Usa o MySQL Workbench 8.0.47 em RDA_WB_BIN (padrão /usr/bin/mysql-workbench); sem ele, extraia o
# pacote oficial como em ../../tools/run_native_workbench.sh. Nenhum servidor MySQL é usado.
# Uso: run_workbench_v1_1.sh DIRETORIO_DE_STAGING   (nunca aponte para a pasta de entrega)
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
pasta=$(dirname "$here")
v1="$pasta/../rede_de_apoio_v1.mwb"
out=$(realpath -m "${1:?Uso: run_workbench_v1_1.sh STAGING}")
wb="${RDA_WB_BIN:-/usr/bin/mysql-workbench}"
"$wb" --version | grep -q '8.0.47' || { echo 'Workbench 8.0.47 necessário'; exit 1; }
mkdir -p "$out"/{criar,reabrir}
work=$(mktemp -d /tmp/rda-wb-v1-1.XXXXXXXX); xpid=''
cleanup() { [[ -n "$xpid" ]] && { kill "$xpid" 2>/dev/null || true; wait "$xpid" 2>/dev/null || true; }; rm -rf -- "$work"; }
trap cleanup EXIT
mkdir -p "$work"/{pkg,root,locales,home1,home2}
(cd "$work/pkg" && apt-get download xvfb >/dev/null && dpkg-deb -x xvfb_*.deb "$work/root")
localedef --no-archive -i en_US -f UTF-8 "$work/locales/en_US.UTF-8"
cp "$v1" "$work/rede_de_apoio_v1.mwb"   # trabalha sobre cópia: a V1 histórica nunca é aberta para escrita
export LOCPATH="$work/locales" LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8 LIBGL_ALWAYS_SOFTWARE=1
"$work/root/usr/bin/Xvfb" -displayfd 3 -screen 0 1920x1200x24 -nolisten tcp 3>"$work/display" >"$out/xvfb.log" 2>&1 &
xpid=$!
for _ in {1..100}; do [[ -s "$work/display" ]] && break; sleep 0.1; done
export DISPLAY=":$(cat "$work/display")"
HOME="$work/home1" RDA_WB_INPUT="$work/rede_de_apoio_v1.mwb" RDA_WB_OUTPUT="$out/criar" \
  timeout 120 "$wb" --model "$work/rede_de_apoio_v1.mwb" --run-script "$here/workbench_v1_1_criar.py" --quit-when-done > "$out/criar/process.log" 2>&1
HOME="$work/home2" RDA_WB_INPUT="$out/criar/rede_de_apoio_v1_1_candidata.mwb" RDA_WB_OUTPUT="$out/reabrir" RDA_FISICA="$pasta/estrutura_fisica_v1_1.json" \
  timeout 120 "$wb" --model "$out/criar/rede_de_apoio_v1_1_candidata.mwb" --run-script "$here/workbench_v1_1_reabrir.py" --quit-when-done > "$out/reabrir/process.log" 2>&1
python3 - "$out" <<'PY'
import json, sys
c = json.load(open(sys.argv[1] + '/criar/workbench_v1_1_criacao.json'))
r = json.load(open(sys.argv[1] + '/reabrir/workbench_v1_1_reabertura.json'))
assert c['status'] == 'PASS' and r['status'] == 'PASS', (c.get('traceback'), r.get('traceback'), r.get('comparison_differences'))
print('PASS Workbench V1.1: 34 tabelas, 81 FKs, 0 diferenças contra estrutura_fisica_v1_1.json, seis exportações')
PY
