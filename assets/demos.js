/* One function per interactive demo. Each runs only on the page that has its container. */
{
  const $ = id => document.getElementById(id), M = window.Models;
  const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const k in a) k === "style" ? e.style.cssText = a[k] : e.setAttribute(k, a[k]); e.append(...kids); return e; };
  const on = (id, ev, fn) => $(id).addEventListener(ev, fn);
  const demos = {
    bist() {
      const ent = $("b-entry"); for (let i = 0; i < 32; i++) ent.append(h("option", { value: i }, "Entry " + i)); ent.value = 5;
      const draw = () => {
        const t = $("b-type").value, e = +ent.value; ent.disabled = t === "none" || t === "hit1";
        const f = t === "none" ? null : t === "data" ? { type: "data", entry: e, bit: 24 } : t === "match" ? { type: "match", entry: e } : { type: "hit1" };
        const r = M.runBist(f), good = M.runBist(null);
        $("b-sig").textContent = r.signature.toString(16).padStart(33, "0"); $("b-gold").textContent = M.GOLDEN.toString(16).padStart(33, "0");
        const c = $("b-cmp"); c.textContent = ""; r.trace.forEach((s, i) => { const diff = s.hit !== good.trace[i].hit; c.append(h("span", { title: `Compare ${i + 1}: ${s.hit ? "hit" + (s.entry >= 0 ? ", entry " + s.entry : "") : "miss"}`, style: `height:34px;background:${s.hit ? "var(--s1)" : "var(--line)"};${diff ? "outline:3px solid var(--s2);" : ""}` })); });
        const m = $("b-ent"); m.textContent = ""; for (let i = 0; i < 32; i++) { const seen = good.hitEntries.has(i), bad = f && f.entry === i; m.append(h("span", { title: `Entry ${i}: ${seen ? "read during the compare phase" : "not read"}`, style: `height:38px;display:grid;place-items:center;font-size:14px;background:${seen ? "var(--s1)" : "var(--line)"};color:${seen ? "#fff" : "var(--ink)"};${bad ? "outline:3px solid var(--s2);" : ""}` }, String(i))); }
        const o = $("b-out"); o.textContent = ""; const w = h("strong", {}, r.pass ? "BIST_PASS = 1. " : "BIST_PASS = 0. ");
        o.append(w, !f ? "The signature matches the constant hard-coded on the chip." : !r.pass ? "The fault changed the signature, so the chip reports a failure." : t === "data" && good.hitEntries.has(e) ? "This entry is read, but bit 24 of its data was already 0, so a stuck-at-0 there changes nothing." : "The fault escapes. None of the 51 compares lands on this entry.");
      };
      on("b-type", "change", draw); on("b-entry", "change", draw); draw();
    },
    mash() {
      const N = 4096; let raf = 0;
      const draw = () => {
        const i = +$("m-int").value, f = +$("m-frac").value, x = M.runMash(i, f, N * 8 + 64).slice(64), P = M.psd(x, N);
        const avg = x.reduce((a, b) => a + b, 0) / x.length; $("m-fv").textContent = f.toLocaleString("en-US");
        $("m-out").textContent = ""; $("m-out").append("Programmed ratio ", h("strong", {}, (i + f / 65536).toFixed(5)), ", average output ", h("strong", {}, avg.toFixed(5)), ` over ${x.length.toLocaleString("en-US")} cycles.`);
        const seq = $("m-seq"); seq.textContent = ""; const lo = i - 3; for (let k = 0; k < 96; k++) { const v = x[k]; seq.append(h("span", { title: "Divide by " + v, style: `align-self:end;height:${12 + (v - lo) / 7 * 88}%;background:${v === i || v === i + 1 ? "var(--mute)" : "var(--s1)"}` })); }
        const p = []; let k = 2; while (k < N / 2) { const e = Math.max(k + 1, Math.floor(k * 1.07)); let s = 0; for (let j = k; j < e && j < N / 2; j++) s += P[j]; p.push([+(500 * (k + e - 1) / 2 / N).toFixed(4), +(10 * Math.log10(s / (e - k) + 1e-9)).toFixed(2)]); k = e; }
        const top = Math.max(...p.map(q => q[1])), s = p.map(q => [q[0], +(q[1] - top).toFixed(1)]);
        const g = []; for (const F of [1, 2, 4, 8, 16, 32]) g.push([F, +(60 * Math.log10(F / 100) + 6).toFixed(1)]);
        lineChart($("m-psd"), { title: "Output noise spectrum", logx: true, x0: .5, x1: 250, xt: [.5, 2, 8, 32, 125, 250], y0: -140, y1: 10, xl: "Frequency (MHz) at a 500 MHz clock", yl: "Power relative to the peak (dB)", xu: "MHz", yu: " dB", labels: false, table: false, series: [{ n: "Modulator output", p: s.filter(q => q[0] >= .5) }, { n: "60 dB per decade, third-order slope", p: g, c: "s2", dash: "6 5", w: 2 }] });
      };
      const q = () => { clearTimeout(raf); raf = setTimeout(draw, 10); };
      on("m-int", "input", q); on("m-frac", "input", q); new ResizeObserver(q).observe($("m-psd").parentElement); draw();
    },
    mx() {
      const base = [.11, -.07, .19, .05, -.14, .22, -.03, .09, -.18, .12, .06, -.21, .16, -.09, .02, .13, -.05, .17, -.12, .08, .2, -.16, .04, -.1, .15, -.02, .07, -.19, .1, .03, -.13, .18];
      const draw = () => {
        const o = +$("x-out").value; $("x-ov").textContent = o.toFixed(2); const w = base.slice(); w[13] = o; const r = M.mxBlock(w), lim = Math.max(.25, o);
        for (const [id, v] of [["x-8", r.r8], ["x-4", r.r4]]) { const b = $(id); b.textContent = ""; v.forEach((q, i) => { const c = h("span", { title: `weight ${w[i].toFixed(3)}, stored as ${q.toFixed(3)}`, style: "position:relative;height:150px" }); const bar = (val, col, wd) => { const p = Math.abs(val) / lim * 50; return h("i", { style: `position:absolute;left:${(100 - wd) / 2}%;width:${wd}%;height:${p}%;${val >= 0 ? "bottom" : "top"}:50%;background:${col}` }); }; c.append(bar(w[i], "var(--line)", 100), bar(q, "var(--s1)", 50)); b.append(c); }); }
        const z = a => a.filter(q => q === 0).length;
        $("x-t").textContent = ""; $("x-t").append("Shared scale ", h("strong", {}, String(r.X)), `. Weights rounded to zero: `, h("strong", {}, `${z(r.q8)} of 32`), " in 8 bits, ", h("strong", {}, `${z(r.q4)} of 32`), " in 4 bits.");
      };
      on("x-out", "input", draw); draw();
    },
    kv() {
      const draw = () => {
        const S = 2 ** +$("k-s").value, B = 16, G = 4096 * B / 2 ** 30, d = 34 * S * G, l = (5 * S + 29 * Math.min(S, 1024)) * G; $("k-sv").textContent = S.toLocaleString("en-US");
        const max = 34 * 32768 * G; const b = $("k-b"); b.textContent = "";
        for (const [n, v, hi] of [["Dense, 34 global layers", d, 0], ["Sliding, 5 global + 29 local", l, 1]]) b.append(h("div", { class: "r" + (hi ? " hi" : "") }, h("span", {}, n), h("span", { class: "t" }, h("i", { style: `width:${v / max * 78}%` }), h("b", {}, v.toFixed(1) + " GiB"))));
        $("k-t").textContent = S <= 1024 ? "The whole context fits in the 1,024-token window, so the two are identical." : `The local layers stopped growing at 1,024 tokens. Sliding needs ${(100 * (1 - l / d)).toFixed(0)}% less KV cache.`;
      };
      on("k-s", "input", draw); draw();
    },
    dnn() {
      let conv = "dw", buf = "dist";
      const draw = () => {
        const full = conv !== "dw" || buf === "dist", a = $("d-a"); a.textContent = "";
        const col = (c) => { const g = h("div", { class: "cells", style: "grid-template-rows:repeat(8,1fr)" }); for (let r = 0; r < 8; r++) g.append(h("span", { title: full || c === 0 ? "Active PE" : "Idle PE", style: `aspect-ratio:1;display:grid;place-items:center;font-size:13px;border:1.5px solid var(--ink);${full || c === 0 ? "background:var(--s1);color:#fff" : "background:var(--bg);color:var(--soft)"}` }, full || c === 0 ? "MAC" : "idle")); return g; };
        const sram = t => h("div", { style: "background:var(--field);color:var(--on);display:grid;place-items:center;text-align:center;font-size:15px;font-weight:600;line-height:1.3;padding:4px" }, t);
        if (buf === "dist") { a.style.gridTemplateColumns = "1fr 1.3fr 1fr .35fr 1fr 1.3fr 1fr"; a.append(col(0), sram("SRAM 1"), col(1), h("span"), col(2), sram("SRAM 2"), col(3)); }
        else { a.style.gridTemplateColumns = "2.95fr 1fr 1fr 1fr 1fr"; a.append(sram("One global buffer"), col(0), col(1), col(2), col(3)); }
        const cap = $("d-c"); cap.textContent = ""; cap.style.gridTemplateColumns = a.style.gridTemplateColumns; const lab = c => conv === "dw" ? (full || c === 0 ? `Channel ${c + 1}` : "no data") : `Kernel ${c + 1}`;
        for (const c of buf === "dist" ? [0, "s", 1, "", 2, "t", 3] : ["g", 0, 1, 2, 3]) cap.append(h("span", {}, typeof c === "number" ? lab(c) : c === "s" ? (conv === "dw" ? "feeds both sides" : "feeds all columns") : c === "t" ? (conv === "dw" ? "feeds both sides" : "not needed for inputs") : ""));
        const n = full ? 32 : 8; $("d-t").textContent = ""; $("d-t").append(h("strong", {}, `${n} of 32 PEs working (${n / 32 * 100}%). `), conv !== "dw" ? "Every kernel reuses the same input, so the columns pass it along and all stay busy." : buf === "dist" ? "Each column reads its own channel from the SRAM beside it." : "Each input channel feeds one kernel, so there is nothing to pass along and only the column next to the buffer has data.");
        document.querySelectorAll("[data-conv]").forEach(b => b.setAttribute("aria-pressed", b.dataset.conv === conv)); document.querySelectorAll("[data-buf]").forEach(b => b.setAttribute("aria-pressed", b.dataset.buf === buf));
      };
      document.querySelectorAll("[data-conv]").forEach(b => b.onclick = () => { conv = b.dataset.conv; draw(); }); document.querySelectorAll("[data-buf]").forEach(b => b.onclick = () => { buf = b.dataset.buf; draw(); }); draw();
      let ex = "std", R = 0, C = 0; const box = $("d-x");
      const grid = (m, hot, cls, click) => { const n = m.length, g = h("div", { class: "exg " + cls, style: `grid-template-columns:repeat(${n},1fr);width:${n * 36}px` }); m.forEach((row, r) => row.forEach((v, c) => { const e = h(click ? "button" : "span", { class: hot(r, c) ? "on" : "" }, String(v)); if (click) { e.setAttribute("aria-label", `Output row ${r + 1} column ${c + 1}: ${v}`); e.onclick = () => { R = r; C = c; show(); box.querySelectorAll("button")[r * n + c].focus(); }; } g.append(e); })); return g; };
      const show = () => {
        const e = M.CONV[ex], s = e.k[0].length, out = M.convOut(e); box.textContent = "";
        const part = (t, ...k) => { const p = h("div", {}, h("p", { class: "lab" }, t)); const q = h("div", { class: "exs in" }); q.append(...k); p.append(q); return p; };
        box.append(part(e.i.length > 1 ? "Input, three channels" : "Input, one channel", ...e.i.map(m => grid(m, (r, c) => r >= R && r < R + s && c >= C && c < C + s, ""))), part(e.k.length > 1 ? "Kernel, one part per channel" : "Kernel", ...e.k.map(m => grid(m, () => true, ""))), part("Output", grid(out, (r, c) => r === R && c === C, "", true)));
        const P = M.convAt(e, R, C); $("d-e").textContent = P.map(q => { const u = q.map(([a, b]) => `${a}×${b}`).join(" + "); return P.length > 1 && q.length > 1 ? `(${u})` : u; }).join(" + ") + " = " + out[R][C];
        document.querySelectorAll("[data-ex]").forEach(b => b.setAttribute("aria-pressed", b.dataset.ex === ex));
      };
      document.querySelectorAll("[data-ex]").forEach(b => b.onclick = () => { ex = b.dataset.ex; R = C = 0; show(); }); show();
    },
    axi() {
      const hex = v => "0x" + v.toString(16).toUpperCase().padStart(4, "0");
      const split = () => {
        const size = +$("a-sz").value, ad = +$("a-ad").value, n = +$("a-ln").value, r = M.axiSplit(ad, n, size), pages = Math.max(3, Math.ceil((ad + n * size) / 4096));
        $("a-adv").textContent = hex(ad); $("a-lnv").textContent = n; const map = $("a-map"); map.textContent = ""; map.style.gridTemplateColumns = `repeat(${pages},1fr)`;
        for (let p = 0; p < pages; p++) { const c = h("div", { class: "pg" }, h("span", {}, hex(p * 4096))); r.forEach((b, i) => { if (Math.floor(b.addr / 4096) === p) c.append(h("i", { title: `Burst ${i + 1}: ${b.beats} transfers from ${hex(b.addr)}`, style: `left:${b.addr % 4096 / 40.96}%;width:${b.beats * size / 40.96}%;background:var(--${i % 2 ? "s2" : "s1"})` })); }); map.append(c); }
        $("a-t").textContent = ""; $("a-t").append(h("strong", {}, r.length === 1 ? "One burst. " : `${r.length} bursts. `), r.length === 1 ? "The request stays inside one 4 KB page, so it can go out as it is." : "The request crosses a page boundary, so it is cut there.");
        const tb = $("a-tb"); tb.textContent = ""; const tr = (c, k) => tb.append(h("tr", {}, ...c.map((v, i) => h(k, i ? { class: "n" } : {}, String(v))))); tr(["Burst", "Start address", "Transfers", "Bytes"], "th"); r.forEach((b, i) => tr([i + 1, hex(b.addr), b.beats, (b.beats * size).toLocaleString("en-US")], "td"));
      };
      const bw = () => {
        const n = +$("a-ot").value, L = +$("a-la").value, B = +$("a-burst").value, f = k => Math.min(100, 100 * k * B / (L + B)); $("a-otv").textContent = n; $("a-lav").textContent = L; const need = Math.ceil((L + B) / B);
        $("a-bt").textContent = ""; $("a-bt").append("The bus is busy ", h("strong", {}, f(n).toFixed(0) + "%"), " of the time. ", n >= need ? "More requests would only wait in line." : `At this latency it takes ${need} requests in flight to fill it.`);
        lineChart($("a-ch"), { title: "Bus use against requests in flight", xl: "Requests in flight", yl: "Bus use (%)", xu: "in flight", yu: "%", x0: 0, x1: 32, y0: 0, y1: 100, xt: [0, 8, 16, 24, 32], yt: [0, 25, 50, 75, 100], labels: false, table: false, h: 280, series: [{ n: "Bus use", p: Array.from({ length: 32 }, (_, i) => [i + 1, +f(i + 1).toFixed(1)]) }, { n: "Your setting", p: [[n, 0], [n, +f(n).toFixed(1)]], c: "s2" }] });
      };
      for (const i of ["a-ad", "a-ln", "a-sz"]) on(i, "input", split); for (const i of ["a-ot", "a-la", "a-burst"]) on(i, "input", bw); new ResizeObserver(bw).observe($("a-ch").parentElement); split(); bw();
    },
    bench() {
      const F = () => $("t-f").value; let run = 0;
      const S = [
        ["Read supply voltage", "200 to 240 V", "Stop the test above 250 V", () => F() === "volt" ? [262, "V"] : [221, "V"], v => v >= 200 && v <= 240],
        ["Write motor speed 1,500 rpm", "", "", () => null], ["Wait until speed passes 1,480 rpm", "", "", () => [1484, "rpm"]],
        ["Read motor speed", "1,480 to 1,520 rpm", "", () => [1502, "rpm"], v => v >= 1480 && v <= 1520], ["Read fan status", "1 (on)", "If it fails, go to row 8", () => [F() === "fan" ? 0 : 1, ""], v => v === 1],
        ["Write motor load 100%", "", "", () => null], ["Read drive temperature", "0 to 80 °C", "", () => [F() === "hot" ? 91 : 63, "°C"], v => v <= 80], ["Write motor speed 0 rpm", "", "", () => null], ["Read motor speed", "0 to 5 rpm", "", () => [0, "rpm"], v => v <= 5]];
      const tb = $("t-b"), rows = S.map((s, i) => { const r = h("tr", {}, h("td", {}, String(i + 1)), h("td", {}, s[0]), h("td", {}, s[1]), h("td", {}, s[2]), h("td", {}), h("td", {})); tb.append(r); return r; });
      const clear = () => { rows.forEach(r => { r.className = ""; r.children[4].textContent = r.children[5].textContent = ""; }); $("t-o").textContent = "Ready."; };
      const wait = ms => new Promise(r => setTimeout(r, ms));
      const go = async () => {
        const me = ++run; clear(); $("t-o").textContent = "Running."; let i = 0, pass = 0, fail = 0, why = "";
        while (i < S.length) {
          const r = rows[i], s = S[i], put = (t, c) => { r.children[5].textContent = t; r.className = c; }; r.className = "now"; await wait(330); if (me !== run) return;
          if (F() === "cable" && i === 5) { r.children[4].textContent = "no reply"; put("FAIL", "bad"); fail++; why = "The drive did not answer, so the test stopped at row 6."; break; }
          const v = s[3](), ok = !v || !s[4] || s[4](v[0]); if (v) r.children[4].textContent = `${v[0].toLocaleString("en-US")} ${v[1]}`; put(ok ? "PASS" : "FAIL", ok ? "good" : "bad"); ok ? pass++ : fail++;
          if (i === 0 && v[0] > 250) { why = "The stop condition on row 1 ended the test before the motor started."; break; }
          if (i === 4 && !ok) { why = "The fan failed, so the test skipped the full-load steps and went to row 8 to stop the motor."; i = 7; } else i++;
        }
        const skip = S.length - pass - fail; rows.forEach(r => { if (!r.children[5].textContent) { r.children[5].textContent = "not run"; r.className = "off"; } });
        $("t-o").textContent = ""; $("t-o").append(h("strong", {}, `Report: ${pass} passed, ${fail} failed, ${skip} not run. `), why || (fail ? "The other steps still ran, so the rest of the results are usable." : "Every reading was inside its limits."));
      };
      on("t-go", "click", go); on("t-f", "change", () => { run++; clear(); }); clear();
    },
    tetris() {
      const N = ["Square", "Upright bar", "Flat bar", "Hook", "Low corner", "L shape", "Upright S", "Flat S"], P = M.PIECES; let F, k, x, n, score, over, msg;
      const box = $("k-b"), rand = () => Math.floor(Math.random() * 8), slider = $("k-x");
      const icon = c => { const s = document.createElementNS("http://www.w3.org/2000/svg", "svg"); s.setAttribute("viewBox", "0 0 44 44"); s.setAttribute("aria-hidden", "true"); for (const [a, b] of c) { const r = document.createElementNS(s.namespaceURI, "rect"); r.setAttribute("x", a * 11); r.setAttribute("y", 33 - b * 11); r.setAttribute("width", 10); r.setAttribute("height", 10); s.append(r); } return s; };
      const btn = P.map((c, i) => { const b = h("button", { type: "button", "aria-label": N[i], title: N[i] }); b.append(icon(c)); b.onclick = () => { k = i; show(); }; $("k-p").append(b); return b; });
      const show = () => {
        const w = M.tetWidth(k); slider.max = 6 - w; x = Math.min(+slider.value, 6 - w); slider.value = x; $("k-xv").textContent = x + 1; btn.forEach((b, i) => b.setAttribute("aria-pressed", i === k));
        const r = M.tetDrop(F, k, x), ghost = new Set(over ? [] : P[k].map(([a, b]) => (r.row + b) * 6 + x + a)); box.textContent = "";
        for (let y = 11; y >= 0; y--) for (let c = 0; c < 6; c++) box.append(h("i", { class: F[y][c] ? "on" : ghost.has(y * 6 + c) ? "gh" : "" }));
        box.setAttribute("aria-label", `Field, column heights ${[0, 1, 2, 3, 4, 5].map(c => { let t = 0; for (let y = 0; y < 12; y++) if (F[y][c]) t = y + 1; return t; }).join(", ")}`);
        const t = $("k-t"); t.textContent = ""; t.append(h("tr", {}, ...["Column", "Height", "Gap below", "Needs row"].map((v, i) => h("th", i ? { class: "n" } : {}, v))));
        r.cols.forEach(c => t.append(h("tr", {}, h("td", {}, String(c.col + 1)), h("td", { class: "n" }, String(c.h)), h("td", { class: "n" }, String(c.gap)), h("td", { class: "n" }, c.need === r.row ? h("strong", {}, String(c.need)) : String(c.need)))));
        $("k-l").textContent = over ? "" : `The largest need is ${r.row}, so the piece lands on row ${r.row}. Rows count from 0 at the bottom.` + (r.lines ? ` It clears ${r.lines === 1 ? "one row" : r.lines + " rows"}.` : "");
        $("k-s").textContent = ""; $("k-s").append(h("strong", {}, `Score ${score}. `), msg || `Piece ${n + 1} of 16.`); $("k-d").disabled = over;
      };
      const drop = () => { if (over) return; const r = M.tetDrop(F, k, x); F = r.field; score += r.lines; n++; over = r.fail || n === 16; msg = r.fail ? "The stack is over the top, so the round ends." : n === 16 ? "Sixteen pieces placed, so the round ends." : ""; if (!over) k = rand(); show(); };
      const fresh = () => { F = Array.from({ length: 16 }, () => [0, 0, 0, 0, 0, 0]); score = n = 0; over = false; msg = ""; for (const [a, b] of [[2, 0], [5, 4], [3, 0]]) { F = M.tetDrop(F, a, b).field; n++; } k = 4; slider.value = 2; show(); };
      on("k-x", "input", show); on("k-d", "click", drop); on("k-n", "click", fresh); fresh();
    },
    pll() {
      const K = JSON.parse($("p-k").textContent);
      const draw = () => {
        const v = +$("p-v").value; let i = K.findIndex(p => p[0] >= v); i = Math.max(1, i); const a = K[i - 1], b = K[i], f = a[1] + (b[1] - a[1]) * (v - a[0]) / (b[0] - a[0]);
        $("p-vv").textContent = v.toFixed(2) + " V"; const o = $("p-f"); o.textContent = ""; for (const [n, d] of [["VCO output", 1], ["After ÷2", 2], ["After ÷4", 4], ["After ÷8, to the PFD", 8]]) { const q = f / d; o.append(h("div", {}, h("dt", {}, n), h("dd", {}, q >= 1 ? q.toFixed(3) + " GHz" : (q * 1000).toFixed(1) + " MHz"))); }
        const e = f / 8 * 1000 - 378.788; $("p-t").textContent = Math.abs(e) < .25 ? "The divided clock matches the 378.8 MHz reference. The loop holds here." : e < 0 ? "The divided clock is slower than the 378.8 MHz reference, so the charge pump pushes the control voltage up." : "The divided clock is faster than the 378.8 MHz reference, so the charge pump pulls the control voltage down.";
        lineChart($("p-c"), { title: "VCO frequency against control voltage", xl: "Control voltage (V)", yl: "VCO frequency (GHz)", xu: "V", yu: " GHz", y0: 2.98, y1: 3.12, x0: 0, x1: 1.8, yt: [2.98, 3, 3.02, 3.04, 3.06, 3.08, 3.1, 3.12], labels: false, table: false, h: 300, series: [{ n: "Simulated VCO", p: K }, { n: "Your setting", p: [[v, 2.98], [v, f]], c: "s2" }] });
      };
      on("p-v", "input", draw); new ResizeObserver(draw).observe($("p-c").parentElement); draw();
    },
    labs() {
      const lim = e => Math.max(0, Math.min(255, Math.round(+e.value || 0)));
      const draw = () => { const x = lim($("q-x")), y = lim($("q-y")), r = M.quarterSquare(x, y), n = v => v.toLocaleString("en-US"); $("q-o").textContent = ""; for (const [t, v] of [["X + Y, first table address", r.s], ["|X − Y|, second table address", r.d], ["First table returns", r.s2], ["Second table returns", r.d2], ["Difference", r.s2 - r.d2], ["Shift right by 2 = X × Y", r.z]]) $("q-o").append(h("div", {}, h("dt", {}, t), h("dd", {}, n(v)))); };
      on("q-x", "input", draw); on("q-y", "input", draw); draw();
    },
    game() {
      /* Port of the rules in AngryBird.v: 60-pixel grid, same start positions, same movement and hit tests. */
      const cv = $("g-c"), g = cv.getContext("2d"), C = 60, OFF = 490; let s, timer = 0;
      const wood1 = [[300, 360], [180, 420], [240, 420], [300, 420], [360, 420], [420, 420], [OFF, OFF]], wood2 = [[360, 300], [420, 300], [300, 360], [360, 360], [420, 360], [300, 420], [360, 420]];
      const start = lv => { clearInterval(timer); s = { lv, st: "set", left: lv === 1 ? { red: 1, chuck: 1, bomb: 0 } : { red: 2, chuck: 2, bomb: 1 }, wood: (lv === 1 ? wood1 : wood2).map(w => w.slice()), minion: lv === 2 ? [[300, 240], [420, 420]] : [], king: lv === 2 ? [0, 0] : null, bird: "red", x: 0, y: 420, peak: 1, dir: "h", old: [] }; draw(); };
      const hit = (a, x, y) => a && a[0] === x && a[1] === y, gone = a => a[0] === OFF;
      const say = () => s.st === "win" ? "Level cleared. The board flashes its LEDs." : s.st === "lose" ? "Out of birds. Restart to try again." : s.st === "fly" ? "In flight." : s.left[s.bird] ? { red: "Red flies an arc and breaks the block it lands on.", chuck: "Yellow flies straight and goes through wood.", bomb: "Black flies an arc and clears the cells around it." }[s.bird] : "None of these left. Pick another bird.";
      const end = () => { const w = s.wood.every(gone), pigs = s.lv === 2 && (gone(s.king) || s.minion.every(gone)); if (s.lv === 1 ? w : pigs) s.st = "win"; else if (!(s.left.red + s.left.chuck + s.left.bomb)) s.st = "lose"; else { s.st = "set"; s.x = 0; s.y = 420; s.dir = "h"; if (!s.left[s.bird]) s.bird = ["red", "chuck", "bomb"].find(b => s.left[b]); } };
      const step = up => {
        const pig = [...s.minion, s.king].filter(Boolean);
        const land = () => { s.wood.forEach(w => { if (hit(w, s.x, s.y)) w[0] = w[1] = OFF; }); pig.forEach(p => { if (hit(p, s.x, s.y)) p[0] = p[1] = OFF; }); };
        const stop = s.x >= 420 || s.y <= 0 || pig.some(p => hit(p, s.x, s.y)) || (s.bird !== "chuck" && ((s.y >= 420 && s.x !== 0) || s.wood.some(w => hit(w, s.x, s.y))));
        land();
        if (stop) { clearInterval(timer); if (s.bird === "bomb") [...s.wood, ...pig].forEach(p => { if (Math.abs(p[0] - s.x) <= 60 && Math.abs(p[1] - s.y) <= 60) p[0] = p[1] = OFF; }); s.old.push([s.bird, s.x, s.y]); end(); }
        else if (s.bird === "chuck") { if (s.dir === "h") s.x += C; else s.y -= C; } else { s.x += C; s.y += s.up-- > 0 ? -C : C; }
        draw();
      };
      const act = { up() { if (s.x === 0 && s.y >= 360) s.y -= C; }, down() { if (s.x === 0 && s.y <= 360) s.y += C; }, more() { if (s.peak < 5) s.peak++; }, less() { if (s.peak > 1) s.peak--; }, right() { if (s.lv === 2 && s.bird === "chuck" && s.y === 420 && s.x <= 60) s.x += C; }, left() { if (s.lv === 2 && s.bird === "chuck" && s.y === 420 && s.x >= 60) s.x -= C; }, turn() { if (s.lv === 2) s.dir = s.dir === "h" ? "v" : "h"; }, shoot() { if (!s.left[s.bird]) return; s.left[s.bird]--; s.up = s.peak; s.st = "fly"; timer = setInterval(step, 260); } };
      const go = a => { if (s.st === "set") { act[a](); draw(); } };
      const bird = (t, x, y, a = 1) => { g.save(); g.globalAlpha = a; g.translate(x + 30, y + 30); g.fillStyle = { red: "#c8202f", chuck: "#f4c20d", bomb: "#26272b" }[t]; g.beginPath(); if (t === "chuck") { g.moveTo(0, -23); g.lineTo(23, 19); g.lineTo(-23, 19); g.closePath(); } else g.arc(0, 2, 21, 0, 7); g.fill(); g.fillStyle = "#fff"; g.beginPath(); g.arc(-4, -2, 6, 0, 7); g.arc(8, -2, 6, 0, 7); g.fill(); g.fillStyle = "#111"; g.beginPath(); g.arc(-3, -1, 2.6, 0, 7); g.arc(8, -1, 2.6, 0, 7); g.fill(); g.fillStyle = "#f08a1c"; g.beginPath(); g.moveTo(0, 5); g.lineTo(13, 9); g.lineTo(0, 13); g.fill(); g.restore(); };
      const pigD = (x, y, k) => { g.fillStyle = "#6bb536"; g.beginPath(); g.arc(x + 30, y + 32, 21, 0, 7); g.fill(); g.fillStyle = "#9bd86a"; g.beginPath(); g.ellipse(x + 30, y + 37, 10, 7, 0, 0, 7); g.fill(); g.fillStyle = "#2c5512"; g.beginPath(); g.arc(x + 26, y + 37, 2.4, 0, 7); g.arc(x + 34, y + 37, 2.4, 0, 7); g.arc(x + 20, y + 25, 3, 0, 7); g.arc(x + 40, y + 25, 3, 0, 7); g.fill(); if (k) { g.fillStyle = "#f4c20d"; g.beginPath(); g.moveTo(x + 17, y + 14); g.lineTo(x + 17, y + 2); g.lineTo(x + 24, y + 8); g.lineTo(x + 30, y + 1); g.lineTo(x + 36, y + 8); g.lineTo(x + 43, y + 2); g.lineTo(x + 43, y + 14); g.fill(); } };
      function draw() {
        g.fillStyle = "#99aadd"; g.fillRect(0, 0, 480, 480); g.fillStyle = "#ffdd66"; g.fillRect(0, 300, 60, 180); if (s.lv === 2) g.fillRect(60, 420, 120, 60);
        s.wood.forEach(w => { if (gone(w)) return; g.fillStyle = "#a8672f"; g.fillRect(w[0], w[1], 60, 60); g.strokeStyle = "#7a4519"; g.lineWidth = 3; g.beginPath(); for (const d of [15, 30, 45]) { g.moveTo(w[0] + 4, w[1] + d); g.lineTo(w[0] + 56, w[1] + d); } g.stroke(); });
        s.minion.forEach(p => gone(p) || pigD(p[0], p[1])); if (s.king && !gone(s.king)) pigD(s.king[0], s.king[1], true);
        s.old.forEach(b => bird(b[0], b[1], b[2], .35)); if (s.st !== "win" && s.st !== "lose" && (s.st === "fly" || s.left[s.bird])) bird(s.bird, s.x, s.y);
        g.fillStyle = "#fff"; for (let k = 0; k <= 8; k++) { const p = Math.min(476, Math.max(0, k * 60 - 2)); g.fillRect(p, 0, 4, 480); g.fillRect(0, p, 480, 4); }
        $("g-t").textContent = say(); $("g-peak").textContent = s.peak; for (const b of ["red", "chuck", "bomb"]) { const k = document.querySelector(`[data-bird=${b}]`); k.setAttribute("aria-pressed", s.bird === b); k.querySelector("span").textContent = s.left[b]; k.disabled = !s.left[b]; }
        document.querySelectorAll("[data-lv]").forEach(b => b.setAttribute("aria-pressed", +b.dataset.lv === s.lv)); document.querySelectorAll("[data-l2]").forEach(b => b.hidden = s.lv !== 2); $("g-dir").textContent = s.dir === "h" ? "Yellow flies: across" : "Yellow flies: up";
      }
      document.querySelectorAll("[data-act]").forEach(b => b.onclick = () => go(b.dataset.act)); document.querySelectorAll("[data-lv]").forEach(b => b.onclick = () => start(+b.dataset.lv)); on("g-re", "click", () => start(s.lv));
      document.querySelectorAll("[data-bird]").forEach(b => b.onclick = () => { if (s.st === "set") { s.bird = b.dataset.bird; s.x = 0; s.y = 420; draw(); } });
      cv.addEventListener("keydown", e => { const a = { ArrowUp: "up", ArrowDown: "down", ArrowLeft: "less", ArrowRight: "more", " ": "shoot" }[e.key]; if (a) { e.preventDefault(); go(a); } });
      start(1); window.__game = { get s() { return s; }, go, start };
    }
  };
  document.querySelectorAll("[data-demo]").forEach(e => demos[e.dataset.demo]());
}
