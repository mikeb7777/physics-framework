"""One-off, 28 Dec 2026: new home page, one page per blog post, Quest links, On this page button."""
import re,glob,json,html
R=lambda f:open(f,encoding='utf-8').read()
def W(f,s): open(f,'w',encoding='utf-8').write(s)
P=re.sub
# ---------- home
src=R('/home/claude/preview/src2.html'); s=R('index.html')
css=src[src.index(':root{'):src.index('</style>')]
main=src[src.index('<header class="hero"'):src.index('<div class="g" id="g">')]
js=src[src.index('<script>'):src.index('</script></body>')+9]
js=js[:js.index("const g=$('g')")]+'})();\n</script>'
main=main.replace('<header class="hero" id="top">','<section class="hero" id="main-content" tabindex="-1">').replace('</div></div></header>\n<main>','</div></div></section>').replace('</main>','')
main=main.replace('href="#ways"><div><h3>I have five','href="about-page.html?start=1"><div><h3>I have five').replace('href="#ways"><div><h3>I want to check','href="validation.html"><div><h3>I want to check').replace('href="#ways"><div><h3>I want the whole','href="book.html"><div><h3>I want the whole')
main=main.replace('</span></div></div></div></section>','</span></div></div><p class="more"><a href="validation.html">How we count results</a> <a href="testing-schedule.html">Every prediction, with its date</a></p></div></section>',1)
main=main.replace('</li></ol></div></section>','</li></ol><p class="more"><a href="quest.html">Follow the whole trail, from the first step to what comes next</a></p></div></section>',1)
main=main.replace('They have no stake in the answer.','They have no stake in whether we are right.')
main=main.replace('No sign of them at any of five scales. The claim is withdrawn.</p>','No sign of them at any of five scales. The claim is withdrawn. <a href="validation.html#failed-prediction">See the result</a></p>')
main=main.replace('class="b o" href="#ways">Start here','class="b o" href="about-page.html?start=1">Start here').replace('section class="s end"','section class="s"')
# scope the styles
css=css[css.index('.hero{'):]
css=css.replace('.end{padding-bottom:6rem}','')
css=P(r'\.g\{position:fixed.*?(?=@media\(prefers)','',css,flags=re.S)
css=css.replace('section.s{','.s{').replace(':focus-visible{','a:focus-visible,button:focus-visible,input:focus-visible{')
def scope(c):
    out='';i=0
    while i<len(c):
        j=c.find('{',i)
        if j<0: break
        sel=c[i:j].strip()
        if sel.startswith('@'):
            d=1;k=j+1
            while d: d+= (c[k]=='{')-(c[k]=='}'); k+=1
            out+=sel+'{'+(scope(c[j+1:k-1]) if 'keyframes' not in sel else c[j+1:k-1])+'}\n'; i=k; continue
        k=c.index('}',j); out+=','.join('.hm '+x.strip() for x in sel.split(','))+c[j:k+1]+'\n'; i=k+1
    return out
