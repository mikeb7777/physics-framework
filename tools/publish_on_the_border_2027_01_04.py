"""January 2027 post: On the Border. Approved by Michael 28 Dec 2026, for publication 4 January 2027.
Run on main on the day, then build_search_index.py and build_sitemap.py. Safe to run once only."""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(R, p), 'w', encoding='utf-8').write(s)
assert not os.path.exists(os.path.join(R, 'blog-on-the-border.html')), 'already published'
T = 'On the Border'; DATE = 'January 4, 2027'
SUB = 'We draw lines to say where things end. Go and stand on one, and something is always crossing.'
D = 'In March 2020 a man could not buy two nightshirts because they were in Belgium, a few steps away. What do borders look like up close? From the edge of the sky to milk in coffee, a cell, a mother and her child: the line is thin, and the real border is wide and never quiet.'
body = rd('tools/on_the_border.html')
s = rd('blog-research-program.html')
s = s.replace('<title>What Is a Research Program? |', f'<title>{T} |')
s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + D, s, count=1)
a = s.index('<article id="research-program"'); b = s.index('</article>', a)
art = f'''<article id="on-the-border" class="blog-post">
      <style>.post-content ul, .post-content ol {{ margin: 0 0 1.4rem 1.5rem; }} .post-content li {{ margin-bottom: .55rem; }} .post-content ol {{ font-size: .9rem; }} .post-content li, .post-content sup a {{ overflow-wrap: anywhere; }} .post-content li:target {{ background: #fdf6c9; }} .post-content ol li {{ scroll-margin-top: 90px; }}</style>
      <div class="post-meta">
        <span class="post-category">Physics &amp; Life</span>
        <span class="post-author">By Michael K. Baines</span>
        <span class="post-date">{DATE}</span>
      </div>

      <div class="post-toggle">
        <div>
          <h1>{T}</h1>
          <p class="post-subtitle">{SUB}</p>
        </div>
      </div>

      <div class="post-content expanded" id="on-the-border-content">
{body}      </div>
    '''
s = s[:a] + art + s[b:]
s, n = re.subn(r'<nav class="post-nav".*?</nav>', '<nav class="post-nav" aria-label="More articles"><div><span>Older</span><a href="blog-research-program.html">What Is a Research Program?</a></div><div><span>Everything</span><a href="blog.html">All articles</a></div></nav>', s, flags=re.S); assert n == 1
h = s.index('</head>'); hd = s[:h].replace('blog-research-program.html', 'blog-on-the-border.html').replace('What Is a Research Program?', T)
hd = re.sub(r'(<meta (?:property|name)="(?:og|twitter):description" content=")[^"]*', lambda m: m[1] + D, hd)
import json
def ld(m):
    d = json.loads(m[2]); d['headline'] = T; d['description'] = D
    for x in ('datePublished', 'dateModified'):
        if x in d: d[x] = '2027-01-04'
    return m[1] + json.dumps(d, ensure_ascii=False) + m[3]
hd, n = re.subn(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, hd, flags=re.S); assert n == 1, n
hd = re.sub(r'(article:(?:published|modified)_time" content=")[^"]*', r'\g<1>2027-01-04', hd)
assert 'esearch-program' not in hd and 'Neptune' not in hd and 'unseen planet' not in hd
s = hd + s[h:]
wr('blog-on-the-border.html', s)
r = rd('blog-research-program.html'); k = '<nav class="post-nav" aria-label="More articles">'; assert r.count(k) == 1
wr('blog-research-program.html', r.replace(k, k + f'<div><span>Newer</span><a href="blog-on-the-border.html">{T}</a></div>'))
i = rd('blog.html'); k = '<h2>Recent Articles</h2>\n\n'; assert i.count(k) == 1
wr('blog.html', i.replace(k, k + f'''      <div class="index-item">
        <div class="index-meta">
          <span class="index-category">Physics &amp; Life</span>
          <span class="index-date">{DATE}</span>
        </div>
        <h3><a href="blog-on-the-border.html">{T}</a></h3>
        <p>{D}</p>
      </div>

'''))
print('ok')
