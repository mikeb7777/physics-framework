"""Correct the figures and the signal-loss section of the Isolation post, with a dated note."""
import re
F='blog-isolation.html'; L=open(F,encoding='utf-8').read()
def r(a,b,n=1):
    global L
    assert L.count(a)==n,(L.count(a),a[:70]); L=L.replace(a,b)
def cut(start,end,new):
    global L
    i=L.index(start); j=L.index(end,i); L=L[:i]+new+L[j:]
P=lambda *x:''.join(f'<p>{t}</p>\n\n' for t in x)
# header
r('<span class="post-date">December 21, 2025</span>','<span class="post-date">December 21, 2025</span>\n        <span class="post-date"><a href="#corrections">Edited December 29, 2026</a></span>')
r('"datePublished": "2025-12-21"}','"datePublished": "2025-12-21", "dateModified": "2026-12-29"}')
# timing
r('1,000 ÷ 10,000,000,000 = 0.0001 = 0.01%','1,000 ÷ 10,000,000,000 = 0.0000001')
r("That's a one in 100,000 chance that any given civilization is alive right now.","That's a one in 10 million chance that any given civilization is alive right now.")
r('Expected number of contactable civilizations within our reach right now: less than 0.01','Expected number of contactable civilizations within our reach right now: about 0.000007, or one chance in 140,000. That rests on generous guesses about life and a short guess about how long a civilization lasts. If civilizations last a million years, the odds improve a thousandfold, and are still less than one in a hundred.')
r("We'd have to wait about 3 million years between opportunities for contact, on average.","Seventy civilizations spread over 10 billion years is one roughly every 140 million years.")
# horizon
r('Do the math: At about 4,200 megaparsecs (13.7 billion light-years), recession velocity equals the speed of light. Beyond that distance, galaxies recede faster than light can travel through the expanding space between us.','Do the math: At about 4,100 megaparsecs (13.4 billion light-years), recession velocity equals the speed of light. Beyond that distance, galaxies recede from us faster than light.')
cut('<p>This distance is called the cosmic event horizon.','<h3>The Multi-Generational',P("That is not quite the limit on contact, though. Light sent from a little beyond that distance can still make headway, because the rate of expansion is itself changing. The real limit is called the cosmic event horizon, and it lies about 16.5 billion light-years away. No signal sent from beyond it today will ever reach us, no matter how long we wait.",
 "So everything past about 16.5 billion light-years is not just difficult to contact now; it's physically impossible to contact. More than ninety-five percent of the galaxies we can see are already out there."))
# generations
r("They're receding from us at about 73 km/s due to cosmic expansion (about 0.024% the speed of light, negligible relativistic effects, but the distance matters enormously).","Cosmic expansion plays no part here, because gravity holds the galaxy together. The distance alone is enough.")
cut('<p>Year 1,000 (Earth time): Our message reaches Kepler-442','<h3>Signal Degradation',
 P("Year 1,000 (Earth time): Our message reaches them. But the signal we answered was already 1,000 years old when we heard it. By the time our reply arrives, 2,000 years have passed since they sent it.",
   "Let's say their civilization lasts 2,000 years total (optimistic). When they sent the signal, they were perhaps 500 years into their technological phase. When our reply arrives, 2,500 years have gone by since that phase began. They have been gone for 500 years.")
 +'<h3>But it gets worse:</h3>\n\n'
 +P("We won't know that. The earliest any answer could come back is Year 2,000 (Earth time). So we listen for another thousand years after our message lands, for a reply that nobody was there to send.",
    "The only message we ever receive is from a civilization that had 500 years left when we heard it, and was gone long before it could hear us.")
 +'<h3>The Generational Reality</h3>\n\n<h3>Now think about this from a human perspective:</h3>\n\n'
 +P('Generation 1 (Year 0): "We found aliens! We sent a message!"',
    'Generation 40 (Year 1,000): "Our message should be arriving about now. We have no idea if they still exist. We\'re still listening."',
    'Generation 80 (Year 2,000): "This is the first year an answer could reach us. There isn\'t one."',
    "Eighty human generations, entire civilizations rising and falling, for a single question and its answer.",
    "And that's only at 1,000 light-years. Even at the edge of the 50-light-year bubble we called the \"practical horizon,\" one exchange takes a hundred years, or about four generations. A dozen exchanges would take about fifty."))
