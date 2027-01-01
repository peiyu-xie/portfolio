"""Concise engineering stories grounded in the existing case-study write-ups.

The detailed source pages remain the evidence. No new measurements are inferred.
"""
# Problem, architecture, engineering decision, validated result, lesson, featured evidence heading.
CASE_OVERVIEWS = {
    "cache-bist": (
        "A fully associative cache must compare all stored tags at once. With a limited pad frame, testing that logic through the external bus is challenging.",
        "A 32-entry CAM-based cache with 128-bit lines, serial data converters, a pattern generator, a signature register and a BIST controller.",
        "We bypassed the external data bus during BIST to isolate core behavior. We also distinguished internal timing from the board-level interface when diagnosing failures.",
        "The BIST result above is the highest frequency tested, not a claimed maximum frequency. Room-temperature measurements covered 1.62–1.98 V. External bus read/write passed separately up to 31.25 MHz.",
        "Verify internal and I/O timing separately. A registered Hit output, a valid bit per entry and more comprehensive BIST entry coverage would improve the next revision.",
        "It passed at every supply and frequency we tested",
    ),
    "mash-modulator": (
        "A fractional-N PLL needs a noninteger average divide ratio even though its divider accepts integers. Modulating the divider adds quantization noise.",
        "Three cascaded 16-bit accumulators feed a carry-cancellation network and an output adder, producing an integer sequence with the intended fractional average.",
        "A third-order MASH shapes quantization noise toward higher frequencies. Timing analysis identified the third-stage adder as the main speed bottleneck.",
        "The timing figures above come from pre-layout STA, using an ideal clock and no wire load. Five target ratios were checked in RTL simulation; there was no fabricated silicon.",
        "The critical path, rather than the overall slack alone, points to the next optimization. A faster adder or output register would need fresh timing and functional checks.",
        "The average is right",
    ),
    "dnn-accelerator": (
        "On a conventional single-buffer PE array, depthwise convolutions can leave most columns idle because each channel needs its own input data.",
        "Repeatable units place an SRAM between two PE columns; the same array supports standard, pointwise and depthwise convolution.",
        "Local SRAM buffers let individual columns receive separate inputs during depthwise layers. Adding rows rather than columns can limit area growth, but increases the local bandwidth demand.",
        "The reported utilization is for an 8×4 array in steady-state depthwise dataflow, excluding start-up cycles. The array and SRAM connections were verified in RTL simulation and synthesized in 90 nm.",
        "Utilization must be evaluated alongside SRAM access, area and bandwidth. The controller and DRAM interface were unfinished; the next step is to evaluate full-network performance and energy.",
        "The architecture",
    ),
    "axi-traffic": (
        "Measuring a shared memory interconnect requires repeatable, configurable requests rather than uncontrolled application traffic.",
        "A configurable Verilog transaction generator drives an AXI4 master with selected address patterns and transfer sizes, supporting bandwidth and latency evaluation.",
        "Burst boundary rules, handshakes and repeatable configurations are essential: a generator error could masquerade as an interconnect error.",
        "Random, sequential and burst requests were verified through RTL simulation and waveform analysis. The public demo is illustrative and contains no MediaTek performance data.",
        "Report traffic conditions alongside throughput and validate the tool itself. The proprietary implementation and measurements remain confidential.",
        "Where it sits",
    ),
    "test-automation": (
        "Manual motor-drive firmware tests could occupy engineers for hours and required repeated equipment operations and result checks.",
        "An Excel-driven Python runner connects to lab equipment, executes read/write/wait steps, evaluates limits and conditions, and builds a report.",
        "I kept test authoring in Excel so engineers did not need programming knowledge. Conditional execution and failure reporting made unattended runs practical.",
        "About 50% less test time on average for tests run using both the manual and automated methods. The framework also enabled unattended overnight runs.",
        "Distinguish communication timeouts from genuine test failures. Future improvements include raw-error logging, targeted retries and parallel test runners.",
        "The test is a table, not a program",
    ),
    "ai-on-chip": (
        "Moving and storing weights and activations can dominate the cost of AI workloads, and fewer arithmetic operations do not necessarily translate into lower latency.",
        "Three course studies explored dual-precision network training, accelerator dataflow and sliding-window attention using a system-level performance simulator.",
        "We compared alternatives against explicit baselines: shared versus separately stored weights, data reuse patterns, and dense versus sliding-window attention.",
        "CIFAR-100 evaluation achieved 54.67% at 4-bit precision versus 31.93% after rounding. Modeled decode time improved by 1.56× for the stated 8,192-token, batch-16 scenario. These were not silicon performance measurements.",
        "Identify the true bottleneck before optimizing: BatchNorm statistics, lane utilization and memory for output scores mattered alongside weight precision and attention.",
        "Training for both precisions at once",
    ),
    "pll": (
        "A serializer requires a fast clock derived from a slower reference while keeping reference-related spurs within specification.",
        "A transistor-level charge-pump PLL combines a phase detector, charge pump, loop filter, VCO and divider with an output buffer.",
        "An additional divider stage gave the detector and pump more response time. A VCO output buffer isolated the oscillator from divider loading.",
        "Circuit simulation showed 3.03 GHz lock from a 378.8 MHz reference, around 0.4 µs settling and a reference spur near −47 dBc. The PLL was not fabricated.",
        "Evaluate lock range and process corners, characterize jitter of the locked loop, and revisit the oscillator after parasitic extraction.",
        "Checking the output",
    ),
    "sdr-link": (
        "Independent radios have timing, phase and frequency offsets, and channel echoes can corrupt symbols at higher rates.",
        "A Python/NumPy signal-processing chain for ADALM-Pluto radios includes QAM, pulse shaping, synchronization, channel estimation, equalization and OFDM.",
        "I used coarse and fine frequency estimation in sequence and matched the equalizer complexity to the channel; OFDM addresses frequency-selective distortion with per-subcarrier gains.",
        "In a recorded 60 MHz-sampling capture, symbol errors fell from about 54% to zero after moving from a one-tap equalizer to a multi-tap equalizer. This describes that capture, not a universal error-rate guarantee.",
        "Diagnose the constellation and synchronization before treating error rate as a single number; distinguish the channel effect from receiver implementation.",
        "At 60 MHz the channel has an echo",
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
        "The game ran on an Artix-7 FPGA with a VGA monitor. Pixel logic operated on a 25 MHz clock; the project page notes a nonstandard video line timing.",
        "Separate game, rendering and scoring logic into testable modules, use standard VGA timing and treat the keyboard clock as a clock-domain crossing.",
        "From a key press to a pixel",
    ),
    "rtl-labs": (
        "Develop a foundation across RTL, FPGA implementation, transistor-level analysis, synthesis and physical design.",
        "Eight individual labs ranged from combinational and sequential circuits to a table-based multiplier and a fully associative 16 nm cache.",
        "The multiplier used sum and difference square tables rather than a full multiplication lookup; the cache exercise later informed the fabricated version.",
        "The multiplier used 767 table entries; the 4-bit adder was simulated in HSPICE, and the 16 nm cache was placed and routed with +0.973 ns setup slack.",
        "A design that works in coursework still needs careful reset behavior, synthesizable interfaces, and more rigorous verification before fabrication.",
        "From homework to chip",
    ),
}

