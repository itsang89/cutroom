import * as THREE from 'three';
import { makeHuman } from './human.js';
import { materials } from './materials.js';
import { glowSprite, sparks, rippleOverlay, solid, placard } from './props.js';
import { kf, lerp, smooth, easeOut, easeIn, easeInOut, range, V, cam, place, shake, ikArm } from './anim.js';

// ---------- timing (from audio/vo.words.json, hand-grouped to 1-3 words) ----------
export const CAPTIONS = [
  [0.16, "She can't read"], [0.80, 'a word'], [1.20, 'of English'],
  [2.24, 'But she just'], [2.80, 'built this'], [3.36, 'whole bed'], [4.08, 'by herself'],
  [5.20, 'You see'], [5.68, 'earlier'], [6.40, 'she opened'], [7.12, 'the box'], [7.44, 'and found'], [7.92, 'the manual'],
  [8.80, 'Not one'], [9.28, 'sentence'], [10.08, 'Just pictures'],
  [11.12, 'IKEA draws'], [12.16, 'its instructions'], [13.12, 'without words'], [14.32, 'on purpose'],
  [15.52, 'so one manual'], [16.64, 'works in'], [17.04, 'any language'],
  [18.00, 'Count the pieces'], [19.04, 'Turn the'], [19.44, 'little key'], [20.24, 'Copy the drawing'],
  [21.52, 'She moved'], [21.92, 'to this country'], [22.80, 'three days ago'],
  [24.00, 'Everything here'], [24.72, 'speaks'], [25.12, 'a language'], [25.68, "she doesn't"],
  [26.64, 'Except this'],
  [27.52, 'Tonight'], [28.08, 'in her'], [28.40, 'new home'], [29.28, 'she sleeps'], [30.00, 'in a bed'], [30.56, 'she built'], [31.04, 'herself', 31.9],
];
export const DURATION = 33.6;           // voice ends 31.5 s, then the end card holds
export const FADES = [[4.98, 5.14, 5.18, 5.34]]; // dip into the "You see, earlier" flashback

// ---------- helpers ----------
const idle = (t, k = 1) => Math.sin(t * 1.6) * 0.012 * k;
const STAND = {
  lSh: [0.05, 0, 0.16], rSh: [0.05, 0, -0.16], lEl: [-0.25, 0, 0], rEl: [-0.25, 0, 0],
  lHip: [0, 0, 0.07], rHip: [0, 0, -0.07], lAn: [0, 0, -0.07], rAn: [0, 0, 0.07],
};
function handsOnHips(h) {
  for (const [s, k] of [[1, 'l'], [-1, 'r']]) {
    h.root.updateMatrixWorld(true);
    const T = h.root.localToWorld(V(s * 0.21, 0.98, 0.03));
    const P = h.root.localToWorld(V(s * 0.75, 1.15, -0.25));
    const hint = h.root.localToWorld(V(-s, 0, 0)).sub(h.root.getWorldPosition(V(0, 0, 0)));
    ikArm(h, k, T, P, hint);
  }
}
// both hands hold an object at local point c (grandma space), w apart
function holdAt(h, c, w = 0.3) {
  for (const [s, k] of [[1, 'l'], [-1, 'r']]) {
    h.root.updateMatrixWorld(true);
    const T = h.root.localToWorld(V(c[0] + s * w / 2, c[1], c[2]));
    const P = h.root.localToWorld(V(s * 0.6, 0.7, -0.3));
    const hint = h.root.localToWorld(V(0, 1, 0)).sub(h.root.getWorldPosition(V(0, 0, 0)));
    ikArm(h, k, T, P, hint);
  }
}

// grandma: the engine's cartoon person, recoloured, no beard, grey bun and glasses
function grandma() {
  const h = makeHuman('none');
  const M = materials();
  const hair = new THREE.MeshStandardMaterial({ color: 0xd9d6d2, roughness: 0.8 });
  const cardigan = new THREE.MeshStandardMaterial({ color: 0xc4566f, roughness: 0.9, bumpMap: M.cloth.bumpMap, bumpScale: 1.2 });
  h.root.traverse(m => {
    if (!m.isMesh) return;
    if (m.material === M.beard || (m.material.transparent && m.material.opacity < 0.3)) m.visible = false;
    else if (m.material === M.hair) m.material = hair;
    else if (m.material === M.cloth) m.material = cardigan;
  });
  const pants = new THREE.MeshStandardMaterial({ color: 0x4a4f63, roughness: 0.9 });
  for (const k of ['lHip', 'rHip']) h.j[k].traverse(m => { if (m.isMesh && m.material === cardigan) m.material = pants; });
  const head = h.j.head;
  const lids = head.children.filter(m => m.geometry?.parameters?.radius === 0.0168);
  h.closeEyes = (v) => lids.forEach(l => { l.rotation.x = 0.25 + v * 1.5; l.scale.setScalar(1 + 0.15 * v); });
  const bun = new THREE.Mesh(new THREE.SphereGeometry(0.06, 24, 16), hair); bun.position.set(0, 0.19, -0.07); head.add(bun);
  const rim = new THREE.MeshStandardMaterial({ color: 0x3a2a24, roughness: 0.4 });
  for (const s of [-1, 1]) {
    const g = new THREE.Mesh(new THREE.TorusGeometry(0.025, 0.004, 8, 24), rim); g.position.set(s * 0.036, 0.11, 0.1); head.add(g);
  }
  const br = new THREE.Mesh(new THREE.BoxGeometry(0.022, 0.004, 0.004), rim); br.position.set(0, 0.113, 0.103); head.add(br);
  h.root.scale.setScalar(0.92);
  return h;
}
function standGran(h, t, extra = {}) {
  const p = { ...STAND, ...extra };
  p.chest = [idle(t) + (extra.chest?.[0] || 0), extra.chest?.[1] || 0, extra.chest?.[2] || 0];
  h.setPose(p);
}
function lyingGran(h) {
  h.setPose({ lSh: [0, 0, 0.1], rSh: [0, 0, -0.1], lEl: [-0.3, 0, 0], rEl: [-0.3, 0, 0] });
  h.root.rotation.x = -Math.PI / 2;
}

