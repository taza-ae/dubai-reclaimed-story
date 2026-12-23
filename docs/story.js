/* The coast Dubai built: the map and the scroll. No library, no outside requests.
   Source: Taza (https://taza.ae), dubai-reclaimed-story. Code: MIT. */
(function () {
  'use strict';
  var D = document, W = window, root = D.documentElement;
  var still = W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var base = (D.currentScript && D.currentScript.getAttribute('data-base')) || '';

  /* ---------- look ---------- */
  var SEA = '#061826', LAND = '#1c3a47', SHORE = '#6f909b', INK = '#eef4f2', SOFT = '#a9bcc2';
  var FRESH = [233, 255, 248], SETTLED = [88, 187, 168];
  /* year of birth -> colour: blue for the early 2000s, cream around 2010, orange for the newest */
  var RAMP = [[2002, [58, 134, 200]], [2005, [53, 181, 165]], [2008, [143, 224, 176]], [2011, [243, 233, 189]],
    [2018, [247, 173, 99]], [2026, [242, 96, 60]]];
  var SAT_YEARS = [1984, 1990, 2000, 2010, 2020, 2026];
  /* views, metres east and south of the picture's top-left corner: [west, north, east, south] */
  var VIEW = {
    all: [2500, 300, 52500, 47800], palm: [20600, 22900, 30800, 31300], pja: [4600, 32300, 17800, 45600],
    north: [21500, -800, 49800, 21800], sat: [9110, 3054, 60124, 47802]
  };
  var SAT = VIEW.sat;
  /* names: where (metres), on which view, which side the text grows to */
  var LABELS = [
    { t: 'Palm Jumeirah', z: 'palm-jumeirah', x: 21600, y: 24300, on: 'all', a: 'r' },
    { t: 'Palm Jebel Ali', z: 'palm-jebel-ali', x: 11200, y: 32400, on: 'all', a: 'c' },
    { t: 'The World', z: 'the-world', x: 23600, y: 12600, on: 'all', a: 'r' },
    { t: 'The World', z: 'the-world', x: 27900, y: 9900, on: 'north', a: 'c' },
    { t: 'Dubai Islands', z: 'dubai-islands', x: 38300, y: 3000, on: 'all north', a: 'r' },
    { t: 'Jebel Ali port', x: 22400, y: 38600, on: 'all', a: 'l', dim: 1 },
    { t: 'Dubai Creek', x: 46800, y: 13600, on: 'all north', a: 'l', dim: 1 },
    { t: 'Arabian Gulf', x: 12500, y: 19400, on: 'all', a: 'c', sea: 1 },
    { t: 'Port Rashid', x: 43200, y: 9000, on: 'north', a: 'l', dim: 1 },
    { t: 'Dubai Water Canal', x: 37600, y: 20200, on: 'north', a: 'l', dim: 1 },
    { t: 'Trunk', x: 26900, y: 29100, on: 'palm', a: 'l', dim: 1 },
    { t: 'Crescent breakwater', x: 25300, y: 23700, on: 'palm', a: 'c', dim: 1 },
    { t: 'Dubai Harbour', x: 27500, y: 30900, on: 'palm', a: 'l', dim: 1 },
    { t: 'Bluewaters', x: 23900, y: 30600, on: 'palm', a: 'r', dim: 1 },
    { t: 'Jebel Ali port', x: 17500, y: 35700, on: 'pja', a: 'r', dim: 1 },
    { t: 'Crescent', x: 10900, y: 33900, on: 'pja', a: 'c', dim: 1 }
  ];

  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function ease(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  function mix(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
  function css(c) { return 'rgb(' + Math.round(c[0]) + ',' + Math.round(c[1]) + ',' + Math.round(c[2]) + ')'; }
  function ring(y) {
    if (y <= RAMP[0][0]) return RAMP[0][1];
    for (var i = 1; i < RAMP.length; i++) if (y <= RAMP[i][0]) return mix(RAMP[i - 1][1], RAMP[i][1], (y - RAMP[i - 1][0]) / (RAMP[i][0] - RAMP[i - 1][0]));
    return RAMP[RAMP.length - 1][1];
  }

  /* ---------- data ---------- */
  var coast = null, story = null, paths = null, waiting = [];
  function path(rings) {
    var p = new Path2D();
    for (var i = 0; i < rings.length; i++) {
      var r = rings[i], n = r.length / 2, xs = new Array(n), ys = new Array(n), x = r[0], y = r[1], j;
      xs[0] = x; ys[0] = y;
      for (j = 1; j < n; j++) { x += r[2 * j]; y += r[2 * j + 1]; xs[j] = x; ys[j] = y; }
      /* the 10 m pixels of the source leave small steps; a curve through the middle of each edge takes them out */
      p.moveTo((xs[n - 1] + xs[0]) / 2, (ys[n - 1] + ys[0]) / 2);
      for (j = 0; j < n; j++) { var k = (j + 1) % n; p.quadraticCurveTo(xs[j], ys[j], (xs[j] + xs[k]) / 2, (ys[j] + ys[k]) / 2); }
      p.closePath();
    }
    return p;
  }
  function load() {
    return Promise.all([fetch(base + 'data/coast.json').then(function (r) { return r.json(); }),
      fetch(base + 'data/story.json').then(function (r) { return r.json(); })]).then(function (a) {
      coast = a[0]; story = a[1];
      paths = { land: path(coast.land_1984), gain: {}, loss: {} };
      coast.years.forEach(function (y) {
        if (coast.gain[y]) paths.gain[y] = path(coast.gain[y]);
        if (coast.loss[y]) paths.loss[y] = path(coast.loss[y]);
      });
      waiting.forEach(function (f) { f(); }); waiting = [];
    });
  }
  /* the figure of the year on display, exactly as in the table: never a value between two years */
  function added(zone, year) {
    var ys = story.years, v = story.added[zone || 'all'], i = ys.indexOf(shownYear(year));
    return v[i < 0 ? (year < ys[0] ? 0 : v.length - 1) : i];
  }
  function shownYear(y) { var r = Math.round(y); return r === 1985 ? (y < 1985 ? 1984 : 1986) : r; }

  /* ---------- pictures from space, loaded only when the reader gets near them ---------- */
  var sat = {}, satAsked = false;
  function askSat(redraw) {
    if (satAsked) return; satAsked = true;
    SAT_YEARS.forEach(function (y) { var im = new Image(); im.decoding = 'async'; im.onload = function () { sat[y] = im; redraw(); }; im.src = base + 'img/space/' + y + '.webp'; });
    var g = new Image(); g.onload = function () { sat.green = g; redraw(); }; g.src = base + 'img/space/green-2026.png';
  }

  /* ---------- one map on one canvas ---------- */
  function Map(canvas) {
    var ctx = canvas.getContext('2d'), w = 0, h = 0, dpr = 1;
    function size() {
      var r = canvas.getBoundingClientRect();
      dpr = Math.min(W.devicePixelRatio || 1, 2);
      w = r.width; h = r.height;
      canvas.width = Math.max(1, Math.round(w * dpr)); canvas.height = Math.max(1, Math.round(h * dpr));
    }
    /* s: cx, cy, span (metres, the longer side of what must fit), aspect of the box, year, rings 0-1, sat (index), satA, green,
       pad {l,t,r,b} in px, view name for labels, zone */
    function draw(s) {
      if (!w) size();
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalAlpha = 1;
      ctx.fillStyle = SEA; ctx.fillRect(0, 0, w, h);
      if (!paths) return;
      var pad = s.pad, pw = Math.max(40, w - pad.l - pad.r), ph = Math.max(40, h - pad.t - pad.b);
      var k = Math.min(pw / s.bw, ph / s.bh);
      var ox = pad.l + pw / 2 - s.cx * k, oy = pad.t + ph / 2 - s.cy * k, q = coast.unit_m, u = k * q;
      ctx.setTransform(dpr * u, 0, 0, dpr * u, dpr * ox, dpr * oy);
      ctx.lineJoin = 'round';
      var hair = 0.9 / u, vec = 1 - s.satA;

      if (vec > 0.01) {
        ctx.globalAlpha = 1;
        ctx.fillStyle = LAND; ctx.fill(paths.land, 'evenodd');
        ctx.strokeStyle = LAND; ctx.lineWidth = hair; ctx.stroke(paths.land);
        var ys = coast.years;
        for (var i = 1; i < ys.length; i++) {
          var y = ys[i], a = clamp(s.year - ys[i - 1], 0, ys[i] - ys[i - 1]) / (ys[i] - ys[i - 1]);
          if (a <= 0) break;
          if (paths.loss[y]) { ctx.globalAlpha = a; ctx.fillStyle = SEA; ctx.fill(paths.loss[y], 'evenodd'); }
          if (paths.gain[y]) {
            var film = mix(FRESH, SETTLED, clamp((s.year - y) / 3, 0, 1));
            var c = css(s.rings > 0 ? mix(film, ring(y), s.rings) : film);
            ctx.globalAlpha = a; ctx.fillStyle = c; ctx.fill(paths.gain[y], 'evenodd');
            ctx.strokeStyle = c; ctx.lineWidth = hair; ctx.stroke(paths.gain[y]);
          }
        }
        ctx.globalAlpha = 0.55 + 0.35 * s.rings; ctx.strokeStyle = SHORE; ctx.lineWidth = 0.8 / u; ctx.stroke(paths.land);
        /* the picture ends in the desert and at the borders: let the land fade out there instead of ending in a cut */
        var Wm = coast.width_m / q, Hm = coast.height_m / q, fe = 6500 / q, fs = 5200 / q, fn = 1800 / q, o = 4 / u, g;
        ctx.globalAlpha = 1;
        g = ctx.createLinearGradient(Wm - fe, 0, Wm, 0); g.addColorStop(0, 'rgba(6,24,38,0)'); g.addColorStop(0.5, 'rgba(6,24,38,.55)'); g.addColorStop(1, SEA);
        ctx.fillStyle = g; ctx.fillRect(Wm - fe, -o, fe + o, Hm + 2 * o);
        g = ctx.createLinearGradient(0, Hm - fs, 0, Hm); g.addColorStop(0, 'rgba(6,24,38,0)'); g.addColorStop(0.5, 'rgba(6,24,38,.55)'); g.addColorStop(1, SEA);
        ctx.fillStyle = g; ctx.fillRect(-o, Hm - fs, Wm + 2 * o, fs + o);
        g = ctx.createLinearGradient(0, 0, 0, fn); g.addColorStop(0, SEA); g.addColorStop(1, 'rgba(6,24,38,0)');
        ctx.fillStyle = g; ctx.fillRect(-o, -o, Wm + 2 * o, fn + o);
        ctx.fillStyle = SEA; ctx.fillRect(-o, -o, o, Hm + 2 * o);
      }
      if (s.satA > 0.01) {
        var i0 = clamp(Math.floor(s.sat), 0, SAT_YEARS.length - 1), i1 = Math.min(i0 + 1, SAT_YEARS.length - 1), fr = s.sat - i0;
        var x = SAT[0] / q, yy = SAT[1] / q, sw = (SAT[2] - SAT[0]) / q, sh = (SAT[3] - SAT[1]) / q;
        ctx.save();
        rounded(ctx, x, yy, sw, sh, 14 / u); ctx.clip();
        ctx.imageSmoothingQuality = 'high';
        if (sat[SAT_YEARS[i0]]) { ctx.globalAlpha = s.satA; ctx.drawImage(sat[SAT_YEARS[i0]], x, yy, sw, sh); }
        if (fr > 0.01 && sat[SAT_YEARS[i1]]) { ctx.globalAlpha = s.satA * fr; ctx.drawImage(sat[SAT_YEARS[i1]], x, yy, sw, sh); }
        if (s.green > 0.01 && sat.green) { ctx.globalAlpha = s.satA * s.green; ctx.drawImage(sat.green, x, yy, sw, sh); }
        ctx.restore();
      }

      /* names */
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      if (s.labels > 0.01 && vec > 0.5) {
        var small = w < 600;
        ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
        for (var n = 0; n < LABELS.length; n++) {
          var L = LABELS[n];
          if ((' ' + L.on + ' ').indexOf(' ' + s.view + ' ') < 0) continue;
          if (small && L.dim && s.view === 'all') continue;
          var px = ox + L.x * k, py = oy + L.y * k;
          if (px < 8 || px > w - 8 || py < 8 || py > h - 8) continue;
          ctx.globalAlpha = s.labels * (L.sea ? 0.5 : L.dim ? 0.8 : 1);
          ctx.textAlign = L.a === 'l' ? 'left' : L.a === 'r' ? 'right' : 'center';
          ctx.font = (L.sea ? 'italic 400 ' : '600 ') + (small ? 12 : 14) + 'px Plex, system-ui, sans-serif';
          ctx.lineWidth = 4; ctx.strokeStyle = SEA; ctx.fillStyle = L.sea ? SOFT : INK;
          var txt = L.sea ? L.t.toUpperCase().split('').join('\u200a') : L.t;
          ctx.strokeText(txt, px, py); ctx.fillText(txt, px, py);
          if (L.z && s.numbers > 0.01) {
            var val = added(L.z, s.year);
            if (val >= 0.05) {
              ctx.globalAlpha = s.labels * s.numbers;
              ctx.font = '400 ' + (small ? 11.5 : 13) + 'px Plex, system-ui, sans-serif'; ctx.fillStyle = SOFT;
              var sub = '+' + val.toFixed(1) + ' km\u00b2';
              ctx.strokeText(sub, px, py + (small ? 15 : 17)); ctx.fillText(sub, px, py + (small ? 15 : 17));
            }
          }
        }
      }
      ctx.globalAlpha = 1;
    }
    return { draw: draw, size: size, canvas: canvas };
  }
  function rounded(ctx, x, y, w, h, r) {
    ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
  }
  function boxState(name) { var b = VIEW[name]; return { cx: (b[0] + b[2]) / 2, cy: (b[1] + b[3]) / 2, bw: b[2] - b[0], bh: b[3] - b[1] }; }

  /* ---------- the opening: the film on a loop ---------- */
  function hero() {
    var c = D.getElementById('hero-map'); if (!c) return;
    var m = Map(c), yEl = D.getElementById('hero-year'), kEl = D.getElementById('hero-km'), by = D.querySelector('.hero .by'), hud = D.querySelector('.hero-hud'), t0 = 0, on = false, raf = 0;
    var b = boxState('all');
    function pad() {
      var r = c.getBoundingClientRect();
      if (r.width >= 860) return { l: r.width * 0.42, r: 30, t: 70, b: 50 };
      /* narrow screens: the drawing starts under the last line of text, however tall the text is */
      var top = by ? by.getBoundingClientRect().bottom - r.top + 22 : r.height * 0.5;
      if (hud) hud.style.top = Math.round(top - 6) + 'px';
      return { l: 6, r: 6, t: top, b: 62 };
    }
    function frame(now) {
      if (!t0) t0 = now;
      var t = ((now - t0) / 1000) % 14, year, rings = 0;
      if (t < 1.2) year = 1984; else if (t < 8.2) year = 1984 + 42 * ease((t - 1.2) / 7); else { year = 2026; rings = clamp((t - 8.6) / 1.2, 0, 1) * clamp((13.6 - t) / 0.5, 0, 1); }
      if (still) { year = 2026; rings = 1; }
      m.draw({ cx: b.cx, cy: b.cy, bw: b.bw, bh: b.bh, year: year, rings: rings, sat: 0, satA: 0, green: 0, labels: 0, numbers: 0, view: 'all', pad: pad() });
      if (yEl) yEl.textContent = shownYear(year);
      if (kEl && story) kEl.textContent = (added('all', year) < 0.5 ? '0' : '+' + Math.round(added('all', year)));
      if (on && !still) raf = requestAnimationFrame(frame);
    }
    function start() { if (!on) { on = true; raf = requestAnimationFrame(frame); } }
    function stop() { on = false; cancelAnimationFrame(raf); }
    if ('IntersectionObserver' in W) new IntersectionObserver(function (e) { e[0].isIntersecting ? start() : stop(); }).observe(c); else start();
    W.addEventListener('resize', function () { m.size(); if (!on || still) requestAnimationFrame(frame); });
    return { redraw: function () { m.size(); if (!on || still) requestAnimationFrame(frame); } };
  }

  /* ---------- the story: steps drive the map ---------- */
  var STEP = {
    shore: { view: 'all', y: [1984, 1984], labels: 1 },
    quiet: { view: 'all', y: [1984, 2001], labels: 1 },
    boom: { view: 'all', y: [2001, 2010], labels: 1, numbers: 1 },
    rings: { view: 'all', y: [2010, 2026], rings: 1, labels: 1, numbers: 1, legend: 1 },
    four: { view: 'all', y: [2026, 2026], rings: 1, labels: 1, numbers: 1, legend: 1 },
    'palm-rise': { view: 'palm', y: [2000, 2008], zone: 'palm-jumeirah', labels: 1 },
    'palm-size': { view: 'palm', y: [2026, 2026], zone: 'palm-jumeirah', rings: 1, labels: 1, legend: 1 },
    'pja-rise': { view: 'pja', y: [2001, 2010], zone: 'palm-jebel-ali', labels: 1 },
    'pja-sleep': { view: 'pja', y: [2010, 2026], zone: 'palm-jebel-ali', labels: 1 },
    north: { view: 'north', y: [2026, 2026], rings: 1, labels: 1, numbers: 1, legend: 1 },
    inland: { view: 'sat', y: [2026, 2026], sat: [0, 5], satA: 1 },
    roofs: { view: 'sat', y: [2026, 2026], sat: [5, 5], satA: 1 },
    green: { view: 'sat', y: [2026, 2026], sat: [5, 5], satA: 1, green: 1 }
  };
  function scrolly() {
    var stage = D.getElementById('stage'), c = D.getElementById('map'); if (!stage || !c) return;
    var m = Map(c), steps = [].slice.call(D.querySelectorAll('.step[data-step]'));
    var hud = D.getElementById('hud'), yEl = D.getElementById('hud-year'), kEl = D.getElementById('hud-km'), nEl = D.getElementById('hud-note'),
      spark = D.getElementById('spark'), dot = D.getElementById('spark-dot'), line = D.getElementById('spark-line'), legend = D.getElementById('legend');
    var cur = null, tgt = null, raf = 0, last = '';
    function pad() {
      var r = c.getBoundingClientRect();
      if (r.width < 860) return { l: 10, r: 10, t: 132, b: Math.round(r.height * 0.40) };
      return { l: Math.min(560, r.width * 0.42), r: 40, t: 140, b: 56 };
    }
    function target() {
      var vh = W.innerHeight, at = vh * 0.58, act = steps[0], p = 0;
      for (var i = 0; i < steps.length; i++) {
        var r = steps[i].getBoundingClientRect();
        if (r.top < at) { act = steps[i]; p = clamp((at - r.top) / Math.max(1, r.height), 0, 1); }
      }
      var id = act.getAttribute('data-step'), s = STEP[id], b = boxState(s.view), pp = ease(clamp((p - 0.1) / 0.66, 0, 1));
      if (still) pp = 1;
      if (id !== last) { last = id; steps.forEach(function (el) { el.classList.toggle('on', el === act); }); }
      if (s.view === 'sat' || id === 'north') askSat(kick);
      return {
        id: id, view: s.view, zone: s.zone || 'all', cx: b.cx, cy: b.cy, bw: b.bw, bh: b.bh,
        year: s.y[0] + (s.y[1] - s.y[0]) * pp, rings: s.rings || 0, satA: s.satA || 0,
        sat: s.sat ? s.sat[0] + (s.sat[1] - s.sat[0]) * pp : 0, green: s.green || 0, labels: s.labels || 0, numbers: s.numbers || 0, legend: s.legend || 0
      };
    }
    var KEYS = ['cx', 'cy', 'bw', 'bh', 'rings', 'satA', 'green', 'labels', 'numbers'];
    function tick() {
      raf = 0;
      if (!tgt) tgt = target();
      if (!cur || still) { cur = {}; for (var k in tgt) cur[k] = tgt[k]; }
      var moving = false;
      KEYS.forEach(function (k) {
        var d = tgt[k] - cur[k];
        if (Math.abs(d) > Math.abs(tgt[k]) * 0.0005 + 0.002) { cur[k] += d * 0.14; moving = true; } else cur[k] = tgt[k];
      });
      ['year', 'sat'].forEach(function (k) { var d = tgt[k] - cur[k]; if (Math.abs(d) > 0.01) { cur[k] += d * 0.3; moving = true; } else cur[k] = tgt[k]; });
      cur.view = tgt.view; cur.zone = tgt.zone; cur.id = tgt.id; cur.pad = pad();
      m.draw(cur);
      paint();
      if (moving) raf = requestAnimationFrame(tick);
    }
    function kick() { tgt = target(); if (!raf) raf = requestAnimationFrame(tick); }
    function paint() {
      if (!story) return;
      var space = cur.satA > 0.5, y = space ? SAT_YEARS[clamp(Math.round(cur.sat), 0, 5)] : shownYear(cur.year);
      yEl.textContent = y;
      hud.classList.toggle('space', space);
      legend.classList.toggle('show', tgt.legend > 0 && !space);
      if (space) { nEl.textContent = tgt.id === 'green' ? 'Landsat, true colour, with dry-season green' : 'Landsat, true colour'; return; }
      var v = added(cur.zone, cur.year);
      kEl.textContent = (Math.abs(v) < 0.05 ? '0.0' : (v > 0 ? '+' : '\u2212') + Math.abs(v).toFixed(1)) + ' km\u00b2';
      nEl.textContent = (cur.zone === 'all' ? 'whole coast' : story.zone_names[cur.zone]) + ' since 1984, Landsat';
      if (spark.getAttribute('data-zone') !== cur.zone) {
        var ys = story.years, s = story.added[cur.zone], mx = Math.max.apply(null, s), pts = [];
        for (var i = 0; i < ys.length; i++) pts.push(((ys[i] - 1984) / 42 * 200).toFixed(1) + ',' + (38 - Math.max(0, s[i]) / mx * 34).toFixed(1));
        line.setAttribute('points', pts.join(' ')); spark.setAttribute('data-zone', cur.zone); spark.setAttribute('data-max', mx);
      }
      dot.setAttribute('cx', ((clamp(cur.year, 1984, 2026) - 1984) / 42 * 200).toFixed(1));
      dot.setAttribute('cy', (38 - Math.max(0, v) / (+spark.getAttribute('data-max')) * 34).toFixed(1));
    }
    W.addEventListener('scroll', kick, { passive: true });
    W.addEventListener('resize', function () { m.size(); kick(); });
    m.size(); kick();
    W.TazaCoast.settle = function () { tgt = target(); cur = null; var k = still; still = true; tick(); still = k; };
    return { kick: function () { m.size(); kick(); } };
  }

  /* ---------- small things ---------- */
  function copyButtons() {
    [].forEach.call(D.querySelectorAll('[data-copy]'), function (b) {
      b.addEventListener('click', function () {
        var el = D.getElementById(b.getAttribute('data-copy')), text = el.textContent;
        function done() { var o = b.textContent; b.textContent = 'Copied'; setTimeout(function () { b.textContent = o; }, 1600); }
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { });
        else { var r = D.createRange(); r.selectNodeContents(el); var s = W.getSelection(); s.removeAllRanges(); s.addRange(r); try { D.execCommand('copy'); done(); } catch (e) { } }
      });
    });
  }

  if (!W.Path2D || !W.fetch || !W.Promise) return;   /* the page stays as text with pictures */
  root.classList.remove('no-js'); root.classList.add('js');
  W.TazaCoast = { Map: Map, load: load, boxState: boxState, added: added, shownYear: shownYear, ease: ease, clamp: clamp, VIEW: VIEW, askSat: askSat };
  if (root.hasAttribute('data-own')) return;           /* the film and embed pages drive the map themselves */
  var h, s;
  function go() { h = hero(); s = scrolly(); copyButtons(); }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', go); else go();
  load().then(function () {
    if (h) h.redraw(); if (s) s.kick();
    if (D.fonts && D.fonts.ready) D.fonts.ready.then(function () { if (s) s.kick(); });
  }, function () { root.classList.remove('js'); root.classList.add('no-js'); });
})();