css=scope(css).replace('"Plex"','"IBM Plex Sans",system-ui').replace('"Serif4"','"Source Serif 4"')
base='''.hm{--navy:#14162b;--ink:#1a1a2e;--red:#8B0000;--yel:#f1e303;--mist:#eef1f5;--txt:#2c3e50;font-size:1.06rem;line-height:1.65;color:var(--txt);background:#fff}
.hm *{box-sizing:border-box}.hm h1,.hm h2,.hm h3{font-family:"Source Serif 4",Georgia,serif;color:var(--ink);line-height:1.15;text-wrap:balance;margin:0}.hm .w{max-width:1120px;margin:0 auto;padding:0 1.35rem}
.hm .more{margin:1.6rem 0 0}.hm .more a,.hm .line a{color:#005ba5;font-weight:600}.hm .more a{display:inline-block;padding:.5rem 1.4rem .5rem 0}
.site-logo{display:flex;align-items:center;gap:.7rem}.site-logo .turn{width:46px!important;height:46px!important;max-width:none;animation:logoTurn 40s linear infinite}@keyframes logoTurn{to{transform:rotate(360deg)}}@media(prefers-reduced-motion:reduce){.site-logo .turn{animation:none}}
'''
a=s.index('<!-- Hero Section -->'); b=s.index('<!-- Research Focus Tiles -->')
s=s[:a]+'<!-- Home, 28 Dec 2026 -->\n<div class="hm">\n'+main+'</div>\n    '+s[b:]
a=s.index('<!-- Validation Banner -->'); b=s.index('<section class="content-section" id="research-opportunity">'); s=s[:a]+s[b:]
a=s.index('<!-- Stats Section -->'); b=s.index('<!-- Three ways in -->'); s=s[:a]+s[b:]
s=s.replace('</head>','<style id="home-2026-12">\n'+base+css+'</style>\n</head>',1)
s=s.replace('<img src="ic2-logo.png" alt="Ic² Research Institute Logo">','<img src="spinner-centered.png?v=1" class="turn" alt="" width="46" height="46"><img src="ic2-logo.png" alt="Ic² Research Institute Logo">',1)
s=s.replace('</body>',js+'\n</body>',1)
# the tiles repeat "results that fit": they come after the ways in, under a plain heading
s=s.replace('<div class="tiles-container" data-aos="fade-up">','<div class="tiles-container"><h2 class="tiles-h">Published results that fit</h2><p class="tiles-p">None was predicted on the record in advance, so none counts as a test.</p>',1)
s=s.replace('.site-logo{display:flex','.tiles-h{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(1.7rem,4.4vw,2.5rem);color:#1a1a2e;text-align:center;margin:0 0 .4rem}.tiles-p{text-align:center;color:#2c3e50;margin:0 auto 1.8rem;max-width:60ch;padding:0 1rem}\n.site-logo{display:flex',1)
W('index.html',s)
# ---------- blog
s=R('blog.html'); arts=re.findall(r'<article id="([^"]+)".*?</article>',s,flags=re.S)
full={i:re.search(r'<article id="'+i+r'".*?</article>',s,flags=re.S).group(0) for i in arts}
idx=re.findall(r'<div class="index-item">.*?</div>\s*<h3>.*?</h3>.*?</div>',s,flags=re.S)
info={}
for it in idx:
    i=re.search(r'href="#([^"]+)"',it)[1]
    info[i]=dict(t=re.search(r'<h3><a[^>]*>(.*?)</a>',it,flags=re.S)[1],c=re.search(r'index-category">(.*?)<',it)[1],d=re.search(r'index-date">(.*?)<',it)[1],p=re.search(r'</h3>\s*<p>(.*?)</p>',it,flags=re.S)[1])
order=[i for i in arts if i in info]; print('posts',len(arts),'indexed',len(info),set(arts)^set(info))
A=s.index('<!-- Page Header -->'); M=s.index('<main class="blog-container">'); E=s.index('</main>')
PCSS='''<style id="post-page">.post-page .blog-post{max-width:none}.post-page .toggle-button{display:none!important}.post-page .post-toggle{cursor:default;display:block}.post-page .post-toggle h1{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(1.9rem,5vw,2.9rem);line-height:1.15;color:#1a1a2e;margin:0 0 .6rem;text-wrap:balance}.post-page .post-content{max-height:none!important;opacity:1!important;overflow:visible!important}.post-page .crumb{margin:0 0 1rem}.post-page .crumb a,.post-nav a{color:#005ba5;font-weight:600}.post-nav{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin:2.5rem 0 1rem;padding-top:1.5rem;border-top:3px solid #1a1a2e}.post-nav span{display:block;color:#4a5868;font-size:.95rem}</style>'''
MON={m:n+1 for n,m in enumerate('January February March April May June July August September October November December'.split())}
def iso(d):
    if 'first published October 10' in d: return '2026-10-10'
    m=re.match(r'(\w+) (\d+), (\d{4})',d)
    if m: return f'{m[3]}-{MON[m[1]]:02d}-{int(m[2]):02d}'
    m=re.match(r'(\w+) (\d{4})',d); return f'{m[2]}-{MON[m[1]]:02d}' if m else None
plain=lambda x:html.unescape(P(r'\s+',' ',P('<[^>]+>','',x))).strip()
name=lambda i:f'blog-{i}.html'
def relink(x,me):
    return P(r'href="(?:blog\.html)?#('+'|'.join(map(re.escape,arts))+r')"',lambda m:f'href="{name(m[1])}"' if m[1]!=me else 'href="#main-content"',x)
