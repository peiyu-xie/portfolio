"""Concise engineering stories grounded in the existing case-study write-ups.

The detailed source pages remain the evidence. No new measurements are inferred.
"""
# Problem, architecture, engineering decision, validated result, lesson, featured evidence heading.
CASE_OVERVIEWS = {
    "cache-bist": (
        "A fully associative cache must compare all stored tags at once. With a limited pad frame, testing that logic through the external bus is challenging.",
        "32-entry CAM with 128-bit lines; BIST compresses 51 responses into a 129-bit signature and returns pass/fail on one pin. Serial converters fit the limited pad count.",
        "We bypassed the external data bus during BIST to isolate core behavior. We also distinguished internal timing from the board-level interface when diagnosing failures.",
        "The BIST result above is the highest frequency tested, not a claimed maximum frequency. Room-temperature measurements covered 1.62–1.98 V. External bus read/write passed separately up to 31.25 MHz.",
        "A known I/O setup path limited sign-off. Registering Hit, adding a valid bit per entry and extending BIST coverage would improve the next revision.",
        "Silicon measurement results",
    ),
    "mash-modulator": (
        "A fractional-N PLL needs a noninteger average divide ratio even though its divider accepts integers. Modulating the divider adds quantization noise.",
        "Three cascaded 16-bit accumulators feed a carry-cancellation network and an output adder, producing an integer sequence with the intended fractional average.",
        "A third-order MASH shapes quantization noise toward higher frequencies. Timing analysis identified the third-stage adder as the main speed bottleneck.",
        "500 MHz synthesis and pre-layout STA: +0.35 ns setup slack, zero hold violations, 173.09 µm² cell area and 0.175 mW in PrimePower. Five ratios were checked by RTL simulation. No silicon measurement.",
        "Ideal clock and no wire load were assumed. A faster third-stage adder or output register would need fresh timing and functional verification after layout.",
        "Fractional ratio verification",
    ),
    "dnn-accelerator": (
        "On a conventional single-buffer PE array, depthwise convolutions can leave most columns idle because each channel needs its own input data.",
        "Repeatable units place an SRAM between two PE columns; the same array supports standard, pointwise and depthwise convolution.",
        "Local SRAM buffers let individual columns receive separate inputs during depthwise layers. Adding rows rather than columns can limit area growth, but increases the local bandwidth demand.",
        "The 8×4 array reaches full steady-state utilization on depthwise layers, excluding start-up. TSMC 90 nm synthesis at 100 MHz reported +1.75 ns setup slack and 738,066 µm² cell area; verified in RTL simulation.",
        "The array and buffers were verified, but the controller, DRAM interface and layout were unfinished. Full-network throughput and energy remain unmeasured.",
        "Accelerator architecture",
    ),
    "axi-traffic": (
        "The EMI team needed repeatable, configurable requests to evaluate shared-memory interconnect bandwidth and latency.",
        "Configurable transaction generation drives an AXI4 master with random, sequential and burst access patterns, adjustable address ranges and transfer lengths.",
        "Address-boundary checks, burst formation and AXI4 handshakes must remain correct across configurations. A generator error could be mistaken for an interconnect issue.",
        "RTL simulation verified protocol compliance, handshake behavior and transaction throughput across traffic configurations. Waveform analysis supported debugging.",
        "The implementation and measured MediaTek performance are confidential. The public architecture diagram and interactive examples illustrate the general AXI4 concepts only.",
        "System architecture",
    ),
    "test-automation": (
        "Manual motor-drive firmware tests could occupy engineers for hours and required repeated equipment operations and result checks.",
        "An Excel-driven Python runner connects to lab equipment, executes read/write/wait steps, evaluates limits and conditions, and builds a report.",
        "I kept test authoring in Excel so engineers did not need programming knowledge. Conditional execution and failure reporting made unattended runs practical.",
        "About 50% less test time on average for tests run using both the manual and automated methods. The framework also enabled unattended overnight runs.",
        "Distinguish communication timeouts from genuine test failures. Future improvements include raw-error logging, targeted retries and parallel test runners.",
        "Test framework architecture",
    ),
    "ai-on-chip": (
        "Moving and storing weights and activations can dominate the cost of AI workloads, and fewer arithmetic operations do not necessarily translate into lower latency.",
        "Three course studies explored dual-precision network training, accelerator dataflow and sliding-window attention using a system-level performance simulator.",
        "We compared alternatives against explicit baselines: shared versus separately stored weights, data reuse patterns, and dense versus sliding-window attention.",
        "CIFAR-100 evaluation achieved 54.67% at 4-bit precision versus 31.93% after rounding. Modeled decode time improved by 1.56× for the stated 8,192-token, batch-16 scenario. These were not silicon performance measurements.",
        "Identify the true bottleneck before optimizing: BatchNorm statistics, lane utilization and memory for output scores mattered alongside weight precision and attention.",
        "Dual-precision training",
    ),
    "pll": (
        "A serializer requires a fast clock derived from a slower reference while keeping reference-related spurs within specification.",
        "A transistor-level charge-pump PLL combines a phase detector, charge pump, loop filter, VCO and divider with an output buffer.",
        "An additional divider stage gave the detector and pump more response time. A VCO output buffer isolated the oscillator from divider loading.",
        "Circuit simulation showed 3.03 GHz lock from a 378.8 MHz reference, around 0.4 µs settling and a reference spur near −47 dBc. The PLL was not fabricated.",
        "Evaluate lock range and process corners, characterize jitter of the locked loop, and revisit the oscillator after parasitic extraction.",
        "Output spectrum and phase noise",
    ),
    "sdr-link": (
        "Independent radios have timing, phase and frequency offsets, and channel echoes can corrupt symbols at higher rates.",
        "A Python/NumPy signal-processing chain for ADALM-Pluto radios includes QAM, pulse shaping, synchronization, channel estimation, equalization and OFDM.",
        "I used coarse and fine frequency estimation in sequence and matched the equalizer complexity to the channel; OFDM addresses frequency-selective distortion with per-subcarrier gains.",
        "In a recorded 60 MHz-sampling capture, symbol errors fell from about 54% to zero after moving from a one-tap equalizer to a multi-tap equalizer. This describes that capture, not a universal error-rate guarantee.",
        "Diagnose the constellation and synchronization before treating error rate as a single number; distinguish the channel effect from receiver implementation.",
        "Equalization results at 60 MHz",
    ),
    "ic-lab": (
        "Three compact digital systems needed to satisfy strict functional specifications while controlling timing and area.",
        "Verilog designs for a Tetris engine, baseball scorekeeper and combinational purchase calculator were adapted to a 16 nm synthesis flow.",
        "I computed the Tetris landing position directly instead of stepping down the field. In the other designs I removed unnecessary arithmetic and state.",
        "The Tetris design placed a piece and cleared rows in one cycle and met a 3 ns synthesis clock with no setup margin. The course tests passed in RTL and gate-level simulation; layout was not completed.",
        "Timing margin, modular verification, and synthesis consequences of RTL operators all matter. Hold fixes and a new area comparison remain open.",
        "Results from synthesis",
    ),
    "fpga-game": (
        "Build a responsive interactive game entirely in digital logic without a processor or frame buffer.",
        "PS/2 and button inputs feed game logic and a VGA pixel pipeline that selects colored sprites from ROM.",
        "An 8×8 coordinate grid simplified collision checks; the renderer generated pixels on demand rather than storing a frame.",
        "The game ran on an Artix-7 FPGA with a VGA monitor. It used a 25 MHz pixel clock and a 60 Hz VGA controller design; the custom line timing was not validated for strict 60 Hz compliance.",
        "Separate game, rendering and scoring logic into testable modules, use standard VGA timing and treat the keyboard clock as a clock-domain crossing.",
        "FPGA architecture",
    ),
    "rtl-labs": (
        "Develop a foundation across RTL, FPGA implementation, transistor-level analysis, synthesis and physical design.",
        "Eight individual labs ranged from combinational and sequential circuits to a table-based multiplier and a fully associative 16 nm cache.",
        "The multiplier used sum and difference square tables rather than a full multiplication lookup; the cache exercise later informed the fabricated version.",
        "The multiplier used 767 table entries; the 4-bit adder was simulated in HSPICE, and the 16 nm cache was placed and routed with +0.973 ns setup slack.",
        "A design that works in coursework still needs careful reset behavior, synthesizable interfaces, and more rigorous verification before fabrication.",
        "16nm cache and 180nm tapeout",
    ),
}

