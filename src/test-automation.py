flow = diagram(1080, 270, [
    ("b", 10, 60, 160, 70, "Excel sheet", "one step per row"), ("a", "M170 95H238"), ("b", 240, 60, 180, 70, "Test runner", "Python", "k"), ("a", "M420 95H488"), ("b", 490, 60, 180, 70, "Modbus helpers", "read, write, wait", "k"),
    ("a", "M670 95H768"), ("t", 719, 83, "RS-485", "middle"), ("b", 770, 60, 130, 70, "Motor drive", "firmware under test"), ("a", "M900 95H948"), ("b", 950, 60, 120, 70, "Motor", ""),
    ("b", 240, 190, 180, 60, "HTML report", "always completed", "k"), ("a", "M330 130V188"), ("a", "M240 115H205V220H90V132"), ("t", 98, 240, "PASS or FAIL per row"),
], "An Excel sheet drives a Python runner, which talks to the motor drive over RS-485 and writes a report", "m9")
def row(a, b, c): return f"<div><p><strong>{a}</strong></p><p>{b}</p><p>{c}</p></div>"
BODY = nums([("About 10", "reported users on the team; not independently verified"), ("1 year+", "reported use, then maintained by the next intern; not independently verified")]) + f"""
<section><div class="wrap"><div class="head"><h2>Test framework architecture</h2><p>Each Excel row specifies a register operation and acceptable values, allowing engineers to author tests without modifying Python.</p></div>{flow}</div></section>

<section class="demo" id="demo" data-demo="bench"><div class="wrap"><div class="head"><h2>Simulated drive test runner</h2><p>Pick a fault and start the test. Watch which rows run, which are skipped and what the report says.</p></div>
<div class="ctl"><label for="t-f">Fault in the drive<select id="t-f"><option value="none">None</option><option value="volt">Supply voltage too high</option><option value="fan">Fan does not start</option><option value="hot">Drive runs hot</option><option value="cable">Cable comes loose at row 6</option></select></label><button type="button" class="go" id="t-go">Run test</button></div>
<div class="tbl"><table class="steps"><thead><tr><th>Row</th><th>Step</th><th>Accepts</th><th>Condition</th><th>Reading</th><th>Result</th></tr></thead><tbody id="t-b"></tbody></table></div><p class="out" id="t-o" aria-live="polite"></p><p style="font-size:15px">The steps and values are made up for this page.</p></div></section>

<section><div class="wrap"><div class="head"><h2>Conditional execution and reporting</h2><p>The runner supports conditional execution and generates a report even when communication fails.</p></div>
<div class="log"><div><p>Feature</p><p>What it does</p><p>Purpose</p></div>
{row("Stop condition", "Ends the whole test when a reading passes a threshold.", "A drive in a bad state is not pushed further.")}
{row("What-if condition", "Jumps to another row when a step fails.", "Remaining applicable tests can continue.")}
{row("Wait until", "Holds a step until, for example, the motor reaches its speed.", "Readings are taken when they mean something.")}
{row("Report on error", "Stops at a failed command, but still completes the report.", "The report identifies the command and reason for termination.")}</div></div></section>

<section><div class="wrap two even"><div><h2>Equipment communication</h2><p>Wrapped a Python Modbus library over <span class=nb>RS-485</span> with read, write and wait operations tailored to the test framework.</p><p>We demonstrated it to the other engineers, and their feedback shaped the next version.</p></div><div><h2>Potential improvements</h2><p>Log raw communication errors and retry timeouts separately from genuine test failures. Parallel runners would allow separate drives to be tested independently.</p></div></div></section>"""
