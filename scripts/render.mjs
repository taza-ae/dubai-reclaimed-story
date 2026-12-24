#!/usr/bin/env node
/* Render the pictures that are made from the page itself: the film (MP4 and GIF), the still pictures the page shows
   when scripts are off, the picture for link previews and PNG copies of the SVG charts.

     node scripts/render.mjs stills     docs/img/steps/*.webp, docs/loop/poster.jpg, docs/img/og.jpg, img/cover.png
     node scripts/render.mjs film       docs/loop/dubai-coast-1984-2026.mp4 and .gif
     node scripts/render.mjs charts     docs/charts/*.png from the SVG files
     node scripts/render.mjs all

   Needs Node 22 or newer, Google Chrome or Chromium (set CHROME if it is not found) and, for the film, ffmpeg
   (set FFMPEG if it is not on the PATH). No packages. One headless Chrome draws every frame with the page's own
   code (docs/film.html), so the film and the page can never show different shapes. */
import { spawn, spawnSync } from 'node:child_process';
import { createServer } from 'node:http';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const DOCS = path.join(ROOT, 'docs');
const SECONDS = 7, FPS = 20;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const TYPES = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml',
  webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', woff2: 'font/woff2' };

function serve() {
  const srv = createServer((req, res) => {
    let p = decodeURIComponent(req.url.split('?')[0]);
    if (p.endsWith('/')) p += 'index.html';
    const f = path.join(DOCS, path.normalize(p));
    if (!f.startsWith(DOCS) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'Content-Type': TYPES[f.split('.').pop()] || 'application/octet-stream' });
    res.end(fs.readFileSync(f));
  });
  return new Promise(r => srv.listen(0, '127.0.0.1', () => r({ base: `http://127.0.0.1:${srv.address().port}/`, close: () => srv.close() })));
}

/* Temporary folders are removed by a separate process, so a slow disk never holds the render up. */
function tidy(dir) { spawn('rm', ['-rf', dir], { detached: true, stdio: 'ignore' }).unref(); }

function findChrome() {
  const c = [process.env.CHROME, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome',
    '/usr/bin/chromium', '/usr/bin/chromium-browser'].find(p => p && fs.existsSync(p));
  if (!c) throw new Error('Chrome not found: set CHROME to its path');
  return c;
}

async function browser() {
  const prof = fs.mkdtempSync(path.join(os.tmpdir(), 'coast-story-'));
  const proc = spawn(findChrome(), ['--headless=new', '--remote-debugging-port=0', '--hide-scrollbars', '--no-first-run',
    '--user-data-dir=' + prof, 'about:blank'], { stdio: 'ignore' });
  let port = 0;
  for (let i = 0; i < 240 && !port; i++) {
    try { port = +fs.readFileSync(path.join(prof, 'DevToolsActivePort'), 'utf8').split('\n')[0]; } catch (e) { await sleep(250); }
  }
  let tabs;
  for (let i = 0; i < 120; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); if (tabs.length) break; } catch (e) { } await sleep(250); }
  const ws = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl);
  await new Promise((ok, no) => { ws.onopen = ok; ws.onerror = no; });
  let id = 0; const wait = {};
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && wait[d.id]) { wait[d.id](d.result || d.error); delete wait[d.id]; } };
  const send = (method, params = {}) => new Promise(r => { wait[++id] = r; ws.send(JSON.stringify({ id, method, params })); });
  const run = async js => (await send('Runtime.evaluate', { expression: js, awaitPromise: true, returnByValue: true })).result?.value;
  await send('Page.enable'); await send('Runtime.enable');
  return {
    run,
    async open(url, w, h, scale = 2, ready = "document.documentElement.hasAttribute('data-ready')") {
      await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: scale, mobile: false });
      await send('Page.navigate', { url });
      for (let i = 0; i < 240; i++) { if (await run(ready)) return; await sleep(250); }
      throw new Error('page not ready: ' + url);
    },
    async shot(file, format = 'png', quality) {
      const s = await send('Page.captureScreenshot', quality ? { format, quality } : { format });
      fs.writeFileSync(file, Buffer.from(s.data, 'base64'));
    },
    async close() {
      await Promise.race([send('Browser.close'), sleep(3000)]);   /* asks every Chrome helper process to leave */
      try { ws.close(); } catch (e) { }
      proc.kill('SIGKILL'); await sleep(300); tidy(prof);
    }
  };
}

/* two animation frames, so that what was drawn is on the screen before the picture is taken */
const PAINTED = 'new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(1))))';

