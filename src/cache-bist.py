arch = diagram(1080, 330, [
    ("g", 300, 10, 640, 300, "Cache_BIST_Top"),
    ("b", 10, 120, 110, 70, "16-bit bus", "bidirectional"),
    ("b", 160, 70, 110, 70, "S2P", "10 words in"), ("b", 160, 180, 110, 70, "P2S", "8 words out"),
    ("b", 330, 200, 130, 70, "LFSR", "32 to 144 bits", "k"), ("b", 330, 70, 60, 90, "Mux", ""),
    ("b", 500, 60, 190, 110, "Cache", "32 x (16-bit tag + 128-bit line)"),
    ("b", 760, 70, 150, 90, "MISR", "129-bit signature", "k"), ("b", 540, 210, 200, 70, "BIST controller", "compares with golden", "k"),
    ("b", 970, 80, 100, 46, "Hit", ""), ("b", 970, 215, 100, 60, "DONE, PASS", ""),
    ("a", "M120 140H140V105H158"), ("a", "M158 215H140V170H122"), ("a", "M270 105H328"), ("a", "M360 200V162"), ("a", "M390 115H498"),
    ("a", "M690 115H758"), ("a", "M595 170V188H215V178"), ("a", "M725 115V40H955V103H968"), ("a", "M835 160V245H742"), ("a", "M640 280V296H940V245H968"),
], "Block diagram: bus, serial converters, input multiplexer, cache, LFSR, MISR and BIST controller", "m1")
# route the read-back line to P2S rather than through S2P
arch = arch.replace("M595 170V188H215V178", "M595 170V186H290V215H272")

F = ["0.99", "5.21", "10.4", "20.8", "31.3", "62.5", "90.9", "98.8", "100", "111", "125"]
R = {"1.98 V": "xxPPPxPPPPP", "1.80 V": "PPPPPPPPPPP", "1.70 V": "xxPPPPPPPPP", "1.62 V": "xxPPPxPPPPP"}
shmoo = '<div class="tbl shmoo"><table><thead><tr><th>Supply</th>' + "".join(f"<th>{f}</th>" for f in F) + "</tr></thead><tbody>" + "".join(
    f"<tr><th>{v}</th>" + "".join('<td class="p">Pass</td>' if c == "P" else '<td class="x">–</td>' for c in r) + "</tr>" for v, r in R.items()) + "</tbody></table></div>"

