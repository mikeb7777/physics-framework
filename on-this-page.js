/* "On this page": a round button with a reading-progress ring and a list of
   the page's sections. Appears only on long pages with four or more headings,
   once the reader has scrolled past the title. Replaces the back-to-top button
   there, because the list starts with "Top". 28 Dec 2026. */
(function () {
  function start() {
    if (document.querySelector('.otp')) return;
    var root = document.querySelector('main') || document.body, D = document.documentElement;
    if (D.scrollHeight < innerHeight * 6) return;
    var ok = function (e) { return !e.closest('header,footer,nav,aside,dialog,details:not([open]),.sub-band,.blog-index,[aria-hidden="true"]') && e.offsetParent && e.textContent.trim(); };
    var scope = document.body, H = [].filter.call(scope.querySelectorAll('h2'), ok);
    if (H.length < 4) H = [].filter.call(root.querySelectorAll('h2,h3'), ok);
    if (H.length < 4) return;
    if (H.length > 24) H = H.filter(function (e) { return e.tagName === 'H2'; }).slice(0, 24);
    var st = document.createElement('style');
    st.textContent = '.otp{position:fixed;right:14px;bottom:14px;z-index:900;visibility:hidden;opacity:0;transition:opacity .2s,visibility .2s;font-family:"IBM Plex Sans",system-ui,sans-serif}.otp.show{visibility:visible;opacity:1}.otp>button{display:flex;align-items:center;gap:.6rem;min-height:50px;padding:0 1.05rem 0 .55rem;border:0;border-radius:25px;background:#fff;color:#1a1a2e;font:600 .97rem/1 "IBM Plex Sans",system-ui,sans-serif;box-shadow:0 3px 16px rgba(10,12,40,.34);cursor:pointer}.otp nav{position:absolute;right:0;bottom:60px;width:min(330px,84vw);max-height:min(64vh,520px);overflow:auto;overscroll-behavior:contain;background:#fff;border-radius:12px;box-shadow:0 8px 34px rgba(10,12,40,.36);padding:.5rem;visibility:hidden;opacity:0;transform:translateY(8px);transition:.18s}.otp.on nav{visibility:visible;opacity:1;transform:none}.otp nav a{display:block;padding:.68rem .85rem;color:#1a1a2e!important;text-decoration:none!important;border-radius:8px;font-size:.97rem;line-height:1.35}.otp nav a.now{background:#eef1f5;font-weight:600;color:#8B0000!important}.otp :focus-visible{outline:3px solid #005ba5;outline-offset:2px}.otp-on #scrollTop,.otp-on .scroll-top,.otp-on .back-to-top{display:none!important}@media(max-width:700px){.otp>button{padding:0 .5rem}.otp>button span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}@media(prefers-reduced-motion:reduce){.otp,.otp nav{transition:none}}@media print{.otp{display:none}}';
    document.head.appendChild(st); D.classList.add('otp-on');
    var g = document.createElement('div'); g.className = 'otp';
    g.innerHTML = '<nav aria-label="On this page"></nav><button type="button" aria-expanded="false"><svg width="38" height="38" viewBox="0 0 34 34" aria-hidden="true"><circle cx="17" cy="17" r="13" fill="none" stroke="#dde2ea" stroke-width="4"/><circle class="r" cx="17" cy="17" r="13" fill="none" stroke="#8B0000" stroke-width="4" stroke-dasharray="81.7" stroke-dashoffset="81.7" transform="rotate(-90 17 17)"/><path d="M12 13.500h10M12 17h10M12 20.500h6" stroke="#1a1a2e" stroke-width="2"/></svg><span>On this page</span></button>';
    document.body.appendChild(g);
    var nav = g.querySelector('nav'), b = g.querySelector('button'), ring = g.querySelector('.r'), links = [];
    var smooth = matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth';
    function add(text, el) {
      var a = document.createElement('a'); a.href = el ? '#' + el.id : '#'; a.textContent = text;
      a.onclick = function (e) { e.preventDefault(); set(false); if (el) { el.scrollIntoView({ behavior: smooth, block: 'start' }); history.replaceState(null, '', '#' + el.id); } else { scrollTo({ top: 0, behavior: smooth }); history.replaceState(null, '', location.pathname + location.search); } };
      nav.appendChild(a); links.push([a, el]);
    }
    add('Top');
    H.forEach(function (h, i) { if (!h.id) h.id = 'section-' + (i + 1); if (!getComputedStyle(h).scrollMarginTop || parseFloat(getComputedStyle(h).scrollMarginTop) < 20) h.style.scrollMarginTop = '84px'; add((h.innerText || h.textContent).replace(/\s+/g, ' ').trim(), h); });
    function set(v) { g.classList.toggle('on', v); b.setAttribute('aria-expanded', v); if (v) { var n = nav.querySelector('.now'); if (n) nav.scrollTop = n.offsetTop - 80; } }
    b.onclick = function (e) { e.stopPropagation(); set(!g.classList.contains('on')); };
    document.addEventListener('click', function (e) { if (!nav.contains(e.target)) set(false); });
    addEventListener('keydown', function (e) { if (e.key === 'Escape' && g.classList.contains('on')) { set(false); b.focus(); } });
    var t = 0; function draw() { t = 0; var p = Math.min(1, scrollY / (D.scrollHeight - innerHeight || 1)), n = links[0]; ring.style.strokeDashoffset = 81.7 * (1 - p); links.forEach(function (l) { if (l[1] && l[1].getBoundingClientRect().top < innerHeight * .4) n = l; }); links.forEach(function (l) { l[0].classList.toggle('now', l === n); }); g.classList.toggle('show', scrollY > innerHeight * .6); }
    addEventListener('scroll', function () { if (!t) t = requestAnimationFrame(draw); }, { passive: true }); draw();
  }
  if (document.readyState === 'complete') start(); else addEventListener('load', start);
})();
