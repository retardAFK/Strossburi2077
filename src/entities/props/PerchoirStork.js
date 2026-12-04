// Endroit spécial pour Stork (générique, décision « endroits spéciaux » de docs/decisions.md) : quelque chose de haut que
// seul le piqué de la cigogne atteint (ici une bannière où une écharpe est coincée). Quand Stork suit l'Ultra et que
// l'Ultra est à moins de TUNING.perchoir.range, le piqué est proposé ({use}) ; à l'impact : 'perchoir:done' (id).
// Pas de design : panneau violet de maquette grise, écharpe bleu et blanc en haut, étiquette PLACEHOLDER.
// opts : { id, x, z, y (hauteur de l'impact), label }.
import * as THREE from 'three';
import { Entity } from '../Entity.js';
import { placeholderLabel } from '../../systems/Placeholder.js';
import { TUNING } from '../../data/tuning.js';

export class PerchoirStork extends Entity {
  constructor(game, { id, x, z, y = 3.5, label = 'PERCHOIR' }) {
    super(game, { x, z, r: 0.3, hp: 1 });
    Object.assign(this, { id, done: false, offered: false, storkY: 0 });
    this.y = y;
    this.obj = new THREE.Group(); this.obj.position.set(x, y, z);
    const flag = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.6), new THREE.MeshLambertMaterial({ color: 0x7a3cff, side: THREE.DoubleSide }));
    flag.position.y = -0.4; this.obj.add(flag);
    this.scarf = new THREE.Group(); this.scarf.position.set(0.6, 0.45, 0.08); this.obj.add(this.scarf);
    [0x1f5fd0, 0xf4f6ff, 0x1f5fd0].forEach((c, i) => {
      const b = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.16, 0.08), new THREE.MeshBasicMaterial({ color: c }));
      b.position.x = (i - 1) * 0.22; this.scarf.add(b);
    });
    this.obj.add(placeholderLabel(game, label, 0.9));
    game.renderer.scene.add(this.obj);
  }
  stork() { return this.game.entities.find(e => e.isStork && e.stateName === 'follow'); }
  takeHit() {}
  // impact du bec : l'écharpe tombe
  hitByStork() {
    this.done = true; this.offered = false; this.scarf.visible = false;
    this.game.particles.burst(this.x, this.y, this.z, 16, 0xf4f6ff, 5);
    this.game.events.emit('perchoir:done', this.id);
  }
  update(dt) {
    this.time += dt;
    if (this.done) return;
    this.scarf.rotation.z = Math.sin(this.time * 3) * 0.15;
    const p = this.game.player, near = Math.hypot(p.x - this.x, p.z - this.z) < TUNING.perchoir.range;
    const s = this.offered ? this.game.entities.find(e => e.isStork) : this.stork();
    if (near && s && !this.offered) { this.offered = true; s.offer(this, () => this.hitByStork()); }
    else if (!near && this.offered) { this.offered = false; if (s?.offerT?.target === this) s.cancelOffer(); }
  }
}
