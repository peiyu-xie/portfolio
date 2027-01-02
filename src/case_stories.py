"""Editorial case introductions and prioritized evidence, derived from the project writeups.

All original evidence remains in the individual project source files. Headings in
the first list are prioritized in the disclosure list; all original sections
remain available as independently expandable technical details.
"""
STORIES = {
    "cache-bist": dict(
        hook="On a pad-limited chip, a failing external interface does not necessarily mean the cache core is broken. Built-in self-test gave us another way to investigate.",
        role="I designed the cache and BIST RTL and handled synthesis. Shu-Wei Chen designed and soldered the test PCB; we shared physical implementation and silicon testing.",
        label="Silicon bring-up · UCLA",
        open=["BIST and external interface"],
        demo_open=True,
        intro="cache"),
    "mash-modulator": dict(
        hook="A fractional-N divider must vary its integer divide ratio without pushing excessive quantization noise into the band of interest. The hardware challenge was fitting the three-stage MASH into a 2 ns clock period.",
        role="I implemented the RTL, constraints, synthesis, timing and power analysis, and the ratio-verification testbench.",
        label="Digital arithmetic · Pre-layout STA",
        open=["Critical path and timing", "MASH architecture and noise cancellation"],
        demo_open=True),
    "dnn-accelerator": dict(
        hook="Depthwise convolution reduces arithmetic but can leave processing elements waiting for data. We changed the memory organization rather than simply adding more multipliers.",
        role="I co-designed the PE array and SRAM RTL with Shu-yu Chou in NCU’s AIoT Lab, advised by Prof. Jin-Fu Li. The research received an undergraduate project Honorable Mention.",
        label="AIoT Lab · Architecture & RTL",
        open=["Depthwise dataflow bottleneck", "Accelerator architecture", "Area and bandwidth trade-offs"],
        demo_open=True,
        intro="dnn"),
    "axi-traffic": dict(
        hook="To measure an interconnect, the requests themselves need to be controlled and repeatable. At MediaTek I developed the configurable AXI4 transaction generation logic that makes that possible.",
        role="I worked in the External Memory Interface (EMI) group, implemented Verilog address and transfer-length controls for random, sequential and burst traffic, and verified AXI4 behavior in RTL simulation and waveforms.",
        label="Industry · MediaTek",
        open=["Configuration and architecture", "Correctness and verification"],
        demo_open=True,
        intro="axi"),
    "test-automation": dict(
        hook="The useful automation was not just running a Python script faster. It was making firmware tests configurable by engineers who could edit a spreadsheet without touching the code.",
        role="I implemented the equipment communication, test runner, conditional execution and HTML reports, based on an engineer’s proposal. I also performed EMC and signal-integrity testing.",
        label="Industry · Delta Electronics",
        open=["Test framework architecture", "Conditional execution and reporting"],
        demo_open=True),
    "ai-on-chip": dict(
        hook="A model stored once can run at two precisions, but sharing weights is not the only constraint. In my training experiment, shared BatchNorm statistics limited accuracy.",
        role="I developed the low-precision training and accelerator dataflow models independently; the sliding-window attention simulator study was with Chi-yu Chen.",
        label="AI hardware · System-level modeling",
        open=["Dual-precision training", "Accelerator dataflow and utilization"],
        demo_open=False),
    "pll": dict(
        hook="A multi-gigahertz serializer clock is only useful if the loop locks and its spurs stay within specification. The simulated lock transient and spectrum tell that story.",
        role="I co-designed the transistor-level charge-pump PLL with Shu-Wei Chen for a half-rate wireline transmitter.",
        label="Mixed-signal · Circuit simulation",
        open=["Lock transient", "Output spectrum and phase noise"],
        demo_open=False),
    "sdr-link": dict(
        hook="At higher sampling rates, a single equalizer tap was not enough. The actual constellation plots show why the additional taps mattered.",
        role="I implemented the Python/NumPy transmitter and receiver processing and tested it on ADALM-Pluto radios.",
        label="Communications · Measured radio capture",
        open=["Equalization results at 60 MHz"],
        demo_open=False),
    "ic-lab": dict(
        hook="Instead of moving a Tetris piece down one row at a time, I calculated its final position and cleared rows in a single clock cycle. The hard part was keeping that path fast and proving the logic correct.",
        role="I implemented three IC Lab exercises in Verilog, adapted the flow to 16nm and developed the Tetris testbench.",
        label="RTL design · Verification",
        open=["Single-cycle Tetris architecture", "Functional verification", "RTL optimizations"],
        demo_open=True),
    "fpga-game": dict(
        hook="This was one of my first projects in Verilog: a game that responds to keyboard input and draws graphics without a processor or frame buffer. It made digital logic tangible to me.",
        role="I built game logic, ROM graphics, keyboard input and LED effects with Po-lin Chen, adapting course-provided video synchronization and debouncing.",
        label="Early FPGA project · NCU",
        open=["FPGA architecture", "Design choices"],
        demo_open=True,
        demo_first=True),
    "rtl-labs": dict(
        hook="The fabricated cache began as a much smaller coursework exercise. Comparing the two designs shows what had to change when the logic moved from a homework testbench to a pad-limited chip.",
        role="These are individual RTL, circuit and physical-design assignments from NCU.",
        label="Early experiments · RTL & VLSI",
        open=["16nm cache and 180nm tapeout", "LUT multiplier implementation"],
        demo_open=False),
}
