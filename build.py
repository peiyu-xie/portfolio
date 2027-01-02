"""Build the portfolio: python build.py

Page text lives in src/<slug>.py, page facts in PAGES below. Output is plain static HTML.
"""
import hashlib, html, json, pathlib, re, sys
from src.case_stories import STORIES

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
CSS_VERSION = hashlib.sha256((ROOT / "assets/style.css").read_bytes()).hexdigest()[:12]
NAV_JS_VERSION = hashlib.sha256((ROOT / "assets/navigation.js").read_bytes()).hexdigest()[:12]
HOME_JS_VERSION = hashlib.sha256((ROOT / "assets/home.js").read_bytes()).hexdigest()[:12]
SITE_JS_VERSION = hashlib.sha256((ROOT / "assets/site.js").read_bytes()).hexdigest()[:12]
GH = "https://github.com/peiyu-xie/"
LI = "https://www.linkedin.com/in/peiyu-xie"
EMAIL = "peiyu0922@g.ucla.edu"
FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">')

# slug, title, one line, card line, card number, meta, field colour, text colour, public repo or None, demo?
PAGES = [
    dict(slug="axi-traffic", work=True, title="AXI4 Traffic Generator for Memory Interconnects", short="MediaTek: AXI4 traffic generator",
         line="A configurable AXI4 master in Verilog that imitates memory access patterns, so that interconnect bandwidth and latency can be measured.",
         card="A bus master whose traffic you control, for measuring bandwidth and latency.", num="Random, sequential and burst traffic in Verilog",
         meta="Digital Design Intern, MediaTek, Hsinchu, Taiwan. June to September 2026.", f="#302b27", o="#fffdf9", repo=None, demo="axi", note=""),
    dict(slug="test-automation", work=True, title="Python Test Automation for Motor Drives", short="Delta: test automation",
         line="A Python tool that runs firmware tests from an Excel sheet, checks every reading against its limits and writes the report.",
         card="Firmware tests for motor drives, run from an Excel sheet by Python.", num="About 50% less test time",
         meta="Hardware Intern, Delta Electronics, Industrial Automation Business Group, Taiwan. July 2024 to June 2025.", f="#302b27", o="#fffdf9", repo=None, demo="bench", note=""),
    dict(slug="cache-bist", title="180nm Fully Associative Cache with BIST", short="180nm cache tapeout",
         line="A 32-entry fully associative cache with built-in self-test, taken from RTL to a fabricated chip and then measured on a tester we built.",
         card="Fully associative cache with built-in self-test, from RTL to measured silicon.", num="Self-test passes at 125 MHz; the target was 100",
         meta="UCLA tapeout course sequence, 2026. With <span class=nb>Shu-Wei Chen</span>.", f="#302b27", o="#fffdf9", repo="ucla-209-cache-bist", demo="bist"),
    dict(slug="mash-modulator", title="16nm MASH 1-1-1 Delta-Sigma Modulator", short="16nm delta-sigma modulator",
         line="A third-order MASH 1-1-1 modulator that lets a PLL divide by a fraction, synthesized in a 16nm FinFET library.",
         card="Third-order MASH 1-1-1 divider control for a fractional-N PLL.", num="500 MHz, 173.09 µm²",
         meta="UCLA M216A, Design of VLSI Circuits and Systems, fall 2025.", f="#302b27", o="#fffdf9", repo="ucla-216a-mash111-dsm", demo="mash"),
    dict(slug="ai-on-chip", title="Low-Precision AI Hardware and Attention", short="Efficient AI on chip",
         line="One set of weights that runs at 8 or 4 bits, a dataflow model of a 4-bit accelerator, and sliding-window attention in an LLM simulator.",
         card="Low-precision training, accelerator dataflow, and LLM attention cost.", num="1.56x faster decode per token (modeled)",
         meta="UCLA EC ENGR 201C, AI on Chip, fall 2026. Attention study with <span class=nb>Chi-yu Chen</span>.", f="#302b27", o="#fffdf9", repo=None, demo="mx"),
    dict(slug="sdr-link", title="Software-Defined Radio Link", short="Software-defined radio link",
         line="From a single tone to OFDM on real ADALM-Pluto radios: pulse shaping, synchronization, channel estimation and equalization in Python.",
         card="Synchronization, equalization and OFDM on real radios, in Python.", num="54% symbol errors, down to zero in the capture",
         meta="UCLA EC ENGR 230B, Digital Communication Systems, spring 2026.", f="#302b27", o="#fffdf9", repo="ucla-230b-sdr-comm-labs", demo=None),
    dict(slug="dnn-accelerator", title="Configurable DNN Accelerator with Distributed SRAMs", short="DNN accelerator",
         line="Small SRAMs spread through the array replace one global buffer, so depthwise convolution can use every column of processing elements.",
         card="Distributed SRAM buffers that keep the array busy on depthwise layers.", num="Every column active on depthwise, up from one",
         meta="AIoT Lab, National Central University, Jun 2023 to Jun 2024. With <span class=nb>Shu-yu Chou</span>, advised by Prof. Jin-Fu Li.", f="#302b27", o="#fffdf9", repo="cnn-accelerator-distributed-srams", demo="dnn"),
    dict(slug="pll", title="3 GHz Charge-Pump PLL for a Wireline Transmitter", short="3 GHz PLL",
         line="A transistor-level charge-pump PLL that supplies the serializer clocks, designed and simulated at 1.8 V.",
         card="Transistor-level charge-pump PLL for a serializer.", num="Locks at 3.03 GHz, spur at −47 dBc",
         meta="UCLA EC ENGR 215E, Signaling and Synchronization, winter 2026. With <span class=nb>Shu-Wei Chen</span>.", f="#302b27", o="#fffdf9", repo=None, demo="pll"),
    dict(slug="ic-lab", title="16nm RTL Designs: Tetris, Baseball, and Snack Shop", short="IC Lab designs",
         line="Three compact Verilog designs, synthesized in 16nm. The Tetris engine places a piece, clears rows and keeps score in a single clock cycle.",
         card="A Tetris engine, a baseball scorekeeper and a card checker.", num="One Tetris piece per clock cycle",
         meta="Self-study, October 2026. Exercises from the IC Lab course at National Yang Ming Chiao Tung University.", f="#302b27", o="#fffdf9", repo=None, demo="tetris"),
    dict(slug="fpga-game", title="FPGA Slingshot Game", short="FPGA slingshot game",
         line="An Angry Birds-style game in Verilog on an Artix-7 FPGA. No processor and no software: state machines, collision logic and a VGA controller.",
         card="Playable on a VGA monitor, with no processor inside.", num="No processor or frame buffer",
         meta="Digital System Design and Implementation, National Central University, May 2023. Project partner: <span class=nb>Po-lin Chen</span>.", f="#302b27", o="#fffdf9", repo="angry-bird-fpga", demo="game"),
    dict(slug="rtl-labs", title="Early RTL & VLSI Experiments", short="Early RTL & VLSI experiments",
         line="From a square-table multiplier and a 16nm cache assignment to a fabricated cache design.",
         card="From LED patterns to the cache that became a chip.", num="Eight labs, 180nm to 16nm",
         meta="National Central University. Digital System Design, and VLSI System Design (2025).", f="#302b27", o="#fffdf9", repo=None, demo="labs"),
]


