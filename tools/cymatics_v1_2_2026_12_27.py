# -*- coding: utf-8 -*-
"""Cymatics corrections (preprint working version 1.2) and the low-cost bench tests (Michael, 27 Dec 2026:
"incorporate the changes that you can ... cheap easy wins that we can try").

Eight transducers instead of four for the shells; the rigid-wall radii for beads in liquid withdrawn; droplet
size, pressure, settling time and residual-acceleration needs restated; costs brought in line with the paper's
itemized budget and Zero-G's posted prices; bench tests CYM-001A to C stated before any measurement.
All numbers come from the chamber model (cymatics-model.js). The Zenodo links still point to version 1.1,
which stays the published version until 1.2 is posted. Every old string must match exactly once. Run once."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = {}
def r(page, old, new): E.setdefault(page, []).append((old, new))

# ── program page ──
P = "program-cymatics.html"
r(P, '<span class="stat-value">&lt;$1k</span>\n                <span class="stat-label">Phase 1 cost to begin ground-based prototype work</span>',
     '<span class="stat-value">&lt;$300</span>\n                <span class="stat-label">Estimated parts cost of the first bench test, with no flight and no particles</span>')
r(P, "The gap it fills is observational, not theoretical.",
     "The gap it fills is observational, not theoretical: the radiation force in a spherical chamber was worked out by Barmatz and Collas in 1985, and particles in simpler sound fields have already been flown on parabolic flights (Hawkes and others, 1998). We have not found a flight experiment that images the pattern of a whole resonating sphere, but our literature search is not complete and we make no claim to be first.")
r(P, "Particles respond exclusively to acoustic radiation pressure, the force exerted by the sound field itself.",
     "Particles respond mainly to acoustic radiation pressure, the force exerted by the sound field itself.")
r(P, "at nearby resonances</li>\n                        <li>Two-frequency patterns", "at nearby resonances, when one set of four transducers is driven</li>\n                        <li>Two-frequency patterns")
r(P, "<p>A transparent sphere with a tetrahedral transducer array and a particle medium, designed to test the visualization approach and establish baseline measurements under gravity. This phase validates the instrumentation and identifies any design issues before committing to microgravity testing.</p>",
     "<p>Phase 1 starts with sound alone. The sound field does not depend on gravity, so a small speaker and a microphone inside an air-filled sphere can test the chamber model on a bench. The three <a href=\"#bench-tests\">bench tests</a> below come first because they cost the least and test the most.</p>")
r(P, "<p>Under gravity most particle media settle, which confirms the setup is working. Polystyrene beads in salt water matched to their density have no net weight, however, so they follow the acoustic force on the ground and let Phase 1 test the shell predictions before any flight.</p>",
     "<p>Particles come next. Polystyrene beads in salt water matched to their density have almost no net weight, so they can follow the acoustic force on the ground. A thin wall is not rigid against a liquid, so the shell radii for an air-filled chamber do not apply: beads are predicted to sit at r = m&middot;c/(2f), where f is the measured resonance and c the measured speed of sound in the brine. This test uses a sphere about 5 cm across at about 60 kHz, because the force in a large liquid-filled sphere is too weak to move beads in a reasonable time.</p>")
r(P, "<p>Phase 1 also runs the same chamber in more than one medium:", "<p>Phase 1 then compares more than one liquid in the small sphere:")
r(P, '<span class="phase-cost">Under $1,000: can begin now</span>', '<span class="phase-cost">About $1,500 in all; bench tests can begin now</span>')
r(P, "A session of 30 to 35 arcs covers each predicted pattern: one, two and three shells, the four, twelve and twenty-four cluster patterns, and a two-frequency test.",
     "A plan of 35 arcs covers each predicted pattern: one, two and three shells, the four, twelve and twenty-four cluster patterns, and a two-frequency test. The number of arcs per flight depends on the provider, so this may take more than one flight.")
r(P, "at a pressure amplitude of at least 3 kPa so that particles reorganize within the arc.",
     "at a peak pressure amplitude of at least 3 kPa, and preferably 6 kPa, with water droplets about 200 micrometers across, so that particles reorganize within the arc. The chamber has eight transducers at the corners of a cube: all eight for the shells, one set of four for the clusters. An aircraft is not perfectly weightless, so acceleration is logged and arcs above a limit fixed in advance are excluded.")
r(P, '<span class="phase-cost">Estimated $50,000 to $150,000</span>',
     '<span class="phase-cost">Estimated $95,000 to $155,000</span>\n                <p style="margin-top:0.75rem;">Zero-G&rsquo;s posted research prices, before tax, were $10,300 for one handheld seat and $60,200 for a 5 by 10 foot section when checked on 27 December 2026. A handheld seat could test the pressure, droplet and camera systems before the full campaign.</p>')
BENCH = """
        <div class="predictions-box" id="bench-tests" style="scroll-margin-top:90px;" data-aos="fade-up">
            <h4>First bench tests: CYM-001A, B and C</h4>
            <p style="color: var(--text-dark); margin-bottom: 0.75rem;">Stated on 27 December 2026, before any measurement. The numbers come from the open <a href="cymatics-model.js">chamber model</a>. This is textbook acoustics, so a match would not be a discovery. It would show that the model describes a real chamber, and that we can state a prediction, measure it and publish the result.</p>
            <ul>
                <li><strong>A. The three-peak test.</strong> One small speaker on the wall of an air-filled sphere and one small microphone at the exact center. Sweep the pitch. Every mode except the shell modes is silent at the center, so only three strong peaks should appear below ka = 11.4, with frequencies in the ratio 1 : 1.719 : 2.427. For a 30 cm sphere at 20 &deg;C they are near 1,635, 2,811 and 3,968 Hz. The ratio does not depend on the size of the sphere, the temperature or the gas. Small extra peaks mean the microphone is off center. <em>Counts against the model:</em> either ratio more than 2 percent off.</li>
                <li><strong>B. The silent-shell test.</strong> Hold the pitch at the first peak and slide the microphone outward, at right angles to the speaker. The sound should fall almost to nothing at 0.699 of the radius and rise again beyond it. <em>Counts against the model:</em> a minimum more than 5 percent of the radius away from 0.699.</li>
                <li><strong>C. The eight-speaker test.</strong> Eight small speakers at the corners of a cube, wired as two sets of four. Put the microphone 0.75 of the way from the center toward a corner whose speaker is off, at the l = 3 resonance (0.46 percent above the first peak). Switching from four speakers to all eight, at the same level each, should make the sound there drop by at least a factor of 3, even with speakers mismatched by 20 percent. Meanwhile the first peak at the center should double. <em>Counts against the design:</em> a drop smaller than 3.</li>
            </ul>
            <p style="color: var(--text-dark); margin-top: 1rem; font-size: 0.92rem;"><strong>Estimated parts:</strong> tests A and B, $100 to $300, depending mainly on the microphone; test C, a further $100 to $200. These are planning estimates, not quotes. Every sweep, including ones that do not match, goes in the <a href="results-cymatics.html">Results Log</a>.</p>
        </div>