# Prioritize flagship work and MediaTek; keep other summaries proportional to
# their importance while preserving the original technical material on demand.
DETAILED_CASES = {"cache-bist", "mash-modulator", "dnn-accelerator", "axi-traffic"}

# Each compact story is a deliberately shorter alternative to the six-part
# overview, with role, evidence type, outcome context, and limitations retained.
COMPACT_OVERVIEWS = {
    "test-automation": (
        ("Problem & approach", "Manual motor-drive firmware tests took hours. I built an Excel-driven Python runner with Modbus/RS-485 communication and automatic limit checks."),
        ("My contribution", "An engineer proposed the tool; I implemented the communication layer, runner, conditions and HTML reports. I also performed EMC and signal-integrity testing."),
        ("Results & validation", "The time reduction above is the average of tests run manually and with automation. Unattended overnight runs were also enabled."),
        ("Design choice", "Conditional branches and report-on-error handling enabled unattended tests; communication timeouts need to be distinguished from genuine failures."),
    ),
    "ai-on-chip": (
        ("Problem & approach", "Compared shared 4/8-bit model training and accelerator dataflows; extended a sliding-window attention performance model."),
        ("My contribution", "Developed training and accelerator models independently; extended RAPID-LLM with Chi-yu Chen for the attention study."),
        ("Results & validation", "CIFAR-100 accuracy was 54.67% at 4-bit precision versus 31.93% with rounding. The decode speed above is a modeled result for an 8,192-token, batch-16 scenario, not a silicon measurement."),
        ("Design trade-offs", "Shared BatchNorm statistics limited dual-precision accuracy; lane utilization limited depthwise speedup. Energy, latency and memory figures are modeled."),
    ),
    "pll": (
        ("Problem & approach", "Designed a transistor-level charge-pump PLL to derive a multi-gigahertz serializer clock from a slower reference."),
        ("My contribution", "Co-designed the PLL with Shu-Wei Chen as part of a half-rate transmitter with serializer and equalizing driver."),
        ("Results & validation", "From a 378.8 MHz reference, the simulated PLL settled in about 0.4 µs and supports a nominal 6 Gb/s half-rate transmitter against a 5 Gb/s target. Not fabricated."),
        ("Design limitations", "Lock range and process variation still need evaluation. Only free-running VCO phase noise was evaluated, not locked-loop jitter."),
    ),
    "sdr-link": (
        ("Problem & approach", "Developed a Python/NumPy radio chain for ADALM-Pluto: QAM, pulse shaping, synchronization, equalization and OFDM."),
        ("My contribution", "Implemented the transmitter and receiver signal-processing blocks and tested them on real radios."),
        ("Results & validation", "The error-rate improvement above comes from a recorded 60 MHz-sampling capture after multi-tap equalization, not a universal error-rate guarantee."),
        ("Design choice", "Used coarse/fine frequency estimation before equalization and a multi-tap equalizer to correct channel distortion."),
    ),
    "ic-lab": (
        ("Problem & approach", "Self-study exercises from NYCU’s 2024 IC Lab: Tetris, baseball scorekeeping and a combinational snack calculator."),
        ("My contribution", "Implemented the three designs in Verilog in October 2026; adapted the original 180 nm constraints and scripts to a 16 nm synthesis and gate-level verification flow."),
        ("Results & validation", "Tetris met a 3 ns synthesis clock with no setup margin. The course tests passed in RTL and gate-level simulation; layout was not completed."),
        ("Design limitations", "Tetris has no setup margin, small hold violations remain in clocked designs, and the revised calculator has not been re-synthesized."),
    ),
    "fpga-game": (
        ("My contribution", "Implemented game logic, ROM graphics, keyboard input and LED effects in SystemVerilog/Verilog with Po-lin Chen. Adapted course-provided video sync and debouncing."),
        ("Key design choice", "Used an 8×8 grid for collision logic and computed VGA pixels on demand without a frame buffer."),
        ("Results & validation", "Demonstrated on an Artix-7 FPGA with a 60 Hz VGA controller design. The custom line timing needs strict refresh-rate verification."),
    ),
    "rtl-labs": (
        ("My contribution", "Individual coursework in RTL, HSPICE transistor-level simulation, synthesis and physical implementation using Vivado and Design Compiler."),
        ("Key design choice", "Used square lookup tables for a multiplier and developed a 16 nm cache that later informed the fabricated version."),
        ("Results & validation", "The multiplier needed 767 table entries; the placed-and-routed 16 nm cache achieved +0.973 ns setup slack. The design later informed the 180 nm tapeout."),
    ),
}
assert set(CASE_OVERVIEWS) == DETAILED_CASES | set(COMPACT_OVERVIEWS)
