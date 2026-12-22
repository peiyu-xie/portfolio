// Prints the averaged output spectrum of the RTL-accurate modulator model, used as the MASH page artwork.
import fs from "fs"; import vm from "vm";
vm.runInThisContext(fs.readFileSync(new URL("../assets/models.js", import.meta.url), "utf8"));
const N = 4096, x = globalThis.Models.runMash(5, 24563, N * 16 + 64).slice(64), P = globalThis.Models.psd(x, N), o = [];
for (let k = 3; k < N / 2;) { const e = Math.max(k + 1, Math.floor(k * 1.045)); let s = 0, n = 0; for (let j = k; j < e && j < N / 2; j++) { s += P[j]; n++; } o.push([+Math.log10((k + e) / 2).toFixed(3), +(10 * Math.log10(s / n)).toFixed(1)]); k = e; }
console.log(JSON.stringify(o));
