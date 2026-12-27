/* viz-sims.js: Sims B to F and K on visualizations.html (27 Dec 2026).
   B to F are illustrations drawn with glowing points; each caption says what they stand for.
   K draws a computed standard spectrum with Planck 2018 measurements (data and method: tools/cmb_chart_data.py). */
(function () {
  var S = window._simInit = window._simInit || {};
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function once(key, fn) { S[key] = function () { if (S[key]._done) return; S[key]._done = true; fn(); }; }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function clamp(x) { return Math.max(0, Math.min(1, x)); }
  function ease(x) { x = clamp(x); return x * x * (3 - 2 * x); }
  function col(h) { var c = new THREE.Color(h); return [c.r, c.g, c.b]; }
  function mix(a, b, k) { return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; }
  function ball(r) { var u = rnd(-1, 1), a = rnd(0, 6.2832), s = Math.sqrt(1 - u * u); return [r * s * Math.cos(a), r * u, r * s * Math.sin(a)]; }

  var FRAG = 'varying vec3 vC; varying float vA, vW; void main(){ float d = length(gl_PointCoord - .5) * 2.; if (d > 1.) discard;' +
    'float core = smoothstep(.42, .0, d), halo = exp(-d * d * 5.) * (1. - d); gl_FragColor = vec4(mix(vC, vec3(1.), core * vW) * (core * .9 + halo * .6) * vA, 1.); }';
  /* A cloud of glowing points. body is GLSL that may move p and change c (color), z (size) and a (strength). */
  function glow(st, attrs, count, body, decl) {
    var g = new THREE.BufferGeometry(), head = '';
    Object.keys(attrs).forEach(function (k) {
      var n = attrs[k].length / count; g.setAttribute(k, new THREE.BufferAttribute(attrs[k] instanceof Float32Array ? attrs[k] : new Float32Array(attrs[k]), n));
      if (k !== 'position') head += 'attribute ' + ['', 'float', 'vec2', 'vec3', 'vec4'][n] + ' ' + k + ';';
    });
    var m = new THREE.ShaderMaterial({ uniforms: st.u, transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, fragmentShader: FRAG,
      vertexShader: 'uniform float uT, uPx; varying vec3 vC; varying float vA, vW;' + head + (decl || '') + 'void main(){ vec3 p = position, c = vec3(1.); float z = 1., a = 1.;' + body +
        'vec4 mv = modelViewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * mv; float pxs = z * uPx / -mv.z; vC = c; vW = .1 + .35 * smoothstep(5., 22., pxs); vA = a * min(1., pxs * pxs / 3.); gl_PointSize = clamp(pxs, 1.7, 160.); }' });
    var pts = new THREE.Points(g, m); pts.frustumCulled = false; st.scene.add(pts); return pts;
  }
  function lines(st, pos, colr) {
    var g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(colr), 3));
    var l = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); l.frustumCulled = false; st.scene.add(l); return l;
  }
  function recording(name) {
    var c = document.getElementById('c-' + name); if (!c) return;
    var v = document.createElement('video'); v.src = 'sim-thumbs/c-' + name + '.mp4?v=3'; v.poster = 'sim-thumbs/c-' + name + '.jpg?v=3'; v.muted = v.loop = v.playsInline = v.controls = true;
    v.style.cssText = 'display:block;width:100%;height:100%;object-fit:contain'; c.replaceWith(v); v.play().catch(function () {});
    var live = document.querySelector('#w-' + name + ' .sim-live'); if (live) live.textContent = 'Recording: this browser cannot run the live 3D view';
  }
  /* opt: cam [x,y,z], rest (the moment shown when motion is turned off), labels [[html, x, y, z, color]] */
  function scene(name, opt, build) {
    once(name + '3d', function () {
      var x; try { x = makeR('c-' + name, 'w-' + name); } catch (e) { return recording(name); }
      var wrap = document.getElementById('w-' + name), r = x.renderer, cam = x.camera, sc = new THREE.Scene();
      var bg = document.createElement('canvas'); bg.width = 512; bg.height = 256; var bc = bg.getContext('2d'), gr = bc.createRadialGradient(256, 124, 0, 256, 124, 290);
      gr.addColorStop(0, '#0f2547'); gr.addColorStop(.5, '#091429'); gr.addColorStop(1, '#040814'); bc.fillStyle = gr; bc.fillRect(0, 0, 512, 256); sc.background = new THREE.CanvasTexture(bg);
      var asp = wrap.clientWidth / wrap.clientHeight, k = asp < 1.35 ? (opt.narrow || 1.25) : 1;
      cam.position.set(opt.cam[0] * k, opt.cam[1] * k, opt.cam[2] * k);
      var orb = new Orbit(cam, wrap), st = { scene: sc, cam: cam, t: opt.rest, u: { uT: { value: 0 }, uPx: { value: 1 } } };
      var p = [], s = [], v = new THREE.Vector3();
      for (var i = 0; i < 900; i++) { p.push.apply(p, ball(rnd(45, 90))); s.push(Math.random()); }
      glow(st, { position: p, aS: s }, 900, 'z = .16 + aS * aS * .5; c = mix(vec3(.6, .75, 1.), vec3(1., .9, .75), aS); a = .35 + .25 * sin(uT * (1. + aS) + aS * 60.);');
      var frame = build(st) || function () {};
      var tags = (opt.labels || []).map(function (l) { var d = document.createElement('div'); d.className = 'sim-tag'; d.innerHTML = l[0]; d.style.color = l[4]; wrap.appendChild(d); return [d, l]; });
      var last = 0; if (!still) st.t = opt.start || 0;
      function tick(now) {
        simFrame('c-' + name, tick);
        var dt = Math.min(.05, Math.max(0, (now - last) / 1000 || 0)); last = now;
        if (!still && !st.hold) { st.t += dt; orb.spin(dt * (opt.spin == null ? .1 : opt.spin)); }
        st.u.uT.value = st.t; st.u.uPx.value = r.domElement.height / (2 * Math.tan(cam.fov * Math.PI / 360));
        frame(st.t); r.render(sc, cam);
        var w = wrap.clientWidth, h = wrap.clientHeight;
        tags.forEach(function (g) { g[2] = g[0].offsetWidth / 2 + 8; v.set(g[1][1], g[1][2], g[1][3]).project(cam); g[0].style.transform = 'translate(-50%,-50%) translate(' + Math.max(g[2], Math.min(w - g[2], (v.x + 1) * w / 2)).toFixed(1) + 'px,' + ((1 - v.y) * h / 2).toFixed(1) + 'px)'; });
      }
      (window._viz = window._viz || {})[name] = st;
      requestAnimationFrame(tick);
    });
  }

  /* ── D. Four forces: a bound triplet, waves between two charges, a stream that changes type, a curved sheet ── */
  var AT = { strong: [-6, .9, 0], em: [6, .9, 0], weak: [0, .9, 5] };
  scene('four', { cam: [0, 8, 17.5], rest: 6, spin: .08, narrow: 1.3, labels: [
    ['<b>Strong</b> store', -6, 4.3, 0, '#ff9a94'], ['<b>Electromagnetic</b> transmit', 6, 4.3, 0, '#8fdcff'], ['<b>Weak</b> transform', 0, 2.5, 5, '#ffc27a'], ['<b>Gravity</b> organize', 8.2, -2.1, 5.5, '#ffe27a']] }, function (st) {
    var Q = 'vec3 q(float i){ float w = uT * 1.5 + i * 2.0944; float r = 1.15 + .3 * sin(uT * 1.9 + i * 2.6); return vec3(cos(w) * r, sin(w) * r * .8, sin(w * .7 + i) * .8); }';
    var p = [], a = [], i, j, n = 0;
    for (i = 0; i < 3; i++) for (j = 0; j < 110; j++) { p.push.apply(p, ball(.09)); a.push(i, j / 109, Math.random()); n++; }        // tubes
    for (i = 0; i < 3; i++) { p.push(0, 0, 0); a.push(i, -1, 0); n++; }                                                         // quarks
    glow(st, { position: p, a3: a }, n, 'vec3 A = q(a3.x), B = q(mod(a3.x + 1., 3.)); if (a3.y < 0.) { p = A; z = 1.9; c = vec3(1., .2, .16); a = 1.2; } else {' +
      'float k = a3.y; p += mix(A, B, k); p += .12 * vec3(sin(k * 25. + uT * 6. + a3.z * 6.), cos(k * 21. - uT * 5.), sin(k * 17. + uT * 4.)) * sin(k * 3.1416); z = .3; c = vec3(1., .33, .22); a = .75; } p += vec3(-6., .9, 0.);', Q);
    for (p = [], a = [], n = 0; n < 1500; n++) { p.push.apply(p, ball(2.15 * Math.pow(Math.random(), .16))); a.push(Math.random()); }
    glow(st, { position: p, aS: a }, n, 'float w = uT * (.15 + .3 * aS); p.xz = mat2(cos(w), -sin(w), sin(w), cos(w)) * p.xz; p *= 1. + .05 * sin(uT * 2. + aS * 6.28); p += vec3(-6., .9, 0.); z = .13; c = vec3(1., .28, .25); a = .7;');
    // electromagnetic: wave trains leaving two charges
    for (p = [], a = [], n = 0, i = 0; i < 26; i++) { var d = ball(1), up = new THREE.Vector3(d[0], d[1], d[2]).cross(new THREE.Vector3(.3, 1, .2)).normalize(); for (j = 0; j < 90; j++) { p.push(d[0], d[1], d[2]); a.push(up.x, up.y, up.z, j / 89); n++; } }
    glow(st, { position: p, a4: a }, n, 'float r = .3 + a4.w * 2.7, w = r * 7. - uT * 6.; p = p * r + a4.xyz * .15 * sin(w) + vec3(6., .9, 0.); z = .17 + .1 * sin(w); c = mix(vec3(.75, .95, 1.), vec3(.12, .55, 1.), a4.w); a = (1. - a4.w) * (.85 + .25 * sin(w));');
    glow(st, { position: [6, .9, 0] }, 1, 'z = 2.6 + .2 * sin(uT * 3.); c = vec3(.25, .7, 1.); a = 1.3;');
    // weak: a stream that changes color as it crosses the center
    for (p = [], a = [], n = 0; n < 1300; n++) { p.push(rnd(-1, 1), rnd(-1, 1), rnd(-1, 1)); a.push(Math.random(), rnd(.7, 1.3)); }
    glow(st, { position: p, a2: a }, n, 'float k = fract(a2.x + uT * .11 * a2.y) * 2. - 1., w = .16 + .95 * k * k; p = vec3(k * 3.1, p.y * w * .8 + .15 * sin(k * 4. + uT), p.z * w * .8); float f = exp(-k * k * 60.);' +
      'c = mix(vec3(1., .5, .1), vec3(.25, 1., .72), smoothstep(-.06, .06, k)); c = mix(c, vec3(1.), f * .6); z = .2 + f * .22; a = .85 * (1. - k * k * k * k); p += vec3(0., .9, 5.);');
    glow(st, { position: [0, .9, 5] }, 1, 'z = 1.8 + .3 * sin(uT * 2.3); c = vec3(1., .72, .35);');
    // gravity: the sheet, dipping under each
    var N = 56, L = 13, P = [], K = [], g = function (u, w) { var y = -2.7; Object.keys(AT).forEach(function (k) { var q = AT[k], d2 = (u - q[0]) * (u - q[0]) + (w - q[2]) * (w - q[2]); y -= 1.9 / (1 + d2 / 2.2); }); return y; };
    var add = function (u, w) { var y = g(u, w), e = Math.max(0, 1 - Math.sqrt(u * u + w * w) / L), b = (.16 + .5 * clamp((-2.8 - y) / 2)) * Math.min(1, e * 2.2); P.push(u, y, w); K.push(b, b * .74, b * .2); };
    for (i = 0; i <= N; i++) for (j = 0; j < N * 2; j++) { var u = -L + 2 * L * i / N, w1 = -L + L * j / N, w2 = w1 + L / N; add(u, w1); add(u, w2); add(w1, u); add(w2, u); }
    lines(st, P, K);
    for (p = [], a = [], n = 0; n < 900; n++) { var rr = L * .95 * Math.sqrt(Math.random()), th = rnd(0, 6.283); p.push(rr * Math.cos(th), g(rr * Math.cos(th), rr * Math.sin(th)) + .03, rr * Math.sin(th)); a.push(Math.random()); }
    glow(st, { position: p, aS: a }, n, 'z = .16; c = vec3(1., .82, .3); a = .35 + .5 * pow(.5 + .5 * sin(uT * 1.6 - length(p.xz) * 1.2 + aS), 4.);');
  });

  /* ── B. Entanglement links fill in; the more linked a pair, the closer it sits; a closed surface appears ── */
  scene('ent', { cam: [0, 5, 15.5], rest: 17, start: 3, spin: .13, narrow: 1.05 }, function (st) {
    var N = 110, R = 4.3, nodes = [], links = [], seen = {}, i, j, CY = 27;
    for (i = 0; i < N; i++) {
      var y = 1 - 2 * (i + .5) / N, s = Math.sqrt(1 - y * y), a = i * 2.39996, T = [R * s * Math.cos(a), R * y, R * s * Math.sin(a)], b = ball(rnd(5, 8.5));
      nodes.push({ T: T, F: [T[0] * .5 + b[0], T[1] * .5 + b[1] * .7, T[2] * .5 + b[2]], ph: rnd(0, 6), s: 0, n: 0, p: [0, 0, 0] });
    }
    nodes.forEach(function (A, ia) {
      nodes.map(function (B, ib) { return [Math.hypot(A.T[0] - B.T[0], A.T[1] - B.T[1], A.T[2] - B.T[2]), ib]; }).sort(function (a, b) { return a[0] - b[0]; }).slice(1, 7).forEach(function (q) {
        var key = Math.min(ia, q[1]) + '-' + Math.max(ia, q[1]); if (seen[key]) return; seen[key] = 1;
        links.push({ a: ia, b: q[1], t: 1 + 11 * Math.pow(Math.random(), .8), bow: ball(1), ph: Math.random() });
      });
    });
    links.forEach(function (l) { nodes[l.a].n++; nodes[l.b].n++; });
    var M = 20, n = links.length * M, pos = new Float32Array(n * 3), cl = new Float32Array(n * 3), k4 = [], np = new Float32Array(N * 3), ns = new Float32Array(N);
    links.forEach(function (l) { for (j = 0; j < M; j++) k4.push(j / (M - 1), l.ph); });
    var fil = glow(st, { position: pos, aC: cl, aK: k4 }, n, 'float w = fract(aK.x - uT * .45 - aK.y * 7.); float f = exp(-w * 9.); z = .17 + .16 * f; float dz = (modelViewMatrix * vec4(p, 1.)).z + 16.3; c = aC * (1. + 1.4 * f); a = 1.5 * clamp(.62 + dz * .1, .22, 1.);');
    var dots = glow(st, { position: np, aS: ns }, N, 'float dz = (modelViewMatrix * vec4(p, 1.)).z + 16.3; z = .7 + .4 * aS; c = mix(vec3(.3, .55, 1.), vec3(1., .82, .35), aS); a = (.75 + .3 * aS) * clamp(.62 + dz * .1, .25, 1.);');
    var seg = lines(st, new Float32Array(links.length * 6), new Float32Array(links.length * 6)), sp = seg.geometry.attributes.position, sc = seg.geometry.attributes.color, blue = col(0x2f9bff), gold = col(0xffcf4a), pink = col(0xe91e63);
    fil.geometry.attributes.position.setUsage(THREE.DynamicDrawUsage);
    return function (time) {
      var t = time % CY, out = ease((t - 22) / 4.5);
      nodes.forEach(function (q) { q.s = 0; });
      links.forEach(function (l) { l.S = ease((t - l.t) / 2.6) * (1 - out); l.f = t > l.t ? Math.exp(-(t - l.t) * 1.1) * (1 - out) : 0; nodes[l.a].s += l.S; nodes[l.b].s += l.S; });
      nodes.forEach(function (q, i) {
        q.k = q.s / q.n; var e = ease(q.k), w = (1 - e) * .5 + .05;
        for (var c = 0; c < 3; c++) { q.p[c] = q.F[c] + (q.T[c] - q.F[c]) * e + Math.sin(time * .6 + q.ph + c * 2) * w; np[i * 3 + c] = q.p[c]; } ns[i] = q.k;
      });
      links.forEach(function (l, i) {
        var A = nodes[l.a].p, B = nodes[l.b].p, d = Math.hypot(A[0] - B[0], A[1] - B[1], A[2] - B[2]), bow = Math.max(0, d - 1.9) * .22, C = mix(mix(blue, gold, l.S * .45), pink, l.f * .7), g = l.S * .42 + l.f * .7, o = i * M * 3;
        for (var j = 0; j < M; j++) { var k = j / (M - 1), h = 4 * k * (1 - k) * bow; for (var c = 0; c < 3; c++) { pos[o] = A[c] + (B[c] - A[c]) * k + l.bow[c] * h; cl[o] = C[c] * g; o++; } }
        for (var c = 0; c < 3; c++) { sp.array[i * 6 + c] = A[c]; sp.array[i * 6 + 3 + c] = B[c]; sc.array[i * 6 + c] = sc.array[i * 6 + 3 + c] = C[c] * l.S * .3 * (1 - clamp(bow)); }
      });
      fil.geometry.attributes.position.needsUpdate = fil.geometry.attributes.aC.needsUpdate = dots.geometry.attributes.position.needsUpdate = dots.geometry.attributes.aS.needsUpdate = sp.needsUpdate = sc.needsUpdate = true;
    };
  });

  /* ── E. A signal spreads through a hexagonal lattice, ring by ring ── */
  scene('scram', { cam: [0, 9.5, 14.5], rest: 4.6, start: .4, spin: .09, narrow: 1.2 }, function (st) {
    var RN = 9, D = .98, pts = [], i, j;
    for (var q = -RN; q <= RN; q++) for (var r = -RN; r <= RN; r++) { var h = Math.max(Math.abs(q), Math.abs(r), Math.abs(q + r)); if (h <= RN) pts.push([D * (q + r / 2), D * r * .866, h]); }
    /* one cycle is 11 s: the front crosses the lattice in 7 s, then everything rests before the next signal */
    var F = 'float T = mod(uT, 11.), fr = T * 1.35, x = fr - R, on = smoothstep(0., .35, x), hit = exp(-x * x * 2.2), off = 1. - smoothstep(9., 10.8, T), dep = clamp(x / 9., 0., 1.);' +
      'vec3 deep = mix(vec3(1., .85, .35), mix(vec3(.1, .9, .75), vec3(.12, .45, 1.), smoothstep(.35, 1., dep)), smoothstep(.0, .35, dep));' +
      'float lift = 1.25 * hit * off * exp(-R * .07) + .16 * on * off * sin(uT * 3. + aP * 6.28);';
    var p = [], a = [];
    pts.forEach(function (n) { p.push(n[0], 0, n[1]); a.push(Math.random()); });
    glow(st, { position: p, aP: a }, pts.length, 'float R = length(p.xz);' + F + 'p.y += lift; c = mix(vec3(.16, .3, .62), deep, on * off); c = mix(c, vec3(1., .97, .85), hit * off * .55); z = .62 + .3 * on * off + .6 * hit * off; a = .55 + .45 * on * off + .5 * hit * off;');
    glow(st, { position: [0, 0, 0], aP: [0] }, 1, 'float R = 0.;' + F + 'p.y += lift; z = 1.6 + 2.4 * exp(-T * .8); c = vec3(1., .95, .8); a = .5 * off + exp(-T * .6);');
    // links: beads that light as the front passes and then carry pulses both ways
    var bp = [], ba = [], bn = 0, M = 9;
    for (i = 0; i < pts.length; i++) for (j = i + 1; j < pts.length; j++) if (Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]) < D * 1.05) {
      var ph = Math.random(); for (var m = 1; m < M; m++) { var k = m / M; bp.push(pts[i][0] + (pts[j][0] - pts[i][0]) * k, 0, pts[i][1] + (pts[j][1] - pts[i][1]) * k); ba.push(ph, k); bn++; } }
    glow(st, { position: bp, aK: ba }, bn, 'float aP = aK.x, R = length(p.xz);' + F + 'p.y += lift; float w = fract(aK.y * sign(aP - .5) - uT * .9 + aP * 9.), f = exp(-w * 6.) * on * off; c = mix(vec3(.1, .2, .42), deep, on * off); z = .13 + .13 * f + .1 * hit * off; a = .4 + .3 * on * off + f + hit * off;');
  });

  /* ── C. Three nested turns: a state-space torus, a fluid vortex, a galaxy ── */
  scene('rot', { cam: [0, 11, 18.5], rest: 5, spin: .05, narrow: 1.25, labels: [['<b>Quantum spin</b>', 0, 2.9, 0, '#ff9cc4'], ['<b>Vortex</b>', 4.2, 1.1, 0, '#8fdcff'], ['<b>Galaxy</b>', -9.3, 1.1, 0, '#ffe27a']] }, function (st) {
    var p, a, n, i, TURN = 'p.xz = mat2(cos(w), sin(w), -sin(w), cos(w)) * p.xz;';
    for (p = [], a = [], n = 0; n < 2600; n++) { var u = rnd(0, 6.2832), v = rnd(0, 6.2832); p.push((1.05 + .3 * Math.cos(v)) * Math.cos(u), .3 * Math.sin(v), (1.05 + .3 * Math.cos(v)) * Math.sin(u)); a.push(u, v); }
    var TILT = 'float s = sin(uT * .5) * .45 + .35; p.yz = mat2(cos(s), sin(s), -sin(s), cos(s)) * p.yz; p.y += 1.05;';
    glow(st, { position: p, a2: a }, n, 'float w = uT * 1.6; float f = .5 + .5 * sin(a2.x * 2. + a2.y - uT * 1.2);' + TURN + TILT + 'z = .1 + .05 * f; c = mix(vec3(.75, .05, .32), vec3(1., .35, .6), f); a = .38 + .3 * f;');
    for (p = [], a = [], n = 0; n < 70; n++) { p.push(0, 0, 0); a.push(n / 70); }
    glow(st, { position: p, aS: a }, n, 'float w = uT * 2.6 - aS * 1.9; p = vec3(cos(w), 0., sin(w)) * 1.35;' + TILT + 'z = .62 * (1. - aS) + .1; c = vec3(1., .85, .92); a = (1. - aS) * .8;');
    // the vortex turns faster toward its middle, as a free vortex does
    for (p = [], a = [], n = 0; n < 7500; n++) { var r = 2.1 + 2.7 * Math.pow(Math.random(), .8); p.push(r, 0, 0); a.push(r, rnd(0, 6.2832), Math.random()); }
    glow(st, { position: p, a3: a }, n, 'float r = a3.x, w = a3.y + uT * 5.5 / (r * r); float arm = .5 + .5 * sin(a3.y * 3. + r * 5.); p = vec3(cos(w) * r, .55 - 5. / (r * r) + (a3.z - .5) * .14, -sin(w) * r); z = .12; c = mix(vec3(.55, .95, 1.), vec3(.05, .4, .95), smoothstep(2.1, 4.6, r)); a = (.35 + .5 * a3.z) * smoothstep(4.8, 4.1, r) * smoothstep(2.05, 2.3, r);');
    // galaxy: two-armed logarithmic spiral over a thin disk
    for (p = [], a = [], n = 0; n < 15000; n++) {
      var g = 5 + 7.4 * Math.pow(Math.random(), .85), on = Math.random() < .72, th = on ? Math.log(g / 4.6) / Math.tan(.23) + (n % 2) * Math.PI + (rnd(-1, 1) + rnd(-1, 1) + rnd(-1, 1)) * .2 : rnd(0, 6.2832);
      p.push(g * Math.cos(th), (rnd(-1, 1) + rnd(-1, 1)) * .16, -g * Math.sin(th)); a.push(g, on ? 1 : 0, Math.random());
    }
    glow(st, { position: p, a3: a }, n, 'float w = -uT * .1;' + TURN + 'float k = smoothstep(5., 11.5, a3.x); c = mix(vec3(1., .8, .42), vec3(.4, .62, 1.), k); if (a3.y > .5 && a3.z > .975) { c = vec3(1., .25, .5); z = .42; a = .8; } else { z = .13 + .16 * pow(a3.z, 8.); a = .3 + .4 * a3.y; } a *= smoothstep(12.5, 10., a3.x);');
  });

  /* ── F. A noise cloud gathers, reaches a threshold, and freezes into a lattice that then expands ── */
  scene('bang', { cam: [0, 7, 16.5], rest: 9.4, spin: .12, narrow: 1.1 }, function (st) {
    var L = 5, G = 1.02, cells = [], i, j, k;
    for (i = -L; i <= L; i++) for (j = -L; j <= L; j++) for (k = -L; k <= L; k++) if (i * i + j * j + k * k <= L * L + 1) cells.push([i * G, j * G, k * G]);
    /* 16 s: 0-4.5 gather, 4.5-5.3 threshold, 5.3-9 crystallize, 9-13.5 expand, 13.5-16 thin out into noise */
    var F = 'float T = mod(uT, 16.), gather = smoothstep(0., 4.6, T), flash = exp(-pow((T - 5.) * 2.4, 2.)), front = (T - 5.) * 1.65, ex = smoothstep(9.2, 16., T), fade = 1. - smoothstep(12.6, 15.8, T);';
    var p = [], a = [], q = [], n = 0, N = 9000;
    for (; n < N; n++) { var c = cells[n % cells.length], b = ball(6.6 * Math.cbrt(Math.random())); p.push(b[0], b[1], b[2]); q.push(c[0], c[1], c[2]); a.push(Math.random(), n < cells.length ? 1 : 0); }
    glow(st, { position: p, aQ: q, a2: a }, N, F + 'float D = length(aQ), on = smoothstep(D - .2, D + 1.1, front), hit = exp(-pow(front - D - .5, 2.) * 2.); vec3 s = vec3(a2.x * 40., a2.x * 73., a2.x * 97.);' +
      'vec3 noise = p * mix(1., .52, gather) * (1. + .05 * sin(uT * 2. + a2.x * 30.)) + .35 * sin(s + uT * (1. + gather * 2.5)) ; vec3 lat = aQ * (1. + ex * 1.15) + (a2.y > .5 ? vec3(0.) : .1 * sin(s * 3. + uT));' +
      'p = mix(noise, lat, on); vec3 cold = mix(vec3(.13, .28, .95), vec3(.3, .48, 1.), gather); cold = mix(cold, vec3(1., .75, .3), flash * exp(-length(noise) * .25));' +
      'vec3 warm = mix(vec3(.2, .75, 1.), vec3(1., .82, .38), clamp(hit + ex * .25, 0., 1.)); c = mix(cold, warm, on); z = mix(.15 + .05 * gather, a2.y > .5 ? .55 : .09, on) + hit * .06; a = mix(.42 + .1 * gather, a2.y > .5 ? .95 : .1, on) * mix(1., fade, on) * smoothstep(0., 1.2, T) + hit * (a2.y > .5 ? .3 : .06);');
    glow(st, { position: [0, 0, 0] }, 1, F + 'z = 1.5 + 13. * flash + 1.5 * gather * step(T, 5.); c = mix(vec3(.6, .6, 1.), vec3(1., .85, .5), gather); a = (.9 * flash + .35 * gather * step(T, 5.));');
    // the bonds of the lattice
    var P = [], A = [], B = [];
    cells.forEach(function (c) { [[G, 0, 0], [0, G, 0], [0, 0, G]].forEach(function (d) { var e = [c[0] + d[0], c[1] + d[1], c[2] + d[2]]; if (Math.hypot(e[0], e[1], e[2]) <= Math.sqrt(L * L + 1) * G + .01) { P.push.apply(P, c); P.push.apply(P, e); } }); });
    var g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3));
    var m = new THREE.LineSegments(g, new THREE.ShaderMaterial({ uniforms: st.u, transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending,
      vertexShader: 'uniform float uT; varying vec3 vC; void main(){ vec3 p = position;' + F + 'float D = length(p), on = smoothstep(D + .3, D + 1.4, front), hit = exp(-pow(front - D - .8, 2.) * 2.); vC = (mix(vec3(.08, .3, .5), vec3(.5, .36, .12), ex) * on + vec3(.6, .42, .15) * hit * step(5., T)) * fade * (1. - .45 * ex); gl_Position = projectionMatrix * modelViewMatrix * vec4(p * (1. + ex * 1.15), 1.); }',
      fragmentShader: 'varying vec3 vC; void main(){ gl_FragColor = vec4(vC, 1.); }' })); m.frustumCulled = false; st.scene.add(m);
  });

  /* ── K. The microwave background spectrum. ell(ell+1)C/2pi in microkelvin squared.
     Curve: CAMB with the Planck 2018 base parameters. pts: [ell, measured minus curve, error], 43 groups of the 215 Planck 2018
     plik-lite temperature bands. low: the two Planck 2018 low-ell bands, with their ranges. ── */
  var K = {"l":[2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,35,43,51,59,67,75,83,91,99,107,115,123,131,139,147,155,163,171,179,187,195,203,211,219,227,235,243,251,259,267,275,283,291,299,307,315,323,331,339,347,355,363,371,379,387,395,403,411,419,427,435,443,451,459,467,475,483,491,499,507,515,523,531,539,547,555,563,571,579,587,595,603,611,619,627,635,643,651,659,667,675,683,691,699,707,715,723,731,739,747,755,763,771,779,787,795,803,811,819,827,835,843,851,859,867,875,883,891,899,907,915,923,931,939,947,955,963,971,979,987,995,1003,1011,1019,1027,1035,1043,1051,1059,1067,1075,1083,1091,1099,1107,1115,1123,1131,1139,1147,1155,1163,1171,1179,1187,1195,1203,1211,1219,1227,1235,1243,1251,1259,1267,1275,1283,1291,1299,1307,1315,1323,1331,1339,1347,1355,1363,1371,1379,1387,1395,1403,1411,1419,1427,1435,1443,1451,1459,1467,1475,1483,1491,1499,1507,1515,1523,1531,1539,1547,1555,1563,1571,1579,1587,1595,1603,1611,1619,1627,1635,1643,1651,1659,1667,1675,1683,1691,1699,1707,1715,1723,1731,1739,1747,1755,1763,1771,1779,1787,1795,1803,1811,1819,1827,1835,1843,1851,1859,1867,1875,1883,1891,1899,1907,1915,1923,1931,1939,1947,1955,1963,1971,1979,1987,1995,2003,2011,2019,2027,2035,2043,2051,2059,2067,2075,2083,2091,2099,2107,2115,2123,2131,2139,2147,2155,2163,2171,2179,2187,2195,2203,2211,2219,2227,2235,2243,2251,2259,2267,2275,2283,2291,2299,2307,2315,2323,2331,2339,2347,2355,2363,2371,2379,2387,2395,2403,2411,2419,2427,2435,2443,2451,2459,2467,2475,2483,2491,2499,2500],"D":[1021.2,967.0,915.3,876.8,850.5,833.7,823.6,819.1,818.4,820.5,825.2,831.8,839.5,848.1,858.0,869.0,880.0,893.2,906.3,919.7,933.6,947.6,962.0,977.0,992.1,1007.6,1023.4,1039.4,1055.9,1140.4,1286.0,1443.2,1612.2,1794.7,1991.1,2202.6,2429.3,2670.1,2924.7,3190.0,3462.7,3739.0,4015.0,4286.4,4547.5,4793.7,5019.8,5221.1,5393.5,5533.1,5637.3,5702.8,5729.0,5715.4,5662.2,5570.5,5442.3,5280.0,5087.5,4869.3,4630.0,4374.8,4108.9,3837.6,3566.4,3300.5,3044.8,2803.8,2581.4,2380.6,2204.6,2055.0,1933.2,1839.7,1774.4,1736.1,1723.5,1734.3,1766.0,1815.4,1879.5,1954.5,2037.0,2123.0,2209.5,2293.0,2370.3,2438.9,2496.4,2541.2,2572.4,2588.8,2590.7,2578.2,2552.3,2514.2,2465.3,2407.3,2342.5,2273.3,2201.8,2130.4,2061.3,1997.0,1939.5,1890.4,1851.2,1823.1,1806.9,1802.9,1811.0,1830.9,1861.9,1902.9,1952.3,2008.6,2070.2,2135.0,2200.9,2265.7,2327.7,2384.7,2434.8,2476.7,2508.6,2529.6,2538.7,2535.5,2519.6,2491.4,2450.8,2398.9,2336.2,2264.5,2184.7,2098.4,2007.3,1912.9,1817.0,1721.6,1628.1,1538.0,1452.9,1374.0,1302.3,1238.6,1183.7,1137.8,1101.1,1073.6,1055.0,1044.6,1041.9,1046.0,1055.9,1070.6,1089.0,1109.8,1132.0,1154.4,1175.8,1195.4,1212.2,1225.5,1234.6,1239.2,1238.8,1233.4,1222.9,1207.4,1187.3,1163.1,1135.2,1104.2,1070.9,1035.8,999.9,963.8,928.3,894.1,861.8,832.0,805.2,781.7,761.9,745.8,733.7,725.4,720.8,719.7,721.8,726.6,733.7,742.6,752.8,763.7,774.7,785.4,795.2,803.7,810.3,814.8,816.9,816.2,812.8,806.6,797.4,785.4,770.7,753.6,734.3,713.1,690.4,666.6,641.9,616.9,591.8,567.2,543.4,520.5,499.1,479.2,461.1,444.9,430.8,418.7,408.7,400.6,394.5,390.1,387.3,385.9,385.7,386.4,387.7,389.5,391.5,393.5,395.1,396.4,397.0,396.8,395.8,393.9,390.9,386.9,382.0,376.1,369.3,361.8,353.6,344.9,335.7,326.3,316.8,307.4,298.1,289.1,280.6,272.6,265.2,258.5,252.5,247.3,242.9,239.3,236.3,234.1,232.4,231.3,230.7,230.4,230.4,230.6,230.8,230.9,231.0,230.8,230.4,229.6,228.4,226.7,224.6,222.1,219.0,215.5,211.6,207.3,202.6,197.6,192.4,187.0,181.5,176.0,170.5,165.0,159.7,154.6,149.8,145.2,140.9,137.0,133.4,130.2,127.4,124.8,122.7,120.8,119.2,117.9,116.8,115.8,115.0,114.3,113.7,113.1,112.5,111.8,111.0,110.2,109.3,108.2,107.0,105.6,104.2,102.6,100.8,99.0,97.0,95.0,93.0,90.9,88.8,86.7,84.6,82.5,80.6,78.7,78.5],"pts":[[42,11.1,50.0],[66,-23.9,55.2],[93,14.8,60.2],[129,2.4,60.0],[175,22.1,71.3],[222,1.5,70.7],[268,8.1,57.2],[314,8.8,38.5],[359,1.1,23.7],[402,-0.5,17.1],[445,10.0,17.3],[490,29.1,20.0],[536,-23.1,20.9],[582,5.4,18.7],[627,-12.8,15.3],[671,-1.0,13.6],[715,-20.5,14.1],[760,-6.9,16.0],[806,-15.3,17.0],[852,9.8,15.7],[898,9.7,12.7],[943,8.7,9.6],[987,-2.7,7.7],[1031,0.9,7.4],[1075,12.0,7.9],[1121,-7.3,8.3],[1167,1.3,8.0],[1212,-10.6,7.3],[1257,2.2,6.6],[1301,3.3,6.4],[1346,9.0,6.6],[1391,4.2,7.0],[1436,-10.4,7.3],[1482,-0.5,7.3],[1547,1.8,6.6],[1630,3.6,7.0],[1715,-0.7,7.6],[1800,1.0,8.3],[1885,5.1,9.0],[1969,2.7,9.8],[2091,1.4,10.9],[2255,-0.9,12.7],[2419,3.7,15.1]],"low":[[8.5,-36.8,72.5,2,15],[22.5,-101.4,50.5,16,29]]};
  function std(l) {
    var g = K.l, i, D = K.D; l = Math.max(2, Math.min(2500, l));
    i = l < 30 ? Math.floor(l) - 2 : l < 35 ? 28 : Math.min(g.length - 2, 29 + Math.floor((l - 35) / 8));
    return D[i] + (D[i + 1] - D[i]) * (l - g[i]) / (g[i + 1] - g[i]);
  }
  /* The illustration: less power at the lowest multipoles (up to 40%) and peaks moved by up to 4 multipoles. */
  function shown(l, k) { return std(l - 4 * k * ease((l - 30) / 70)) * (1 - .4 * k * Math.exp(-(l - 2) * .08)); }
  once('cmb', function () {
    initCanvas('c-cmb', function (cv) {
      var W = cv.w, H = cv.h, c = cv.ctx, small = W < 560, sl = document.getElementById('cmb-coupling'), cb = document.getElementById('cmb-diff');
      var L = small ? 46 : 66, R = small ? 40 : 58, T = 34, split = L + (W - L - R) * .3, end = W - R, B1, T2, B2 = H - 46;
      function X(l) { return l <= 30 ? L + (Math.log(l / 2) / Math.log(15)) * (split - L) : split + (l - 30) / 2470 * (end - split); }
      function Y(v) { return B1 - v / 6400 * (B1 - T); }
      function Z(v, l) { return (T2 + B2) / 2 - v / (l <= 30 ? 650 : 130) * (B2 - T2) / 2; }
      function path(f, color, w, dash) { c.beginPath(); c.strokeStyle = color; c.lineWidth = w; c.setLineDash(dash || []); for (var l = 2; l <= 2500; l += l < 30 ? .25 : 3) c[l === 2 ? 'moveTo' : 'lineTo'](X(l), f(l)); c.stroke(); c.setLineDash([]); }
      function text(s, x, y, a, color, f) { c.fillStyle = color || 'rgba(255,255,255,.88)'; c.font = f || (small ? '11px' : '13px') + ' system-ui,sans-serif'; c.textAlign = a || 'center'; c.fillText(s, x, y); }
      function bar(x, y, e, y1, y2) { c.strokeStyle = 'rgba(143,220,255,.85)'; c.lineWidth = 1.3; c.beginPath(); c.moveTo(x, Math.max(y1, y - e)); c.lineTo(x, Math.min(y2, y + e)); c.stroke(); if (y > y1 && y < y2) { c.fillStyle = '#8fdcff'; c.beginPath(); c.arc(x, y, small ? 1.9 : 2.6, 0, 7); c.fill(); } }
      function draw() {
        var k = (sl ? +sl.value : 40) / 100, diff = !cb || cb.checked; B1 = diff ? T + (B2 - T) * .64 : B2; T2 = B1 + 34;
        c.fillStyle = '#060c1c'; c.fillRect(0, 0, W, H);
        c.lineWidth = 1; c.strokeStyle = 'rgba(255,255,255,.09)';
        [2, 5, 10, 30, 500, 1000, 1500, 2000, 2500].forEach(function (l) { c.beginPath(); c.moveTo(X(l), T); c.lineTo(X(l), B1); if (diff) { c.moveTo(X(l), T2); c.lineTo(X(l), B2); } c.stroke(); if (!small || (l !== 5 && l !== 1500 && l !== 500)) text(l, X(l), B2 + 17); });
        [0, 2000, 4000, 6000].forEach(function (v) { c.beginPath(); c.moveTo(L, Y(v)); c.lineTo(end, Y(v)); c.stroke(); text(v, L - 7, Y(v) + 4, 'right'); });
        // cosmic variance: how far one sky can stray from the average
        c.fillStyle = 'rgba(160,175,200,.2)';
        function band(f) { c.beginPath(); var l; for (l = 2; l <= 2500; l += l < 30 ? .5 : 6) c.lineTo(X(l), f(l, 1)); for (l = 2498; l >= 30; l -= 6) c.lineTo(X(l), f(l, -1)); for (l = 30; l >= 2; l -= .5) c.lineTo(X(l), f(l, -1)); c.fill(); }
        function cvar(l) { return std(l) * Math.sqrt(2 / (2 * l + 1)); }
        c.save(); c.beginPath(); c.rect(L, T, end - L, B1 - T); c.clip(); band(function (l, s) { return Y(std(l) + s * cvar(l)); }); c.restore();
        path(function (l) { return Y(std(l)); }, '#c9d2e3', 2);
        path(function (l) { return Y(shown(l, k)); }, '#ffd700', 2.2);
        K.low.concat(K.pts).forEach(function (q) { var y = Y(std(q[0]) + q[1]); bar(X(q[0]), y, q[2] / 6400 * (B1 - T), T, B1); if (q[3]) { c.beginPath(); c.moveTo(X(q[3]), y); c.lineTo(X(q[4]), y); c.stroke(); } });
        text(small ? 'Power (μK²)' : 'Temperature power ℓ(ℓ+1)C/2π (μK²)', L, T - 13, 'left', '#fff', 'bold ' + (small ? 12 : 14) + 'px system-ui,sans-serif');
        text('Multipole ℓ' + (small ? '' : ' (large angles on the left, small on the right; the scale changes at 30)'), (L + end) / 2, H - 9);
        if (diff) {
          c.save(); c.beginPath(); c.rect(L, T2, end - L, B2 - T2); c.clip(); c.fillStyle = 'rgba(160,175,200,.2)';
          c.beginPath(); var l; for (l = 2; l <= 30; l += .5) c.lineTo(X(l), Z(cvar(l), l)); for (l = 30; l >= 2; l -= .5) c.lineTo(X(l), Z(-cvar(l), l)); c.fill();
          c.strokeStyle = '#c9d2e3'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(L, Z(0, 2)); c.lineTo(end, Z(0, 2)); c.stroke();
          [[2, 30, .25], [30.01, 2500, 3]].forEach(function (g) { c.beginPath(); c.strokeStyle = '#ffd700'; c.lineWidth = 2; for (var l = g[0]; l <= g[1]; l += g[2]) c.lineTo(X(l), Z(shown(l, k) - std(l), l)); c.stroke(); }); c.restore();
          K.low.concat(K.pts).forEach(function (q) { bar(X(q[0]), Z(q[1], q[0]), q[2] / (q[0] <= 30 ? 650 : 130) * (B2 - T2) / 2, T2, B2); });
          text(small ? 'Difference from the standard model' : 'Difference from the standard model (left side ±500, right side ±100)', L, T2 - 9, 'left', '#fff', 'bold ' + (small ? 12 : 13) + 'px system-ui,sans-serif');
          [-500, 0, 500].forEach(function (v) { text(v, L - 7, Z(v, 2) + 4, 'right'); }); [-100, 0, 100].forEach(function (v) { text(v, end + 6, Z(v, 99) + 4, 'left'); });
          c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 1; c.beginPath(); c.moveTo(split, T2); c.lineTo(split, B2); c.stroke();
        }
        c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 1; c.beginPath(); c.moveTo(split, T); c.lineTo(split, B1); c.stroke();
        var v = document.getElementById('cmb-coupling-val'); if (v) v.textContent = Math.round(k * 100) + '%';
      }
      if (sl) sl.addEventListener('input', draw); if (cb) cb.addEventListener('change', draw);
      draw();
    });
  });
})();
