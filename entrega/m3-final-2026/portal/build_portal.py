#!/usr/bin/env python3
"""Gera o portal HTML autocontido da documentação acadêmica do Rede de Apoio.

Uso (a partir da raiz do repositório ou de qualquer pasta):

    python3 entrega/m3-final-2026/portal/build_portal.py

Saída: entrega/m3-final-2026/portal/dist/rede-de-apoio-portal.html

Fontes (nenhum texto é mantido manualmente em duplicidade):
- entrega/m3-final-2026/projeto.md ........................ 25 capítulos e identificação
- entrega/m3-final-2026/img/** ............................ diagramas, protótipo, Site Map
- entrega/sql-eer/v1-1-candidata-mig01/estrutura_fisica_v1_1.json .... banco interativo
- entrega/m3-final-2026/MATRIZ_RASTREABILIDADE_TECNICA.md (§3) ....... rastreabilidade
- docs/01_REQUIREMENTS/*.yaml ............................. RF, RNF, US, critérios
- acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.json .. métricas
- portal/src/catalogo.py .................................. metadados da central de diagramas
- portal/src/data/clg_c_extraido.json ..................... dados do CL-G candidato (reconstrução)

Dependências: Python 3.10+, markdown-it-py, PyYAML, Pygments, beautifulsoup4, lxml, Pillow.
Não acessa a rede.
"""
from __future__ import annotations

import base64
import os
import gzip
import hashlib
import html
import json
import re
import sys
import unicodedata
from collections import OrderedDict, defaultdict
from datetime import datetime
from pathlib import Path

import yaml
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from PIL import Image
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name, TextLexer

PORTAL = Path(__file__).resolve().parent
PKG = PORTAL.parent                      # entrega/m3-final-2026
REPO = PKG.parent.parent
SRC = PORTAL / "src"
DIST = PORTAL / "dist"
WEB = PORTAL / "web"                     # versão para hospedagem (gerada, não versionada)
sys.path.insert(0, str(SRC))
from catalogo import CATALOGO, CATEGORIAS, DOMINIOS  # noqa: E402

PUBLIC_EDITION = True
BRANCH = "docs/m3-final-publica" if PUBLIC_EDITION else "fd81184da988809c8f9463787d6b0148edcd67c7"
GH_BLOB = f"https://github.com/webkauadev/rede-de-apoio/blob/{BRANCH}/"
FIGMA = "https://www.figma.com/design/{key}/?node-id={node}"

# ----------------------------------------------------------------------------- ativos
ASSETS: "OrderedDict[str, dict]" = OrderedDict()
ASSET_BY_PATH: dict[str, str] = {}
ASSET_SRC: dict[str, Path] = {}
DOCUMENT_DOWNLOADS = {
    "INSTRUMENTOS_M3.md", "CATALOGO_ARTEFATOS.md", "CONFORMIDADE_TEMPLATE.md",
    "DECISOES_E_REGRAS_CANDIDATAS_M3.md",
    "CONFORMIDADE_DISCIPLINA.md", "MATRIZ_RASTREABILIDADE_TECNICA.md",
    "caracteristicas_requisitos.md", "FONTES_ACADEMICAS_AVA_M3.md",
    "arquivos/sql/v1-1-candidata/01_schema_completo_v1_1_candidata.sql",
    "arquivos/workbench/v1-1-candidata/rede_de_apoio_v1_1_candidata.mwb",
}
EMBED_EXT = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}


def asset(relpath: str, prefer_svg: bool = True) -> str | None:
    """Registra um arquivo (relativo ao pacote) e devolve o id do ativo embutido.

    Quando existe um SVG com o mesmo nome de um PNG, usa o SVG (mesmo diagrama, vetorial)."""
    p = (PKG / relpath).resolve()
    if prefer_svg and p.suffix.lower() == ".png" and p.with_suffix(".svg").exists():
        p = p.with_suffix(".svg")
    key = str(p)
    if key in ASSET_BY_PATH:
        return ASSET_BY_PATH[key]
    is_document = relpath in DOCUMENT_DOWNLOADS and p.is_relative_to(PKG)
    if PUBLIC_EDITION and p.is_relative_to(PKG / "img/prototipo"):
        return None
    if not p.is_file() or (p.suffix.lower() not in EMBED_EXT and not is_document):
        return None
    raw = p.read_bytes()
    if p.suffix.lower() == ".svg":
        assert_safe_svg(p, raw)
    aid = "a" + hashlib.sha1(p.relative_to(PKG).as_posix().encode()).hexdigest()[:10]
    mime = "application/octet-stream" if is_document else EMBED_EXT[p.suffix.lower()]
    meta = {"m": mime, "n": p.name, "s": len(raw)}
    if mime == "image/svg+xml":
        meta["z"] = 1
        meta["d"] = base64.b64encode(gzip.compress(raw, 9, mtime=0)).decode()
    else:
        meta["z"] = 0
        meta["d"] = base64.b64encode(raw).decode()
    if mime.startswith("image/") and mime != "image/svg+xml":
        with Image.open(p) as im:
            meta["w"], meta["h"] = im.size
    elif mime == "image/svg+xml":
        m = re.search(rb'<svg[^>]*\bwidth="([\d.]+)"[^>]*\bheight="([\d.]+)"', raw[:600])
        if m:
            meta["w"], meta["h"] = float(m.group(1)), float(m.group(2))
    ASSETS[aid] = meta
    ASSET_BY_PATH[key] = aid
    ASSET_SRC[aid] = p
    return aid


ACTIVE_SVG = re.compile(rb"<script|<foreignObject|\son[a-z]+\s*=|javascript:|<iframe|<embed|<object|(?:xlink:)?href=[\"'](?!#|data:image/)", re.I)


def assert_safe_svg(p: Path, raw: bytes) -> None:
    """Falha o build se um SVG tiver script, manipulador de evento, objeto incorporado ou referência externa."""
    m = ACTIVE_SVG.search(raw)
    assert not m, f"SVG com conteúdo ativo ou referência externa: {p.name}: {m.group(0)[:40]!r}"


def assert_safe_html(html_frag: str, origem: str) -> None:
    """Falha o build se o HTML gerado do Markdown tiver script, eventos inline, iframes ou URLs javascript:."""
    soup = BeautifulSoup(html_frag, "lxml")
    for tag in soup.find_all(["script", "iframe", "object", "embed", "style", "form", "base", "meta", "link"]):
        raise AssertionError(f"{origem}: elemento não permitido <{tag.name}>")
    for el in soup.find_all(True):
        for k, v in el.attrs.items():
            if k.lower().startswith("on"):
                raise AssertionError(f"{origem}: atributo de evento {k} em <{el.name}>")
            val = " ".join(v) if isinstance(v, list) else str(v)
            if k in ("href", "src") and val.strip().lower().startswith(("javascript:", "vbscript:", "data:text")):
                raise AssertionError(f"{origem}: URL não permitida em {k}")


