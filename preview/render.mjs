// Usage: node render.mjs --story stories/<id> [out.mp4] [fps] [t0] [t1]   |  node render.mjs --story stories/<id> --stills 0.5,3,7 outdir
import { createRequire } from 'module';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
import http from 'http';
import fs from 'fs';
import path from 'path';
import { spawn } from 'child_process';
const root = path.dirname(path.dirname(new URL(import.meta.url).pathname)); // repo root
const argv = process.argv.slice(2);
const si = argv.indexOf('--story');
const storyRel = si >= 0 ? argv.splice(si, 2)[1] : 'stories/2026-12-13-truth-trees';
const storyUrl = '/' + path.relative(root, path.resolve(storyRel)).split(path.sep).join('/') + '/';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2' };
const server = http.createServer((req, res) => {
  const f = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
}).listen(0);
const port = server.address().port || (await new Promise((r) => server.once('listening', () => r(server.address().port))));
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.log('[page]', m.text()); });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.goto(`http://localhost:${port}/preview/index.html?s=${encodeURIComponent(storyUrl)}`);
await page.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const stage = await page.$('#stage');
const args = argv;
if (args[0] === '--stills') {
  const times = args[1].split(',').map(Number);
  const outdir = args[2] || 'stills';
  fs.mkdirSync(outdir, { recursive: true });
  for (const t of times) {
    await page.evaluate((t) => window.renderAt(t), t);
    await stage.screenshot({ path: `${outdir}/t${t.toFixed(2)}.jpg`, type: 'jpeg', quality: 88 });
  }
} else {
  const out = args[0] || 'out.mp4', fps = +(args[1] || 30);
  const dur = await page.evaluate(() => window.storyDuration);
  const t0 = +(args[2] || 0), t1 = +(args[3] || dur);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'medium', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round((t1 - t0) * fps);
  const start = Date.now();
  for (let i = 0; i < n; i++) {
    const t = t0 + i / fps;
    await page.evaluate((t) => window.renderAt(t), t);
    const buf = await stage.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (i % 30 === 0) console.log(`frame ${i}/${n}  t=${t.toFixed(2)}  ${((Date.now() - start) / 1000).toFixed(0)}s`);
  }
  ff.stdin.end();
  await new Promise((r) => ff.on('close', r));
}
await browser.close();
server.close();
