# -*- coding: utf-8 -*-
"""Visualizations page (Michael, 27 Dec 2026: "see what can be improved ... the cymatics simulation needs to be
more visually pleasing"). Rebuilds the acoustic chamber panel around chamber-view.js and repairs what a full
audit of the page found: two charts that never drew (Figures 2B and 5B), one that stopped with an error before
its gold nodes appeared (Figure 7), simulations that kept running after they were closed or scrolled away,
flat canvases that did not fit their panels, small 3D views on phones, panels that could not be opened from
the keyboard, and the Bell chart's local curve and wording. Run once."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "visualizations.html")
s = open(P, encoding="utf-8", newline="").read(); crlf = "\r\n" in s; s = s.replace("\r\n", "\n")
def r(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:100]); s = s.replace(old, new)

# ── 1. the chamber ──
def dots(pts, rad): return "".join(f'<circle cx="{12+x:.1f}" cy="{12+y:.1f}" r="{rad}" fill="currentColor"/>' for x, y in pts)
def rings(rs): return "".join(f'<circle cx="12" cy="12" r="{x}" fill="none" stroke="currentColor" stroke-width="1.6"/>' for x in rs)
sq = [(x, y) for x in (-1, 1) for y in (-1, 1)]
ICON = {"shell1": rings([7]), "shell2": rings([4, 9]), "shell3": rings([2.6, 6, 9.6]),
        "four": dots([(5*x, 5*y) for x, y in sq], 2.4),
        "twelve": dots([(7*x, 7*y) for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y], 1.7),
        "twentyfour": dots([(3.2*x, 3.2*y) for x, y in sq] + [(3.6*x, 9*y) for x, y in sq] + [(9*x, 3.6*y) for x, y in sq], 1.4)}
NAMES = [("shell1", "One shell"), ("shell2", "Two shells"), ("shell3", "Three shells"), ("four", "4 clusters"), ("twelve", "12 clusters"), ("twentyfour", "24 clusters")]
chips = "\n".join(f'          <button type="button" class="ch-preset{" is-on" if k == "shell1" else ""}" data-preset="{k}" aria-pressed="{"true" if k == "shell1" else "false"}"><svg viewBox="0 0 24 24" width="34" height="34" aria-hidden="true">{ICON[k]}</svg><span>{n}</span><span class="ch-hz">&nbsp;</span></button>' for k, n in NAMES)
PANEL = f'''      <div id="ch-panel">
        <div class="ch-stage" id="w-chamber">
          <canvas id="c-chamber" tabindex="0" role="img" aria-label="Particles gathering inside a resonating sphere."></canvas>
          <div class="ch-caption" aria-live="polite"><div id="ch-title">Loading the chamber</div><p id="ch-status">The sound field is being computed in your browser.</p></div>
          <div class="ch-views">
            <button type="button" id="ch-view">Line up the pattern</button>
            <button type="button" id="ch-sound" aria-pressed="false">Hear the tone</button>
            <button type="button" id="ch-full">Full screen</button>
          </div>
          <div class="viz-wm" aria-hidden="true">Ic&sup2; Research Institute &middot; Simulated</div>
        </div>
        <div class="ch-patterns" role="group" aria-label="Tune to a predicted pattern">
{chips}
        </div>
        <div class="ch-dial">
          <label for="ch-freq">Tune by hand</label>
          <div class="ch-track"><div id="ch-marks" aria-hidden="true"></div><input type="range" id="ch-freq" min="546" max="3139" step="1" value="1226"></div>
          <output id="ch-freq-val" for="ch-freq">1,226 Hz</output>
        </div>
        <div class="ch-options">
          <div class="ch-seg" role="group" aria-label="Speakers driven"><button type="button" data-drive="8" aria-pressed="true">Eight speakers</button><button type="button" data-drive="4" aria-pressed="false">Four</button></div>
          <label><select id="ch-medium" aria-label="Particles and medium">
              <option value="mist">Water mist in air</option>
              <option value="bubbles">Soap bubbles in air</option>
              <option value="beads">Polystyrene beads in water</option>
            </select></label>
          <label><input type="checkbox" id="ch-wave" checked> Show the sound wave</label>
          <label><input type="checkbox" id="ch-gravity"> Earth gravity</label>
          <button type="button" id="ch-scatter">Scatter</button>
          <button type="button" id="ch-tour" aria-pressed="false">Play all six</button>
        </div>
      </div>
      <ul class="ch-key">
        <li><span style="background:linear-gradient(90deg,#ff9e29,#ffedb8,#4dccfa)"></span>Droplets, colored by distance from the center: gold inside, blue outside</li>
        <li><span style="background:linear-gradient(90deg,#f54f3d,#0a0f1e 45%,#0a0f1e 55%,#33b8f2)"></span>The sound wave on one slice and on the far wall, slowed down: blue and red are the two halves of each swing, dark is silence</li>
        <li><span style="background:#ffc64d"></span>Speakers that are on</li>
      </ul>
'''
a = s.index('<div class="figure-title">Model: Where Particles Gather in a Resonating Sphere Without Gravity</div>')
hl = s.index('<div class="highlight">', a); pc = s.index('      <div class="plot-container"', hl); cap = s.index('      <div class="figure-caption">In the single-shell mode', pc)
highlight = s[hl:pc]
s = s[:a] + '<div class="figure-title">Where particles gather in a resonating sphere without gravity</div>\n' + PANEL + "      " + highlight + s[cap:]
r("The model builds the sound field inside the sphere from its resonant modes and moves each particle (green) with the acoustic radiation force, which pushes small particles toward the low-energy regions of the field. Faint blue points mark where the pressure is zero.",
  "The model builds the sound field inside the sphere from its resonant modes and moves each droplet with the acoustic radiation force, which pushes small particles toward the low-energy regions of the field. The settling is sped up and evened out so you can watch it, and a little random motion keeps the droplets apart. Neither changes where they gather.")
r("The preset buttons tune the drive to the patterns in CYM-002 Predictions 1 to 3. Frequency sets the drive directly.",
  "The six pictures tune the chamber to the patterns in CYM-002 Predictions 1 to 3. Tune by hand to see what happens in between; the small marks are resonances. Drag the sphere to turn it, or press Line up the pattern to look straight down one of its axes of symmetry.")
i = s.index("/* ── Experiment model: CYM-002 chamber"); j = s.index("/* ══════════════════════════════════════════════════════════\n   PERCEPTION MODELS")
s = s[:i] + '''/* ── Experiment model: CYM-002 chamber. Physics in cymatics-model.js, picture in chamber-view.js ── */
window._simInit = window._simInit || {};
window._simInit.chamber = function () {
  if (window._simInit.chamber._done) return;
  window._simInit.chamber._done = true;
  function load(src, next) {
    var tag = document.createElement('script'); tag.src = src; tag.onload = next;
    tag.onerror = function () { document.getElementById('ch-title').textContent = 'The chamber could not load'; document.getElementById('ch-status').textContent = 'Refresh the page to try again.'; };
    document.head.appendChild(tag);
  }
  load('cymatics-model.js?v=20261227b', function () { load('chamber-view.js?v=20261227b', function () { window.startChamber(); }); });
};

''' + s[j:]
i = s.index('<style id="chamber-model-style">'); j = s.index("</style>", i)
s = s[:i] + '''<style id="chamber-model-style">
      #ch-panel{background:#070b18;border-radius:10px;overflow:hidden;color:#e8eef8;font-family:'IBM Plex Sans',system-ui,sans-serif;}
      .foundation-inner #ch-panel canvas{background:transparent;}
      .ch-stage{position:relative;height:clamp(440px,70vh,700px);background:radial-gradient(ellipse at 50% 46%,#13213c 0%,#0a1122 42%,#05070f 100%);}
      #c-chamber{position:absolute;inset:0;width:100%;height:100%;display:block;cursor:grab;touch-action:pan-y;}
      #c-chamber:active{cursor:grabbing;}
      #c-chamber:focus-visible{outline:3px solid #ffc64d;outline-offset:-3px;}
      .ch-caption{position:absolute;left:1.5rem;top:1.25rem;max-width:19rem;pointer-events:none;}
      #ch-title{font:600 clamp(1.5rem,2.6vw,2.1rem)/1.15 'Source Serif 4',Georgia,serif;color:#fff;}
      .foundation-inner #ch-status{margin:.5rem 0 0;font-size:.88rem;line-height:1.5;color:#b9c6db;}
      .ch-views{position:absolute;right:1rem;top:1rem;display:flex;flex-direction:column;align-items:flex-end;gap:.4rem;}
      #ch-panel button{font:600 .86rem/1.2 'IBM Plex Sans',system-ui,sans-serif;color:#dbe5f5;background:rgba(20,30,52,.72);border:1px solid #33425f;border-radius:6px;padding:.55rem .8rem;min-height:40px;cursor:pointer;}
      #ch-panel button:hover{border-color:#ffc64d;color:#fff;}
      #ch-panel button:focus-visible,#ch-panel select:focus-visible,#ch-panel input:focus-visible{outline:3px solid #ffc64d;outline-offset:2px;}
      #ch-panel button[aria-pressed="true"]{background:#ffc64d;border-color:#ffc64d;color:#1a1206;}
      .ch-patterns{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));border-top:1px solid #1d2840;}
      #ch-panel .ch-preset{display:grid;justify-items:center;gap:.15rem;padding:.8rem .3rem .7rem;border:0;border-right:1px solid #1d2840;border-radius:0;background:#0b1224;color:#c4d0e4;}
      #ch-panel .ch-preset:last-child{border-right:0;}
      #ch-panel .ch-preset svg{color:#7f92b3;}
      #ch-panel .ch-preset:hover{background:#121c35;}
      #ch-panel .ch-preset:focus-visible{outline-offset:-3px;}
      #ch-panel .ch-preset.is-on{background:#1a2744;color:#fff;box-shadow:inset 0 3px 0 #ffc64d;}
      #ch-panel .ch-preset.is-on svg{color:#ffc64d;}
      .ch-hz{font-weight:500;font-size:.78rem;color:#93a4c0;font-variant-numeric:tabular-nums;}
      .ch-dial{display:grid;grid-template-columns:auto 1fr 5.2rem;gap:1rem;align-items:center;padding:.9rem 1.25rem .3rem;border-top:1px solid #1d2840;font-size:.88rem;font-weight:600;}
      .ch-dial output{text-align:right;font-variant-numeric:tabular-nums;color:#ffc64d;}
      .ch-track{position:relative;height:40px;}
      #ch-marks i{position:absolute;top:5px;width:2px;height:8px;margin-left:-1px;background:#7f92b3;}
      #ch-marks{position:absolute;left:10px;right:10px;top:0;}
      #ch-freq{position:absolute;inset:0;width:100%;height:40px;margin:0;background:transparent;-webkit-appearance:none;appearance:none;cursor:pointer;}
      #ch-freq::-webkit-slider-runnable-track{height:4px;border-radius:2px;background:linear-gradient(90deg,#ffc64d var(--fill,30%),#2a3753 var(--fill,30%));}
      #ch-freq::-moz-range-track{height:4px;border-radius:2px;background:#2a3753;} #ch-freq::-moz-range-progress{height:4px;background:#ffc64d;}
      #ch-freq::-webkit-slider-thumb{-webkit-appearance:none;width:20px;height:20px;margin-top:-8px;border-radius:50%;background:#ffc64d;border:3px solid #070b18;}
      #ch-freq::-moz-range-thumb{width:16px;height:16px;border-radius:50%;background:#ffc64d;border:3px solid #070b18;}
      .ch-options{display:flex;flex-wrap:wrap;gap:.6rem 1.1rem;align-items:center;padding:.6rem 1.25rem 1.1rem;font-size:.88rem;font-weight:600;}
      .ch-options label{display:inline-flex;align-items:center;gap:.5rem;min-height:40px;cursor:pointer;}
      .ch-options input[type=checkbox]{width:18px;height:18px;accent-color:#ffc64d;}
      .ch-options select{font:600 .86rem 'IBM Plex Sans',system-ui,sans-serif;color:#e8eef8;background:#141e34;border:1px solid #33425f;border-radius:6px;padding:.5rem .6rem;min-height:40px;max-width:100%;}
      .ch-seg{display:inline-flex;} #ch-panel .ch-seg button:first-child{border-radius:6px 0 0 6px;} #ch-panel .ch-seg button:last-child{border-radius:0 6px 6px 0;border-left:0;}
      #ch-tour{margin-left:auto;}
      .ch-key{list-style:none;margin:.9rem 0 1.5rem;padding:0;display:grid;gap:.35rem;font-size:.92rem;color:#2c3e50;}
      .ch-key li{display:flex;gap:.7rem;align-items:baseline;} .ch-key span{flex:none;width:44px;height:10px;border-radius:5px;}
      #ch-panel:fullscreen{display:flex;flex-direction:column;border-radius:0;} #ch-panel:fullscreen .ch-stage{flex:1;height:auto;min-height:0;}
      @media (max-width:700px){
        .ch-stage{height:auto;display:flex;flex-direction:column;background:#070b18;}
        #c-chamber{position:relative;inset:auto;height:auto;aspect-ratio:1/1;background:radial-gradient(circle at 50% 50%,#13213c 0%,#0a1122 50%,#070b18 72%)!important;order:1;}
        .ch-caption{position:static;order:0;max-width:none;padding:1rem 1rem .25rem;min-height:7.6rem;}
        .ch-views{position:static;order:2;flex-direction:row;flex-wrap:wrap;justify-content:center;padding:.25rem .75rem 2.2rem;}
        .ch-patterns{grid-template-columns:repeat(3,minmax(0,1fr));} #ch-panel .ch-preset{border-bottom:1px solid #1d2840;}
        .ch-dial{grid-template-columns:1fr auto;padding:.9rem 1rem .3rem;} .ch-track{grid-column:1/-1;grid-row:2;} .ch-options{padding:.6rem 1rem 1.1rem;} #ch-tour{margin-left:0;}
      }
    ''' + s[j:]

r('<span class="sg-label">Model · Acoustic chamber</span>', '<span class="sg-label">Sound without gravity</span>')
r('c-chamber.jpg"', 'c-chamber.jpg?v=2"'); r('c-chamber.mp4"', 'c-chamber.mp4?v=2"')

# ── 2. charts that never drew, or stopped ──
for a, b in (("fig2", "fig2b"), ("fig5", "fig5b")):
    line = f" window._simInit.{b} && setTimeout(function(){{window._simInit.{b}();}},50);\n"
    r(line, ""); r(f"window._simInit.{a}._done=true;", f"window._simInit.{a}._done=true; setTimeout(function(){{window._simInit.{b}();}},50);")
r("var fp=Math.max(0,(p-0.25)/0.4);", "var fp=Math.max(0,Math.min(1,(p-0.25)/0.4));")
r("var fa=fi===maxF-1?((fp*filaments.length)%1):1;", "var fa=(fp<1&&fi===maxF-1)?((fp*filaments.length)%1):1;")

# ── 3. rest when closed or off screen ──
r("window._simInit={};\n", '''window._simInit={};

/* Draw the next frame only while the canvas can be seen; otherwise look again in a moment. */
function simFrame(id, fn) {
  var c = document.getElementById(id), a = c && c.closest('.foundation-accordion'), b = c && c.getBoundingClientRect();
  if (c && !document.hidden && (!a || a.classList.contains('active')) && b.bottom > 0 && b.top < window.innerHeight) return requestAnimationFrame(fn);
  setTimeout(function () { simFrame(id, fn); }, 250);
}
''')
r("    bamRAF = requestAnimationFrame(draw);", "    simFrame('c-bamboo', draw);")
r("if (pct < 100) requestAnimationFrame(drawSub);", "if (pct < 100) simFrame('c-subplanck', drawSub);")
r("resetSubplanck(); requestAnimationFrame(drawSub); }, 3000)", "resetSubplanck(); simFrame('c-subplanck', drawSub); }, 3000)")
r("    requestAnimationFrame(drawNBI);\n  }", "    simFrame('c-nbi', drawNBI);\n  }")
for k in ("ent", "rot", "four", "scram", "bang"):
    i = s.index(f"makeR('c-{k}', 'w-{k}')"); j = s.index("      requestAnimationFrame(tick);", i)
    s = s[:j] + f"      simFrame('c-{k}', tick);" + s[j + len("      requestAnimationFrame(tick);"):]

# ── 4. canvases that fit their panels, on phones too ──
r("var w = Math.min(Math.floor((window.innerWidth || 800) * 0.88), 900);", "var w = Math.floor((c.parentElement && c.parentElement.clientWidth) || Math.min((window.innerWidth || 800) * 0.88, 900));")
r("    // Use innerWidth minus typical sidebar/padding. Cap at 900px.\n", "    // As wide as the panel it sits in.\n")
r("    el.addEventListener('touchstart', function(e){ dragging=true;", "    el.style.touchAction = 'pan-y';   /* a sideways drag turns it, an up or down drag scrolls the page */\n    el.addEventListener('touchstart', function(e){ dragging=true;")
r('</style>\n</head>', '''    @media (max-width:700px) {
      .content-section { padding-left:1rem; padding-right:1rem; }
      .foundation-inner { padding:1.25rem .9rem; }
      .foundation-header { padding:1.1rem 1rem; }
      .foundation-inner .plot-container { padding:10px !important; }
      #w-four, #w-ent, #w-scram, #w-rot, #w-bang { height:auto !important; aspect-ratio:1/1; }
    }
    .foundation-header:focus-visible { outline:3px solid #f1e303; outline-offset:-4px; }
    #bell-status, #sub-status, #bam-status, #nw-status, #phi-status { padding-bottom:1.6rem; }
  </style>
</head>''')

# ── 5. keyboard ──
r("<script src=\"phone-menu.js\" defer></script>", '''<script>
/* every panel can be opened from the keyboard */
document.querySelectorAll('.foundation-header').forEach(function (h) {
  h.tabIndex = 0; h.setAttribute('role', 'button');
  if (!h.hasAttribute('aria-expanded')) h.setAttribute('aria-expanded', 'false');
  h.addEventListener('keydown', function (e) { if (e.target === h && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); toggleFoundation(h); } });
});
</script>
<script src="phone-menu.js" defer></script>''')

# ── 6. the Bell chart ──
r("      var val = 1 - (4 * th / Math.PI);  // linear local bound\n      val = Math.max(-1, Math.min(1, val));", "      var val = bellLocal(deg);")
r("      var lVal = Math.max(-1, 1 - (4 * th / Math.PI));", "      var lVal = bellLocal(deg);")
r("    var lSel = Math.max(-1, 1 - (4 * thSel / Math.PI));", "    var lSel = bellLocal(selectedDiff);")
r("  function drawBell(selectedDiff) {", "  /* simplest local model: straight lines, +1 at 0 degrees, -1 at 90, back to +1 at 180 */\n  function bellLocal(deg) { return deg <= 90 ? 1 - deg / 45 : deg / 45 - 3; }\n\n  function drawBell(selectedDiff) {")
r("When the angle difference is near 0° or 90°, the local and quantum predictions agree. Near 45° the gap is largest, and this is where Bell's theorem draws the sharpest line.",
  "At angle differences of 0°, 45° and 90° the local and quantum predictions agree. The gap is largest near 20° and 70°, and combining measurements at several angles is how Bell's theorem tells the two apart.")
r("and what the COSMIC Framework adds (gold: identical to quantum mechanics, but with a substrate interpretation).", "and what the COSMIC Framework adds (the same teal curve: identical to quantum mechanics, but with a substrate interpretation).")
r("The gray band shows the maximum correlation allowed by any local hidden variable theory (Bell's limit). The teal quantum curve exceeds this limit between ~25° and ~65°. The gold framework curve is identical numerically but means something different:",
  "The dashed gray line is the simplest local hidden variable model. The teal quantum curve bows away from it, most strongly near 20° and 70°. The framework's curve is identical to the quantum one but means something different:")
r("'Local hidden variable limit'", "'Simplest local hidden variable model'")
r(" Substrate connection confirmed.'", "'")
r("statusEl.textContent = 'Bell inequality VIOLATED at Δθ = ' + Math.round(selectedDiff) + ': local hidden variables cannot explain this.", "statusEl.textContent = 'At Δθ = ' + Math.round(selectedDiff) + '° the quantum correlation is stronger than the simplest local model gives.")
# shade only the gap between the two curves
i = s.index("    // Bell violation zone fill"); j = s.index("    // Current angle indicator", i)
s = s[:i] + """    // the gap between the quantum curve and the local model
    ctx.beginPath();
    for (var i = 0; i <= N; i++) { var dg = (i / N) * 180; ctx.lineTo(toX(dg), toY(Math.cos(dg * Math.PI / 90))); }
    for (var i = N; i >= 0; i--) { var dg = (i / N) * 180; ctx.lineTo(toX(dg), toY(bellLocal(dg))); }
    ctx.closePath(); ctx.fillStyle = 'rgba(255,107,107,0.28)'; ctx.fill();

