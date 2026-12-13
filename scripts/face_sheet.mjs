// Contact sheet of every face in lib/faces.py, drawn with the preview engine's own drawFace().
// usage: python3 -c "import sys,json;sys.path.insert(0,'lib');from faces import FACES;print(json.dumps(FACES))" > /tmp/f.json
//        node scripts/face_sheet.mjs /tmp/f.json out.png
import fs from 'fs';
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const faces = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const src = fs.readFileSync(new URL('../preview/engine.js', import.meta.url), 'utf8');
const fn = src.slice(src.indexOf('function drawFace'), src.indexOf('// ------------------------------------------------------------------ characters'));
const html = `<body style="margin:0;background:#888;font:14px sans-serif"><div id=g style="display:grid;grid-template-columns:repeat(8,170px);gap:6px;padding:6px"></div><script>
const D2R=Math.PI/180, FACE_PX=256; ${fn.replace('const FACE_PX = 256;', '')}
const faces=${JSON.stringify(faces)};
for (const [name, sh] of Object.entries(faces)) { const d=document.createElement('div'); d.style.cssText='background:rgb(255,204,153);text-align:center';
  const c=document.createElement('canvas'); c.width=c.height=256; c.style.width='170px'; drawFace(c.getContext('2d'), sh, '255,204,153', false, null);
  d.appendChild(c); d.appendChild(document.createTextNode(name)); g.appendChild(d); }
</script>`;
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1420, height: 1300 } });
await p.setContent(html); await p.screenshot({ path: process.argv[3], fullPage: true }); await b.close();
