/* The film: the Dubai coast, 1984 to 2026, on a loop. Used by the embed, and to render the loop and the still pictures.
   Source: Taza (https://taza.ae), dubai-reclaimed-story. Code: MIT. */
(function () {
  'use strict';
  var D = document, W = window, T = W.TazaCoast;
  if (!T) return;
  var q = {}; location.search.slice(1).split('&').forEach(function (p) { var a = p.split('='); if (a[0]) q[a[0]] = decodeURIComponent(a[1] || ''); });
  var c = D.getElementById('film'), m = T.Map(c), yEl = D.getElementById('f-year'), kEl = D.getElementById('f-km'), nEl = D.getElementById('f-note');
  var still = W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var DUR = +D.documentElement.getAttribute('data-seconds') || 7;
  /* quick through the quiet years, slow through 2001-2010, then the rings */
  var KEYS = [[0, 1984], [0.5, 1984], [1.3, 2001], [4.4, 2010], [5.4, 2026], [DUR, 2026]];
  function yearAt(t) {
    for (var i = 1; i < KEYS.length; i++) if (t <= KEYS[i][0]) return KEYS[i - 1][1] + (KEYS[i][1] - KEYS[i - 1][1]) * (t - KEYS[i - 1][0]) / (KEYS[i][0] - KEYS[i - 1][0]);
    return 2026;
  }
  var SHOT = {
    shore: { view: 'all', year: 1984 }, boom: { view: 'all', year: 2010, numbers: 1 }, rings: { view: 'all', year: 2026, rings: 1, numbers: 1 },
    'palm-size': { view: 'palm', year: 2026, rings: 1, zone: 'palm-jumeirah' }, 'pja-sleep': { view: 'pja', year: 2026, zone: 'palm-jebel-ali' },
    north: { view: 'north', year: 2026, rings: 1, numbers: 1 }, green: { view: 'sat', year: 2026, sat: 5, green: 1 },
    cover: { view: 'all', year: 2026, rings: 1, bare: 1 }
  };
  function pad() {
    var r = c.getBoundingClientRect(), s = Math.min(r.width, r.height);
    return { l: s * 0.02, r: s * 0.02, t: Math.max(84, s * 0.17), b: D.querySelector('.f-play') && r.width <= 420 ? 84 : Math.max(30, s * 0.055) };
  }
  function state(o) {
    var b = T.boxState(o.view || 'all');
    return { cx: b.cx, cy: b.cy, bw: b.bw, bh: b.bh, year: o.year, rings: o.rings || 0, sat: o.sat || 0, satA: o.view === 'sat' ? 1 : 0,
      green: o.green || 0, labels: o.bare ? 0 : 1, numbers: o.numbers || 0, view: o.view || 'all', pad: o.bare ? { l: 0, r: 0, t: 0, b: 0 } : pad() };
  }
  function words(year, zone, text) {
    yEl.textContent = T.shownYear(year);
    if (text) { kEl.textContent = ''; nEl.textContent = text; return; }
    var v = T.added(zone || 'all', year);
    kEl.textContent = (v < 0.5 ? '0' : '+' + Math.round(v)) + ' km\u00b2';
    nEl.textContent = (zone ? '' : 'of new land ') + 'since 1984';
  }
  function frame(t) {
    var y = yearAt(t), rings = T.clamp((t - 5.5) / 0.7, 0, 1);
    m.draw(state({ view: 'all', year: y, rings: rings, numbers: 1 }));
    words(y);
  }
  function shot(id) {
    var o = SHOT[id] || SHOT.rings;
    if (o.bare) D.documentElement.classList.add('bare');
    m.draw(state(o));
    words(o.year, o.zone, o.view === 'sat' ? 'Landsat, true colour, with dry-season green' : '');
  }
  var playing = !still, t0 = 0, held = 0, raf = 0;
  function loop(now) {
    if (!t0) t0 = now - held * 1000;
    held = ((now - t0) / 1000) % DUR;
    frame(held);
    if (playing) raf = requestAnimationFrame(loop);
  }
  function go() {
    m.size();
    if (q.shot) { if (SHOT[q.shot] && SHOT[q.shot].view === 'sat') T.askSat(function () { shot(q.shot); D.documentElement.setAttribute('data-ready', Date.now()); }); shot(q.shot); }
    else if (q.t !== undefined) frame(+q.t);
    else if (still) frame(DUR - 0.01);
    else raf = requestAnimationFrame(loop);
    D.documentElement.setAttribute('data-ready', '1');
  }
  W.addEventListener('resize', function () { m.size(); if (q.shot) shot(q.shot); else if (!playing || q.t !== undefined) frame(q.t !== undefined ? +q.t : held); });
  var btn = D.getElementById('f-play');
  if (btn) btn.addEventListener('click', function () {
    playing = !playing; btn.setAttribute('aria-pressed', String(!playing)); btn.textContent = playing ? 'Pause' : 'Play';
    if (playing) { t0 = 0; raf = requestAnimationFrame(loop); } else cancelAnimationFrame(raf);
  });
  if (btn && still) { btn.textContent = 'Play'; btn.setAttribute('aria-pressed', 'true'); }
  W.TazaFilm = { frame: frame, shot: shot, seconds: DUR };
  T.load().then(function () { if (D.fonts && D.fonts.ready) D.fonts.ready.then(go, go); else go(); });
})();