# Prioritize flagship work and MediaTek; keep other summaries proportional to
# their importance while preserving the original technical material on demand.
DETAILED_CASES = {"cache-bist", "mash-modulator", "dnn-accelerator", "axi-traffic"}

# Each compact story is a deliberately shorter alternative to the six-part
# overview, with role, evidence type, outcome context, and limitations retained.
COMPACT_OVERVIEWS = {
    "test-automation": (
        ("Problem & approach", "Manual motor-drive firmware tests took hours. An Excel-driven Python runner controlled equipment, evaluated limits and generated reports."),
        ("My contribution", "Designed and implemented the communication layer, test runner, conditions and reports; also performed EMC and signal-integrity testing."),
        ("Results & validation", "The time reduction above is the average of tests run manually and with automation. Unattended overnight runs were also enabled."),
        ("Engineering takeaway", "Use conditional execution and failure reporting to make long tests unattended. Distinguish communication timeouts from actual test failures."),
    ),
    "ai-on-chip": (
        ("Problem & approach", "Studied the storage and compute costs of AI through dual-precision training, accelerator dataflow and sliding-window attention."),
        ("My contribution", "Developed the quantization and accelerator model independently; collaborated on the LLM attention simulator study."),
        ("Results & validation", "CIFAR-100 accuracy was 54.67% at 4-bit precision versus 31.93% with rounding. The decode speed above is a modeled result for an 8,192-token, batch-16 scenario, not a silicon measurement."),
        ("Engineering takeaway", "BatchNorm statistics, data reuse and lane utilization can outweigh nominal reductions in precision or operations."),
    ),
    "pll": (
        ("Problem & approach", "Designed a transistor-level charge-pump PLL to derive a multi-gigahertz serializer clock from a slower reference."),
        ("My contribution", "Co-designed the PLL with Shu-Wei Chen and evaluated its circuit behavior."),
        ("Results & validation", "The simulated PLL settled in about 0.4 µs from a 378.8 MHz reference. The lock and spur results above are from circuit simulation, not fabrication."),
        ("Engineering takeaway", "Evaluate lock range, process variation and locked-loop jitter before layout and fabrication."),
    ),
    "sdr-link": (
        ("Problem & approach", "Built a digital radio link with Python synchronization, channel estimation, equalization and OFDM for ADALM-Pluto radios."),
        ("My contribution", "Implemented the signal-processing chain and tested it on real radios."),
        ("Results & validation", "The error-rate improvement above comes from a recorded 60 MHz-sampling capture after multi-tap equalization, not a universal error-rate guarantee."),
        ("Engineering takeaway", "Correct timing and frequency alignment before equalization; use constellation plots to diagnose distinct channel and receiver problems."),
    ),
    "ic-lab": (
        ("Problem & approach", "Translated three course specifications into compact Verilog designs: a Tetris engine, baseball scorekeeper and snack calculator."),
        ("My contribution", "Implemented the designs and adapted synthesis and gate-level verification to a 16 nm flow."),
        ("Results & validation", "Tetris met a 3 ns synthesis clock with no setup margin. The course tests passed in RTL and gate-level simulation; layout was not completed."),
        ("Engineering takeaway", "Simplify arithmetic and state where the specification permits. Timing margin, hold fixes and the new calculator area comparison remain open."),
    ),
    "fpga-game": (
        ("What I built", "Implemented the game logic, graphics pipeline, keyboard receiver and LED effects in Verilog, with project partner Po-lin Chen."),
        ("Key design choice", "Used an 8×8 grid for collision logic and computed VGA pixels on demand without a frame buffer."),
        ("Result & lesson", "Demonstrated on an Artix-7 FPGA. A future revision would use standard VGA timing, separate testable modules and a synchronized keyboard clock."),
    ),
    "rtl-labs": (
        ("What I built", "Eight individual labs spanning RTL, FPGA, transistor-level design, synthesis and physical design."),
        ("Key design choice", "Used square lookup tables for a multiplier and developed a 16 nm cache that later informed the fabricated version."),
        ("Result & lesson", "The multiplier needed 767 table entries and the 16 nm cache was placed and routed with +0.973 ns setup slack. Reset behavior and interfaces needed rethinking for fabrication."),
    ),
}
assert set(CASE_OVERVIEWS) == DETAILED_CASES | set(COMPACT_OVERVIEWS)
