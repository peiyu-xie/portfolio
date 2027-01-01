flow = diagram(1080, 250, [
    ("b", 10, 60, 150, 64, "Settings", "pattern, length, range"), ("a", "M160 92H218"), ("b", 220, 60, 200, 64, "Transaction generator", "addresses and lengths", "k"), ("a", "M420 92H478"),
    ("b", 480, 60, 150, 64, "AXI4 master", "handshakes", "k"), ("a", "M630 92H698"), ("b", 700, 60, 160, 64, "Interconnect", "under test"), ("a", "M860 92H918"), ("b", 920, 60, 150, 64, "Memory", ""),
    ("b", 480, 170, 150, 60, "Measurement", "bandwidth, latency", "k"), ("a", "M555 124V168"),
], "Settings drive a transaction generator and AXI4 master, which sends traffic through the interconnect to memory and measures it", "m8")
BODY = f"""
<section><div class="wrap"><div class="head"><h2>System architecture</h2><p>Configurable access patterns support repeatable interconnect measurements.</p></div>{flow}</div></section>

<section class="demo" id="demo" data-demo="axi"><div class="wrap"><div class="head"><h2>AXI4 burst boundary model</h2><p>Illustrative public AXI4 model: adjust the address, length and transfer size to inspect 4 KB boundary splitting.</p></div>
<div class="ctl"><label for="a-ad"><span>Start address: <strong id="a-adv"></strong></span><input id="a-ad" type="range" min="0" max="8128" step="64" value="3776"></label><label for="a-ln"><span>Length: <strong id="a-lnv"></strong> transfers</span><input id="a-ln" type="range" min="1" max="256" step="1" value="96"></label><label for="a-sz">Bytes per transfer<select id="a-sz"><option>4</option><option selected>8</option><option>16</option><option>32</option></select></label></div>
<div id="a-map" class="pages"></div><p class="out" id="a-t" aria-live="polite"></p><div class="tbl"><table id="a-tb"></table></div>

<h2 style="margin-top:56px">Outstanding transactions and throughput</h2><p>Illustrative model of bus utilization versus transaction count and memory latency.</p>
<div class="ctl" style="margin-top:20px"><label for="a-ot"><span>Requests in flight: <strong id="a-otv"></strong></span><input id="a-ot" type="range" min="1" max="32" step="1" value="4"></label><label for="a-la"><span>Memory latency: <strong id="a-lav"></strong> cycles</span><input id="a-la" type="range" min="20" max="400" step="10" value="200"></label></div>
<p class="out" id="a-bt" aria-live="polite"></p><div class="chart" id="a-ch"></div><p style="font-size:15px">A simple model with bursts of 16 transfers. The numbers are for illustration and are not MediaTek data.</p></div></section>

<section><div class="wrap"><h2>Verification challenges</h2><ul class="plain"><li>Verify address, length and burst-boundary constraints across configurations.</li><li>Check handshake correctness and transaction throughput in RTL simulation using waveforms.</li><li>Report traffic pattern, burst length and outstanding transactions alongside bandwidth.</li></ul>
<p>The implementation and MediaTek measurements are confidential. The demonstrations use only public AXI4 concepts.</p></div></section>"""