function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const ctx = c.getContext('2d'); draw(ctx, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  t.redraw = (fn) => { fn(ctx, w, h); t.needsUpdate = true; };
  return t;
}
// wordless instruction page: step number, parts, arrows, "4x" screw count, a hex key. p = how much is drawn (0..1)
function drawPage(ctx, w, h, step = 1, p = 1) {
  ctx.fillStyle = '#fbfaf6'; ctx.fillRect(0, 0, w, h);
  ctx.strokeStyle = '#1b1b1b'; ctx.fillStyle = '#1b1b1b'; ctx.lineWidth = w * 0.012; ctx.lineCap = ctx.lineJoin = 'round';
  const k = (a, b) => range(p, a, b);
  ctx.font = `900 ${w * 0.16}px sans-serif`; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  if (p > 0.02) ctx.fillText(String(step), w * 0.07, h * 0.04);
  const line = (pts, a, b) => { const q = k(a, b); if (q <= 0) return; ctx.beginPath(); ctx.moveTo(...pts[0]);
    const n = (pts.length - 1) * q; for (let i = 1; i <= Math.ceil(n); i++) { const f = Math.min(1, n - (i - 1)); ctx.lineTo(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)); } ctx.stroke(); };
  const S = (x, y) => [x * w, y * h];
  if (step % 2) { // bed frame in isometric
    line([S(.18, .62), S(.62, .78), S(.88, .66), S(.44, .5), S(.18, .62)], 0.05, 0.4);
    line([S(.18, .62), S(.18, .42), S(.44, .3), S(.44, .5)], 0.2, 0.45);
    line([S(.3, .56), S(.74, .72)], 0.35, 0.5); line([S(.37, .53), S(.81, .69)], 0.38, 0.52);
    line([S(.6, .25), S(.6, .4)], 0.5, 0.6); line([S(.55, .35), S(.6, .41), S(.65, .35)], 0.55, 0.62);
  } else { // two boards and a joint
    line([S(.14, .58), S(.5, .7), S(.5, .78), S(.14, .66), S(.14, .58)], 0.05, 0.35);
    line([S(.56, .4), S(.86, .3), S(.86, .38), S(.56, .48), S(.56, .4)], 0.15, 0.4);
    line([S(.52, .52), S(.6, .47)], 0.4, 0.5); line([S(.55, .44), S(.6, .47), S(.56, .52)], 0.45, 0.55);
  }
  // screw + "4x"
  if (k(.6, .7) > 0) { line([S(.2, .2), S(.2, .32)], 0.6, 0.68); ctx.beginPath(); ctx.arc(w * .2, h * .195, w * .035, 0, Math.PI * 2 * k(.6, .7)); ctx.stroke(); }
  if (p > 0.72) { ctx.font = `800 ${w * 0.075}px sans-serif`; ctx.fillText('4x', w * .27, h * .2); }
  // hex key
  line([S(.66, .12), S(.66, .2), S(.82, .2)], 0.75, 0.9);
  // rounded frame
  if (p > 0.95) { ctx.lineWidth = w * 0.006; ctx.strokeRect(w * .05, h * .87, w * .9, h * .08); ctx.beginPath(); ctx.arc(w * .14, h * .91, w * .025, 0, 7); ctx.fill(); }
}
function pageTex(step, p = 1) { return canvasTex(512, 700, (c, w, h) => drawPage(c, w, h, step, p)); }

// a booklet: cover + open pages; returns { g, left, right, flip(page plane hinged on the spine) }
function booklet(scale = 1, steps = [1, 2, 3]) {
  const g = new THREE.Group();
  const W = 0.21 * scale, H = 0.29 * scale;
  const mat = (tex) => new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85, side: THREE.DoubleSide });
  const left = new THREE.Mesh(new THREE.PlaneGeometry(W, H), mat(pageTex(steps[0])));
  left.position.x = -W / 2; g.add(left);
  const right = new THREE.Mesh(new THREE.PlaneGeometry(W, H), mat(pageTex(steps[2] ?? steps[1])));
  right.position.x = W / 2; g.add(right);
  const flip = new THREE.Group(); g.add(flip);
  const fFront = new THREE.Mesh(new THREE.PlaneGeometry(W, H), new THREE.MeshStandardMaterial({ map: pageTex(steps[1]), roughness: 0.85, side: THREE.FrontSide }));
  fFront.position.set(W / 2, 0, 0.002); flip.add(fFront);
  const fBack = new THREE.Mesh(new THREE.PlaneGeometry(W, H), new THREE.MeshStandardMaterial({ map: pageTex(steps[0] + 1), roughness: 0.85, side: THREE.BackSide }));
  fBack.position.set(W / 2, 0, 0.002); flip.add(fBack);
  const cover = solid(g, [W * 2.04, H * 1.03, 0.006 * scale], [0, 0, -0.004 * scale], 0xf2e6c9);
  cover.castShadow = false;
  left.castShadow = right.castShadow = false;
  return { g, left, right, flip, W, H };
}
// closed manual (cover up)
function closedManual(scale = 1) {
  const g = new THREE.Group();
  const W = 0.21 * scale, H = 0.29 * scale;
  solid(g, [W, H, 0.012 * scale], [0, 0, 0], 0xf4f1ea);
  const face = new THREE.Mesh(new THREE.PlaneGeometry(W * 0.96, H * 0.96), new THREE.MeshStandardMaterial({ map: pageTex(1), roughness: 0.8 }));
  face.position.z = 0.0065 * scale; g.add(face);
  return g;
}

