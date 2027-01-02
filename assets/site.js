/* Line charts with hover + data table, and left/right arrow keys between projects. */
{
  const NS = "http://www.w3.org/2000/svg";
  const el = (n, a = {}, t) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; return e; };
  const nice = (lo, hi, n) => { const raw = (hi - lo) / n, p = 10 ** Math.floor(Math.log10(raw)), s = [1, 2, 2.5, 5, 10].find(v => v * p >= raw) * p, o = []; for (let v = Math.ceil(lo / s) * s; v <= hi + s / 1e6; v += s) o.push(+v.toFixed(10)); return o; };
  const fmt = v => Math.abs(v) >= 1000 ? v.toLocaleString("en-US") : String(+v.toPrecision(4));
  function lineChart(box, c) {
    box.textContent = "";
    const W = Math.max(280, box.clientWidth), H = c.h || (W < 500 ? 260 : 330), small = W < 500;
    const m = { l: 52, r: c.labels === false ? 14 : small ? 14 : 150, t: small && c.series.length > 1 ? 14 : 14, b: 48 };
    const pts = c.series.flatMap(s => s.p), xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
    const lx = c.logx, X0 = c.x0 ?? Math.min(...xs), X1 = c.x1 ?? Math.max(...xs), Y0 = c.y0 ?? Math.min(...ys), Y1 = c.y1 ?? Math.max(...ys);
    const f = v => lx ? Math.log2(v) : v, ly = c.logy, g = v => ly ? Math.log10(v) : v;
    const x = v => m.l + (f(v) - f(X0)) / (f(X1) - f(X0)) * (W - m.l - m.r), y = v => H - m.b - (g(v) - g(Y0)) / (g(Y1) - g(Y0)) * (H - m.t - m.b);
    const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, height: H, role: "img", "aria-label": c.title || "" });
    let xt = c.xt || nice(X0, X1, small ? 4 : 6); if (small && xt.length > 5) xt = xt.filter((_, i) => i % 2 === 0);
    for (const v of c.yt || nice(Y0, Y1, 5)) { svg.append(el("line", { class: "ax", x1: m.l, x2: W - m.r, y1: y(v), y2: y(v) }), el("text", { x: m.l - 8, y: y(v) + 5, "text-anchor": "end" }, fmt(v))); }
    for (const v of xt) svg.append(el("text", { x: x(v), y: H - m.b + 20, "text-anchor": "middle" }, fmt(v)));
    svg.append(el("text", { x: m.l + (W - m.l - m.r) / 2, y: H - 6, "text-anchor": "middle" }, c.xl));
    if (c.ref) { svg.append(el("line", { x1: m.l, x2: W - m.r, y1: y(c.ref[0]), y2: y(c.ref[0]), stroke: "var(--ink)", "stroke-dasharray": "5 5" }), el("text", { class: "l", x: m.l + 8, y: y(c.ref[0]) - 8 }, c.ref[1])); }
    const col = s => `var(--${s.c || "s1"})`;
    c.series.forEach(s => {
      svg.append(el("path", { d: s.p.map((p, i) => (i ? "L" : "M") + x(p[0]).toFixed(1) + " " + y(p[1]).toFixed(1)).join(""), fill: "none", stroke: col(s), "stroke-width": s.w || 2.5, "stroke-linejoin": "round", "stroke-dasharray": s.dash || "none" }));
      if (s.p.length < 14) s.p.forEach(p => svg.append(el("circle", { cx: x(p[0]), cy: y(p[1]), r: 4.5, fill: col(s), stroke: "var(--bg)", "stroke-width": 2 })));
      if (!small && c.labels !== false && s.n) { const p = s.p[s.p.length - 1]; svg.append(el("text", { class: "l", x: x(p[0]) + 12, y: y(p[1]) + 5 + (s.dy || 0) }, s.n)); }
    });
    const lead = document.createElement("div"); lead.style.cssText = "font-size:15px;color:var(--soft);margin-bottom:6px"; lead.textContent = c.yl; box.append(lead);
    if (c.series.length > 1 && (small || c.labels === false)) { const L = document.createElement("div"); L.style.cssText = "display:flex;flex-wrap:wrap;gap:4px 18px;font-size:15px;margin-bottom:8px"; c.series.forEach(s => { const a = document.createElement("span"), k = document.createElement("i"); k.style.cssText = `display:inline-block;width:18px;height:3px;background:${col(s)};vertical-align:middle;margin-right:7px`; a.append(k, s.n); L.append(a); }); box.append(L); }
    const hold = document.createElement("div"); hold.style.position = "relative"; hold.append(svg); box.append(hold);
    const cur = el("line", { y1: m.t, y2: H - m.b, stroke: "var(--ink)", opacity: 0 }); svg.append(cur);
    const tip = document.createElement("div"); tip.className = "tip"; hold.append(tip);
    const base = c.series.reduce((a, b) => b.p.length > a.p.length ? b : a).p;
    svg.addEventListener("pointermove", e => {
      const r = svg.getBoundingClientRect(), px = (e.clientX - r.left) * W / r.width; let b = base[0];
      for (const p of base) if (Math.abs(x(p[0]) - px) < Math.abs(x(b[0]) - px)) b = p;
      cur.setAttribute("x1", x(b[0])); cur.setAttribute("x2", x(b[0])); cur.setAttribute("opacity", .35);
      tip.textContent = ""; const rows = [`${fmt(b[0])} ${c.xu || ""}`]; c.series.forEach(s => { const q = s.p.find(p => p[0] === b[0]); if (q && s.n !== "") rows.push(`${s.n || c.yl}: ${fmt(q[1])}${c.yu || ""}`); });
      rows.forEach(t => { const d = document.createElement("div"); d.textContent = t; tip.append(d); });
      const tx = x(b[0]) * r.width / W; tip.style.opacity = 1; tip.style.top = "10px"; tip.style.left = (tx + tip.offsetWidth + 16 > r.width ? Math.max(0, tx - tip.offsetWidth - 10) : tx + 10) + "px";
    });
    svg.addEventListener("pointerleave", () => { tip.style.opacity = 0; cur.setAttribute("opacity", 0); });
    if (c.table !== false && base.length < 14) {
      const d = document.createElement("details"), s = document.createElement("summary"), w = document.createElement("div"), t = document.createElement("table"); s.textContent = "Show the numbers"; w.className = "tbl";
      const row = (cells, h) => { const tr = document.createElement("tr"); cells.forEach((v, i) => { const k = document.createElement(h ? "th" : "td"); k.textContent = v; if (i) k.className = "n"; tr.append(k); }); t.append(tr); };
      row([c.xl, ...c.series.map(s => s.n || c.yl)], true); base.forEach(p => row([fmt(p[0]), ...c.series.map(s => { const q = s.p.find(k => k[0] === p[0]); return q ? fmt(q[1]) + (c.yu || "") : ""; })])); w.append(t); d.append(s, w); box.append(d);
    }
  }
  const mount = (box, c) => { let w = 0; new ResizeObserver(() => { if (Math.abs(box.clientWidth - w) > 1) { w = box.clientWidth; lineChart(box, c); } }).observe(box); };
  document.querySelectorAll("[data-chart]").forEach(b => mount(b, JSON.parse(b.dataset.chart)));
  window.lineChart = lineChart;
  addEventListener("keydown", e => {
    if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.target.closest("input,select,textarea,button,summary,canvas,a,[contenteditable],[tabindex],.tbl,.dg,.demo")) return;
    const a = {ArrowRight:document.querySelector("a[rel=next]"),ArrowLeft:document.querySelector("a[rel=prev]")}[e.key]; if (a) location.href = a.href;
  });
}