def gh_url(relpath: str) -> str:
    p = (PKG / relpath).resolve()
    try:
        rel = p.relative_to(REPO)
    except ValueError:
        return relpath
    return GH_BLOB + rel.as_posix().replace(" ", "%20")


# ----------------------------------------------------------------------------- slugs (GitHub)
def slugify(text: str) -> str:
    t = text.strip().lower()
    t = re.sub(r"[^\w\- ]", "", t, flags=re.UNICODE)
    return t.replace(" ", "-")


def plain(inline_html: str) -> str:
    return BeautifulSoup(inline_html, "lxml").get_text()


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


# ----------------------------------------------------------------------------- markdown
md = MarkdownIt("commonmark", {"html": True, "linkify": False, "typographer": False}).enable(["table", "strikethrough"])
FORMATTER = HtmlFormatter(nowrap=True, classprefix="hl-")


def render_fence(self, tokens, idx, options, env):
    tok = tokens[idx]
    lang = (tok.info or "").strip().split()[0] if tok.info else ""
    try:
        lexer = get_lexer_by_name(lang) if lang else TextLexer()
    except Exception:
        lexer = TextLexer()
    code = highlight(tok.content, lexer, FORMATTER)
    label = html.escape(lang.upper()) if lang else "TEXTO"
    return (f'<div class="code"><div class="code-head"><span>{label}</span>'
            f'<button class="btn-ghost code-copy" type="button" aria-label="Copiar código">Copiar</button></div>'
            f'<pre><code class="hl lang-{html.escape(lang)}">{code}</code></pre></div>')


md.add_render_rule("fence", render_fence)
md.add_render_rule("code_block", render_fence)


def split_chapters(text: str):
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if re.match(r"^## \d+\. ", l)]
    front = "\n".join(lines[: idx[0]])
    chapters = []
    for k, i in enumerate(idx):
        end = idx[k + 1] if k + 1 < len(idx) else len(lines)
        m = re.match(r"^## (\d+)\. (.*)$", lines[i])
        chapters.append({"n": int(m.group(1)), "title": m.group(2).strip(), "md": "\n".join(lines[i:end])})
    return front, chapters


USED_SLUGS: dict[str, int] = {}
SLUG_CHAPTER: dict[str, int] = {}


def unique_slug(base: str) -> str:
    if base not in USED_SLUGS:
        USED_SLUGS[base] = 0
        return base
    USED_SLUGS[base] += 1
    return f"{base}-{USED_SLUGS[base]}"


def rewrite_href(href: str) -> dict:
    """Devolve atributos para o link reescrito."""
    if href.startswith("#"):
        return {"href": href}
    if re.match(r"^[a-z]+:", href):
        return {"href": href, "target": "_blank", "rel": "noopener", "class": "ext"}
    path, _, anchor = href.partition("#")
    if path in DOCUMENT_DOWNLOADS or path.startswith(("img/", "arquivos/", "../")):
        aid = asset(path)
        if aid:
            return {"href": "#", "data-asset-link": aid, "data-name": Path(path).name, "class": "asset-link"}
    url = gh_url(path) + (("#" + anchor) if anchor else "")
    return {"href": url, "target": "_blank", "rel": "noopener", "class": "ext"}


def classify_blockquote(text: str) -> str:
    t = text.strip()[:260].lower()
    if t.startswith("🚧") or "em construção" in t[:60]:
        return "callout callout-wip"
    if any(k in t[:160] for k in ("versão candidata", "correção visual candidata", "recortes relacionais candidatos", "candidato", "candidata")):
        return "callout callout-cand"
    if "histórico" in t[:200] or "histórica" in t[:200] or "registro histórico" in t:
        return "callout callout-hist"
    return "callout"


def render_markdown(src: str, chapter_n: int | None, toc: list):
    tokens = md.parse(src)
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            inline = tokens[i + 1]
            text = plain(md.renderInline(inline.content))
            sid = unique_slug(slugify(text))
            tok.attrSet("id", sid)
            level = int(tok.tag[1])
            if chapter_n is not None:
                SLUG_CHAPTER[sid] = chapter_n
            toc.append({"id": sid, "level": level, "text": text})
        if tok.type == "inline" and tok.children:
            for ch in tok.children:
                if ch.type == "link_open":
                    attrs = rewrite_href(ch.attrGet("href") or "")
                    for k, v in attrs.items():
                        ch.attrSet(k, v)
                elif ch.type == "image":
                    srcp = ch.attrGet("src") or ""
                    alt = ch.content
                    aid = None if re.match(r"^[a-z]+:", srcp) else asset(srcp)
                    if aid:
                        ch.attrSet("src", "")
                        ch.attrSet("data-asset", aid)
                        ch.attrSet("data-name", Path(srcp).name)
                        ch.attrSet("loading", "lazy")
                    else:
                        # imagem externa: vira link (leitura offline não depende dela)
                        ch.type = "html_inline"
                        ch.content = f'<a class="ext" href="{html.escape(srcp)}" target="_blank" rel="noopener">{html.escape(alt)} (imagem externa)</a>'
                        ch.children = None
    out = md.renderer.render(tokens, md.options, {})
    soup = BeautifulSoup(out, "lxml")
    body = soup.body or soup
    for bq in body.find_all("blockquote"):
        bq["class"] = classify_blockquote(bq.get_text())
    for tb in body.find_all("table"):
        wrap = soup.new_tag("div", attrs={"class": "table-wrap"})
        tb.wrap(wrap)
    for img in body.find_all("img"):
        if not img.get("data-asset"):
            continue
        img["alt"] = img.get("alt", "")
        in_table = img.find_parent("table") is not None
        btn = soup.new_tag("button", attrs={"type": "button", "class": "img-open" + (" thumb" if in_table else ""),
                                            "data-asset-link": img["data-asset"], "data-name": img.get("data-name", ""),
                                            "aria-label": "Ampliar: " + img["alt"]})
        img.wrap(btn)
        if not in_table:
            p = btn.parent
            fig = soup.new_tag("figure", attrs={"class": "fig"})
            if p.name == "p" and len([c for c in p.contents if str(c).strip()]) == 1:
                p.wrap(fig)
                p.unwrap()
            else:
                btn.wrap(fig)
            cap = soup.new_tag("figcaption")
            cap.string = img["alt"]
            fig.append(cap)
    for h in body.find_all(["h2", "h3", "h4"]):
        if h.get("id"):
            a = soup.new_tag("a", attrs={"class": "anchor", "href": "#" + h["id"], "aria-label": "Link direto para a seção"})
            a.string = "#"
            h.append(a)
    return "".join(str(c) for c in body.contents)


