// L'épée de satin (docs/designs/epee-satin.md, modèle tools/blender/epee_satin.py) : en main (pivot handN) ou dans le
// dos (pivot torso, quand l'arc ou un autre objet à deux mains est en main), traînée qui suit la pointe pendant les coups,
// traîne de l'écharpe qui flotte, lueur de la lame qui se charge. Visuel seulement : les règles sont dans Ultra.js.
import * as THREE from 'three';
import { tint } from '../../systems/Animator.js';
import { TUNING } from '../../data/tuning.js';

const P = TUNING.epee, D2R = Math.PI / 180;

// position et rotation données en repère Blender (rotation XYZ, degrés) → repère Three : (x, y, z) → (x, z, -y),
// rotation (rx, ry, rz) → Euler (rx, rz, -ry) dans l'ordre 'YZX'. roll : rotation du poignet (axe Z Blender), en plus.
function orient(o, { pos: [x, y, z], rot: [rx, ry, rz] }, roll = 0) {
  o.position.set(x, z, -y);
  o.rotation.set(rx * D2R, (rz + roll) * D2R, -ry * D2R, 'YZX');
}

export class EpeeSatin {
  constructor(game, player) {
    this.game = game; this.p = player; this.where = null; this.glow = 0;
    this.model = game.assets.protos.epee_satin ? game.assets.instance('epee_satin') : null;
    this.J = this.model?.userData.J || {};
    this.trail = new Trail(game.renderer.scene);
    this.tip = new THREE.Vector3(); this.mid = new THREE.Vector3();
  }
  // where : 'hand' | 'back' | null (cachée) ; roll en degrés ; trail : la traînée suit la pointe ; glow : 0..1
  update({ where, roll = 0, trail = false, glow = 0 }) {
    const m = this.model; if (!m) return;
    const J = this.p.obj.userData.J;
    const parent = where === 'hand' ? J.handN : where === 'back' ? J.torso : null;
    if (parent && m.parent !== parent) parent.add(m);
    if (!parent && m.parent) m.parent.remove(m);
    this.where = where;
    if (where === 'hand') orient(m, P.hand, roll);
    else if (where === 'back') orient(m, P.back);
    // la traîne de l'écharpe flotte (plus fort pendant les coups)
    if (this.J.tail) {
      const t = this.game.time, a = P.tailSway * D2R * (trail ? 1.8 : 1);
      this.J.tail.rotation.set(Math.cos(t * 3.7) * a * 0.6, 0, Math.sin(t * 5) * a);
    }
    if (glow !== this.glow) { this.glow = glow; tint(m, P.glow, glow * 0.9); }
    if (glow >= 1 && parent && Math.random() < 0.3) {                          // lame chargée : la pointe scintille
      this.tipWorld(this.tip); this.game.particles.burst(this.tip.x, this.tip.y, this.tip.z, 1, P.glow, 1.2);
    }
    if (trail && parent && this.J.tip) {
      this.J.tip.getWorldPosition(this.tip); (this.J.epee || m).getWorldPosition(this.mid);
      this.trail.push(this.tip, this.mid.lerp(this.tip, 0.35));
    } else this.trail.fade();
  }
  // pointe de la lame, en coordonnées du monde (particules de la charge, transformation)
  tipWorld(v = new THREE.Vector3()) { return this.J.tip ? this.J.tip.getWorldPosition(v) : v.set(this.p.x, 2.4, this.p.z); }
}

// Traînée : un ruban entre les dernières positions de la pointe et d'un point de la lame, blanc vers bleu, qui s'efface
class Trail {
  constructor(scene) {
    const n = this.n = P.trail.points, g = new THREE.BufferGeometry();
    this.pos = new Float32Array(n * 6); this.pts = [];
    g.setAttribute('position', new THREE.BufferAttribute(this.pos, 3));
    const col = new Float32Array(n * 6), a = new THREE.Color(P.trail.head), b = new THREE.Color(P.trail.tail), c = new THREE.Color();
    for (let i = 0; i < n; i++) { c.copy(a).lerp(b, i / (n - 1)); c.toArray(col, i * 6); c.toArray(col, i * 6 + 3); }
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
    const idx = [];
    for (let i = 0; i < n - 1; i++) { const k = i * 2; idx.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); }
    g.setIndex(idx);
    this.mesh = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: P.trail.opacity,
      side: THREE.DoubleSide, depthWrite: false, fog: false }));
    this.mesh.frustumCulled = false; this.mesh.visible = false; scene.add(this.mesh);
  }
  push(a, b) {
    this.pts.unshift([a.clone(), b.clone()]);
    if (this.pts.length > this.n) this.pts.pop();
    this.draw();
  }
  fade() { if (this.pts.length) this.pts.pop(); this.draw(); }
  draw() {
    const m = this.pts.length; this.mesh.visible = m > 1;
    if (m < 2) return;
    for (let i = 0; i < this.n; i++) {
      const [a, b] = this.pts[Math.min(i, m - 1)];
      a.toArray(this.pos, i * 6); b.toArray(this.pos, i * 6 + 3);
    }
    this.mesh.geometry.attributes.position.needsUpdate = true;
  }
}
