"""Audit fixes, 27 December 2026: DESI significance after the DES recalibration
(4.2 to 3.2 sigma, arXiv:2511.07517), and contradictions on the validation page.
The version history on download.html is a record and is left as it was."""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = '<a href="https://arxiv.org/abs/2511.07517" target="_blank" rel="noopener">recalibrated its data</a>'
def edit(name, pairs):
    p = os.path.join(R, name); s = open(p, encoding="utf-8").read()
    for a, b, *n in pairs:
        n = n[0] if n else 1
        assert s.count(a) == n, (name, s.count(a), a[:90])
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)

edit("faq-page.html", [("raised this to 2.8 to 4.2 sigma. Standard cosmology", "raised this to 2.8 to 4.2 sigma. In November 2025 the Dark Energy Survey team recalibrated the supernovae behind the 4.2 figure, and that combination fell to 3.2 sigma. The evidence now stands at about 3 sigma. Standard cosmology", 2)])
edit("glossary.html", [
 ("DESI's dark energy results, at up to 4.2σ depending on the supernova data combined, are strong but not yet discovery-level evidence", "DESI's dark energy results, now at about 3σ (an earlier 4.2σ fell to 3.2σ when the supernova data were recalibrated), are a strong hint but not discovery-level evidence"),
 ("which favor evolving dark energy at up to 4.2σ depending on the supernova data combined, are consistent", "which favor evolving dark energy at about 3σ (an earlier 4.2σ fell to 3.2σ when the supernova data were recalibrated), are consistent")])
edit("index.html", [
 ('data-number="4.2σ">\n                    <div class="stat-number">4.2σ</div>', 'data-number="~3σ">\n                    <div class="stat-number">~3σ</div>'),
 ("DESI DR2, top of a 2.8&sigma;&ndash;4.2&sigma; range", "DESI DR2 with supernova data; a 4.2&sigma; figure fell to 3.2&sigma; on recalibration"),
 ("expected in the second half of 2028", "expected in mid-2028"),
 ("they build, repair and preserve delicate quantum states using organizing principles no one yet understands", "they build and repair themselves, and some may make use of quantum effects, though how far is still debated"),
 ("Living cells seem to keep fragile quantum states alive in warm, noisy conditions that would destroy them in a laboratory. Understanding how would", "Some experiments suggest that living cells make use of quantum effects in warm, noisy conditions that quickly destroy them in a laboratory. This is still debated. If it holds, understanding how would")])
edit("media.html", [("a result the framework is consistent with.</div>\n                    <a href=\"validation.html\" class=\"news-card-link\">View Full Analysis", "a result the framework is consistent with. Update: in November 2025 a recalibration of the supernova data lowered the 4.2σ figure to 3.2σ.</div>\n                    <a href=\"validation.html\" class=\"news-card-link\">View Full Analysis")])
edit("quest-map.html", [("runs about 2.8 to 4.2 sigma depending on which supernova compilation is combined.", "stands at about 3 sigma. The top figure was 4.2 until the Dark Energy Survey recalibrated its supernovae in November 2025, which brought it to 3.2.")])
edit("results.html", [
 ("(DR2, up to 4.2&sigma; significance)", "(DR2, up to 4.2&sigma; as published; 3.2&sigma; after the November 2025 supernova recalibration)"),
 ("depending on which supernova compilation is combined with the DESI and CMB data. Both", "depending on which supernova compilation is combined with the DESI and CMB data. In November 2025 the Dark Energy Survey " + A + ", and the 4.2&sigma; combination fell to 3.2&sigma;. Both"),
 ("strengthened the preference to as much as 4.2&sigma;. If it holds", "strengthened the preference to as much as 4.2&sigma;, a figure that fell to 3.2&sigma; when the supernova data were recalibrated in November 2025. If it holds")])
edit("testing-schedule.html", [
 ("(DESI DR2, up to 4.2σ)</span>", "(DESI DR2, up to 4.2σ as published) | Revised: November 2025 (3.2σ after supernova recalibration)</span>"),
 ("The cosmological constant (Λ) is now disfavored at up to 4.2σ.</p>", "In November 2025 the Dark Energy Survey " + A + ", and the 4.2σ combination fell to 3.2σ. The cosmological constant (Λ) is now disfavored at about 3σ.</p>"),
 ("<li>Axis of evil alignment: (210°, -60°)</li>", "<li>Axis of evil alignment: (210°, -60°), which is 40° from the predicted axis and so outside the ±30° range</li>"),
 ("<li>Galaxy spin correlations (Shamir 2022): consistent direction</li>", '<li>Galaxy spin correlations (Shamir 2022): consistent direction, but disputed. Independent reanalyses found no preferred direction (<a href="https://arxiv.org/abs/2404.06617" target="_blank" rel="noopener">Patel &amp; Desmond 2024</a>; <a href="https://arxiv.org/abs/2410.18884" target="_blank" rel="noopener">Stiskalek &amp; Desmond 2024</a>)</li>')])
edit("validation.html", [
 ("DESI's own 4.2σ preference for evolving dark energy is DESI's result;", "DESI's own preference for evolving dark energy, about 3σ, is DESI's result;"),
 ("at 2.8σ to 4.2σ depending on the supernova compilation. The framework expects", "at about 3σ. (The published range was 2.8σ to 4.2σ; the top figure fell to 3.2σ when the supernova data were recalibrated in November 2025.) The framework expects"),
 ("DESI up to 4.2σ &nbsp;", "DESI about 3σ &nbsp;"),
 ("favored at up to 3.9σ in DR1 and up to 4.2σ in DR2.", "favored at up to 3.9σ in DR1 and up to 4.2σ in DR2 as published, the latter now 3.2σ after a supernova recalibration."),
 ("already favors at up to 4.2σ persists", "already favors at about 3σ persists"),
 ("Significance range 2.8–4.2σ across supernova dataset combinations.", "Significance range 2.8–4.2σ across supernova dataset combinations, as published. In November 2025 the Dark Energy Survey " + A + ", and the 4.2σ combination fell to 3.2σ."),
 ("A cosmological constant is now disfavored at up to 4.2σ. The signal did not diminish with more data. It grew.", "A cosmological constant is now disfavored at about 3σ. The preference grew from DR1 to DR2, then weakened when the supernova data were recalibrated. DESI's five-year analysis will show which way it goes."),
 ("Current edition: 6A.</strong>", "Current edition: 6D.</strong>"),
 ("Logged as a partial validation pass.</p>\n        <div class=\"tl-sigma\">Sigma → holds or ↑ slightly</div>", "Logged as partial, not as a pass.</p>\n        <div class=\"tl-sigma\">Sigma → holds</div>"),
 ("Documented 2024 · Euclid first", "Earlier listed as 2024; the oldest archived edition of the book dates from October 2025 · Euclid first"),
 ("Documented 2024 · Ongoing", "Earlier listed as 2024; the oldest archived edition of the book dates from October 2025 · Ongoing")])
edit("results-elite-performance.html", [("Not yet run. Target Q3 2026.", "Not yet run. Planned February to March 2027.")])