# ----------------------------------------------------------------------------- busca
def search_entries(chapter_n: int, chapter_title: str, html_frag: str):
    soup = BeautifulSoup(html_frag, "lxml")
    entries = []
    cur = None
    for el in soup.body.descendants if soup.body else []:
        if getattr(el, "name", None) in ("h2", "h3", "h4") and el.get("id"):
            title = el.get_text().rstrip("#").strip()
            cur = {"id": el["id"], "c": chapter_n, "ct": chapter_title, "t": title, "x": []}
            entries.append(cur)
        elif isinstance(el, str) and cur is not None:
            parent = el.parent
            if parent is not None and parent.name in ("h2", "h3", "h4", "script", "style"):
                continue
            s = el.strip()
            if s:
                cur["x"].append(s)
    for e in entries:
        e["x"] = re.sub(r"\s+", " ", " ".join(e["x"]))[:6000]
    return entries


# ----------------------------------------------------------------------------- tabelas markdown
def md_table(src: str, header_startswith: str):
    lines = src.split("\n")
    for i, l in enumerate(lines):
        if l.startswith(header_startswith):
            head = [c.strip() for c in l.strip().strip("|").split("|")]
            rows = []
            for r in lines[i + 2:]:
                if not r.startswith("|"):
                    break
                rows.append([c.strip() for c in r.strip().strip("|").split("|")])
            return head, rows
    raise KeyError(header_startswith)


def strip_md(s: str) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return s.replace("`", "").replace("**", "").strip()


# ----------------------------------------------------------------------------- dados: banco
def build_db():
    E = json.loads((REPO / "entrega/sql-eer/v1-1-candidata-mig01/estrutura_fisica_v1_1.json").read_text(encoding="utf-8"))
    tables: "OrderedDict[str, dict]" = OrderedDict()
    for c in sorted(E["columns"], key=lambda c: (c["table"], c["position"])):
        t = tables.setdefault(c["table"], {"name": c["table"], "cols": [], "fks": [], "checks": [], "idx": []})
        t["cols"].append({"n": c["name"], "t": c["type"], "null": c["nullable"]})
    fks = OrderedDict()
    for f in sorted(E["foreignKeys"], key=lambda f: (f["child"], f["name"], f["position"])):
        k = (f["child"], f["name"])
        g = fks.setdefault(k, {"name": f["name"], "child": f["child"], "parent": f["parent"], "cc": [], "pc": [],
                               "upd": f["updateRule"], "del": f["deleteRule"]})
        g["cc"].append(f["childColumn"])
        g["pc"].append(f["parentColumn"])
    idx = OrderedDict()
    for r in sorted(E["allIndexes"], key=lambda r: (r["tableName"], r["name"], r["position"])):
        k = (r["tableName"], r["name"])
        g = idx.setdefault(k, {"name": r["name"], "table": r["tableName"], "unique": r["unique"], "cols": []})
        g["cols"].append(r["columnName"])
    for g in idx.values():
        tables[g["table"]]["idx"].append({"n": g["name"], "u": g["unique"], "c": g["cols"]})
    for ch in E["checks"]:
        tables[ch["table"]]["checks"].append({"n": ch["name"], "c": ch["clause"]})
    # cardinalidade física
    edges = []
    for g in fks.values():
        child = tables[g["child"]]
        nullable = any(next(c for c in child["cols"] if c["n"] == cc)["null"] for cc in g["cc"])
        uniq = [i for i in child["idx"] if i["u"]]
        exact_unique = any(sorted(i["c"]) == sorted(g["cc"]) for i in uniq)
        partial = [i["n"] for i in uniq if set(g["cc"]) < set(i["c"])]
        edges.append({**g, "pm": "0..1" if nullable else "1", "cm": "0..1" if exact_unique else "0..*", "partial": partial})
    for t in tables.values():
        pk = next((i for i in t["idx"] if i["n"] == "PRIMARY"), None)
        t["pk"] = pk["c"] if pk else []
        fkcols = {c for e in edges if e["child"] == t["name"] for c in e["cc"]}
        for c in t["cols"]:
            c["pk"] = c["n"] in t["pk"]
            c["fk"] = c["n"] in fkcols
            c["uq"] = any(c["n"] in i["c"] and i["u"] and i["n"] != "PRIMARY" for i in t["idx"])
    counts = {"tabelas": len(tables), "colunas": sum(len(t["cols"]) for t in tables.values()), "fks": len(edges),
              "checks": len(E["checks"]), "indices": len(idx)}
    assert counts == {"tabelas": 34, "colunas": 310, "fks": 81, "checks": 56, "indices": 156}, counts
    # domínios: vistas temáticas do Workbench (projeto.md 16.2)
    proj = (PKG / "projeto.md").read_text(encoding="utf-8")
    views = []
    for m in re.finditer(r"^\*\*([^*]+)\*\* \((\d+) tabelas / \d+ conexões\): (`.+)$", proj, re.M):
        views.append((m.group(1), re.findall(r"`([a-z_]+)`", m.group(3))))
    nucleo = {"usuario", "pessoa_idosa", "rede_cuidado", "membro_rede"}
    for t in tables.values():
        t["views"] = [v for v, ts in views if t["name"] in ts]
        t["dom"] = "Núcleo compartilhado" if t["name"] in nucleo else (t["views"][0] if t["views"] else "Outros")
    # regras com garantia estrutural parcial (MATRIZ §6, ANALÍTICA)
    mat = (PKG / "MATRIZ_RASTREABILIDADE_TECNICA.md").read_text(encoding="utf-8")
    head, rows = md_table(mat, "| Regra | Tabelas |")
    rules = []
    for r in rows:
        rules.append({"id": r[0], "tables": re.findall(r"`([a-z_]+)`", r[1]), "cons": strip_md(r[2]), "nat": strip_md(r[3])})
    # DDL por tabela (CREATE TABLE e ALTER TABLE do SQL V1.1 candidato), destacado na geração
    sql = (REPO / "entrega/sql-eer/v1-1-candidata-mig01/01_schema_completo_v1_1_candidata.sql").read_text(encoding="utf-8")
    lexer = get_lexer_by_name("mysql")
    for m in re.finditer(r"^CREATE TABLE (?:IF NOT EXISTS )?(\w+) \(.*?^\)[^;]*;", sql, re.M | re.S):
        if m.group(1) in tables:
            tables[m.group(1)]["sql"] = highlight(m.group(0), lexer, FORMATTER)
    for m in re.finditer(r"^ALTER TABLE (\w+)\n.*?;\s*$", sql, re.M | re.S):
        if m.group(1) in tables:
            tables[m.group(1)]["sql_alter"] = highlight(m.group(0), lexer, FORMATTER)
    missing = [n for n, t in tables.items() if "sql" not in t]
    assert not missing, missing
    mig01 = {"encerramento_motivo", "encerramento_origem", "encerrada_por_membro_id", "encerrada_por_usuario_id", "encerrada_em",
             "fk_troca_encerrada_membro", "fk_troca_encerrada_usuario", "ix_troca_encerrada_membro", "ix_troca_encerrada_usuario"}
    return {"tables": list(tables.values()), "edges": edges, "counts": counts, "views": [v for v, _ in views],
            "rules": rules, "mig01": sorted(mig01), "versao": E.get("versao"), "mysql": E.get("mysql")}