# ---------------------------------------------------------------- artwork
def path(pts):
    return "".join(f"{'L' if i else 'M'}{x:.1f} {y:.1f}" for i, (x, y) in enumerate(pts))


def svg(w, h, body, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">{body}</svg>'


def art(slug, up):
    t = 'font-family="IBM Plex Sans,Arial,sans-serif" font-size="17" fill="currentColor"'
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
            b += f'<text x="516" y="{y + 23}" text-anchor="end" font-family="IBM Plex Sans,Arial,sans-serif" font-size="17" font-weight="700" fill="{"#b3130b" if ok == 0 else "currentColor"}" opacity="{.6 if skip else 1}">{("FAIL", "PASS", "not run")[ok]}</text>'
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
        # Use an actual result, not a reduced/cropped plot embedded in an SVG.
        file = f"{up}assets/img/sdr-60m-multi.png"
        return f'<figure class="radio-hero-figure"><a href="{file}" target="_blank" rel="noopener" aria-label="Open original 60 MHz multi-tap constellation"><img src="{file}" width="800" height="800" alt="Measured 16-QAM constellation at 60 MHz after multi-tap equalization"></a><figcaption>Measured constellation, 60 MHz sampling · multi-tap equalization. <a href="{file}" target="_blank" rel="noopener">View original ↗</a></figcaption></figure>'
    if slug == "dnn-accelerator":
        b = ""
        for u in range(2):
            ox = 10 + u * 265
            b += f'<rect x="{ox}" y="10" width="235" height="330" fill="none" stroke="currentColor" stroke-width="2.5"/><rect x="{ox + 70}" y="28" width="95" height="294" fill="currentColor"/><text x="{ox + 117}" y="181" text-anchor="middle" font-family="IBM Plex Sans,Arial,sans-serif" font-size="19" font-weight="700" fill="var(--f,var(--field))">SRAM</text>'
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
            b += f'<path d="{d}H512" fill="none" stroke="currentColor" stroke-width="2.4"/><text x="54" y="{y + 1}" text-anchor="end" font-family="IBM Plex Sans,Arial,sans-serif" font-size="13" fill="currentColor">{i + 1}</text>'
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


def shell(title, desc, body, up, field, on, scripts="", page_class=None):
    title = title_case(title)
    body = format_headings(body).replace("↗", "↗︎")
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
<body class="{page_class or ("home-page" if not up else "project-page")}" style="--field:{field};--on:{on}">
<a class="skip" href="#main">Skip to content</a>
{body}
<script src="{up}assets/navigation.js?v={NAV_JS_VERSION}" defer></script>
{scripts}
</body>
</html>
"""


def nav(up, current=None):
    timeline_current = ' aria-current="page"' if current == "timeline" else ""
    return f'''<div class="top"><nav class="wrap" aria-label="Main navigation">
    <a class="nav-brand" href="{up or "./"}">Pei-yu Xie<span class="brand-accent">.</span></a>
    <div class="nav-links"><a href="{up}#projects">Work</a><a href="{up}timeline/" aria-label="Project Timeline"{timeline_current}><span class="nav-timeline-prefix" aria-hidden="true">Project&nbsp;</span>Timeline</a><a href="{up}#research">Research</a><a href="{up}#about">About</a><a href="{up}#contact">Contact</a></div>
    <a class="nav-cv" href="{up}assets/Peiyu_Xie_Resume.pdf" download>Download CV <span aria-hidden="true">↓</span></a>
    </nav></div>'''


def work_visual(slug):
    if slug == "axi-traffic":
        # Public protocol example: aligned 8-byte beats at 0x0FE0 (8 beats).
        # Four beats fit before the 4 KiB boundary, four after it.
        return """<div class="work-visual axi-visual" role="img" aria-label="Illustrative AXI4 burst split: one eight-beat, 64-byte request is divided into two four-beat bursts at the 4 KB address boundary. Each beat is 8 bytes.">
            <div class="work-visual-label">Illustrative AXI4 burst split</div>
            <div class="axi-addresses"><span>0x0FE0</span><span>0x1000</span><span>0x1020</span></div>
            <div class="axi-request"><span>8 beats · 64 bytes</span></div>
            <div class="axi-split"><span>4 beats</span><span>4 beats</span></div>
            <div class="axi-note" aria-hidden="true"><span>8 B/beat</span><span>4 KB boundary</span><span></span></div>
        </div>"""
    if slug == "test-automation":
        return """<div class="work-visual automation-visual" role="img" aria-label="The Excel test plan configures the Python test runner, which controls the motor drive over RS-485 and writes an HTML report.">
            <div class="work-visual-label">Test automation workflow</div>
            <div class="automation-flow"><span>Excel<br>test plan</span><b aria-hidden="true">→</b><span class="runner">Python<br>runner</span><b aria-hidden="true">→</b><span>Motor<br>drive</span></div>
            <div class="automation-report"><span aria-hidden="true">↓</span><span>HTML report</span></div>
        </div>"""
    return ""


def utilization(compact=False):
    def row(label, active):
        cells = "".join(f'<span class="pe-column{" active" if i < active else ""}" aria-hidden="true">{"".join("<i></i>" for _ in range(4))}</span>' for i in range(4))
        return f'<div class="util-row"><span>{label}</span><div class="pe-columns" aria-hidden="true">{cells}</div><strong>{active} / 4</strong></div>'
    return f'<div class="util-visual{" compact" if compact else ""}" role="img" aria-label="One global buffer: one of four columns active; distributed SRAMs: four of four columns active.">{row("One global buffer",1)}{row("Distributed SRAMs",4)}</div>'


def budget(parts, compact=False):
    total = sum(v for _, v in parts)
    stack = "".join(f'<span class="budget-segment b{i}" style="flex:{v}" title="{html.escape(n)}: {v:.2f} ns"></span>' for i, (n,v) in enumerate(parts))
    legend = "".join(f'<div><i class="budget-swatch b{i}"></i><span>{html.escape(n)}</span><strong>{v:.2f} ns</strong></div>' for i,(n,v) in enumerate(parts))
    if compact:
        return f'<div class="timing-budget compact" role="img" aria-label="2 ns clock period, third-stage adder 0.58 ns, setup slack 0.35 ns"><div class="budget-total"><span>Timing budget</span><strong>2 ns</strong></div><div class="budget-track" aria-hidden="true">{stack}</div><div class="budget-card-label"><span>Third-stage adder <strong>0.58 ns</strong></span><span>Setup slack <strong>0.35 ns</strong></span></div></div>'
    return f'<figure class="timing-budget"><div class="budget-total"><span>Clock period</span><strong>{total:.2f} ns</strong></div><div class="budget-track" aria-hidden="true">{stack}</div><div class="budget-legend">{legend}</div></figure>'


def story_intro(slug):
    if slug == "cache-bist":
        return f"""<section class="story-chapter cache-measure"><div class="wrap">
<div class="chapter-heading"><h2>Did the chip really run at 125 MHz?</h2><p>A passing BIST flag alone does not prove the chip saw every clock edge. We also counted the tester cycles from start to DONE.</p></div>
<div class="story-split"><div>
<div class="measurement-pair"><div><span>Observed completion</span><strong>89–92</strong><span>tester clock cycles</span></div><div><span>If every other edge were missed</span><strong>~176</strong><span>expected cycles</span></div></div>
<p>The count supported the measured result. BIST exceeded the 100 MHz design target and passed at 125 MHz across the tested 1.62–1.98 V supplies; this is the highest frequency tested, not a demonstrated maximum.</p>
</div><figure class="bench-story"><img src="../assets/img/bench-tester.webp" width="1000" height="1333" loading="lazy" alt="PYNQ-Z2-based hardware tester connected to the chip test setup"><figcaption>The PYNQ-Z2 tester counts clocks until DONE; its state machine runs on the chip’s clock.</figcaption></figure></div>
<div class="measurement-limit"><h3>One chip, two test paths</h3>{bars([("Internal BIST",125,"125 MHz"),("External read/write",31.25,"31.25 MHz")],(0,))}<p class="small-note">Highest reported passing frequencies, not equivalent measures of maximum performance. Read-back errors occurred at 62.5 MHz; board-level timing or signal integrity is a plausible explanation, not an isolated root cause.</p></div>
</div></section>
<section class="story-chapter"><div class="wrap story-split"><div><h2>Debugging beyond the RTL</h2><p>We first used an FPGA copy of the cache RTL, then moved the same tester to the fabricated chip. The read-back value remained at the tester’s idle pattern, 0xAAAA. Checking the board exposed level-shifter direction and enable issues.</p><p>At higher frequencies, a programmable read delay helped calibrate the board-level return path. The debug log below records the symptoms, causes and fixes.</p></div><figure class="bench-story"><img src="../assets/img/bench-pcb.webp" width="1000" height="1333" loading="lazy" alt="Custom PCB carrying the fabricated cache and connected jumper wires"><figcaption>Test PCB designed and soldered by Shu-Wei Chen; it shifts between 1.8 V and 3.3 V. Silicon testing was shared.</figcaption></figure></div></section>"""
    if slug == "dnn-accelerator":
        return f"""<section class="story-chapter"><div class="wrap story-split"><div><h2>Keeping more processing elements active</h2><p>A conventional single input buffer leaves three of four columns inactive during depthwise mapping. Distributed SRAMs let each column receive its own channel's input.</p><p><strong>1 of 4 → 4 of 4 active columns.</strong> This is a steady-state dataflow comparison, excluding startup cycles; it is not a demonstrated 4× network-level speedup.</p><p class="small-note">TSMC 90nm synthesis: 100 MHz, +1.75 ns setup slack, 738,066 µm² cell area. Full-network throughput and energy are unmeasured.</p></div><figure>{utilization()}<figcaption>Schematic comparison of active columns. Not a literal physical layout.</figcaption></figure></div></section>"""
    if slug == "axi-traffic":
        return '<section class="scope-note"><div class="wrap"><p><strong>Confidentiality:</strong> MediaTek’s RTL, implementation and internal measurements are not public. All diagrams and browser models here describe public AXI4 concepts, not the proprietary design.</p></div></section>'
    if slug == "test-automation":
        return '<section class="story-chapter"><div class="wrap story-impact"><div><h2>Designing for the test engineer</h2><p>The workflow let engineers modify an Excel test plan rather than modify Python. Conditional steps and reports made unattended runs practical.</p></div><div class="impact-number"><strong>~50%</strong><span>Average test-time reduction for tests run manually and with the automation.</span></div></div></section>'
    return ""


# The first screen answers "what did you achieve?" without requiring a toggle.
# These descriptions summarize the original project evidence, not new results.
CASE_RESULT_NOTES = {
    "cache-bist": "Highest tested passing BIST frequency: 125 MHz at room temperature across 1.62–1.98 V. External read/write passed separately at 31.25 MHz; the higher-frequency external errors were not conclusively isolated.",
    "mash-modulator": "16nm FinFET, 173.09 µm² synthesized cell area and 0.175 mW estimated power. The timing result assumes an ideal clock and no wire load; it is not post-layout or silicon performance.",
    "dnn-accelerator": "The 8 × 4 array reaches full steady-state depthwise utilization, excluding startup. 90nm synthesis: 100 MHz, +1.75 ns setup slack, 738,066 µm². Full-network throughput and energy are unmeasured.",
    "axi-traffic": "Configurable address distributions and transfer lengths support repeatable bandwidth and latency evaluation. I checked protocol compliance, handshakes and throughput in RTL simulation. Public diagrams and demos are conceptual, not MediaTek's RTL or internal measurements.",
    "test-automation": "Average reduction across tests run both manually and with the automation. The Excel-driven runner also supported unattended overnight execution and HTML reporting.",
    "ai-on-chip": "Modeled 18.22 → 11.64 ms per output token at an 8,192-token prompt and batch 16. Separately, shared-weight training achieved 54.67% CIFAR-100 accuracy at 4-bit precision versus 31.93% after rounding.",
    "pll": "From a 378.8 MHz reference, simulated lock settles in about 0.4 µs; the reference spur meets the −30 dBc target. No fabricated measurements or locked-loop jitter characterization.",
    "sdr-link": "Multi-tap equalization corrected distortion in the recorded 60 MHz-sampling capture (12 Msymbol/s). The observed zero symbol errors apply to that capture, not every channel.",
    "ic-lab": "Tetris met a 3 ns synthesis clock with no setup margin. The three designs passed course tests in RTL and gate-level simulation; physical implementation is not complete.",
    "fpga-game": "A 25 MHz pixel pipeline draws ROM sprites in real time. The physical monitor displayed the game; strict 60 Hz timing was not independently verified.",
    "rtl-labs": "The placed-and-routed 16nm cache informed the later 180nm tapeout. The square-table multiplier reduced lookup storage from 65,536 entries to 767.",
}

def project_result(slug):
    _, _, result, validation = RECRUITER_INFO[slug]
    visual = ""
    if slug == "dnn-accelerator":
        visual = utilization(True)
    elif slug == "mash-modulator":
        visual = budget([("Clock to adder input",.13),("Third-stage adder",.58),("Cancellation and output logic",.24),("Output delay",.60),("Clock uncertainty",.10),("Setup slack",.35)], True)
    elif slug in ("axi-traffic", "test-automation"):
        visual = work_visual(slug)
    return f"""<section class="case-result" aria-labelledby="case-result-title"><div class="wrap case-result-layout{' with-visual' if visual else ''}">
<div><h2 id="case-result-title">Result at a glance</h2><p class="case-result-value">{html.escape(result)}</p>
<p class="case-result-kind">{html.escape(validation)}</p><p>{html.escape(CASE_RESULT_NOTES[slug])}</p></div>{visual}</div></section>"""


def project_evidence(slug, original):
    """Keep all original technical content in independent, addressable disclosures."""
    chunks = re.findall(r"<section\b[^>]*>.*?</section>", original, flags=re.S)
    assert chunks and re.sub(r"\s+", "", "".join(chunks)) == re.sub(r"\s+", "", original), slug
    story = STORIES[slug]
    topics, context, demos = [], [], []
    for chunk in chunks:
        opening = chunk.split(">", 1)[0]
        heading = re.search(r"<h2(?:\s[^>]*)?>(.*?)</h2>", chunk, flags=re.S)
        if not heading:
            context.append(chunk)
            continue
        title = html.unescape(heading.group(1))
        # The summary serves as the original heading; preserve additional headings.
        chunk = chunk[:heading.start()] + chunk[heading.end():]
        chunk = re.sub(r"<(/?)h2(\b[^>]*)>", r"<\1h3\2>", chunk)
        if re.search(r'\bclass="[^"]*\bdemo\b', opening):
            demos.append((title, chunk))
        else:
            topics.append((title, chunk))

    # Preserve the cache measurement rationale and hardware photographs with
    # the matching measurement/debug logs instead of repeating them upfront.
    if slug == "cache-bist":
        extras = re.findall(r"<section\b[^>]*>.*?</section>", story_intro(slug), flags=re.S)
        assert len(extras) == 2
        additions = dict(zip(("Silicon measurement results", "Post-silicon debugging"), extras))
        topics = [(t, re.sub(r"<(/?)h2(\b[^>]*)>", r"<\1h3\2>", additions[t]) + c if t in additions else c)
                  for t, c in topics]
    # Prioritize architecture and results on each page. All demos remain directly
    # reachable from the hero's Try the demo link, regardless of list order.
    priorities = story["open"]
    assert all(sum(t == name for t,_ in topics) == 1 for name in priorities)
    ordered = [next(pair for pair in topics if pair[0] == title) for title in priorities]
    ordered += [pair for pair in topics if pair[0] not in priorities]
    if context:
        ordered.append(("Additional specifications and results", "".join(context)))
    ordered += demos

    combined_titles = {
        "AXI4 burst boundary model": "AXI4 burst boundaries and outstanding transactions",
        "Functional verification": "Functional verification and design limitations",
        "Design choices": "Design choices and VGA timing",
        "Equipment communication": "Equipment communication and potential improvements",
    }
    demo_titles = {title for title, _ in demos}
    entries = []
    for title, chunk in ordered:
        anchor = "detail-" + re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        label = combined_titles.get(title, title) + (" (interactive)" if title in demo_titles else "")
        entries.append(f'<details class="case-evidence-detail" id="{anchor}"><summary><span>{html.escape(label)}</span><span class="case-evidence-chevron" aria-hidden="true"></span></summary><div class="case-evidence-content">{chunk}</div></details>')
    return project_result(slug) + f"""<section class="case-evidence technical-appendix" id="technical-evidence" aria-labelledby="technical-evidence-heading"><div class="wrap">
<div class="section-heading technical-heading"><div><h2 id="technical-evidence-heading">Technical details</h2><p>Open any topic to explore the design, evidence and trade-offs.</p></div>
<div class="evidence-actions" hidden><button type="button" data-evidence-action="expand">Expand all</button><button type="button" data-evidence-action="collapse">Collapse all</button></div></div>
<div class="case-evidence-list" data-case-details>{"".join(entries)}</div></div></section>"""


def project(i, p):
    up = "../"
    slug = p["slug"]
    story = STORIES[slug]
    ns = dict(diagram=diagram, bars=bars, chart=chart, nums=nums, budget=budget, up=up, SRC=SRC, json=json)
    exec(compile((SRC / f"{slug}.py").read_text(encoding="utf8"), slug, "exec"), ns)
    prev, nxt = PAGES[i - 1], PAGES[(i + 1) % len(PAGES)]
    b = []
    if p["demo"]: b.append('<a href="#demo">Try the demo</a>')
    if p["repo"]: b.append(f'<a href="{GH}{p["repo"]}">{ns.get("REPO", "View the code")}</a>')
    b.append('<a class="appendix-link" href="#technical-evidence">Technical details ↓</a>')
    btn = f'<div class="btns">{"".join(b)}</div>'
    evidence = project_evidence(slug, ns["BODY"])
    hero_art = ""
    if slug == "cache-bist":
        hero_art = f'<figure class="art photo"><a href="../assets/img/die.webp" target="_blank" rel="noopener">{art(slug, up)}</a><figcaption>Fabricated 180nm cache die · <a href="../assets/img/die.webp" target="_blank" rel="noopener">View original image ↗</a></figcaption></figure>'
    hero_class = "signature-hero" if hero_art else "editorial-hero"
    tools_line = f'<p class="case-tools"><strong>Tools:</strong> {html.escape(FEATURED_TOOLS[slug])}</p>' if slug in FEATURED_TOOLS else ""
    body = f"""{nav(up)}
<header><div class="hero {hero_class}"><div class="wrap"><div class="case-introduction"><a class="back-to-work" href="../#projects">← Back to work</a>
<p class="case-eyebrow">{html.escape(story['label'])}</p><h1>{p['title']}</h1><p class="story-hook">{html.escape(story['hook'])}</p><p class="meta">{p['meta']}</p><p class="story-role"><strong>My role:</strong> {html.escape(story['role'])}</p>{tools_line}{btn}</div>{hero_art}</div></div></header>
<main id="main" class="story-main" data-project="{slug}">{evidence}</main>
<div class="wrap project-end"><a class="text-link" href="../#projects">← Back to all work</a><a class="text-link" href="../#contact">Discuss a project ↗</a></div>
<nav class="next" aria-label="Other pages"><a rel="prev" href="../{prev['slug']}/"><span>Previous</span>{title_case(prev['short'])}</a><a rel="next" href="../{nxt['slug']}/"><span>Next</span>{title_case(nxt['short'])}</a></nav>
<footer><div class="wrap"><span>Pei-yu Xie</span><a href="../#projects">Work</a><a href="mailto:{EMAIL}">Email</a><a href="{GH}">GitHub</a><a href="{LI}">LinkedIn</a></div></footer>"""
    scripts = f'<script src="{up}assets/models.js"></script><script src="{up}assets/site.js?v={SITE_JS_VERSION}"></script>' + (f'<script src="{up}assets/demos.js?v={hashlib.sha256((ROOT / "assets/demos.js").read_bytes()).hexdigest()[:10]}"></script>' if "data-demo" in body else "")
    out = ROOT / slug; out.mkdir(exist_ok=True)
    (out / "index.html").write_text(shell(f"{p['short']} | Pei-yu Xie", p["line"], body, up, "#302b27", "#fffdf9", scripts), encoding="utf8", newline="\n")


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
FEATURED_TOOLS = {
    "cache-bist": "Genus · Innovus · Hammer",
    "mash-modulator": "Design Compiler · PrimeTime · PrimePower",
    "dnn-accelerator": "RTL simulation · 90nm synthesis",
}
PROJECT_ORDER = FEATURED + ["ai-on-chip", "pll", "sdr-link", "ic-lab", "fpga-game", "rtl-labs"]

# Recruiter summaries are grounded in the original case studies and supplied CV.
# Title, individual/shared contribution, outcome, and how that outcome was established.
RECRUITER_INFO = {
    "cache-bist": (
        "180nm cache tapeout with BIST",
        "Designed the cache and BIST RTL and handled synthesis. Shu-Wei Chen designed and soldered the test PCB; we shared place and route and silicon testing.",
        "125 MHz self-test passes (100 MHz target)",
        "Measured on fabricated silicon"),
    "mash-modulator": (
        "16nm MASH-111 delta-sigma modulator",
        "Implemented MASH RTL, timing constraints, Design Compiler synthesis, PrimeTime STA and PrimePower analysis; wrote a ratio-verification testbench.",
        "500 MHz · +0.35 ns setup slack · no hold violations",
        "Synthesis and STA, not silicon measurements"),
    "dnn-accelerator": (
        "DNN accelerator with distributed SRAMs",
        "Co-designed the PE array and SRAM RTL with Shu-yu Chou under Prof. Jin-Fu Li; verified three convolution types in simulation. The project received an undergraduate research Honorable Mention.",
        "4 of 4 columns active on depthwise, up from 1 of 4",
        "Dataflow analysis, RTL simulation and 90nm synthesis"),
    "axi-traffic": (
        "MediaTek — Digital Design Intern",
        "Designed and implemented the Verilog traffic generator for MediaTek’s External Memory Interface (EMI) group, developing configurable address generation and transfer-length controls and debugging transaction behavior with waveforms.",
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
        "Real-time VGA rendering without a frame buffer",
        "Demonstrated on an Artix-7 FPGA"),
    "rtl-labs": (
        "Early RTL & VLSI experiments",
        "Completed eight individual assignments spanning FPGA logic, transistor-level circuits and physical design of a 16nm cache.",
        "+0.973 ns setup slack on the 16nm cache",
        "Physical implementation and STA"),
}
TIMELINE = [
    ("2026", [
        ("Fall 2026", "ai-on-chip"),
        ("Oct 2026", "ic-lab"),
        ("Jun–Sep 2026", "axi-traffic"),
        ("Spring 2026", "sdr-link"),
        ("Feb 2026–present", "cache-bist"),
        ("Winter 2026", "pll"),
    ]),
    ("2025", [
        ("Dec 2025", "mash-modulator"),
        ("Oct 2025–present", None),
        ("2025", "rtl-labs"),
        ("Jul 2024–Jun 2025", "test-automation"),
    ]),
    ("2023–24", [
        ("Jun 2023–Jun 2024", "dnn-accelerator"),
        ("May 2023", "fpga-game"),
    ]),
]


def index():
    by_slug = {p["slug"]: p for p in PAGES}
    # Homepage summaries are intentionally brief. Detailed ownership and methodology
    # remain in the existing case studies, including the validation labels.
    summaries = {
        "cache-bist": "How do you test a fabricated cache when only 26 signal pads are available?",
        "mash-modulator": "Fitting three-stage fractional division into a 2 ns timing budget.",
        "dnn-accelerator": "Distributed SRAMs feed independent channels during depthwise convolution.",
        "axi-traffic": "Configurable memory traffic for bandwidth and latency evaluation.",
        "test-automation": "Excel-driven firmware verification and reporting.",
        "ai-on-chip": "Exploring how shared precision, dataflow and attention change inference cost.",
        "pll": "Designing a stable serializer clock while limiting reference spurs.",
        "sdr-link": "Recovering scattered symbols from a real radio capture.",
        "ic-lab": "Placing a Tetris piece and clearing rows in one clock cycle.",
        "fpga-game": "My early Verilog game, with graphics generated by digital logic.",
        "rtl-labs": "The cache coursework that led to a real chip, plus a square-table multiplier.",
    }
    def card(slug):
        p = by_slug[slug]
        kind, date, art_bg, art_fg = CARD_INFO[slug]
        title, contribution, result, validation = RECRUITER_INFO[slug]
        classes = "project-card"
        if p.get("work"):
            classes += " work-card"
        if slug in FEATURED:
            classes += " featured-card"
        if slug == "cache-bist":
            classes += " die-card"
        visual = work_visual(slug) if p.get("work") else ""
        if slug in FEATURED:
            # Show the fabricated die once on the homepage; bench photos live in the case study.
            picture = ('<img src="assets/img/die.webp" width="1400" height="1377" loading="lazy" alt="Microscope photograph of the fabricated 180nm cache die and its gold bond pads">'
                       if slug == "cache-bist" else utilization(True) if slug == "dnn-accelerator" else
                       budget([("Clock to adder input",.13),("Third-stage adder",.58),("Cancellation and output logic",.24),("Output delay",.60),("Clock uncertainty",.10),("Setup slack",.35)], True))
            visual = f'<div class="card-art" style="--f:{art_bg};--o:{art_fg}">{picture}</div>'
        tools = f'<p class="card-tools">{html.escape(FEATURED_TOOLS[slug])}</p>' if slug in FEATURED_TOOLS else ""
        return f'''<a class="{classes}" href="{slug}/">
            {visual}<div class="card-content"><div class="card-meta"><span>{kind}</span><span>{date}</span></div>
            <h3>{html.escape(title)}</h3><p>{html.escape(summaries[slug])}</p>{tools}
            <div class="card-bottom"><div class="result-detail"><span class="result-kind">{html.escape(validation)}</span><strong>{html.escape(result)}</strong></div><span class="card-arrow" aria-hidden="true">↗</span></div></div></a>'''
    timeline = []
    for year, events in TIMELINE:
        entries = []
        for date, slug in events:
            if slug:
                title = f'<a href="../{slug}/">{by_slug[slug]["short"]} <span aria-hidden="true">↗</span></a>'
            else:
                title = '<a href="../#research">UCLA research <span aria-hidden="true">↗</span></a>'
            entries.append(f'<li><span class="timeline-date">{date}</span><div><h3>{title}</h3></div></li>')
        timeline.append(f'<details class="timeline-group" open><summary class="timeline-summary"><span class="timeline-year">{year}</span><span class="timeline-count">{len(entries)} entries</span><span class="timeline-chevron" aria-hidden="true"></span></summary><ol>{"".join(entries)}</ol></details>')
    body = (SRC / "index.html").read_text(encoding="utf8").replace("{{nav}}", nav("")).replace("{{work}}", "".join(card(p["slug"]) for p in PAGES if p.get("work"))).replace("{{featured}}", "".join(card(s) for s in FEATURED)).replace("{{cards}}", "".join(card(s) for s in PROJECT_ORDER if s not in FEATURED)).replace("{{timeline}}", "".join(timeline)).replace("{{gh}}", GH).replace("{{li}}", LI).replace("{{email}}", EMAIL)
    timeline_body = f"""{nav("../", current="timeline")}<header class="wrap timeline-header"><a class="back-to-work" href="../#projects">← Back to work</a><h1>Project Timeline</h1><p>Research, industry work and projects in chronological order.</p></header><main class="wrap timeline-page-content" id="main"><div class="timeline">{"".join(timeline)}</div></main><footer class="home-footer"><div class="wrap"><span>Pei-yu Xie</span><a href="../#projects">Work</a><a href="../#contact">Contact</a></div></footer>"""
    (ROOT / "timeline").mkdir(exist_ok=True)
    (ROOT / "timeline/index.html").write_text(shell("Project Timeline | Pei-yu Xie", "Chronology of engineering projects and research.", timeline_body, "../", "#302b27", "#fffdf9", page_class="home-page timeline-page"), encoding="utf8", newline="\n")
    (ROOT / "index.html").write_text(shell("Pei-yu Xie | Digital IC Design, ASIC Physical Design & AI Hardware", "Electrical and Computer Engineering at UCLA. Engineering projects in digital IC design, ASIC physical design and AI hardware.", body, "", "var(--bg)", "var(--ink)", f'<script src="assets/home.js?v={HOME_JS_VERSION}" defer></script>'), encoding="utf8", newline="\n")


def check():
    """Every local link, image and anchor must exist."""
    bad = 0
    for f in [ROOT / "index.html", ROOT / "timeline/index.html", *(ROOT / p["slug"] / "index.html" for p in PAGES)]:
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
    print("built", len(PAGES) + 2, "pages,", n, "problems")
    sys.exit(bool(n))
