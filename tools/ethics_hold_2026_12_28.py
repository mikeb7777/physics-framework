"""28 Dec 2026: no study with people starts before an independent ethics board
approves it (decision of the founder, PRO-06 draft). Replaces the February,
March and April 2027 start dates of COG-AUG I, COSMIC-013 and the training study."""
import re
R=lambda f:open(f,encoding='utf-8').read()
def W(f,s): open(f,'w',encoding='utf-8').write(s)
def sub(f,pairs):
    s=R(f)
    for a,b,*n in pairs:
        c=s.count(a); assert c>=1,(f,a); s=s.replace(a,b) if not n else s.replace(a,b,n[0])
        print(f,c,a[:60])
    W(f,s)
E='after ethics approval'
sub('test-loggers.js',[("target: '2027-02-01T09:00:00', targetLabel: 'testing begins'","target: null, targetLabel: 'ethics approval first'"),("target: '2027-04-01T12:00:00', targetLabel: 'testing window opens'","target: null, targetLabel: 'ethics approval first'"),
 ("var pct = Math.round(Math.min(1, Math.max(0, (now - a) / (b - a))) * 100);","var pct = Math.round(Math.min(1, Math.max(0, (now - a) / (b - a))) * 100);\n    if (!c.target) pct = null;"),
 ("s.appendChild(tx(pct + '% of the way to the data'","s.appendChild(tx(pct === null ? 'Starts after ethics approval' : pct + '% of the way to the data'"),
 ("b = new Date(c.target), now = new Date();","now = new Date(), b = c.target ? new Date(c.target) : new Date(2 * now - a);"),
 ("s.appendChild(tx(f(b), x1,","s.appendChild(tx(c.target ? f(b) : 'No date yet', x1,"),
 ("<span class=\"k\">TO ' + esc(c.targetLabel.toUpperCase())","<span class=\"k\">' + (c.target ? 'TO ' : '') + esc(c.targetLabel.toUpperCase())"),
 ("var diff = new Date(L.c.target) - now, d","if (!L.c.target) { L.lg.querySelector('.clk').textContent = clk; L.lg.querySelector('.cd').textContent = 'on hold'; return; }\n      var diff = new Date(L.c.target) - now, d")])
t=R('testing-schedule.html')
for rc in ('r2','r4'):
    t,n=re.subn(r'<div class="ct-row">\s*<div class="ct-u"><span class="ct-n" id="'+rc+r'd">.*?id="'+rc+r's">--</span><span class="ct-l">sec</span></div>\s*</div>','<p class="ct-hold" style="margin:.4rem 0 0;font-weight:600;">Starts after ethics approval</p>',t,flags=re.S); assert n==1,(rc,n)
W('testing-schedule.html',t)
sub('testing-schedule.html',[('Cognitive Science · Testing begins February 2027','Cognitive Science · Testing begins '+E),('Pre-registration pending &middot; Testing from April 2027','Pre-registration pending &middot; Testing '+E),('TESTING APR 2027','ON HOLD'),
 ('Pre-registration is complete; testing begins April 2027. Participants receive actionable health data regardless of outcome.','Testing begins once the prediction is registered and an independent ethics board has approved the study.'),
 ('Development under way; testing starts February 2027','Development under way. No study with people starts before an independent ethics board approves it'),
 ('Testing Begins: February 2027','Testing Begins: '+E),('Testing Begins: March 2027','Testing Begins: '+E),('Results Expected: May 2027','Results Expected: set at approval'),('Initial Results: April 2027 (1-month)','Initial Results: 1 month after the start')])
for f in ('testing-schedule.html','results.html'):
    sub(f,[('Testing Feb–Mar 2027; results Apr–Jul 2027','On hold until ethics approval'),('Internal study, testing from Feb 2027','Internal study, '+E),('Internal, from April 2027','Internal, '+E)])
    s=R(f); i=s.index('Landauer heat at biological scale'); j=s.rindex('Testing from April 2027',0,i); s=s[:j]+'On hold until ethics approval'+s[j+len('Testing from April 2027'):]; W(f,s)
sub('mission-log.html',[('Internal study, testing from Feb 2027','Internal study, '+E),('Internal testing, from Apr 2027','Internal testing, '+E)])
sub('results-cognitive-extension.html',[('Not yet run. Testing begins February 2027.','Not yet run. Starts '+E+'.')])
sub('results-elite-performance.html',[('Not yet run. Planned February to March 2027.','Not yet run. Starts '+E+'.')])
sub('validation.html',[('Documented Jan 31, 2026 · Testing Feb–Mar 2027','Documented Jan 31, 2026 · Testing '+E),('Participants receive actionable health data regardless of outcome.',''),('Documented Jan 24, 2026 · Testing from April 2027','Documented Jan 24, 2026 · Testing '+E)])
for f in ('quest.html','tools/quest_trail_2026_12_28.py'):
    s=R(f)
    if f=='quest.html': s=s.replace('<strong>Citrine Monoceros</strong> <span>February</span>','<strong>Citrine Monoceros</strong> <span>After ethics approval</span>').replace('<strong>Citrine Telescopium</strong> <span>April</span>','<strong>Citrine Telescopium</strong> <span>After ethics approval</span>')
    else: s=s.replace("'Citrine Monoceros','February'","'Citrine Monoceros','After ethics approval'").replace("'Citrine Telescopium','April'","'Citrine Telescopium','After ethics approval'")
    W(f,s)