# ----------------------------------------------------------------------------- dados: rastreabilidade
def build_trace():
    R = yaml.safe_load((REPO / "docs/01_REQUIREMENTS/REQUIREMENTS_INDEX.yaml").read_text(encoding="utf-8"))
    U = yaml.safe_load((REPO / "docs/01_REQUIREMENTS/USER_STORIES_INDEX.yaml").read_text(encoding="utf-8"))
    C = yaml.safe_load((REPO / "docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA_DRAFT.yaml").read_text(encoding="utf-8"))
    A = yaml.safe_load((REPO / "docs/01_REQUIREMENTS/ACCEPTANCE_CRITERIA.yaml").read_text(encoding="utf-8"))
    reqs = {}
    for k, v in R["functional_requirements"].items():
        reqs[k] = {"id": k, "tipo": "RF", "titulo": v.get("title", ""), "desc": v.get("description", "")}
    for k, v in R["non_functional_requirements"].items():
        reqs[k] = {"id": k, "tipo": "RNF", "titulo": v.get("title", ""), "desc": v.get("description", "")}
    stories = {k: {"id": k, "titulo": v.get("title", ""), "enunciado": v.get("statement", ""), "origem": v.get("origin_requirement", ""),
                   "telas": v.get("screens", [])} for k, v in U["stories"].items()}
    crit = {k: v["criteria"] for k, v in C["stories"].items()}
    comp = {cid: {"id": cid, "us": c["story"], "regra": c["rule"], "texto": c["text"]} for cid, c in A["complementary_criteria"]["criteria"].items()}
    mat = (PKG / "MATRIZ_RASTREABILIDADE_TECNICA.md").read_text(encoding="utf-8")
    _, rows = md_table(mat, "| US | Origem | Telas |")
    proj = (PKG / "projeto.md").read_text(encoding="utf-8")
    _, ucrows = md_table(proj, "| Caso | Diagrama | RF/RNF | US |")
    uc_diag = {}
    uc_names = {}
    for r in ucrows:
        m = re.match(r"(U-\d+)\s*(.*)", strip_md(r[0]))
        if m:
            uc_diag[m.group(1)] = strip_md(r[1])
            uc_names[m.group(1)] = m.group(2)
    dom_of = {"UC-01": "A", "UC-02": "B", "UC-03": "C"}
    linhas = []
    for r in rows:
        us = strip_md(r[0])
        casos_txt = strip_md(r[3])
        ucs = re.findall(r"U-\d+", casos_txt)
        nota = "Nota" in casos_txt or "nota" in casos_txt
        diags = sorted({uc_diag.get(u, "") for u in ucs if uc_diag.get(u)})
        doms = sorted({dom_of[d] for d in diags if d in dom_of})
        if not doms and nota:
            m = re.search(r"UC-0(\d)", casos_txt)
            if m:
                doms = [dom_of.get("UC-0" + m.group(1), "")]
        linhas.append({
            "us": us, "origem": strip_md(r[1]), "telas": strip_md(r[2]), "casos": casos_txt, "ucs": ucs,
            "ucnomes": {u: uc_names.get(u, "") for u in ucs},
            "nota": nota, "classes": strip_md(r[4]), "tabelas": re.findall(r"`([a-z_]+)`", r[5]) or [strip_md(r[5])],
            "dom": doms, "criterios": crit.get(us, []),
            "complementares": [c for c in comp.values() if c["us"] == us],
        })
    counts = {"rf": sum(1 for r in reqs.values() if r["tipo"] == "RF"), "rnf": sum(1 for r in reqs.values() if r["tipo"] == "RNF"),
              "us": len(stories), "criterios": sum(len(v) for v in crit.values()), "complementares": len(comp)}
    assert counts == {"rf": 30, "rnf": 3, "us": 36, "criterios": 125, "complementares": 3}, counts
    assert len(linhas) == 36
    return {"reqs": reqs, "stories": stories, "linhas": linhas, "counts": counts}


# ----------------------------------------------------------------------------- dados: protótipo
JORNADAS = [
    ("J1", "Entrada e navegação principal", "8103:18210", "4P.1 · Entrada — T01 Login"),
    ("J2", "Troca — solicitante", "8098:3328", "4P · Troca — solicitante"),
    ("J3", "Troca — destinatária (N01, invalidação e 409)", "8098:3909", "4P · Troca — destinatária"),
    ("J4", "Medicamentos, posologia, administração e correção versionada", "8098:5329", "4P.1 · Medicamentos e administração"),
    ("J5", "Diário e correção", "8098:4621", "4P · Diário"),
    ("J6", "Tarefas e compromissos", "8098:5544", "4P · Tarefas"),
    ("J7", "Consultas e recomendações", "8098:6153", "4P · Consultas e recomendações"),
    ("J8", "Auditoria", "8098:6381", "4P · Auditoria"),
    ("J9", "Pessoa Idosa — somente leitura (RF30/US-036)", "8113:27936", "4P.2 · Pessoa Idosa — somente leitura"),
]
TELAS = {"T01": "Login", "T02": "Cadastro de Conta", "T03": "Home / Visão Geral do Cuidado", "T04": "Calendário de Cuidados",
         "T05": "Detalhamento do Dia", "T06": "Diário de Cuidados", "T07": "Histórico de Cuidados", "T08": "Medicamentos", "T09": "Tarefas",
         "T10": "Consultas e Recomendações", "T11": "Compromissos", "T12": "Perfil da Pessoa Idosa", "T13": "Rede de Cuidado",
         "T14": "Contatos Importantes", "T15": "Informações de Emergência", "T16": "Preferências de Notificações", "T17": "Auditoria"}


