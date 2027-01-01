"""Build the portfolio: python build.py

Page text lives in src/<slug>.py, page facts in PAGES below. Output is plain static HTML.
"""
import hashlib, html, json, pathlib, re, sys
from src.case_overviews import CASE_OVERVIEWS, DETAILED_CASES, COMPACT_OVERVIEWS

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
CSS_VERSION = hashlib.sha256((ROOT / "assets/style.css").read_bytes()).hexdigest()[:12]
HOME_JS_VERSION = hashlib.sha256((ROOT / "assets/home.js").read_bytes()).hexdigest()[:12]
SITE_JS_VERSION = hashlib.sha256((ROOT / "assets/site.js").read_bytes()).hexdigest()[:12]
GH = "https://github.com/peiyu-xie/"
LI = "https://www.linkedin.com/in/peiyu-xie"
FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..110,400..700&family=IBM+Plex+Sans:wght@500;600;700&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono&display=swap" rel="stylesheet">')

# slug, title, one line, card line, card number, meta, field colour, text colour, public repo or None, demo?
PAGES = [
    dict(slug="axi-traffic", work=True, title="Traffic on demand for a memory interconnect", short="MediaTek: AXI4 traffic generator",
         line="A configurable AXI4 master in Verilog that imitates memory access patterns, so that interconnect bandwidth and latency can be measured.",
         card="A bus master whose traffic you control, for measuring bandwidth and latency.", num="Random, sequential and burst traffic in Verilog",
         meta="Digital Design Intern, MediaTek, Hsinchu, Taiwan. June to September 2026.", f="#4a2394", o="#fff", repo=None, demo="axi", note=""),
    dict(slug="test-automation", work=True, title="Motor-drive tests that run overnight", short="Delta: test automation",
         line="A Python tool that runs firmware tests from an Excel sheet, checks every reading against its limits and writes the report.",
         card="Firmware tests for motor drives, run from an Excel sheet by Python.", num="About 50% less test time",
         meta="Hardware Intern, Delta Electronics, Industrial Automation Business Group, Taiwan. July 2024 to June 2025.", f="#9fe0c6", o="#10231c", repo=None, demo="bench", note=""),
    dict(slug="cache-bist", title="A cache that tests itself, taped out in 180nm", short="180nm cache tapeout",
         line="A 32-entry fully associative cache with built-in self-test, taken from RTL to a fabricated chip and then measured on a tester we built.",
         card="Fully associative cache with built-in self-test, from RTL to measured silicon.", num="Self-test passes at 125 MHz; the target was 100",
         meta="UCLA tapeout course sequence, 2026. With <span class=nb>Shu-Wei Chen</span>.", f="#3a1c0a", o="#fff", repo="ucla-209-cache-bist", demo="bist"),
    dict(slug="mash-modulator", title="A delta-sigma modulator at 500 MHz in 16nm", short="16nm delta-sigma modulator",
         line="A third-order MASH 1-1-1 modulator that lets a PLL divide by a fraction, synthesized in a 16nm FinFET library.",
         card="Third-order MASH 1-1-1 divider control for a fractional-N PLL.", num="500 MHz, 173 µm²",
         meta="UCLA M216A, Design of VLSI Circuits and Systems, fall 2025.", f="#2a34c9", o="#fff", repo="ucla-216a-mash111-dsm", demo="mash"),
    dict(slug="ai-on-chip", title="Fewer bits, less memory: three studies in efficient AI", short="Efficient AI on chip",
         line="One set of weights that runs at 8 or 4 bits, a dataflow model of a 4-bit accelerator, and sliding-window attention in an LLM simulator.",
         card="Low-precision training, accelerator dataflow, and LLM attention cost.", num="1.56x faster decode per token (modeled)",
         meta="UCLA EC ENGR 201C, AI on Chip, fall 2026. Attention study with <span class=nb>Chi-yu Chen</span>.", f="#a81c63", o="#fff", repo=None, demo="mx"),
    dict(slug="sdr-link", title="A digital radio link, built one block at a time", short="Software-defined radio link",
         line="From a single tone to OFDM on real ADALM-Pluto radios: pulse shaping, synchronization, channel estimation and equalization in Python.",
         card="Synchronization, equalization and OFDM on real radios, in Python.", num="54% symbol errors, down to zero in the capture",
         meta="UCLA EC ENGR 230B, Digital Communication Systems, spring 2026.", f="#00606e", o="#fff", repo="ucla-230b-sdr-comm-labs", demo=None),
    dict(slug="dnn-accelerator", title="A DNN accelerator that keeps its PEs busy", short="DNN accelerator",
         line="Small SRAMs spread through the array replace one global buffer, so depthwise convolution can use every column of processing elements.",
         card="Distributed SRAM buffers that keep the array busy on depthwise layers.", num="Every column active on depthwise, up from one",
         meta="AIoT Lab, National Central University, Jun 2023 to Jun 2024. With <span class=nb>Shu-yu Chou</span>, advised by Prof. Jin-Fu Li.", f="#b83c0c", o="#fff", repo="cnn-accelerator-distributed-srams", demo="dnn"),
    dict(slug="pll", title="A 3 GHz PLL for a wireline transmitter", short="3 GHz PLL",
         line="A transistor-level charge-pump PLL that supplies the serializer clocks, designed and simulated at 1.8 V.",
         card="Transistor-level charge-pump PLL for a serializer.", num="Locks at 3.03 GHz, spur at −47 dBc",
         meta="UCLA EC ENGR 215E, Signaling and Synchronization, winter 2026. With <span class=nb>Shu-Wei Chen</span>.", f="#ffd21f", o="#17171a", repo=None, demo="pll"),
    dict(slug="ic-lab", title="Tetris, baseball and a snack shop in 16nm", short="IC Lab designs",
         line="Three compact Verilog designs, synthesized in 16nm. The Tetris engine places a piece, clears rows and keeps score in a single clock cycle.",
         card="A Tetris engine, a baseball scorekeeper and a card checker.", num="One Tetris piece per clock cycle",
         meta="Self-study, October 2026. Exercises from the IC Lab course at National Yang Ming Chiao Tung University.", f="#ffb3c9", o="#2a0c18", repo=None, demo="tetris"),
    dict(slug="fpga-game", title="A slingshot game made only of logic gates", short="FPGA slingshot game",
         line="An Angry Birds-style game in Verilog on an Artix-7 FPGA. No processor and no software: state machines, collision logic and a VGA controller.",
         card="Playable on a VGA monitor, with no processor inside.", num="About 780 lines of my own Verilog",
         meta="Digital System Design and Implementation, National Central University, May 2023. Project partner: <span class=nb>Po-lin Chen</span>.", f="#99aadd", o="#14161f", repo="angry-bird-fpga", demo="game"),
    dict(slug="rtl-labs", title="Where the tapeout started: RTL and VLSI labs", short="RTL and VLSI labs",
         line="Eight lab assignments, from LED patterns on an FPGA to a 16nm cache whose next version was fabricated.",
         card="From LED patterns to the cache that became a chip.", num="Eight labs, 180nm to 16nm",
         meta="National Central University. Digital System Design, and VLSI System Design (2025).", f="#0b6b3a", o="#fff", repo=None, demo="labs"),
]


