// Preview renderer for the Roblox "In this world" short.
// Mirrors the Roblox Studio implementation (studio/src/...) so the preview matches what Studio produces:
// same R6 proportions & joint pivots, same poses, same camera easing/shake/kick, same caption timing.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const D2R = Math.PI / 180;
const W = 1080, H = 1920;

await document.fonts.load('80px FredokaOne');
// ?s=/stories/<id>/ selects the story folder (story.json + map.json)
const SDIR = new URLSearchParams(location.search).get('s') || '/stories/2026-12-13-truth-trees/';
const story = await (await fetch(SDIR + 'story.json')).json();
const map = await (await fetch(SDIR + 'map.json')).json();

// ------------------------------------------------------------------ renderer / scene
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.25;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.getElementById('stage').appendChild(renderer.domElement);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(70, W / H, 0.1, 3000);
scene.fog = new THREE.Fog(0xffffff, 300, 1200);

const hemi = new THREE.HemisphereLight(0xffffff, 0x556644, 1.0);
scene.add(hemi);
const amb = new THREE.AmbientLight(0xffffff, 0.35);
scene.add(amb);
const sun = new THREE.DirectionalLight(0xffffff, 2.5);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
sun.shadow.bias = -0.0004;
sun.shadow.normalBias = 0.04;
scene.add(sun);
scene.add(sun.target);

