"""One-off, 28 Dec 2026: snap rem font sizes in page styles to one scale, so
pages stop using 30 or more nearly equal sizes. Smallest text becomes 0.8rem."""
import glob,re
S=[.8,.875,.95,1,1.1,1.25,1.4,1.6,1.8,2,2.25,2.5,2.8,3.2]
n=0
def f(m):
    global n
    v=float(m[2])
    if not .55<=v<=3.3: return m[0]
    t=min(S,key=lambda x:(abs(x-v),-x)); n+=t!=v
    return m[1]+(f'{t:g}'.replace('0.','.') if t<1 else f'{t:g}')+'rem'
for p in glob.glob('*.html')+['site-consistency.css']:
    if 'email' in p: continue
    s=open(p,encoding='utf-8').read(); o=re.sub(r'(font-size:\s*)(\d*\.?\d+)rem',f,s)
    if o!=s: open(p,'w',encoding='utf-8').write(o)
print(n,'sizes changed')
