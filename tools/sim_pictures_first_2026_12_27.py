# -*- coding: utf-8 -*-
"""Visualizations page, second pass (Michael, 27 Dec 2026: "yes to all"). 1: the microwave background chart now draws
the real standard spectrum with Planck's measurements. 2: every panel shows its picture before its long explanation,
and the explanation fills the panel in two columns. 3: Sims B to F are redrawn in viz-sims.js. Run once."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "visualizations.html")
s = open(P, encoding="utf-8", newline="").read(); crlf = "\r\n" in s; s = s.replace("\r\n", "\n")
def r(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:100]); s = s.replace(old, new)

# ── old drawing code out, new file in ──
for key in ("ent3d", "rot3d", "four3d", "scram3d", "bang3d", "cmb"):
    a = s.index(f"window._simInit.{key}=function(){{"); b = s.index("\n};\n", a) + 4
    assert b - a < 9000, (key, b - a); s = s[:a] + s[b:].lstrip("\n")
r('<script src="field-cut.js"></script>', '<script src="field-cut.js"></script>\n<script src="viz-sims.js?v=20261227"></script>')

# ── pictures first ──
def block(i):
    d = 0
    for m in re.compile(r"<div\b|</div>").finditer(s, i):
        d += 1 if m.group() != "</div>" else -1
        if d == 0: return m.end()
moved, at = 0, 0
while True:
    a = s.find('<div class="highlight">', at)
    if a < 0: break
    b = block(a); gap = re.match(r"\s*", s[b:]).end(); p = b + gap
    if s.startswith('<div class="plot-container"', p):
        e = block(p); g2 = re.match(r"\s*", s[e:]).end()
        if s.startswith('<div class="figure-caption"', e + g2): e = block(e + g2)
        s = s[:a] + s[p:e] + s[b:p] + s[a:b] + s[e:]; at = e; moved += 1
    else: at = b
print("explanations moved below their pictures:", moved)

# ── styles ──
r("""      .sim-wrap .sim-tr { display:none; }\\n      .foundation""", """      .sim-wrap .sim-tr { display:none; }\n      .foundation""")
r("    .foundation-header:focus-visible {", """    .foundation-inner .highlight p { max-width:none !important; columns:2 26rem; column-gap:2.5rem; }
    .sim-pill { text-transform:none; }   /* capitals turned λ into Λ and π into Π */
    .sim-tag { position:absolute; left:0; top:0; z-index:6; pointer-events:none; white-space:nowrap; font:500 .82rem/1.2 'IBM Plex Sans',system-ui,sans-serif; text-shadow:0 0 6px #040814,0 0 3px #040814; }
    .sim-tag b { font-weight:700; }
    @media (max-width:700px) { .sim-tag { font-size:0; } .sim-tag b { font-size:.75rem; } }
    .foundation-header:focus-visible {""")

# ── Sim K markup and words ──
r('<canvas id="c-cmb" style="width:100%;height:340px;', '<canvas id="c-cmb" role="img" aria-label="Temperature power of the microwave background against multipole. The computed standard curve runs through the Planck points; the gold illustration sits below it at the lowest multipoles." style="width:100%;height:520px;')
r('Show deviation: <input type="checkbox" id="cmb-diff" style="vertical-align:middle;accent-color:#e53935;" checked> <span style="color:#e53935;font-family: monospace;font-size:1.1rem;">Δ</span>', 'Show the difference: <input type="checkbox" id="cmb-diff" style="vertical-align:middle;accent-color:#ffd700;" checked>')
r('<span class="sim-val" style="color:#aaaaaa;font-size:1rem;font-weight:600;">─── Standard ΛCDM</span>', '<span class="sim-val" style="color:#c9d2e3;font-size:1rem;font-weight:600;">─── Standard ΛCDM</span>\n          <span class="sim-val" style="color:#8fdcff;font-size:1rem;font-weight:600;">● Planck 2018, with error bars</span>')
r('<span class="sim-val" style="color:#e53935;font-size:1rem;font-weight:600;">--- Deviation (×10)</span>', '<span class="sim-val" style="color:#a9b4c8;font-size:1rem;font-weight:600;">▒ Cosmic variance</span>')
r("The gray curve is the standard ΛCDM spectrum, which matches Planck's measurements closely across thousands of multipoles. The gold curve", "The gray curve is the standard ΛCDM spectrum, computed with the CAMB code from Planck's 2018 parameters. The blue points are Planck's 2018 measurements, grouped for display; the curve fits them closely (χ² of 206 for 215 measured bands above ℓ = 30). The gold curve")
r("The deviation from ΛCDM becomes visible at low multipoles.", "At full strength it removes 40% of the power at ℓ = 2 and moves the peaks by 4 multipoles. The lower strip shows the difference from the standard curve.<br><br>\n        <strong style=\"color:#005ba5;font-weight:700;\">Where there is room:</strong> Moderately low power at the largest angles stays inside cosmic variance (the shaded band), so the data allow it but cannot confirm it from temperature alone. The peaks are different: Planck measures their <a href=\"https://arxiv.org/abs/1807.06209\" target=\"_blank\" rel=\"noopener\" style=\"color:#005ba5;font-weight:600;\">angular scale to 0.03%</a>, and with everything else held fixed, moving them by even one multipole already fits the points noticeably worse (χ² rises by about 9). Any real shift would have to be much smaller than the slider can show.")
r("The deviation is amplified ×10 in the red dashed curve so that it is visible beside the dominant ΛCDM signal.", "Look at the lower strip: the gold line can drop at the far left without leaving the shaded band, but a shift of the peaks soon pulls it away from the measured points. Data: Planck Legacy Archive (ESA and the Planck Collaboration).")

r('    #bell-status, #sub-status', '    .foundation-accordion[data-lazy-sim=cmb] .plot-container { padding-bottom:34px !important; }\n    #bell-status, #sub-status')

# ── captions that describe the new pictures ──
r("Each fundamental force is rendered as its information role. Strong (red): quark confinement as data storage;", "Each fundamental force is rendered as its information role. Strong (red): three quarks tied together by tubes that never let go, confinement as data storage;")
r("Electromagnetic (blue): photon exchange as pure information transmission,", "Electromagnetic (blue): waves leaving a charge, photons as pure information transmission,")
r("Weak (orange): particle type conversion,", "Weak (orange to green): a stream that changes type as it crosses the center,")
r("New pairs entangle mid-animation,", "Here the links are chosen so that a closed surface takes shape as they fill in, then lets go and starts again. New pairs entangle mid-animation (pink flashes),")
r("Color encodes scrambling depth as the wave advances ring by ring;", "Color runs from gold through green to blue as the signal is mixed more deeply behind the advancing wave;")
r("Middle: a classical fluid vortex (ring system). Outer: spiral galaxy arms.", "Middle: a classical fluid vortex, which turns faster toward its center. Outer: spiral galaxy arms. The sizes are not to scale.")
for k in ("ent", "rot", "four", "scram", "bang"):
    r(f'poster="sim-thumbs/c-{k}.jpg" data-src="sim-thumbs/c-{k}.mp4"', f'poster="sim-thumbs/c-{k}.jpg?v=3" data-src="sim-thumbs/c-{k}.mp4?v=3"')
open(P, "w", encoding="utf-8", newline="").write(s.replace("\n", "\r\n") if crlf else s)