"""
r(P, "    </div>\n</section>\n\n<!-- Theoretical Context -->", BENCH + "    </div>\n</section>\n\n<!-- Theoretical Context -->")
r(P, "contributions to refining this approach are welcome before Phase 1 begins.</p>",
     "contributions to refining this approach are welcome.</p>\n            <p style=\"margin-top:0.75rem;\"><strong>Revised 27 December 2026.</strong> Further work with the chamber model corrected the transducer layout, the bead test, the droplet size, the pressure and the costs shown here. The predictions for the air-filled chamber did not change. The new figures are model estimates that no outside specialist has checked yet, and no experimental data existed before or after the revision. They will be posted as preprint version 1.2; version 1.1 is still the published version.</p>")
r(P, "Phase 1 ground-based prototype work can begin immediately at low cost. The methodology for Phase 1 is preliminary and the transducer configuration and particle medium are open to revision before prototyping begins.",
     "No measurements have been made yet. The Phase 1 bench tests can begin at low cost. The methodology beyond them is preliminary and open to revision.")
r(P, "(the same l and m, combined as the model gives for the tetrahedral drive)", "(the same l and m, combined as the model gives for the set of transducers being driven)")

# ── testing schedule ──
T = "testing-schedule.html"
r(T, "PHASE 1 NOW · PHASE 2: 1-3 YEARS", "PHASE 1 NEXT · PHASE 2: 1-3 YEARS")
r(T, "We know of no experiment that has visualized the complete three-dimensional node surface topology in an unbiased medium.",
     "The theory for a spherical chamber is established (Barmatz and Collas, 1985). In a search that is not yet complete, we have not found a microgravity experiment that images the particle pattern of a whole resonating sphere.")
r(T, "            <p><strong>Specific Claims (Standard Acoustic Physics, No Framework Required):</strong></p>\n\n            <div class=\"prediction-details\">\n              <div class=\"detail-box\">\n                <h4>Prediction 1: One Particle Shell",
     "            <p><strong>Revised 27 December 2026:</strong> The predictions for the air-filled chamber are unchanged. The shell radii given earlier for polystyrene in water (0.684a) and density-matched beads (0.699a) are withdrawn, because they assumed a rigid wall and a thin wall is not rigid against a liquid. The chamber now has eight transducers, so that the single shell does not depend on near-perfect tuning. The new figures are model estimates, not yet checked by an outside specialist, and will be posted as preprint version 1.2. No experimental data existed for any version.</p>\n\n            <p><strong>Specific Claims (Standard Acoustic Physics, No Framework Required):</strong></p>\n\n            <div class=\"prediction-details\">\n              <div class=\"detail-box\">\n                <h4>Prediction 1: One Particle Shell")
r(T, "and in-phase tetrahedral drive does not excite it. The first radially", "and the transducers driven in phase do not excite it. The first radially")
r(T, "0.587a for water mist in air, 0.463a for soap bubbles in air, 0.684a for polystyrene beads in water and 0.699a for density-matched beads. The shell forms only on resonance: at a chamber Q of 1,000, detuning by 0.1% breaks it into clusters.",
     "0.587a for water mist in air and 0.463a for soap bubbles in air. With all eight transducers driven, the shell should hold at a chamber Q of 100 and at detunings of up to 0.5%. With only four, detuning by 0.1% at a Q of 1,000 breaks it into clusters.")
r(T, "in the three-shell mode; polystyrene in water sits within 0.01a of the pressure nodes.", "in the three-shell mode. The two-shell mode is the hardest to isolate: it needs a chamber Q of about 300 or more and tuning within about 0.1%.")
r(T, "With all four transducers in phase, the field keeps the symmetry of the array.", "With one tetrahedral set of four transducers in phase, the field keeps the symmetry of that set.")
r(T, "<li><strong>Phase 1 (now, &lt;$1,000):</strong> Transparent acrylic sphere, tetrahedral transducer array, particle medium, three orthogonal cameras: ground-based baseline, with density-matched beads to test Predictions 1 and 2 on the ground</li>",
     "<li><strong>Phase 1 (next, about $1,500):</strong> <a href=\"program-cymatics.html#bench-tests\" style=\"color:#f1e303;\">Three bench tests</a> of the chamber model in air, with a speaker and a microphone and no particles, then density-matched beads in a small brine-filled sphere</li>")
r(T, "<li><strong>Phase 2 (~$50,000–$150,000):</strong> Self-contained apparatus on parabolic flight: 30 to 35 arcs of about 22 seconds, each locked to a measured chamber resonance</li>",
     "<li><strong>Phase 2 (~$95,000–$155,000):</strong> Self-contained apparatus on parabolic flight: 35 arcs of about 22 seconds, each locked to a measured chamber resonance, with residual acceleration logged</li>")

# ── results log ──
L = "results-cymatics.html"
r(L, "A transparent sphere with a tetrahedral transducer array and particle medium under gravity will show the particle medium settling onto surfaces as expected under gravity, confirming the instrumentation is functioning correctly and establishing the baseline that microgravity will disrupt.",
     "The bench tests CYM-001A to C, below, come first. Then, in a small brine-filled sphere, density-matched beads in a radially symmetric mode will sit at r = m&middot;c/(2f), where f is the measured resonance and c the measured speed of sound in the brine. In February 2026 this row predicted only that particles would settle under gravity; it was replaced on 27 December 2026, before any measurement.")
r(L, "Density-matched beads test the shell predictions on the ground.</td>", "Bead positions with the sound off, as the comparison for bead positions with it on.</td>")
def row(i, name, pred, ctrl, nxt):
    return f'''            <tr>
                <td class="id-cell">{i}</td>
                <td class="name-cell">{name}</td>
                <td class="narrow"><span class="badge b-internal">Internal / Lab</span></td>
                <td class="pred-cell">{pred}</td>
                <td class="narrow">27 December 2026</td>
                <td class="narrow"><span class="blank">Not yet</span></td>
                <td class="medium"><span class="blank">Not yet</span></td>
                <td class="wide">{ctrl}</td>
                <td class="narrow"><span class="badge b-pending">Pending</span></td>
                <td class="narrow">Not yet run.</td>
                <td class="narrow"><span class="blank">Not yet</span></td>
                <td class="wide">{nxt}</td>
                <td class="medium"><span class="blank">Not yet</span></td>
                <td class="medium">Standard acoustics. Tests the chamber model, not the COSMIC Framework.</td>
            </tr>
'''
ROWS = (row("CYM-001A", "Bench test: three peaks at the center",
            "In an air-filled rigid sphere with one speaker on the wall and a microphone at the center, only three strong peaks appear below ka = 11.4, with frequencies in the ratio 1 : 1.719 : 2.427. Tolerance: 2 percent on each ratio.",
            "The same sweep with the microphone near the wall, where many more peaks should appear, and with the microphone outside the sphere, to show the speaker's own response.",
            "Source a 20 to 30 cm two-part sphere, a small speaker and a small microphone.") +
        row("CYM-001B", "Bench test: the silent shell",
            "At the first center peak, sound pressure along a line at right angles to the speaker falls to a minimum at 0.699 of the radius. Tolerance: 5 percent of the radius.",
            "The same traverse at a frequency away from any resonance.",
            "Follows CYM-001A with the same parts and a marked rod.") +
        row("CYM-001C", "Bench test: eight speakers against four",
            "At the l = 3 resonance, with the microphone 0.75 of the radius toward a corner whose speaker is off, switching from one tetrahedral set of four speakers to all eight at the same level each lowers the sound by at least a factor of 3. At the first center peak the sound doubles.",
            "Each speaker's level is measured alone. The two sets of four are also swapped.",
            "Run after CYM-001A and B. The result decides the transducer layout for later phases."))
r(L, '            <tr>\n                <td class="id-cell"><img src="mission-marks/emerald-lupus.svg"', ROWS + '            <tr>\n                <td class="id-cell"><img src="mission-marks/emerald-lupus.svg"')
r(L, "In microgravity (about 22 seconds per arc, 30 to 35 arcs)", "In microgravity (about 22 seconds per arc, 35 arcs)")
r(L, "(estimated $50,000 to $150,000)", "(estimated $95,000 to $155,000)")

# ── programs gateway ──
G = "programs-gateway.html"
r(G, "Phase 1 builds a numerical model of the chamber and a ground prototype.", "Phase 1 tests a numerical model of the chamber on the bench, starting with a speaker and a microphone.")
r(G, '<span class="pc-cost-value">Under $1K</span>\n            </div>\n            <div class="pc-cost-note" style="color:var(--text-dark);">Chamber model · Ground prototype · Active now</div>',
     '<span class="pc-cost-value">About $1.5K</span>\n            </div>\n            <div class="pc-cost-note" style="color:var(--text-dark);">Bench tests from about $100 to $300 · Not yet run</div>')
r(G, '<span class="pc-cost-value">$50K–$150K</span>\n            </div>\n            <div class="pc-cost-note" style="color:var(--text-dark);">Parabolic flight access · Physical experiment</div>',
     '<span class="pc-cost-value">$95K–$155K</span>\n            </div>\n            <div class="pc-cost-note" style="color:var(--text-dark);">Parabolic flight access · Physical experiment</div>')

# ── publications ──
r("research-publications.html", "Proposes the first experiment to visualize complete three-dimensional acoustic standing wave node geometry in microgravity, eliminating the gravitational bias inherent in all terrestrial cymatics.",
  "Proposes an experiment to visualize how particles gather in the three-dimensional sound field of a resonating sphere in microgravity, where gravity no longer shapes the pattern.")
r("research-publications.html", 'The corrected set is also on the <a href="testing-schedule.html#cymatics-prediction">Testing Schedule</a>.',
  'The current set, including corrections made after version 1.1, is on the <a href="testing-schedule.html#cymatics-prediction">Testing Schedule</a>.')

# ── mission log ──
M = "mission-log.html"
r(M, '<div class="ml-stat"><div class="v">19</div><div class="k">Log entries</div></div>', '<div class="ml-stat"><div class="v">20</div><div class="k">Log entries</div></div>')
r(M, '<article class="ml-entry" data-source="ic2" data-mission="Midnight Eridanus" data-learned="0">\n  <div class="ml-date">17 September 2026</div>',
  '''<article class="ml-entry" data-source="ic2" data-mission="Emerald Lupus" data-learned="1">
  <div class="ml-date">27 December 2026</div>
  <div>
    <div class="ml-meta"><span class="ml-dot" style="background:#1a5c2a;"></span><span class="ml-mission">Emerald Lupus</span> <span class="ml-tag">CYM-002</span> <span class="ml-tag ic2">Ic²</span> <span class="ml-tag">Amended</span> <span class="ml-tag">Before the data</span></div>
    <p class="ml-what">The chamber design changed from four transducers to eight. The shell radii for beads in liquid were withdrawn, the droplet size, pressure and costs were restated, and three low-cost bench tests (CYM-001A to C) were stated with their tolerances. The predictions for the air-filled chamber did not change.</p>
    <p class="ml-why"><strong>Why it matters:</strong> With four transducers, a small tuning error would have broken the first shell. The bench tests check the chamber model for a few hundred dollars before any flight money is sought.</p>
    <div class="ml-learned"><b>Learned, about the data and methods:</b> The earlier settling time used a flat sound wave. In a sphere, droplets take several times longer to gather, so 22 seconds is enough only with larger droplets and enough pressure.</div>
    <a class="ml-link" href="program-cymatics.html#bench-tests">Record &rarr;</a>
  </div>
</article>
<article class="ml-entry" data-source="ic2" data-mission="Midnight Eridanus" data-learned="0">
  <div class="ml-date">17 September 2026</div>''')
r(M, "estimated at $50,000 to $150,000.</li>", "estimated at $95,000 to $155,000.</li>")
r(M, "<li>That 22 seconds of microgravity per arc is long enough for patterns to form.</li><li>That the transducers drive the intended modes and not their neighbors.</li></ul>\n    <h4>Next open step</h4><p>Pre-register flight geometries before flight</p>",
  "<li>That 22 seconds of microgravity per arc is long enough for patterns to form with 200 micrometer droplets at 3 kPa or more.</li><li>That residual acceleration in the aircraft is small enough for the shell to hold.</li><li>That the transducers drive the intended modes and not their neighbors.</li></ul>\n    <h4>Next open step</h4><p>Bench test CYM-001A</p>")

r(M, '<div class="v">2</div><div class="k">About the data and methods</div>', '<div class="v">3</div><div class="k">About the data and methods</div>')
r(M, '<div class="v">5</div><div class="k">Changes explained</div>', '<div class="v">6</div><div class="k">Changes explained</div>')
# ── chamber model on the visualizations page: eight for shells, one set of four for clusters ──
V = "visualizations.html"
r(V, "a 40 cm rigid-walled sphere with four transducers (gold) at the corners of a tetrahedron.", "a 40 cm rigid-walled sphere with eight transducers at the corners of a cube. All eight (gold) are driven for the shells, and one set of four for the clusters.")
r(V, "In water an acrylic wall is not rigid, so the water results are indicative only.", "In water a thin wall is not rigid, so the positions shown for beads in water do not apply to a real thin-walled sphere.")
r(V, "polystyrene beads in water sit almost on the node. Tuned 0.2% below that mode, mist gathers", "in this rigid-wall model, polystyrene beads in water sit almost on the node. With four transducers tuned 0.2% below that mode, mist gathers")
r(V, "    var q = [0, 1, 2, 3].map(function () { return { re: 1, im: 0 }; });\n", """    // all eight transducers for the shells, one tetrahedral set of four for the clusters
    var CUBE = M.TETRA.concat(M.TETRA.map(function (v) { return v.map(function (u) { return -u; }); }));
    var SY = { 4: M.TETRA.map(M.ylmAt), 8: CUBE.map(M.ylmAt) };
    var FOUR = { four: 1, twelve: 1, twentyfour: 1 };
    function drive(n) { return CUBE.slice(0, n).map(function () { return { re: 1, im: 0 }; }); }
