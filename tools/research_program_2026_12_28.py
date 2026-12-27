"""28 Dec 2026: present the framework as a research program; record the failed CMB-constants
prediction (Planck test); bring the Bayesian section into line; November blog heading."""
import re
def edit(f, pairs):
    s = open(f, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:90])
        s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)

FAILED = '''<!-- A stated prediction that failed: the CMB constants, tested against Planck 27 Dec 2026 -->
<section class="sec sec-white" id="failed-prediction" style="padding-left:2rem; padding-right:2rem; scroll-margin-top:90px;">
  <div class="inner" data-aos="fade-up">
    <div class="section-label" style="margin-bottom:1.1rem;"><h2 style="color:var(--text);">One Prediction Has Failed</h2></div>
    <p style="font-size:1.05em; line-height:1.8; color:#1a1a1a; max-width:900px; margin:0 0 1.25rem;">Earlier editions of the book reported hints that five mathematical constants (&radic;3, &phi;, &radic;5, e and &pi;) leave marks in the cosmic microwave background. The book said the marks must also appear in Planck satellite data. In December 2026 we made that test. They do not appear.</p>
    <div style="display:flex; flex-wrap:wrap; gap:1.75rem; align-items:flex-start;">
      <figure style="flex:1 1 380px; margin:0;">
        <img src="planck-constants-test.png" width="1218" height="786" loading="lazy" style="width:100%; height:auto; border:1px solid #e4e7eb; border-radius:6px;" alt="Five points with error bars, one per constant, showing excess power in Planck data. The results are minus 0.6 sigma for root 3, minus 0.1 for phi, minus 0.1 for root 5, plus 1.3 for e and minus 0.2 for pi. All agree with zero.">
        <figcaption style="font-size:.88rem; line-height:1.6; color:#4a5868; margin-top:.6rem;">Extra or missing power in Planck 2018 temperature data at the scale of each constant, compared with the standard cosmological model. Bars are 1&sigma;. All five agree with zero.</figcaption>
      </figure>
      <div style="flex:1 1 320px; color:#1a1a1a; line-height:1.75;">
        <p style="margin:0 0 1rem;"><strong>The result.</strong> The largest deviation is 1.3&sigma;. Together the five agree with no effect, with a probability of 0.83. An excess or shortfall of more than about 5 percent at any of these scales is ruled out at 95 percent confidence.</p>
        <p style="margin:0 0 1rem;"><strong>What it changes.</strong> The claim is withdrawn, along with the 61 GHz frequency that was taken from it. This triggers a numbered revision of the book, Version 7A, now in preparation.</p>
        <p style="margin:0 0 1rem;"><strong>What it taught us.</strong> The original trend rose with frequency, and so does the older satellite&rsquo;s resolution. An instrument, plus ordinary noise, can imitate a pattern in nature.</p>
        <p style="margin:0; font-size:.92rem; color:#4a5868;">This is our own analysis of public data and has not been peer reviewed. Planck&rsquo;s data existed before the prediction was written, so this counts as a stated test that failed, not as a pre-registered one. <a href="https://github.com/mikeb7777/physics-framework/blob/main/tools/planck_constants_test.py" target="_blank" rel="noopener" style="color:#005ba5;">Run the code yourself</a>.</p>
      </div>
    </div>
  </div>
</section>

'''
s = open('validation.html', encoding='utf-8').read()
i = s.index('<h2>Bayesian Refinement &amp; Validation</h2>'); j = s.rindex('<section', 0, i)
k = s.rfind('<!--', 0, j)
j = k if k > 0 and '</section>' not in s[k:j] else j
s = s[:j] + FAILED + s[j:]
open('validation.html', 'w', encoding='utf-8').write(s)