def build_proto():
    proj = (PKG / "projeto.md").read_text(encoding="utf-8")
    _, rows = md_table(proj, "| Tela | US (índice, APROVADO) |")
    tela_us = {strip_md(r[0]): {"us": strip_md(r[1]), "casos": strip_md(r[3]), "notif": strip_md(r[4])} for r in rows}
    if PUBLIC_EDITION:
        return {
            "publico": True,
            "base": [{"cod": cod, "titulo": titulo, **tela_us.get(cod, {})} for cod, titulo in TELAS.items()],
            "jornadas": [{"id": jid, "nome": name, "node": node} for jid, name, node, _ in JORNADAS],
        }
    d = PKG / "img/prototipo/candidato-4p4"
    base, estados = [], defaultdict(list)
    for f in sorted(d.glob("*.png")):
        stem = f.stem
        name, node = stem.rsplit("_", 1)
        node = node.replace("-", ":")
        item = {"a": asset(str(f.relative_to(PKG)), prefer_svg=False), "arquivo": f.name, "node": node,
                "figma": FIGMA.format(key="", node=node.replace(":", "-"))}
        if re.match(r"^T\d\d$", name):
            item.update({"cod": name, "titulo": f"{name} — {TELAS[name]}", **tela_us.get(name, {})})
            base.append(item)
        else:
            j = name.split("-")[0]
            rest = name.split("-", 2)[2] if name.count("-") >= 2 else name
            telas = re.findall(r"T\d\d", name)
            item.update({"cod": name.split("-")[0] + "-" + name.split("-")[1], "titulo": rest.replace("-", " "),
                         "telas": telas, "rel": [tela_us.get(t, {}) for t in telas]})
            estados[j].append(item)
    assert len(base) == 17 and sum(len(v) for v in estados.values()) == 32
    jornadas = []
    for jid, nome, node, ponto in JORNADAS:
        jornadas.append({"id": jid, "nome": nome, "ponto": ponto, "node": node,
                         "figma": FIGMA.format(key="", node=node.replace(":", "-")) + "&starting-point-node-id=" + node.replace(":", "%3A"),
                         "estados": estados.get(jid, [])})
    return {"base": base, "jornadas": jornadas}


# ----------------------------------------------------------------------------- dados: métricas
def build_metrics():
    M = json.loads((REPO / "acervo/08-metricas/METRICAS_CONSOLIDADAS_SEMESTRE.json").read_text(encoding="utf-8"))
    keep = {}
    keep["coleta"] = M["coleta"]
    keep["milestones"] = M["milestones"]
    keep["definicoes"] = M["definicoes"]
    keep["por_ms"] = {}
    for k, v in list(M["por_milestone"].items()) + [("Semestre", M["semestre"])]:
        keep["por_ms"][k] = {"issues": v["issues_cadastradas"], "closed": v["com_label_closed"], "nativas": v["fechadas_nativamente"],
                             "oficial": v["oficial"], "lead": v["quadro_label"]["lead_time"], "cycle": v["quadro_label"]["cycle_time"],
                             "wip": v["wip_janela"], "sem_doing": v["sem_evento_doing_antes_do_closed"]}
    keep["wip"] = {k: M["wip"][k] for k in ("atual", "maximo_semestre", "momentos_de_maximo", "serie_diaria_fim_do_dia", "maximo_diario")}
    c2 = M["correcoes_m3_final_02"]
    keep["semanal"] = {"conclusoes": c2["serie_semanal_conclusoes_quadro"], "wip_max": c2["serie_semanal_wip_max"], "obs": c2["observacao_series"],
                       "limite": c2["wip_limite"]}
    keep["fechamento"] = c2["fechamento_nativo"]
    keep["convencao"] = c2["convencao_reabertura"]
    keep["cycle_den"] = M["correcoes_m3_final_03"]["cycle_time_denominador"]
    keep["comparacao"] = M["comparacao_apresentado"]
    return keep