# signal section
cut('<h3>Signal Degradation','<h3>The Simultaneity Problem</h3>',
 '<h3>Can the Message Survive the Trip?</h3>\n\n'
 +P("You might expect the journey itself to ruin the message. It does make things harder. A signal fades with the square of the distance: ten times farther away means a hundred times weaker. Stars drift past each other at tens of kilometers per second, which moves a signal at 1,420 MHz by a tenth of a megahertz or so, enough to miss it on a narrow receiver. Thin gas between the stars smears a sharp pulse, most of all at low frequencies. Dust blocks visible light.",
    "But none of this destroys the message. Astronomers search huge numbers of radio channels at once. They correct for the smearing routinely, every time they study a pulsar thousands of light-years away. Radio passes through dust almost untouched.",
    'In 2025 a team led by Sofia Sheikh worked out how far our own signals could be picked up by equipment no better than ours. The strongest, the planetary radar once sent from Arecibo, could be detected from as far as 12,000 light-years. [1] That is a narrow beam, sent now and then, so someone would have to be in its path and listening at the right moment.',
    "So physics lets the message through. What it won't do is hurry. From 12,000 light-years away, an answer takes 24,000 years to come back, which is longer than all of recorded history several times over. The message can outlive the people who sent it. That is the real barrier, and it is made of time."))
r("For a civilization receding at even 1% light speed, an event we observe as happening \"now\" in their frame (after accounting for light travel time) actually occurred at a different time in a reference frame moving at a different velocity relative to both us and them.","For stars near us the difference is small, because they move slowly compared with light. Across the galaxy it can add up to years. Between distant galaxies it becomes enormous.")
r('Even calculating whether two civilizations exist at the same time requires specifying a reference frame. The faster cosmic expansion carries galaxies apart, the more ambiguous "simultaneous existence" becomes.','Even asking whether two civilizations exist at the same time means first agreeing whose time to use.')
cut('<h3>The Ultimate Boundary','<h3>The Density Problem','')
r("In fact, we observe exactly this pattern: We've never found planets in globular clusters despite searching. Nearly all the exoplanets we've discovered orbit stars in low-density regions like ours. The data confirms it: habitable places are isolated.","What we have found so far leans this way without proving it. A search of one large globular cluster turned up no close-in giant planets, although one planet is known in another, called M4. [2] Nearly all the exoplanets we've discovered orbit stars in low-density regions like ours, but those are also the easiest places for us to look.")
r("(0.000001% of the galaxy's diameter)","(0.05% of the galaxy's diameter)")
r('Probability two civilizations exist simultaneously = 0.01% (one in 10,000 chance).','A civilization that lasts 1,000 years has about a one in 10 million chance of existing at the moment we look.')
cut('<p>Relativistic isolation: -','<h3>The Protective Boundary</h3>',
 P("Expansion isolation: More than ninety-five percent of the galaxies we can see are already permanently out of reach.",
   "Conversation isolation: A message can cross thousands of light-years, but each exchange takes twice the distance in years. Past a few dozen light-years, no one who asks a question lives to hear the answer.",
   "Put together, and using the guesses above, the chance that someone is within reach of a conversation with us right now is around one in 140,000. Change the guesses and the number moves. The shape of the problem doesn't.",
   "The universe isn't just big. It's arranged in a way that makes conversation very hard: through distance, through time, through where life can safely settle, and through the expansion of space itself."))
