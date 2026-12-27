"""28 Dec 2026: framework.html, what other research programs taught us (failure, contribution, lesson, our own record)."""
R=[
('The ether, 1887','Physicists expected light to travel through an unseen medium. Albert Michelson and Edward Morley looked for the Earth&rsquo;s motion through it and found no sign of it.','One of the most useful null results in physics. It helped to clear the way for relativity.','Say in advance how big the effect should be. They expected a shift of 0.4 of a fringe and saw at most a small fraction of that, so the result could not be argued away.','Partly','Our dated predictions say which way a result should go. Several do not yet say by how much.','https://hyperphysics.gsu.edu/hbase/Relativ/mmhist.html','HyperPhysics'),
('Steady-state cosmology, 1948','Hermann Bondi, Thomas Gold and Fred Hoyle proposed a universe that always looks the same. The cosmic microwave background, found in 1965, persuaded most astronomers otherwise.','It was definite enough to test, and it gave observers something to aim at.','Make claims that can be checked, and drop them when the check goes against you.','Doing','Each test has a stated condition for failure. The first claim to meet one has been withdrawn.','https://physicstoday.aip.org/obituaries/fred-hoyle','Physics Today'),
('The first gravitational-wave claims, 1969','Joseph Weber announced signals that other laboratories could not reproduce.','He founded the field. Later detectors found the real thing in 2015.','Fix the rules of analysis before looking, and have others repeat the work. LIGO even hid fake signals in its own data to test its teams.','Not yet','No independent group has repeated any of our analyses, and we have not reported a blind one.','https://www.aps.org/apsnews/2020/02/joseph-weber-first-gravitational-wave','APS News'),
('Proton decay, 1980s','The simplest theory that unified three of the forces said that protons should decay. Huge underground detectors saw none, and that version was ruled out.','The same detectors caught neutrinos from an exploding star in 1987 and opened a new kind of astronomy.','Design a test so that it is worth doing even if you are wrong.','Doing','The failed Planck test left a limit on any such signal. We aim for that each time.','https://www.aps.org/apsnews/2024/10/underground-discovery-particle-physics','APS News'),
('Faster-than-light neutrinos, 2011','The OPERA team measured neutrinos arriving 60 billionths of a second early. The cause was a badly connected fiber-optic cable.','The team put the puzzle up for scrutiny and it was solved within months.','Publish everything needed to find your mistake.','Partly','The code for the Planck test is public. The code for the original 2025 analysis is not.','https://home.cern/opera-experiment-reports-anomaly-in-flight-time-of-neutrinos-from-cern-to-gran-sasso/','CERN'),
('Ripples from the Big Bang, 2014','The BICEP2 telescope reported a signal from the first instant of the universe. Planck data showed that it could be explained by dust in our own galaxy.','The two teams worked together to correct it, and set a limit that still guides the search.','Check against independent data before you announce.','We missed this','In 2025 we published our microwave background result from one satellite, when Planck&rsquo;s data were already public. The test that settled it came more than a year later.','https://www.esa.int/Science_Exploration/Space_Science/Planck/Planck_gravitational_waves_remain_elusive','ESA'),
('Psychology repeats itself, 2015','Researchers repeated 100 published studies. Of the originals, 97 percent had reported a significant result. Of the repeats, 36 percent did.','It pushed many fields toward registering studies before the data are collected.','Write the prediction down, with a date, before the result exists.','Doing since 2026','Our four earlier matches were not on record in advance, so we do not count them.','https://doi.org/10.1126/science.aac4716','Science'),
]
col={'Doing':'#1e7e34','Doing since 2026':'#1e7e34','Partly':'#7a5000','Not yet':'#8B0000','We missed this':'#8B0000'}
cards=''.join(f'''
      <div style="flex:1 1 340px; box-sizing:border-box; background:#fff; border:1px solid #dfe4ea; border-left:4px solid {col[st]}; border-radius:8px; padding:1.35rem 1.4rem;">
        <h3 style="margin:0 0 .6rem; font-size:1.08rem; color:#1a1a2e;">{t}</h3>
        <p style="margin:0 0 .6rem; line-height:1.65; color:#2c3e50; font-size:.95rem;">{a} <a href="{u}" target="_blank" rel="noopener" style="color:#005ba5;">{n}</a></p>
        <p style="margin:0 0 .6rem; line-height:1.65; color:#2c3e50; font-size:.95rem;"><strong>What it left behind.</strong> {b}</p>
        <p style="margin:0 0 .6rem; line-height:1.65; color:#2c3e50; font-size:.95rem;"><strong>Lesson.</strong> {l}</p>
        <p style="margin:0; line-height:1.65; color:#2c3e50; font-size:.95rem;"><strong style="color:{col[st]};">Our record: {st.lower()}.</strong> {o}</p>
      </div>''' for t,a,b,l,st,o,u,n in R)
SEC='''<section class="content-section" id="other-programs" style="background:white; scroll-margin-top:80px;">
    <div class="section-container">
    <h2 class="section-title">What Other Programs Taught Us</h2>
    <p class="content-text">We are not the first to follow an idea without knowing whether it is right. Some of the best-known programs in science failed, and several left more behind than they set out to find. Here is what happened to seven of them, what each teaches about method, and how our own record compares.</p>
    <div style="display:flex; flex-wrap:wrap; gap:1.25rem; margin:2rem 0;">'''+cards+'''
    </div>
    <h3 style="font-size:1.25rem; color:#1a1a2e; margin:0 0 .75rem;">If this one fails</h3>
    <p class="content-text">Then that is a finding, and we will publish it as one. But a failure is only worth something if the test was sharp. &ldquo;We looked and saw nothing&rdquo; teaches little. &ldquo;We looked, an effect of this size would have shown, and it did not&rdquo; closes a road and helps the next person to choose a better one. It would not prove any rival idea right. That is why the numbers, the dates and the documents matter as much as the idea.</p>
    </div>
    </section>

    '''
p='framework.html'; s=open(p,encoding='utf-8').read(); m='<section class="content-section" id="methodology"'; assert s.count(m)==1 and 'other-programs' not in s
open(p,'w',encoding='utf-8').write(s.replace(m,SEC+m))
