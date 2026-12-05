// Plans d'eau du layout (waters) : surface animée + berges (parois) là où l'eau touche la terre.
// Plusieurs rectangles qui se touchent forment une seule rivière (pas de paroi entre deux morceaux d'eau).
// { id, rect, levels, start, tex, bank, walk, swim } : levels = hauteurs (y), start = indice ; tex = matière de l'eau (TEX,
// 'eau' par défaut), bank = matière des berges ('gres' par défaut) ; walk = pas de collision (dessous d'une passerelle) ;
// swim = eau nageable (collision 'swim' : l'Ultra y nage, systems/Swim.js ; les sbires à pied restent au bord).
// Le bassin est bloqué (collision 'water') ; la barque le désactive quand l'Ultra est à bord.
import * as THREE from 'three';
import { TEX } from './Textures.js';

const DEEP = 2.6, EPS = 0.01;
const norm = r => ({ x0: Math.min(r[0], r[1]), x1: Math.max(r[0], r[1]), z0: Math.min(r[2], r[3]), z1: Math.max(r[2], r[3]) });

// morceaux du segment [a, b] qui ne sont pas couverts par les intervalles `cuts`
function subtract(a, b, cuts) {
  let spans = [[a, b]];
  for (const [c, d] of cuts) spans = spans.flatMap(([s, e]) => (d <= s || c >= e) ? [[s, e]] : [[s, c], [d, e]].filter(([u, v]) => v - u > EPS));
  return spans;
}

// côtés du rectangle q à border : [axe, position, début, fin, rotation y de la paroi (tournée vers l'eau)]
function banks(q, others) {
  const touch = (o, side) => side === 'w' ? Math.abs(o.x1 - q.x0) < EPS : side === 'e' ? Math.abs(o.x0 - q.x1) < EPS
    : side === 'n' ? Math.abs(o.z1 - q.z0) < EPS : Math.abs(o.z0 - q.z1) < EPS;
  const out = [];
  for (const [side, axis, pos, a, b, ry] of [['w', 'x', q.x0, q.z0, q.z1, Math.PI / 2], ['e', 'x', q.x1, q.z0, q.z1, -Math.PI / 2],
    ['n', 'z', q.z0, q.x0, q.x1, 0], ['s', 'z', q.z1, q.x0, q.x1, Math.PI]]) {
    const cuts = others.filter(o => touch(o, side)).map(o => axis === 'x' ? [o.z0, o.z1] : [o.x0, o.x1]);
    for (const [s, e] of subtract(a, b, cuts)) out.push([axis, pos, s, e, ry]);
  }
  return out;
}

export function buildWater(world, w, all) {
  const q = norm(w.rect), W = q.x1 - q.x0, D = q.z1 - q.z0, cx = (q.x0 + q.x1) / 2, cz = (q.z0 + q.z1) / 2, S = world.scene;
  const tex = TEX[w.tex || 'eau'](W / 3, D / 3);
  const plane = new THREE.Mesh(new THREE.PlaneGeometry(W, D), new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0.92 }));
  plane.rotation.x = -Math.PI / 2; S.add(plane);
  const others = all.filter(o => o !== w).map(o => norm(o.rect));
  for (const [axis, pos, s, e, ry] of banks(q, others)) {
    const len = e - s, m = new THREE.Mesh(new THREE.PlaneGeometry(len, DEEP),
      new THREE.MeshLambertMaterial({ map: TEX[w.bank || 'gres'](Math.max(len / 4, 0.25), 1) }));
    m.position.set(axis === 'x' ? pos : (s + e) / 2, -DEEP / 2, axis === 'x' ? (s + e) / 2 : pos); m.rotation.y = ry; S.add(m);
  }
  const level = w.start ?? 0;
  const box = world.game.collision.addBox(q.x0, q.x1, q.z0, q.z1, w.swim ? 'swim' : 'water');
  if (w.walk) box.on = false;
  const water = { plane, levels: w.levels, level, y: w.levels[level], box };
  plane.position.set(cx, water.y, cz);
  world.anim.push(t => { tex.offset.set(Math.sin(t * 0.3) * 0.05, t * 0.02); });
  return water;
}
