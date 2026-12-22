flow = diagram(1080, 250, [
    ("b", 10, 60, 150, 64, "Settings", "pattern, length, range"), ("a", "M160 92H218"), ("b", 220, 60, 200, 64, "Transaction generator", "addresses and lengths", "k"), ("a", "M420 92H478"),
    ("b", 480, 60, 150, 64, "AXI4 master", "handshakes", "k"), ("a", "M630 92H698"), ("b", 700, 60, 160, 64, "Interconnect", "under test"), ("a", "M860 92H918"), ("b", 920, 60, 150, 64, "Memory", ""),
    ("b", 480, 170, 150, 60, "Measurement", "bandwidth, latency", "k"), ("a", "M555 124V168"),
], "Settings drive a transaction generator and AXI4 master, which sends traffic through the interconnect to memory and measures it", "m8")
BODY = f"""
<section><div class="wrap two"><div><h2>In 30 seconds</h2><p class="lead">Many blocks on a chip share one path to memory. To learn how much traffic that path can carry, you need a source whose behavior you control completely.</p><p>I designed that source: a block that issues reads and writes over AXI4, the standard on-chip bus. You choose the pattern, and it helps you measure bandwidth and latency.</p></div>
<div><h2>What I did</h2><ul class="plain"><li>Designed the traffic generator in Verilog for the External Memory Interface (EMI) group.</li><li>Built the logic that issues random, sequential and burst traffic, with adjustable address ranges and transfer lengths.</li><li>Verified protocol compliance, handshakes and throughput in RTL simulation, and debugged from waveforms.</li></ul></div></div></section>

<section><div class="wrap"><div class="head"><h2>Where it sits</h2><p>A real processor sends whatever its software happens to need. A generator sends the same traffic every time, so two measurements can be compared.</p></div>{flow}</div></section>

<section class="demo" id="demo" data-demo="axi"><div class="wrap"><div class="head"><h2>An AXI4 rule every generator must obey</h2><p>One burst may not cross a 4 KB address boundary. A request that would cross has to be split. Move the start address and watch where the cuts fall.</p></div>
<div class="ctl"><label for="a-ad"><span>Start address: <strong id="a-adv"></strong></span><input id="a-ad" type="range" min="0" max="8128" step="64" value="3776"></label><label for="a-ln"><span>Length: <strong id="a-lnv"></strong> transfers</span><input id="a-ln" type="range" min="1" max="256" step="1" value="96"></label><label for="a-sz">Bytes per transfer<select id="a-sz"><option>4</option><option selected>8</option><option>16</option><option>32</option></select></label></div>
<div id="a-map" class="pages"></div><p class="out" id="a-t" aria-live="polite"></p><div class="tbl"><table id="a-tb"></table></div>

<h2 style="margin-top:56px">Why one request at a time is slow</h2><p>Memory takes a while to answer. A generator that waits for each answer leaves the bus empty. Allow more requests in flight and bandwidth rises, until the bus itself is full.</p>
<div class="ctl" style="margin-top:20px"><label for="a-ot"><span>Requests in flight: <strong id="a-otv"></strong></span><input id="a-ot" type="range" min="1" max="32" step="1" value="4"></label><label for="a-la"><span>Memory latency: <strong id="a-lav"></strong> cycles</span><input id="a-la" type="range" min="20" max="400" step="10" value="200"></label></div>
<p class="out" id="a-bt" aria-live="polite"></p><div class="chart" id="a-ch"></div><p style="font-size:15px">A simple model with bursts of 16 transfers. The numbers are for illustration and are not MediaTek data.</p></div></section>

<section><div class="wrap"><h2>What makes this kind of block hard</h2><ul class="plain"><li><strong>The rules meet at the edges.</strong> The 4 KB rule is one sentence in the specification. The work is in what happens when it meets every other setting.</li><li><strong>The tool itself has to be right.</strong> A bug in the generator looks like a bug in whatever it is testing.</li><li><strong>A number needs its conditions.</strong> Bandwidth means little without the pattern, the burst length and the number of requests in flight.</li></ul>
<p>The design belongs to MediaTek, so this page stays at the level of my resume. The demos use only the public AXI4 rules.</p></div></section>"""
