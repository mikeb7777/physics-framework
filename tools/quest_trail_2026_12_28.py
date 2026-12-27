"""quest.html: the public view of the Quest. A trail from the first papers to the next answers.
Past in daylight, today at the horizon, the future at night under the mission constellations.
Edit PAST / NEXT and run again. The shell (header, footer, styles) comes from quest-map.html."""
import re
PAST=[ # date, kind, title, text, link, link text
('July 2025','step','An idea goes public','The first papers on the COSMIC Framework are posted. One of them claims that numbers such as &pi; leave marks in the oldest light in the universe.','research-publications.html','The papers'),
('October 2025','step','The book sets out','This is the date of the oldest edition of <em>A Quest for The Big TOE</em> that we can still prove. Anything we say we knew earlier does not count.','download.html','Every edition'),
('15 April 2026','outside','The first judge finishes its work','In Arizona, the DESI survey completes five years of mapping galaxies. The data that will decide one of our predictions now exists. The answer has not been released.','mission-log.html','Mission log'),
('May 2026','step','We point at the sky','We publish a direction, near Orion, in which the universe should look slightly different. If it does not, we are wrong.','testing-schedule.html#COSMIC-007','The prediction'),
('30 June 2026','outside','The second judge opens its eye','In Chile, the Vera C. Rubin Observatory begins a ten-year survey of the sky. It will check that direction.','mission-log.html','Mission log'),
('12 September 2026','step','Two predictions locked','Both are deposited in a public archive with a date that no one can change, before the answers are known.','testing-schedule.html','See both'),
('September 2026','fix','We check ourselves, and find problems','Four results we had been proud of were written down only after the news. We stop counting them. We correct a sound experiment before it is run, and retire another that made no sense.','validation.html','What we changed'),
('27 December 2026','fail','A claim fails','We test the numbers in the oldest light against a better satellite. They are not there. The claim is withdrawn, and the book is being revised.','validation.html#failed-prediction','See the result'),
]
NEXT=[ # date, logo, title, id, question, what would show we are wrong, status
('Early 2027','cerulean-phoenix','Cerulean Phoenix','COSMIC-008','Is there a pattern in the way the oldest light is polarized?','No pattern is found.','Simons Observatory, Chile. On record since May 2026. We have not yet published the exact scale or registered it, and until we do it cannot count as a test.'),
('2027','midnight-eridanus','Midnight Eridanus','COSMIC-005','Is dark energy, the push behind the expanding universe, changing over time?','It turns out to be constant after all.','DESI, Arizona. Registered in September 2026.'),
('Mid-2028','midnight-orion','Midnight Orion','COSMIC-007','Does the universe have a preferred direction?','It looks the same in every direction.','Rubin Observatory, Chile. Registered in September 2026.'),
]
ALSO=[('citrine-monoceros','Citrine Monoceros','After ethics approval','Can information be encoded so that people remember more?'),('magenta-sextans','Magenta Sextans','February','Does matter melting into quarks lose information in the way we expect?'),('magenta-aquila','Magenta Aquila','April','How is information shared inside a proton?'),('citrine-telescopium','Citrine Telescopium','After ethics approval','Does the body give off heat when it clears information?'),('aqua-delphinus','Aqua Delphinus','April','Where do minds and machines differ, task by task?'),('crimson-centaurus','Crimson Centaurus','May','Do certain rare decays release extra heat?'),('crimson-draco','Crimson Draco','June','Can three of nature&rsquo;s numbers be derived rather than measured?'),('emerald-lupus','Emerald Lupus','No date yet','What shape does sound take in weightlessness?')]
QA=[('What are you trying to find out?','Whether information is the most basic thing there is, with space, time, matter and energy built from it. It is an idea, not a known fact. The Quest is what happens to it when it is tested.'),
('How will you know if you are right?','Not from any single result. We would need several predictions, written down in advance, to come true in different fields. So far that number is <strong>zero</strong>, because the first of them has not been decided yet.'),
('What happens if you are wrong?','We say so here, withdraw the claim, and explain what it taught us. That has happened once already. If it keeps happening, and the idea survives only by being adjusted afterward, it should be set aside.'),
('Who checks?','Other people&rsquo;s telescopes and laboratories. They publish what they find, whether it suits us or not. Our own calculations still need to be repeated by someone outside, and we do not know of anyone who has done that yet.'),
('Why is it so hard for a new idea to be heard?','Partly for good reasons and partly not. We drew the whole road, with its costs and closed doors, in the <a href="quest-map.html">Route of a Result</a>.'),
('Can I come along?','Yes. <a href="subscribe.html">Get a note when a result arrives</a>, read the <a href="quest-follow.html">episodes</a>, or tell us <a href="about-page.html#contact">where we are wrong</a>. If you can repeat a calculation, we would value that most.')]
K={'step':'Our step','outside':'From outside','fix':'Correction','fail':'Failed'}
def past(i,x):
    d,k,t,p,u,l=x
    return f'<li class="stop {k}"><span class="pin" aria-hidden="true"></span><div class="c"><p class="when">{d} <span class="kind">{K[k]}</span></p><h3>{t}</h3><p>{p}</p><a href="{u}">{l}</a></div></li>'