edit('validation.html', [
('Each prediction the COSMIC Framework makes is a formal test event. When results come in, they feed directly back into the framework: passes of pre-registered predictions raise the sigma indicator, partial matches trigger parameter refinements, and falsifications trigger public revisions before the next test cycle begins. Five-sigma confidence is not claimed in advance. It is earned incrementally, through honest accounting of every result. Click either card to expand.',
 'The COSMIC Framework is a <a href="framework.html#research-program" style="color:#f1e303;">research program</a>, so it is judged on two questions. Are its predictions true? And does following it teach us something about the things it makes predictions about, whichever way they turn out? This section explains how each result changes the answer to both. Click any card to expand.'),
('<!-- Card 1: Iterative Refinement (collapsed by default) -->',
 '''<!-- Card 0: how a result moves confidence -->
      <div class="vv-card" id="vv-bayes">
        <div class="vv-card-header" onclick="toggleVV('vv-bayes')" role="button" tabindex="0" aria-expanded="false">
          <img src="science_24dp_1F1F1F_FILL1_wght500_GRAD200_opsz24.png" alt="">
          <h3>What Bayesian Means Here</h3>
          <div class="vv-card-chevron">&#9660;</div>
        </div>
        <div class="vv-card-body">
          <p class="vv-q">"How much should this result change your mind?"</p>
          <p>Bayes&rsquo; rule says that a result should move your confidence in an idea by one ratio: how likely the result was if the idea is true, divided by how likely it was if the idea is false.</p>
          <p><strong>A result that everyone expected moves nothing.</strong> Google&rsquo;s Willow chip behaved as the framework expects, and also as the standard theory of error correction expects. The ratio is close to one, so it tells us almost nothing about which is right.</p>
          <p><strong>An explanation written afterward moves very little.</strong> Once a result is known, it is easy to find a reason for it. That is why the four consistent results above carry no weight here.</p>
          <p><strong>A risky prediction, dated in advance, can move a lot.</strong> If the framework expects a result that standard physics does not, and the result arrives, confidence rises. If it does not arrive, confidence falls, and by the same rule.</p>
          <p>We have not put a number on our confidence, because the standard alternative to each prediction must be worked out first. Until then this page counts results and does not claim a probability.</p>
        </div>
      </div>

      <!-- Card 1: Iterative Refinement (collapsed by default) -->'''),
('"Every result improves the model."', '"Every result teaches us something. Not every result is good news."'),
('Science does not advance by being right. It advances by being wrong in useful ways.', 'Science advances by finding out, and being wrong in a useful way is one of the ways it finds out.'),
('This is why the COSMIC Framework does not treat falsification as a threat. It treats it as the mechanism by which confidence is earned. A pre-registered prediction that passes', 'A failed prediction counts against the framework. It can still leave behind a measurement, a limit or a better question. A pre-registered prediction that passes'),
('No result is wasted, and none is hidden. Five-sigma significance is not a destination you arrive at by being cautious. It is where you end up after following every sign, taking every turn, and being honest about every road that was closed.',
 'None is hidden.</p>\n          <p>There is also a point at which to stop driving. If predictions keep failing, and the framework survives only by adjusting itself afterward, it should be set aside.'),
('something important is happening. This is bidirectional convergence: not just theory predicting observation, but independent observations from entirely unrelated domains all pointing back to the same theoretical foundation. General relativity earned its standing through exactly this pattern.',
 'the idea deserves attention. General relativity earned its standing this way.'),
('a century later each independently demanded curved spacetime as its explanation. No single one was conclusive. Together, they were decisive.',
 'a century later all fit curved spacetime. Most were predicted in numbers before they were measured. That is what made them decisive.'),
('The COSMIC Framework is tracing the same arc. Dark energy', 'The COSMIC Framework is not there. Dark energy'),
('four phenomena from four independent domains, each consistent with the same information processing substrate. If the pattern holds, it shows that the core insight, information as substrate, has explanatory power across independent domains. It does <strong>not</strong> mean the framework is final, proven, or immune to revision. Science seeks better understanding, not ultimate truth. A framework at this threshold is worthy of rigorous testing and systematic challenge. This is how physics works at its best: multiple independent witnesses to the same underlying truth.',
 'four phenomena, each consistent with an information substrate, and each written into the framework after the result was known. They show that the idea can be applied widely. They do <strong>not</strong> show that it is right. For that it needs what general relativity had: predictions with numbers, made in advance, in more than one field. The first of those report from 2027.'),
('Observation does not match the prediction. A numbered edition revision is triggered. The postulate that did not hold is identified, revised, and published. A validation gate that is not met initiates formal corrective action that ultimately improves accuracy on the next test cycle.',
 'Observation does not match the prediction. It counts against the framework, and a numbered edition is triggered. The claim that did not hold is identified, then withdrawn or revised in public, with the reason.'),
('Revision → better model → Sigma ↑ later', 'Confidence ↓ · claim withdrawn or revised'),
('Every result, confirmation or falsification, is fuel. Because the COSMIC Framework retains every confirmed result in physics, a falsified prediction is a precise diagnostic: it locates which postulate to revise and exactly which direction to correct it. The path to 5&#8209;sigma runs through iteration, not luck.',
 'Every result is used, whichever way it goes. A pass raises confidence. A failure lowers it and shows where the framework went wrong. The indicator below moves only on pre-registered predictions, and it can stay at zero.'),
('letter revision (e.g. 6B)</div>\n      <div class="tl-chip red">', 'letter revision (e.g. 7A→7B)</div>\n      <div class="tl-chip red">'),
('numbered edition triggered (e.g. 6→7) · lesson logged', 'numbered edition triggered (e.g. 6→7) · reason published'),
('Now · Sep 2026</div><div class="ms-sub">First pre-registrations filed · COSMIC-005, 007', 'Now · Dec 2026</div><div class="ms-sub">First pre-registrations filed · COSMIC-005, 007 · CMB constants failed'),
('A letter revision (e.g. 6B) refines', 'A letter revision (e.g. 7A→7B) refines'),
('receives letter revision 6B to document', 'receives a letter revision to document'),
('Element 19 is revised internally. Edition 7 registers a more precise prediction', 'Element 19 is revised, and the next numbered edition registers a more precise prediction'),
('Recorded as falsified. Edition 7 triggered. Element 19 refined. Next prediction more precise and harder to confirm by chance.', 'Recorded as falsified. A new numbered edition is triggered, and Element 19 is revised.'),
('A confirmed null result still advances the framework by establishing where in the physical hierarchy information processing transitions from reversible to irreversible. That boundary is a significant finding in its own right.', 'A null result would count against the prediction. It would also set a limit on where, if anywhere, information processing becomes irreversible at this scale.'),
('(6A, 6B) address yellow-light', '(6A, 6B) address yellow-light'),
('It was not triggered by a falsified prediction; no prediction has been falsified to date.', 'It was not triggered by a falsified prediction. The next one is: in December 2026 the prediction that mathematical constants mark the cosmic microwave background <a href="#failed-prediction" style="color:#ffffff; text-decoration:underline;">failed against Planck data</a>, and Version 7A is in preparation.'),
('None counts as a test: the earliest surviving record of each prediction dates from after the result it describes.', 'None counts as a test: the earliest surviving record of each prediction dates from after the result it describes. One earlier claim, about mathematical constants in the cosmic microwave background, <a href="#failed-prediction" style="color:inherit; text-decoration:underline;">has failed</a>.'),
('Every result moves the needle.', 'Every result is published.'),
])

