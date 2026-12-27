"""28 Dec 2026: phone fixes found in the design review, neutral icons on the home tiles, soft page changes."""
import re
p='index.html'; s=open(p,encoding='utf-8').read()
def one(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
one('style="background: #1a1a2e; --card-stroke: #7a5000;" data-number="4"','style="background: #1a1a2e; --card-stroke: #f58b2b;" data-number="4"')
# The old tile icons were status symbols: a warning triangle on Quantum Computing read as a failure.
def svg(body,c): return '"data:image/svg+xml,'+("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%s' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'>%s</svg>"%(c,body)).replace('#','%23').replace('<','%3C').replace('>','%3E')+'"'
I={'Consistent<br>Results':("<path d='M5 4h14v16H5z'/><path d='M8 9h8M8 13h8M8 17h5'/>",'#8a7f00'),
'Dark Energy<br>Evolution':("<circle cx='12' cy='12' r='2'/><path d='M12 7V2M12 22v-5M7 12H2M22 12h-5M10 4l2-2 2 2M10 20l2 2 2-2M4 10l-2 2 2 2M20 10l2 2-2 2'/>",'#005ba5'),
'Quantum<br>Computing':("<rect x='7' y='7' width='10' height='10' rx='1.5'/><circle cx='12' cy='12' r='1.6'/><path d='M10 7V3M14 7V3M10 21v-4M14 21v-4M7 10H3M7 14H3M21 10h-4M21 14h-4'/>",'#c62828'),
'Early Galaxy<br>Formation':("<circle cx='12' cy='12' r='1.6'/><path d='M12 8c3 0 5 2 5 4.6M12 16c-3 0-5-2-5-4.6M12 4.500c5.500-.5 9 3.500 8.700 8M12 19.500c-5.500.5-9-3.500-8.700-8'/>",'#4c8a1c'),
'Early Cluster<br>Heat':("<circle cx='8' cy='9' r='2.2'/><circle cx='15.500' cy='7' r='1.500'/><circle cx='14' cy='13' r='2.600'/><circle cx='7' cy='15.500' r='1.500'/><path d='M3 21c2-1.500 4 1.500 6 0s4 1.500 6 0 4 1.500 6 0'/>",'#b8590a')}
for h,(b,c) in I.items():
    i=s.index('<h3>'+h+'</h3>'); j=s.rindex('<img src="',0,i); k=s.index('>',s.index('alt="',j))+1
    s=s[:j]+'<img src='+svg(b,c)+' alt="">'+s[k:]
open(p,'w',encoding='utf-8').write(s)
p='site-consistency.css'; c=open(p,encoding='utf-8').read()
c=c.rstrip()+'''

/* ---- Design review, 28 Dec 2026 ---- */
/* Text must never touch the edge of the screen. */
@media (max-width: 1240px) {
  .homepage-hero .hero-content,
  .past-events > .section-container,
  .band-rule > .section-container { padding-left: 1.25rem; padding-right: 1.25rem; box-sizing: border-box; }
}
/* Validation: the status badge sat on top of the heading on phones. */
@media (max-width: 768px) {
  .live-badge-wrap { position: static !important; transform: none !important; margin-top: .75rem; text-align: center; }
}
/* A soft fade between pages, in browsers that support it. No script. */
@media (prefers-reduced-motion: no-preference) {
  @view-transition { navigation: auto; }
  ::view-transition-old(root), ::view-transition-new(root) { animation-duration: .18s; }
}
'''
open(p,'w',encoding='utf-8').write(c)
