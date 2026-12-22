// node test/check_models.mjs
// Compares the browser models with values taken from the original RTL in Icarus Verilog 12.
import fs from "node:fs"; import vm from "node:vm"; import assert from "node:assert/strict";
const dir = new URL("..", import.meta.url);
vm.runInThisContext(fs.readFileSync(new URL("assets/models.js", dir), "utf8"));
const M = globalThis.Models;

// Cache self-test: signature, number of compares, and which entries they reach.
const good = M.runBist(null);
assert(good.pass); assert.equal(good.signature, M.GOLDEN); assert.equal(good.trace.length, 51);
assert.equal(good.trace.filter(t => t.hit).length, 29);
const unread = [0, 1, 3, 6, 7, 9, 10, 12, 13, 16, 17, 19, 20, 21];   // same list as fault injection in the RTL
assert.deepEqual([...Array(32).keys()].filter(i => !good.hitEntries.has(i)), unread);
for (let e = 0; e < 32; e++) assert.equal(M.runBist({ type: "match", entry: e }).pass, unread.includes(e));
assert(!M.runBist({ type: "hit1" }).pass);

// MASH 1-1-1: output sequence for 8 + 32000/65536.
const ref = JSON.parse(fs.readFileSync(new URL("test/mash_rtl.json", dir), "utf8")), out = M.runMash(8, 32000, 700);
assert([0, 1, 2, 3, 4].some(s => ref.every((v, i) => out[i + s] === v)), "MASH sequence differs from the RTL");

// Quarter-square multiplier: every pair of 8-bit inputs.
for (let x = 0; x < 256; x++) for (let y = 0; y < 256; y++) assert.equal(M.quarterSquare(x, y).z, x * y);
// AXI4 split: no burst crosses a 4 KB page, and nothing is lost.
for (const size of [4, 8, 16, 32]) for (let a = 0; a < 8192; a += 64) for (const n of [1, 7, 64, 129, 256]) {
  const r = M.axiSplit(a, n, size); let next = a;
  for (const b of r) { assert.equal(b.addr, next); assert.equal(Math.floor(b.addr / 4096), Math.floor((b.addr + b.beats * size - 1) / 4096)); next += b.beats * size; }
  assert.equal(next, a + n * size);
}

// DNN accelerator: output grids printed in the project report.
assert.deepEqual(M.convOut(M.CONV.std), [[38, 40, 33], [34, 35, 26], [46, 33, 30]]);
assert.deepEqual(M.convOut(M.CONV.dw), [[5, 9, 6], [7, 7, 1], [11, 8, 3]]);
// Tetris engine: 60 games run through tetris.v in Icarus Verilog, [piece, column, score, fail, last, field].
for (const game of JSON.parse(fs.readFileSync(new URL("test/tetris_rtl.json", dir), "utf8"))) {
  let F = Array.from({ length: 16 }, () => [0, 0, 0, 0, 0, 0]), score = 0;
  game.forEach(([k, x, s, fail, last, hex], i) => {
    const r = M.tetDrop(F, k, x); F = r.field; score += r.lines;
    assert.deepEqual([score, +r.fail, +(r.fail || i === 15)], [s, fail, last]);
    if (last) assert.equal(F.slice(0, 12).reduceRight((v, row) => row.reduceRight((w, b) => w * 2n + BigInt(b), v), 0n), BigInt("0x" + hex));
  });
}
console.log("all model checks pass");