/* Deep links and "Try the demo" must reveal collapsed material. */
{
  function revealCaseTarget(hash) {
    if (!hash || hash === '#') return;
    let id;
    try { id = decodeURIComponent(hash.slice(1)); } catch { return; }
    const target = document.getElementById(id);
    if (!target) return;
    let changed = false;
    for (let node = target; node; node = node.parentElement) {
      if (node.tagName === 'DETAILS' && !node.open) { node.open = true; changed = true; }
    }
    if (changed) requestAnimationFrame(() => target.scrollIntoView({block:'start'}));
  }
  document.addEventListener('click', event => {
    const link = event.target.closest?.('a[href^="#"]');
    if (link && !event.defaultPrevented && !event.metaKey && !event.ctrlKey && !event.shiftKey && !event.altKey) revealCaseTarget(link.hash);
  });
  addEventListener('hashchange', () => revealCaseTarget(location.hash));
  revealCaseTarget(location.hash);
}

/* Interview reference: independent native disclosures plus a page-wide control. */
{
  const list = document.querySelector('[data-case-details]');
  if (list) {
    const entries = [...list.querySelectorAll(':scope > details')];
    const actions = document.querySelector('.evidence-actions');
    const expand = actions.querySelector('[data-evidence-action="expand"]');
    const collapse = actions.querySelector('[data-evidence-action="collapse"]');
    const sync = () => {
      expand.disabled = entries.every(d => d.open);
      collapse.disabled = entries.every(d => !d.open);
    };
    entries.forEach(d => d.addEventListener('toggle', sync));
    actions.addEventListener('click', e => {
      const button = e.target.closest('[data-evidence-action]');
      if (!button) return;
      const open = button.dataset.evidenceAction === 'expand';
      entries.forEach(d => { d.open = open; });
      sync();
      // Keep keyboard focus on an available control after a bulk action.
      (open ? collapse : expand).focus({preventScroll:true});
    });
    actions.hidden = false;
    sync();
  }
}