def nxt(x):
    d,g,t,i,q,w,s=x
    return f'<li class="stop next"><span class="pin" aria-hidden="true"></span><div class="c"><img src="mission-logos/{g}.svg" width="190" height="190" alt="" loading="lazy"><div><p class="when">{d}</p><h3>{q}</h3><p><strong>We are wrong if:</strong> {w}</p><p class="by">{s}</p><a href="testing-schedule.html#{i}">Mission {t}</a></div></div></li>'
N=[nxt(x) for x in NEXT]
also='<li class="stop also"><span class="pin" aria-hidden="true"></span><div class="c"><p class="when">Also in preparation</p><h3>Eight smaller missions</h3><p>These are earlier in their work. Some of them we run ourselves, so they carry less weight than a test made by strangers.</p><ul class="mini">'+''.join(f'<li><img src="mission-logos/{g}.svg" width="84" height="84" alt="" loading="lazy"><div><strong>{t}</strong> <span>{d}</span><br>{q}</div></li>' for g,t,d,q in ALSO)+'</ul></div></li>'
MAIN=f'''
    <section class="qt" id="trail">
      <svg class="qt-contour" aria-hidden="true"></svg><canvas class="qt-stars" aria-hidden="true"></canvas><svg class="qt-ridge" viewBox="0 0 1440 260" preserveAspectRatio="none" aria-hidden="true"><path d="M0 170 L120 120 L230 160 L360 70 L470 140 L610 40 L760 150 L880 95 L1010 165 L1150 60 L1290 140 L1440 90 V260 H0Z" fill="#3a2140" opacity=".55"/><path d="M0 215 L150 170 L300 210 L450 130 L590 200 L740 120 L900 205 L1060 150 L1210 210 L1340 165 L1440 200 V260 H0Z" fill="#1a1533"/></svg><svg class="qt-feet" aria-hidden="true"></svg>
      <div class="qt-in">
        <header class="qt-head"><h1><img src="quest-logo-color.svg" width="697" height="166" alt="The Quest"></h1>
        <p class="qt-lead">One idea sets out to be tested. Follow it from the first step to the next answer, wrong turns included.</p>
        <p class="qt-jump"><a class="qb" href="#today">Go to today</a> <a class="qb alt" href="#ahead">See what is coming</a></p></header>
        <h2 class="qt-h" id="behind">Where we have been</h2>
        <ol class="stops">{''.join(past(i,x) for i,x in enumerate(PAST))}</ol>
        <div class="today" id="today"><span class="pin" aria-hidden="true"></span><p class="when">Today</p><h2>You are here</h2><p>Version 7A of the book is being written. The first answers are still ahead. We do not know what they will be.</p><p class="qt-date">Trail last updated 28 December 2026</p></div>
        <h2 class="qt-h" id="ahead">What is coming</h2>
        <p class="qt-sub">Each test is a mission, named for a constellation. The dates belong to the observatories, and they move when the observatories move them.</p>
        <ol class="stops">{N[0]}{N[1]}{also}{N[2]}</ol>
        <div class="fork" id="fork"><h2>Then the trail divides</h2><div class="ways2"><div><h3>If the predictions hold</h3><p>The idea has earned a harder set of tests, and other people&rsquo;s attention. It is still not proven.</p></div><div><h3>If they fail</h3><p>We mark the end of the trail here, in the same size letters, with everything we learned on the way.</p></div></div></div>
      </div>
    </section>
    <section class="qa"><div class="qa-in"><h2>Questions people ask</h2>{''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(QA))}
      <h2 class="more-h">Go further</h2><ul class="more"><li><a href="quest-map.html"><strong>The Route of a Result</strong> How any physics idea becomes accepted, step by step, with the costs and the closed doors.</a></li><li><a href="quest-guide.html"><strong>The Guide</strong> For people carrying an idea of their own.</a></li><li><a href="mission-log.html"><strong>The Mission Log</strong> Every change, dated, with the reason.</a></li><li><a href="quest-follow.html"><strong>Episodes</strong> The story told every two months.</a></li></ul></div></section>
'''
CSS='''<style>
.qt{position:relative;overflow:hidden;isolation:isolate;color:#2b2118;background:#f4ecdc}
.qt>svg,.qt>canvas{position:absolute;left:0;top:0;width:100%;pointer-events:none}.qt-contour,.qt-feet,.qt-stars{height:100%}.qt-contour,.qt-stars{z-index:-2}.qt-ridge{height:clamp(130px,18vw,260px);z-index:-1}.qt-feet{z-index:-1}
.qt-in{max-width:1080px;margin:0 auto;padding:3.5rem 1.35rem 4rem}
.qt-head{max-width:620px;margin-bottom:4.5rem}.qt-head h1{margin:0}.qt-head img{width:min(100%,430px);height:auto;display:block}.qt-lead{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(1.35rem,3.4vw,1.9rem);line-height:1.35;margin:1.3rem 0 1.6rem;text-wrap:pretty}
.qb{display:inline-flex;align-items:center;min-height:48px;padding:0 1.2rem;border-radius:6px;background:#8B0000;color:#fff!important;text-decoration:none!important;font-weight:600;margin:0 .5rem .6rem 0}.qb.alt{background:#1a1a2e}
.qt-h{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(1.7rem,4.4vw,2.5rem);margin:0 0 2.2rem;color:inherit}
.stops{list-style:none;margin:0;padding:0}.stop{position:relative;display:grid;grid-template-columns:1fr 1fr;margin:0 0 5.2rem}.stop .c{grid-column:1;padding-right:5rem}.stop:nth-child(even) .c{grid-column:2;padding:0 0 0 5rem}
.stop h3{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(1.3rem,2.6vw,1.65rem);line-height:1.22;margin:.15rem 0 .45rem;color:inherit;text-wrap:balance}.stop p{margin:0 0 .6rem;line-height:1.62;color:inherit}.stop a{color:#7a0000;font-weight:600;display:inline-block;padding:.35rem 0}
.when{font-weight:600;color:#7a0000!important}.kind{display:inline-block;font-size:.84rem;font-weight:600;border:1.5px solid currentColor;border-radius:4px;padding:.02rem .45rem;margin-left:.45rem;color:#4f463a}.outside .kind{color:#004a8a}.fix .kind{color:#6b4500}.fail .kind{background:#8B0000;color:#fff;border-color:#8B0000}
.pin{position:absolute;left:50%;top:.35rem;width:26px;height:26px;margin-left:-13px;border-radius:50%;background:#f4ecdc;border:4px solid #7a0000}.stop:nth-child(odd) .pin{margin-left:-45px}.stop:nth-child(even) .pin{margin-left:19px}.outside .pin{border-color:#005ba5}.fix .pin{border-color:#8a5c00}.fail .pin{background:#8B0000}
.today{position:relative;text-align:center;color:#fff;max-width:560px;margin:3rem auto 0;padding:4.6rem 0 clamp(11rem,22vw,17rem)}.today .when{color:#fff!important;margin:0}.today h2{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(2.3rem,7vw,3.8rem);margin:.1rem 0 .7rem;color:#fff}.today p{font-size:1.1rem;line-height:1.6;margin:0 0 .7rem}.today .pin{top:0;width:46px;height:46px;margin-left:-23px;background:#f1e303;border:6px solid #fff}.qt-date{font-size:.92rem!important;opacity:.9}
@media(prefers-reduced-motion:no-preference){.today .pin{animation:qp 2.6s ease-out infinite}@keyframes qp{0%{box-shadow:0 0 0 0 rgba(241,227,3,.65)}100%{box-shadow:0 0 0 34px rgba(241,227,3,0)}}}
#ahead,#ahead~*{color:#eceefb}.qt-sub{max-width:60ch;margin:-1.4rem 0 3.2rem;line-height:1.6}#ahead~.stops .when{color:#f1e303!important}#ahead~.stops a{color:#ffd84d}#ahead~.stops .pin{background:#10132e;border:3px dashed #f1e303}
.next .c{display:grid;grid-template-columns:auto 1fr;gap:1.3rem;align-items:start}.next .c img{width:clamp(110px,13vw,170px);height:auto;filter:drop-shadow(0 0 22px rgba(255,216,120,.28))}.by{font-size:.95rem;color:#c3c8e8!important}
.stop.also{display:block}.stop.also .c{padding:0;background:#171b3d;border-radius:10px;padding:1.6rem 1.5rem}.stop.also .pin{top:-13px;margin-left:-13px}.mini{list-style:none;margin:1.1rem 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:1.1rem 1.6rem}.mini li{display:flex;gap:.9rem;align-items:center;line-height:1.45;font-size:.97rem}.mini img{width:64px;height:auto;flex:none}.mini span{color:#f1e303}
.fork h2{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(1.7rem,4.4vw,2.5rem);color:#fff;text-align:center;margin:0 0 1.4rem}.ways2{display:grid;gap:0 3rem;grid-template-columns:1fr 1fr}.ways2>div{border-top:3px dashed #f1e303;padding-top:1rem}.ways2 h3{font-family:"Source Serif 4",Georgia,serif;font-size:1.45rem;color:#fff;margin:0 0 .4rem}.ways2 p{line-height:1.6;margin:0;color:#eceefb}
.qa{background:#fff;color:#2c3e50}.qa-in{max-width:800px;margin:0 auto;padding:4rem 1.35rem}.qa h2{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(1.7rem,4.4vw,2.4rem);color:#1a1a2e;margin:0 0 1rem}.qa details{border-top:1px solid #d5dbe3}.qa details:last-of-type{border-bottom:1px solid #d5dbe3}.qa summary{cursor:pointer;font-weight:600;font-size:1.15rem;color:#1a1a2e;padding:1rem 0;min-height:48px}.qa details p{margin:0 0 1.3rem;line-height:1.7;max-width:66ch}.qa a{color:#005ba5}.more-h{margin-top:3.2rem!important}.more{list-style:none;padding:0;margin:0}.more a{display:block;padding:1rem 0;border-top:1px solid #d5dbe3;color:#2c3e50;text-decoration:none;line-height:1.55}.more strong{display:block;color:#8B0000;font-size:1.12rem}.more a:hover strong{text-decoration:underline}
@media(max-width:760px){.stop,.stop.next{display:block;margin-bottom:3.6rem;padding-left:3.5rem}.stop .c,.stop:nth-child(even) .c{padding:0}.stop .pin,.stop:nth-child(odd) .pin,.stop:nth-child(even) .pin{left:6px;margin-left:0}.next .c{display:block}.next .c img{margin-bottom:.7rem;width:140px}.stop.also{padding-left:0}.stop.also .c{position:relative}.stop.also .pin{left:6px}.ways2{grid-template-columns:1fr;gap:2rem}}
</style>'''
JS='''<script>
(()=>{const T=document.getElementById('trail'),F=T.querySelector('.qt-feet'),C=T.querySelector('.qt-contour'),S=T.querySelector('.qt-stars'),R=T.querySelector('.qt-ridge'),D=document.getElementById('today'),still=matchMedia('(prefers-reduced-motion:reduce)').matches,NS='http://www.w3.org/2000/svg';let feet=[],lastW=0;
const el=(n,a,p)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);p&&p.appendChild(e);return e};
function build(){const b=T.getBoundingClientRect(),W=b.width,H=b.height,ph=W<=760,td=D.getBoundingClientRect(),ty=td.top-b.top,tb=td.bottom-b.top,pc=y=>(100*y/H).toFixed(2)+'%';lastW=W;
T.style.background=`linear-gradient(180deg,#f4ecdc 0,#f1e2c6 ${pc(ty*.72)},#e8b98a ${pc(ty-150)},#b5543f ${pc(ty+60)},#5a2a52 ${pc((ty+tb)/2+30)},#1a1533 ${pc(tb-20)},#0b0e26 ${pc(tb+500)},#0b0e26 100%)`;
R.style.top=(tb-R.getBoundingClientRect().height)+'px';
const boxes=[...T.querySelectorAll('.qt-in h2,.qt-in h3,.qt-in p,.qt-in .c a,.qt-in .c img,.stop.also .c')].map(e=>{const g=document.createRange();g.selectNodeContents(e);const r=e.matches('img,.c')?e.getBoundingClientRect():g.getBoundingClientRect();return[r.left-b.left-9,r.right-b.left+9,r.top-b.top-9,r.bottom-b.top+9]});
F.innerHTML='';F.setAttribute('viewBox',`0 0 ${W} ${H}`);
const P=[...T.querySelectorAll('.pin')].map(p=>{const r=p.getBoundingClientRect();return[r.left-b.left+r.width/2,r.top-b.top+r.height/2,p]});const fk=document.getElementById('fork').getBoundingClientRect();P.push([W/2,fk.top-b.top-26,null]);
let d=`M${P[0][0]} ${P[0][1]}`;for(let i=1;i<P.length;i++){const[a,c]=P[i-1],[x,y]=P[i],h=y-c,s=ph?-1:(i%2?1:-1),w=ph?9:Math.min(70,W*.05);d+=` C${a+s*w} ${c+h*.33},${x+s*w} ${y-h*.33},${x} ${y}`}
const path=el('path',{d,fill:'none'},F),L=path.getTotalLength(),step=ph?46:52;feet=[];
for(let s=step*.7,i=0;s<L-10;s+=step,i++){const p=path.getPointAtLength(s),q=path.getPointAtLength(Math.min(L,s+2));if(boxes.some(o=>p.x>o[0]&&p.x<o[1]&&p.y>o[2]&&p.y<o[3]))continue;if(P.some(o=>Math.hypot(o[0]-p.x,o[1]-p.y)<(o[2]&&o[2].parentNode==D?52:26)))continue;const a=Math.atan2(q.y-p.y,q.x-p.x)*180/Math.PI,sd=i%2?1:-1,fut=p.y>ty+10,z=ph?.13:.155;
const g=el('g',{transform:`translate(${p.x} ${p.y}) rotate(${a+90}) translate(${sd*(ph?7:9)} 0) scale(${sd*z} ${z}) translate(-55 -82)`,fill:fut?'none':'#5d3b1e',stroke:fut?'#f1e303':'none','stroke-width':fut?7:0,opacity:0,style:'transition:opacity .5s'},F);
el('path',{d:'M20 62 C19 46 38 39 57 41 C77 43 91 53 89 71 C87 90 83 104 81 118 C79 134 66 143 54 141 C41 139 36 127 40 115 C44 103 50 95 46 85 C42 77 21 78 20 62 Z'},g);[[30,30,11.5,13.5,-10],[51,27,7.2,8.6,-2],[65,30,6.2,7.2,8],[77,37,5.3,6.2,18],[87,47,4.6,5.4,28]].forEach(t=>el('ellipse',{cx:t[0],cy:t[1],rx:t[2],ry:t[3],transform:`rotate(${t[4]} ${t[0]} ${t[1]})`},g));feet.push([p.y,g,fut?.62:.72])}
C.innerHTML='';C.setAttribute('viewBox',`0 0 ${W} ${H}`);const hills=[[W*.86,260,9],[W*.08,ty*.42,8],[W*.95,ty*.66,10]];hills.forEach(([x,y,n],h)=>{for(let k=1;k<=n;k++){let q='';for(let j=0;j<=48;j++){const t=j/48*2*Math.PI,r=k*(ph?21:36)*(1+.17*Math.sin(2*t+h)+.1*Math.sin(3*t+h*2+k*.12)+.05*Math.sin(5*t));q+=(j?'L':'M')+(x+r*1.25*Math.cos(t)).toFixed(1)+' '+(y+r*Math.sin(t)).toFixed(1)}el('path',{d:q+'Z',fill:'none',stroke:'#b08a55','stroke-width':k%4?1:2,opacity:.33},C)}});
const dp=Math.min(devicePixelRatio||1,1.5),h=Math.min(H-tb+R.getBoundingClientRect().height*1.4,9000);S.style.top=(H-h)+'px';S.style.height=h+'px';S.width=W*dp;S.height=h*dp;const x=S.getContext('2d');let v=7;const rn=()=>(v=(v*16807)%2147483647)/2147483647;for(let i=0;i<W*h/3800;i++){const yy=rn()*h,m=Math.min(1,yy/500);x.globalAlpha=(.2+.7*rn())*m;x.fillStyle=['#fff','#fff','#ffe9b8','#cfe0ff'][i%4];x.beginPath();x.arc(rn()*W*dp,yy*dp,(rn()<.93?.45+rn()*.7:1.7)*dp,0,7);x.fill()}
show()}
function show(){const y=innerHeight*.86-T.getBoundingClientRect().top;feet.forEach(f=>{if(still||f[0]<y)f[1].style.opacity=f[2]})}
addEventListener('scroll',show,{passive:true});let to;const re=()=>{clearTimeout(to);to=setTimeout(build,140)};addEventListener('resize',()=>{if(T.clientWidth!=lastW)re()});new ResizeObserver(re).observe(T.querySelector('.qt-in'));build();document.fonts&&document.fonts.ready.then(re);addEventListener('load',re)})();
</script>'''
s=open('quest-map.html',encoding='utf-8').read()
a=s.index('<main id="main-content"'); a=s.index('>',a)+1; b=s.index('</main>')
out=s[:a]+MAIN+s[b:]
out=out.replace('</head>',CSS+'\n</head>',1)
out=re.sub(r'<title>.*?</title>','<title>The Quest | Follow an idea as it is tested</title>',out,count=1,flags=re.S)
D='Follow one physics idea from its first step to its next answer, wrong turns included. Where we have been, where we are, and what is coming.'
out=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+D,out,count=1); out=re.sub(r'(property="og:description" content=")[^"]*',lambda m:m[1]+D,out,count=1); out=re.sub(r'(name="twitter:description" content=")[^"]*',lambda m:m[1]+D,out,count=1)
out=re.sub(r'((?:property="og:title"|name="twitter:title") content=")[^"]*',lambda m:m[1]+'The Quest',out)
out=re.sub(r'((?:rel="canonical" href|property="og:url" content)="[^"]*/)quest-map\.html',r'\1quest.html',out)
# drop the map page's own scripts that drive the flowchart (they look for elements this page does not have)
tail=out[out.index('</main>'):]; print([len(x) for x in re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',tail,flags=re.S)])
tail=re.sub(r'<script(?![^>]*src)(?![^>]*json)[^>]*>(?:(?!</script>).)*?(?:flow|dlgTitle|lane-pick)(?:(?!</script>).)*</script>','',tail,flags=re.S)
out=out[:out.index('</main>')]+tail.replace('</body>',JS+'\n</body>',1)
open('quest.html','w',encoding='utf-8').write(out)