// signs: english word -> squiggle (what she sees)
function scribbleTex(bg) {
  return canvasTex(512, 200, (ctx, w, h) => {
    ctx.fillStyle = bg; ctx.fillRect(0, 0, w, h); ctx.strokeStyle = '#fff'; ctx.lineWidth = 14; ctx.lineCap = 'round';
    ctx.beginPath();
    for (let x = 50; x <= w - 50; x += 4) ctx.lineTo(x, h / 2 + Math.sin(x * 0.09) * 26 + Math.sin(x * 0.031) * 14);
    ctx.stroke();
  });
}
function sign(parent, word, w, hgt, pos, bg) {
  const g = new THREE.Group(); g.position.set(...pos); parent.add(g);
  const a = placard(g, [word], w, hgt, [0, 0, 0], bg);
  const b = new THREE.Mesh(new THREE.PlaneGeometry(w, hgt), new THREE.MeshBasicMaterial({ map: scribbleTex(bg), toneMapped: false }));
  b.rotation.y = Math.PI; g.add(b);
  return g;
}

// bed: birch frame, white mattress, blue blanket. parts exposed for assembly shots
const BIRCH = 0xe3c08f, BIRCH2 = 0xcfa874;
function bed(parent, { mattress = true, blanket = true } = {}) {
  const g = new THREE.Group(); parent.add(g);
  const head = solid(g, [1.12, 0.95, 0.07], [0, 0.48, -1.03], BIRCH2);
  const foot = solid(g, [1.12, 0.42, 0.07], [0, 0.21, 1.03], BIRCH2);
  const railL = solid(g, [0.06, 0.2, 2.0], [-0.53, 0.25, 0], BIRCH);
  const railR = solid(g, [0.06, 0.2, 2.0], [0.53, 0.25, 0], BIRCH);
  const slats = [];
  for (let i = 0; i < 8; i++) slats.push(solid(g, [1.0, 0.025, 0.11], [0, 0.31, -0.85 + i * 0.243], 0xeed2a8));
  const parts = { head, foot, railL, railR, slats };
  if (mattress) { parts.mat = solid(g, [1.0, 0.18, 1.96], [0, 0.42, 0], 0xf4f3ef); parts.pillow = solid(g, [0.62, 0.12, 0.36], [0, 0.56, -0.74], 0xffffff, true); }
  if (blanket) parts.blanket = solid(g, [1.06, 0.07, 1.25], [0, 0.53, 0.38], 0x3b6fb6);
  return { g, ...parts };
}
function room(s, { floor = 0xc9a37a, wall = 0xe9e1d3, night = false } = {}) {
  solid(s, [30, 0.1, 30], [0, -0.05, 0], floor);
  solid(s, [30, 6, 0.2], [0, 3, -1.6], wall);
  solid(s, [30, 0.12, 0.05], [0, 0.06, -1.48], 0xffffff);
  const win = solid(s, [0.9, 1.1, 0.02], [-1.6, 1.75, -1.48], night ? 0x1b2a55 : 0xbfe0ff);
  win.material.emissive = new THREE.Color(night ? 0x0c1638 : 0x9cc8f0); win.material.emissiveIntensity = night ? 0.6 : 0.9;
  for (const [sx, sy, x, y] of [[1.0, 0.06, -1.6, 2.3], [1.0, 0.06, -1.6, 1.2], [0.06, 1.1, -2.1, 1.75], [0.06, 1.1, -1.1, 1.75], [0.04, 1.1, -1.6, 1.75]]) solid(s, [sx, sy, 0.05], [x, y, -1.46], 0xffffff);
  return win;
}
function stage(makeStage, opts = {}) {
  const scene = makeStage({ shadowSize: opts.shadow || 3, sun: opts.sun ?? 2.4, sunDir: opts.sunDir || [-3, 6, 4] });
  scene.userData.key.shadow.mapSize.set(1024, 1024);
  if (opts.night) {
    const u = scene.userData.sky.material.uniforms;
    u.top.value.set(0x0e1630); u.mid.value.set(0x1b2a50); u.horizon.value.set(0x2c406e); u.floorC.value.set(0x1c2846);
    scene.userData.key.color.set(0x9db4ff); scene.environmentIntensity = 0.35;
  }
  return scene;
}
function ring(scene, color = 0xe0242c) {
  const m = new THREE.Mesh(new THREE.RingGeometry(0.9, 1, 64), new THREE.MeshBasicMaterial({ color, transparent: true, side: THREE.DoubleSide, depthWrite: false, toneMapped: false }));
  scene.add(m); return m;
}
const pulse = (m, t, t0, size = 1) => { const k = range(t, t0, t0 + 0.55); m.scale.setScalar(0.05 + size * easeOut(k)); m.material.opacity = k > 0 && k < 1 ? 0.9 * (1 - k) : 0; };