RP = '''<section class="content-section" id="research-program" style="background:#f5f7fa; scroll-margin-top:80px;">
    <div class="section-container" data-aos="fade-up">
    <h2 class="section-title">What Kind of Thing This Is</h2>
    <p class="content-text">The COSMIC Framework is a research program, not a finished theory. The philosopher of science Imre Lakatos used the term for a body of work that is judged not only by whether each claim is true, but by whether following it keeps leading to new knowledge. This one has three parts.</p>
    <p class="content-text"><strong style="color:#8B0000;">A core commitment.</strong> Information is physical and relational, and spacetime, matter and energy emerge from it. This is the starting assumption. It is not tested directly.</p>
    <p class="content-text"><strong style="color:#8B0000;">A method.</strong> For any phenomenon, ask what information is being stored, transmitted, transformed or organized, and under what constraint. This is the vehicle. It says where to look and what to measure.</p>
    <p class="content-text"><strong style="color:#8B0000;">Predictions.</strong> Following the method produces specific claims, each of which can fail.</p>
    <p class="content-text">The framework is therefore judged twice. Are its predictions true? And does following it teach us something about the things it makes predictions about, whichever way they turn out? A failed prediction counts against the framework. It can still leave behind a measurement, a limit or a better question. <a href="validation.html#failed-prediction" style="color:#005ba5;">One already has</a>.</p>
    <p class="content-text">The second standard does not excuse failure on the first. If predictions keep failing, and the framework survives only by adjusting itself afterward, it should be set aside.</p>
    </div>
    </section>

    '''
s = open('framework.html', encoding='utf-8').read(); m = '<section class="content-section" id="methodology"'; assert s.count(m) == 1
open('framework.html', 'w', encoding='utf-8').write(s.replace(m, RP + m))

LINK = '<a href="validation.html#failed-prediction" style="color:#005ba5;">'
s = open('visualizations.html', encoding='utf-8').read()
def sub(pat, new):
    global s
    s, n = re.subn(pat, lambda _: new, s, flags=re.S); assert n == 1, (n, pat[:80])
