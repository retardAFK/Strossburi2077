// Drone-bouée péage (Baggersee, le lac, 2026, fiche docs/designs/niveau-baggersee.md) : bouée à hélice et compteur
// « 5 BC / min ». Elle patrouille sur une ligne (a → b) et fonce sur l'Ultra quand il nage à portée ; elle reste dans sa
// zone d'eau (zone : rect). Pas de combat dans l'eau : on l'évite, ou on l'abat à l'arc depuis un appui (TUNING.drone.hp).
// Machine à états : patrol, windup, dash, recover, hurt, die. Sans design : placeholder gris étiqueté.
import { Enemy } from './Enemy.js';
import { placeholder } from '../../systems/Placeholder.js';
import { TUNING } from '../../data/tuning.js';

const D = TUNING.drone;

export class DroneBouee extends Enemy {
  // opts : { x, z, group, a: [x, z], b: [x, z], zone: [x1, x2, z1, z2] }
  constructor(game, opts) {
    super(game, { ...opts, r: D.radius, hp: D.hp });
    Object.assign(this, { a: opts.a || [this.x, this.z], b: opts.b || [this.x, this.z], wp: 1, baseScale: 1, overWater: true });
    const z = opts.zone; this.zone = z ? [Math.min(z[0], z[1]), Math.max(z[0], z[1]), Math.min(z[2], z[3]), Math.max(z[2], z[3])] : null;
    this.obj = placeholder(game, 'DRONE-BOUÉE', 0.9, 'boite'); game.renderer.scene.add(this.obj);
    this.states = {
      patrol: { update(dt) {
        const g = this.wp ? this.b : this.a, dx = g[0] - this.x, dz = g[1] - this.z, d = Math.hypot(dx, dz);
        if (d < 0.4) this.wp = 1 - this.wp;
        else { this.faceTo(g[0], g[1], dt * 4); this.x += dx / d * D.speed * dt; this.z += dz / d * D.speed * dt; }
        if (this.player.swimming && this.dist(this.player) < D.view) this.setState('windup');
      } },
      windup: { update(dt) {
        this.telegraph = true; this.faceTo(this.player.x, this.player.z, dt * 8);
        if (this.t > D.windup) this.setState('dash');
      } },
      dash: { enter() { this.hitDone = false; }, update(dt) {
        this.x += this.fx * D.dash * dt; this.z += this.fz * D.dash * dt;
        const p = this.player;
        if (!this.hitDone && p.swimming && this.dist(p) < this.r + p.r + 0.3) { this.hitDone = true; p.takeHit(D.dmg, this.fx, this.fz, D.knock, this); }
        if (this.t > D.dashTime) this.setState('recover');
      } },
      recover: { update() { if (this.t > D.recover) this.setState('patrol'); } },
      hurt: { update() { if (this.t > 0.3) this.setState('recover'); } },
      die: Enemy.dieState(0xffc040)
    };
    this.setState('patrol');
  }
  update(dt) {
    super.update(dt);
    if (this.removed) return;
    if (this.zone) { // reste dans sa zone d'eau
      this.x = Math.min(this.zone[1], Math.max(this.zone[0], this.x));
      this.z = Math.min(this.zone[3], Math.max(this.zone[2], this.z));
    }
    this.y = Math.sin(this.time * 3) * 0.08 - 0.3; this.sync(); // flotte
    if (this.stateName !== 'die') this.obj.userData.model.rotation.y = this.stateName === 'windup' ? this.time * 20 : 0;
  }
}