// ============ 1. HOOK: English signs turn to squiggles around her (0 - 2.24) ============
function s1({ makeStage }) {
  const scene = stage(makeStage, { shadow: 2 });
  const g = grandma(); scene.add(g.root);
  const signs = [
    sign(scene, 'EXIT', 0.36, 0.14, [-0.42, 2.05, -0.5], '#1f8a4c'),
    sign(scene, 'PUSH', 0.3, 0.12, [0.16, 1.98, -0.8], '#2c5fb8'),
    sign(scene, 'OPEN', 0.32, 0.13, [-0.36, 1.25, -0.3], '#c23b3b'),
    sign(scene, 'SALE', 0.28, 0.12, [0.17, 1.3, -0.6], '#d9852b'),
    sign(scene, 'TAXI', 0.3, 0.12, [0.0, 2.3, -1.0], '#e0b320'),
  ];
  const c = cam(34);
  return { scene, camera: c, update(t) {
    standGran(g, t, { neck: [0.05, lerp(-0.25, 0.3, smooth(range(t, 0.3, 1.8))), 0], head: [0.08, 0, 0.05] });
    g.setMouth(0.25 * smooth(range(t, 1.0, 1.4)));
    signs.forEach((s, i) => {
      const f = easeInOut(range(t, 0.85 + i * 0.1, 1.25 + i * 0.1));
      s.rotation.y = Math.PI * f + 0.15 * Math.sin(t * 2 + i);
      s.rotation.z = 0.05 * Math.sin(t * 3 + i);
    });
    const k = easeOut(range(t, 0, 2.24)), sh = shake(t, 1.2);
    place(c, [0.25 - 0.3 * k + sh[0], 1.55 + sh[1], 2.5 - 0.65 * k], [0, 1.5, 0]);
    return { dof: { focus: 2.2 - 0.6 * k, aperture: 0.004, maxblur: 0.008 } };
  } };
}
// ============ 2. Low-angle orbit: finished bed, hands on hips (2.24 - 5.20) ============
function s2({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3 });
  room(scene);
  const b = bed(scene);
  const g = grandma(); g.root.position.set(0.95, 0, 0.7); g.root.rotation.y = -0.5; scene.add(g.root);
  const stars = [0, 1, 2, 3].map(i => { const s = glowSprite(0xfff1b0, 0.0); s.position.set(-0.4 + i * 0.27, 0.75 + (i % 2) * 0.25, 0.4 - i * 0.2); scene.add(s); return s; });
  const c = cam(44);
  return { scene, camera: c, update(t) {
    standGran(g, t, { chest: [-0.05, 0, 0], neck: [-0.05, -0.2, 0], lHip: [0, 0, 0.12], rHip: [0, 0, -0.12], lAn: [0, 0, -0.12], rAn: [0, 0, 0.12] });
    handsOnHips(g);
    g.setMouth(0.12);
    stars.forEach((s, i) => { const k = range(t, 1.1 + i * 0.18, 1.7 + i * 0.18); s.scale.setScalar(0.35 * Math.sin(Math.PI * k)); });
    const a = lerp(0.9, 0.1, easeInOut(range(t, 0, 2.96)));
    place(c, [0.3 + 4.9 * Math.sin(a), lerp(0.55, 1.0, t / 3), 0.2 + 4.9 * Math.cos(a)], [0.3, 0.75, 0]);
    return { dof: { focus: 3.5, aperture: 0.0012, maxblur: 0.005 } };
  } };
}
// ============ 3. Flashback: box on the floor, lid opens (5.20 - 7.44) ============
function boxScene(scene) {
  const box = new THREE.Group(); box.position.set(0, 0, 0.3); scene.add(box);
  const card = 0xb8875a;
  solid(box, [1.1, 0.03, 2.1], [0, 0.015, 0], card);
  for (const [sx, sz, x, z] of [[0.03, 2.1, -0.55, 0], [0.03, 2.1, 0.55, 0], [1.1, 0.03, 0, -1.05], [1.1, 0.03, 0, 1.05]]) solid(box, [sx, 0.16, sz], [x, 0.08, z], card);
  for (let i = 0; i < 4; i++) solid(box, [0.95, 0.025, 1.9], [0, 0.04 + i * 0.027, 0], [BIRCH, BIRCH2][i % 2]);
  const hinge = new THREE.Group(); hinge.position.set(-0.55, 0.16, 0); box.add(hinge);
  const lid = solid(hinge, [1.12, 0.03, 2.12], [0.56, 0.015, 0], 0xc69767);
  solid(lid, [0.3, 0.6, 0.15], [0, 0.6, 0.05], 0xffffff).visible = false;
  return { box, hinge };
}
function s3({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3 });
  room(scene);
  const { hinge } = boxScene(scene);
  const g = grandma(); g.root.position.set(0.95, 0, -0.55); g.root.rotation.y = -1.0; scene.add(g.root);
  const man = closedManual(1); man.rotation.x = -Math.PI / 2; man.position.set(0.05, 0.17, 0.5); scene.add(man);
  const c = cam(40);
  return { scene, camera: c, update(t) {
    const open = easeOut(range(t, 1.2, 1.9));
    hinge.rotation.z = 1.95 * open;
    standGran(g, t, { chest: [0.15 * open, 0, 0], neck: [0.35, 0, 0], head: [0.2, 0, 0], lSh: [-0.3 * open, 0, 0.2], lEl: [-0.5 * open, 0, 0] });
    g.setMouth(0.3 * open);
    const k = easeInOut(range(t, 0, 2.24));
    place(c, [lerp(-1.5, -1.1, k), lerp(3.2, 2.7, k), lerp(3.6, 3.1, k)], [0.3, 0.65, -0.05]);
    return {};
  } };
}
// ============ 4. Reverse angle from inside the box: manual rises toward her face (7.44 - 8.80) ============
function s4({ makeStage }) {
  const scene = stage(makeStage, { shadow: 2, sunDir: [-1, 6, 2] });
  room(scene);
  boxScene(scene).hinge.rotation.z = 1.95;
  const g = grandma(); g.root.position.set(0.15, 0, -1.0); scene.add(g.root);
  const man = closedManual(1.4); scene.add(man);
  const glow = glowSprite(0xfff0c0, 0.0); scene.add(glow);
  const c = cam(42);
  return { scene, camera: c, update(t) {
    const up = easeOut(range(t, 0.05, 1.0));
    standGran(g, t, { chest: [0.1, 0, 0], neck: [0.2, 0, 0], head: [0.15, 0, 0] });
    g.setMouth(0.35 * up);
    g.root.updateMatrixWorld(true);
    const hp = g.root.localToWorld(V(0, 1.12, 0.36));
    man.position.set(lerp(0.1, hp.x, up), lerp(0.2, hp.y, up), lerp(0.2, hp.z, up));
    man.rotation.set(lerp(-Math.PI / 2, -0.5, up), 0, Math.sin(t * 2) * 0.08 * (1 - up));
    if (up > 0.8) holdAt(g, [0, 1.08, 0.34], 0.36);
    glow.position.copy(man.position); glow.position.z += 0.05; glow.scale.setScalar(0.45 * up);
    const sh = shake(t, 1.5);
    place(c, [0.35 + sh[0], 0.45 + 0.12 * t, 0.75], [0.15, 1.3, -1.0]);
    return { dof: { focus: 2.0, aperture: 0.004, maxblur: 0.008 }, bloom: 0.45 };
  } };
}
// ============ 5. Over the shoulder: pages flip, pictures only (8.80 - 11.12) ============
function s5({ makeStage }) {
  const scene = stage(makeStage, { shadow: 2 });
  room(scene, { floor: 0xb99168 });
  const table = new THREE.Group(); scene.add(table);
  solid(table, [1.0, 0.05, 0.7], [0, 0.48, 0], 0xf0eadf);
  for (const [x, z] of [[-0.45, -0.3], [0.45, -0.3], [-0.45, 0.3], [0.45, 0.3]]) solid(table, [0.04, 0.48, 0.04], [x, 0.24, z], 0xf0eadf);
  const bk = booklet(1.5, [2, 3, 4]); bk.g.rotation.x = -Math.PI / 2; bk.g.position.set(0, 0.512, 0); scene.add(bk.g);
  const g = grandma(); g.root.position.set(0.05, 0, 0.75); g.root.rotation.y = Math.PI; scene.add(g.root);
  const c = cam(38);
  return { scene, camera: c, update(t) {
    g.setPose({ ...STAND, pelvis: [0, 0, 0], drop: -0.36, lHip: [-1.5, 0, 0.1], rHip: [-1.5, 0, -0.1], lKn: [1.5, 0, 0], rKn: [1.5, 0, 0], chest: [0.25, 0, 0], neck: [0.3, 0, 0], head: [0.2, 0, 0] });
    holdAt(g, [0, 0.6, 0.55], 0.5);
    bk.flip.rotation.y = -Math.PI * easeInOut(range(t, 0.45, 1.05));
    const k = easeInOut(range(t, 0, 2.32));
    place(c, [lerp(0.75, 0.6, k), lerp(1.85, 1.6, k), lerp(1.45, 1.15, k)], [lerp(-0.05, -0.08, k), 0.5, -0.02]);
    return { dof: { focus: c.position.distanceTo(V(0, 0.5, 0)), aperture: 0.01, maxblur: 0.012 } };
  } };
}
// ============ 6. Giant manual draws itself, grandma tiny below (11.12 - 14.32) ============
function giantPage(scene) {
  const tex = pageTex(1, 0);
  const g = new THREE.Group(); scene.add(g);
  solid(g, [1.62, 2.22, 0.08], [0, 0, -0.045], 0xf2e6c9);
  const page = new THREE.Mesh(new THREE.PlaneGeometry(1.55, 2.12), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.9 }));
  page.receiveShadow = true; g.add(page);
  return { g, page, tex };
}
function s6({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3, sunDir: [-2, 6, 6] });
  const { g, tex } = giantPage(scene); g.position.set(0, 1.25, 0); g.rotation.y = 0.25;
  const gr = grandma(); gr.root.position.set(-0.55, 0, 0.75); gr.root.rotation.y = 0.6; gr.root.scale.setScalar(0.5); scene.add(gr.root);
  const pencil = new THREE.Group(); scene.add(pencil);
  solid(pencil, [0.05, 0.5, 0.05], [0, 0.27, 0], 0xf2c230); solid(pencil, [0.035, 0.07, 0.035], [0, 0.02, 0], 0x222222, true);
  const c = cam(40);
  return { scene, camera: c, update(t) {
    const p = range(t, 0.15, 2.9);
    tex.redraw((ctx, w, h) => drawPage(ctx, w, h, 1, p));
    standGran(gr, t, { neck: [-0.45, 0, 0], head: [-0.25, 0, 0] });
    gr.setMouth(0.4);
    g.updateMatrixWorld(true);
    const tip = g.localToWorld(V(lerp(-0.5, 0.5, (p * 3.7) % 1), lerp(0.6, -0.5, p), 0.06));
    pencil.position.copy(tip); pencil.rotation.set(0.5, 0, -0.5 + 0.1 * Math.sin(t * 20)); pencil.visible = p > 0 && p < 1;
    const k = easeInOut(range(t, 0, 3.2));
    place(c, [lerp(1.0, 0.4, k), lerp(0.55, 0.9, k), lerp(4.6, 4.0, k)], [0, 1.15, 0]);
    return {};
  } };
}
// ============ 7. "On purpose": low reverse angle, red force ripple across the page (14.32 - 15.52) ============
function s7({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3, sunDir: [3, 6, 4] });
  const { g, page } = giantPage(scene); g.position.set(0, 1.25, 0); g.rotation.y = -0.45;
  page.material.map.redraw((ctx, w, h) => drawPage(ctx, w, h, 1, 1));
  const rip = rippleOverlay(page); rip.material.uniforms.uRings.value = 45; rip.material.uniforms.uSpot.value = 0.12;
  const c = cam(36);
  return { scene, camera: c, update(t) {
    const k = range(t, 0.15, 1.1), u = rip.material.uniforms;
    u.uRadius.value = 1.6 * easeOut(k); u.uAmp.value = k > 0 ? 1 - k * 0.7 : 0; u.uTime.value = t;
    const sh = shake(t, 3 * Math.max(0, 1 - Math.abs(t - 0.2) * 4));
    place(c, [lerp(-1.6, -1.3, t) + sh[0], 0.3 + sh[1], lerp(2.6, 2.3, t)], [0.0, 1.35, 0]);
    return { bloom: 0.5 };
  } };
}
// ============ 8. One manual, every language orbits it (15.52 - 18.00) ============
function s8({ makeStage }) {
  const scene = stage(makeStage, { shadow: 2 });
  const man = closedManual(3); man.position.set(0, 1.2, 0); scene.add(man);
  const words = ['Hello', 'Hola', 'Bonjour', '你好', 'Hallo', 'Ciao', 'Olá', 'こんにちは', 'Привет', 'Merhaba'];
  const cols = ['#e2544b', '#2f7fd6', '#f0a530', '#39a96b', '#8c5bd6', '#e06aa0', '#1d9aa8', '#d9682b', '#4a63c9', '#7a9a2e'];
  const bubbles = words.map((w, i) => placard(scene, [w], 0.42, 0.17, [0, 0, 0], cols[i]));
  const glow = glowSprite(0xfff3c8, 1.6); glow.position.set(0, 1.2, -0.1); scene.add(glow);
  const c = cam(40);
  return { scene, camera: c, update(t) {
    const k = easeInOut(range(t, 0, 2.48));
    place(c, [0.2 * k, lerp(0.7, 2.0, k), lerp(4.8, 4.2, k)], [0, 1.2, 0]);
    man.rotation.y = 0.4 * Math.sin(t * 1.2);
    bubbles.forEach((b, i) => {
      const a = i / words.length * Math.PI * 2 + t * 0.9;
      const r = 0.45 * easeOut(range(t, i * 0.06, 0.5 + i * 0.06));
      b.position.set(Math.sin(a) * r, 1.2 + (i - 4.5) * 0.14, Math.cos(a) * r);
      b.lookAt(c.position);
    });
    return { bloom: 0.3 };
  } };
}
// ============ 9. Top-down: count the pieces (18.00 - 19.04) ============
function s9({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3, sunDir: [-2, 8, 2] });
  solid(scene, [30, 0.1, 30], [0, -0.05, 0], 0xc9a37a);
  const items = [];
  const add = (size, pos, col) => { const m = solid(scene, size, pos, col); items.push(m); return m; };
  add([0.06, 0.04, 2.0], [-0.9, 0.02, 0], BIRCH); add([0.06, 0.04, 2.0], [-0.72, 0.02, 0], BIRCH);
  add([1.12, 0.05, 0.6], [0.25, 0.025, -0.75], BIRCH2); add([1.12, 0.05, 0.42], [0.25, 0.025, -0.12], BIRCH2);
  for (let i = 0; i < 6; i++) add([1.0, 0.02, 0.1], [0.25, 0.01, 0.3 + i * 0.15], 0xeed2a8);
  const tags = items.slice(0, 6).map((m, i) => placard(scene, [String(i + 1)], 0.16, 0.16, [m.position.x, 0.12, m.position.z], '#e0242c'));
  tags.forEach(tg => { tg.rotation.x = -Math.PI / 2; });
  const c = cam(44);
  return { scene, camera: c, update(t) {
    tags.forEach((tg, i) => tg.scale.setScalar(easeOut(range(t, 0.05 + i * 0.12, 0.2 + i * 0.12)) * (1 + 0.15 * Math.sin(t * 9 + i))));
    const a = 0.3 * t;
    place(c, [0.3 * Math.sin(a), 3.9 - 0.4 * t, 0.3 * Math.cos(a) + 0.01], [0, 0, 0.1], a);
    return {};
  } };
}
// ============ 10. Macro: the little hex key turns (19.04 - 20.24) ============
function s10({ makeStage }) {
  const scene = stage(makeStage, { shadow: 1, sunDir: [-2, 5, 3] });
  solid(scene, [0.4, 0.42, 0.07], [0, 0.21, 0], BIRCH2);           // headboard edge
  solid(scene, [0.06, 0.2, 0.6], [0.12, 0.25, 0.33], BIRCH);       // rail meets it
  const boltHead = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.008, 24), new THREE.MeshStandardMaterial({ color: 0xb8c2cc, metalness: 0.9, roughness: 0.3 }));
  boltHead.rotation.z = Math.PI / 2; boltHead.position.set(0.152, 0.25, 0.12); scene.add(boltHead);
  const key = new THREE.Group(); key.position.set(0.16, 0.25, 0.12); scene.add(key);
  const steel = new THREE.MeshStandardMaterial({ color: 0x2b2d33, metalness: 0.8, roughness: 0.35 });
  const a1 = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.006, 0.07, 6), steel); a1.rotation.z = Math.PI / 2; a1.position.x = 0.035; key.add(a1);
  const a2 = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.006, 0.17, 6), steel); a2.position.set(0.07, 0.085, 0); key.add(a2);
  const r = ring(scene); r.rotation.y = Math.PI / 2; r.position.set(0.155, 0.25, 0.12);
  const fx = sparks(30, { speed: 0.35, gravity: -1.5, life: 0.5, size: 0.006, color: [1, 0.85, 0.6], dir: V(1, 0.3, 0) });
  fx.position.set(0.16, 0.25, 0.12); scene.add(fx);
  const c = cam(34);
  return { scene, camera: c, update(t) {
    key.rotation.x = -Math.PI * 1.6 * easeInOut(range(t, 0.1, 0.95));
    pulse(r, t, 0.9, 0.12); fx.update(t - 0.9);
    const sh = shake(t, 2 * Math.max(0, 1 - Math.abs(t - 0.92) * 5));
    place(c, [lerp(0.78, 0.66, t) + sh[0], lerp(0.5, 0.44, t) + sh[1], lerp(0.5, 0.6, t)], [0.17, 0.3, 0.12]);
    return { dof: { focus: 0.8, aperture: 0.015, maxblur: 0.01 }, bloom: 0.4 };
  } };
}
// ============ 11. Copy the drawing: page in front, real frame snaps together behind (20.24 - 21.52) ============
function s11({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3 });
  room(scene);
  const b = bed(scene, { mattress: false, blanket: false });
  const pg = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.57), new THREE.MeshStandardMaterial({ map: pageTex(1), roughness: 0.85 }));
  scene.add(pg);
  const c = cam(38);
  return { scene, camera: c, update(t) {
    const k = easeOut(range(t, 0.15, 0.85));
    b.railL.position.x = -0.53 - 0.7 * (1 - k); b.railR.position.x = 0.53 + 0.7 * (1 - k);
    b.foot.position.z = 1.03 + 0.8 * (1 - easeOut(range(t, 0.35, 1.0)));
    b.slats.forEach((s, i) => { s.position.y = 0.31 + 1.2 * (1 - easeOut(range(t, 0.5 + i * 0.05, 0.8 + i * 0.05))); });
    const cp = [lerp(1.6, 1.35, t), 1.3, lerp(3.4, 3.1, t)];
    place(c, cp, [0, 0.3, 0]);
    // page held near the camera, lower left
    const fwd = V(0, 0.3, 0).sub(V(...cp)).normalize(), right = V().crossVectors(fwd, V(0, 1, 0)).normalize();
    pg.position.copy(V(...cp).addScaledVector(fwd, 0.9).addScaledVector(right, -0.13).add(V(0, -0.12, 0)));
    pg.lookAt(c.position);
    const focus = t < 0.25 ? 0.9 : lerp(0.9, 3.3, smooth(range(t, 0.25, 0.6)));
    return { dof: { focus, aperture: 0.01, maxblur: 0.012 } };
  } };
}
// ============ 12. Three days ago: suitcase, calendar, plane past the window (21.52 - 24.00) ============
function s12({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3 });
  const win = room(scene, { wall: 0xdcd6cc });
  const sc = new THREE.Group(); sc.position.set(0.1, 0, -0.4); scene.add(sc);
  solid(sc, [0.5, 0.42, 0.26], [0, 0.23, 0], 0x2f6fa8); solid(sc, [0.2, 0.03, 0.04], [0, 0.46, 0], 0x222222);
  const tag = solid(sc, [0.08, 0.11, 0.01], [0.2, 0.32, 0.14], 0xf4e9c9); tag.rotation.z = 0.3;
  const cal = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.42), new THREE.MeshStandardMaterial({ map: canvasTex(256, 256, (ctx, w, h) => {
    ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, w, h); ctx.fillStyle = '#e0242c'; ctx.fillRect(0, 0, w, 50);
    ctx.strokeStyle = '#bbb'; ctx.lineWidth = 2;
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) ctx.strokeRect(16 + j * 56, 62 + i * 46, 56, 46);
  }), roughness: 0.8 }));
  cal.position.set(0.5, 1.6, -1.49); scene.add(cal);
  const xs = [0, 1, 2].map(i => { const x = placard(scene, ['✕'], 0.09, 0.09, [0.5 - 0.165 + i * 0.11, 1.6 + 0.07, -1.47], '#ffffff', '#e0242c'); return x; });
  const plane = new THREE.Group(); scene.add(plane);
  solid(plane, [0.22, 0.035, 0.035], [0, 0, 0], 0xffffff); solid(plane, [0.05, 0.01, 0.22], [0, 0, 0], 0xffffff);
  const g = grandma(); g.root.position.set(0.1, 0, -0.05); scene.add(g.root);
  const c = cam(40);
  return { scene, camera: c, update(t) {
    g.setPose({ ...STAND, drop: -0.48, lHip: [-1.45, 0, 0.12], rHip: [-1.45, 0, -0.12], lKn: [1.45, 0, 0], rKn: [1.45, 0, 0], chest: [0.15 + idle(t), 0, 0], neck: [0.1, -0.45 + 0.1 * smooth(range(t, 1.0, 2.0)), 0], lSh: [-0.5, 0, 0.1], rSh: [-0.5, 0, -0.1], lEl: [-0.9, 0, 0], rEl: [-0.9, 0, 0] });
    g.root.position.y = 0.0;
    xs.forEach((x, i) => x.scale.setScalar(easeOut(range(t, 1.3 + i * 0.18, 1.45 + i * 0.18))));
    plane.position.set(lerp(-2.3, -0.9, range(t, 0, 2.4)), 1.85 + 0.12 * range(t, 0, 2.4), -1.45);
    const k = easeInOut(range(t, 0, 2.48));
    place(c, [lerp(-0.8, -0.35, k), lerp(1.6, 1.3, k), lerp(3.5, 2.6, k)], [0.0, 1.05, -0.6]);
    return { dof: { focus: 2.8 - 0.8 * k, aperture: 0.002, maxblur: 0.006 } };
  } };
}
// ============ 13. Reaction close-up: English everywhere (24.00 - 26.64) ============
function s13({ makeStage }) {
  const scene = stage(makeStage, { shadow: 2 });
  const g = grandma(); scene.add(g.root);
  const W = ['RENT DUE', 'PLATFORM 4', 'FORM 27-B', 'NO ENTRY', 'TICKETS', 'PUSH', 'BUS 12', 'SIGN HERE'];
  const C = ['#c23b3b', '#2c5fb8', '#6b6b6b', '#c23b3b', '#1f8a4c', '#2c5fb8', '#d9852b', '#6b4bb8'];
  const signs = W.map((w, i) => sign(scene, w, 0.26, 0.095, [0, 0, 0], C[i]));
  const c = cam(34);
  return { scene, camera: c, update(t) {
    standGran(g, t, { neck: [0.05, 0.35 * Math.sin(t * 2.2), 0], head: [0.1, 0, 0.06 * Math.sin(t * 3)] });
    g.setMouth(0.15 + 0.15 * Math.sin(t * 4));
    const sh = shake(t, 1.6);
    place(c, [0.3 * Math.sin(t * 0.5) + sh[0], 1.66 + sh[1], lerp(1.9, 1.6, t / 2.64)], [0, 1.66, 0]);
    signs.forEach((s, i) => {
      const a = i / W.length * Math.PI * 2 + t * 0.7;
      const r = lerp(1.1, 0.42, easeOut(range(t, 0, 1.6)));
      s.position.set(Math.sin(a) * r * 0.3 - 0.12, 1.86 + (i % 3) * 0.12 + 0.04 * Math.sin(a * 2 + t), Math.cos(a) * r - 0.15);
      s.lookAt(c.position);
      s.rotateY(Math.PI * easeInOut(range(t, 1.7 + i * 0.07, 2.1 + i * 0.07))); // they turn to squiggles
    });
    return { dof: { focus: c.position.z, aperture: 0.003, maxblur: 0.006 } };
  } };
}
// ============ 14. "Except this": reverse angle, the manual in her hands glows (26.64 - 27.52) ============
function s14({ makeStage }) {
  const scene = stage(makeStage, { shadow: 2, sunDir: [2, 6, 5] });
  const g = grandma(); g.root.rotation.y = 0.35; scene.add(g.root);
  const man = closedManual(1.3); scene.add(man);
  const glow = glowSprite(0xffe4a0, 0.5); scene.add(glow);
  const fall = [0, 1, 2, 3].map(i => sign(scene, ['BUS 12', 'RENT DUE', 'PUSH', 'NO ENTRY'][i], 0.3, 0.11, [0, 0, 0], '#6b6b6b'));
  const c = cam(36);
  return { scene, camera: c, update(t) {
    standGran(g, t, { neck: [0.3, 0, 0], head: [0.15, 0, 0] });
    g.root.updateMatrixWorld(true);
    const hp = g.root.localToWorld(V(0, 1.18, 0.34));
    man.position.copy(hp); man.rotation.set(-0.75, 0.35, 0);
    holdAt(g, [0, 1.12, 0.32], 0.27);
    g.setMouth(0.22);
    glow.position.copy(hp).add(V(0, 0.02, 0.05)); glow.scale.setScalar(0.2 + 0.2 * easeOut(range(t, 0, 0.5)));
    fall.forEach((s, i) => { s.position.set(-0.55 + i * 0.36, 2.0 - 2.4 * easeIn(range(t, 0.0 + i * 0.05, 0.75)), -0.4 - (i % 2) * 0.3); s.rotation.set(0.8 * t, Math.PI, 0.6 * t * (i % 2 ? 1 : -1)); });
    place(c, [lerp(0.55, 0.65, t), lerp(0.85, 0.95, t), lerp(1.55, 1.4, t)], [0.05, 1.35, 0]);
    return { bloom: 0.45, dof: { focus: 1.4, aperture: 0.004, maxblur: 0.006 } };
  } };
}
// ============ 15. Night: the room, lamp on, she's in the bed (27.52 - 29.28) ============
function nightRoom(scene) {
  room(scene, { floor: 0x6e5a4a, wall: 0x5b6684, night: true });
  const b = bed(scene);
  const g = grandma(); lyingGran(g); g.root.position.set(0, 0.56, 0.82); scene.add(g.root);
  b.blanket.scale.set(1.1, 0.2, 1.5); b.blanket.position.set(0, 0.62, 0.3);
  solid(scene, [0.4, 0.5, 0.36], [0.85, 0.25, -0.8], BIRCH2);
  const lampShade = solid(scene, [0.22, 0.2, 0.22], [0.85, 0.75, -0.85], 0xffe2a8, true);
  lampShade.material.emissive = new THREE.Color(0xffc870); lampShade.material.emissiveIntensity = 1.6;
  solid(scene, [0.03, 0.2, 0.03], [0.85, 0.58, -0.85], 0x444444);
  const lamp = new THREE.PointLight(0xffc27a, 3.2, 4, 1.6); lamp.position.set(0.85, 0.9, -0.7); scene.add(lamp);
  const mn = closedManual(1); mn.rotation.set(-Math.PI / 2, 0, 0.3); mn.position.set(0.85, 0.508, -0.68); scene.add(mn);
  const moon = glowSprite(0xdfe8ff, 0.5); moon.position.set(-1.45, 2.0, -1.44); scene.add(moon);
  return { g, b, lampShade, lamp };
}
function s15({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3, night: true, sun: 0.9, sunDir: [-4, 6, -1] });
  const { g } = nightRoom(scene);
  const c = cam(40);
  return { scene, camera: c, update(t) {
    g.setMouth(0);
    const k = easeInOut(range(t, 0, 1.76));
    place(c, [lerp(2.6, 2.1, k), lerp(2.4, 2.1, k), lerp(2.6, 2.1, k)], [0, 0.5, -0.35]);
    return { exposure: 0.95, bloom: 0.7 };
  } };
}
// ============ 16. Close on her face, crane up over the bed she built (29.28 - end) ============
function s16({ makeStage }) {
  const scene = stage(makeStage, { shadow: 3, night: true, sun: 0.9, sunDir: [-4, 6, -1] });
  const { g } = nightRoom(scene);
  const c = cam(38);
  return { scene, camera: c, update(t) {
    g.setMouth(0); g.closeEyes(smooth(range(t, 0.9, 1.6)));
    const k = easeInOut(range(t, 0.3, 4.2));
    place(c, [lerp(0.25, 1.4, k), lerp(1.05, 2.7, k), lerp(-0.25, 2.5, k)], [lerp(0, 0.2, k), lerp(0.6, 0.5, k), lerp(-0.72, -0.35, k)]);
    return { exposure: 0.95, bloom: 0.7, dof: { focus: c.position.distanceTo(V(0, 0.6, -0.7)), aperture: 0.003 * (1 - k), maxblur: 0.006 } };
  } };
}

const cuts = [0, 2.24, 5.20, 7.44, 8.80, 11.12, 14.32, 15.52, 18.00, 19.04, 20.24, 21.52, 24.00, 26.64, 27.52, 29.28, DURATION];
export const SHOTS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16]
  .map((build, i) => ({ start: cuts[i], end: cuts[i + 1], build }));
