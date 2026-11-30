#!/usr/bin/env python3
"""Verificações do portal gerado (offline e web). Rodar depois de build_portal.py.

    python3 entrega/m3-final-2026/portal/verificar_build.py

Não acessa a rede e não altera nada. Sai com código 1 se alguma verificação obrigatória falhar.
A varredura de privacidade é informativa: lista ocorrências para decisão humana.
"""
from __future__ import annotations

import base64
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

PORTAL = Path(__file__).resolve().parent
OFF = PORTAL / "dist" / "rede-de-apoio-portal.html"
WEB = PORTAL / "web"
ok = True
rel = {}


def check(nome, cond, detalhe=""):
    global ok
    rel[nome] = "OK" if cond else "FALHA " + detalhe
    ok &= bool(cond)


def blocos(html):
    return {m.group(1): m.group(2) for m in re.finditer(r'<script type="application/json" id="([a-z-]+)">(.*?)</script>', html, re.S)}


off = OFF.read_text()
web = (WEB / "index.html").read_text()
bo, bw = blocos(off), blocos(web)
do, dw = json.loads(bo["data"]), json.loads(bw["data"])

# 1. Equivalência de conteúdo (exceto o carimbo de geração, que é o mesmo build)
check("equivalencia.dados", do == dw)
check("equivalencia.busca", json.loads(bo["search-index"]) == json.loads(bw["search-index"]))
ao, aw = json.loads(bo["assets"]), json.loads(bw["assets"])
check("equivalencia.ids_ativos", set(ao) == set(aw), f"{len(ao)} × {len(aw)}")
corpo = lambda h: re.sub(r'<script.*?</script>|<style>.*?</style>', "", h, flags=re.S)
check("equivalencia.html_capitulos", corpo(off) == corpo(web))
check("capitulos.25", len(do["chapters"]) == 25 and off.count('class="chapter"') == 25)
check("diagramas.33", len(do["catalog"]) == 33)

# 2. Integridade e referências dos ativos web
assets_dir = WEB / "assets"
arquivos = {f.name: f for f in assets_dir.iterdir()}
nomes_ok = all(re.fullmatch(r"(app\.)?[0-9a-f]{64}\.[a-z0-9]+", n) and hashlib.sha256(f.read_bytes()).hexdigest() in n
               for n, f in arquivos.items())
check("ativos.nome_sha256_integral", nomes_ok)
ref = {m["u"].split("/", 1)[1] for m in aw.values()}
js_ref = re.findall(r'<script src="assets/([^"]+)"', web)
check("ativos.referencias_existem", ref.issubset(arquivos) and all(j in arquivos for j in js_ref))
check("ativos.sem_orfaos", set(arquivos) == ref | set(js_ref), str(set(arquivos) - ref - set(js_ref)))
iguais = True
for aid, m in ao.items():
    raw = base64.b64decode(m["d"])
    if m["z"]:
        raw = gzip.decompress(raw)
    if hashlib.sha256(raw).hexdigest() != aw[aid]["u"].split("/", 1)[1].split(".")[0]:
        iguais = False
check("ativos.offline_igual_web_byte_a_byte", iguais)

# 3. Segurança
check("web.sem_script_inline_executavel", all('type="application/json"' in a for a in re.findall(r"<script(?![^>]*\bsrc=)([^>]*)>", web)))
vj = json.loads((WEB / "vercel.json").read_text())
csp = next(h["value"] for r in vj["headers"] for h in r["headers"] if h["key"] == "Content-Security-Policy")
check("web.csp_script_sem_unsafe_inline", "script-src 'self';" in csp and "'unsafe-inline'" not in csp.split("script-src")[1].split(";")[0])
for nome, h in (("offline", off), ("web", web)):
    sem_json = re.sub(r'<script type="application/json".*?</script>', "", h, flags=re.S)
    check(f"{nome}.sem_eventos_inline", not re.search(r"<[a-z][^>]*\son[a-z]+\s*=", sem_json, re.I))
    check(f"{nome}.sem_javascript_url", "javascript:" not in sem_json.lower())
    check(f"{nome}.json_sem_fechamento_de_script", all("</" not in b and "<!--" not in b for b in blocos(h).values()))
svg_ativo = re.compile(rb"<script|<foreignObject|\son[a-z]+\s*=|javascript:", re.I)
check("svg.sem_conteudo_ativo", not any(svg_ativo.search(f.read_bytes()) for f in arquivos.values() if f.suffix == ".svg"))
externos = set(re.findall(r'(?:src|href)="(https?://[^"/]+)', web))
carregados = set(re.findall(r'<(?:script|link|img|iframe)[^>]+(?:src|href)="(https?://[^"]+)', web))
check("web.nenhum_recurso_externo_carregado", not carregados, str(carregados))

# 4. Privacidade (informativo)
alvos = [("web/index.html", web)] + [(f"web/assets/{n}", f.read_text(errors="ignore")) for n, f in arquivos.items() if f.suffix in (".svg", ".js")]
padroes = {
    "e-mail": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}",
    "telefone_br": r"\(?\b\d{2}\)?\s?9?\d{4}-\d{4}\b",
    "cpf": r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
    "caminho_local": r"/home/[a-z]|/tmp/claude|C:\\\\Users",
    "token_credencial": r"glpat-|ghp_[A-Za-z0-9]|GITLAB_TOKEN|api[_-]?key\s*[=:]|BEGIN [A-Z ]*PRIVATE KEY",
    "sessao_claude": r"claude\.ai/code/session",
}
priv = {}
for k, rx in padroes.items():
    achados = []
    for nome, txt in alvos:
        for m in re.finditer(rx, txt):
            achados.append((nome, m.group(0)))
    priv[k] = sorted(set(achados))[:20]
nomes_pessoas = ["David Balbino", "Ruan Nogueira", "Henrique Bonatto", "Kauã Fernandes", "Kaua Fernandes", "Giulia"]
priv["nomes_reais_citados"] = {n: web.count(n) for n in nomes_pessoas}
priv["figma_file_keys"] = sorted(set(re.findall(r"figma\.com/design/([A-Za-z0-9]{10,})", web)))
priv["hosts_externos_linkados"] = sorted(externos)
check("privacidade.sem_credenciais_ou_caminhos_locais", not priv["token_credencial"] and not priv["caminho_local"] and not priv["sessao_claude"])

tam = {"offline_MB": round(OFF.stat().st_size / 1e6, 1), "web_index_MB": round((WEB / "index.html").stat().st_size / 1e6, 2),
       "web_total_MB": round(sum(f.stat().st_size for f in WEB.rglob("*") if f.is_file()) / 1e6, 1), "web_arquivos_assets": len(arquivos)}
print(json.dumps({"verificacoes": rel, "tamanhos": tam, "privacidade": priv}, ensure_ascii=False, indent=1))
sys.exit(0 if ok else 1)
