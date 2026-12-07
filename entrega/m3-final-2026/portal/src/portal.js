/* Portal da documentação acadêmica — Rede de Apoio.
   Sem dependências externas. Funciona aberto direto do disco (file://). */
(function () {
  "use strict";
  const DATA = JSON.parse(document.getElementById("data").textContent);
  const SEARCH = JSON.parse(document.getElementById("search-index").textContent);
  const ASSETS = JSON.parse(document.getElementById("assets").textContent);
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const norm = (s) => String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  const h = (tag, attrs = {}, html = "") => { const el = document.createElement(tag); for (const k in attrs) { if (attrs[k] != null) el.setAttribute(k, attrs[k]); } el.innerHTML = html; return el; };
  const ICON = {
    minus: '<svg viewBox="0 0 24 24"><path d="M5 12h14"/></svg>', plus: '<svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>',
    fit: '<svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>', one: '<svg viewBox="0 0 24 24"><path d="M9 7l3-2v14"/></svg>',
    reset: '<svg viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"/></svg>', full: '<svg viewBox="0 0 24 24"><path d="M8 3H3v5M16 3h5v5M8 21H3v-5M16 21h5v-5"/></svg>',
    dl: '<svg viewBox="0 0 24 24"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>', doc: '<svg viewBox="0 0 24 24"><path d="M7 3h7l5 5v13H7zM14 3v5h5M10 13h6M10 17h6"/></svg>',
    ext: '<svg viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/></svg>', prev: '<svg viewBox="0 0 24 24"><path d="M15 6l-6 6 6 6"/></svg>',
    next: '<svg viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></svg>'
  };

  /* ------------------------------------------------------------ ativos embutidos */
  const urlCache = new Map();
  async function assetURL(id) {
    if (urlCache.has(id)) return urlCache.get(id);
    const a = ASSETS[id];
    if (!a) throw new Error("ativo inexistente: " + id);
    if (a.u) { const pu = Promise.resolve(a.u); urlCache.set(id, pu); return pu; } // versão web: arquivo separado
    const p = (async () => {
      const bin = atob(a.d);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      let blob = new Blob([bytes], { type: a.z ? "application/gzip" : a.m });
      if (a.z) {
        const ds = blob.stream().pipeThrough(new DecompressionStream("gzip"));
        blob = new Blob([await new Response(ds).arrayBuffer()], { type: a.m });
      }
      return URL.createObjectURL(blob);
    })();
    urlCache.set(id, p);
    return p;
  }
  async function download(id, name) {
    const url = await assetURL(id);
    const a = document.createElement("a");
    a.href = url; a.download = name || ASSETS[id].n; document.body.appendChild(a); a.click(); a.remove();
  }
  const io = "IntersectionObserver" in window ? new IntersectionObserver((ents) => {
    for (const e of ents) if (e.isIntersecting) { io.unobserve(e.target); loadImg(e.target); }
  }, { rootMargin: "400px" }) : null;
  function loadImg(img) { const id = img.dataset.asset; if (!id || img.dataset.loaded) return; img.dataset.loaded = "1"; assetURL(id).then((u) => { img.src = u; }); }
  function lazyImages(root) { $$("img[data-asset]", root).forEach((img) => { if (io) io.observe(img); else loadImg(img); }); }

  /* ------------------------------------------------------------ visualizador */
  class Viewer {
    constructor(host, opt) {
      this.opt = opt; this.s = 1; this.x = 0; this.y = 0; this.w = 1; this.h = 1;
      this.root = h("div", { class: "vw" });
      const bar = h("div", { class: "vw-bar", role: "toolbar", "aria-label": "Controles do diagrama" });
      const B = (k, label, fn, cls) => { const b = h("button", { type: "button", class: "vw-btn " + (cls || ""), title: label, "aria-label": label }, ICON[k] + '<span class="lbl">' + label + "</span>"); b.addEventListener("click", fn); bar.appendChild(b); return b; };
      B("minus", "Reduzir", () => this.zoomBy(1 / 1.25));
      this.zl = h("span", { class: "vw-zoom", "aria-live": "polite" }, "100%"); bar.appendChild(this.zl);
      B("plus", "Ampliar", () => this.zoomBy(1.25));
      B("fit", "Ajustar", () => this.fit());
      B("one", "100%", () => this.setScale(1, true));
      B("reset", "Restaurar", () => this.fit());
      bar.appendChild(h("span", { class: "sp" }));
      B("full", "Tela cheia", () => this.full());
      if (opt.asset) B("dl", "Baixar", () => download(opt.asset, opt.name));
      if (opt.extra) for (const e of opt.extra) { const a = h("a", { class: "vw-btn", href: e.href, title: e.label, target: e.target || null, rel: e.target ? "noopener" : null }, ICON[e.icon || "doc"] + '<span class="lbl">' + esc(e.label) + "</span>"); if (e.onclick) a.addEventListener("click", e.onclick); bar.appendChild(a); }
      this.stage = h("div", { class: "vw-stage", tabindex: "0", "aria-label": (opt.title || "Diagrama") + ". Arraste para mover; roda do mouse ou +/− para zoom; 0 ajusta." });
      this.canvas = h("div", { class: "vw-canvas" });
      this.stage.appendChild(this.canvas);
      this.stage.appendChild(h("div", { class: "vw-hint" }, "arraste · roda = zoom · 0 = ajustar"));
      this.root.appendChild(bar); this.root.appendChild(this.stage);
      host.appendChild(this.root);
      this.bind();
      this.load();
    }
    async load() {
      const o = this.opt;
      if (o.svg) { this.el = o.svg; this.w = +o.svg.getAttribute("width"); this.h = +o.svg.getAttribute("height"); this.canvas.appendChild(o.svg); requestAnimationFrame(() => this.fit()); return; }
      const ld = h("div", { class: "vw-loading" }, "Carregando…"); this.stage.appendChild(ld);
      const img = new Image(); img.alt = o.title || ""; img.draggable = false; img.decoding = "async";
      img.onload = () => {
        const a = ASSETS[o.asset];
        this.w = img.naturalWidth || (a && a.w) || 1000; this.h = img.naturalHeight || (a && a.h) || 800;
        if (a && a.m === "image/svg+xml" && a.w) { this.w = a.w; this.h = a.h; }
        ld.remove(); this.el = img; this.canvas.appendChild(img); this.fit();
      };
      img.onerror = () => { ld.textContent = "Não foi possível exibir este arquivo."; };
      img.src = await assetURL(o.asset);
    }
    apply() {
      const el = this.el; if (!el) return;
      const W = Math.round(this.w * this.s), H = Math.round(this.h * this.s);
      if (el.tagName.toLowerCase() === "img") { el.style.width = W + "px"; el.style.height = H + "px"; }
      else { el.setAttribute("width", W); el.setAttribute("height", H); }
      this.canvas.style.transform = `translate(${Math.round(this.x)}px,${Math.round(this.y)}px)`;
      this.zl.textContent = Math.round(this.s * 100) + "%";
    }
    maxScale() { return Math.max(0.1, Math.min(8, 24000 / Math.max(this.w, this.h))); }
    setScale(s, center, cx, cy) {
      const r = this.stage.getBoundingClientRect();
      s = Math.max(0.03, Math.min(this.maxScale(), s));
      if (center) { cx = r.width / 2; cy = r.height / 2; this.x = cx - (this.w * s) / 2; this.y = cy - (this.h * s) / 2; this.s = s; this.apply(); return; }
      if (cx == null) { cx = r.width / 2; cy = r.height / 2; }
      this.x = cx - ((cx - this.x) * s) / this.s; this.y = cy - ((cy - this.y) * s) / this.s; this.s = s; this.apply();
    }
    zoomBy(f, cx, cy) { this.setScale(this.s * f, false, cx, cy); }
    fit() {
      const r = this.stage.getBoundingClientRect(); if (!r.width) return;
      const s = Math.min(r.width / this.w, r.height / this.h) * 0.96;
      this.s = Math.max(0.03, s); this.x = (r.width - this.w * this.s) / 2; this.y = (r.height - this.h * this.s) / 2; this.apply();
    }
    full() {
      const el = this.root;
      if (document.fullscreenElement) document.exitFullscreen();
      else if (el.requestFullscreen) el.requestFullscreen().catch(() => {});
    }
    focusOn(bx, by, bw, bh) { // caixa em coordenadas do conteúdo
      const r = this.stage.getBoundingClientRect();
      const s = Math.min(this.maxScale(), Math.min(r.width / (bw * 1.6), r.height / (bh * 1.6)), 1.2);
      this.s = s; this.x = r.width / 2 - (bx + bw / 2) * s; this.y = r.height / 2 - (by + bh / 2) * s; this.apply();
    }
    bind() {
      const st = this.stage; const pts = new Map(); let start = null, moved = 0, pinch = null;
      st.addEventListener("wheel", (e) => { e.preventDefault(); const r = st.getBoundingClientRect(); this.zoomBy(Math.exp(-e.deltaY * 0.0015), e.clientX - r.left, e.clientY - r.top); }, { passive: false });
      st.addEventListener("pointerdown", (e) => {
        if (e.button !== 0 && e.pointerType === "mouse") return;
        pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
        if (pts.size === 1) { start = { x: e.clientX, y: e.clientY, tx: this.x, ty: this.y }; moved = 0; }
        if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a.x - b.x, a.y - b.y), s: this.s }; }
      });
      st.addEventListener("pointermove", (e) => {
        if (!pts.has(e.pointerId)) return;
        pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
        if (pts.size === 2 && pinch) { const [a, b] = [...pts.values()]; const d = Math.hypot(a.x - b.x, a.y - b.y); const r = st.getBoundingClientRect(); this.setScale(pinch.s * d / pinch.d, false, (a.x + b.x) / 2 - r.left, (a.y + b.y) / 2 - r.top); return; }
        if (!start) return;
        const dx = e.clientX - start.x, dy = e.clientY - start.y; moved = Math.max(moved, Math.abs(dx) + Math.abs(dy));
        if (moved > 4) { if (!st.classList.contains("dragging")) { st.classList.add("dragging"); try { st.setPointerCapture(e.pointerId); } catch (_) {} } this.x = start.tx + dx; this.y = start.ty + dy; this.apply(); }
      });
      const end = (e) => { pts.delete(e.pointerId); if (pts.size < 2) pinch = null; if (pts.size === 0) { st.classList.remove("dragging"); this.lastMoved = moved; start = null; } };
      st.addEventListener("pointerup", end); st.addEventListener("pointercancel", end);
      st.addEventListener("click", (e) => { if (this.lastMoved > 4) { e.stopPropagation(); e.preventDefault(); } }, true);
      st.addEventListener("keydown", (e) => {
        const k = e.key; const step = 60;
        if (k === "+" || k === "=") this.zoomBy(1.25); else if (k === "-") this.zoomBy(0.8); else if (k === "0") this.fit();
        else if (k === "ArrowLeft") { this.x += step; this.apply(); } else if (k === "ArrowRight") { this.x -= step; this.apply(); }
        else if (k === "ArrowUp") { this.y += step; this.apply(); } else if (k === "ArrowDown") { this.y -= step; this.apply(); }
        else return; e.preventDefault();
      });
      document.addEventListener("fullscreenchange", () => setTimeout(() => this.fit(), 60));
      if ("ResizeObserver" in window) { let t; new ResizeObserver(() => { clearTimeout(t); t = setTimeout(() => { if (this.el && !this.userMoved) this.fit(); }, 80); }).observe(st); }
      st.addEventListener("pointerdown", () => { this.userMoved = true; });
      st.addEventListener("wheel", () => { this.userMoved = true; }, { passive: true });
    }
  }

  /* ------------------------------------------------------------ modal */
  const modal = $("#modal"), modalBody = $("#modal-body"), modalTitle = $("#modal-title"), modalNav = $("#modal-nav");
  let lastFocus = null, modalKeys = null;
  function openModal(title, build, nav) {
    lastFocus = document.activeElement; modalTitle.textContent = title; modalBody.innerHTML = ""; modalNav.innerHTML = "";
    modal.hidden = false; document.body.style.overflow = "hidden";
    build(modalBody);
    modalKeys = null;
    if (nav) {
      const p = h("button", { class: "btn", type: "button", "aria-label": "Anterior" }, ICON.prev + "Anterior"), n = h("button", { class: "btn", type: "button", "aria-label": "Próxima" }, "Próxima" + ICON.next);
      p.disabled = !nav.prev; n.disabled = !nav.next;
      p.addEventListener("click", () => nav.prev && nav.prev()); n.addEventListener("click", () => nav.next && nav.next());
      modalNav.append(p, h("span", { class: "note", style: "align-self:center" }, esc(nav.pos || "")), n);
      modalKeys = (e) => { if (e.key === "ArrowLeft" && nav.prev && !e.target.closest(".vw-stage")) nav.prev(); if (e.key === "ArrowRight" && nav.next && !e.target.closest(".vw-stage")) nav.next(); };
    }
    setTimeout(() => { const st = $(".vw-stage", modalBody); (st || $("#modal-close")).focus(); }, 30);
  }
  function closeModal() { modal.hidden = true; modalBody.innerHTML = ""; document.body.style.overflow = ""; if (document.fullscreenElement) document.exitFullscreen(); if (lastFocus) lastFocus.focus(); }
  $("#modal-close").addEventListener("click", closeModal);
  modal.addEventListener("click", (e) => { if (e.target === modal) closeModal(); });
  document.addEventListener("keydown", (e) => {
    if (modal.hidden) return;
    if (e.key === "Escape" && !document.fullscreenElement) closeModal();
    if (modalKeys) modalKeys(e);
    if (e.key === "Tab") { const f = $$('button,a[href],input,select,[tabindex="0"]', modal).filter((x) => !x.disabled && x.offsetParent); if (!f.length) return; const first = f[0], last = f[f.length - 1]; if (e.shiftKey && document.activeElement === first) { last.focus(); e.preventDefault(); } else if (!e.shiftKey && document.activeElement === last) { first.focus(); e.preventDefault(); } }
  });
  function openAsset(id, title) {
    const a = ASSETS[id]; if (!a) return;
    openModal(title || a.n, (body) => new Viewer(body, { asset: id, name: a.n, title: title || a.n }));
  }

  /* ------------------------------------------------------------ navegação lateral, TOC, migalhas */
  const navCh = $("#nav-chapters");
  for (const c of DATA.chapters) navCh.appendChild(h("li", {}, `<a href="#${c.id}" data-ch="${c.n}"><span class="num">${c.n}</span><span>${esc(c.title)}</span></a>`));
  $("#side-foot").innerHTML = `Gerado em ${esc(DATA.meta.gerado.replace("T", " ").slice(0, 16))} · branch <code>${esc(DATA.meta.branch)}</code>${DATA.meta.commit ? " · base <code>" + esc(DATA.meta.commit) + "</code>" : ""}<br>Documentação acadêmica consolidada · Milestone 3.`;
  const tocEl = $("#toc"), crumbs = $("#crumbs");
  function setCrumbs(items) { crumbs.innerHTML = items.map((it, i) => (i ? '<span class="sep">›</span>' : "") + (it.href ? `<a href="${it.href}">${esc(it.t)}</a>` : `<span aria-current="page">${esc(it.t)}</span>`)).join(""); }
  function setActiveNav(route, ch) {
    $$(".nav-link").forEach((a) => a.classList.toggle("active", a.dataset.route === route));
    $$("#nav-chapters a").forEach((a) => a.classList.toggle("active", +a.dataset.ch === ch));
  }
  let tocObserver = null;
  function buildToc(ch) {
    tocEl.innerHTML = ""; if (tocObserver) tocObserver.disconnect();
    const c = DATA.chapters.find((x) => x.n === ch); if (!c || !c.toc.length) { document.body.classList.add("no-toc"); return; }
    document.body.classList.remove("no-toc");
    tocEl.appendChild(h("h2", {}, "Nesta página"));
    for (const t of c.toc) tocEl.appendChild(h("a", { href: "#" + t.id, class: t.level === 4 ? "l4" : "" }, esc(t.text)));
    const links = new Map($$("a", tocEl).map((a) => [a.getAttribute("href").slice(1), a]));
    tocObserver = new IntersectionObserver((ents) => {
      for (const e of ents) if (e.isIntersecting) { $$("a.active", tocEl).forEach((a) => a.classList.remove("active")); const a = links.get(e.target.id); if (a) { a.classList.add("active"); } }
    }, { rootMargin: "-70px 0px -70% 0px" });
    for (const id of links.keys()) { const el = document.getElementById(id); if (el) tocObserver.observe(el); }
  }
  function pager(ch) {
    const art = $("#cap-" + ch), nav = $(".pager", art); if (!nav || nav.dataset.done) return; nav.dataset.done = "1";
    const p = DATA.chapters.find((x) => x.n === ch - 1), n = DATA.chapters.find((x) => x.n === ch + 1);
    nav.innerHTML = (p ? `<a class="prev" href="#${p.id}"><small>← Capítulo anterior</small>${p.n}. ${esc(p.title)}</a>` : "<span></span>") + (n ? `<a class="next" href="#${n.id}"><small>Próximo capítulo →</small>${n.n}. ${esc(n.title)}</a>` : "<span></span>");
  }

  /* ------------------------------------------------------------ roteamento */
  const views = $$(".view");
  function show(viewId) { views.forEach((v) => { v.hidden = v.id !== viewId; }); }
  let currentChapter = 0;
  function showChapter(n, targetId) {
    show("view-doc");
    if (currentChapter !== n) { $$(".chapter").forEach((a) => { a.hidden = +a.dataset.chapter !== n; }); currentChapter = n; }
    const art = $("#cap-" + n); lazyImages(art); pager(n); buildToc(n);
    const c = DATA.chapters.find((x) => x.n === n);
    const items = [{ t: "Início", href: "#/" }, { t: "Documento acadêmico" }, { t: `${c.n}. ${c.title}`, href: targetId && targetId !== c.id ? "#" + c.id : null }];
    if (targetId && targetId !== c.id) { const el = document.getElementById(targetId); if (el) items.push({ t: el.textContent.replace(/#$/, "").trim() }); }
    setCrumbs(items); setActiveNav("doc", n);
    document.title = `${c.n}. ${c.title} — Rede de Apoio`;
    const el = targetId ? document.getElementById(targetId) : null;
    requestAnimationFrame(() => { if (el && targetId !== c.id) el.scrollIntoView(); else window.scrollTo(0, 0); });
  }
  const built = {};
  function route() {
    let raw; try { raw = decodeURIComponent(location.hash.slice(1)); } catch (_) { raw = ""; }
    closeNav();
    if (!raw || raw === "/") { show("view-home"); currentChapter = 0; buildHome(); setCrumbs([{ t: "Início" }]); setActiveNav("home"); document.body.classList.add("no-toc"); document.title = "Rede de Apoio — Documentação acadêmica"; window.scrollTo(0, 0); return; }
    if (raw.startsWith("/")) {
      const [, r, ...rest] = raw.split("/"); const arg = rest.join("/");
      document.body.classList.add("no-toc"); currentChapter = 0;
      const R = { diagramas: viewDiagramas, banco: viewBanco, rastreabilidade: viewTrace, prototipo: viewProto, metricas: viewMetricas, busca: viewBusca };
      const TT = { diagramas: "Central de diagramas", banco: "Banco de dados interativo", rastreabilidade: "Rastreabilidade", prototipo: "Galeria do protótipo", metricas: "Métricas", busca: "Busca" };
      if (R[r]) { show("view-" + r); document.title = TT[r] + " — Rede de Apoio"; R[r](arg); setActiveNav(r); window.scrollTo(0, 0); return; }
    }
    const ch = DATA.slugs[raw];
    if (ch) { showChapter(ch, raw); return; }
    const el = document.getElementById(raw);
    if (el) { const art = el.closest(".chapter"); if (art) { showChapter(+art.dataset.chapter, raw); return; } el.scrollIntoView(); return; }
    show("view-home"); buildHome();
  }
  window.addEventListener("hashchange", route);

  /* ------------------------------------------------------------ menu móvel, tema, impressão */
  const menuBtn = $("#menu-btn"), scrim = $("#scrim");
  function closeNav() { document.body.classList.remove("nav-open"); menuBtn.setAttribute("aria-expanded", "false"); scrim.hidden = true; }
  menuBtn.addEventListener("click", () => { const o = !document.body.classList.contains("nav-open"); document.body.classList.toggle("nav-open", o); menuBtn.setAttribute("aria-expanded", String(o)); scrim.hidden = !o; });
  scrim.addEventListener("click", closeNav);
  const store = { get(k) { try { return localStorage.getItem(k); } catch (_) { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (_) {} } };
  const prefDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  document.documentElement.dataset.theme = store.get("ra-theme") || (prefDark ? "dark" : "light");
  $("#theme-btn").addEventListener("click", () => { const t = document.documentElement.dataset.theme === "dark" ? "light" : "dark"; document.documentElement.dataset.theme = t; store.set("ra-theme", t); });
  $("#print-btn").addEventListener("click", async () => {
    const mode = currentChapter ? "chapter" : "all";
    if (mode === "all") { document.body.classList.add("print-all"); await Promise.all($$(".chapter img[data-asset]").map((img) => { loadImg(img); return new Promise((r) => { if (img.complete && img.src) r(); else { img.onload = r; img.onerror = r; setTimeout(r, 4000); } }); })); }
    else { await Promise.all($$(`#cap-${currentChapter} img[data-asset]`).map((img) => { loadImg(img); return new Promise((r) => { if (img.complete && img.src) r(); else { img.onload = r; img.onerror = r; setTimeout(r, 3000); } }); })); }
    window.print();
  });
  window.addEventListener("afterprint", () => document.body.classList.remove("print-all"));

  /* ------------------------------------------------------------ cliques globais */
  document.addEventListener("click", (e) => {
    const t = e.target.closest("[data-asset-link]");
    if (t) { e.preventDefault(); openAsset(t.dataset.assetLink, t.getAttribute("aria-label") ? t.getAttribute("aria-label").replace(/^Ampliar: /, "") : t.dataset.name); return; }
    const cp = e.target.closest(".code-copy");
    if (cp) { const code = cp.closest(".code").querySelector("code").innerText; (navigator.clipboard ? navigator.clipboard.writeText(code) : Promise.reject()).then(() => { cp.textContent = "Copiado"; setTimeout(() => (cp.textContent = "Copiar"), 1500); }).catch(() => { cp.textContent = "Selecione e copie"; }); }
  });

  /* ------------------------------------------------------------ busca */
  const q = $("#q"), qr = $("#q-results");
  function runSearch(term, limit) {
    const terms = norm(term).split(/\s+/).filter((t) => t.length > 1);
    if (!terms.length) return [];
    const res = [];
    for (const s of SEARCH) {
      let score = 0, ok = true; const nt = norm(s.t);
      for (const t of terms) { const i = s.n.indexOf(t); if (i < 0) { ok = false; break; } score += nt.includes(t) ? 10 : 1; if (nt.startsWith(t)) score += 4; }
      if (ok) res.push({ s, score: score + (s.c ? 0 : 2) });
    }
    res.sort((a, b) => b.score - a.score);
    return limit ? res.slice(0, limit) : res;
  }
  function snippet(s, term) {
    const terms = norm(term).split(/\s+/).filter((t) => t.length > 1); const nx = norm(s.x); let i = -1;
    for (const t of terms) { i = nx.indexOf(t); if (i >= 0) break; }
    const start = Math.max(0, i - 50); let out = esc(s.x.slice(start, start + 170));
    for (const t of terms) { const re = new RegExp("(" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi"); out = out.replace(re, "<mark>$1</mark>"); }
    return (start ? "…" : "") + out;
  }
  const hrefOf = (s) => (s.id.startsWith("/") ? "#" + s.id : "#" + s.id);
  let qSel = -1;
  q.addEventListener("input", () => {
    const term = q.value.trim(); if (term.length < 2) { qr.hidden = true; return; }
    const res = runSearch(term, 9); qSel = -1;
    qr.innerHTML = res.length ? res.map((r, i) => `<a class="q-item" role="option" href="${hrefOf(r.s)}" data-i="${i}"><span class="q-ctx">${r.s.c ? "Capítulo " + r.s.c + " · " + esc(r.s.ct) : esc(r.s.ct)}</span><span class="q-title">${esc(r.s.t)}</span><span class="q-snip">${snippet(r.s, term)}</span></a>`).join("") + `<a class="q-more" href="#/busca/${encodeURIComponent(term)}">Ver todos os resultados →</a>` : '<div class="empty">Nada encontrado.</div>';
    qr.hidden = false;
  });
  q.addEventListener("keydown", (e) => {
    const items = $$(".q-item", qr);
    if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); if (!items.length) return; qSel = (qSel + (e.key === "ArrowDown" ? 1 : -1) + items.length) % items.length; items.forEach((it, i) => it.setAttribute("aria-selected", String(i === qSel))); items[qSel].scrollIntoView({ block: "nearest" }); }
    else if (e.key === "Enter") { e.preventDefault(); if (qSel >= 0 && items[qSel]) { location.hash = items[qSel].getAttribute("href").slice(1); } else if (q.value.trim()) location.hash = "/busca/" + encodeURIComponent(q.value.trim()); qr.hidden = true; q.blur(); }
    else if (e.key === "Escape") { qr.hidden = true; q.blur(); }
  });
  qr.addEventListener("click", (e) => { if (e.target.closest("a")) { qr.hidden = true; } });
  document.addEventListener("click", (e) => { if (!e.target.closest(".search")) qr.hidden = true; });
  document.addEventListener("keydown", (e) => { if (e.key === "/" && !/input|textarea|select/i.test(document.activeElement.tagName) && modal.hidden) { e.preventDefault(); q.focus(); } });
  function viewBusca(term) {
    const v = $("#view-busca"); term = term || "";
    const res = runSearch(term);
    setCrumbs([{ t: "Início", href: "#/" }, { t: "Busca" }]);
    v.innerHTML = `<div class="page-head"><h1>Busca</h1><p>${res.length} resultado(s) para <strong>${esc(term)}</strong>, em capítulos, diagramas, tabelas do banco e User Stories.</p></div>` +
      res.slice(0, 200).map((r) => `<a class="search-hit" href="${hrefOf(r.s)}"><small>${r.s.c ? "Capítulo " + r.s.c + " · " + esc(r.s.ct) : esc(r.s.ct)}</small><b>${esc(r.s.t)}</b><span>${snippet(r.s, term)}</span></a>`).join("") + (res.length > 200 ? '<p class="note">Mostrando os 200 primeiros; refine a busca.</p>' : "");
  }

  /* ------------------------------------------------------------ início */
  function buildHome() {
    if (built.home) return; built.home = true; lazyImages($("#view-home"));
    const db = DATA.db.counts, tr = DATA.trace.counts;
    $("#home-extra").innerHTML = `<div class="stats">
      <div class="stat"><b>${DATA.chapters.length}</b><span>capítulos</span></div>
      <div class="stat"><b>${tr.rf} + ${tr.rnf}</b><span>RF + RNF</span></div>
      <div class="stat"><b>${tr.us}</b><span>User Stories</span></div>
      <div class="stat"><b>${tr.criterios}</b><span>critérios aprovados (+${tr.complementares} complementares da M3)</span></div>
      <div class="stat"><b>${DATA.catalog.length}</b><span>diagramas atuais</span></div>
      <div class="stat"><b>${db.tabelas} · ${db.fks}</b><span>tabelas · FKs (V1.1)</span></div></div>
      <h2 style="font-size:20px;margin:28px 0 8px">Consulta interativa</h2>
      <div class="home-grid">
        <a class="home-tile" href="#/diagramas"><b>Central de diagramas</b><span>${DATA.catalog.length} artefatos atuais com zoom, tela cheia, download e histórico.</span></a>
        <a class="home-tile" href="#/banco"><b>Banco de dados interativo</b><span>${db.tabelas} tabelas, ${db.colunas} colunas, ${db.fks} FKs, ${db.checks} CHECKs e ${db.indices} índices da V1.1 MIG-01 adotada na M3.</span></a>
        <a class="home-tile" href="#/rastreabilidade"><b>Rastreabilidade</b><span>RF → US → critério → caso de uso → tela → classe → persistência.</span></a>
        <a class="home-tile" href="#/prototipo"><b>Galeria do protótipo</b><span>17 telas base e nove jornadas de demonstração.</span></a>
        <a class="home-tile" href="#/metricas"><b>Métricas</b><span>FSBoard na defesa e indicadores históricos de processo.</span></a>
      </div>
      <h2 style="font-size:20px;margin:28px 0 8px">Sumário</h2>
      <ol class="home-toc">${DATA.chapters.map((c) => `<li><a href="#${c.id}">${esc(c.title)}</a></li>`).join("")}</ol>`;
  }

  /* ------------------------------------------------------------ central de diagramas */
  const dgState = { cat: "todas", dom: "todos", q: "", id: null };
  function viewDiagramas(id) {
    const v = $("#view-diagramas");
    if (!built.dg) {
      built.dg = true;
      v.innerHTML = `<div class="page-head"><h1>Central de diagramas</h1><p>${DATA.catalog.length} artefatos da entrega, organizados por categoria e domínio. Versões históricas e originais preservados aparecem no histórico de cada artefato e não são contados como artefatos independentes.</p></div>
        <div class="dg"><div class="dg-filters">
          <div class="chips" id="dg-cats" role="group" aria-label="Categoria"></div>
          <label class="field">Domínio<select class="select" id="dg-dom"><option value="todos">Todos os domínios</option>${Object.entries(DATA.dominios).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("")}</select></label>
          <label class="field">Filtrar<input class="input" id="dg-q" type="search" placeholder="ID, título, requisito, regra…"></label>
          <div class="dg-list" id="dg-list"></div></div>
          <div class="dg-detail" id="dg-detail"></div></div>`;
      const cats = $("#dg-cats");
      const mk = (k, t) => { const b = h("button", { class: "chip", type: "button", "aria-pressed": String(dgState.cat === k), "data-k": k }, esc(t)); b.addEventListener("click", () => { dgState.cat = k; $$(".chip", cats).forEach((c) => c.setAttribute("aria-pressed", String(c.dataset.k === k))); dgList(); }); cats.appendChild(b); };
      mk("todas", "Todas"); for (const [k, t] of DATA.categorias) if (DATA.catalog.some((c) => c.categoria === k)) mk(k, t);
      $("#dg-dom").addEventListener("change", (e) => { dgState.dom = e.target.value; dgList(); });
      $("#dg-q").addEventListener("input", (e) => { dgState.q = e.target.value; dgList(); });
    }
    dgState.id = id || dgState.id || DATA.catalog[0].id;
    dgList(); dgDetail(dgState.id);
  }
  function dgList() {
    const list = $("#dg-list"); const nq = norm(dgState.q);
    const items = DATA.catalog.filter((c) => (dgState.cat === "todas" || c.categoria === dgState.cat) && (dgState.dom === "todos" || c.dominio === dgState.dom) && (!nq || norm([c.id, c.titulo, c.tipo, c.requisitos, c.regras, c.objetivo].join(" ")).includes(nq)));
    let html = "";
    for (const [k, t] of DATA.categorias) {
      const g = items.filter((c) => c.categoria === k); if (!g.length) continue;
      html += `<div class="dg-group">${esc(t)} · ${g.length}</div>` + g.map((c) => `<button class="dg-item" type="button" data-id="${esc(c.id)}" aria-current="${c.id === dgState.id}"><span class="id">${esc(c.id)}</span><span class="t">${esc(c.titulo)}</span><span class="s">${esc(DATA.dominios[c.dominio] || c.dominio)} · ${esc(c.versao)}</span></button>`).join("");
    }
    list.innerHTML = html || '<div class="empty">Nenhum diagrama com esses filtros.</div>';
    $$(".dg-item", list).forEach((b) => b.addEventListener("click", () => { location.hash = "/diagramas/" + b.dataset.id; }));
  }
  function dgDetail(id) {
    const c = DATA.catalog.find((x) => x.id === id) || DATA.catalog[0]; dgState.id = c.id;
    $$(".dg-item").forEach((b) => b.setAttribute("aria-current", String(b.dataset.id === c.id)));
    setCrumbs([{ t: "Início", href: "#/" }, { t: "Central de diagramas", href: "#/diagramas" }, { t: c.id }]);
    document.title = `${c.id} — Central de diagramas`;
    const d = $("#dg-detail");
    const isAdopted = /adotad/i.test(c.estado);
    const strat = { A: "Estratégia A · reutilização vetorial", B: "Estratégia B · reconstrução programática", C: "Estratégia C · visualização nativa preservada", "A + B": "Estratégias A + B · SVG reutilizado e vista interativa reconstruída" }[c.estrategia] || c.estrategia;
    const tabs = [];
    if (c.a) tabs.push(["img", "Diagrama"]);
    if (c.interativo === "clg") tabs.push(["clg", "Vista interativa"]);
    if (c.interativo === "banco") tabs.push(["banco", "Explorador interativo"]);
    d.innerHTML = `<h1><span style="font-family:'Geist Mono',monospace;color:var(--primary)">${esc(c.id)}</span> · ${esc(c.titulo)}</h1>
      <div class="badges"><span class="badge prim">${esc(DATA.categorias.find((x) => x[0] === c.categoria)[1])}</span><span class="badge">${esc(DATA.dominios[c.dominio] || c.dominio)}</span><span class="badge ${isAdopted ? "cand" : "ok"}">${esc(c.versao)}</span><span class="badge">${esc(strat)}</span></div>
      ${tabs.length > 1 ? `<div class="tabs" role="tablist">${tabs.map((t, i) => `<button class="tab" role="tab" type="button" data-t="${t[0]}" aria-selected="${i === 0}">${t[1]}</button>`).join("")}</div>` : ""}
      <div id="dg-view"></div>
      <div class="dg-meta"><div class="panel"><h2>Sobre o artefato</h2><dl class="kv">
        <dt>Identificador</dt><dd><code>${esc(c.id)}</code></dd><dt>Tipo</dt><dd>${esc(c.tipo)}</dd><dt>Domínio</dt><dd>${esc(DATA.dominios[c.dominio] || c.dominio)}</dd>
        <dt>Versão</dt><dd>${esc(c.versao)}</dd><dt>Estado de validação</dt><dd>${esc(c.estado)}</dd>
        <dt>Objetivo</dt><dd>${esc(c.objetivo)}</dd><dt>Explicação técnica</dt><dd>${esc(c.explicacao)}</dd>
        <dt>Requisitos</dt><dd>${esc(c.requisitos)}</dd><dt>Regras</dt><dd>${esc(c.regras)}</dd></dl></div>
        <div class="panel"><h2>Fonte e arquivos</h2><dl class="kv"><dt>Fonte</dt><dd>${esc(c.fonte)}</dd><dt>Arquivo editável</dt><dd>${esc(c.editavel)}</dd>
        <dt>Especificação</dt><dd>${c.spec_id ? `<a href="#${c.spec_id}">Seção ${esc(c.spec)} do documento</a>` : esc(c.spec || "—")}</dd></dl>
        <div class="dl-row">${c.a ? `<button class="btn" type="button" id="dg-dl">${ICON.dl}Baixar ${esc((ASSETS[c.a].n.split(".").pop() || "").toUpperCase())}</button>` : ""}${c.png ? `<a class="btn" href="${c.png}" target="_blank" rel="noopener">${ICON.ext}PNG no GitHub</a>` : ""}${c.pdf ? `<a class="btn" href="${c.pdf}" target="_blank" rel="noopener">${ICON.ext}PDF vetorial</a>` : ""}${c.figma_url ? `<a class="btn" href="${c.figma_url}" target="_blank" rel="noopener">${ICON.ext}Abrir no Figma</a>` : ""}${c.github ? `<a class="btn" href="${c.github}" target="_blank" rel="noopener">${ICON.ext}Arquivo no GitHub</a>` : ""}</div>
        ${c.historico.length ? `<h2 style="margin-top:16px">Histórico</h2><ul class="hist-list">${c.historico.map((x) => `<li>${x.a ? `<button class="linkish" type="button" data-asset-link="${x.a}" aria-label="${esc(x.label)}">${esc(x.label)}</button>` : `<a class="ext" href="${x.url}" target="_blank" rel="noopener">${esc(x.label)} ↗</a>`} <span class="badge hist">histórico</span></li>`).join("")}</ul>` : ""}
        <p class="note" style="margin-top:12px">Links externos (Figma, GitHub) exigem internet; o diagrama e os metadados acima funcionam offline.</p></div></div>`;
    if ($("#dg-dl")) $("#dg-dl").addEventListener("click", () => download(c.a, ASSETS[c.a].n));
    const showTab = (t) => {
      const host = $("#dg-view"); host.innerHTML = "";
      $$(".tab", d).forEach((b) => b.setAttribute("aria-selected", String(b.dataset.t === t)));
      if (t === "img") new Viewer(host, { asset: c.a, name: ASSETS[c.a].n, title: c.id + " — " + c.titulo, extra: c.spec_id ? [{ label: "Especificação", href: "#" + c.spec_id, icon: "doc" }] : null });
      else if (t === "clg") buildClg(host);
      else if (t === "banco") { host.innerHTML = `<div class="panel" style="padding:18px"><p style="margin:0 0 10px">O explorador do banco é uma página própria, com lista das ${DATA.db.counts.tabelas} tabelas, diagrama de relações por tabela e painel de restrições.</p><a class="btn primary" href="#/banco">Abrir o banco de dados interativo</a></div>`; }
    };
    $$(".tab", d).forEach((b) => b.addEventListener("click", () => showTab(b.dataset.t)));
    showTab(tabs.length ? tabs[0][0] : "banco");
  }

  /* ------------------------------------------------------------ CL-G interativo */
  function buildClg(host) {
    const wrap = h("div", { class: "clg-wrap" }); host.appendChild(wrap);
    const left = h("div", { style: "min-width:0;display:flex" }), side = h("aside", { class: "clg-side", "aria-live": "polite" });
    wrap.append(left, side);
    const svg = document.importNode($("#clg-template").content.firstElementChild, true);
    const vw = new Viewer(left, { svg, title: "CL-G interativo", extra: [{ label: "Especificação", href: "#" + (DATA.catalog.find((x) => x.id === "CL-G").spec_id || ""), icon: "doc" }] });
    vw.root.style.flex = "1";
    const C = DATA.clg; const byName = Object.fromEntries(C.classes.map((c) => [c.nome, c]));
    const intro = () => { side.innerHTML = `<h3>CL-G interativo</h3><p class="note">Reconstrução programática do CL-G da revisão adotada a partir dos dados do frame <code>8121:3326</code>: ${C.classes.length} classes e ${C.associacoes.length} associações, com multiplicidades conferidas automaticamente na geração.</p><p>Selecione uma classe ou uma associação. Use <kbd>Tab</kbd> para percorrer as classes e <kbd>Enter</kbd> para selecionar.</p><p class="note">${esc(C.notas)}</p>`; };
    const clear = () => { svg.classList.remove("has-sel"); $$(".sel,.rel", svg).forEach((x) => x.classList.remove("sel", "rel")); };
    function selectClass(name, focus) {
      clear(); svg.classList.add("has-sel");
      const g = svg.querySelector(`.clg-class[data-name="${name}"]`); g.classList.add("sel");
      const rel = C.associacoes.filter((a) => a.a === name || a.b === name);
      for (const a of rel) { svg.querySelector(`.clg-assoc[data-id="${a.id}"]`).classList.add("rel"); svg.querySelector(`.clg-class[data-name="${a.a === name ? a.b : a.a}"]`).classList.add("rel"); }
      const c = byName[name];
      side.innerHTML = `<h3>${esc(name)}</h3><p class="note">Grupo: ${esc(C.grupos[c.linha])}</p><b>Atributos</b><ul>${c.atributos.map((a) => `<li>${a[1] ? '<span class="badge cand">candidato</span> ' : ""}<code>${esc(a[0])}</code></li>`).join("")}</ul>
        <b>Operações / notas</b><ul>${c.operacoes.map((o) => `<li>${o[1] ? '<span class="badge cand">candidato</span> ' : ""}${o[2] ? "<em>" + esc(o[0]) + "</em> (nota)" : "<code>" + esc(o[0]) + "</code>"}</li>`).join("")}</ul>
        <b>Associações (${rel.length})</b><ul>${rel.map((a) => { const other = a.a === name ? a.b : a.a; const mine = a.a === name ? a.ma : a.mb, theirs = a.a === name ? a.mb : a.ma; return `<li><code>${a.id}</code>${a.rotulo ? " · " + esc(a.rotulo) : ""}: ${esc(name)} <b>${esc(mine)}</b> — <b>${esc(theirs)}</b> <button class="linkish" type="button" data-go="${esc(other)}">${esc(other)}</button></li>`; }).join("")}</ul>
        <button class="btn" type="button" id="clg-clear">Limpar seleção</button>`;
      $$("[data-go]", side).forEach((b) => b.addEventListener("click", () => { selectClass(b.dataset.go, true); }));
      $("#clg-clear", side).addEventListener("click", () => { clear(); intro(); });
      if (focus) { const bb = g.querySelector(".clg-box"); vw.focusOn(+bb.getAttribute("x"), +bb.getAttribute("y"), +bb.getAttribute("width"), +bb.getAttribute("height")); }
    }
    function selectAssoc(id) {
      const a = C.associacoes.find((x) => x.id === id); clear(); svg.classList.add("has-sel");
      svg.querySelector(`.clg-assoc[data-id="${id}"]`).classList.add("rel");
      svg.querySelector(`.clg-class[data-name="${a.a}"]`).classList.add("sel"); svg.querySelector(`.clg-class[data-name="${a.b}"]`).classList.add("sel");
      side.innerHTML = `<h3>Associação ${esc(a.id)}</h3>${a.rotulo ? `<p>Papel: <b>${esc(a.rotulo)}</b></p>` : ""}<dl class="kv"><dt>Extremo A</dt><dd><button class="linkish" data-go="${esc(a.a)}">${esc(a.a)}</button> · multiplicidade <b>${esc(a.ma)}</b></dd><dt>Extremo B</dt><dd><button class="linkish" data-go="${esc(a.b)}">${esc(a.b)}</button> · multiplicidade <b>${esc(a.mb)}</b></dd></dl><p class="note">Leitura: cada ${esc(a.a)} se relaciona com ${esc(a.mb)} ${esc(a.b)}; cada ${esc(a.b)} se relaciona com ${esc(a.ma)} ${esc(a.a)}. Associação de domínio, não FK SQL.</p><button class="btn" type="button" id="clg-clear">Limpar seleção</button>`;
      $$("[data-go]", side).forEach((b) => b.addEventListener("click", () => selectClass(b.dataset.go, true)));
      $("#clg-clear", side).addEventListener("click", () => { clear(); intro(); });
    }
    svg.addEventListener("click", (e) => {
      const cl = e.target.closest(".clg-class"); if (cl) { selectClass(cl.dataset.name); return; }
      const as = e.target.closest(".clg-assoc"); if (as) { selectAssoc(as.dataset.id); return; }
      clear(); intro();
    });
    svg.addEventListener("keydown", (e) => { const cl = e.target.closest(".clg-class"); if (cl && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); selectClass(cl.dataset.name, true); } });
    intro();
  }

  /* ------------------------------------------------------------ banco interativo */
  const DB = DATA.db; const TBL = Object.fromEntries(DB.tables.map((t) => [t.name, t]));
  const MIG = new Set(DB.mig01);
  const dbState = { q: "", dom: "todos", t: "solicitacao_troca_plantao", tab: "cols" };
  let dbViewer = null;
  function viewBanco(arg) {
    const v = $("#view-banco");
    if (!built.db) {
      built.db = true;
      const c = DB.counts;
      v.innerHTML = `<div class="page-head"><h1>Banco de dados interativo · V1.1 MIG-01</h1><p>Derivado de <code>estrutura_fisica_v1_1.json</code> (extração do MySQL ${esc(DB.mysql || "")}). Selecione uma tabela para ver a própria tabela, as tabelas que ela referencia (à esquerda) e as que a referenciam (à direita). Em âmbar, os objetos da MIG-01.</p></div>
        <div class="stats"><div class="stat"><b>${c.tabelas}</b><span>tabelas</span></div><div class="stat"><b>${c.colunas}</b><span>colunas</span></div><div class="stat"><b>${c.fks}</b><span>chaves estrangeiras</span></div><div class="stat"><b>${c.checks}</b><span>CHECKs</span></div><div class="stat"><b>${c.indices}</b><span>índices (PK, únicos e comuns)</span></div></div>
        <div class="db"><div><label class="field" style="margin-bottom:8px">Filtrar tabelas e colunas<input class="input" id="db-q" type="search" placeholder="nome da tabela ou coluna…"></label>
          <label class="field" style="margin-bottom:8px">Domínio (vistas do Workbench)<select class="select" id="db-dom"><option value="todos">Todos</option>${["Núcleo compartilhado"].concat(DB.views).filter((d) => DB.tables.some((t) => t.dom === d)).map((d) => `<option>${esc(d)}</option>`).join("")}</select></label>
          <div class="db-list" id="db-list"></div></div>
          <div class="db-center" id="db-center"></div>
          <aside class="db-side" id="db-side"></aside></div>
        <p class="note" style="margin-top:14px">Cardinalidade física: lado pai <b>1</b> quando todas as colunas da FK são NOT NULL, <b>0..1</b> quando alguma é anulável; lado filho <b>0..1</b> quando as colunas da FK formam um índice único, <b>0..*</b> nos demais casos. Unicidades compostas que incluem a FK restringem a cardinalidade efetiva e são indicadas no painel. A visão completa nativa está nas vistas EER da <a href="#/diagramas/EER-V11-G">central de diagramas</a>.</p>`;
      $("#db-q").addEventListener("input", (e) => { dbState.q = e.target.value; dbList(); });
      $("#db-dom").addEventListener("change", (e) => { dbState.dom = e.target.value; dbList(); });
    }
    if (arg && TBL[arg]) dbState.t = arg;
    dbList(); dbSelect(dbState.t);
  }
  function dbList() {
    const nq = norm(dbState.q);
    const items = DB.tables.filter((t) => (dbState.dom === "todos" || t.dom === dbState.dom) && (!nq || norm(t.name).includes(nq) || t.cols.some((c) => norm(c.n).includes(nq))));
    const order = ["Núcleo compartilhado"].concat(DB.views, ["Outros"]);
    const groups = [...new Set(items.map((t) => t.dom))].sort((a, b) => order.indexOf(a) - order.indexOf(b));
    $("#db-list").innerHTML = groups.map((g) => `<div class="dg-group">${esc(g)}</div>` + items.filter((t) => t.dom === g).map((t) => `<button class="db-item" type="button" data-t="${t.name}" aria-current="${t.name === dbState.t}"><span>${t.name}</span><small>${t.cols.length} col</small></button>`).join("")).join("") || '<div class="empty">Nenhuma tabela.</div>';
    $$(".db-item").forEach((b) => b.addEventListener("click", () => { location.hash = "/banco/" + b.dataset.t; }));
  }
  function dbSelect(name) {
    const t = TBL[name]; dbState.t = name;
    $$(".db-item").forEach((b) => b.setAttribute("aria-current", String(b.dataset.t === name)));
    setCrumbs([{ t: "Início", href: "#/" }, { t: "Banco de dados interativo", href: "#/banco" }, { t: name }]);
    document.title = name + " — Banco interativo";
    const center = $("#db-center"); center.innerHTML = "";
    const svg = egoSvg(t);
    dbViewer = new Viewer(center, { svg, title: "Relações de " + name });
    svg.addEventListener("click", (e) => { const nb = e.target.closest(".t-nb"); if (nb) location.hash = "/banco/" + nb.dataset.t; });
    svg.addEventListener("keydown", (e) => { const nb = e.target.closest(".t-nb"); if (nb && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); location.hash = "/banco/" + nb.dataset.t; } });
    bindTips(svg);
    dbSide(t);
  }
  const outE = (n) => DB.edges.filter((e) => e.child === n);
  const inE = (n) => DB.edges.filter((e) => e.parent === n);
  function egoSvg(t) {
    const NS = "http://www.w3.org/2000/svg";
    const RH = 22, HH = 34, CW = 7.6;
    const parents = outE(t.name), children = inE(t.name);
    const colW = (tb, cols) => Math.max(240, Math.min(560, 26 + Math.max(tb.name.length * 9, ...cols.map((c) => (c.n.length + c.t.length + 6) * CW))));
    const selCols = t.cols; const selW = colW(t, selCols);
    const rowY = (cols, cname) => { const i = cols.findIndex((c) => c.n === cname); return HH + (i < 0 ? 0 : i) * RH + RH / 2; };
    // vizinhos: só colunas envolvidas + contagem do restante
    function nbCols(tb, names) { const set = new Set([...tb.pk, ...names]); return tb.cols.filter((c) => set.has(c.n)); }
    const pGroups = {}; parents.forEach((e) => { (pGroups[e.parent] = pGroups[e.parent] || []).push(e); });
    const cGroups = {}; children.forEach((e) => { (cGroups[e.child + "|" + e.name] = cGroups[e.child + "|" + e.name] || []).push(e); });
    const selH = HH + selCols.length * RH + 8;
    const GAP = 210;
    // coluna da esquerda (pais)
    let leftW = 0; const pBoxes = [];
    for (const [pn, es] of Object.entries(pGroups)) { const tb = TBL[pn]; const cols = nbCols(tb, es.flatMap((e) => e.pc)); const w = colW(tb, cols); leftW = Math.max(leftW, w); pBoxes.push({ tb, es, cols, w, h: HH + cols.length * RH + (tb.cols.length > cols.length ? RH : 0) + 8, want: Math.min(...es.map((e) => rowY(selCols, e.cc[e.cc.length - 1]))) }); }
    pBoxes.sort((a, b) => a.want - b.want);
    // filhos: um box por tabela filha (agrupa FKs da mesma tabela)
    const cByTable = {}; children.forEach((e) => { (cByTable[e.child] = cByTable[e.child] || []).push(e); });
    let rightW = 0; const cBoxes = [];
    for (const [cn, es] of Object.entries(cByTable)) { const tb = TBL[cn]; const cols = nbCols(tb, es.flatMap((e) => e.cc)); const w = colW(tb, cols); rightW = Math.max(rightW, w); cBoxes.push({ tb, es, cols, w, h: HH + cols.length * RH + (tb.cols.length > cols.length ? RH : 0) + 8 }); }
    cBoxes.sort((a, b) => a.tb.name.localeCompare(b.tb.name));
    const PAD = 40, VGAP = 18;
    const xL = PAD, xS = PAD + (pBoxes.length ? leftW + GAP : 0), xR = xS + selW + (cBoxes.length ? GAP : 0);
    // posições verticais
    let y = PAD + 30; for (const b of pBoxes) { b.y = Math.max(y, PAD + 30 + b.want - b.h / 2); b.x = xL + (leftW - b.w); y = b.y + b.h + VGAP; }
    y = PAD + 30; for (const b of cBoxes) { b.y = y; b.x = xR; y += b.h + VGAP; }
    const leftH = pBoxes.length ? pBoxes[pBoxes.length - 1].y + pBoxes[pBoxes.length - 1].h : 0;
    const rightH = cBoxes.length ? cBoxes[cBoxes.length - 1].y + cBoxes[cBoxes.length - 1].h : 0;
    const selY = Math.max(PAD + 30, Math.min(((Math.max(leftH, rightH) + PAD + 30) / 2) - selH / 2, PAD + 30 + 400));
    const W = xR + (cBoxes.length ? rightW : 0) + PAD, H = Math.max(selY + selH, leftH, rightH) + PAD + 20;
    const svg = document.createElementNS(NS, "svg"); svg.setAttribute("class", "ego"); svg.setAttribute("viewBox", `0 0 ${W} ${H}`); svg.setAttribute("width", W); svg.setAttribute("height", H); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", `Relações da tabela ${t.name}: ${parents.length} FKs de saída e ${children.length} de entrada`);
    let s = `<rect width="${W}" height="${H}" fill="#fbf8ff"/>`;
    if (pBoxes.length) s += `<text class="lbl-side" x="${xL}" y="${PAD + 10}">REFERENCIADAS POR ${esc(t.name)} (${parents.length} FK)</text>`;
    if (cBoxes.length) s += `<text class="lbl-side" x="${xR}" y="${PAD + 10}">REFERENCIAM ${esc(t.name)} (${children.length} FK)</text>`;
    function box(tb, x, yy, w, cols, sel) {
      const more = tb.cols.length - cols.length;
      const hh = HH + cols.length * RH + (more > 0 ? RH : 0) + 8;
      let o = `<g class="${sel ? "t-sel" : "t-nb"}" data-t="${tb.name}" ${sel ? "" : `tabindex="0" role="button" aria-label="Abrir tabela ${tb.name}"`}><rect class="t-box" x="${x}" y="${yy}" width="${w}" height="${hh}" rx="8"/><rect class="t-head" x="${x + 1}" y="${yy + 1}" width="${w - 2}" height="${HH - 2}" rx="7"/><text class="t-name" x="${x + 12}" y="${yy + 22}">${esc(tb.name)}</text>`;
      cols.forEach((c, i) => {
        const cy = yy + HH + i * RH + 15; const tags = (c.pk ? "PK " : "") + (c.fk ? "FK " : "") + (c.uq && !c.pk ? "UQ " : "");
        o += `<text class="t-col${MIG.has(c.n) && tb.name === "solicitacao_troca_plantao" ? " col-mig" : ""}" x="${x + 12}" y="${cy}"><tspan font-weight="700">${esc(tags)}</tspan>${esc(c.n)}${c.null ? "" : " *"}</text><text class="t-type" x="${x + w - 10}" y="${cy}" text-anchor="end">${esc(c.t)}</text>`;
      });
      if (more > 0) o += `<text class="t-more" x="${x + 12}" y="${yy + HH + cols.length * RH + 15}">… mais ${more} coluna(s)</text>`;
      return o + "</g>";
    }
    // arestas: pais
    let edges = "";
    const lab = (x, yy, txt, anchor) => `<text class="e-m" x="${x}" y="${yy}" text-anchor="${anchor}">${esc(txt)}</text>`;
    const tipAttr = (e) => `data-tip="${esc(`<b>${e.name}</b><br><code>${e.child}(${e.cc.join(", ")})</code> → <code>${e.parent}(${e.pc.join(", ")})</code><br>ON UPDATE ${e.upd} · ON DELETE ${e.del}<br>Cardinalidade física: ${e.parent} ${e.pm} — ${e.cm} ${e.child}${e.partial.length ? "<br>Unicidade composta: " + e.partial.join(", ") : ""}`)}"`;
    let busIdx = 0;
    for (const b of pBoxes) {
      const bx = b.x + b.w + 26 + (busIdx++ % 6) * 14;
      const ty = b.y + rowY(b.cols, b.es[0].pc[b.es[0].pc.length - 1]);
      const ys = b.es.map((e) => selY + rowY(selCols, e.cc[e.cc.length - 1]));
      const top = Math.min(ty, ...ys), bot = Math.max(ty, ...ys);
      edges += `<path class="e-line" d="M${b.x + b.w},${ty} L${bx},${ty}"/>`;
      if (bot > top) edges += `<path class="e-line" d="M${bx},${top} L${bx},${bot}"/>`;
      for (const e of b.es) {
        const yy = selY + rowY(selCols, e.cc[e.cc.length - 1]); const mig = MIG.has(e.name);
        edges += `<g class="e${mig ? " e-mig" : ""}" ${tipAttr(e)}><path class="e-hit" d="M${bx},${yy} L${xS},${yy}"/><path class="e-line" d="M${bx},${yy} L${xS},${yy}"/>${lab(bx + 6, yy - 6, e.pm, "start")}${lab(xS - 6, yy - 6, e.cm, "end")}</g>`;
      }
    }
    // arestas: filhos (barramento por conjunto de colunas referenciadas)
    const busCols = {}; let bi = 0;
    for (const b of cBoxes) for (const e of b.es) { const k = e.pc.join(","); if (!(k in busCols)) busCols[k] = bi++; }
    const busX = (k) => xS + selW + 28 + busCols[k] * 16;
    const busRange = {};
    for (const b of cBoxes) for (const e of b.es) {
      const k = e.pc.join(","); const yy = b.y + rowY(b.cols, e.cc[e.cc.length - 1]); const bx = busX(k); const mig = MIG.has(e.name);
      (busRange[k] = busRange[k] || []).push(yy);
      edges += `<g class="e${mig ? " e-mig" : ""}" ${tipAttr(e)}><path class="e-hit" d="M${b.x},${yy} L${bx},${yy}"/><path class="e-line" d="M${b.x},${yy} L${bx},${yy}"/>${lab(bx + 6, yy - 6, e.pm, "start")}${lab(b.x - 6, yy - 6, e.cm, "end")}</g>`;
    }
    for (const [k, ys] of Object.entries(busRange)) {
      const bx = busX(k); const ty = selY + rowY(selCols, k.split(",").pop());
      const top = Math.min(ty, ...ys), bot = Math.max(ty, ...ys);
      edges += `<path class="e-line" d="M${xS + selW},${ty} L${bx},${ty}"/><path class="e-line" d="M${bx},${top} L${bx},${bot}"/>`;
    }
    s += edges;
    for (const b of pBoxes) s += box(b.tb, b.x, b.y, b.w, b.cols, false);
    for (const b of cBoxes) s += box(b.tb, b.x, b.y, b.w, b.cols, false);
    s += box(t, xS, selY, selW, selCols, true);
    if (!parents.length && !children.length) s += `<text class="lbl-side" x="${xS}" y="${selY + selH + 30}">Sem chaves estrangeiras de entrada ou de saída.</text>`;
    svg.innerHTML = s;
    return svg;
  }
  const tip = h("div", { class: "tip", role: "tooltip" }); tip.hidden = true; document.body.appendChild(tip);
  function bindTips(root) {
    root.addEventListener("pointermove", (e) => { const g = e.target.closest("[data-tip]"); if (!g) { tip.hidden = true; return; } tip.innerHTML = g.dataset.tip; tip.hidden = false; const x = Math.min(window.innerWidth - tip.offsetWidth - 10, e.clientX + 14); tip.style.left = x + "px"; tip.style.top = (e.clientY + 16) + "px"; });
    root.addEventListener("pointerleave", () => { tip.hidden = true; });
  }
  function dbSide(t) {
    const side = $("#db-side");
    const o = outE(t.name), i = inE(t.name);
    const rules = DB.rules.filter((r) => r.tables.includes(t.name));
    const nn = t.cols.filter((c) => !c.null).length;
    const tabs = [["cols", `Colunas (${t.cols.length})`], ["rel", `Relações (${o.length + i.length})`], ["cons", `Restrições (${t.checks.length})`], ["idx", `Índices (${t.idx.length})`], ["sql", "DDL"], ["app", "SQL × aplicação"]];
    side.innerHTML = `<div class="tabs" role="tablist">${tabs.map((x) => `<button class="tab" role="tab" type="button" data-t="${x[0]}" aria-selected="${x[0] === dbState.tab}">${x[1]}</button>`).join("")}</div><div class="pane" id="db-pane"></div>`;
    const pane = $("#db-pane", side);
    const render = (k) => {
      dbState.tab = k; $$(".tab", side).forEach((b) => b.setAttribute("aria-selected", String(b.dataset.t === k)));
      if (k === "cols") pane.innerHTML = `<p class="note">Tabela <code>${t.name}</code> · domínio: ${esc(t.dom)} · vistas: ${esc(t.views.join(", ") || "—")}</p><table class="mini"><thead><tr><th>#</th><th>Coluna</th><th>Tipo</th><th>Chaves</th></tr></thead><tbody>${t.cols.map((c, n) => `<tr><td>${n + 1}</td><td><code${MIG.has(c.n) && t.name === "solicitacao_troca_plantao" ? ' style="color:var(--cand)"' : ""}>${esc(c.n)}</code></td><td><code>${esc(c.t)}</code></td><td>${c.pk ? '<span class="k pk">PK</span>' : ""}${c.fk ? '<span class="k fk">FK</span>' : ""}${c.uq ? '<span class="k uq">UQ</span>' : ""}${c.null ? "" : '<span class="k nn">NN</span>'}</td></tr>`).join("")}</tbody></table>`;
      else if (k === "rel") pane.innerHTML = `<b>Saída (${o.length}) — esta tabela referencia</b>${relTable(o, "parent")}<b>Entrada (${i.length}) — referenciam esta tabela</b>${relTable(i, "child")}`;
      else if (k === "cons") pane.innerHTML = t.checks.length ? `<table class="mini"><thead><tr><th>CHECK</th><th>Cláusula (SQL)</th></tr></thead><tbody>${t.checks.map((c) => `<tr><td><code${c.n.startsWith("ck_troca_enc") ? ' style="color:var(--cand)"' : ""}>${esc(c.n)}</code></td><td><code>${esc(c.c)}</code></td></tr>`).join("")}</tbody></table>` : '<p class="note">Nenhum CHECK nesta tabela.</p>';
      else if (k === "idx") pane.innerHTML = `<table class="mini"><thead><tr><th>Índice</th><th>Único</th><th>Colunas</th></tr></thead><tbody>${t.idx.map((x) => `<tr><td><code${MIG.has(x.n) ? ' style="color:var(--cand)"' : ""}>${esc(x.n)}</code></td><td>${x.u ? "sim" : "não"}</td><td><code>${esc(x.c.join(", "))}</code></td></tr>`).join("")}</tbody></table>`;
      else if (k === "sql") pane.innerHTML = `<p class="note">Trecho de <code>01_schema_completo_v1_1_candidata.sql</code> (somente leitura).</p><div class="code"><div class="code-head"><span>SQL · CREATE TABLE</span><button class="btn-ghost code-copy" type="button">Copiar</button></div><pre><code class="hl lang-sql">${t.sql}</code></pre></div>` + (t.sql_alter ? `<div class="code"><div class="code-head"><span>SQL · MIG-01 (ALTER TABLE)</span><button class="btn-ghost code-copy" type="button">Copiar</button></div><pre><code class="hl lang-sql">${t.sql_alter}</code></pre></div>` : "");
      else pane.innerHTML = `<b>Garantido pelo SQL</b><ul><li>Chave primária: <code>${esc(t.pk.join(", ") || "—")}</code></li><li>${o.length} FK(s) de saída e ${i.length} de entrada (integridade referencial)</li><li>${t.idx.filter((x) => x.u && x.n !== "PRIMARY").length} unicidade(s) além da PK</li><li>${t.checks.length} CHECK(s)</li><li>${nn} de ${t.cols.length} colunas NOT NULL</li></ul>
        <b>Depende da aplicação (regras com garantia estrutural parcial)</b>${rules.length ? `<table class="mini"><thead><tr><th>Regra</th><th>Constraints citadas</th><th>Natureza da garantia</th></tr></thead><tbody>${rules.map((r) => `<tr><td><code>${r.id}</code></td><td>${esc(r.cons)}</td><td>${esc(r.nat)}</td></tr>`).join("")}</tbody></table>` : '<p class="note">Nenhuma regra RN-001–RN-011 cita esta tabela.</p>'}
        <p class="note">Fonte: MATRIZ_RASTREABILIDADE_TECNICA.md, seção 6 (vínculo ANALÍTICO). Autorização por papel e vínculo, idempotência, 409 e notificações ficam no serviço.</p>`;
    };
    $$(".tab", side).forEach((b) => b.addEventListener("click", () => render(b.dataset.t)));
    render(dbState.tab);
  }
  function relTable(es, other) {
    if (!es.length) return '<p class="note">Nenhuma.</p>';
    return `<table class="mini"><thead><tr><th>FK</th><th>${other === "parent" ? "Referencia" : "Tabela filha"}</th><th>Cardinalidade física</th></tr></thead><tbody>${es.map((e) => `<tr><td><code${MIG.has(e.name) ? ' style="color:var(--cand)"' : ""}>${esc(e.name)}</code><br><span class="note">(${esc(e.cc.join(", "))}) → (${esc(e.pc.join(", "))}) · ${esc(e.upd)}/${esc(e.del)}</span></td><td><a href="#/banco/${e[other]}"><code>${esc(e[other])}</code></a></td><td>${esc(e.parent)} <b>${e.pm}</b> — <b>${e.cm}</b> ${esc(e.child)}${e.partial.length ? `<br><span class="note">unicidade composta: ${esc(e.partial.join(", "))}</span>` : ""}</td></tr>`).join("")}</tbody></table>`;
  }

  /* ------------------------------------------------------------ rastreabilidade */
  const TR = DATA.trace; const trState = { q: "", dom: "todos", open: null, mode: "us" };
  function viewTrace(arg) {
    const v = $("#view-rastreabilidade");
    if (!built.tr) {
      built.tr = true;
      const c = TR.counts;
      v.innerHTML = `<div class="page-head"><h1>Rastreabilidade</h1><p>RF → US → critério de aceite → caso de uso → tela → classe → persistência, a partir da matriz técnica (seção 3 de <code>MATRIZ_RASTREABILIDADE_TECNICA.md</code>), dos índices de requisitos e US e dos critérios aprovados. Nenhum vínculo é inferido pelo portal.</p></div>
        <div class="stats"><div class="stat"><b>${c.rf}</b><span>RF</span></div><div class="stat"><b>${c.rnf}</b><span>RNF</span></div><div class="stat"><b>${c.us}</b><span>User Stories</span></div><div class="stat"><b>${c.criterios}</b><span>critérios aprovados</span></div><div class="stat"><b>${c.complementares}</b><span>critérios complementares aprovados pela equipe</span></div></div>
        <div class="tabs" role="tablist"><button class="tab" role="tab" type="button" data-m="us" aria-selected="true">Por User Story</button><button class="tab" role="tab" type="button" data-m="req" aria-selected="false">Por requisito</button></div>
        <div class="tr-filters"><label class="field">Buscar por identificador ou texto<input class="input" id="tr-q" type="search" placeholder="RF09, US-012, U-16, T04, plantao…" style="min-width:280px"></label>
        <label class="field">Domínio (diagrama de casos de uso)<select class="select" id="tr-dom"><option value="todos">Todos</option><option value="A">A · UC-01</option><option value="B">B · UC-02</option><option value="C">C · UC-03</option></select></label></div>
        <div class="tr-legend"><span class="badge ok">direta</span> vínculo declarado explicitamente (DOCUMENTADA) <span class="badge prim">por grupo</span> relação documentada por agrupamento <span class="badge warn">analítica</span> análise conferida, não declaração <span class="badge hist">nota sistêmica</span> notificação automática, sem caso de uso (omissão didática) <span class="badge prim">complementar</span> critério aprovado pela equipe</div>
        <div class="table-wrap" style="max-height:none"><table class="tr-table" id="tr-table"></table></div>`;
      $("#tr-q").addEventListener("input", (e) => { trState.q = e.target.value; trRender(); });
      $("#tr-dom").addEventListener("change", (e) => { trState.dom = e.target.value; trRender(); });
      $$(".tabs .tab", v).forEach((b) => b.addEventListener("click", () => { trState.mode = b.dataset.m; $$(".tabs .tab", v).forEach((x) => x.setAttribute("aria-selected", String(x === b))); trRender(); }));
    }
    setCrumbs([{ t: "Início", href: "#/" }, { t: "Rastreabilidade" }].concat(arg ? [{ t: arg }] : []));
    if (arg && TR.linhas.some((l) => l.us === arg)) { trState.open = arg; }
    trRender();
    if (arg) { const row = $$("tr[data-us]").find((r) => r.dataset.us === arg); if (row) requestAnimationFrame(() => row.scrollIntoView({ block: "center" })); }
  }
  function trMatch(l) {
    const nq = norm(trState.q); if (trState.dom !== "todos" && !l.dom.includes(trState.dom)) return false;
    if (!nq) return true;
    const st = TR.stories[l.us] || {}; const rq = TR.reqs[l.origem] || {};
    return norm([l.us, l.origem, l.telas, l.casos, l.classes, l.tabelas.join(" "), st.titulo, st.enunciado, rq.titulo].join(" ")).includes(nq);
  }
  function trRender() {
    const tb = $("#tr-table");
    if (trState.mode === "req") {
      const rows = Object.values(TR.reqs).filter((r) => { const ls = TR.linhas.filter((l) => l.origem === r.id); const nq = norm(trState.q); if (trState.dom !== "todos" && !ls.some((l) => l.dom.includes(trState.dom))) return false; return !nq || norm([r.id, r.titulo, r.desc, ls.map((l) => l.us).join(" ")].join(" ")).includes(nq); });
      tb.innerHTML = `<thead><tr><th>Requisito</th><th>Tipo</th><th>Título</th><th>US de origem</th><th>Casos de uso (via US)</th></tr></thead><tbody>${rows.map((r) => { const ls = TR.linhas.filter((l) => l.origem === r.id); return `<tr><td class="tr-cell-ids">${r.id}</td><td>${r.tipo}</td><td>${esc(r.titulo)}</td><td class="tr-cell-ids">${ls.length ? ls.map((l) => `<a href="#/rastreabilidade/${l.us}">${l.us}</a>`).join(", ") : '<span class="note">transversal (sem US de origem)</span>'}</td><td class="tr-cell-ids">${[...new Set(ls.flatMap((l) => l.ucs))].join(", ") || (ls.some((l) => l.nota) ? '<span class="badge hist">nota sistêmica</span>' : "—")}</td></tr>`; }).join("")}</tbody>`;
      return;
    }
    const rows = TR.linhas.filter(trMatch);
    tb.innerHTML = `<thead><tr><th>RF / RNF</th><th>User Story</th><th>Critérios</th><th>Caso de uso</th><th>Telas</th><th>Classes</th><th>Persistência</th></tr></thead><tbody>${rows.map((l) => {
      const st = TR.stories[l.us] || {}; const open = trState.open === l.us; const rq = TR.reqs[l.origem] || {};
      return `<tr class="main${open ? " open" : ""}" data-us="${l.us}" tabindex="0" aria-expanded="${open}"><td class="tr-cell-ids">${esc(l.origem)}</td><td><span class="tr-cell-ids">${l.us}</span><br>${esc(st.titulo || "")}</td><td>${l.criterios.length}${l.complementares.length ? ` <span class="badge cand">+${l.complementares.length}</span>` : ""} <span class="badge ok">direta</span></td>
      <td class="tr-cell-ids">${l.nota ? `${esc(l.casos)} <span class="badge hist">nota sistêmica</span>` : `${esc(l.ucs.join(", "))} <span class="badge ok">direta</span>`}</td><td class="tr-cell-ids">${esc(l.telas)}</td><td>${esc(l.classes)} <span class="badge prim">por grupo</span></td><td class="tr-cell-ids">${l.tabelas.map((x) => /^[a-z_]+$/.test(x) ? `<a href="#/banco/${x}">${x}</a>` : esc(x)).join(", ")} <span class="badge warn">analítica</span></td></tr>` +
        (open ? `<tr class="det"><td colspan="7"><p><b>${l.us}</b> — ${esc(st.enunciado || "")}</p><p><b>Origem ${esc(l.origem)}</b>${rq.titulo ? " — " + esc(rq.titulo) : ""}${rq.desc ? `<br><span class="note">${esc(rq.desc)}</span>` : ""}</p>
        <b>Critérios de aceite aprovados (${l.criterios.length})</b><ol class="tr-crit">${l.criterios.map((c) => `<li>${esc(c)}</li>`).join("")}</ol>
        ${l.complementares.length ? `<b>Critérios complementares aprovados pela equipe</b><ul class="tr-crit">${l.complementares.map((c) => `<li><span class="badge cand">${c.id} · ${c.regra}</span> ${esc(c.texto)}</li>`).join("")}</ul>` : ""}
        <p><b>Casos de uso:</b> ${l.ucs.length ? l.ucs.map((u) => `${u}${l.ucnomes[u] ? " " + esc(l.ucnomes[u]) : ""}`).join("; ") : esc(l.casos)} · <b>Telas:</b> ${esc(l.telas)}</p></td></tr>` : "");
    }).join("")}</tbody>` + (rows.length ? "" : '<tbody><tr><td colspan="7" class="empty">Nenhuma US com esses filtros.</td></tr></tbody>');
    $$("tr.main", tb).forEach((r) => { const tog = () => { trState.open = trState.open === r.dataset.us ? null : r.dataset.us; trRender(); }; r.addEventListener("click", (e) => { if (e.target.closest("a")) return; tog(); }); r.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); tog(); } }); });
  }

  /* ------------------------------------------------------------ protótipo */
  const PR = DATA.proto; const prState = { tab: "base" };
  function viewProto(arg) {
    const v = $("#view-prototipo");
    if (PR.publico) {
      v.innerHTML = `<div class="page-head"><h1>Protótipo da M3</h1><p>Catálogo das 17 telas e das jornadas de demonstração. As capturas ficam no acervo acadêmico.</p></div>
        <ul class="proto-grid">${PR.base.map((t) => `<li><b>${esc(t.cod)}</b> ${esc(t.titulo)}</li>`).join("")}</ul>
        <h2>Jornadas</h2><ul>${PR.jornadas.map((j) => `<li>${esc(j.nome)} · <code>${esc(j.node)}</code></li>`).join("")}</ul>`;
      setCrumbs([{ t: "Início", href: "#/" }, { t: "Protótipo da M3" }]);
      return;
    }
    if (!built.pr) {
      built.pr = true;
      v.innerHTML = `<div class="page-head"><h1>Galeria de capturas do protótipo</h1><p>17 telas base e os estados exportados das nove jornadas (página <code>8098:3326</code> do Figma de trabalho), em PNG 390×844.</p></div>
        <div class="banner" role="note"><div><strong>Capturas estáticas, não o protótipo.</strong> Esta galeria permite ampliar e percorrer as telas exportadas. A navegação interativa real só existe no Figma: use “Abrir a jornada no Figma” (requer internet e acesso ao arquivo). A página 8098:3326 é a referência da demonstração. A documentação registra conferência estrutural e inspeção visual pontual.</div></div>
        <div class="tabs" role="tablist" id="pr-tabs"><button class="tab" role="tab" type="button" data-t="base" aria-selected="true">Telas base (${PR.base.length})</button>${PR.jornadas.map((j) => `<button class="tab" role="tab" type="button" data-t="${j.id}" aria-selected="false">${j.id} · ${esc(j.nome.split(" (")[0])}</button>`).join("")}</div>
        <div id="pr-body"></div>`;
      $$("#pr-tabs .tab").forEach((b) => b.addEventListener("click", () => { location.hash = "/prototipo/" + b.dataset.t; }));
    }
    prState.tab = arg && (arg === "base" || PR.jornadas.some((j) => j.id === arg)) ? arg : prState.tab;
    $$("#pr-tabs .tab").forEach((b) => b.setAttribute("aria-selected", String(b.dataset.t === prState.tab)));
    setCrumbs([{ t: "Início", href: "#/" }, { t: "Galeria do protótipo", href: "#/prototipo" }, { t: prState.tab === "base" ? "Telas base" : prState.tab }]);
    const body = $("#pr-body");
    let items, head = "";
    if (prState.tab === "base") { items = PR.base; head = `<div class="proto-j"><p class="note" style="margin:0">Telas T01–T17 nas exportações históricas da Rodada 4P.4. Selecione uma tela para ampliar e ver as US e os casos de uso associados (seção 22.5).</p></div>`; }
    else {
      const j = PR.jornadas.find((x) => x.id === prState.tab);
      items = j.estados.length ? j.estados : PR.base.filter((b) => ["T01", "T02", "T03"].includes(b.cod));
      head = `<div class="proto-j"><div><b>${j.id} · ${esc(j.nome)}</b><br><span class="note">Ponto de partida no Figma: “${esc(j.ponto)}” (<code>${j.node}</code>)${j.estados.length ? "" : " · esta jornada usa as telas base T01–T03"}</span></div><a class="btn primary" href="${j.figma}" target="_blank" rel="noopener">${ICON.ext}Abrir a jornada no Figma</a></div>`;
    }
    body.innerHTML = head + `<div class="proto-grid">${items.map((it, i) => `<button class="proto-card" type="button" data-i="${i}"><img data-asset="${it.a}" alt="${esc(it.titulo)}"><b>${esc(it.cod)}</b><span>${esc(it.titulo)}</span></button>`).join("")}</div>`;
    lazyImages(body);
    $$(".proto-card", body).forEach((b) => b.addEventListener("click", () => openShot(items, +b.dataset.i)));
  }
  function openShot(items, i) {
    const it = items[i];
    const jorn = PR.jornadas.find((j) => j.estados.includes(it));
    openModal(`${it.cod} · ${it.titulo}`, (body) => {
      new Viewer(body, { asset: it.a, name: it.arquivo, title: it.titulo });
      const rel = it.us ? [it] : (it.rel || []);
      body.appendChild(h("aside", { class: "modal-side" }, `<h3>${esc(it.cod)}</h3><p>${esc(it.titulo)}</p><dl class="kv"><dt>Arquivo</dt><dd><code>${esc(it.arquivo)}</code></dd><dt>Frame</dt><dd><code>${esc(it.node)}</code></dd>${jorn ? `<dt>Jornada</dt><dd>${jorn.id} · ${esc(jorn.nome)}</dd>` : ""}${it.telas && it.telas.length ? `<dt>Telas base</dt><dd>${esc(it.telas.join(", "))}</dd>` : ""}
        ${rel.filter((r) => r && r.us).map((r) => `<dt>US (índice)</dt><dd>${esc(r.us)}</dd><dt>Casos via US</dt><dd>${esc(r.casos)}</dd><dt>Notificações</dt><dd>${esc(r.notif || "—")}</dd>`).join("")}</dl>
        <p class="note">Captura estática exportada do Figma; não reproduz a interação.</p><p><a class="btn" href="${it.figma}" target="_blank" rel="noopener">${ICON.ext}Abrir este frame no Figma</a></p>${jorn ? `<p><a class="btn" href="${jorn.figma}" target="_blank" rel="noopener">${ICON.ext}Abrir a jornada (protótipo)</a></p>` : ""}`));
    }, { prev: i > 0 ? () => openShot(items, i - 1) : null, next: i < items.length - 1 ? () => openShot(items, i + 1) : null, pos: `${i + 1} de ${items.length}` });
  }

  /* ------------------------------------------------------------ métricas */
  function viewMetricas() {
    const v = $("#view-metricas"); setCrumbs([{ t: "Início", href: "#/" }, { t: "Métricas" }]);
    if (built.mx) return; built.mx = true;
    const M = DATA.metrics; const S = M.por_ms.Semestre; const fmtH = (x) => (x >= 48 ? (x / 24).toFixed(1).replace(".", ",") + " d" : x.toFixed(1).replace(".", ",") + " h");
    const ms = ["Milestone 1", "Milestone 2", "Milestone 3 (Final)", "Semestre"];
    v.innerHTML = `<div class="page-head"><h1>Métricas do processo Kanban</h1><p>Dados consolidados de <code>METRICAS_CONSOLIDADAS_SEMESTRE.json</code>, coleta de ${esc(M.coleta.executada_em.slice(0, 16).replace("T", " "))} (${esc(M.coleta.fuso)}), ${M.coleta.issues} issues. A coleta abaixo é histórica. Consulte <a href="#indicadores-da-defesa-final--fsboard">os indicadores apresentados na defesa no FSBoard</a>.</p></div>
      <h2 style="font-size:18px;margin:8px 0 10px">Coleta histórica por encerramento nativo</h2>
      <div class="stats"><div class="stat"><b>${S.oficial.throughput_fechamento_nativo}</b><span>Throughput por fechamentos definitivos (semestre)</span></div><div class="stat"><b style="font-size:18px">indisponível</b><span>Lead Time por encerramento nativo</span></div><div class="stat"><b style="font-size:18px">indisponível</b><span>Cycle Time por encerramento nativo</span></div><div class="stat"><b>${M.wip.atual}</b><span>WIP no momento da coleta</span></div><div class="stat"><b>${M.wip.maximo_semestre}</b><span>WIP máximo do semestre</span></div></div>
      <p class="note">Lead Time e Cycle Time oficiais: ${esc(S.oficial.lead_time)}. ${esc(M.convencao)}</p>
      <h2 style="font-size:18px;margin:22px 0 10px">Indicadores auxiliares (label <code>workflow::Closed</code>) <span class="badge warn">coleta histórica</span></h2>
      <div class="table-wrap"><table class="mx-table"><thead><tr><th>Indicador</th>${ms.map((m) => `<th class="num">${esc(m.replace(" (Final)", ""))}</th>`).join("")}</tr></thead><tbody>
        <tr><td>Issues</td>${ms.map((m) => `<td class="num">${M.por_ms[m].issues}</td>`).join("")}</tr>
        <tr><td>Com label Closed</td>${ms.map((m) => `<td class="num">${M.por_ms[m].closed}</td>`).join("")}</tr>
        <tr><td>Fechadas nativamente</td>${ms.map((m) => `<td class="num">${M.por_ms[m].nativas}</td>`).join("")}</tr>
        <tr><td>Lead Time auxiliar — mediana</td>${ms.map((m) => `<td class="num"><b>${fmtH(M.por_ms[m].lead.mediana_h)}</b></td>`).join("")}</tr>
        <tr><td>Lead Time auxiliar — média · p25–p75 · máx.</td>${ms.map((m) => { const l = M.por_ms[m].lead; return `<td class="num">${fmtH(l.media_h)} · ${fmtH(l.p25_h)}–${fmtH(l.p75_h)} · ${fmtH(l.max_h)}</td>`; }).join("")}</tr>
        <tr><td>Denominador do Lead Time</td>${ms.map((m) => `<td class="num">${M.por_ms[m].lead.n}</td>`).join("")}</tr>
        <tr><td>Cycle Time auxiliar — mediana</td>${ms.map((m) => `<td class="num"><b>${fmtH(M.por_ms[m].cycle.mediana_h)}</b></td>`).join("")}</tr>
        <tr><td>Cycle Time auxiliar — média · p25–p75 · máx.</td>${ms.map((m) => { const l = M.por_ms[m].cycle; return `<td class="num">${fmtH(l.media_h)} · ${fmtH(l.p25_h)}–${fmtH(l.p75_h)} · ${fmtH(l.max_h)}</td>`; }).join("")}</tr>
        <tr><td>Denominador do Cycle Time (elegíveis / com Closed)</td>${ms.map((m) => `<td class="num">${M.por_ms[m].cycle.n} / ${M.por_ms[m].closed}</td>`).join("")}</tr>
        <tr><td>WIP máximo</td>${ms.map((m) => `<td class="num">${M.por_ms[m].wip.maximo}</td>`).join("")}</tr>
        <tr><td>WIP médio ponderado no tempo</td>${ms.map((m) => `<td class="num">${String(M.por_ms[m].wip.medio_ponderado).replace(".", ",")}</td>`).join("")}</tr>
      </tbody></table></div>
      <p class="note">${esc(M.definicoes.indicador_quadro)}. ${S.sem_doing} issues concluídas sem passagem registrada por Doing não têm Cycle Time calculável (não recebem duração zero).</p>
      <div class="mx-grid" style="margin-top:18px"><div class="chart" id="ch-week"></div><div class="chart" id="ch-wip"></div></div>`;
    chartWeek($("#ch-week"), M); chartWip($("#ch-wip"), M);
  }
  function svgEl(w, hh) { const s = document.createElementNS("http://www.w3.org/2000/svg", "svg"); s.setAttribute("viewBox", `0 0 ${w} ${hh}`); s.setAttribute("role", "img"); return s; }
  function chartWeek(host, M) {
    const weeks = Object.keys(M.semanal.conclusoes); const vals = weeks.map((w) => M.semanal.conclusoes[w]); const wip = weeks.map((w) => M.semanal.wip_max[w]);
    const W = 640, H = 300, L = 40, R = 40, T = 16, B = 40; const iw = W - L - R, ih = H - T - B; const max = Math.max(...vals); const ymax = Math.ceil(max / 20) * 20; const bw = iw / weeks.length;
    host.innerHTML = `<h3>Conclusões pelo quadro por semana ISO e WIP máximo</h3><p class="note">Barras: conclusões pela label (eixo à esquerda). Linha âmbar: maior WIP diário da semana (eixo à direita). ${esc(M.semanal.obs)}.</p>`;
    const s = svgEl(W, H); s.setAttribute("aria-label", "Gráfico de barras: conclusões pelo quadro por semana, de " + weeks[0] + " a " + weeks[weeks.length - 1]);
    let g = "";
    for (let i = 0; i <= 4; i++) { const y = T + ih - (ih * i) / 4; g += `<line class="grid" x1="${L}" x2="${W - R}" y1="${y}" y2="${y}"/><text class="tick" x="${L - 6}" y="${y + 4}" text-anchor="end">${(ymax * i) / 4}</text><text class="tick" x="${W - R + 6}" y="${y + 4}">${(6 * i) / 4 % 1 ? "" : (6 * i) / 4}</text>`; }
    weeks.forEach((w, i) => { const v = vals[i]; const bh = (ih * v) / ymax; g += `<rect class="bar" x="${L + i * bw + bw * 0.18}" y="${T + ih - bh}" width="${bw * 0.64}" height="${Math.max(bh, 0.5)}" data-tip="<b>${w}</b><br>Conclusões pelo quadro: ${v}<br>WIP máximo diário: ${wip[i]}"></rect><text class="tick" x="${L + i * bw + bw / 2}" y="${H - B + 16}" text-anchor="middle">${w.slice(5)}</text>`; });
    const lim = M.semanal.limite; const yl = (v) => T + ih - (ih * v) / 6;
    g += `<line class="lim" x1="${L}" x2="${W - R}" y1="${yl(6)}" y2="${yl(6)}"/><text class="tick" x="${W - R - 4}" y="${yl(6) - 4}" text-anchor="end">teto sugerido (6)</text>`;
    g += `<polyline class="ln" points="${wip.map((v, i) => `${L + i * bw + bw / 2},${yl(v)}`).join(" ")}"/>` + wip.map((v, i) => `<circle class="pt" cx="${L + i * bw + bw / 2}" cy="${yl(v)}" r="3.5"/>`).join("");
    g += `<line class="ax" x1="${L}" x2="${W - R}" y1="${T + ih}" y2="${T + ih}"/>`;
    s.innerHTML = g; host.appendChild(s);
    host.insertAdjacentHTML("beforeend", `<div class="legend"><span><i style="background:var(--primary)"></i>Conclusões pelo quadro</span><span><i style="background:var(--cand)"></i>WIP máximo diário (semana)</span><span><i style="background:var(--bad)"></i>Teto da oficina: ${esc(lim.texto_oficina)}</span></div>`);
    bindTips(s);
  }
  function chartWip(host, M) {
    const days = Object.keys(M.wip.serie_diaria_fim_do_dia); const end = days.map((d) => M.wip.serie_diaria_fim_do_dia[d]); const mx = days.map((d) => M.wip.maximo_diario[d]);
    const W = 640, H = 300, L = 34, R = 16, T = 16, B = 40; const iw = W - L - R, ih = H - T - B; const ymax = 6; const x = (i) => L + (iw * i) / (days.length - 1); const y = (v) => T + ih - (ih * v) / ymax;
    host.innerHTML = `<h3>WIP diário (Doing) de ${esc(days[0].split("-").reverse().join("/"))} a ${esc(days[days.length - 1].split("-").reverse().join("/"))}</h3><p class="note">Azul: WIP às 23:59 de cada dia. Tracejado: máximo intradiário. Passe o ponteiro para ver o valor de cada dia.</p>`;
    const s = svgEl(W, H); s.setAttribute("aria-label", "Gráfico de linha do WIP diário; máximo " + M.wip.maximo_semestre);
    let g = "";
    for (let v = 0; v <= ymax; v++) g += `<line class="grid" x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}"/><text class="tick" x="${L - 6}" y="${y(v) + 4}" text-anchor="end">${v}</text>`;
    days.forEach((d, i) => { if (d.endsWith("-01") || (i === 0 && +d.slice(8, 10) < 25)) g += `<text class="tick" x="${x(i)}" y="${H - B + 16}" text-anchor="middle">${d.slice(8, 10)}/${d.slice(5, 7)}</text>`; });
    g += `<polyline class="ln3" points="${mx.map((v, i) => `${x(i)},${y(v)}`).join(" ")}"/><polyline class="ln2" points="${end.map((v, i) => `${x(i)},${y(v)}`).join(" ")}"/>`;
    g += `<line class="ax" x1="${L}" x2="${W - R}" y1="${y(0)}" y2="${y(0)}"/><line class="hover-line" id="wip-hl" x1="0" x2="0" y1="${T}" y2="${T + ih}" visibility="hidden"/>`;
    g += `<rect x="${L}" y="${T}" width="${iw}" height="${ih}" fill="transparent" id="wip-hit"/>`;
    s.innerHTML = g; host.appendChild(s);
    host.insertAdjacentHTML("beforeend", `<div class="legend"><span><i style="background:var(--primary)"></i>WIP no fim do dia</span><span><i style="background:var(--line-2)"></i>Máximo intradiário</span></div>`);
    const hit = s.querySelector("#wip-hit"), hl = s.querySelector("#wip-hl");
    hit.addEventListener("pointermove", (e) => { const r = s.getBoundingClientRect(); const px = ((e.clientX - r.left) / r.width) * W; const i = Math.max(0, Math.min(days.length - 1, Math.round(((px - L) / iw) * (days.length - 1)))); hl.setAttribute("x1", x(i)); hl.setAttribute("x2", x(i)); hl.setAttribute("visibility", "visible"); tip.innerHTML = `<b>${days[i].split("-").reverse().join("/")}</b><br>WIP às 23:59: ${end[i]}<br>Máximo no dia: ${mx[i]}`; tip.hidden = false; tip.style.left = Math.min(window.innerWidth - 200, e.clientX + 14) + "px"; tip.style.top = e.clientY + 16 + "px"; });
    hit.addEventListener("pointerleave", () => { tip.hidden = true; hl.setAttribute("visibility", "hidden"); });
  }

  /* ------------------------------------------------------------ início */
  route();
})();