# ----------------------------------------------------------------------------- CL-G interativo (reconstrução)
def build_clg_svg():
    D = json.loads((SRC / "data/clg_c_extraido.json").read_text(encoding="utf-8"))
    raw = D["multiplicidades_brutas"]
    # conferência semântica: multiplicidades iguais às do frame candidato
    m_ok = {"R01": ("UML R01 lado A", "UML R01 lado B"), "R02": ("UML R02 lado A", "UML R02 lado B"), "R03": ("UML R03 lado A", "UML R03 lado B"),
            "R04": ("UML R04 lado A", "UML R04 lado B"), "R05": ("UML R05 lado A", "UML R05 lado B"), "R06": ("UML R06 lado A", "UML R06 lado B"),
            "R07": ("UML R07 lado A", "UML R07 lado B"), "R08": ("UML R08 lado A", "UML R08 lado B"), "R09": ("UML R09 lado A", "UML R09 lado B"),
            "R10": ("UML R10 lado A", "UML R10 lado B"), "R11": ("UML R11 lado A", "UML R11 lado B"), "R12": ("UML R12 lado A", "UML R12 lado B"),
            "R13": ("UML R13 lado A", "UML R13 lado B"),
            "CL01-R04": ("CLG-EXT-CL01-R04 Usuario multiplicidade", "CLG-EXT-CL01-R04 Membro multiplicidade"),
            "CL02-R03a": ("CLG-EXT-CL02-R03a Membro multiplicidade", "CLG-EXT-CL02-R03a Troca multiplicidade"),
            "CL02-R03b": ("CLG-EXT-CL02-R03b Membro multiplicidade", "CLG-EXT-CL02-R03b Troca multiplicidade"),
            "CL02-R03c": ("CLG-EXT-CL02-R03c Membro multiplicidade", "CLG-EXT-CL02-R03c Troca multiplicidade"),
            "CL02-R06": ("CLG-EXT-CL02-R06 Membro multiplicidade", "CLG-EXT-CL02-R06 Conclusao multiplicidade")}
    assert len(D["classes"]) == 16 and len(D["associacoes"]) == 18
    for a in D["associacoes"]:
        ka, kb = m_ok[a["id"]]
        assert (a["ma"], a["mb"]) == (raw[ka], raw[kb]), a["id"]
    W, H, GX, GY, X0, Y0 = 560, 210, 230, 300, 120, 200
    pos = {}
    for c in D["classes"]:
        x = X0 + c["coluna"] * (W + GX)
        y = Y0 + c["linha"] * (H + GY)
        pos[c["nome"]] = (x, y)
    # roteamento: horizontais entre vizinhos; demais por canais nas faixas entre linhas
    routes = {}
    def box(n):
        x, y = pos[n]
        return x, y, x + W, y + H
    lane = {0: [], 1: [], 2: []}

    def mk(aid, pts, la, lb, ma, mb, label=None, lp=None):
        routes[aid] = {"pts": pts, "la": la, "lb": lb, "label": label, "lp": lp}

    # vizinhas na mesma linha (lado a lado)
    for a in D["associacoes"]:
        A, B = a["a"], a["b"]
        ra, rb = box(A), box(B)
        if pos[A][1] == pos[B][1] and abs(pos[A][0] - pos[B][0]) == W + GX:
            y = ra[1] + H / 2
            left, right = (ra, rb) if ra[0] < rb[0] else (rb, ra)
            pts = [(left[2], y), (right[0], y)]
            la = (ra[2] + 10, y - 12, "start") if ra[0] < rb[0] else (ra[0] - 10, y - 12, "end")
            lb = (rb[0] - 10, y - 12, "end") if ra[0] < rb[0] else (rb[2] + 10, y - 12, "start")
            mk(a["id"], pts, la, lb, a["ma"], a["mb"])
    # roteamento manual das demais (mesma topologia do frame candidato)
    mx, my = pos["MembroRede"]
    def bottom(n, f):  # ponto na borda inferior
        x, y = pos[n]
        return (x + W * f, y + H)
    def top(n, f):
        x, y = pos[n]
        return (x + W * f, y)
    g01 = Y0 + H  # topo da faixa 0-1
    g12 = Y0 + 2 * H + GY
    g23 = Y0 + 3 * H + 2 * GY
    # R03 é vizinha (RedeCuidado-MembroRede) -> já roteada
    # R04 MembroRede -> AtribuicaoPapelFamiliar (linha 1, coluna 0)
    p0 = bottom("MembroRede", 0.12); p1 = top("AtribuicaoPapelFamiliar", 0.5)
    ly = g01 + 60
    mk("R04", [p0, (p0[0], ly), (p1[0], ly), p1], (p0[0] + 8, p0[1] + 24, "start"), (p1[0] + 8, p1[1] - 10, "start"), None, None)
    # R05 MembroRede -> Plantao
    p0 = bottom("MembroRede", 0.24); p1 = top("Plantao", 0.5)
    ly = g01 + 110
    mk("R05", [p0, (p0[0], ly), (p1[0], ly), p1], (p0[0] + 8, p0[1] + 24, "start"), (p1[0] + 8, p1[1] - 10, "start"), None, None)
    # CL02-R03a/b/c MembroRede -> SolicitacaoTrocaPlantao
    for k, (fa, fb, dy) in {"CL02-R03a": (0.36, 0.62, 160), "CL02-R03b": (0.48, 0.76, 200), "CL02-R03c": (0.60, 0.90, 240)}.items():
        p0 = bottom("MembroRede", fa); p1 = top("SolicitacaoTrocaPlantao", fb)
        ly = g01 + dy
        mk(k, [p0, (p0[0], ly), (p1[0], ly), p1], (p0[0] + 8, p0[1] + 24, "start"), (p1[0] + 8, p1[1] - 10, "start"), None, None,
           label=None, lp=((p0[0] + p1[0]) / 2, ly - 8))
    # R06 MembroRede -> Tarefa (mesma coluna, vertical)
    p0 = bottom("MembroRede", 0.86); p1 = top("Tarefa", 0.86)
    mk("R06", [p0, p1], (p0[0] + 8, p0[1] + 24, "start"), (p1[0] + 8, p1[1] - 10, "start"), None, None)
    # CL01-R04 Usuario -> MembroRede (por cima da linha 0)
    p0 = top("Usuario", 0.5); p1 = top("MembroRede", 0.5)
    ly = Y0 - 70
    mk("CL01-R04", [p0, (p0[0], ly), (p1[0], ly), p1], (p0[0] + 8, p0[1] - 10, "start"), (p1[0] + 8, p1[1] - 10, "start"), None, None,
       lp=((p0[0] + p1[0]) / 2, ly - 10))
    # CL02-R06 MembroRede -> ConclusaoTarefa (contorna pela direita e pela faixa 1-2)
    xr = pos["MembroRede"][0] + W + 70
    p0 = (pos["MembroRede"][0] + W, pos["MembroRede"][1] + H * 0.5)
    p1 = top("ConclusaoTarefa", 0.30)
    ly = g12 + 70
    mk("CL02-R06", [p0, (xr, p0[1]), (xr, ly), (p1[0], ly), p1], (p0[0] + 10, p0[1] - 12, "start"), (p1[0] + 8, p1[1] - 10, "start"), None, None,
       lp=((p1[0] + xr) / 2, ly - 10))
    # R08 Tarefa -> ConclusaoTarefa
    p0 = bottom("Tarefa", 0.5); p1 = top("ConclusaoTarefa", 0.70)
    ly = g12 + 140
    mk("R08", [p0, (p0[0], ly), (p1[0], ly), p1], (p0[0] + 8, p0[1] + 24, "start"), (p1[0] + 8, p1[1] - 10, "start"), None, None)
    # R11 HorarioRegime -> OcorrenciaProgramada
    p0 = bottom("HorarioRegime", 0.5); p1 = top("OcorrenciaProgramada", 0.5)
    ly = g23 + 100
    mk("R11", [p0, (p0[0], ly), (p1[0], ly), p1], (p0[0] + 8, p0[1] + 24, "start"), (p1[0] + 8, p1[1] - 10, "start"), None, None)
    assert set(routes) == {a["id"] for a in D["associacoes"]}, set(a["id"] for a in D["associacoes"]) - set(routes)
    # conferência geométrica: nenhum segmento atravessa uma classe que não é extremo
    for a in D["associacoes"]:
        pts = routes[a["id"]]["pts"]
        for n, (x, y) in pos.items():
            if n in (a["a"], a["b"]):
                continue
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                if x1 == x2 and x - 1 < x1 < x + W + 1 and max(min(y1, y2), y) < min(max(y1, y2), y + H):
                    raise AssertionError(f"{a['id']} atravessa {n}")
                if y1 == y2 and y - 1 < y1 < y + H + 1 and max(min(x1, x2), x) < min(max(x1, x2), x + W):
                    raise AssertionError(f"{a['id']} atravessa {n}")
    VW = X0 * 2 + 4 * W + 3 * GX
    VH = Y0 + 4 * H + 3 * GY + 160
    e = html.escape
    out = [f'<svg class="clg" viewBox="0 0 {VW} {VH}" width="{VW}" height="{VH}" role="img" aria-label="CL-G interativo: 16 classes e 18 associações" xmlns="http://www.w3.org/2000/svg">',
           '<defs><style>.clg text{font-family:Geist,system-ui,sans-serif}</style></defs>',
           f'<rect width="{VW}" height="{VH}" class="clg-bg"/>']
    for gi, g in enumerate(D["grupos"]):
        y = Y0 - 34 if gi == 0 else Y0 + gi * (H + GY) - GY + 34
        out.append(f'<text class="clg-group" x="{X0}" y="{y}">{e(g)}</text>')
    amap = {a["id"]: a for a in D["associacoes"]}
    for a in D["associacoes"]:
        r = routes[a["id"]]
        d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in r["pts"])
        out.append(f'<g class="clg-assoc" data-id="{a["id"]}" data-a="{e(a["a"])}" data-b="{e(a["b"])}">')
        out.append(f'<path class="clg-hit" d="{d}"/><path class="clg-line" d="{d}"/>')
        for (lx, ly, anc), mult, end in ((r["la"], a["ma"], "a"), (r["lb"], a["mb"], "b")):
            out.append(f'<text class="clg-mult" x="{lx:.0f}" y="{ly:.0f}" text-anchor="{anc}" data-end="{end}">{e(mult)}</text>')
        if a["rotulo"] and r["lp"]:
            out.append(f'<text class="clg-role" x="{r["lp"][0]:.0f}" y="{r["lp"][1]:.0f}" text-anchor="middle">{e(a["rotulo"])} · {a["id"]}</text>')
        out.append('</g>')
    for c in D["classes"]:
        x, y = pos[c["nome"]]
        out.append(f'<g class="clg-class" tabindex="0" role="button" data-name="{e(c["nome"])}" aria-label="Classe {e(c["nome"])}">')
        out.append(f'<rect class="clg-box" x="{x}" y="{y}" width="{W}" height="{H}" rx="10"/>')
        out.append(f'<rect class="clg-head" x="{x}" y="{y}" width="{W}" height="54" rx="10"/><rect class="clg-head" x="{x}" y="{y+30}" width="{W}" height="24"/>')
        out.append(f'<text class="clg-name" x="{x + W/2}" y="{y + 35}" text-anchor="middle">{e(c["nome"])}</text>')
        yy = y + 84
        for txt, cand in c["atributos"]:
            out.append(f'<text class="clg-attr{" cand" if cand else ""}" x="{x + 18}" y="{yy}">{e(txt)}</text>')
            yy += 26
        sep = y + H - 52
        out.append(f'<line class="clg-sep" x1="{x + 12}" x2="{x + W - 12}" y1="{sep}" y2="{sep}"/>')
        oy = sep + 32
        ops = c["operacoes"]
        if len(ops) == 2:
            line = ops[0][0] + " · " + ops[1][0].lstrip("+ ").strip()
            out.append(f'<text class="clg-op" x="{x + 18}" y="{oy}"><tspan>{e(ops[0][0])}</tspan><tspan class="cand"> / {e(ops[1][0].lstrip("+ "))}</tspan></text>')
        else:
            t, cand = ops[0][0], ops[0][1]
            cls = "clg-op note" if len(ops[0]) > 2 else "clg-op"
            out.append(f'<text class="{cls}{" cand" if cand else ""}" x="{x + 18}" y="{oy}">{e(t)}</text>')
        out.append('</g>')
    out.append('</svg>')
    return "".join(out), D