""")
r(V, "var state = { medium: 'mist', x: PRESETS.shell1, gravity: false };", "var state = { medium: 'mist', x: PRESETS.shell1, gravity: false, n: 8 };")
r(V, "    M.TETRA.forEach(function (v) { var m = new THREE.Mesh(new THREE.SphereGeometry(0.045, 20, 14), tMat); m.position.set(v[0], v[1], v[2]); scene.add(m); });",
     "    var tOff = new THREE.MeshBasicMaterial({ color: 0x4a4438 });\n    var speakers = CUBE.map(function (v) { var m = new THREE.Mesh(new THREE.SphereGeometry(0.045, 20, 14), tMat); m.position.set(v[0], v[1], v[2]); scene.add(m); return m; });")
r(V, "field = M.field({ X: state.x, Q: Q, q: q, f1:", "speakers.forEach(function (m, i) { m.material = i < state.n ? tMat : tOff; });\n      field = M.field({ X: state.x, Q: Q, q: drive(state.n), sy: SY[state.n], f1:")
r(V, "status.textContent = hz(fOf(state.x)) + ' · ka '", "status.textContent = (state.n === 8 ? 'Eight' : 'Four') + ' transducers · ' + hz(fOf(state.x)) + ' · ka '")
r(V, "state.x = PRESETS[key]; markPreset(key);", "state.x = PRESETS[key]; state.n = FOUR[key] ? 4 : 8; markPreset(key);")
r(V, "tag.src = 'cymatics-model.js';", "tag.src = 'cymatics-model.js?v=20261227';")
r("cymatics-model.js", "coupling, field, sampleForce,", "coupling, field, ylmAt, sampleForce,")

for page, edits in E.items():
    path = os.path.join(ROOT, page)
    s = open(path, encoding="utf-8", newline="").read()
    crlf = "\r\n" in s
    s = s.replace("\r\n", "\n")
    for old, new in edits:
        assert s.count(old) == 1, (page, s.count(old), old[:90])
        s = s.replace(old, new)
    if crlf: s = s.replace("\n", "\r\n")
    open(path, "w", encoding="utf-8", newline="").write(s)
    print(page, len(edits), "edits")