# ---------------------------------------------------------------- artwork
def path(pts):
    return "".join(f"{'L' if i else 'M'}{x:.1f} {y:.1f}" for i, (x, y) in enumerate(pts))


def svg(w, h, body, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">{body}</svg>'


def art(slug, up):
    t = 'font-family="Archivo,Arial,sans-serif" font-size="17" fill="currentColor"'
    if slug == "cache-bist":
        return f'<img src="{up}assets/img/die.webp" width="1400" height="1377" alt="Die photo of the fabricated chip: a square core surrounded by 32 gold bond pads">'
    if slug == "axi-traffic":
        b = "".join(f'<path d="M{10 + 125 * i} 20V300" stroke="currentColor" stroke-width="2" stroke-dasharray="5 6" opacity=".7"/>' for i in range(5))
        for k, (y, parts) in enumerate(((40, [(38, 97), (135, 60)]), (92, [(150, 80)]), (144, [(205, 55), (260, 125), (385, 40)]), (196, [(60, 75), (135, 95)]), (248, [(330, 55), (385, 118)]))):
            for j, (x, w) in enumerate(parts):
                b += f'<rect x="{x + 1}" y="{y}" width="{w - 3}" height="30" fill="{"#ffb84d" if j % 2 else "#fff"}"/>'
        return svg(530, 350, b + f'<text x="10" y="330" {t}>Dashed lines: 4 KB address boundaries</text>', "Five requests drawn as bars along the address range. Each bar is cut wherever it meets a 4 KB boundary")
    if slug == "test-automation":
        b = ""
        for i, (w, ok) in enumerate(((190, 1), (230, 1), (160, 1), (250, 0), (0, 2), (0, 2), (210, 1), (150, 1))):
            y = 12 + i * 40; skip = ok == 2
            b += f'<path d="M10 {y + 34}H520" stroke="currentColor" stroke-width="1.5" opacity=".45"/><text x="14" y="{y + 23}" {t}>{i + 1}</text><rect x="52" y="{y + 9}" width="{w or 200}" height="14" fill="currentColor" opacity="{.18 if skip else .8}"/>'
            b += f'<text x="516" y="{y + 23}" text-anchor="end" font-family="Archivo,Arial,sans-serif" font-size="17" font-weight="700" fill="{"#b3130b" if ok == 0 else "currentColor"}" opacity="{.6 if skip else 1}">{("FAIL", "PASS", "not run")[ok]}</text>'
        return svg(530, 350, b + '<path d="M330 148H400V268H345m9 -7l-10 7l10 7" fill="none" stroke="#b3130b" stroke-width="3"/>', "A test sheet with eight rows. Row four fails, the test jumps to row seven and carries on")
    if slug == "mash-modulator":
        P = json.loads((SRC / "mash.json").read_text()); x0, x1 = P[0][0], P[-1][0]; lo, hi = min(p[1] for p in P), max(p[1] for p in P)
        q = [(10 + (a - x0) / (x1 - x0) * 500, 30 + (hi - b) / (hi - lo) * 330) for a, b in P]
        area = path(q) + "L510 390L10 390Z"
        return svg(520, 440, f'<path d="{area}" fill="#fff" opacity=".16"/><path d="{path(q)}" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/><path d="M10 390H510" stroke="currentColor" stroke-width="2"/><text x="10" y="418" {t}>Low frequency</text><text x="510" y="418" text-anchor="end" {t}>High frequency</text><text x="20" y="70" {t}>Quantization noise</text><text x="20" y="92" {t}>is pushed up here, out of band</text>', "Noise spectrum of the modulator output, rising from low to high frequency")
    if slug == "ai-on-chip":
        def tri(ox, win, name):
            c = "".join(f'<rect x="{ox + 15 * k}" y="{40 + 15 * r}" width="13" height="13" fill="currentColor" opacity="{1 if r - k < win else .17}"/>' for r in range(16) for k in range(r + 1))
            return c + f'<text x="{ox}" y="306" {t}>{name}</text>'
        return svg(530, 325, tri(10, 99, "Global layer: reads everything") + tri(285, 4, "Local layer: last few tokens"), "Two attention patterns. A global layer reads all earlier tokens, a local layer reads only a narrow window")
    if slug == "sdr-link":
        return svg(530, 320, f'<rect x="1" y="1" width="252" height="252" fill="none" stroke="currentColor" stroke-width="2"/><rect x="277" y="1" width="252" height="252" fill="none" stroke="currentColor" stroke-width="2"/><image href="{up}assets/img/art-single.png" x="2" y="2" width="250" height="250"/><image href="{up}assets/img/art-multi.png" x="278" y="2" width="250" height="250"/><text x="0" y="280" {t}>One-tap equalizer</text><text x="0" y="303" {t}>54% symbol errors</text><text x="277" y="280" {t}>Multi-tap equalizer</text><text x="277" y="303" {t}>No symbol errors</text>', "Two measured 16-QAM constellations at 60 MHz sampling: a scattered cloud with a one-tap equalizer and sixteen clean clusters with a multi-tap equalizer")
    if slug == "dnn-accelerator":
        b = ""
        for u in range(2):
            ox = 10 + u * 265
            b += f'<rect x="{ox}" y="10" width="235" height="330" fill="none" stroke="currentColor" stroke-width="2.5"/><rect x="{ox + 70}" y="28" width="95" height="294" fill="currentColor"/><text x="{ox + 117}" y="181" text-anchor="middle" font-family="Archivo,Arial,sans-serif" font-size="19" font-weight="700" fill="var(--f,var(--field))">SRAM</text>'
            for r in range(8):
                y = 28 + r * 37.6
                for x in (ox + 14, ox + 189):
                    b += f'<rect x="{x}" y="{y:.1f}" width="32" height="31" fill="#ffb58f"/>'
                b += f'<path d="M{ox + 70} {y + 15.5:.1f}h-20m5 -5l-6 5l6 5M{ox + 165} {y + 15.5:.1f}h20m-5 -5l6 5l-6 5" fill="none" stroke="currentColor" stroke-width="2"/>'
        return svg(520, 350, b, "Two units of the array, each an SRAM with a column of processing elements on both sides")
    if slug == "pll":
        V = json.loads((SRC / "pll.json").read_text())["V"]; X = lambda a: 50 + a * .46; Y = lambda b: 310 - b * 262
        q = [(X(a), Y(b)) for a, b in V]
        return svg(530, 370, f'<path d="M50 20V310H512" fill="none" stroke="currentColor" stroke-width="2"/><path d="M50 {Y(.895):.0f}H512" stroke="currentColor" stroke-width="1.5" stroke-dasharray="4 6"/><path d="{path(q)}" fill="none" stroke="#d3122a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><text x="42" y="{Y(1) + 6:.0f}" text-anchor="end" {t}>1.0</text><text x="42" y="{Y(.5) + 6:.0f}" text-anchor="end" {t}>0.5</text><text x="42" y="316" text-anchor="end" {t}>0</text><text x="50" y="336" {t}>0</text><text x="{X(500):.0f}" y="336" text-anchor="middle" {t}>500</text><text x="512" y="336" text-anchor="end" {t}>1,000 ns</text><text x="256" y="205" {t}>Control voltage (V) settles</text><text x="256" y="228" {t}>and the loop locks</text>', "Control voltage of the PLL rising from zero, overshooting slightly and settling near 0.9 volts")
    if slug == "ic-lab":
        b = ""
        for y, r in enumerate(("......", "......", "...cc.", "..cc..", "......", "......", "......", "a....b", "aa..bb", "adddb.", "eeeed.", "ffgggh")):
            for x, c in enumerate(r):
                on = c != "."; b += f'<rect x="{x * 34 + 2}" y="{y * 34 + 2}" width="31" height="31" fill="currentColor" opacity="{.07 if not on else 1 if c == "c" else .45}"/>'
        b += '<path d="M85 145V205m-9 -11l9 11l9 -11M119 145V205m-9 -11l9 11l9 -11" fill="none" stroke="currentColor" stroke-width="3"/>'
        return svg(480, 410, f'<g transform="translate(136 0)">{b}</g>', "A Tetris field, six cells wide and twelve high, with a piece about to land")
    if slug == "fpga-game":
        b = '<rect width="480" height="480" fill="#99aadd"/><path d="M0 300h60v120h120v60H0z" fill="#ffdd66"/>'
        for x, y in ((360, 300), (420, 300), (300, 360), (360, 360), (420, 360), (300, 420), (360, 420)):
            b += f'<rect x="{x}" y="{y}" width="60" height="60" fill="#a8672f"/><path d="M{x + 4} {y + 15}h52m-52 15h52m-52 15h52" stroke="#7a4519" stroke-width="3"/>'
        pig = lambda x, y: f'<circle cx="{x + 30}" cy="{y + 32}" r="21" fill="#6bb536"/><ellipse cx="{x + 30}" cy="{y + 37}" rx="10" ry="7" fill="#9bd86a"/><path d="M{x + 26} {y + 37}h.1m8 0h.1M{x + 20} {y + 25}h.1m20 0h.1" stroke="#2c5512" stroke-width="5.5" stroke-linecap="round"/>'
        b += pig(300, 240) + pig(420, 420) + pig(0, 0) + '<path d="M17 14V2l7 6l6-7l6 7l7-6v12z" fill="#f4c20d"/>'
        b += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" opacity=".9"/>' for x, y in ((90, 390), (150, 330), (210, 270)))
        b += '<circle cx="270" cy="212" r="21" fill="#c8202f"/><circle cx="266" cy="208" r="6" fill="#fff"/><circle cx="278" cy="208" r="6" fill="#fff"/><path d="M266 209h.1m12 0h.1" stroke="#111" stroke-width="5" stroke-linecap="round"/><path d="M270 215l13 4l-13 4z" fill="#f08a1c"/>'
        b += "".join(f'<path d="M{k * 60} 0V480M0 {k * 60}H480" stroke="#fff" stroke-width="4"/>' for k in range(9))
        return svg(480, 480, b, "The game screen, redrawn: an eight by eight grid with a red bird in flight, wooden blocks and three green pigs")
    if slug == "rtl-labs":
        b = ""
        for i in range(16):
            y = 24 + i * 19
            seq = [(15 - i, 1)] + ([(17 + (7 - i if i < 8 else i - 8), 1)])
            d, x = f"M66 {y}", 66
            for s, n in sorted(seq):
                a = 66 + s * 17.4
                d += f"H{a:.1f}v-12h17.4v12"
            b += f'<path d="{d}H512" fill="none" stroke="currentColor" stroke-width="2.4"/><text x="54" y="{y + 1}" text-anchor="end" font-family="Archivo,Arial,sans-serif" font-size="13" fill="currentColor">{i + 1}</text>'
        return svg(520, 370, b + f'<text x="66" y="356" {t}>Lab 3: 16 LEDs sweep across, then burst outwards</text>', "Waveforms of sixteen LEDs: one pulse sweeps from LED 16 to LED 1, then two pulses spread outwards from the middle")
    return ""


# ---------------------------------------------------------------- diagrams
def diagram(w, h, items, label, uid):
    """items: ("b",x,y,w,h,title,sub,cls) box | ("a","M..L..") arrow | ("t",x,y,text,anchor) note | ("g",x,y,w,h,title) group"""
    o = [f'<defs><marker id="{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z"/></marker></defs>']
    for it in items:
        if it[0] == "g":
            _, x, y, a, b, s = it
            o.append(f'<rect class="g" x="{x}" y="{y}" width="{a}" height="{b}"/><text class="s" x="{x + 10}" y="{y + 20}">{s}</text>')
        elif it[0] == "a":
            o.append(f'<path d="{it[1]}" marker-end="url(#{uid})"/>')
        elif it[0] == "l":
            o.append(f'<path d="{it[1]}"/>')
        elif it[0] == "t":
            o.append(f'<text class="s" x="{it[1]}" y="{it[2]}" text-anchor="{it[4] if len(it) > 4 else "start"}">{it[3]}</text>')
        else:
            _, x, y, a, b, s, u, *k = it; k = k[0] if k else ""
            o.append(f'<rect class="{k}" x="{x}" y="{y}" width="{a}" height="{b}" rx="3"/><text class="{k}" x="{x + a / 2}" y="{y + b / 2 + (5 if not u else -3)}" text-anchor="middle">{s}</text>')
            if u:
                o.append(f'<text class="s {k}" x="{x + a / 2}" y="{y + b / 2 + 16}" text-anchor="middle">{u}</text>')
    return f'<div class="dg" tabindex="0" role="group" aria-label="{html.escape(label)}">{svg(w, h, "".join(o), label)}</div>'


def bars(rows, hi=()):
    top = max(v for _, v, _ in rows)
    return '<div class="bars">' + "".join(f'<div class="r{" hi" if i in hi else ""}"><span>{n}</span><span class="t"><i style="width:{v / top * 76:.1f}%"></i><b>{s}</b></span></div>' for i, (n, v, s) in enumerate(rows)) + "</div>"


def chart(cfg):
    return f"<div class=\"chart\" data-chart='{html.escape(json.dumps(cfg, ensure_ascii=False), quote=True)}'></div>"


def nums(rows):
    return '<section class="nums"><div class="wrap"><dl>' + "".join(f"<div><dt>{t}</dt><dd>{v}</dd></div>" for v, t in rows) + "</dl></div></section>"


# ---------------------------------------------------------------- pages
# Format displayed titles, not technical prose, values, or HTML attributes.
# Keep standard English title case and the exact spelling of names and units.
_TITLE_TOKEN = re.compile(r"<[^>]+>|&(?:#[0-9]+|#x[0-9a-fA-F]+|[a-zA-Z]+);|[\wµμ]+(?:[’'-][\wµμ]+)*")
_TITLE_MINOR = frozenset("a an the and as at but by for in nor of on or per so to up via vs with yet".split())
_TITLE_UNITS = frozenset("nm ns ps µs μs ms us s mW µW μW mV µV μV dB dBc MHz GHz kHz Hz µm μm".split())
_TITLE_NAMES = frozenset(("Pei-yu", "Shu-Wei", "Chi-yu", "Shu-yu", "AIoT", "MediaTek"))

def title_case(markup):
    words = [m for m in _TITLE_TOKEN.finditer(markup)
             if not m.group().startswith(("<", "&"))]
    if not words:
        return markup
    result, pos = [], 0
    for i, m in enumerate(words):
        word = m.group()
        # Capitalize first/last words, major words, and words after a subtitle separator.
        boundary = i == 0 or i == len(words) - 1 or bool(
            re.search(r"[:|—]\s*$", markup[words[i-1].end():m.start()]))
        if word not in _TITLE_NAMES and word not in _TITLE_UNITS and not word[0].isdigit():
            parts = word.split("-")
            for j, part in enumerate(parts):
                if part and (part.lower() not in _TITLE_MINOR or boundary or len(parts) > 1):
                    parts[j] = part[0].upper() + part[1:]
            word = "-".join(parts)
        result.extend((markup[pos:m.start()], word))
        pos = m.end()
    return "".join(result) + markup[pos:]


def format_headings(body):
    def change(m):
        # The timeline summary contains an entry count, not a title.
        if "timeline-summary" in m.group(1):
            return m.group()
        return m.group(1) + title_case(m.group(3)) + m.group(4)
    return re.sub(r"(<(h[1-6]|summary)\b[^>]*>)(.*?)(</\2>)", change, body, flags=re.S)


def shell(title, desc, body, up, field, on, scripts=""):
    title = title_case(title)
    body = format_headings(body)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta name="theme-color" content="#f8f6f2">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
{FONT}
<link rel="stylesheet" href="{up}assets/style.css?v={CSS_VERSION}">
</head>
<body class="{"home-page" if not up else "project-page"}" style="--field:{field};--on:{on}">
<a class="skip" href="#main">Skip to content</a>
{body}
{scripts}
</body>
</html>
"""


def nav(up):
    return f'''<div class="top"><nav class="wrap" aria-label="Main navigation">
    <a class="nav-brand" href="{up or "./"}">Pei-yu Xie<span class="brand-accent">.</span></a>
    <div class="nav-links"><a href="{up}#internships">Experience</a><a href="{up}#research">Research</a><a href="{up}#projects">Projects</a><a href="{up}#timeline">Timeline</a><a href="{up}#about">About</a></div>
    <a class="nav-cv" href="{up}assets/Peiyu_Xie_Resume.pdf" download>Download CV <span aria-hidden="true">↓</span></a>
    </nav></div>'''


def case_overview(slug, contribution, validation):
    if slug in DETAILED_CASES:
        problem, architecture, decision, result, lesson, _ = CASE_OVERVIEWS[slug]
        facts = [
            ("Problem", problem),
            ("Architecture", architecture),
            ("My contribution", contribution),
            ("Key engineering decisions", decision),
            ("Results & validation", result),
            ("Lessons learned", lesson),
        ]
    else:
        facts = COMPACT_OVERVIEWS[slug]
    blocks = []
    for heading, copy in facts:
        outcome = heading.startswith("Result")
        blocks.append(f'<article class="case-overview-block{" case-outcome" if outcome else ""}"><h3>{html.escape(heading)}</h3><p>{html.escape(copy)}</p></article>')
    tier = " case-overview-brief" if len(facts) == 3 else " case-overview-moderate" if len(facts) == 4 else ""
    return f"""<section class="case-overview{tier}" id="case-overview" aria-labelledby="case-overview-heading">
<div class="wrap">
<div class="section-heading"><h2 id="case-overview-heading">Project overview</h2><a class="text-link" href="#technical-evidence">Technical evidence <span aria-hidden="true">↓</span></a></div>
<div class="case-overview-grid">{"".join(blocks)}</div>
</div></section>"""


def project_evidence(slug, original):
    # Original write-ups consist of top-level sections. Preserve every section.
    # Interactive demonstrations stay visible and outside collapsed content.
    chunks = re.findall(r"<section\b[^>]*>.*?</section>", original, flags=re.S)
    assert chunks and re.sub(r"\s+", "", "".join(chunks)) == re.sub(r"\s+", "", original), slug
    preferred = CASE_OVERVIEWS[slug][-1]
    topics, context, demos = [], [], []
    for chunk in chunks:
        opening = chunk.split(">", 1)[0]
        heading = re.search(r"<h2>(.*?)</h2>", chunk, flags=re.S)
        if re.search(r'\bclass="[^"]*\bdemo\b', opening):
            demos.append(chunk)
        elif not heading or heading.group(1) == "In 30 seconds":
            context.append(chunk)
        else:
            title = html.unescape(heading.group(1))
            # The topic heading moves to the native disclosure summary.
            # All original technical paragraphs, images, tables, and scripts remain.
            content = chunk[:heading.start()] + chunk[heading.end():]
            topics.append((title, content))
    assert sum(title == preferred for title, _ in topics) == 1, (slug, preferred)
    topics.sort(key=lambda entry: entry[0] != preferred)
    if context:
        topics.append(("Project context and original reported metrics" if len(context) > 1 else "Project context and team", "".join(context)))
    entries = []
    for title, content in topics:
        opened = " open" if title == preferred else ""
        entries.append(f'<details class="case-evidence-detail"{opened}><summary><span>{html.escape(title)}</span><span class="case-evidence-chevron" aria-hidden="true"></span></summary><div class="case-evidence-content">{content}</div></details>')
    if slug in DETAILED_CASES:
        evidence = f"""<section class="case-evidence" id="technical-evidence" aria-labelledby="technical-evidence-heading"><div class="wrap">
<div class="section-heading"><div><h2 id="technical-evidence-heading">Technical evidence</h2><p>Architecture, verification, measurements and detailed design notes.</p></div></div>
<div class="case-evidence-list">{"".join(entries)}</div></div></section>"""
        return evidence + "".join(demos)
    # Secondary projects are quick to scan: all original evidence and demos
    # remain available, but neither consumes vertical space until requested.
    demo_label = "Interactive demos" if len(demos) > 1 else "Interactive demo"
    demo_panel = f'<details class="case-evidence-detail case-demo-disclosure"><summary><span>{demo_label}</span><span class="case-evidence-chevron" aria-hidden="true"></span></summary><div class="case-evidence-content">{"".join(demos)}</div></details>' if demos else ""
    return f"""<section class="case-evidence case-evidence-compact" aria-labelledby="technical-evidence-heading"><div class="wrap">
<div class="section-heading"><h2 id="technical-evidence-heading">Explore further</h2></div>
<div class="case-evidence-list">
<details class="case-evidence-detail case-evidence-disclosure" id="technical-evidence"><summary><span>Technical evidence &amp; design notes</span><span class="case-evidence-chevron" aria-hidden="true"></span></summary><div class="case-evidence-content"><div class="case-evidence-list">{"".join(entries)}</div></div></details>{demo_panel}
</div></div></section>"""



def project(i, p):
    up = "../"
    ns = dict(diagram=diagram, bars=bars, chart=chart, nums=nums, up=up, SRC=SRC, json=json)
    exec(compile((SRC / f"{p['slug']}.py").read_text(encoding="utf8"), p["slug"], "exec"), ns)
    prev, nxt = PAGES[i - 1], PAGES[(i + 1) % len(PAGES)]
    b = []
    if p["demo"]:
        b.append('<a href="#demo">Try the demo</a>')
    if p["repo"]:
        b.append(f'<a href="{GH}{p["repo"]}">{ns.get("REPO", "View the code")}</a>')
    btn = f'<div class="btns">{"".join(b)}</div>' if b else ""
    note = "" if p["repo"] or "note" in p else '<p class="meta">The code is in a private repository. I am happy to walk through it.</p>'
    _, contribution, result, validation = RECRUITER_INFO[p["slug"]]
    facts = f'<div class="case-facts case-hero-result"><p><strong>{html.escape(result)}</strong></p><p>{html.escape(validation)}</p></div>'
    overview = case_overview(p["slug"], contribution, validation)
    evidence = project_evidence(p["slug"], ns["BODY"])
    _, _, art_bg, art_fg = CARD_INFO[p["slug"]]
    body = f"""<header>{nav(up)}
<div class="hero"><div class="wrap"><div><h1>{p['title']}</h1><p>{p['line']}</p><p class="meta">{p['meta']}</p>{facts}{btn}{note}</div>
<div class="art{' photo' if p['slug'] == 'cache-bist' else ''}" style="--f:{art_bg};--o:{art_fg}">{art(p['slug'], up)}</div></div></div></header>
<main id="main">{overview}{evidence}</main>
<nav class="next" aria-label="Other pages"><a rel="prev" href="../{prev['slug']}/" style="--f:{prev['f']};--o:{prev['o']}"><span>Previous</span>{title_case(prev['short'])}</a><a rel="next" href="../{nxt['slug']}/" style="--f:{nxt['f']};--o:{nxt['o']}"><span>Next</span>{title_case(nxt['short'])}</a></nav>
<footer><div class="wrap"><span>Pei-yu Xie</span><a href="../#internships">Internships</a><a href="../#projects">Projects</a><a href="../#timeline">Timeline</a><a href="../assets/Peiyu_Xie_Resume.pdf" download>CV (PDF)</a><a href="{GH}">GitHub</a><a href="{LI}">LinkedIn</a><span class="keys">Left and right arrow keys move between pages.</span></div></footer>"""
    s = f'<script src="{up}assets/models.js"></script><script src="{up}assets/site.js?v={SITE_JS_VERSION}"></script>' + (f'<script src="{up}assets/demos.js"></script>' if "data-demo" in body else "")
    out = ROOT / p["slug"]
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(shell(f"{p['short']} | Pei-yu Xie", p["line"], body, up, p["f"], p["o"], s), encoding="utf8", newline="\n")


# Homepage dates are sourced from project write-ups and the supplied CV.
CARD_INFO = {
    "cache-bist": ("Silicon tapeout", "Feb 2026–present", "#292a2b", "#f8f6f2"),
    "mash-modulator": ("Digital IC", "Dec 2025", "#343434", "#e5b792"),
    "ai-on-chip": ("AI hardware", "Fall 2026", "#e8e1d7", "#635044"),
    "dnn-accelerator": ("AI accelerator", "Jun 2023–Jun 2024", "#3c3531", "#f4e6d7"),
    "pll": ("Mixed-signal IC", "Winter 2026", "#ede7df", "#443a34"),
    "sdr-link": ("Communications", "Spring 2026", "#e5ded4", "#493f39"),
    "ic-lab": ("RTL design", "Oct 2026", "#e8e1d7", "#665447"),
    "fpga-game": ("FPGA", "May 2023", "#e8e1d7", "#443a34"),
    "rtl-labs": ("VLSI & RTL", "Through 2025", "#333333", "#e2d2c0"),
    "axi-traffic": ("AXI4 · RTL verification", "Jun–Sep 2026", "#333333", "#f4e6d7"),
    "test-automation": ("Firmware verification · Automation", "Jul 2024–Jun 2025", "#ede7df", "#514139"),
}
FEATURED = ["cache-bist", "mash-modulator", "dnn-accelerator"]
PROJECT_ORDER = FEATURED + ["ai-on-chip", "pll", "sdr-link", "ic-lab", "fpga-game", "rtl-labs"]

# Recruiter summaries are grounded in the original case studies and supplied CV.
# Title, individual/shared contribution, outcome, and how that outcome was established.
RECRUITER_INFO = {
    "cache-bist": (
        "180nm cache tapeout with BIST",
        "Designed the cache and BIST RTL and handled synthesis; collaborated on place and route and post-silicon testing with Shu-Wei Chen.",
        "125 MHz self-test passes (100 MHz target)",
        "Measured on fabricated silicon"),
    "mash-modulator": (
        "16nm MASH-111 delta-sigma modulator",
        "Implemented the three-stage MASH RTL, timing constraints, synthesis and static timing analysis (STA); built a ratio-verification testbench.",
        "500 MHz · +0.35 ns setup slack · no hold violations",
        "Synthesis and STA, not silicon measurements"),
    "dnn-accelerator": (
        "DNN accelerator with distributed SRAMs",
        "Co-designed the microarchitecture and Verilog RTL for the PE array and distributed SRAMs; verified three convolution types in simulation.",
        "4 of 4 columns active on depthwise, up from 1 of 4",
        "Dataflow analysis, RTL simulation and 90nm synthesis"),
    "axi-traffic": (
        "MediaTek — Digital Design Intern",
        "Designed a configurable Verilog AXI4 traffic generator for the EMI group, and verified protocol compliance, handshakes and throughput.",
        "Random, sequential and burst transaction generation",
        "RTL simulation and waveform analysis"),
    "test-automation": (
        "Delta Electronics — Hardware Intern",
        "Designed and implemented a Python firmware test framework, from lab equipment communication to the test runner and automated reports; performed EMC and signal-integrity tests.",
        "~50% reduction in test time",
        "Average of tests run manually and with automation"),
    "ai-on-chip": (
        "Efficient AI on chip",
        "Independently developed low-precision training and accelerator dataflow models; collaborated on the sliding-window attention simulator study.",
        "1.56× faster decode per token",
        "System-level performance modeling"),
    "pll": (
        "3 GHz PLL",
        "Co-designed a charge-pump PLL for a wireline transmitter with Shu-Wei Chen and evaluated its circuit behavior.",
        "3.03 GHz lock · −47 dBc spur",
        "Transistor-level circuit simulation, not fabricated"),
    "sdr-link": (
        "Software-defined radio link",
        "Implemented synchronization, equalization and OFDM in Python and tested the signal-processing blocks on ADALM-Pluto radios.",
        "54% to 0% symbol errors in the recorded capture",
        "Measured radio capture"),
    "ic-lab": (
        "IC Lab designs",
        "Implemented and verified three compact Verilog designs using 16nm synthesis and gate-level simulation.",
        "One Tetris piece per clock cycle",
        "RTL, gate-level simulation and synthesis"),
    "fpga-game": (
        "FPGA slingshot game",
        "Wrote the game logic, graphics pipeline, keyboard receiver and LED effects; collaborated with Po-lin Chen.",
        "About 780 lines of my own Verilog",
        "Demonstrated on an FPGA with VGA"),
    "rtl-labs": (
        "RTL and VLSI labs",
        "Completed eight individual assignments spanning FPGA logic, transistor-level circuits and physical design of a 16nm cache.",
        "Eight labs across 180nm to 16nm",
        "Coursework, simulation and implementation"),
}
TIMELINE = [
    ("2026", [
        ("Fall 2026", "ai-on-chip", "Low-precision training, accelerator dataflow and LLM attention."),
        ("Oct 2026", "ic-lab", "Compact digital designs synthesized in 16nm."),
        ("Jun–Sep 2026", "axi-traffic", "MediaTek internship: configurable AXI4 traffic."),
        ("Spring 2026", "sdr-link", "Digital communications on ADALM-Pluto radios."),
        ("Feb 2026–present", "cache-bist", "180nm RTL-to-GDSII tapeout and silicon testing."),
        ("Winter 2026", "pll", "Transistor-level charge-pump PLL."),
    ]),
    ("2025", [
        ("Dec 2025", "mash-modulator", "500 MHz 16nm fractional-N divider control, validated by synthesis and STA."),
        ("Oct 2025–present", None, "UCLA High Speed Electronic Lab: 40nm RRAM/CMOS integration and SNN research."),
        ("2025", "rtl-labs", "VLSI coursework, including the RTL cache that led to tapeout."),
        ("Jul 2024–Jun 2025", "test-automation", "Delta internship: Python firmware test automation."),
    ]),
    ("2023–24", [
        ("Jun 2023–Jun 2024", "dnn-accelerator", "Distributed SRAM buffers for depthwise convolution, verified in RTL simulation."),
        ("May 2023", "fpga-game", "Pure-logic interactive FPGA game with VGA and keyboard input."),
    ]),
]


def index():
    by_slug = {p["slug"]: p for p in PAGES}
    # Homepage summaries are intentionally brief. Detailed ownership and methodology
    # remain in the existing case studies, including the validation labels.
    summaries = {
        "cache-bist": "Testing a cache through limited I/O is difficult. I designed the cache and BIST RTL for a 32×128-bit chip that tests itself.",
        "mash-modulator": "A fractional-N PLL needs a precise average divider ratio. I implemented a three-stage MASH to shape quantization noise.",
        "dnn-accelerator": "Depthwise convolution left three of four PE columns idle. Our distributed SRAM architecture enabled all four to work.",
        "axi-traffic": "How do you measure a memory interconnect? I designed an AXI4 generator to issue repeatable, configurable traffic.",
        "test-automation": "Repetitive firmware tests consumed lab time. I built a Python framework to automate equipment control, test execution and reporting.",
        "ai-on-chip": "Low-precision training, accelerator dataflow, and efficient LLM attention.",
        "pll": "Transistor-level charge-pump PLL for a wireline transmitter.",
        "sdr-link": "Synchronization, equalization and OFDM on real software-defined radios.",
        "ic-lab": "Three compact Verilog designs verified and synthesized in 16nm.",
        "fpga-game": "A hardware-only interactive game with VGA output and keyboard input.",
        "rtl-labs": "RTL, FPGA and physical design labs across multiple technology nodes.",
    }
    def card(slug):
        p = by_slug[slug]
        kind, date, f, o = CARD_INFO[slug]
        picture = art(slug, "")
        title, contribution, result, validation = RECRUITER_INFO[slug]
        classes = "project-card"
        if p.get("work"):
            classes += " work-card"
        if slug in FEATURED:
            classes += " featured-card"
        if slug == "cache-bist":
            classes += " die-card"
        return f'''<a class="{classes}" href="{slug}/" style="--f:{f};--o:{o}">
            <div class="card-art">{picture}</div>
            <div class="card-content"><div class="card-meta"><span>{kind}</span><span>{date}</span></div>
            <h3>{html.escape(title)}</h3><p>{html.escape(summaries[slug])}</p>
            <div class="card-bottom"><div class="result-detail"><span class="result-kind">{html.escape(validation)}</span><strong>{html.escape(result)}</strong></div><span class="card-arrow" aria-hidden="true">↗</span></div></div></a>'''
    timeline = []
    for year, events in TIMELINE:
        entries = []
        for date, slug, description in events:
            if slug:
                title = f'<a href="{slug}/">{by_slug[slug]["short"]} <span aria-hidden="true">↗</span></a>'
            else:
                title = '<a href="#research">UCLA research <span aria-hidden="true">↗</span></a>'
            entries.append(f'<li><span class="timeline-date">{date}</span><div><h3>{title}</h3><p>{description}</p></div></li>')
        timeline.append(f'<details class="timeline-group" open><summary class="timeline-summary"><span class="timeline-year">{year}</span><span class="timeline-count">{len(entries)} entries</span><span class="timeline-chevron" aria-hidden="true"></span></summary><ol>{"".join(entries)}</ol></details>')
    body = (SRC / "index.html").read_text(encoding="utf8").replace("{{nav}}", nav("")).replace("{{work}}", "".join(card(p["slug"]) for p in PAGES if p.get("work"))).replace("{{featured}}", "".join(card(s) for s in FEATURED)).replace("{{cards}}", "".join(card(s) for s in PROJECT_ORDER if s not in FEATURED)).replace("{{timeline}}", "".join(timeline)).replace("{{gh}}", GH).replace("{{li}}", LI)
    (ROOT / "index.html").write_text(shell("Pei-yu Xie | Digital IC Design, ASIC Physical Design & AI Hardware", "Electrical and Computer Engineering at UCLA. Digital IC and AI hardware projects, from RTL to measured silicon.", body, "", "var(--bg)", "var(--ink)", f'<script src="assets/home.js?v={HOME_JS_VERSION}" defer></script>'), encoding="utf8", newline="\n")


def check():
    """Every local link, image and anchor must exist."""
    bad = 0
    for f in [ROOT / "index.html", *(ROOT / p["slug"] / "index.html" for p in PAGES)]:
        t = f.read_text(encoding="utf8"); ids = re.findall(r'\bid="([^"]+)"', t)
        for d in {i for i in ids if ids.count(i) > 1}:
            print("duplicate id", f, d); bad += 1
        for u in re.findall(r'(?:href|src)="([^"]+)"', t):
            if u.startswith(("http", "mailto")): continue
            u, _, a = u.partition("#"); u = u.split("?", 1)[0]; q = (f.parent / u) if u else f
            if q.is_dir(): q = q / "index.html"
            if not q.exists() or (a and f'id="{a}"' not in q.read_text(encoding="utf8")):
                print("broken", f.relative_to(ROOT), u, a); bad += 1
    return bad


if __name__ == "__main__":
    for i, p in enumerate(PAGES):
        project(i, p)
    index()
    n = check()
    print("built", len(PAGES) + 1, "pages,", n, "problems")
    sys.exit(bool(n))