sub(r'<div class="figure-caption">The teal line rises from bottom-left.*?</div>', '<div class="figure-caption"><strong>Tested and not confirmed.</strong> The line rises with frequency, and earlier editions read that as a hint of new physics. Planck satellite data show no signal at this scale, so the reading is withdrawn. The dashed line marks 61 GHz, which no longer has any special status.</div>')
sub(r'Established physics predicts that π should behave identically at every frequency\.', 'A real signal in the sky should look the same at every frequency.')
sub(r'The dashed yellow line marks 61 GHz, a critical threshold where the deviation crosses zero\.', 'The dashed yellow line marks 61 GHz, where it crosses zero.')
sub(r'(?<=The key finding:</strong> )Rather than staying flat.*?(?=</p>)', 'Every deviation is under 1&sigma;, so together they agree with zero. The rise from −0.68σ to +0.21σ (r = 0.91) looks orderly, but WMAP’s resolution also sharpens steadily with frequency, and with only five points a trend this strong appears by chance about 3 percent of the time. We keep the chart because it shows how a pattern can come from the instrument and from noise.')
sub(r'<div class="viz-caveat"><strong>Read with care\.</strong> This is a preliminary, single-investigator analysis of public WMAP data\. The &pi;.*?</div>', '<div class="viz-caveat"><strong>Status: withdrawn, December 2026.</strong> ' + LINK + 'The Planck test</a> found no excess at the scale of &pi; or of four other constants. The earlier estimate of about 91% non-random is also withdrawn. Original paper: <a href="https://doi.org/10.5281/zenodo.16376121" target="_blank" rel="noopener">10.5281/zenodo.16376121</a>.</div>')
sub(r'<div class="figure-caption">The sharp φ peak at 61 GHz.*?</div>', '<div class="figure-caption"><strong>An earlier idea, now without support.</strong> The φ peak at 61 GHz was drawn from the WMAP analysis in Figure 1, which did not hold when it was ' + LINK + 'tested against Planck data</a>.</div>')
sub(r'(?<=Key pattern:</strong> )The golden ratio φ \(gold line\).*?(?=</p>)', 'The golden ratio φ (gold line) was drawn with a sharp peak at 61 GHz while the others shift gradually. No data now support that peak, and the framework no longer names a special frequency.')
s = s.replace("label: 'Critical 61 GHz'", "label: '61 GHz'")
open('visualizations.html', 'w', encoding='utf-8').write(s)

NOTE = '\n    <p class="paper-abstract" style="border-left:4px solid #8B0000; padding-left:.9rem;"><strong>Update, December 2026:</strong> the CMB signals reported here did not hold when tested against Planck data, and the framework no longer claims them. ' + LINK + 'See the test</a>.</p>'
s = open('research-publications.html', encoding='utf-8').read()
for d in ('16376121', '16285789', '16804086'):
    i = s.index('DOI: 10.5281/zenodo.' + d); j = s.index('</p>', s.index('class="paper-abstract"', i)) + 4
    s = s[:j] + NOTE + s[j:]
open('research-publications.html', 'w', encoding='utf-8').write(s)

W = ' The 61 GHz value given earlier came from the CMB analysis and is withdrawn (December 2026).'
for f in ('results.html', 'testing-schedule.html'):
    s = open(f, encoding='utf-8').read()
    assert s.count('Enhancement at mathematical-constant frequencies (61 GHz φ resonance)') == 1, f
    s = s.replace('Enhancement at mathematical-constant frequencies (61 GHz φ resonance)', 'Enhancement at mathematical-constant frequencies')
    a = 'enhancement at frequencies related to mathematical constants (π, φ, e).'
    s = s.replace(a, a + W); open(f, 'w', encoding='utf-8').write(s)
edit('results.html', [('the stated falsification condition was met (none yet)', 'the stated falsification condition was met (none of these 55; an earlier stated test, <a href="validation.html#failed-prediction" style="color:#005ba5;">constants in the CMB</a>, failed in December 2026)')])

s = open('blog.html', encoding='utf-8').read()
for c in ('index-date', 'post-date'):
    a = f'<span class="{c}">October 10, 2026</span>'; assert s.count(a) == 1
    s = s.replace(a, f'<span class="{c}">November 2026 (first published October 10)</span>')
open('blog.html', 'w', encoding='utf-8').write(s)