# ----------------------------------------------------------------------------- catálogo
def build_catalog(spec_slugs):
    items = []
    for e in CATALOGO:
        it = dict(e)
        it["a"] = asset(e["arquivo"]) if e["arquivo"] else None
        if e["arquivo"]:
            it["github"] = gh_url(e["arquivo"])
            png = Path(e["arquivo"]).with_suffix(".png")
            it["png"] = gh_url(str(png)) if (PKG / png).exists() and str(png) != e["arquivo"] else None
            pdf = Path(e["arquivo"]).with_suffix(".pdf")
            it["pdf"] = gh_url(str(pdf)) if (PKG / pdf).exists() else None
        hist = []
        for label, ref in e["historico"]:
            if ref.startswith("http"):
                hist.append({"label": label, "url": ref})
            else:
                aid = asset(ref)
                hist.append({"label": label, "a": aid, "url": gh_url(ref), "name": Path(ref).name})
        it["historico"] = hist
        if e.get("figma") and not PUBLIC_EDITION:
            it["figma_url"] = FIGMA.format(key=e["figma"][0], node=e["figma"][1].replace(":", "-"))
        sp = e.get("spec")
        it["spec_id"] = spec_slugs.get(sp)
        it.pop("figma", None)
        items.append(it)
    ids = [i["id"] for i in items]
    assert len(ids) == len(set(ids)), "IDs duplicados no catálogo"
    return items


# ----------------------------------------------------------------------------- montagem
def main():
    text = (PKG / "projeto.md").read_text(encoding="utf-8")
    front, chapters = split_chapters(text)
    assert len(chapters) == 25 and [c["n"] for c in chapters] == list(range(1, 26)), [c["n"] for c in chapters]
    # identificação (antes do capítulo 1), sem o sumário (o portal tem navegação própria)
    front_wo_toc = re.split(r"^## Sumário", front, flags=re.M)[0]
    front_toc: list = []
    front_html = render_markdown(front_wo_toc, None, front_toc)
    assert_safe_html(front_html, "identificação")
    search = []
    for ch in chapters:
        toc: list = []
        ch["html"] = render_markdown(ch["md"], ch["n"], toc)
        assert_safe_html(ch["html"], f"capítulo {ch['n']}")
        ch["toc"] = [t for t in toc if t["level"] in (3, 4)]
        ch["id"] = toc[0]["id"]
        search += search_entries(ch["n"], ch["title"], ch["html"])
    # títulos de subseção -> slug (para a central de diagramas)
    spec_slugs = {}
    for ch in chapters:
        for t in ch["toc"]:
            m = re.match(r"^(\d+\.\d+(?:\.\d+)?) ", t["text"])
            if m and m.group(1) not in spec_slugs:
                spec_slugs[m.group(1)] = t["id"]
    catalog = build_catalog(spec_slugs)
    clg_svg, clg_data = build_clg_svg()
    db = build_db()
    trace = build_trace()
    proto = build_proto()
    metrics = build_metrics()
    # identificação do projeto
    team = re.search(r"\*\*Equipe:\*\* ([^\n(]+)", front).group(1).strip()
    for it in catalog:
        search.append({"id": "/diagramas/" + it["id"], "c": 0, "ct": "Central de diagramas", "t": f'{it["id"]} — {it["titulo"]}',
                       "x": " ".join([it["tipo"], it["objetivo"], it["explicacao"], it.get("requisitos", ""), it.get("regras", "")])})
    for t in db["tables"]:
        search.append({"id": "/banco/" + t["name"], "c": 0, "ct": "Banco interativo", "t": "Tabela " + t["name"],
                       "x": " ".join(c["n"] for c in t["cols"]) + " " + " ".join(c["n"] for c in t["checks"])})
    for l in trace["linhas"]:
        st = trace["stories"].get(l["us"], {})
        search.append({"id": "/rastreabilidade/" + l["us"], "c": 0, "ct": "Rastreabilidade", "t": f'{l["us"]} — {st.get("titulo", "")}',
                       "x": " ".join([l["origem"], l["telas"], l["casos"], st.get("enunciado", "")] + l["criterios"])})
    for s in search:
        s["n"] = norm(s["t"] + " " + s["x"])
    payload = {
        "meta": {"gerado": datetime.now().astimezone().isoformat(timespec="seconds"), "branch": BRANCH,
                 "commit": (REPO / ".git/HEAD").exists() and _git_head(), "equipe": team},
        "chapters": [{"n": c["n"], "title": c["title"], "id": c["id"], "toc": c["toc"]} for c in chapters],
        "slugs": SLUG_CHAPTER,
        "catalog": catalog, "categorias": CATEGORIAS, "dominios": DOMINIOS,
        "clg": clg_data, "db": db, "trace": trace, "proto": proto, "metrics": metrics,
    }
    chapters_html = "".join(
        f'<article class="chapter" id="cap-{c["n"]}" data-chapter="{c["n"]}" hidden>{c["html"]}'
        f'<nav class="pager" aria-label="Capítulos vizinhos"></nav></article>' for c in chapters)
    tpl = (SRC / "template.html").read_text(encoding="utf-8")
    css = (SRC / "portal.css").read_text(encoding="utf-8") + "\n" + HtmlFormatter(classprefix="hl-").get_style_defs(".hl") + "\n" + DARK_HL
    fonts = {n: base64.b64encode((SRC / "fonts" / f).read_bytes()).decode() for n, f in
             [("sans", "Geist-Variable.woff2"), ("mono", "GeistMono-Variable.woff2")]}
    css = css.replace("__FONT_SANS__", fonts["sans"]).replace("__FONT_MONO__", fonts["mono"])
    js = (SRC / "portal.js").read_text(encoding="utf-8")

    def j(o):
        return json_embed(o)
    out = (tpl.replace("/*__CSS__*/", css)
              .replace("<!--__FRONT__-->", front_html)
              .replace("<!--__CHAPTERS__-->", chapters_html)
              .replace("<!--__CLG__-->", clg_svg)
              .replace("__DATA__", j(payload))
              .replace("__SEARCH__", j(search))
              .replace("__ASSETS__", j(ASSETS))
              .replace("/*__JS__*/", js))
    assert "https://fonts.googleapis" not in out
    DIST.mkdir(parents=True, exist_ok=True)
    dst = DIST / "rede-de-apoio-portal.html"
    dst.write_text(out, encoding="utf-8", newline="\n")
    build_web(tpl, css, js, front_html, chapters_html, clg_svg, j(payload), j(search))
    n_svg = sum(1 for a in ASSETS.values() if a["z"])
    print(f"{dst} · {dst.stat().st_size/1e6:.1f} MB · capítulos {len(chapters)} · artefatos {len(catalog)} · "
          f"ativos {len(ASSETS)} ({n_svg} SVG) · busca {len(search)} entradas · banco {db['counts']} · rastreabilidade {trace['counts']}")


