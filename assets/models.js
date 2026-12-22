/* Bit-accurate JavaScript models of the RTL. Checked against Icarus Verilog by test/check_models.mjs. */
(function (root) {
  "use strict";
  const M16 = 0xffffn, M129 = (1n << 129n) - 1n;
  const GOLDEN = 0x18f3aa1fa8f3aa1faf190650500cb48f6n;

  /* 209 chip: Cache_BIST_Top.sv, one loop pass per clock edge.
     fault: null | {type:"data", entry, bit} | {type:"match", entry} | {type:"hit1"} */
  function runBist(fault) {
    let lfsr = 0xACE12481, sig = 0n, st = 0, count = 0, misr = false, tpg = false, cmp = false, wa = 0;
    const store = Array(32).fill(0), tag = Array(32).fill(0xffff), line = Array(32).fill(0n);
    let q = { ce: 0, wc: 0, a: 0, wa: 0, d: 0n };
    const trace = [], hitEntries = new Set();
    const pattern = s => {
      let p = BigInt(s >>> 0);
      for (let i = 32; i < 144; i++) if (((s >>> (i % 32)) ^ (s >>> ((i + 7) % 32))) & 1) p |= 1n << BigInt(i);
      return p;
    };
    for (let cyc = 1; cyc < 200; cyc++) {
      const pat = pattern(lfsr), lo = Number(pat & M16);
      const addr = cmp ? ((pat >> 143n) & 1n ? store[Number(pat & 31n)] : lo) : lo;
      let hit = 0, data = 0n, entry = -1;
      if (q.ce && !q.wc) {
        for (let i = 0; i < 32; i++) {
          if (fault && fault.type === "match" && fault.entry === i) continue;
          if (tag[i] === q.a) { hit = 1; data = line[i]; entry = i; break; }
        }
        if (fault && fault.type === "data" && entry === fault.entry) data &= ~(1n << BigInt(fault.bit));
        if (fault && fault.type === "hit1") hit = 1;
      }
      if (st === 3) return { signature: sig, pass: sig === GOLDEN, trace, hitEntries, cycles: cyc };
      const nx = { st, count, misr, tpg, cmp, wa };
      if (st === 0) { nx.st = 1; nx.count = 0; }
      else if (st === 1) { nx.tpg = true; nx.cmp = false; nx.wa = count & 31; nx.count = count === 31 ? 0 : count + 1; if (count === 31) nx.st = 2; }
      else if (st === 2) { nx.tpg = true; nx.cmp = true; nx.count = count + 1; if (count === 52) nx.st = 3; if (count === 1) nx.misr = true; }
      if (misr) {
        const din = (BigInt(hit) << 128n) | data, fb = sig >> 128n;
        sig = ((((sig << 1n) & M129) ^ (fb ? 0b100111n : 0n)) ^ din) & M129;
        trace.push({ hit, entry }); if (hit && entry >= 0) hitEntries.add(entry);
      }
      if (q.ce && q.wc) { tag[q.wa] = q.a; line[q.wa] = q.d; }
      if (!cmp) store[wa] = lo;
      q = { ce: 1, wc: cmp ? 0 : 1, a: addr, wa, d: pat >> 16n };
      if (tpg) lfsr = ((lfsr << 1) | (((lfsr >>> 31) ^ (lfsr >>> 21) ^ (lfsr >>> 1) ^ lfsr) & 1)) >>> 0;
      ({ st, count, misr, tpg, cmp, wa } = nx);
    }
  }

  /* 216A: M216A_TopModule.v. Returns n output samples after reset. */
  function runMash(int4, frac16, n) {
    let e1 = 0, e2 = 0, e3 = 0, c1m = 0, c1q = 0, c2q = 0, c3q = 0, x1q = 0, im = 0, iq = 0;
    const out = new Uint8Array(n), sx = (v, b) => (v & (1 << (b - 1)) ? v - (1 << b) : v);
    for (let k = 0; k < n; k++) {
      const a = e1 + frac16, b = e2 + e1, c = e3 + e2;
      const x0 = ((c >> 16) - c3q) & 3;
      const x1 = (c2q + sx(x0, 2)) & 7;
      const x2 = (x1 - x1q) & 7;
      out[k] = (iq + ((c1q + sx(x2, 3)) & 15)) & 15;
      c1q = c1m; c1m = a >> 16; c2q = b >> 16; c3q = c >> 16; x1q = x1; iq = im; im = int4;
      e1 = a & 0xffff; e2 = b & 0xffff; e3 = c & 0xffff;
    }
    return out;
  }

  /* Power spectrum in dB: Hann window, radix-2 FFT, segments averaged. */
  function psd(x, N) {
    const seg = Math.floor(x.length / N), P = new Float64Array(N / 2);
    let mean = 0; for (const v of x) mean += v; mean /= x.length;
    for (let s = 0; s < seg; s++) {
      const re = new Float64Array(N), im = new Float64Array(N);
      for (let i = 0; i < N; i++) re[i] = (x[s * N + i] - mean) * (0.5 - 0.5 * Math.cos((2 * Math.PI * i) / N));
      for (let i = 1, j = 0; i < N; i++) { let b = N >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { const t = re[i]; re[i] = re[j]; re[j] = t; } }
      for (let L = 2; L <= N; L <<= 1) for (let i = 0; i < N; i += L) for (let k = 0; k < L / 2; k++) {
        const w = (-2 * Math.PI * k) / L, c = Math.cos(w), d = Math.sin(w), p = i + k, q = p + L / 2;
        const tr = re[q] * c - im[q] * d, ti = re[q] * d + im[q] * c;
        re[q] = re[p] - tr; im[q] = im[p] - ti; re[p] += tr; im[p] += ti;
      }
      for (let i = 0; i < N / 2; i++) P[i] += (re[i] ** 2 + im[i] ** 2) / seg;
    }
    return P;
  }

  /* 201C: MX block format. One shared power-of-two scale for 32 weights. */
  const roundEven = v => { const f = Math.floor(v), d = v - f; return d < 0.5 ? f : d > 0.5 ? f + 1 : f % 2 ? f + 1 : f; };
  const clamp = (v, m) => Math.max(-m, Math.min(m, v));
  function mxBlock(w) {
    const e = Math.floor(Math.log2(Math.max(...w.map(Math.abs)))), X = 2 ** e;
    const q8 = w.map(v => clamp(roundEven((v / X) * 64), 127)), q4 = q8.map(q => clamp(roundEven(q / 16), 7));
    return { X, q8, q4, r8: q8.map(q => (X * q) / 64), r4: q4.map(q => (X * q) / 4) };
  }

  /* NCU HW2: multiply by table lookup, xy = ((x+y)^2 - (x-y)^2) / 4 */
  const quarterSquare = (x, y) => { const s = x + y, d = Math.abs(x - y); return { s, d, s2: s * s, d2: d * d, z: (s * s - d * d) / 4 }; };

  /* AXI4: split a request so that no burst crosses a 4 KB page. addr must be aligned to size (bytes per transfer). */
  const axiSplit = (addr, beats, size) => { const o = []; while (beats) { const n = Math.min(beats, (4096 - addr % 4096) / size); o.push({ addr, beats: n }); addr += n * size; beats -= n; } return o; };

  /* DNN report: the worked examples for standard and depthwise convolution. */
  const G = [[1, 2, 1, 3], [0, 1, 0, 1], [3, 2, 0, 1], [0, 1, 1, 1]], B = [[3, 2, 1, 0], [0, 1, 1, 0], [2, 1, 0, 1], [3, 0, 2, 1]], Y = Array.from({ length: 4 }, () => [1, 1, 1, 1]), K = [[3, 1], [2, 0]];
  const CONV = { std: { i: [G, B, Y], k: [K, K, [[7, 6], [5, 4]]] }, dw: { i: [G], k: [K] } };
  const convAt = (e, r, c) => e.i.map((I, n) => e.k[n].flatMap((row, y) => row.map((w, x) => [I[r + y][c + x], w])));
  const convOut = e => { const n = 5 - e.k[0].length; return Array.from({ length: n }, (_, r) => Array.from({ length: n }, (_, c) => convAt(e, r, c).flat().reduce((s, [a, b]) => s + a * b, 0))); };

  /* Tetris engine: tetris.v. A field is 16 rows of 6 bits, row 0 at the bottom. PIECES lists the cells as [column, row]. */
  const PIECES = [[[0, 0], [1, 0], [0, 1], [1, 1]], [[0, 0], [0, 1], [0, 2], [0, 3]], [[0, 0], [1, 0], [2, 0], [3, 0]], [[0, 2], [1, 2], [1, 1], [1, 0]],
    [[0, 0], [0, 1], [1, 1], [2, 1]], [[0, 0], [1, 0], [0, 1], [0, 2]], [[0, 1], [0, 2], [1, 1], [1, 0]], [[0, 0], [1, 0], [1, 1], [2, 1]]];
  const tetWidth = k => 1 + Math.max(...PIECES[k].map(c => c[0]));
  const tetDrop = (F, k, x) => {
    const cols = Array.from({ length: tetWidth(k) }, (_, i) => { let h = 0; for (let y = 0; y < 12; y++) if (F[y][x + i]) h = y + 1; const gap = Math.min(...PIECES[k].filter(c => c[0] === i).map(c => c[1])); return { col: x + i, h, gap, need: Math.max(0, h - gap) }; });
    const row = Math.max(...cols.map(c => c.need)), placed = F.map(r => r.slice()); for (const [i, j] of PIECES[k]) placed[row + j][x + i] = 1;
    const keep = placed.filter(r => !r.every(Boolean)), lines = 16 - keep.length; while (keep.length < 16) keep.push([0, 0, 0, 0, 0, 0]);
    return { cols, row, placed, lines, field: keep, fail: keep.slice(12).some(r => r.some(Boolean)) };
  };

  root.Models = { PIECES, tetWidth, tetDrop, axiSplit, CONV, convAt, convOut, GOLDEN, runBist, runMash, psd, mxBlock, quarterSquare };
})(typeof window === "undefined" ? globalThis : window);
