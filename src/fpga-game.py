vid = diagram(1080, 300, [
    ("b", 10, 30, 150, 60, "PS/2 keyboard", ""), ("b", 10, 120, 150, 60, "Push buttons", ""), ("b", 220, 30, 150, 60, "Serial receiver", "11-bit frames"), ("b", 220, 120, 150, 60, "Debounce", ""),
    ("a", "M160 60H218"), ("a", "M160 150H218"), ("b", 440, 60, 190, 90, "Game logic", "states, flight, collisions", "k"), ("a", "M370 60H405V90H438"), ("a", "M370 150H405V120H438"),
    ("b", 700, 60, 160, 90, "Pixel priority", "which sprite is on top?", "k"), ("a", "M630 105H698"), ("b", 930, 75, 140, 60, "VGA output", "12-bit color"), ("a", "M860 105H928"),
    ("b", 440, 210, 190, 60, "Sync generator", "25 MHz pixel clock"), ("b", 700, 210, 160, 60, "6 sprite ROMs", "60 × 60 pixels"), ("a", "M630 240H698"), ("a", "M780 210V152"), ("a", "M535 210V152"),
    ("t", 930, 232, "Score on 7-segment"), ("t", 930, 252, "Effects on 16 LEDs"),
], "Inputs feed the game logic, which drives a pixel pipeline with sprite ROMs and a sync generator", "m7")
BODY = nums([("0", "processors or frame buffers"), ("60 Hz", "VGA controller design target"), ("25 MHz", "pixel clock"), ("6", "sprites held in on-chip memory")]) + f"""
<section class="demo" id="demo" data-demo="game"><div class="wrap"><div class="head"><h2>Interactive FPGA game model</h2><p>Browser model of the FPGA game logic and pixel pipeline; artwork is redrawn.</p></div>
<div class="game"><canvas id="g-c" width="480" height="480" tabindex="0" aria-label="Game board. Arrow up and down move the bird, left and right change the height of the arc, space shoots."></canvas>
<div><p class="lab">Level</p><div class="seg"><button type="button" data-lv="1">1: blocks</button><button type="button" data-lv="2">2: pigs</button></div>
<p class="lab">Bird, and how many are left</p><div class="seg"><button type="button" data-bird="red">Red <span></span></button><button type="button" data-bird="chuck">Yellow <span></span></button><button type="button" data-bird="bomb">Black <span></span></button></div>
<p class="lab">Launch height</p><div class="seg"><button type="button" data-act="up">Up</button><button type="button" data-act="down">Down</button></div>
<p class="lab">Arc height: <strong id="g-peak"></strong></p><div class="seg"><button type="button" data-act="less">Lower</button><button type="button" data-act="more">Higher</button></div>
<div data-l2><p class="lab" id="g-dir"></p><div class="seg"><button type="button" data-act="turn">Turn</button><button type="button" data-act="left">Left</button><button type="button" data-act="right">Right</button></div></div>
<div class="seg" style="margin-top:22px"><button type="button" class="go" data-act="shoot">Shoot</button><button type="button" id="g-re">Restart</button></div><p class="out" id="g-t" aria-live="polite"></p></div></div>
<p style="font-size:15px">Click the board to use the keyboard: up and down move, left and right set the arc, space shoots.</p></div></section>

<section><div class="wrap"><div class="head"><h2>FPGA architecture</h2><p>The game logic updates object state; the VGA pixel pipeline generates a pixel every 40 ns.</p></div>{vid}</div></section>

<section><div class="wrap two even"><div><h2>Design choices</h2><p>An 8×8 grid simplifies collision checks to coordinate comparisons. ROM sprites and transparency priority logic produce pixels directly, without a frame buffer. The finite-state machine accepts controls only during aiming.</p></div>
<div><h2>VGA timing</h2><p>Designed around a 60 Hz VGA controller and 25 MHz pixel clock. The coursework implementation adapted the horizontal line length to the game board.</p><p>The physical monitor displayed the game, but the modified horizontal timing was not verified for strict 60 Hz compliance.</p>{bars([("My line", 640, "640 clocks"), ("Standard line", 800, "800 clocks")], (0,))}</div></div></section>

<section><div class="wrap"><h2>Design limitations</h2><ul class="plain"><li><strong>Split the top module.</strong> Separating game logic, rendering and scoring would improve module-level verification.</li><li><strong>Use the standard video timing,</strong> with the board centered inside it.</li><li><strong>Synchronize the keyboard clock.</strong> PS/2 has its own clock, and I would now treat it as a proper clock-domain crossing.</li></ul></div></section>"""