# Versão web: o JavaScript é servido como arquivo próprio (script-src 'self', sem 'unsafe-inline');
# os blocos <script type="application/json"> são dados e não são executados. Estilos continuam inline
# (atributos style e <style> gerados no build), fontes em data: e downloads por blob:.
# Nada é carregado de outra origem; links para GitHub e Figma são navegação.
CSP = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; object-src 'none'; "
       "base-uri 'none'; form-action 'none'; frame-ancestors 'none'")

VERCEL_JSON = {
    "cleanUrls": True,
    "headers": [
        {"source": "/assets/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
        {"source": "/(.*)", "headers": [
            {"key": "X-Content-Type-Options", "value": "nosniff"},
            {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
            {"key": "X-Frame-Options", "value": "DENY"},
            {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(), payment=(), usb=()"},
            {"key": "Content-Security-Policy", "value": CSP},
        ]},
    ],
}


def build_web(tpl, css, js, front_html, chapters_html, clg_svg, data_json, search_json):
    """Versão para hospedagem: mesmo conteúdo, com diagramas e imagens em arquivos separados.

    Os nomes dos arquivos levam o hash do conteúdo, o que permite cache imutável."""
    import shutil
    if WEB.exists():
        if WEB.resolve() != PORTAL.resolve() / "web":
            raise ValueError(f"Diretório gerado fora da pasta do portal: {WEB}")
        shutil.rmtree(WEB)
    (WEB / "assets").mkdir(parents=True)
    web_assets = {}
    for aid, meta in ASSETS.items():
        src = ASSET_SRC[aid]
        raw = src.read_bytes()
        name = hashlib.sha256(raw).hexdigest() + src.suffix.lower()   # SHA-256 integral
        (WEB / "assets" / name).write_bytes(raw)
        m = {k: v for k, v in meta.items() if k not in ("d", "z")}
        m["z"] = 0
        m["u"] = "assets/" + name
        web_assets[aid] = m
    js_name = "app." + hashlib.sha256(js.encode()).hexdigest() + ".js"
    (WEB / "assets" / js_name).write_text(js, encoding="utf-8", newline="\n")
    assert tpl.count("<script>/*__JS__*/</script>") == 1
    out = (tpl.replace("/*__CSS__*/", css)
              .replace("<!--__FRONT__-->", front_html)
              .replace("<!--__CHAPTERS__-->", chapters_html)
              .replace("<!--__CLG__-->", clg_svg)
              .replace("__DATA__", data_json)
              .replace("__SEARCH__", search_json)
              .replace("__ASSETS__", json_embed(web_assets))
              .replace("<script>/*__JS__*/</script>", f'<script src="assets/{js_name}"></script>'))
    # nenhum script executável inline na versão web (só blocos de dados JSON)
    for m in re.finditer(r"<script(?![^>]*\bsrc=)([^>]*)>", out):
        assert 'type="application/json"' in m.group(1), "script inline executável na versão web"
    (WEB / "index.html").write_text(out, encoding="utf-8", newline="\n")
    (WEB / "vercel.json").write_text(json.dumps(VERCEL_JSON, indent=2) + "\n")
    total = sum(f.stat().st_size for f in WEB.rglob("*") if f.is_file())
    print(f"{WEB} · index.html {(WEB / 'index.html').stat().st_size/1e6:.1f} MB · {len(web_assets)} arquivos em assets/ · total {total/1e6:.1f} MB")


def _git_head() -> str:
    head = (REPO / ".git/HEAD").read_text(encoding="utf-8").strip()
    if head.startswith("ref: "):
        ref = REPO / ".git" / head[5:]
        if ref.exists():
            return ref.read_text(encoding="utf-8").strip()[:12]
        packed = (REPO / ".git/packed-refs")
        if packed.exists():
            for l in packed.read_text(encoding="utf-8").splitlines():
                if l.endswith(head[5:]):
                    return l.split()[0][:12]
    return head[:12]


def json_embed(o) -> str:
    """JSON seguro dentro de <script type="application/json">: '<', '>', '&', U+2028 e U+2029 escapados."""
    s = json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    return (s.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
             .replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


DARK_HL = """
[data-theme="dark"] .hl .hl-k,[data-theme="dark"] .hl .hl-kd,[data-theme="dark"] .hl .hl-kn,[data-theme="dark"] .hl .hl-kr{color:#7cc4ff}
[data-theme="dark"] .hl .hl-s,[data-theme="dark"] .hl .hl-s1,[data-theme="dark"] .hl .hl-s2{color:#f2b36b}
[data-theme="dark"] .hl .hl-c1,[data-theme="dark"] .hl .hl-c,[data-theme="dark"] .hl .hl-cm{color:#8b98a5}
[data-theme="dark"] .hl .hl-mi,[data-theme="dark"] .hl .hl-m{color:#b4e08a}
[data-theme="dark"] .hl .hl-nb,[data-theme="dark"] .hl .hl-nf,[data-theme="dark"] .hl .hl-n{color:#e6edf3}
[data-theme="dark"] .hl .hl-o,[data-theme="dark"] .hl .hl-p{color:#c9d1d9}
"""

if __name__ == "__main__":
    main()
