// Bouée (générique, eaux nageables, systems/Swim.js) : bouée de repos jaune qui flotte (l'endurance s'y recharge : sa
// position est aussi dans layout.swim.bouees), ou ligne de flotteurs (line : [x0, z0, x1, z1], un flotteur tous les
// `step` m, couleurs alternées) tendue sur une corde, qui barre la surface (sa collision 'rambarde' est dans le layout).
// opts : { x, z, y (niveau de l'eau), line?, step? }. Pièce générique, pas de design dédié.
import * as THREE from 'three';
import { Entity } from '../Entity.js';

export class Bouee extends Entity {
  constructor(game, { x = 0, z = 0, y = 0, line = null, step = 2.5 }) {
    super(game, { x, z, r: 0.5, hp: 1 });
    Object.assign(this, { waterY: y, floats: [] });
    this.obj = new THREE.Group();
    const mat = c => new THREE.MeshLambertMaterial({ color: c });
    if (line) {
      const [x0, z0, x1, z1] = line, len = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(len / step));
      const rope = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.05, len), mat(0xf4f2ee));
      rope.position.set((x0 + x1) / 2, y + 0.12, (z0 + z1) / 2); rope.rotation.y = Math.atan2(x1 - x0, z1 - z0); this.obj.add(rope);
      const geo = new THREE.SphereGeometry(0.22, 8, 6), gold = mat(0xe0b040), blue = mat(0x1c2440);
      for (let i = 0; i <= n; i++) this.addFloat(new THREE.Mesh(geo, i % 2 ? blue : gold), x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * i / n);
    } else {
      const b = new THREE.Group();
      const s = new THREE.Mesh(new THREE.SphereGeometry(0.55, 10, 8), mat(0xffc83a)); b.add(s);
      const band = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.08, 5, 12), mat(0xf4f2ee)); band.rotation.x = Math.PI / 2; b.add(band);
      this.addFloat(b, x, z);
    }
    game.renderer.scene.add(this.obj);
  }
  addFloat(m, x, z) { m.position.set(x, this.waterY + 0.1, z); m.userData.phase = this.floats.length * 0.7; this.obj.add(m); this.floats.push(m); }
  takeHit() {}
  update(dt) {
    this.time += dt;
    for (const m of this.floats) m.position.y = this.waterY + 0.1 + Math.sin(this.time * 2 + m.userData.phase) * 0.06; // elles dansent
  }
}
