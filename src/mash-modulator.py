arch = diagram(1080, 330, [
    ("b", 10, 40, 130, 60, "Fraction", "16 bits"), ("b", 200, 40, 170, 60, "Accumulator 1", "16-bit adder", "k"), ("b", 450, 40, 170, 60, "Accumulator 2", "16-bit adder", "k"), ("b", 700, 40, 170, 60, "Accumulator 3", "16-bit adder", "k"),
    ("a", "M140 70H198"), ("a", "M370 70H448"), ("a", "M620 70H698"), ("t", 409, 58, "error", "middle"), ("t", 659, 58, "error", "middle"),
    ("b", 200, 175, 670, 60, "Noise cancellation: delays and small adders", "D² c1 + D (1 − D) c2 + (1 − D)² c3, where D is one clock of delay"),
    ("a", "M285 100V173"), ("a", "M535 100V173"), ("a", "M785 100V173"), ("t", 295, 142, "carry 1"), ("t", 545, 142, "carry 2"), ("t", 795, 142, "carry 3"),
    ("b", 930, 175, 140, 60, "4-bit adder", ""), ("a", "M870 205H928"), ("b", 10, 262, 130, 56, "Integer", "4 bits"), ("a", "M140 290H1000V237"), ("a", "M1000 175V132"), ("t", 1000, 122, "divide ratio", "middle"),
], "Three cascaded accumulators whose carries are recombined and added to the integer part", "m2")
T = [("8 + 32000/65536", "8.4883", "8.4883"), ("3 + 0/65536", "3.0000", "3.0000"), ("11 + 65535/65536", "12.0000", "12.0000"), ("5 + 24563/65536", "5.3748", "5.3750"), ("7 + 1243/65536", "7.0190", "7.0195")]
BODY = f"""
<section><div class="wrap"><div class="head"><h2>MASH architecture and noise cancellation</h2><p>An accumulator overflows at a rate set by the fraction, and what is left in it is the error. The next stage takes that error as its input. Combining the three carries cancels the first two errors and leaves only the third, shaped by three differentiations.</p></div>{arch}</div></section>

<section class="demo" id="demo" data-demo="mash"><div class="wrap"><div class="head"><h2>Set a fraction and watch the noise move</h2><p>The model reproduces the Verilog bit for bit. Change the ratio, then look at the output sequence, its average and its spectrum.</p></div>
<div class="ctl"><label for="m-int">Integer part<select id="m-int"><option>4</option><option selected>5</option><option>7</option><option>8</option><option>11</option></select></label><label for="m-frac"><span>Fraction: <strong id="m-fv"></strong> of 65,536</span><input id="m-frac" type="range" min="0" max="65535" step="1" value="24563"></label></div>
<p class="out" id="m-out" aria-live="polite"></p>
<h3 style="margin:20px 0 10px">First 96 divide ratios</h3><div id="m-seq" style="display:grid;grid-template-columns:repeat(96,minmax(0,1fr));gap:1px;height:110px;border-bottom:1px solid var(--ink)"></div><p style="font-size:15px;margin-top:8px">Gray bars are the two integers around the target. Blue bars are the excursions that shape the noise.</p>
<h3 style="margin:24px 0 6px">Output spectrum</h3><div class="chart" id="m-psd"></div><p style="font-size:15px">Short periodic sequences (e.g. fraction 32,768) produce discrete tones. This implementation does not use input dither.</p></div></section>

<section><div class="wrap two even"><div><h2>Critical path and timing</h2><p>The slowest path starts in the second stage's register and ripples through all 16 bits of the third adder. It then passes through the cancellation logic to the output pin: 0.95 ns in total, of which the adder takes 0.58 ns.</p><p>The three adders are a third of the area. A faster adder would be the first thing to change for a higher clock. Registering the output would also free the 0.6 ns now reserved for whatever comes after it.</p></div>
<div>{bars([("16-bit adder, stage 3", .58, "0.58 ns"), ("Noise cancellation to output", .24, "0.24 ns"), ("Clock to adder input", .13, "0.13 ns")], (0,))}<p style="font-size:15px;color:var(--soft)">Where the 0.95 ns goes, slow corner (0.72 V, 125 °C). The rest of the 2 ns period is 0.6 ns output delay, 0.1 ns uncertainty and 0.35 ns slack.</p></div></div></section>

<section><div class="wrap two"><div><h2>Fractional ratio verification</h2><p>Five control words, each averaged over 512 cycles in RTL simulation. The remaining difference is the limit of a 512-sample average, not an error in the design.</p></div><div class="tbl"><table><thead><tr><th>Programmed ratio</th><th class="n">Exact</th><th class="n">Simulated</th></tr></thead><tbody>{"".join(f'<tr><td>{a}</td><td class="n">{b}</td><td class="n">{c}</td></tr>' for a, b, c in T)}</tbody></table></div></div></section>

"""