async function stills(b, base) {
  fs.mkdirSync(path.join(DOCS, 'img', 'steps'), { recursive: true });
  fs.mkdirSync(path.join(DOCS, 'loop'), { recursive: true });
  await b.open(base + 'film.html?shot=rings', 600, 600);
  for (const name of ['shore', 'boom', 'rings', 'palm-size', 'pja-sleep', 'north']) {
    await b.run(`TazaFilm.shot('${name}')`); await b.run(PAINTED);
    await b.shot(path.join(DOCS, 'img', 'steps', name + '.webp'), 'webp', 80);
  }
  await b.open(base + 'film.html?shot=green', 600, 527);
  for (let i = 0; i < 120 && !(await b.run("+document.documentElement.getAttribute('data-ready') > 1")); i++) await sleep(250);
  await sleep(600); await b.run("TazaFilm.shot('green')"); await b.run(PAINTED);
  await b.shot(path.join(DOCS, 'img', 'steps', 'green.webp'), 'webp', 78);
  await b.open(base + `film.html?t=${SECONDS - 0.05}`, 540, 540);
  await b.run(PAINTED);
  await b.shot(path.join(DOCS, 'loop', 'poster.jpg'), 'jpeg', 86);
  /* the same card four times: link preview, README cover, repository card, title frame of the film */
  for (const [w, h, file, format, q] of [[1200, 630, path.join(DOCS, 'img', 'og.jpg'), 'jpeg', 88],
    [1600, 800, path.join(ROOT, 'img', 'cover.png'), 'png'], [1280, 640, path.join(ROOT, '.github', 'social-preview.png'), 'png'],
    [1080, 1080, path.join(DOCS, 'loop', 'title.jpg'), 'jpeg', 88]]) {
    fs.mkdirSync(path.dirname(file), { recursive: true });
    await b.open(base + 'card.html?shot=cover', w, h, 1);
    await b.run(PAINTED); await sleep(300);
    await b.shot(file, format, q);
  }
  console.log('stills done');
}

async function film(b, base) {
  const ffmpeg = process.env.FFMPEG || 'ffmpeg';
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'coast-film-'));
  const out = path.join(DOCS, 'loop');
  fs.mkdirSync(out, { recursive: true });
  await b.open(base + 'film.html?t=0', 540, 540);
  const n = SECONDS * FPS;
  for (let i = 0; i < n; i++) {
    await b.run(`TazaFilm.frame(${(i / FPS).toFixed(3)})`); await b.run(PAINTED);
    await b.shot(path.join(tmp, 'f' + String(i).padStart(4, '0') + '.png'));
  }
  const ff = (...a) => { const r = spawnSync(ffmpeg, ['-y', '-loglevel', 'error', ...a], { stdio: 'inherit' }); if (r.status !== 0) throw new Error('ffmpeg failed (set FFMPEG to its path)'); };
  const frames = path.join(tmp, 'f%04d.png');
  ff('-framerate', String(FPS), '-i', frames, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'slow',
    '-movflags', '+faststart', path.join(out, 'dubai-coast-1984-2026.mp4'));
  const pal = path.join(tmp, 'pal.png');
  ff('-framerate', String(FPS), '-i', frames, '-vf', 'fps=10,scale=600:-1:flags=lanczos,palettegen=max_colors=96:stats_mode=diff', pal);
  ff('-framerate', String(FPS), '-i', frames, '-i', pal, '-lavfi',
    'fps=10,scale=600:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle', '-loop', '0',
    path.join(out, 'dubai-coast-1984-2026.gif'));
  tidy(tmp);
  for (const f of ['dubai-coast-1984-2026.mp4', 'dubai-coast-1984-2026.gif']) console.log(f, Math.round(fs.statSync(path.join(out, f)).size / 1024), 'KB');
}

async function charts(b, base) {
  const d = path.join(DOCS, 'charts');
  for (const f of fs.readdirSync(d).filter(f => f.endsWith('.svg')).sort()) {
    const tall = f.endsWith('-tall.svg');
    await b.open(base + 'charts/' + f, tall ? 800 : 1600, tall ? 900 : 1000, tall ? 2 : 1, "document.readyState === 'complete'");
    await b.run(PAINTED);
    await b.shot(path.join(d, f.replace(/\.svg$/, '.png')));
  }
  console.log('charts done');
}

const what = process.argv[2] || 'all';
const srv = await serve();
const b = await browser();
try {
  if (what === 'charts' || what === 'all') await charts(b, srv.base);
  if (what === 'stills' || what === 'all') await stills(b, srv.base);
  if (what === 'film' || what === 'all') await film(b, srv.base);
} finally { await b.close(); srv.close(); }
process.exit(0);
