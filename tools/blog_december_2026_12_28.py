"""December 2026 post: What Is a Research Program? Approved and published 28 Dec 2026."""
p='blog.html'; s=open(p,encoding='utf-8').read()
DATE='December 28, 2026'
IDX='''      <div class="index-item">
        <div class="index-meta">
          <span class="index-category">Philosophy of Science</span>
          <span class="index-date">'''+DATE+'''</span>
        </div>
        <h3><a href="#research-program">What Is a Research Program?</a></h3>
        <p>In 1846 an unseen planet rescued Newton's gravity. Thirteen years later astronomers tried the same rescue again, and it failed. The difference between the two explains what a research program is, and what ours is for.</p>
      </div>

'''
P=['In 1846 the planet Uranus was not where Newton&rsquo;s laws said it should be. Astronomers did not throw the laws away. They proposed an unseen planet, worked out where it had to be, and pointed a telescope at the spot. Neptune was there.',
'In 1859 it was Mercury&rsquo;s turn to misbehave. The same move was tried: another unseen planet, already given a name, Vulcan. It was never found. The answer, when it came in 1915, was general relativity.',
'The same method worked once and failed once. How do you tell the difference while it is still going on?',
('h','History'),
'In 1934 Karl Popper argued that a scientific idea must be able to fail. In 1962 Thomas Kuhn pointed out that scientists do not drop a good theory at the first failure, and are often right not to. In 1970 the philosopher Imre Lakatos offered a way to hold both thoughts.<sup><a href="#rp-ref-1">[1]</a></sup> He said that we should judge not a single theory but a <em>research program</em>: a core idea, a method for working outward from it, and the string of predictions that follow.',
('h','Use'),
'A program is <em>progressive</em> if following it keeps turning up things nobody knew. Neptune was that. It is <em>degenerating</em> if it only patches itself after each surprise. Vulcan was heading that way.',
('h','Function'),
'The COSMIC Framework is a research program. Its core is that information is physical, and that space, time, matter and energy emerge from it. We do not test that directly. Its method is a question to put to anything: what information is being stored, sent, changed or organized here, and under what limits? That is the vehicle. It tells us where to look. Its predictions are what we find when we get there, and each one can fail.',
'One just did. Earlier editions of the book said that certain mathematical constants leave marks in the oldest light in the universe. This month we checked that against data from the Planck satellite. <a href="validation.html#failed-prediction">The marks are not there</a>, and the claim is withdrawn. What is left is still worth having: a limit on how large any such mark could be, and a clear example of how an instrument can imitate a pattern in nature.',
('h','When to stop'),
'There is a weak spot in this way of thinking, and Lakatos&rsquo;s friend Paul Feyerabend found it. If a struggling program might always recover, when should you give up? Lakatos never set a deadline. We think a program that asks for your attention owes you one, so here is ours. If the predictions keep failing, and the framework survives only by adjusting itself afterward, it should be set aside.',
'The first predictions we put on record in advance will be decided from 2027. We will publish what happens either way.']
body='\n\n'.join(f'        <h3>{x[1]}</h3>' if isinstance(x,tuple) else f'        <p>{x}</p>' for x in P)
ART='''    <!-- Blog Post: What Is a Research Program? -->
    <article id="research-program" class="blog-post" data-aos="fade-up">
      <div class="post-meta">
        <span class="post-category">Philosophy of Science</span>
        <span class="post-author">By Michael K. Baines</span>
        <span class="post-date">'''+DATE+'''</span>
      </div>

      <div class="post-toggle">
        <div>
          <h2>What Is a Research Program?</h2>
          <p class="post-subtitle">Where the idea came from, how scientists use it, and what it means for the COSMIC Framework.</p>
        </div>
        <button type="button" class="toggle-button collapsed" aria-label="Expand article"></button>
      </div>

      <div class="post-content collapsed" id="research-program-content">

'''+body+'''

        <hr style="margin: 2rem 0; border: none; border-top: 2px solid #e0e0e0;">

        <h3 id="rp-references">References</h3>

        <p style="font-size:0.9rem; line-height:1.8; color:#555;">
          <span id="rp-ref-1">[1] Lakatos, I. (1970), &ldquo;Falsification and the Methodology of Scientific Research Programmes,&rdquo; in Lakatos and Musgrave (eds.), <em>Criticism and the Growth of Knowledge</em>, Cambridge University Press. For an introduction, see <a href="https://plato.stanford.edu/entries/lakatos/" target="_blank" rel="noopener">Imre Lakatos</a>, Stanford Encyclopedia of Philosophy.</span>
        </p>
      </div>
    </article>

'''
a='      <h2>Recent Articles</h2>\n\n'; assert s.count(a)==1; s=s.replace(a,a+IDX)
b='    <!-- Blog Post: Reading the Whole Map -->\n'; assert s.count(b)==1; s=s.replace(b,ART+b)
open(p,'w',encoding='utf-8').write(s)