BODY = nums([("≥125 MHz", "self-test on silicon, 1.62 to 1.98 V"), ("0 of 600", "self-test failures at 98.8, 100 and 111 MHz"), ("26 pads", "carry a 160-bit write frame"), ("0.50 mm²", "digital core, 10,838 cells")]) + f"""
<section><div class="wrap two"><div><h2>In 30 seconds</h2>
<p class="lead">A fully associative cache compares an address with every stored tag at once. That makes it fast, and hard to test from outside. So the chip tests itself: it generates patterns, compresses 51 responses into one 129-bit signature, and reports pass or fail on one pin.</p>
<p>It was signed off for 100 MHz with one known weak spot at the I/O. On the bench the self-test passed at every frequency we could generate, up to 125 MHz.</p></div>
<div><h2>Who did what</h2><ul class="plain"><li><strong>Me:</strong> RTL design and synthesis.</li><li><strong>Shu-Wei Chen:</strong> test PCB design and soldering.</li><li><strong>Both of us:</strong> place and route, and silicon testing.</li></ul></div></div></section>

<section><div class="wrap"><div class="head"><h2>The self-test goes around the bus</h2><p>The pad frame leaves 26 signal pads, so a 16-bit bus shifts in a frame of address, entry number and data. The self-test skips that bus and drives the cache core directly. If the bus test fails while the self-test passes, the bus is the first place to look.</p></div>{arch}
<div class="two even" style="margin-top:32px"><div><h3>Software picks the entry to replace</h3><p>There is no replacement policy on the chip. Each write names one of 32 entries. A compare returns the lowest-numbered match and its 128-bit line in one access.</p></div><div><h3>Hit goes into the signature too</h3><p>The signature covers the hit flag and all 128 data bits. If only the data were compressed, a broken comparator on a zero line could pass unseen.</p></div></div></div></section>

<section class="demo" id="demo" data-demo="bist"><div class="wrap"><div class="head"><h2>Run the chip's self-test, then break it</h2><p>This is a cycle-accurate model of the RTL running in your browser. With no fault it produces the same signature that is hard-coded in the silicon.</p></div>
<div class="ctl"><label for="b-type">Fault<select id="b-type"><option value="none">No fault</option><option value="data">Data bit 24 stuck at 0</option><option value="match">Tag comparator never matches</option><option value="hit1">Hit output stuck at 1</option></select></label><label for="b-entry">In which entry<select id="b-entry"></select></label></div>
<p class="out" id="b-out" aria-live="polite"></p>
<p>Signature <code id="b-sig"></code><br>Expected <code id="b-gold"></code></p>
<h3 style="margin:24px 0 10px">51 compares, in order</h3><div class="cells c51" id="b-cmp"></div><p style="font-size:15px;margin-top:8px">Blue is a hit, gray is a miss. An orange outline marks a result the fault changed.</p>
<h3 style="margin:24px 0 10px">32 cache entries</h3><div class="cells c32" id="b-ent"></div><p style="font-size:15px;margin-top:8px">Blue entries are read during the compare phase. A fault in a gray entry goes unnoticed.</p></div></section>

<section><div class="wrap"><div class="head"><h2>It passed at every supply and frequency we tested</h2><p>Self-test results by supply voltage and clock frequency in MHz, 20 runs or more per point at room temperature. A dash means not measured.</p></div>{shmoo}
<div class="two even" style="margin-top:36px"><div><h3>Did it really run at 125 MHz?</h3><p>A chip that misses clock edges would still pass, only later. So the tester counts its own clocks until the chip reports done. The count stayed at 89 to 92. Missing every other edge would have given about 176.</p></div><div><h3>The bus is slower, and that is the board</h3><p>Random writes and read-backs over the 16-bit bus passed up to 31.25 MHz. At 62.5 MHz the jumper wires corrupt bits in flight. I report the two limits separately because different things set them.</p></div></div></div></section>

<section><div class="wrap two even"><div><h2>Sign-off: −0.373 ns, and why we still taped out</h2><p>Three paths missed setup at the slow corner with a 10 ns clock and 2 ns of uncertainty. All three cross the chip boundary, where the external delays were our own cautious guesses. Every internal register-to-register path met timing, the worst by 38 ps. Hold was clean.</p><p>None of them limits the self-test. Two start at the mode pin, which stays still during a test. The third ends at the Hit output pin, while the self-test captures Hit inside the chip on a path that met timing.</p></div>
<div>{bars([("Cache storage and compare", 80.3, "80.3%"), ("Self-test mux and address store", 8.6, "8.6%"), ("Serial converters", 6.4, "6.4%"), ("MISR, LFSR, controller", 4.2, "4.2%")], (0,))}<p style="font-size:15px;color:var(--soft)">Share of the 360,101 µm² synthesized cell area. All 4,608 storage bits are flip-flops.</p></div></div></section>

<section><div class="wrap"><div class="head"><h2>Five bugs, each hiding behind the last</h2><p>We first ran the tester against an FPGA copy of the chip's RTL. The same bitstream and commands then drove the silicon, so a new failure had to come from the board or the die.</p></div>
<div class="log"><div><p>What we saw</p><p>What caused it</p><p>What fixed it</p></div>
<div><p>Written data reads back as zero</p><p>The tester dropped the write enable too early. The cache writes three registers later.</p><p>Hold the enable for several cycles after the load pulse.</p></div>
<div><p>A compare answers with the previous key</p><p>Data and clock left the FPGA on the same edge and raced.</p><p>Forward an inverted clock, giving each input half a period of margin.</p></div>
<div><p>Read-back is always 0xAAAA, the tester's idle value</p><p>The board's level shifters had no direction signal.</p><p>Drive direction from the tester, with a gap so both sides never drive.</p></div>
<div><p>Still 0xAAAA</p><p>The shifter enable was never wired. A debug mode that parks the bus let us find it with a multimeter.</p><p>One jumper wire.</p></div>
<div><p>Above 20 MHz, data arrives one word late</p><p>The round trip across the board exceeds half a clock period.</p><p>A programmable read delay, calibrated at each frequency.</p></div></div>
<div class="pair" style="margin-top:36px"><figure><img src="{up}assets/img/bench-tester.webp" width="1000" height="1333" loading="lazy" alt="Pink PYNQ-Z2 FPGA board with a bundle of jumper wires leading to the test board"><figcaption>The tester: a PYNQ-Z2 FPGA board. Its state machine runs on the chip's own clock, so every bus cycle is exact at any frequency.</figcaption></figure><figure><img src="{up}assets/img/bench-pcb.webp" width="1000" height="1333" loading="lazy" alt="Green custom test board carrying the chip, connected with jumper wires"><figcaption>The chip on the board Shu-Wei Chen designed, which shifts between 1.8 V and 3.3 V.</figcaption></figure></div></div></section>

<section><div class="wrap"><h2>What I would change</h2><ul class="plain"><li><strong>Register the Hit output.</strong> One flip-flop removes the only real setup violation.</li><li><strong>Read every entry in self-test.</strong> The 51 compares land on 18 of the 32 entries. Walking through all the stored tags would close that gap.</li><li><strong>Add a valid bit.</strong> After reset, address 0xFFFF hits every entry that has not been written.</li><li><strong>Make the signature readable.</strong> Then a failure can be diagnosed, not only detected.</li></ul></div></section>"""