""" + s[j:]

r("ctx.font = '11px monospace'; ctx.textAlign = 'left';\n    ctx.fillStyle = 'rgba(150,150,170,0.8)'; ctx.fillText('Simplest local hidden variable model', padL + 4, padT + 14);\n    ctx.fillStyle = '#4fc3f7'; ctx.fillText('Quantum / COSMIC Framework', padL + 4, padT + 28);",
  "ctx.font = (W < 500 ? '9' : '12') + 'px sans-serif'; ctx.textAlign = 'center';\n    ctx.fillStyle = 'rgba(190,190,205,0.95)'; ctx.fillText(W < 500 ? 'Simplest local' : 'Simplest local hidden variable model', toX(90), padT + 18);\n    ctx.fillStyle = '#4fc3f7'; ctx.fillText(W < 500 ? 'Quantum / COSMIC' : 'Quantum / COSMIC Framework', toX(90), padT + 36);")

# ── 7. labels that ran into each other on phones ──
r("    @media (max-width:700px) {\n      .content-section", "    @media (max-width:700px) {\n      .sim-wrap .sim-tr { display:none; }\\n      .foundation-accordion[data-lazy-sim=nbi] .plot-container { padding-bottom:30px !important; }\n      .content-section")
r("ctx.fillStyle = '#ffd700'; ctx.font = 'bold 13px sans-serif'; ctx.textAlign = 'center';\n    ctx.fillText('Biological Intelligence', half / 2, 40);\n    ctx.fillText('Non-Biological Intelligence', half + half / 2, 40);",
  "ctx.fillStyle = '#ffd700'; ctx.font = 'bold 13px sans-serif'; ctx.textAlign = 'center';\n    ctx.fillText(W < 500 ? 'Biological' : 'Biological Intelligence', half / 2, 40);\n    ctx.fillText(W < 500 ? 'Non-Biological' : 'Non-Biological Intelligence', half + half / 2, 40);")
r("var cw = W / keys.length;", "var cw = W < 500 ? 0 : W / keys.length;   // side by side, or stacked on a phone")
r("var kx = cw * k + 22;", "var kx = cw * k + 22; if (!cw) ly2 = H - 48 + k * 18;")
r("cx.fillText('Cosmic Web Network Topology  (100M–1B light-year scales)',W/2,18);", "cx.fillText(W<500?'Cosmic web, 100M–1B light-years':'Cosmic Web Network Topology  (100M–1B light-year scales)',W/2,18);")
r("cx.fillText('Galaxy clusters (gold nodes) connected by dark-matter filaments',W/2,H-6);", "cx.fillText(W<500?'Gold: clusters. Blue: filaments':'Galaxy clusters (gold nodes) connected by dark-matter filaments',W/2,W<500?H-28:H-6);")
# a panel opened by a direct link stays open when the page finishes loading
r("seen[sec] = 1; try { toggleFoundation(heads[i]); }", "seen[sec] = 1; try { if (!heads[i].parentElement.classList.contains('active')) toggleFoundation(heads[i]); }")
open(P, "w", encoding="utf-8", newline="").write(s.replace("\n", "\r\n") if crlf else s)
print("ok")
