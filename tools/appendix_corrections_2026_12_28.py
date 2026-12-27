"""Corrections to appendix.html after a line-by-line check, 28 December 2026:
exponents lost in conversion, symbols with the wrong subscript, and physics errors.
Also two pages that promised complete derivations, and the mission log entry."""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def edit(name, pairs):
    p = os.path.join(R, name); s = open(p, encoding="utf-8").read()
    for a, b, *n in pairs:
        n = n[0] if n else 1
        assert s.count(a) == n, (name, s.count(a), a[:90])
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)

NEG77 = "10<sup>&minus;77</sup>"
edit("appendix.html", [
 # --- exponents that lost their minus sign or value
 ("1.38 &times; 10&sup2;&sup3; J/K", "1.38 &times; 10<sup>&minus;23</sup> J/K"),
 ("2.9 &times; 10&sup2;&sup1; J at 300K", "2.9 &times; 10<sup>&minus;21</sup> J at 300 K"),
 ("1.616 &times; 10&#x207B;&sup3;&sup5; m", "1.616 &times; 10<sup>&minus;35</sup> m"),
 ("1.6 &times; 10&sup3;&sup5; m", "1.6 &times; 10<sup>&minus;35</sup> m"),
 ("6 &times; 10&sup8; K", "6 &times; 10<sup>&minus;9</sup> K", 2),
 ("With SNR ~ 10&sup8;&sup7;", "With SNR ~ " + NEG77),
 ("a correction of order 10&sup7;&sup7; below the thermal signal amplitude", "a correction of order " + NEG77 + " relative to the thermal signal"),
 ("by a margin of order 10&sup7;&sup7; for any astrophysical black hole", "by a factor of order 10<sup>77</sup> or more for any astrophysical black hole"),
 ("Cycles performed: 106 consecutive cycles with consistent performance.", "Cycles performed: up to 10<sup>6</sup> (one million) in the real-time decoding test at distance 5."),
 # --- symbols
 ("k&#x2082;", "k<sub>B</sub>", 5),
 ("E&#x2098;&#x1D62;&#x2099;", "E<sub>min</sub>"),
 ("&#x1D70F;&#x1D30;", "&tau;<sub>D</sub>"), ("&#x1D70F;&#x1D32;", "&tau;<sub>R</sub>", 2),
 ("&lambda;&#x1D39;", "&lambda;<sub>L</sub>", 2),
 ("l&#x1D3A;", "l<sub>P</sub>", 2), ("G&#x1D3B;", "G<sub>N</sub>"), ("&gamma;&#x1D2C;", "&gamma;<sub>A</sub>", 2),
 ("S&#x2098;&#x2090;&#x2093;", "S<sub>max</sub>"),
 # --- Element 3
 ("AIC approximates MDL for large sample sizes.", "AIC estimates how well a model will predict new data."),
 ("BIC more heavily penalizes complexity than AIC and closely relates to MDL.", "BIC penalizes complexity more heavily than AIC. For large samples it approximates MDL."),
 # --- Element 5
 ("For ground states of local Hamiltonians in D dimensions, entanglement entropy typically scales with the boundary area between regions:", "For ground states of gapped local Hamiltonians, entanglement entropy typically scales with the boundary area between regions. For a region of size L in D spatial dimensions:"),
 ("S_A ∝ (boundary area)^(D-1)", "S_A ∝ boundary area ∝ L^(D-1)"),
 # --- Element 6
 ("The particle horizon grows more slowly than the physical scale during inflation:", "The Hubble distance, which sets how far apart two points can be and still influence each other, stays almost constant during inflation:"),
 ("d_horizon ∝ a(t) ∫ dt/a(t) ∝ constant", "d_H = c/H ≈ constant"),
 ("Eternal inflation suggests inflation is generically past-eternal, but the initial singularity problem remains.", "Inflation may be eternal into the future, but the Borde-Guth-Vilenkin theorem (2003) indicates that it cannot be eternal into the past. What came before it remains open."),
 # --- Element 7
 ("quantum corrections from the Standard Model should contribute ~10⁵⁴ kg/m³. Canceling these to 120 decimal places seems absurdly fine-tuned.", "quantum corrections from the Standard Model should contribute roughly 10²⁸ kg/m³ from the electroweak scale alone. Canceling these to more than 50 decimal places seems absurdly fine-tuned."),
 ("Matter and dark energy densities become equal at redshift z_eq ≈ 0.3, marking the transition from deceleration to acceleration. Before z_eq, gravity slowed expansion; after, dark energy accelerates it.", "Expansion changed from slowing to speeding up at redshift z ≈ 0.6, about 6 billion years ago, when the density of matter fell to twice that of dark energy. The two densities became equal later, at z ≈ 0.3."),
 # --- Element 8
 ("Since 2019 the Page curve calculations (Penington; Almheiri et al.) indicate that the information does return, carried in correlations across the radiation as a whole (Element 19). This contradicts quantum mechanics' unitarity (information conservation).", "That would contradict quantum mechanics' unitarity (information conservation). Since 2019 the Page curve calculations (Penington; Almheiri et al.) indicate that the information does return, carried in correlations across the radiation as a whole (Element 19)."),
 # --- Element 19
 ("Only primordial black holes of mass below ~10&sup1;&sup2; kg would be evaporating today.", "Only a black hole lighter than about 4.5 &times; 10<sup>22</sup> kg, less than the mass of the Moon, would be hotter than the CMB and losing mass today."),
 ("Only primordial black holes with mass below roughly 10&sup1;&sup2; kg have Hawking temperatures above the CMB and would currently be evaporating. No such objects have been observed.", "Only black holes lighter than about 4.5 &times; 10<sup>22</sup> kg have Hawking temperatures above the CMB and would currently be losing mass. No such objects have been observed."),
 ("For any non-zero quadrupole moment, P &ne; 0: the collapsing system continuously loses energy and angular momentum to gravitational radiation.", "The power depends on how the quadrupole moment changes with time, through its third derivative. An asymmetric body that is not changing radiates nothing. During an asymmetric collapse the moment changes quickly, so the system loses energy and angular momentum to gravitational radiation."),
 ("Gravitational wave ringdown probes the geometry of the black hole interior directly rather than its thermal radiation. The quasinormal mode spectrum of the post-merger ringdown encodes interior structure in its frequency and damping time:", "Gravitational wave ringdown probes the geometry just outside the horizon rather than thermal radiation. In general relativity the quasinormal mode spectrum of the post-merger ringdown depends only on the mass and spin of the black hole, through its frequency and damping time:"),
 ("If the interior has BKL structure rather than a classical singularity, echo signals should appear", "In general relativity nothing inside the horizon can send a signal out, so BKL structure alone would not be seen. If quantum effects change the region near the horizon so that it partly reflects waves, echo signals could appear"),
 ("the reflection coefficient of the quantum gravitational interior", "the reflection coefficient of that region"),
 ("which makes echoes the most promising observational test of interior structure that is not masked by the thermal noise problem", "which makes echoes a test of quantum structure near the horizon that is not masked by the thermal noise problem"),
 # --- Element 21
 ("Computation time must be < cycle time to enable real-time correction. Willow achieves real-time decoding for distance-7 code, processing syndrome data faster than errors accumulate.", "The decoder must keep pace with the cycles to enable real-time correction. Willow did this for a distance-5 code, with an average delay of 63 microseconds over up to a million cycles. Its distance-7 result was decoded afterward."),
])
p = os.path.join(R, "appendix.html"); s = open(p, encoding="utf-8").read()
# Element 19, Section C: the two paragraphs applying algorithmic complexity to black holes
a = s.index("<p>A stellar mass black hole contains roughly N"); b = s.index("</p>", s.index("<p>This does not resolve the paradox but reframes", a)) + 4
s = s[:a] + """<p>A black hole of about one solar mass forms from roughly N &asymp; 10<sup>57</sup> baryons. The entropy of the star itself is of order 10<sup>58</sup> k<sub>B</sub>. The Bekenstein-Hawking entropy of the black hole is about 10<sup>77</sup> k<sub>B</sub>. The holographic bound is therefore not what limits the information here: the black hole has room for far more than the star brought in, by nearly twenty powers of ten.</p>
                        <p>The framework separates two things. The large-scale structure of a star is repetitive and has a short description. Its exact microscopic state does not: a hot gas has a Kolmogorov complexity of order N, as above. Quantum mechanics requires the whole state to be preserved, not only the short description. Compression therefore does not resolve the paradox or reduce it. Whether the short description has a physical role of its own is an open question for the framework.</p>""" + s[b:]