r('Within our 50-light-year bubble, we\'ve already discovered extraordinary things. We know about planets where it rains molten glass (HD 189733b, 63 light-years away). Planets with iron rain (WASP-76b).','In our own corner of the galaxy, we\'ve already discovered extraordinary things. We know about a planet where it may rain molten glass (HD 189733b, about 64 light-years away) and one where it may rain iron (WASP-76b, more than 600 light-years away).')
r("an asteroid that's essentially a giant ball of metal and possibly the exposed iron-nickel core of a planet that never finished forming, worth an estimated $10 quintillion in metals. We've found diamonds on other planets (Neptune and Uranus likely have diamond rain in their interiors).","an asteroid unusually rich in metal, possibly part of the core of a planet that never finished forming. One popular estimate puts its metals at $10 quintillion. Neptune and Uranus may have diamond rain in their interiors.")
r('structured spacetime itself to enforce local isolation, and made long-distance communication physically impossible through signal degradation and fundamental physics limits.','and set a speed limit that turns every long-distance conversation into a matter of generations.')
r('their messages, even if sent, would arrive distorted beyond recognition, generations after they were sent, context destroyed by time and physics.','their messages, even if sent, would arrive generations later, with the world that sent them already changed or gone.')
r('perhaps we\'ll finally learn to value what\'s actually rare: each other.</p>','''perhaps we'll finally learn to value what's actually rare: each other.</p>

<h3>References</h3>

<p>[1] Sheikh, S. Z., et al. (2025). "Earth Detecting Earth: At What Distance Could Earth's Constellation of Technosignatures Be Detected with Present-day Technology?" <em>The Astronomical Journal</em>. <a href="https://arxiv.org/abs/2502.02614">arXiv:2502.02614</a>.</p>

<p>[2] NASA (2003). <a href="https://science.nasa.gov/missions/hubble/hubble-helps-confirm-oldest-known-planet/">Hubble Helps Confirm Oldest Known Planet</a>.</p>

<div id="corrections" style="background:#eef2f6; border-left:4px solid #5a6878; padding:0.9rem 1.1rem; border-radius:4px; font-size:.95rem; margin-top:2rem;">
<p><strong>What changed on December 29, 2026.</strong> We rechecked this post and found errors. These are corrected above:</p>
<ul style="padding-left:1.3rem">
<li>The odds that a 1,000-year civilization exists right now were given as 0.01%, one in 100,000 and one in 10,000. The sum gives one in 10 million. The time between chances was also wrong.</li>
<li>The distance where galaxies recede at light speed was called the cosmic event horizon. They are different: about 13.4 and 16.5 billion light-years.</li>
<li>Cosmic expansion was applied to a star inside our own galaxy, where it has no effect. The dates in that example were also 1,000 years out.</li>
<li>The post claimed that signals are destroyed on the way and that no message can cross more than about 10,000 light-years. That was wrong, and several of the figures behind it were wrong too. The section has been replaced.</li>
<li>The post said no planets had been found in globular clusters. One is known.</li>
</ul>
<p>The argument about distance and time still stands. The claim that physics itself blocks the message does not, and is withdrawn.</p>
</div>''')
L=re.sub(r'\n{3,}','\n\n',L); open(F,'w',encoding='utf-8').write(L)
# earlier copy: keep the text, say plainly that it has a known error
F2='blog-post-isolation-may-be-required.html'; S=open(F2,encoding='utf-8').read()
a='<p class="newer-version">This is an earlier version of this post. <a href="blog-isolation.html">Read the current version on the blog</a>.</p>'
assert S.count(a)==1
S=S.replace(a,'<p class="newer-version">This is an earlier version of this post, and some of its figures are wrong. The odds under &ldquo;The Timing Problem&rdquo; should be one in 10 million. <a href="blog-isolation.html">Read the corrected version on the blog</a>.</p>')
open(F2,'w',encoding='utf-8').write(S)