for n,i in enumerate(order):
    f=info[i]; t=plain(f['t']); d=plain(f['p']); url='https://eequalsicsquared.com/'+name(i)
    art=relink(full[i],i); art=P(r' data-aos="[^"]*"','',art); art=art.replace('post-content collapsed','post-content expanded',1)
    art=P(r'<h2>(.*?)</h2>',r'<h1>\1</h1>',art,count=1,flags=re.S); art=P(r'<button[^>]*toggle-button.*?</button>','',art,flags=re.S)
    nav=''.join(f'<div><span>{l}</span><a href="{name(o)}">{info[o]["t"]}</a></div>' for l,o in ((('Newer',order[n-1]),) if n else ())+((('Older',order[n+1]),) if n+1<len(order) else ()))
    body=f'<main class="blog-container post-page" id="main-content" tabindex="-1">\n<p class="crumb"><a href="blog.html">All articles</a></p>\n{art}\n<nav class="post-nav" aria-label="More articles">{nav}<div><span>Everything</span><a href="blog.html">All articles</a></div></nav>\n'
    h=s[:A]
    e=lambda x:html.escape(x,quote=True)
    h=P(r'<title>.*?</title>',lambda m:f'<title>{e(t)} | Ic² Research Institute</title>',h,count=1,flags=re.S)
    for k in ('name="description"','property="og:description"','name="twitter:description"'): h=P(r'(<meta '+k+r' content=")[^"]*',lambda m:m[1]+e(d),h)
    for k in ('property="og:title"','name="twitter:title"'): h=P(r'(<meta '+k+r' content=")[^"]*',lambda m:m[1]+e(t),h)
    h=P(r'(property="og:type" content=")[^"]*',r'\1article',h)
    h=P(r'((?:rel="canonical" href|property="og:url" content)=")[^"]*',lambda m:m[1]+url,h)
    ld={"@context":"https://schema.org","@type":"BlogPosting","headline":t,"description":d,"url":url,"author":{"@type":"Person","name":plain(re.search(r'post-author">(.*?)<',full[i])[1]).replace('By ','')},"publisher":{"@id":"https://eequalsicsquared.com/#organization"}}
    if iso(f['d']): ld['datePublished']=iso(f['d'])
    k=h.index('</head>'); L=[m for m in re.finditer(r'<script type="application/ld\+json">.*?</script>',h,flags=re.S)]
    for m in reversed(L): h=h[:m.start()]+h[m.end():]
    h=h.replace('</head>','<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'+PCSS+'\n</head>',1)
    W(name(i),h+body+s[E:])
# the index keeps the list; old #links go to the new pages
first=s.index('<article id="'); c=s.rfind('<!--',0,first); lastend=s.rindex('</article>')+10
s2=s[:c]+s[lastend:]
s2=relink(s2,None)
s2=s2.replace('</head>','<script>(function(){var h=location.hash.slice(1),p='+json.dumps(order)+';if(p.indexOf(h)>-1)location.replace("blog-"+h+".html")})()</script>\n</head>',1)
W('blog.html',s2)
# ---------- links across the site
new=set(map(name,order))
for f in sorted(glob.glob('*.html')):
    x=o=R(f)
    x=P(r'blog\.html#('+'|'.join(map(re.escape,arts))+r')(?=")',lambda m:name(m[1]),x)
    x=x.replace('<li><a href="quest-map.html">Map</a></li>','<li><a href="quest.html">Trail</a></li>\n            <li><a href="quest-map.html">Route</a></li>')
    if f in('quest-map.html','quest.html'):
        cur=f
        x=x.replace('<li><a href="quest-map.html" aria-current="page">Map</a></li>','<li><a href="quest.html"%s>Trail</a></li>\n            <li><a href="quest-map.html"%s>Route</a></li>'%((' aria-current="page"','') if f=='quest.html' else ('',' aria-current="page"')))
        if f=='quest-map.html': x=x.replace('<li><a href="quest-map.html?start=1" aria-current="page">3. The Quest Map','<li><a href="quest.html?start=1" aria-current="page">3. The Quest')
    x=P(r'<a href="quest-map\.html(\?start=1)?"([^>]*)>(Quest|The Quest|3\. The Quest Map|<img src="quest-logo-color\.svg" alt="The Quest">)</a>',lambda m:f'<a href="quest.html{m[1] or ""}"{m[2]}>{m[3].replace("3. The Quest Map","3. The Quest")}</a>',x)
    x=x.replace('<li><a href="quest-map.html">Quest Map</a></li>','<li><a href="quest.html">The Quest Trail</a></li><li><a href="quest-map.html">Route of a Result</a></li>')
    x=P(r'<a href="quest-map\.html(\?start=1)?"([^>]*)>See the Quest Map</a>',lambda m:f'<a href="quest.html{m[1] or ""}"{m[2]}>Follow the trail</a>',x)
    x=P(r'<a href="quest-map\.html"([^>]*)>Follow the tests on the Quest Map</a>',r'<a href="quest.html"\1>Follow the tests on the Quest trail</a>',x)
    if 'site-footer' in x or 'pub-links' in x or 'site-header' in x:
        if 'on-this-page.js' not in x and '</body>' in x and f not in('404.html','quest-email-template.html'): x=x.replace('</body>','<script src="on-this-page.js" defer></script>\n</body>',1)
    if x!=o: W(f,x)
si=json.load(open('search-index.json',encoding='utf-8')); si=[e for e in si if '#' not in e['u'] or e['u'].split('#')[1] not in arts]
json.dump(si,open('search-index.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