# every remaining &sup4; to &sup9; is not a real HTML name and shows as code
s = re.sub(r"&sup([4-9]);", lambda m: "&#%d;" % (8304 + int(m[1])), s)
open(p, "w", encoding="utf-8").write(s)

OLD = "Complete derivations are provided in the book"
f = open(os.path.join(R, "faq-page.html"), encoding="utf-8").read()
m = set(re.findall(r"Complete derivations are pr[^.]*\.", f)); print("FAQ sentence:", m); assert len(m) == 1
m = m.pop(); f = f.replace(m, "The framework's own equations are proposals, not complete derivations. The book explains the reasoning behind them, and the appendices set out the established mathematics they build on.")
open(os.path.join(R, "faq-page.html"), "w", encoding="utf-8").write(f)
v = open(os.path.join(R, "visualizations.html"), encoding="utf-8").read()
n = v.count("The full derivation of each term, the justification for the coupling kernel, and the connection to Landauer's principle are in"); assert n == 1, n
v = v.replace("The full derivation of each term, the justification for the coupling kernel, and the connection to Landauer's principle are in", "This equation is proposed, not derived from first principles. The reasoning behind it, and the connection to Landauer's principle, are in")
open(os.path.join(R, "visualizations.html"), "w", encoding="utf-8").write(v)

ENTRY = """<article class="ml-entry" data-source="ic2" data-mission="" data-learned="1">
  <div class="ml-date">28 December 2026</div>
  <div>
    <div class="ml-meta"><span class="ml-mission">Framework</span> <span class="ml-tag ic2">Ic²</span> <span class="ml-tag">Corrected</span></div>
    <p class="ml-what">The website appendix was checked line by line and corrected. Several numbers had lost their minus signs, including Boltzmann&#x27;s constant, and some powers showed as code. Physics errors were corrected in Elements 3, 5, 6, 7, 8, 19 and 21. In Element 19, the argument that compressed information eases the black hole paradox was wrong and has been rewritten. The FAQ and Visualizations pages no longer say that complete derivations exist.</p>
    <p class="ml-why"><strong>Why it matters:</strong> The appendix is where a reader goes to check us. No registered prediction changed.</p>
    <div class="ml-learned"><b>Learned, about our process:</b> Equations copied from one format to another need to be read again on the page where they end up.</div>
    <a class="ml-link" href="appendix.html">Appendices &rarr;</a>
  </div>
</article>
"""
edit("mission-log.html", [
 ('<article class="ml-entry" data-source="ic2" data-mission="" data-learned="1">\n  <div class="ml-date">27 December 2026</div>', ENTRY + '<article class="ml-entry" data-source="ic2" data-mission="" data-learned="1">\n  <div class="ml-date">27 December 2026</div>'),
])
