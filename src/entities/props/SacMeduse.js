// Sac-méduse (Baggersee, le fond du lac, 2026, fiche docs/designs/niveau-baggersee.md) : sac plastique « BlingCo Lake Mall »
// qui dérive en pulsant autour de son point de départ. Au contact, il colle : l'Ultra est ralenti et perd ½ bretzel.
// Obstacle mobile, pas tuable (ce n'est pas un ennemi : les déchets du centre). Sans design : placeholder gris étiqueté.
import { Entity } from '../Entity.js';
import { placeholder } from '../../systems/Placeholder.js';
import { TUNING } from '../../data/tuning.js';

const M = TUNING.meduse;

export class SacMeduse extends Entity {
  constructor(game, { x, z, phase = 0 }) {
    super(game, { x, z, r: M.radius, hp: 99 });
    Object.assign(this, { home: { x, z }, phase, isHazard: true });
    this.obj = placeholder(game, 'SAC-MÉDUSE', 1.1); game.renderer.scene.add(this.obj);
  }
  takeHit() {} // pas tuable
  update(dt) {
    this.time += dt;
    const k = this.time * M.drift / M.roam + this.phase; // dérive en huit autour du point de départ
    this.x = this.home.x + Math.sin(k) * M.roam; this.z = this.home.z + Math.sin(k * 2) * M.roam * 0.5;
    const s = 1 + Math.sin(this.time * M.pulse) * 0.15; // pulsation
    this.obj.userData.model.scale.set(s, 2 - s, s);
    const p = this.game.player;
    if (p.alive && p.underwater && !(p.inv > 0) && this.dist(p) < this.r + p.r) {
      p.slowDown({ k: M.slow, t: M.slowTime, text: this.game.levelTexts.sticky });
      p.takeHit(M.dmg, (p.x - this.x) / (this.dist(p) || 1), (p.z - this.z) / (this.dist(p) || 1), 4, this);
    }
    this.y = 0.3 + Math.sin(this.time * 1.3 + this.phase) * 0.2; this.sync();
  }
}
