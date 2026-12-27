/* The acoustic chamber, drawn (27 Dec 2026). Michael: the cymatics simulation needs to be more
   visually pleasing. The physics is all in cymatics-model.js; this file only shows it.

   Droplets: colored by distance from the center (gold inside, teal outside), so nested shells can be
   told apart. The wave: one slice through the sound pressure, slowed so the eye can follow it. Teal
   and red are the two halves of the swing, dark is silence. The settling is sped up, weak pushes more
   than strong ones, and a little random motion keeps droplets from landing on one another; none of
   that moves the places where they gather. Requires three.js (already on the page). */
(function () {
  'use strict';
  window.startChamber = function () {
    var M = window.SphereModel, $ = function (id) { return document.getElementById(id); };
    // without 3D support, show a recording and put the controls away
    function recording() {
      $('ch-title').textContent = 'A recording of the chamber'; $('ch-status').textContent = 'This browser cannot run the live 3D view, so here is a short recording: one shell, then twelve clusters.';
      var v = document.createElement('video'); v.src = 'sim-thumbs/c-chamber.mp4?v=2'; v.poster = 'sim-thumbs/c-chamber.jpg?v=2'; v.muted = v.loop = v.playsInline = v.controls = true;
      v.style.cssText = 'display:block;width:100%;height:100%;object-fit:contain'; $('c-chamber').replaceWith(v); v.play().catch(function () {});
      document.querySelectorAll('.ch-views,.ch-patterns,.ch-dial,.ch-options,.ch-key').forEach(function (e) { e.style.display = 'none'; });
    }
    var stage = $('w-chamber'), canvas = $('c-chamber'), acc = stage.closest('.foundation-accordion');
    var title = $('ch-title'), detail = $('ch-status');
    if (!window.THREE || !M) return recording();

    var A = 0.2, Q = 1000, P0 = 3000, small = window.innerWidth < 700, NP = small ? 7000 : 15000;
    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var MEDIA = {
      mist: { fluid: 'air', particle: 'water', R: 100e-6, name: 'water mist in air' },
      bubbles: { fluid: 'air', particle: 'soapBubble', R: 1e-3, name: 'soap bubbles in air' },
      beads: { fluid: 'water', particle: 'polystyrene', R: 50e-6, name: 'polystyrene beads in water, rigid wall' }
    };
    var PATTERNS = {
      shell1: { x: M.modeX(0, 1), n: 8, name: 'One shell' },
      shell2: { x: M.modeX(0, 2), n: 8, name: 'Two shells' },
      shell3: { x: M.modeX(0, 3), n: 8, name: 'Three shells' },
      four: { x: M.modeX(0, 1) * 0.998, n: 4, name: 'Four clusters' },
      twelve: { x: M.modeX(3, 1), n: 4, name: 'Twelve clusters' },
      twentyfour: { x: M.modeX(4, 1), n: 4, name: 'Twenty-four clusters' }
    };
    var ORDER = ['shell1', 'shell2', 'shell3', 'four', 'twelve', 'twentyfour'];
    var CUBE = M.TETRA.concat(M.TETRA.map(function (v) { return v.map(function (u) { return -u; }); }));
    var SY = { 4: M.TETRA.map(M.ylmAt), 8: CUBE.map(M.ylmAt) };
    var state = { medium: 'mist', x: PATTERNS.shell1.x, n: 8, key: 'shell1', gravity: false, wave: true, view: 0, tour: 0, sound: false };

    function c() { return M.FLUIDS[MEDIA[state.medium].fluid].c; }
    function fOf(x) { return x * c() / (2 * Math.PI * A); }
    function xOf(f) { return f * 2 * Math.PI * A / c(); }
    function hz(f) { return Math.round(f).toLocaleString('en-US') + ' Hz'; }

    // ── scene ──
    var renderer;
    try { renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true }); }
    catch (e) { return recording(); }
    renderer.setClearColor(0x000000, 0);
    var scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(30, 1, 0.1, 30);
    camera.position.set(0, 0, 4.7);
    var world = new THREE.Group(); scene.add(world);
    // light adds to whatever is behind it; alpha 0 keeps the page's own background showing
    function light(o) { o.transparent = true; o.depthWrite = false; o.blending = THREE.CustomBlending; o.blendSrc = THREE.OneFactor; o.blendDst = THREE.OneFactor; return new THREE.ShaderMaterial(o); }
    var V = function (a) { return new THREE.Vector3(a[0], a[1], a[2]); };

    // the glass wall: bright at the rim, clear in the middle
    var glassV = 'varying vec3 vN; varying vec3 vP; void main(){ vN = normalize(normalMatrix*normal); vec4 q = modelViewMatrix*vec4(position,1.0); vP = q.xyz; gl_Position = projectionMatrix*q; }';
    scene.add(new THREE.Mesh(new THREE.SphereGeometry(1, 72, 48), light({
      vertexShader: glassV,
      fragmentShader: 'varying vec3 vN; varying vec3 vP; void main(){ float r = 1.0 - abs(dot(normalize(vN), normalize(-vP))); float top = 0.55 + 0.45*vN.y; vec3 col = mix(vec3(0.10,0.30,0.42), vec3(0.62,0.86,0.98), pow(r,4.0)); gl_FragColor = vec4(col*(pow(r,2.6)*0.7*top), 0.0); }'
    })));

    // speakers: a dark body with a cone facing the center
    var speakers = CUBE.map(function (v) {
      var g = new THREE.Group(), dir = V(v);
      var body = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.05, 0.035, 40), new THREE.MeshBasicMaterial({ color: 0x24324f, transparent: true, opacity: 0.55 }));
      var rim = new THREE.Mesh(new THREE.TorusGeometry(0.043, 0.005, 10, 48), new THREE.MeshBasicMaterial({ color: 0xffc64d }));
      var cone = new THREE.Mesh(new THREE.CircleGeometry(0.031, 40), new THREE.MeshBasicMaterial({ color: 0xffc64d, side: THREE.DoubleSide, transparent: true }));
      rim.rotation.x = Math.PI / 2; rim.position.y = -0.019; cone.rotation.x = Math.PI / 2; cone.position.y = -0.021;
      g.add(body, rim, cone); g.position.copy(dir).multiplyScalar(1.02);
      g.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir);
      world.add(g); return { rim: rim, cone: cone };
    });

    // the wave: a slice through two opposite pairs of speakers
    var WN = 160, wave = new Float32Array(WN * WN * 4);
    var waveTex = new THREE.DataTexture(wave, WN, WN, THREE.RGBAFormat, THREE.FloatType);
    waveTex.minFilter = waveTex.magFilter = THREE.NearestFilter;
    var waveMat = light({
      side: THREE.DoubleSide,
      uniforms: { tex: { value: waveTex }, ph: { value: 0 }, amt: { value: 1 }, face: { value: 1 } },
      vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
      // the texture is sampled by hand because not every phone can smooth float textures
      fragmentShader: 'uniform sampler2D tex; uniform float ph; uniform float amt; uniform float face; varying vec2 vU; const float N = ' + WN + '.0;' +
        'vec2 at(vec2 u){ vec2 q = u*N - 0.5; vec2 i = floor(q); vec2 f = q - i; vec2 a = texture2D(tex,(i+vec2(0.5,0.5))/N).rg; vec2 b = texture2D(tex,(i+vec2(1.5,0.5))/N).rg; vec2 c = texture2D(tex,(i+vec2(0.5,1.5))/N).rg; vec2 d = texture2D(tex,(i+vec2(1.5,1.5))/N).rg; return mix(mix(a,b,f.x), mix(c,d,f.x), f.y); }' +
        'void main(){ float r = length(vU*2.0-1.0); if (r > 0.995) discard; vec2 p = at(vU); float s = p.x*cos(ph) - p.y*sin(ph); float m = pow(min(abs(s),1.0), 0.62);' +
        'vec3 pos = mix(vec3(0.0,0.16,0.34), vec3(0.20,0.72,0.95), m); vec3 neg = mix(vec3(0.30,0.02,0.05), vec3(0.98,0.33,0.25), m); vec3 col = s > 0.0 ? pos : neg;' +
        'float edge = smoothstep(0.995,0.95,r); gl_FragColor = vec4(col*m*0.5*amt*face*edge, 0.0); }'
    });
    var slice = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), waveMat);
    slice.rotation.x = Math.PI / 2; world.add(slice);          // plane y = 0: local (u, v) is (x, z)

    // the same wave where it meets the far wall
    var wallGeo = new THREE.SphereGeometry(0.985, 96, 64), WC = wallGeo.attributes.position.count, wallP = new Float32Array(WC * 2);
    wallGeo.setAttribute('p', new THREE.BufferAttribute(wallP, 2));
    var wallMat = light({
      side: THREE.BackSide, uniforms: { ph: waveMat.uniforms.ph, amt: waveMat.uniforms.amt },
      vertexShader: 'attribute vec2 p; varying vec2 vP; void main(){ vP = p; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
      fragmentShader: 'uniform float ph; uniform float amt; varying vec2 vP; void main(){ float s = vP.x*cos(ph) - vP.y*sin(ph); float m = min(abs(s),1.0); vec3 col = s > 0.0 ? vec3(0.10,0.50,0.78) : vec3(0.80,0.22,0.17); gl_FragColor = vec4(col*m*0.42*amt, 0.0); }'
    });
    world.add(new THREE.Mesh(wallGeo, wallMat));

    // droplets
    var pos = new Float32Array(NP * 3), from = new Float32Array(NP * 3), to = new Float32Array(NP * 3), size = new Float32Array(NP), heat = new Float32Array(NP);
    for (var i = 0; i < NP; i++) size[i] = 0.6 + 0.9 * Math.pow(Math.random(), 3);
    var geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('size', new THREE.BufferAttribute(size, 1));
    geo.setAttribute('heat', new THREE.BufferAttribute(heat, 1));
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 2);
    var dropMat = new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      uniforms: { px: { value: 1 }, far: { value: 4.7 } },
      vertexShader: 'attribute float size; attribute float heat; uniform float px; uniform float far; varying vec3 vC; varying float vA;' +
        'void main(){ float r = length(position); vec3 inner = vec3(1.0,0.62,0.16); vec3 mid = vec3(1.0,0.93,0.72); vec3 outer = vec3(0.30,0.80,0.98);' +
        'vC = r < 0.56 ? mix(inner, mid, smoothstep(0.18,0.56,r)) : mix(mid, outer, smoothstep(0.56,0.84,r)); vC = mix(vC, vec3(1.0), heat*0.35);' +
        'vec4 q = modelViewMatrix*vec4(position,1.0); float front = smoothstep(-1.0, 1.0, q.z + far); vA = mix(0.28, 1.0, front); vC *= mix(0.62, 1.0, front);' +
        'gl_Position = projectionMatrix*q; gl_PointSize = px*size*(0.75+0.5*front)*far/(-q.z); }',
      fragmentShader: 'varying vec3 vC; varying float vA; void main(){ vec2 d = gl_PointCoord - 0.5; float r2 = dot(d,d)*4.0; if (r2 > 1.0) discard; float core = exp(-r2*11.0), glow = 0.10*exp(-r2*2.4)*(1.0-r2); float a = (core*0.85 + glow)*vA; gl_FragColor = vec4((vC + core*0.22)*a, a*0.8); }'
    });
    var drops = new THREE.Points(geo, dropMat); drops.renderOrder = 2; world.add(drops);

    // ── motion of the droplets ──
    var F = null, budget = null, mix = null, burst = 0, jitter = 0.006, SIDE = 0.02;
    function randomIn(a, o) {
      var x, y, z;
      do { x = Math.random() * 2 - 1; y = Math.random() * 2 - 1; z = Math.random() * 2 - 1; } while (x * x + y * y + z * z > 0.93);
      a[o] = x; a[o + 1] = y; a[o + 2] = z;
    }
    function pack() {                                   // force on one interleaved grid, for speed
      var n = F.Fx.length, m = new Float32Array(n * 3), inv = 1 / (F.maxF || 1);
      for (var i = 0; i < n; i++) { m[i * 3] = F.Fx[i] * inv; m[i * 3 + 1] = F.Fy[i] * inv; m[i * 3 + 2] = F.Fz[i] * inv; }
      mix = m;
    }
    // A nearly pure shell mode has no sideways force at all, so use its exact formula instead of the grid.
    var radial = null, RN = 512;
    function exact(con) {
      var top = F.shares[0]; radial = null;
      if (top.l !== 0 || top.n === 0 || top.share < 0.95) return;
      var U = function (r) { var a = M.jl(0, state.x * r), b = M.djl(0, state.x * r); return con.f1 * a * a - 1.5 * con.f2 * b * b; };
      var t = new Float32Array(RN + 2), m = 0, h = 1e-3;
      for (var i = 0; i < RN + 2; i++) { var r = Math.max(i / RN, h); t[i] = -(U(r + h) - U(r - h)) / (2 * h); if (i / RN > 0.12) m = Math.max(m, Math.abs(t[i])); }
      for (i = 0; i < RN + 2; i++) t[i] /= m; radial = t;
    }
    function step(times, count) {
      var N = F.N, N2 = N * N, ih = 1 / F.h, lim = N - 1.001, S = 0.0085, J = state.gravity ? 0.03 : jitter, gw = state.gravity ? Math.min(budget.ratio, 6) : 0;
      var down = gw ? new THREE.Vector3(0, -1, 0).applyQuaternion(world.quaternion.clone().invert()) : null, g = mix;
      for (var t = 0; t < times; t++) for (var i = 0; i < count; i++) {
        var o = i * 3, x = pos[o], y = pos[o + 1], z = pos[o + 2];
        var gx = (x + 1) * ih, gy = (y + 1) * ih, gz = (z + 1) * ih;
        gx = gx < 0 ? 0 : gx > lim ? lim : gx; gy = gy < 0 ? 0 : gy > lim ? lim : gy; gz = gz < 0 ? 0 : gz > lim ? lim : gz;
        var a = gx | 0, b = gy | 0, d = gz | 0, u = gx - a, v = gy - b, w = gz - d, k = (a + N * b + N2 * d) * 3, fx = 0, fy = 0, fz = 0;
        if (radial) {
          var r0 = Math.sqrt(x * x + y * y + z * z) + 1e-6, ri = r0 * RN | 0, fe = radial[ri] + (radial[ri + 1] - radial[ri]) * (r0 * RN - ri);
          fx = fe * x / r0; fy = fe * y / r0; fz = fe * z / r0;
        } else for (var e = 0; e < 8; e++) {
          var wt = (e & 1 ? u : 1 - u) * (e & 2 ? v : 1 - v) * (e & 4 ? w : 1 - w), q = k + ((e & 1) + (e & 2 ? N : 0) + (e & 4 ? N2 : 0)) * 3;
          fx += wt * g[q]; fy += wt * g[q + 1]; fz += wt * g[q + 2];
        }
        if (gw) { fx += down.x * gw; fy += down.y * gw; fz += down.z * gw; }
        var r = Math.sqrt(x * x + y * y + z * z) + 1e-6, rx = x / r, ry = y / r, rz = z / r, fr = fx * rx + fy * ry + fz * rz;
        var tx = fx - fr * rx, ty = fy - fr * ry, tz = fz - fr * rz, ft = Math.sqrt(tx * tx + ty * ty + tz * tz);
        var sr = Math.abs(fr) > 1e-9 ? S * Math.min(1.2, Math.pow(Math.abs(fr), 0.6)) / Math.abs(fr) : 0;
        var st = ft > SIDE ? S * Math.min(1.2, Math.pow(ft - SIDE, 0.7)) / ft : 0;
        heat[i] = heat[i] * 0.92 + 0.08 * Math.min(1, Math.abs(fr) + ft);
        x += sr * fr * rx + st * tx + (Math.random() - 0.5) * J; y += sr * fr * ry + st * ty + (Math.random() - 0.5) * J; z += sr * fr * rz + st * tz + (Math.random() - 0.5) * J;
        r = Math.sqrt(x * x + y * y + z * z);
        if (r > 0.97) { var c2 = 0.97 / r; x *= c2; y *= c2; z *= c2; }
        pos[o] = x; pos[o + 1] = y; pos[o + 2] = z;
      }
    }
    function disperse() {                               // let go, spread through the chamber, gather again
      from.set(pos); for (var i = 0; i < NP; i++) randomIn(to, i * 3); burst = 1;
      if (reduced) { pos.set(to); burst = 0; step(260, NP); geo.attributes.position.needsUpdate = true; }
    }

    // ── the field ──
    function compute(fine) {
      var md = MEDIA[state.medium], con = M.contrast(md.fluid, M.particleProps(md.particle, md.R, md.fluid)), q = [];
      for (var i = 0; i < state.n; i++) q.push({ re: 1, im: 0 });
      F = M.field({ X: state.x, Q: Q, q: q, sy: SY[state.n], f1: con.f1, f2: con.f2, N: fine ? 52 : 30 });
      budget = M.forceBudget({ fluid: md.fluid, particle: md.particle, R: md.R, f: fOf(state.x), p0: P0 });
      pack(); exact(con);
      jitter = F.shares[0].l === 0 && F.shares[0].share > 0.8 ? 0.007 : 0.021;
      // turn the phase so the field is as real as possible, then sample the slice
      var N = F.N, N2 = N * N, sr = 0, si = 0, i2, y0 = (N - 1) / 2, ja = Math.floor(y0), fy = y0 - ja, mx = 1 / (F.maxAbsP || 1);
      for (i2 = 0; i2 < F.pRe.length; i2 += 7) if (F.inside[i2]) { var re = F.pRe[i2], im = F.pIm[i2]; sr += re * re - im * im; si += 2 * re * im; }
      var ph = Math.atan2(si, sr) / 2, cp = Math.cos(ph) * mx, sp = Math.sin(ph) * mx;
      for (var b = 0; b < WN; b++) for (var a = 0; a < WN; a++) {
        var gx = Math.min(a / (WN - 1) * (N - 1), N - 1.001), gz = Math.min(b / (WN - 1) * (N - 1), N - 1.001), ia = gx | 0, ib = gz | 0, u = gx - ia, w = gz - ib, pr = 0, pi = 0;
        for (var e = 0; e < 8; e++) {
          var wt = (e & 1 ? u : 1 - u) * (e & 2 ? fy : 1 - fy) * (e & 4 ? w : 1 - w), id = ia + (e & 1) + N * (ja + (e & 2 ? 1 : 0)) + N2 * (ib + (e & 4 ? 1 : 0));
          pr += wt * F.pRe[id]; pi += wt * F.pIm[id];
        }
        var o = ((WN - 1 - b) * WN + a) * 4;
        wave[o] = pr * cp + pi * sp; wave[o + 1] = pi * cp - pr * sp; wave[o + 3] = 1;
      }
      waveTex.needsUpdate = true;
      var wp = wallGeo.attributes.position.array;
      for (var h = 0; h < WC; h++) {
        var hx = (wp[h * 3] + 1) / F.h, hy = (wp[h * 3 + 1] + 1) / F.h, hz2 = (wp[h * 3 + 2] + 1) / F.h, ka = Math.min(hx | 0, N - 2), kb = Math.min(hy | 0, N - 2), kc = Math.min(hz2 | 0, N - 2), qr = 0, qi = 0;
        for (e = 0; e < 8; e++) { wt = (e & 1 ? hx - ka : 1 - hx + ka) * (e & 2 ? hy - kb : 1 - hy + kb) * (e & 4 ? hz2 - kc : 1 - hz2 + kc); id = ka + (e & 1) + N * (kb + (e & 2 ? 1 : 0)) + N2 * (kc + (e & 4 ? 1 : 0)); qr += wt * F.pRe[id]; qi += wt * F.pIm[id]; }
        wallP[h * 2] = qr * cp + qi * sp; wallP[h * 2 + 1] = qi * cp - qr * sp;
      }
      wallGeo.attributes.p.needsUpdate = true;
      speakers.forEach(function (s, i) { var on = i < state.n; s.on = on; s.rim.material.color.setHex(on ? 0xffc64d : 0x3a4560); s.cone.material.color.setHex(on ? 0xffc64d : 0x232c40); if (!on) s.cone.material.opacity = 1; });
      words();
    }
    function words() {
      var p = state.key && PATTERNS[state.key], strong = F.shares.filter(function (s) { return s.share >= 0.05; }).slice(0, 2);
      title.textContent = state.gravity ? 'With Earth gravity' : p ? p.name : 'Between patterns';
      var modes = strong.map(function (s) { return (s.l === 0 ? (s.n === 0 ? 'uniform' : ['', 'one', 'two', 'three', 'four', 'five'][s.n] + '-shell mode') : 'l = ' + s.l + ' mode') + ' ' + Math.round(s.share * 100) + '%'; }).join(', ');
      detail.textContent = hz(fOf(state.x)) + ', ' + (state.n === 8 ? 'eight speakers' : 'four speakers') + ', ' + MEDIA[state.medium].name + '. Sound field: ' + modes + '.' +
        (state.gravity ? (budget.ratio > 1 ? ' At this loudness, gravity pulls more than ' + Math.max(1, Math.floor(budget.ratio)) + ' times as hard as the sound can push, so everything falls.' : ' Here the sound is strong enough to hold some of them.') : '');
      $('ch-freq-val').textContent = hz(fOf(state.x));
      canvas.setAttribute('aria-label', title.textContent + '. ' + detail.textContent + ' Drag, or use the arrow keys, to turn it.');
      if (osc) osc.frequency.setTargetAtTime(fOf(state.x), audio.currentTime, 0.05);
    }

    // ── controls ──
    var freq = $('ch-freq'), chips = Array.prototype.slice.call(document.querySelectorAll('.ch-preset'));
    function sync() {
      freq.min = Math.round(fOf(2)); freq.max = Math.round(fOf(11.5)); freq.step = 1; freq.value = fOf(state.x);
      var lo = +freq.min, hi = +freq.max;
      freq.style.setProperty('--fill', ((fOf(state.x) - lo) / (hi - lo) * 100) + '%');
      chips.forEach(function (b) { var k = b.getAttribute('data-preset'), on = k === state.key; b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.querySelector('.ch-hz').textContent = hz(fOf(PATTERNS[k].x)); });
      document.querySelectorAll('[data-drive]').forEach(function (b) { b.setAttribute('aria-pressed', +b.getAttribute('data-drive') === state.n ? 'true' : 'false'); });
      var marks = $('ch-marks'); marks.innerHTML = '';
      [[0, 1], [4, 1], [0, 2], [0, 3]].forEach(function (m) { var e = document.createElement('i'); e.style.left = ((fOf(M.modeX(m[0], m[1])) - lo) / (hi - lo) * 100) + '%'; marks.appendChild(e); });
    }
    function show(key) { var p = PATTERNS[key]; state.key = key; state.x = p.x; state.n = p.n; sync(); compute(true); disperse(); }
    function stopTour() { if (state.tour) { clearTimeout(state.tour); state.tour = 0; $('ch-tour').setAttribute('aria-pressed', 'false'); $('ch-tour').textContent = 'Play all six'; } }
    function tour(i) { show(ORDER[i % 6]); state.tour = setTimeout(function () { if (visible()) tour(i + 1); else stopTour(); }, 8000); }
    chips.forEach(function (b) { b.addEventListener('click', function () { stopTour(); show(b.getAttribute('data-preset')); }); });
    $('ch-tour').addEventListener('click', function () { if (state.tour) return stopTour(); this.setAttribute('aria-pressed', 'true'); this.textContent = 'Stop'; tour(Math.max(0, ORDER.indexOf(state.key)) + 1); });
    var pend = 0;
    freq.addEventListener('input', function () {
      stopTour(); state.x = xOf(+freq.value); state.key = null;
      if (!pend) pend = requestAnimationFrame(function () { pend = 0; compute(false); freq.style.setProperty('--fill', ((freq.value - freq.min) / (freq.max - freq.min) * 100) + '%'); chips.forEach(function (b) { b.classList.remove('is-on'); b.setAttribute('aria-pressed', 'false'); }); });
    });
    freq.addEventListener('change', function () { compute(true); });
    document.querySelectorAll('[data-drive]').forEach(function (b) { b.addEventListener('click', function () { stopTour(); state.n = +b.getAttribute('data-drive'); state.key = null; ORDER.forEach(function (k) { if (PATTERNS[k].n === state.n && Math.abs(PATTERNS[k].x - state.x) < 1e-4) state.key = k; }); sync(); compute(true); disperse(); }); });
    $('ch-medium').addEventListener('change', function (e) { stopTour(); state.medium = e.target.value; sync(); compute(true); disperse(); });
    $('ch-gravity').addEventListener('change', function (e) { stopTour(); state.gravity = e.target.checked; words(); if (!state.gravity) disperse(); else if (reduced) { step(260, NP); geo.attributes.position.needsUpdate = true; } });
    $('ch-wave').addEventListener('change', function (e) { state.wave = e.target.checked; });
    $('ch-scatter').addEventListener('click', disperse);

    // the tone itself, quiet, only when asked for
    var audio = null, osc = null, gain = null;
    function sound(on) {
      state.sound = on; $('ch-sound').setAttribute('aria-pressed', on ? 'true' : 'false'); $('ch-sound').textContent = on ? 'Stop the tone' : 'Hear the tone';
      if (on) {
        audio = audio || new (window.AudioContext || window.webkitAudioContext)(); audio.resume();
        osc = audio.createOscillator(); gain = audio.createGain(); osc.frequency.value = fOf(state.x);
        gain.gain.value = 0; gain.gain.setTargetAtTime(0.035, audio.currentTime, 0.12); osc.connect(gain); gain.connect(audio.destination); osc.start();
      } else if (osc) { gain.gain.setTargetAtTime(0, audio.currentTime, 0.06); osc.stop(audio.currentTime + 0.4); osc = null; }
    }
    if (window.AudioContext || window.webkitAudioContext) $('ch-sound').addEventListener('click', function () { sound(!state.sound); }); else $('ch-sound').hidden = true;

    // ── turning it ──
    var axisFace = V(M.TETRA[0]).add(V(M.TETRA[1])).normalize(), axisCorner = V(M.TETRA[0]), axisUp = V(M.TETRA[0]).add(V(M.TETRA[2])).normalize(), Zc = new THREE.Vector3(0, 0, 1);
    function upright(z, up) { var x = new THREE.Vector3().crossVectors(up, z).normalize(), y = new THREE.Vector3().crossVectors(z, x); return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)).invert(); }
    var free = new THREE.Quaternion().setFromEuler(new THREE.Euler(-1.25, 0.0, 0.0)).premultiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), 0.62));
    world.quaternion.copy(free);
    var goal = null, VIEWS = ['Line up the pattern', 'Try the other axis', 'Turn freely'];
    function setView(v) {
      state.view = v; $('ch-view').textContent = VIEWS[v];
      goal = v ? upright(v === 1 ? axisFace : axisCorner, v === 1 ? axisUp : V(M.TETRA[1])) : null;
      if (goal && reduced) { world.quaternion.copy(goal); goal = null; }
    }
    $('ch-view').addEventListener('click', function () { setView((state.view + 1) % 3); });
    var AX = new THREE.Vector3(1, 0, 0), AY = new THREE.Vector3(0, 1, 0), tq = new THREE.Quaternion();
    function turn(dx, dy) { world.quaternion.premultiply(tq.setFromAxisAngle(AY, dx)).premultiply(tq.setFromAxisAngle(AX, dy)); goal = null; if (state.view) { state.view = 0; $('ch-view').textContent = VIEWS[0]; } }
    var drag = null;
    canvas.addEventListener('pointerdown', function (e) { drag = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); });
    canvas.addEventListener('pointermove', function (e) { if (!drag) return; turn((e.clientX - drag[0]) * 0.007, (e.clientY - drag[1]) * 0.007); drag = [e.clientX, e.clientY]; });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (n) { canvas.addEventListener(n, function () { drag = null; }); });
    canvas.addEventListener('keydown', function (e) { var k = { ArrowLeft: [-0.12, 0], ArrowRight: [0.12, 0], ArrowUp: [0, -0.12], ArrowDown: [0, 0.12] }[e.key]; if (k) { e.preventDefault(); turn(k[0], k[1]); } });

    var panel = $('ch-panel'), full = $('ch-full');
    if (panel.requestFullscreen) full.addEventListener('click', function () { if (document.fullscreenElement) document.exitFullscreen(); else panel.requestFullscreen(); }); else full.hidden = true;
    document.addEventListener('fullscreenchange', function () { full.textContent = document.fullscreenElement === panel ? 'Exit full screen' : 'Full screen'; resize(); });

    function resize() {
      var r = canvas.getBoundingClientRect(); if (!r.width) return;
      var dpr = Math.min(window.devicePixelRatio || 1, 2); renderer.setPixelRatio(dpr); renderer.setSize(r.width, r.height, false);
      camera.aspect = r.width / r.height;
      // the sphere always fits, with room for the caption on wide screens
      box = Math.min(r.height, r.width) * dpr; lens();
    }
    // a long lens when the pattern is lined up, so front and back fall on top of each other
    var box = 500, fov = 30;
    function lens() {
      var dist = 1.12 / Math.sin(fov / 2 * Math.PI / 180) * Math.max(1, 1 / camera.aspect);
      camera.fov = fov; camera.position.z = dist; camera.near = Math.max(0.1, dist - 3); camera.far = dist + 3; camera.updateProjectionMatrix();
      dropMat.uniforms.far.value = dist; dropMat.uniforms.px.value = box * 0.0165;
    }
    if (window.ResizeObserver) new ResizeObserver(resize).observe(stage); else window.addEventListener('resize', resize);
    function visible() { if (!acc.classList.contains('active') || document.hidden) return false; var r = stage.getBoundingClientRect(); return r.height > 0 && r.bottom > 0 && r.top < window.innerHeight; }

    var nrm = new THREE.Vector3(), last = 0, clock = 0, slow = 0, active = NP;
    function frame(now) {
      requestAnimationFrame(frame);
      if (!visible()) { if (state.sound) sound(false); last = 0; return; }
      var dt = last ? Math.max(0, Math.min(0.05, (now - last) / 1000)) : 0.016;
      if (last && now - last > 40) slow++; else if (slow > 0) slow--;       // a slow machine draws fewer droplets
      if (slow > 45 && active > 4000) { active = Math.round(active * 0.75); geo.setDrawRange(0, active); slow = 0; }
      last = now; clock += dt;
      if (burst > 0) {
        burst = Math.max(0, burst - dt / 0.8); var e = 1 - burst; e = e * e * (3 - 2 * e);
        for (var i = 0; i < NP * 3; i++) pos[i] = from[i] + (to[i] - from[i]) * e;
      } else if (!reduced) step(2, active);
      geo.attributes.position.needsUpdate = true; geo.attributes.heat.needsUpdate = true;
      waveMat.uniforms.ph.value = reduced ? 0 : clock * 2.6;
      var want = state.wave && !state.gravity ? 1 : 0; waveMat.uniforms.amt.value += (want - waveMat.uniforms.amt.value) * Math.min(1, dt * 5);
      if (!reduced) speakers.forEach(function (s) { if (s.on) { s.cone.material.transparent = true; s.cone.material.opacity = 0.62 + 0.38 * Math.cos(clock * 2.6); } });
      var wantFov = state.view ? 5 : 30; if (Math.abs(fov - wantFov) > 0.02) { fov += (wantFov - fov) * (reduced ? 1 : Math.min(1, dt * 3)); lens(); }
      if (goal) { world.quaternion.slerp(goal, Math.min(1, dt * 3.2)); if (world.quaternion.angleTo(goal) < 0.002) goal = null; }
      else if (!drag && !reduced) world.quaternion.premultiply(tq.setFromAxisAngle(state.view ? Zc : AY, dt * (state.view ? 0.05 : 0.14)));
      // seen edge-on the slice is only a line, so let it go
      nrm.set(0, 1, 0).applyQuaternion(world.quaternion); waveMat.uniforms.face.value = Math.min(1, Math.max(0, (Math.abs(nrm.z) - 0.04) * 6));
      renderer.render(scene, camera);
    }

    for (var j = 0; j < NP; j++) randomIn(pos, j * 3);
    resize(); setView(0); sync(); compute(true); step(110, NP); requestAnimationFrame(frame);
    window._chamber = { state: state, show: show, setView: setView, step: function (n) { step(n, NP); geo.attributes.position.needsUpdate = true; } };
  };
})();