// sky dome
const skyMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { top: { value: new THREE.Color() }, bottom: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() } },
  vertexShader: `varying vec3 vDir; void main(){ vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
  fragmentShader: `uniform vec3 top; uniform vec3 bottom; uniform vec3 sunDir; uniform vec3 sunCol; varying vec3 vDir;
    void main(){ float h = clamp(vDir.y*1.6+0.08, 0.0, 1.0); vec3 c = mix(bottom, top, pow(h, 0.75));
      float s = max(dot(normalize(vDir), normalize(sunDir)), 0.0); c += sunCol * (pow(s, 900.0)*2.5 + pow(s, 12.0)*0.25);
      gl_FragColor = vec4(c, 1.0); }`,
});
const sky = new THREE.Mesh(new THREE.SphereGeometry(2500, 32, 16), skyMat);
scene.add(sky);
// stars for dawn
const starGeo = new THREE.BufferGeometry();
{
  const pts = [];
  let seed = 3;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 900; i++) {
    const a = rnd() * Math.PI * 2, y = 0.15 + rnd() * 0.85, r = Math.sqrt(1 - y * y);
    pts.push(Math.cos(a) * r * 2300, y * 2300, Math.sin(a) * r * 2300);
  }
  starGeo.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
}
const stars = new THREE.Points(starGeo, new THREE.PointsMaterial({ color: 0xffffff, size: 3, sizeAttenuation: false, fog: false, transparent: true, opacity: 0.9 }));
scene.add(stars);

// ------------------------------------------------------------------ Roblox-ish material textures (grayscale detail * vertex colour)
function canvasTex(draw, size = 256) {
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const g = c.getContext('2d');
  draw(g, size);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}
let rs = 7;
const rand = () => (rs = (rs * 16807) % 2147483647) / 2147483647;
function noise(g, s, base, amp, n = 4000, sz = 3) {
  g.fillStyle = `rgb(${base},${base},${base})`; g.fillRect(0, 0, s, s);
  for (let i = 0; i < n; i++) { const v = base + (rand() - 0.5) * amp; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(rand() * s, rand() * s, sz, sz); }
}
const TEX = {
  SmoothPlastic: null,
  Grass: canvasTex((g, s) => { noise(g, s, 232, 46, 9000, 2); for (let i = 0; i < 700; i++) { const v = 205 + rand() * 50; g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 1.5; const x = rand() * s, y = rand() * s; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (rand() - .5) * 4, y - 6 - rand() * 6); g.stroke(); } }),
  Wood: canvasTex((g, s) => { g.fillStyle = '#e8e8e8'; g.fillRect(0, 0, s, s); for (let i = 0; i < 60; i++) { const v = 190 + rand() * 50; g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 1 + rand() * 3; const y = rand() * s; g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= s; x += 16) g.lineTo(x, y + Math.sin(x * 0.05 + i) * 3); g.stroke(); } }),
  WoodPlanks: canvasTex((g, s) => { g.fillStyle = '#ececec'; g.fillRect(0, 0, s, s); for (let r = 0; r < 4; r++) { const y = r * s / 4; for (let i = 0; i < 20; i++) { const v = 205 + rand() * 40; g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 1 + rand() * 2; const yy = y + rand() * s / 4; g.beginPath(); g.moveTo(0, yy); g.lineTo(s, yy + (rand() - .5) * 4); g.stroke(); } g.fillStyle = '#9a9a9a'; g.fillRect(0, y, s, 3); const off = (r % 2) * s / 2; g.fillRect(off + s / 4, y, 3, s / 4); } }),
  Brick: canvasTex((g, s) => { g.fillStyle = '#c8c8c8'; g.fillRect(0, 0, s, s); const bh = s / 8; for (let r = 0; r < 8; r++) for (let c = -1; c < 4; c++) { const v = 215 + rand() * 40; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(c * s / 4 + (r % 2) * s / 8 + 2, r * bh + 2, s / 4 - 4, bh - 4); } }),
  Concrete: canvasTex((g, s) => noise(g, s, 230, 30, 6000, 2)),
  Cobblestone: canvasTex((g, s) => { g.fillStyle = '#a8a8a8'; g.fillRect(0, 0, s, s); for (let i = 0; i < 70; i++) { const v = 200 + rand() * 55; g.fillStyle = `rgb(${v},${v},${v})`; g.beginPath(); g.ellipse(rand() * s, rand() * s, 10 + rand() * 12, 8 + rand() * 9, rand() * 3, 0, 7); g.fill(); } }),
  Ground: canvasTex((g, s) => noise(g, s, 225, 50, 7000, 3)),
  Slate: canvasTex((g, s) => noise(g, s, 225, 40, 3000, 6)),
  Marble: canvasTex((g, s) => { noise(g, s, 245, 10, 2000, 2); for (let i = 0; i < 8; i++) { g.strokeStyle = 'rgba(160,160,160,0.35)'; g.lineWidth = 1.5; g.beginPath(); let x = rand() * s, y = 0; g.moveTo(x, y); while (y < s) { x += (rand() - .5) * 20; y += 12; g.lineTo(x, y); } g.stroke(); } }),
  Fabric: canvasTex((g, s) => { g.fillStyle = '#eeeeee'; g.fillRect(0, 0, s, s); g.strokeStyle = 'rgba(0,0,0,0.06)'; for (let i = 0; i < s; i += 4) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, s); g.stroke(); g.beginPath(); g.moveTo(0, i); g.lineTo(s, i); g.stroke(); } }),
  Asphalt: canvasTex((g, s) => noise(g, s, 225, 50, 9000, 2)),
  DiamondPlate: null, Metal: null, Glass: null, Neon: null,
};
const TEX_SCALE = { Grass: 8, Wood: 4, WoodPlanks: 4, Brick: 6, Concrete: 8, Cobblestone: 8, Ground: 8, Slate: 4, Marble: 6, Fabric: 2, Asphalt: 8 };

function makeMat(m, transparent) {
  const p = { vertexColors: true, roughness: 0.78, metalness: 0.0 };
  if (TEX[m]) p.map = TEX[m];
  if (m === 'Metal' || m === 'DiamondPlate') { p.roughness = 0.45; p.metalness = 0.35; }
  if (m === 'Glass') { p.roughness = 0.08; p.transparent = true; p.opacity = 0.45; }
  if (m === 'Marble') p.roughness = 0.4;
  if (transparent) { p.transparent = true; p.opacity = 1; }
  if (m === 'Cloud') return (window.cloudMat = new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0xffffff, emissiveIntensity: 0.55 }));
  if (m === 'Neon') return new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false });
  return new THREE.MeshStandardMaterial(p);
}

// ------------------------------------------------------------------ part geometry (Roblox semantics)
const BOX = new THREE.BoxGeometry(1, 1, 1);
const CYL = new THREE.CylinderGeometry(0.5, 0.5, 1, 28, 1).rotateZ(-Math.PI / 2); // along X like Roblox
const SPH = new THREE.SphereGeometry(0.5, 24, 16);
const color3 = (c) => new THREE.Color().setRGB(c[0] / 255, c[1] / 255, c[2] / 255, THREE.SRGBColorSpace);

function partGeometry(p) {
  const base = p.s === 'Cylinder' ? CYL : p.s === 'Ball' ? SPH : BOX;
  const g = base.clone();
  g.scale(p.z[0], p.z[1], p.z[2]);
  // world-sized UVs so textures tile like Roblox materials
  const ts = TEX_SCALE[p.m] || 4;
  const uv = g.attributes.uv;
  if (p.s === 'Block') {
    const dims = [[p.z[2], p.z[1]], [p.z[2], p.z[1]], [p.z[0], p.z[2]], [p.z[0], p.z[2]], [p.z[0], p.z[1]], [p.z[0], p.z[1]]];
    for (let f = 0; f < 6; f++) for (let v = 0; v < 4; v++) { const i = f * 4 + v; uv.setXY(i, uv.getX(i) * dims[f][0] / ts, uv.getY(i) * dims[f][1] / ts); }
  } else {
    const sx = p.s === 'Cylinder' ? Math.PI * p.z[1] : Math.PI * p.z[0];
    const sy = p.s === 'Cylinder' ? p.z[0] : p.z[1];
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * sx / ts, uv.getY(i) * sy / ts);
  }
  const col = color3(p.c);
  const cols = new Float32Array(g.attributes.position.count * 3);
  for (let i = 0; i < cols.length; i += 3) { cols[i] = col.r; cols[i + 1] = col.g; cols[i + 2] = col.b; }
  g.setAttribute('color', new THREE.BufferAttribute(cols, 3));
  return g;
}
function partMatrix(p) {
  const m = new THREE.Matrix4();
  const r = p.r || [0, 0, 0];
  m.makeRotationFromEuler(new THREE.Euler(r[0] * D2R, r[1] * D2R, r[2] * D2R, 'XYZ'));
  m.setPosition(p.p[0], p.p[1], p.p[2]);
  return m;
}

// ------------------------------------------------------------------ map: merge static parts by material, keep groups live
const buckets = {};
const groupParts = {};
for (const p of map.parts) {
  if (p.g) { (groupParts[p.g] ||= []).push(p); continue; }
  const key = (p.cloud ? 'Cloud' : p.m) + (p.t ? '_' + p.t : '');
  const g = partGeometry(p);
  g.applyMatrix4(partMatrix(p));
  (buckets[key] ||= []).push(g);
}
for (const key in buckets) {
  const [m, tr] = key.split('_');
  const geo = mergeGeometries(buckets[key]);
  const mat = makeMat(m, !!tr);
  if (tr) { mat.transparent = true; mat.opacity = 1 - parseFloat(tr); mat.depthWrite = false; }
  const mesh = new THREE.Mesh(geo, mat);
  mesh.castShadow = m !== 'Glass' && !tr;
  mesh.receiveShadow = true;
  scene.add(mesh);
}
// signs
for (const p of map.parts) if (p.txt && !p.g) addSign(p);   // grouped signs are added with their group (they move)
function addSign(p) {
  const c = document.createElement('canvas');
  const aspect = p.z[0] / p.z[1];
  c.width = 1024; c.height = Math.round(1024 / aspect);
  const g = c.getContext('2d');
  if (p.txt.bg) { g.fillStyle = `rgb(${p.txt.bg})`; g.fillRect(0, 0, c.width, c.height); }
  g.fillStyle = `rgb(${p.txt.color})`;
  g.textAlign = 'center'; g.textBaseline = 'middle';
  let fs = c.height * 0.72;
  g.font = `${fs}px FredokaOne`;
  while (g.measureText(p.txt.text).width > c.width * 0.92) { fs *= 0.92; g.font = `${fs}px FredokaOne`; }
  g.fillText(p.txt.text, c.width / 2, c.height / 2 + fs * 0.05);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(p.z[0], p.z[1]), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.8 }));
  mesh.rotation.y = Math.PI; // plane faces +Z; Roblox Front face is -Z
  mesh.position.z = -p.z[2] / 2 - 0.02;
  const holder = new THREE.Object3D();
  holder.applyMatrix4(partMatrix(p));
  holder.add(mesh);
  scene.add(holder);
  return holder;
}

// live groups
const groups = {};
for (const id in groupParts) {
  const spec = map.groups[id];
  const items = groupParts[id].map((p) => {
    const mesh = new THREE.Mesh(partGeometry({ ...p, z: [1, 1, 1] }), makeMat(p.m, !!p.t));
    if (p.t) { mesh.material.transparent = true; mesh.material.opacity = 1 - p.t; mesh.material.depthWrite = false; }
    mesh.castShadow = !p.t; mesh.receiveShadow = true;
    const r = p.r || [0, 0, 0];
    mesh.rotation.set(r[0] * D2R, r[1] * D2R, r[2] * D2R, 'XYZ');
    scene.add(mesh);
    const sign = p.txt ? addSign(p) : null;
    return { p, mesh, sign, sign0: sign ? sign.position.clone() : null };
  });
  groups[id] = { spec, items };
}
function lerpTrack(track, t) {
  if (t <= track[0][0]) return track[0];
  for (let i = 0; i < track.length - 1; i++) {
    const a = track[i], b = track[i + 1];
    if (t <= b[0]) {
      const u = (t - a[0]) / Math.max(1e-6, b[0] - a[0]);
      return a.map((v, j) => (j === 0 ? t : Array.isArray(v) ? v.map((vv, k) => vv + (b[j][k] - vv) * u) : v + (b[j] - v) * u));
    }
  }
  return track[track.length - 1];
}
function updateGroups(t) {
  for (const id in groups) {
    const { spec, items } = groups[id];
    if (spec.type === 'tree') {
      const [, Hh, k] = lerpTrack(spec.track, t);
      const [bx, , bz] = spec.base;
      for (const { p, mesh } of items) {
        if (p.gr === 'trunk') {
          mesh.position.set(bx, Hh / 2, bz);
          mesh.scale.set(Hh, spec.d0 * k, spec.d0 * k);
        } else if (p.gr === 'top') {
          mesh.position.set(bx + p.p[0] * k, Hh + p.p[1] * k, bz + p.p[2] * k);
          mesh.scale.set(p.z[0] * k, p.z[1] * k, p.z[2] * k);
        } else if (p.gr === 'final') {
          mesh.position.set(p.p[0], p.p[1], p.p[2]);
          mesh.scale.set(p.z[0], p.z[1], p.z[2]);
          mesh.visible = Hh >= spec.track[spec.track.length - 1][1] - 0.5;
        }
      }
    } else if (spec.type === 'wag') {
      // the group swings about spec.base around spec.axis (amp degrees, freq Hz) while it moves like a 'move' group
      const o = lerpTrack(spec.track, t)[1];
      const on = !spec.on || (t >= spec.on[0] && t <= spec.on[1]);
      const ang = on ? (spec.amp || 25) * D2R * Math.sin(2 * Math.PI * (spec.freq || 3) * t) : 0;
      const ax = spec.axis === 'x' ? new THREE.Vector3(1, 0, 0) : spec.axis === 'z' ? new THREE.Vector3(0, 0, 1) : new THREE.Vector3(0, 1, 0);
      const q = new THREE.Quaternion().setFromAxisAngle(ax, ang);
      const [bx, by, bz] = spec.base;
      for (const { p, mesh } of items) {
        const rel = new THREE.Vector3(p.p[0] - bx, p.p[1] - by, p.p[2] - bz).applyQuaternion(q);
        mesh.position.set(bx + rel.x + o[0], by + rel.y + o[1], bz + rel.z + o[2]);
        const r = p.r || [0, 0, 0];
        const q0 = new THREE.Quaternion().setFromEuler(new THREE.Euler(r[0] * D2R, r[1] * D2R, r[2] * D2R, 'XYZ'));
        mesh.quaternion.copy(q).multiply(q0);
        mesh.scale.set(p.z[0], p.z[1], p.z[2]);
      }
    } else if (spec.type === 'scale') {
      // the whole group scales about spec.base by k (track: [[t, k], ...]); parts keep their own rotation
      const k = lerpTrack(spec.track, t)[1];
      const [bx, by, bz] = spec.base;
      for (const { p, mesh, sign } of items) {
        mesh.position.set(bx + (p.p[0] - bx) * k, by + (p.p[1] - by) * k, bz + (p.p[2] - bz) * k);
        mesh.scale.set(p.z[0] * k, p.z[1] * k, p.z[2] * k);
        if (sign) { sign.position.copy(mesh.position); sign.scale.setScalar(k); }
      }
    } else {
      const o = lerpTrack(spec.track, t)[1];
      let jx = 0, jy = 0, jz = 0;
      if (spec.jitter && t >= spec.jitter[0] && t <= spec.jitter[1]) {
        const a = spec.jitter[2], ph = spec.jphase || 0;
        jx = a * Math.sin(t * 97.0 + ph); jy = a * 0.6 * Math.abs(Math.sin(t * 61.0 + ph * 1.7)); jz = a * Math.sin(t * 83.0 + 1 + ph * 2.3);
      }
      if (spec.wobble) { jx += spec.wobble * Math.sin(t * 2.1); jy += spec.wobble * 0.6 * Math.sin(t * 3.3); }
      for (const { p, mesh, sign, sign0 } of items) {
        mesh.position.set(p.p[0] + o[0] + jx, p.p[1] + o[1] + jy, p.p[2] + o[2] + jz);
        mesh.scale.set(p.z[0], p.z[1], p.z[2]);
        if (sign) sign.position.set(sign0.x + o[0] + jx, sign0.y + o[1] + jy, sign0.z + o[2] + jz);
      }
    }
  }
}

// ------------------------------------------------------------------ faces
const FACE_PX = 256;
function drawFace(g, shapes, skin, blink, look) {
  g.clearRect(0, 0, FACE_PX, FACE_PX);
  const X = (x) => (x + 1) / 2 * FACE_PX, Y = (y) => (1 - y) / 2 * FACE_PX, S = (v) => v / 2 * FACE_PX;
  const col = (c) => (c === 'skin' ? `rgb(${skin})` : `rgb(${c})`);
  const lookDx = look === 'left' ? -0.09 : look === 'right' ? 0.09 : 0;
  for (const sh of shapes) {
    if (sh.eye && blink) {
      if (sh.k === 'ell' && sh.c[0] < 50) { g.fillStyle = 'rgb(12,12,14)'; g.fillRect(X(sh.x - sh.rx * 1.2), Y(sh.y) - S(0.03), S(sh.rx * 2.4), S(0.06)); }
      continue;
    }
    const dx = sh.eye ? lookDx : 0;
    g.fillStyle = col(sh.c); g.strokeStyle = col(sh.c);
    if (sh.k === 'ell') { g.beginPath(); g.ellipse(X(sh.x + dx), Y(sh.y), S(sh.rx), S(sh.ry), 0, 0, Math.PI * 2); g.fill(); }
    else if (sh.k === 'rect') { g.save(); g.translate(X(sh.x + dx), Y(sh.y)); g.rotate(-sh.rot * D2R); g.fillRect(-S(sh.w) / 2, -S(sh.h) / 2, S(sh.w), S(sh.h)); g.restore(); }
    else if (sh.k === 'arc') { g.lineWidth = S(sh.w); g.lineCap = 'round'; g.beginPath(); g.arc(X(sh.x + dx), Y(sh.y), S(sh.r), -sh.a0 * D2R, -sh.a1 * D2R, true); g.stroke(); }
  }
}

// ------------------------------------------------------------------ characters (R6)
const HEAD_R = 0.62, HEAD_H = 1.22;
function headGeometry() {
  const pts = [];
  const r = HEAD_R, h = HEAD_H / 2, b = 0.3;
  pts.push(new THREE.Vector2(0, -h));
  for (let i = 0; i <= 8; i++) { const a = -Math.PI / 2 + (i / 8) * Math.PI / 2; pts.push(new THREE.Vector2(r - b + Math.cos(a) * b, -h + b + Math.sin(a) * b)); }
  for (let i = 0; i <= 8; i++) { const a = (i / 8) * Math.PI / 2; pts.push(new THREE.Vector2(r - b + Math.cos(a) * b, h - b + Math.sin(a) * b)); }
  pts.push(new THREE.Vector2(0, h));
  return new THREE.LatheGeometry(pts, 40);
}
const HEAD_GEO = headGeometry();
// face patch: a piece of cylinder hugging the head front (-Z)
const FACE_GEO = (() => {
  const span = 1.1 / (HEAD_R + 0.012); // arc angle covering 1.1 studs
  const g = new THREE.CylinderGeometry(HEAD_R + 0.012, HEAD_R + 0.012, 1.1, 24, 1, true, Math.PI - span / 2, span);
  return g;
})();

const BODY = {
  'Torso': { size: [2, 2, 1] }, 'Left Arm': { size: [1, 2, 1] }, 'Right Arm': { size: [1, 2, 1] },
  'Left Leg': { size: [1, 2, 1] }, 'Right Leg': { size: [1, 2, 1] },
};
function bodyMat(c) { return new THREE.MeshStandardMaterial({ color: color3(c), roughness: 0.72 }); }

const cast = {};
for (const id in story.cast) {
  const c = story.cast[id];
  const s = c.scale;
  const root = new THREE.Group();
  const parts = {};
  const colorFor = { 'Torso': c.shirt, 'Left Arm': c.arms, 'Right Arm': c.arms, 'Left Leg': c.pants, 'Right Leg': c.pants };
  for (const name in BODY) {
    const sz = BODY[name].size;
    const pivot = new THREE.Group();
    const m = new THREE.Mesh(BOX, bodyMat(colorFor[name]));
    m.scale.set(sz[0] * s, sz[1] * s, sz[2] * s);
    m.castShadow = true; m.receiveShadow = true;
    pivot.add(m);
    root.add(pivot);
    parts[name] = { pivot, mesh: m };
  }
  // hands: R6 arms show skin at the bottom when the shirt colour differs (sleeves)
  const head = new THREE.Group();
  const hm = new THREE.Mesh(HEAD_GEO, bodyMat(c.skin));
  hm.scale.setScalar(s); hm.castShadow = true;
  head.add(hm);
  const fc = document.createElement('canvas'); fc.width = fc.height = FACE_PX;
  const ftex = new THREE.CanvasTexture(fc); ftex.colorSpace = THREE.SRGBColorSpace; ftex.anisotropy = 4;
  const fmesh = new THREE.Mesh(FACE_GEO, new THREE.MeshStandardMaterial({ map: ftex, transparent: true, alphaTest: 0.4, roughness: 0.8, polygonOffset: true, polygonOffsetFactor: -2 }));
  fmesh.scale.setScalar(s);
  head.add(fmesh);
  root.add(head);
  parts['Head'] = { pivot: head, mesh: hm };
  // accessories / clothing details
  const extras = [];
  for (const a of c.parts || []) {
    const geo = a.shape === 'Cylinder' ? CYL : a.shape === 'Ball' ? SPH : BOX;
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: color3(a.color), roughness: a.mat === 'Metal' ? 0.4 : 0.75, metalness: a.mat === 'Metal' ? 0.4 : 0 }));
    m.scale.set(a.size[0] * s, a.size[1] * s, a.size[2] * s);
    m.position.set(a.pos[0] * s, a.pos[1] * s, a.pos[2] * s);
    if (a.rot) m.rotation.set(a.rot[0] * D2R, a.rot[1] * D2R, a.rot[2] * D2R, 'XYZ');
    m.castShadow = true;
    const host = a.on === 'Head' ? head : parts[a.on].pivot;
    host.add(m);
    extras.push({ a, m });
  }
  scene.add(root);
  cast[id] = { c, s, root, parts, head, ftex, fc, faceKey: '', extras, blinkOff: (id.charCodeAt(0) * 0.37 + id.length * 1.3) % 3 };
}

// ------------------------------------------------------------------ poses (degrees) - identical in Poses.luau
function pose(name, t, s, wph, wamp) {
  const P = { ty: 3, bob: 0, lean: 0, ra: [0, 4], la: [0, -4], rl: [0, 0], ll: [0, 0], head: [0, 0] };
  const sin = Math.sin, abs = Math.abs, TAU = Math.PI * 2;
  switch (name) {
    case 'idle': P.bob = 0.03 * sin(t * 2.2); P.head = [2 * sin(t * 1.3), 3 * sin(t * 0.7)]; P.ra = [3 * sin(t * 1.1), 5]; P.la = [-3 * sin(t * 1.1), -5]; break;
    case 'walk': { const ph = wph !== undefined ? wph : TAU * 1.75 * t; const A = wamp !== undefined ? wamp : 1; P.ra = [-42 * A * sin(ph), 4]; P.la = [42 * A * sin(ph), -4]; P.rl = [40 * A * sin(ph), 0]; P.ll = [-40 * A * sin(ph), 0]; P.bob = 0.14 * A * abs(sin(ph)); P.head = [2, 0]; break; }   // stride follows the distance walked (see updateCast)
    case 'talk': P.ra = [30 + 18 * sin(t * 6), 14]; P.la = [8 + 6 * sin(t * 4), -8]; P.head = [4 * sin(t * 7), 6 * sin(t * 2)]; P.bob = 0.03 * sin(t * 6); break;
    case 'proud': P.ra = [-8, 34]; P.la = [-8, -34]; P.lean = -6; P.head = [10, 0]; P.bob = 0.03 * sin(t * 2); break;
    case 'speech': P.ra = [80 + 28 * sin(t * 4.5), 18]; P.la = [35 + 14 * sin(t * 3.2 + 1), -12]; P.head = [6 + 4 * sin(t * 5), 8 * sin(t * 1.5)]; P.lean = 4; P.bob = 0.05 * abs(sin(t * 4.5)); break;
    case 'handsHips': P.ra = [-6, 42]; P.la = [-6, -42]; P.lean = -3; P.head = [-4, 10]; P.rl = [0, 6]; P.ll = [0, -6]; P.bob = 0.02 * sin(t * 3); break;
    case 'holdTray': P.ra = [88, 6]; P.la = [72, -14]; P.head = [4, 6 * sin(t * 1.4)]; P.bob = 0.03 * sin(t * 2); break;
    case 'slideSit': P.ty = 1.5; P.rl = [90, 6]; P.ll = [90, -6]; P.ra = [165 + 10 * sin(t * 9), 22]; P.la = [165 + 10 * sin(t * 9 + 1), -22]; P.lean = -14; P.head = [14, 0]; break;
    case 'sit': P.ty = 1.5; P.rl = [90, 4]; P.ll = [90, -4]; P.ra = [38, 8]; P.la = [38, -8]; P.lean = -6; P.head = [3 * Math.sin(t * 1.3), 4 * Math.sin(t * 0.7)]; P.bob = 0.015 * Math.sin(t * 2); break;   // seated (chair), hands on the armrests
    case 'sitShock': P.ty = 1.5; P.rl = [96 + 4 * Math.sin(t * 28), 6]; P.ll = [96 + 4 * Math.sin(t * 27), -6]; P.ra = [120 + 4 * Math.sin(t * 30), 30]; P.la = [120 + 4 * Math.sin(t * 31), -30]; P.lean = -10; P.head = [8, 0]; break;   // seated, screaming, arms up
    case 'snip': P.ra = [92 + 6 * Math.sin(t * 16), 8]; P.la = [14, -8]; P.head = [6, 0]; P.lean = 2; P.bob = 0.02 * Math.sin(t * 3); break;   // barber: scissors forward, snipping
    case 'climb': { const ph = TAU * 2.1 * t; P.ra = [160 + 22 * sin(ph), 6]; P.la = [160 - 22 * sin(ph), -6]; P.rl = [28 - 26 * sin(ph), 0]; P.ll = [28 + 26 * sin(ph), 0]; P.lean = 8; P.head = [18, 0]; break; }
    case 'climbDown': { const ph = TAU * 1.2 * t; P.ra = [150 + 18 * sin(ph), 6]; P.la = [150 - 18 * sin(ph), -6]; P.rl = [22 - 22 * sin(ph), 0]; P.ll = [22 + 22 * sin(ph), 0]; P.lean = 6; P.head = [-28, 0]; break; }
    case 'wave': P.ra = [0, 150 + 26 * sin(t * 10)]; P.la = [0, -6]; P.head = [6, 6]; P.bob = 0.03 * sin(t * 3); break;
    case 'waveHigh': P.ra = [0, 152 + 22 * sin(t * 11)]; P.la = [0, -152 - 22 * sin(t * 11 + 1.5)]; P.bob = 0.35 * abs(sin(t * 6)); P.head = [14, 0]; break;
    case 'laugh': P.bob = 0.12 * abs(sin(t * 13)); P.lean = 12 + 6 * sin(t * 13); P.ra = [32, 22]; P.la = [32, -22]; P.head = [10 + 8 * sin(t * 13), 0]; break;
    case 'dive': P.lean = 62; P.ra = [168, 14]; P.la = [168, -14]; P.rl = [-22, 4]; P.ll = [-12, -4]; P.head = [32, 0]; break;   // static: flying face-first
    case 'raiseRight': P.ra = [0, 158]; P.la = [8, -10]; P.head = [12, -6]; P.lean = -4; break;   // static: holding something up
    case 'holdPaper': P.ra = [82, 8]; P.la = [0, -5]; P.head = [6, 0]; P.lean = -3; break;
    case 'pointLeft': P.la = [12, -88]; P.ra = [0, 6]; P.head = [0, 28]; P.bob = 0.02 * sin(t * 3); break;
    case 'stumble': P.lean = 12 * sin(t * 7); P.ra = [20 * sin(t * 9), 65 + 30 * sin(t * 11)]; P.la = [-20 * sin(t * 9), -65 - 30 * sin(t * 10 + 1)]; P.rl = [16 * sin(t * 8), 6]; P.ll = [-16 * sin(t * 8), -6]; P.bob = 0.12 * abs(sin(t * 8)); P.head = [8 * sin(t * 6), 10 * sin(t * 5)]; break;
    case 'shockedPose': P.ra = [40 + 3 * sin(t * 30), 32]; P.la = [40 + 3 * sin(t * 31), -32]; P.lean = -9; P.head = [5, 0]; break;
    case 'clap': { const c = abs(sin(t * 8)); P.ra = [84, -(20 + 14 * c)]; P.la = [84, 20 + 14 * c]; P.head = [8, 0]; P.lean = -3; P.bob = 0.04 * c; break; }   // clapping, arms forward, hands meet
    case 'kick': P.rl = [78, 0]; P.ll = [-8, 0]; P.ra = [-35, 40]; P.la = [45, -30]; P.lean = -10; P.head = [-6, 0]; break;   // static: right leg kicked forward
    case 'dance': { const ph = TAU * 2 * t, sp = sin(ph); P.ra = [95 + 70 * sp, 22]; P.la = [95 - 70 * sp, -22]; P.rl = [18 * Math.max(0, sp), 8]; P.ll = [18 * Math.max(0, -sp), -8]; P.bob = 0.2 * abs(sp); P.lean = 5 * sin(ph * 0.5); P.head = [8 * sp, 16 * sin(ph * 0.5)]; break; }   // grooving, arms pumping
    case 'worm': { const ph = TAU * 1.6 * t, sp = sin(ph); P.ty = 0.6; P.lean = 90 + 8 * sp; P.bob = 0.3 * abs(sp); P.rl = [-18 - 18 * sin(ph + 1.5), 3]; P.ll = [-18 - 18 * sin(ph + 1.5), -3]; P.ra = [12, 10]; P.la = [12, -10]; P.head = [84 + 8 * sp, 0]; break; }   // lying face-down doing the worm
    case 'hipBump': P.ra = [30, 70]; P.la = [30, -70]; P.rl = [0, 16]; P.ll = [0, -10]; P.lean = -8; P.head = [10, 22]; break;   // static: big sideways hip bump, arms out
    case 'yawn': P.ra = [0, 162 + 5 * sin(t * 2)]; P.la = [0, -162 - 5 * sin(t * 2)]; P.head = [24, 0]; P.lean = -10; P.bob = 0.02 * sin(t * 2); break;   // big stretch-yawn, arms up
    case 'chug': P.ra = [128, -14]; P.la = [10, -8]; P.head = [30, 0]; P.lean = -8; P.bob = 0.02 * sin(t * 6); break;   // chugging a can, head back
    case 'burp': P.ra = [24, 42]; P.la = [24, -42]; P.head = [30 + 3 * sin(t * 30), 0]; P.lean = -14; break;   // huge burp, head thrown back
    case 'holdBelly': P.ra = [42, -30]; P.la = [42, 30]; P.head = [-6, 4 * sin(t * 3)]; P.lean = 5 + 2 * sin(t * 6); P.bob = 0.03 * sin(t * 6); break;   // holding a burp in
    case 'backflip': { const u = (t * 1.25) % 1; P.lean = -360 * u; P.ty = 2.4 * Math.sin(Math.PI * u); P.ra = [0, 150]; P.la = [0, -150]; P.rl = [40 * Math.sin(Math.PI * u), 0]; P.ll = [40 * Math.sin(Math.PI * u), 0]; break; }   // looping backflips
    case 'lookUp': P.head = [38, 0]; P.lean = -7; P.ra = [6, 12]; P.la = [6, -12]; P.bob = 0.02 * sin(t * 2); break;
    case 'dogStand': P.lean = 90; P.ty = 1.6; P.ra = [90, 0]; P.la = [90, 0]; P.rl = [53, 0]; P.ll = [53, 0]; P.head = [88 + 4 * sin(t * 9), 6 * sin(t * 2.2)]; P.bob = 0.03 * abs(sin(t * 9)); break;   // on all fours like a dog, panting
    case 'dogDrink': P.lean = 90; P.ty = 1.6; P.ra = [90, 0]; P.la = [90, 0]; P.rl = [53, 0]; P.ll = [53, 0]; P.head = [42 + 6 * abs(sin(t * 11)), 0]; P.bob = 0.02 * abs(sin(t * 11)); break;   // all fours, lapping from a bowl/toilet
    case 'dogWalk': { const ph = TAU * 2.2 * t; P.lean = 90; P.ty = 1.6; P.ra = [90 + 22 * sin(ph), 0]; P.la = [90 - 22 * sin(ph), 0]; P.rl = [53 - 20 * sin(ph), 0]; P.ll = [53 + 20 * sin(ph), 0]; P.head = [86, 0]; P.bob = 0.08 * abs(sin(ph)); break; }
    case 'tired': P.lean = 9 + 2 * sin(t * 1.2); P.head = [-16 + 3 * sin(t * 1.2), 4]; P.ra = [6, 2]; P.la = [6, -2]; P.bob = 0.03 * sin(t * 1.2); break;
  }
  return P;
}
function blendPose(a, b, w) {
  const L = (x, y) => x + (y - x) * w;
  return { ty: L(a.ty, b.ty), bob: L(a.bob, b.bob), lean: L(a.lean, b.lean),
    ra: [L(a.ra[0], b.ra[0]), L(a.ra[1], b.ra[1])], la: [L(a.la[0], b.la[0]), L(a.la[1], b.la[1])],
    rl: [L(a.rl[0], b.rl[0]), L(a.rl[1], b.rl[1])], ll: [L(a.ll[0], b.ll[0]), L(a.ll[1], b.ll[1])],
    head: [L(a.head[0], b.head[0]), L(a.head[1], b.head[1])] };
}

function evalTrack(keys, t, sc = 1) {
  let i = 0;
  while (i + 1 < keys.length && keys[i + 1].t <= t) i++;
  const k = keys[i];
  const p3 = (p) => (p.length === 3 ? p : [p[0], 0, p[1]]);
  let pos = p3(k.p), yaw = k.yaw;
  const n = keys[i + 1];
  if (n && !n.cut && t > k.t) {
    const u = Math.min(1, (t - k.t) / (n.t - k.t));
    const q = p3(n.p);
    pos = pos.map((v, j) => v + (q[j] - v) * u);
    let dy = ((n.yaw - k.yaw + 540) % 360) - 180;
    yaw = k.yaw + dy * u;
  }
  // carry anim / face forward
  let a = null, f = null, prevA = null;
  for (let j = 0; j <= i; j++) { if (j === i) prevA = a; if (keys[j].a) a = keys[j].a; if (keys[j].f) f = keys[j].f; }
  // frz: a frozen key holds the exact pose of the moment it starts (no cycling, no sway, no blink) until the next key
  const frz = k.frz ? k.t : null;
  const blendW = k.cut || frz !== null || !prevA || prevA === a ? 1 : Math.min(1, (t - k.t) / 0.25);
  // walk cycle locked to the ground. Per segment: amplitude A from its speed, and one full stride (two steps) covers
  // 5.1 x scale x A studs, the distance the feet really travel at that swing, so legs never tread in place or slide.
  if (!keys._ph) {
    keys._ph = [0]; keys._amp = [1]; keys._rate = [0];
    for (let j = 1; j < keys.length; j++) {
      const A = p3(keys[j - 1].p), B = p3(keys[j].p);
      const L = keys[j].cut ? 0 : Math.hypot(B[0] - A[0], B[2] - A[2]);
      const dt = Math.max(1e-3, keys[j].t - keys[j - 1].t);
      const amp = Math.max(0.35, Math.min(1.15, (L / dt) / (5.5 * sc)));
      const rate = (Math.PI * 2) / (5.1 * sc * amp);          // phase per stud walked in segment j-1 -> j
      keys._amp.push(amp); keys._rate.push(rate);
      keys._ph.push(keys._ph[j - 1] + L * rate);
    }
  }
  const kp = p3(k.p);
  const seg = n && !n.cut ? i + 1 : i;
  const wph = keys._ph[i] + Math.hypot(pos[0] - kp[0], pos[2] - kp[2]) * (keys._rate[seg] || 0);
  const wamp = keys._amp[seg] || 1;
  return { pos, yaw, a: a || 'idle', prevA, blendW, f: f || 'smile', look: k.look || null, frz, wph, wamp };
}

const M4 = () => new THREE.Matrix4();
const T = (x, y, z) => M4().makeTranslation(x, y, z);
const RX = (d) => M4().makeRotationX(d * D2R), RY = (d) => M4().makeRotationY(d * D2R), RZ = (d) => M4().makeRotationZ(d * D2R);
const mul = (...ms) => ms.reduce((a, b) => a.multiply(b), M4());
function setM(obj, m) { obj.matrixAutoUpdate = false; obj.matrix.copy(m); obj.matrixWorldNeedsUpdate = true; }

function updateCast(t) {
  for (const id in cast) {
    const ch = cast[id], s = ch.s;
    const keys = story.tracks[id] || [{ t: 0, p: [0, -500], yaw: 0 }];
    const st = evalTrack(keys, t, s);
    // never walk in place: a walk pose with no movement plays as standing still
    if (st.frz === null && (st.a === 'walk' || (st.prevA === 'walk' && st.blendW < 1))) {
      const q = evalTrack(keys, Math.max(0, t - 0.05)).pos, q2 = evalTrack(keys, t + 0.05).pos;
      const v = Math.hypot(q2[0] - q[0], q2[2] - q[2]) / 0.1;
      if (v < 0.4) { if (st.a === 'walk') st.a = 'idle'; if (st.prevA === 'walk') st.prevA = 'idle'; }
    }
    const tp = st.frz !== null ? st.frz : t;
    const wph = st.wph + (ch.blinkOff || 0), wamp = st.wamp;
    let P = pose(st.a, tp + ch.blinkOff, s, wph, wamp);
    if (st.blendW < 1) P = blendPose(pose(st.prevA, tp + ch.blinkOff, s, wph, wamp), P, st.blendW);
    const torso = mul(T(st.pos[0], st.pos[1] + P.ty * s + P.bob * s, st.pos[2]), RY(st.yaw), RX(-P.lean));
    setM(ch.parts['Torso'].pivot, torso);
    setM(ch.parts['Right Arm'].pivot, mul(torso.clone(), T(1.5 * s, 0.5 * s, 0), RX(P.ra[0]), RZ(P.ra[1]), T(0, -0.5 * s, 0)));
    setM(ch.parts['Left Arm'].pivot, mul(torso.clone(), T(-1.5 * s, 0.5 * s, 0), RX(P.la[0]), RZ(P.la[1]), T(0, -0.5 * s, 0)));
    setM(ch.parts['Right Leg'].pivot, mul(torso.clone(), T(0.5 * s, -1 * s, 0), RX(P.rl[0]), RZ(P.rl[1]), T(0, -1 * s, 0)));
    setM(ch.parts['Left Leg'].pivot, mul(torso.clone(), T(-0.5 * s, -1 * s, 0), RX(P.ll[0]), RZ(P.ll[1]), T(0, -1 * s, 0)));
    setM(ch.head, mul(torso.clone(), T(0, 1 * s, 0), RY(P.head[1]), RX(P.head[0]), T(0, 0.5 * s, 0)));
    // accessories with show windows
    for (const { a, m } of ch.extras) if (a.show) m.visible = a.show.some(([t0, t1]) => t >= t0 && t < t1);
    // face (blink every ~3.3s for 0.13s)
    const blink = st.frz === null && ((t + ch.blinkOff) % 3.3) < 0.13;
    const key = st.f + (blink ? 'b' : '') + (st.look || '');
    if (key !== ch.faceKey) {
      drawFace(ch.fc.getContext('2d'), story.faces[st.f] || story.faces.smile, ch.c.skin, blink, st.look);
      ch.ftex.needsUpdate = true; ch.faceKey = key;
    }
  }
}

// ------------------------------------------------------------------ camera (identical maths in Cinematic.client.luau)
const ease = { linear: (u) => u, inOut: (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2), out: (u) => 1 - Math.pow(1 - u, 3), in: (u) => u * u * u };
function shotAt(t) { let s = story.shots[0]; for (const sh of story.shots) if (t >= sh.t0) s = sh; return s; }
function cameraAt(t) {
  const sh = shotAt(t);
  let pos, look, fov;
  if (sh.keys) {
    const ks = sh.keys;
    let i = 0; while (i + 1 < ks.length && ks[i + 1].t <= t) i++;
    const a = ks[i], b = ks[Math.min(i + 1, ks.length - 1)];
    const u = b.t > a.t ? Math.min(1, Math.max(0, (t - a.t) / (b.t - a.t))) : 0;
    pos = a.pos.map((v, j) => v + (b.pos[j] - v) * u); look = a.look.map((v, j) => v + (b.look[j] - v) * u); fov = a.fov + (b.fov - a.fov) * u;
  } else {
    const u = Math.min(1, Math.max(0, (t - sh.t0) / (sh.t1 - sh.t0)));
    const e = ease[sh.ease](u);
    pos = sh.from.pos.map((v, j) => v + (sh.to.pos[j] - v) * e); look = sh.from.look.map((v, j) => v + (sh.to.look[j] - v) * e);
    fov = sh.fov[0] + (sh.fov[1] - sh.fov[0]) * e;
  }
  // handheld shake + kick punch
  const TAU = Math.PI * 2, sn = Math.sin;
  let a = sh.shake || 0;
  let kickD = 0;
  if (sh.kick && t >= sh.kick[0]) kickD = Math.exp(-(t - sh.kick[0]) * 7) * sh.kick[1];
  const ox = a * (0.6 * sn(TAU * 0.9 * t) + 0.4 * sn(TAU * 2.3 * t + 1.3)) + kickD * 0.22 * sn(TAU * 13 * t);
  const oy = a * (0.6 * sn(TAU * 1.1 * t + 0.7) + 0.4 * sn(TAU * 2.9 * t + 2.1)) + kickD * 0.18 * sn(TAU * 11 * t + 1);
  const oz = a * 0.5 * sn(TAU * 0.7 * t + 2.4);
  pos = [pos[0] + ox, pos[1] + oy, pos[2] + oz];
  look = [look[0] + ox * 0.5, look[1] + oy * 0.5, look[2] + oz * 0.5];
  fov *= 1 - 0.07 * kickD;
  return { pos, look, fov, sh };
}

// ------------------------------------------------------------------ lighting presets
let curLight = '';
function applyLight(name) {
  if (name === curLight) return; curLight = name;
  const L = story.lights[name];
  const c = (a) => color3(a);
  const raw = (a) => new THREE.Color(a[0] / 255, a[1] / 255, a[2] / 255);
  skyMat.uniforms.top.value.copy(raw(L.skyTop)); skyMat.uniforms.bottom.value.copy(raw(L.skyBottom));
  skyMat.uniforms.sunDir.value.set(...L.sunDir).normalize(); skyMat.uniforms.sunCol.value.copy(raw(L.sun));
  sun.color.copy(c(L.sun)); sun.intensity = L.sunPower;
  hemi.color.copy(c(L.skyTop).lerp(new THREE.Color(1, 1, 1), 0.55)); hemi.groundColor.copy(c(L.outdoor)); hemi.intensity = name === 'dawn' ? 0.75 : 0.9;
  amb.color.copy(c(L.ambient)); amb.intensity = name === 'dawn' ? 0.7 : 0.45;
  scene.fog.color.copy(c(L.fog)); scene.fog.near = L.fogStart; scene.fog.far = L.fogEnd;
  stars.visible = name === 'dawn' || !!L.stars;
  if (window.cloudMat) { window.cloudMat.emissiveIntensity = name === 'dawn' ? 0.08 : name === 'golden' ? 0.4 : 0.55; window.cloudMat.emissive.copy(c(L.fog)); }
  const sat = 1 + L.saturation, con = 1 + L.contrast;
  renderer.domElement.style.filter = `saturate(${sat}) contrast(${con}) brightness(${1 + L.bright})`;
  document.getElementById('tint').style.background = `rgba(${L.tint},1)`;
}

// ------------------------------------------------------------------ captions
const capEl = document.getElementById('cap');
let capKey = '';
function updateCaption(t) {
  let cur = null;
  for (const c of story.captions) if (t >= c.t) cur = c;
  if (!cur || !cur.words.length) { capEl.innerHTML = ''; capKey = ''; return; }
  const key = cur.t + '';
  if (key !== capKey) {
    capEl.innerHTML = cur.words.map(([w, col]) => `<span style="color:${col || '#ffffff'}">${w.replace(/</g, '&lt;')}</span>`).join(' ');
    capKey = key;
  }
  const u = (t - cur.t) / 0.14;
  const sc = u >= 1 ? 1 : u < 0.6 ? 0.6 + (1.12 - 0.6) * (u / 0.6) : 1.12 - 0.12 * ((u - 0.6) / 0.4);
  capEl.style.transform = `translate(-50%,-50%) scale(${sc})`;
}

// ------------------------------------------------------------------ main entry
window.renderAt = (t) => {
  updateGroups(t);
  updateCast(t);
  const cam = cameraAt(t);
  applyLight(cam.sh.light);
  camera.position.set(...cam.pos);
  camera.lookAt(...cam.look);
  camera.fov = cam.fov; camera.updateProjectionMatrix();
  sky.position.copy(camera.position); stars.position.copy(camera.position);
  // shadow frustum around what the camera looks at
  const L = story.lights[cam.sh.light];
  const tgt = new THREE.Vector3(...cam.look);
  const dist = camera.position.distanceTo(tgt);
  const ext = Math.min(160, Math.max(18, dist * 1.3));
  const sd = new THREE.Vector3(...L.sunDir).normalize();
  sun.position.copy(tgt).addScaledVector(sd, 300);
  sun.target.position.copy(tgt);
  const sc = sun.shadow.camera; sc.left = -ext; sc.right = ext; sc.top = ext; sc.bottom = -ext; sc.near = 1; sc.far = 700; sc.updateProjectionMatrix();
  updateCaption(t);
  renderer.render(scene, camera);
  return true;
};
window.storyDuration = story.duration;
window.dbgCam = () => ({ p: camera.position.toArray().map(v=>+v.toFixed(2)), fov: camera.fov, near: [...Object.values(cast)].map(c=>[c.c.name, +c.parts.Torso.pivot.matrix.elements[12].toFixed(1), +c.parts.Torso.pivot.matrix.elements[14].toFixed(1)]).filter(x=>Math.hypot(x[1]-camera.position.x,x[2]-camera.position.z)<4) });
window.ready = true;
