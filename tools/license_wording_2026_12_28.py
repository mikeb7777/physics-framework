"""One rule on commercial use, decided by Michael on 28 December 2026: not allowed for the
book, papers or website without written permission. Code stays MIT, raw data stays CC0.
Takes effect 4 January 2027, because the terms promise subscribers notice first."""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def edit(name, pairs):
    p = os.path.join(R, name); s = open(p, encoding="utf-8").read()
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:90]); s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
NC = '<a href="https://creativecommons.org/licenses/by-nc/4.0/" target="_blank" rel="noopener">Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)</a>'
edit("legal.html", [
 ("All research published by Ic² Research Institute is provided under open licenses unless otherwise stated. You are free to read, download, and share our research materials; use our data for academic or personal research; and build upon our work with proper attribution. You may not use our content for commercial purposes without prior written consent.",
  'You are free to read, download, and share our research papers, and to build upon them with proper attribution. You may not use the book, the papers, or the content of this website for commercial purposes without prior written permission. Code and raw data have their own licenses. See <a href="#copyright">Copyright &amp; Licensing</a> for the details.'),
 ('<h2>Copyright &amp; Licensing</h2><span class="last-updated">Last Updated: March 2026</span>',
  '<h2>Copyright &amp; Licensing</h2><span class="last-updated">Last Updated: December 28, 2026 &nbsp;|&nbsp; Effective Date: January 4, 2027</span>'),
 ("Most of our content is freely available under permissive licenses to enable the widest possible dissemination and building upon of research.",
  "Our research is free to read, and anyone may check it, share it, and build on it. Commercial use of the book, the papers, and the content of this website requires prior written permission."),
 ("Unless otherwise specified, research publications are licensed under <strong>Creative Commons Attribution 4.0 International (CC BY 4.0)</strong>. You may share, adapt, and use the material for any purpose including commercially, provided you give appropriate attribution, link to the license, and indicate if changes were made.",
  "Unless otherwise specified, research papers published from January 4, 2027 are licensed under <strong>" + NC + "</strong>. You may share and adapt the material for non-commercial purposes, provided you give appropriate attribution, link to the license, and indicate if changes were made.</p>\n        <p>A paper already released under another license, such as CC BY 4.0, keeps the license shown on it. That permission cannot be withdrawn."),
 ("Open-source code repositories are typically licensed under the <strong>MIT License</strong> unless otherwise stated in individual repositories on GitHub.",
  "Our analysis and simulation code is licensed under the <strong>MIT License</strong> unless otherwise stated, so that anyone can run and check it. The MIT License allows commercial use of the code. It does not cover the book, the papers, or the text, images, and logos of this website, even where they are stored in the same repository."),
 ("The PDF is provided for free personal and educational use only. Redistribution, resale, or commercial use requires prior written permission.",
  "You may download, read, and share the book unaltered for personal and educational use. Resale, any other commercial use, derivative works, and substantial quotation require prior written permission."),
])
edit("terms-conditions.html", [
 ("Last Updated: September 2026", "Last Updated: December 28, 2026. The licensing changes in sections 3 and 4 take effect on January 4, 2027."),
 ("Reproduce, republish, or redistribute content without permission, except as permitted by applicable open licenses", "Reproduce, republish, or redistribute content without permission, except as its license or the notice in the book allows"),
 ("Use content for commercial purposes without prior written authorization", "Use the book, the papers, or the content of this website for commercial purposes without prior written permission, unless the license shown on the work allows it"),
 ("Modify or create derivative works outside of CC license permissions", "Modify or create derivative works, except as the license on the work allows"),
 ("Research publications are generally available under Creative Commons Attribution 4.0 (CC BY 4.0). Code is generally available under the MIT License.",
  "Research papers published from January 4, 2027 are available under " + NC + " unless otherwise stated. Papers released earlier keep the license shown on them. Code is available under the MIT License, and raw research data is generally released under CC0."),
])
p = os.path.join(R, "LICENSE"); mit = open(p, encoding="utf-8").read()
assert mit.startswith("MIT License")
open(p, "w", encoding="utf-8").write("""WHAT THIS LICENSE COVERS

The MIT License below covers the software in this repository: the scripts,
simulation code and analysis code.

It does not cover the book "A Quest for The Big TOE" in any version or format,
the papers, the posters, or the text, images, videos and logos of the website.
Those are copyright Michael K. Baines, or the owners credited beside them.
Commercial use requires prior written permission, unless the license shown on
the work allows it. Details: https://eequalsicsquared.com/legal.html#copyright

----------------------------------------------------------------------------

""" + mit)
