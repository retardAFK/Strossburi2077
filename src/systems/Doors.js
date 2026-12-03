// Portes du décor (layout.doors) : apparence selon le style, ouverture animée, collision.
//   { id, rect: [x0, x1, z0, z1], open?, style?, color? }
//   style 'rideau'    : rideau métallique qui s'enroule vers le haut (défaut, toute la hauteur du mur)
//         'palissade' : panneaux de chantier en bois, s'enfoncent dans le sol
//         'grille'    : grille métallique ajourée (on voit à travers), s'enfonce dans le sol
//         'porte'     : porte de service de couleur (`color`, ex. '#7a3cff') sous un linteau, pivote sur ses gonds
// Le reste du jeu ne lit que `open` et `box` (collision) : l'apparence peut changer sans toucher aux scripts.
import * as THREE from 'three';
import { canvasTex } from './Textures.js';
import { TUNING } from '../data/tuning.js';

const planks = g => {
  g.fillStyle = '#b98a52'; g.fillRect(0, 0, 16, 16);
  g.fillStyle = '#8a5f34'; for (let x = 0; x < 16; x += 4) g.fillRect(x, 0, 1, 16);
  g.fillStyle = '#d8b07a'; g.fillRect(0, 3, 16, 1); g.fillRect(0, 12, 16, 1);
};
const bars = g => {
  g.clearRect(0, 0, 16, 16); g.fillStyle = '#4a5068';
  for (let x = 1; x < 16; x += 4) g.fillRect(x, 0, 2, 16);
  g.fillRect(0, 0, 16, 2); g.fillRect(0, 14, 16, 2);
};
const shutter = g => { g.fillStyle = '#7a7f92'; g.fillRect(0, 0, 16, 16); g.fillStyle = '#5a5f72'; for (let y = 0; y < 16; y += 3) g.fillRect(0, y, 16, 1); };
const panel = color => g => {
  g.fillStyle = '#3a3448'; g.fillRect(0, 0, 16, 16);              // cadre
  g.fillStyle = color; g.fillRect(1, 1, 14, 15);                  // battant
  g.fillStyle = 'rgba(255,255,255,0.25)'; g.fillRect(3, 3, 10, 1); g.fillRect(3, 9, 10, 1);
  g.fillStyle = '#f4d35e'; g.fillRect(12, 8, 2, 2);               // poignée
};
const lintel = g => { g.fillStyle = '#3a3448'; g.fillRect(0, 0, 16, 16); g.fillStyle = '#4a4458'; g.fillRect(0, 13, 16, 3); };

// h : hauteur (null = hauteur du mur) ; how : 'roll' | 'sink' | 'swing'
const STYLES = {
  rideau: { h: null, how: 'roll', tex: () => shutter, rep: (w, H) => [w / 2, H / 2] },
  palissade: { h: 2.6, how: 'sink', tex: () => planks, rep: w => [w / 2, 1] },
  grille: { h: 3.2, how: 'sink', tex: () => bars, rep: w => [w / 1.2, 1], see: true },
  porte: { h: 3.2, how: 'swing', tex: d => panel(d.color || '#7a3cff'), rep: () => [1, 1] }
};

export function buildDoor(world, d, wallH) {
  const [x0, x1, z0, z1] = d.rect, w = Math.abs(x1 - x0), dz = Math.abs(z1 - z0);
  const st = STYLES[d.style] || STYLES.rideau, H = d.h ?? st.h ?? wallH, span = Math.max(w, dz); // d.h : hauteur propre
  const [rx, ry] = st.rep(span, H);
  const mat = new THREE.MeshLambertMaterial({ map: canvasTex(16, 16, st.tex(d), rx, ry, true) });
  if (st.see) { mat.alphaTest = 0.5; mat.side = THREE.DoubleSide; }
  const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, alongX = w >= dz;
  let m;
  if (st.how === 'swing') { // battant fin accroché à un bout (gonds), linteau fixe jusqu'en haut du mur
    const th = Math.min(Math.min(w, dz), 0.25), leaf = new THREE.Mesh(new THREE.BoxGeometry(alongX ? w : th, H, alongX ? th : dz), mat);
    m = new THREE.Group();
    if (alongX) { m.position.set(Math.min(x0, x1), 0, cz); leaf.position.set(w / 2, H / 2, 0); }
    else { m.position.set(cx, 0, Math.max(z0, z1)); leaf.position.set(0, H / 2, -dz / 2); }
    m.add(leaf);
    const top = new THREE.Mesh(new THREE.BoxGeometry(w, wallH - H, dz), new THREE.MeshLambertMaterial({ map: canvasTex(16, 16, lintel, 1, 1, true) }));
    top.position.set(cx, (wallH + H) / 2, cz); world.scene.add(top);
  } else {
    m = new THREE.Mesh(new THREE.BoxGeometry(w, H, dz), mat); m.position.set(cx, H / 2, cz);
  }
  world.scene.add(m);
  const box = world.game.collision.addBox(x0, x1, z0, z1, 'door');
  const door = { box, m, open: !!d.open, t: d.open ? 1 : 0, how: st.how, H, wallH };
  box.on = !door.open;
  updateDoor(door, 0);
  return door;
}

// avance l'animation vers l'état demandé (open) ; t = 0 fermée, 1 ouverte
export function updateDoor(d, dt) {
  d.t = Math.max(0, Math.min(1, d.t + (d.open ? dt : -dt) * TUNING.door.speed));
  const m = d.m;
  if (d.how === 'roll') { // s'enroule vers le haut sans dépasser du mur, même en extérieur
    const h = Math.max(0.02, 1 - d.t * 0.94); m.scale.y = h; m.position.y = d.wallH - d.wallH * h / 2;
  } else if (d.how === 'sink') { // s'enfonce sous le sol
    m.position.y = d.H / 2 - d.t * (d.H + 0.1); m.visible = d.t < 1;
  } else { // pivote sur ses gonds (le passage reste libre : la collision suit `open`, pas le battant)
    m.rotation.y = d.t * TUNING.door.swing;
  }
}
