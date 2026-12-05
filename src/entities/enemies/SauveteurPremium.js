// Sauveteur Premium (Baggersee, le lac, 2026, fiche docs/designs/niveau-baggersee.md) : robot maître-nageur de BlingCo
// qui verbalise les baigneurs « non premium ». Sbire du kit Sbire.js qui reste au sec (les eaux nageables le bloquent) ;
// il lance une bouée-lasso qui attire l'Ultra vers lui (Projectile, option pull). Sans design : placeholder gris étiqueté.
import { Sbire } from './Sbire.js';
import { Projectile } from '../props/Projectile.js';

export class SauveteurPremium extends Sbire {
  constructor(game, opts) { super(game, { ...opts, kind: 'sauveteur', label: 'SAUVETEUR' }); }
  shoot() {
    const S = this.S; this.game.audio.play('throw');
    this.game.add(new Projectile(this.game, { x: this.x + this.fx * 0.9, z: this.z + this.fz * 0.9, face: this.face,
      speed: S.projSpeed, dmg: S.dmg, shape: S.shape, y: 1.1, spin: 8, r: 0.4, pull: S.pull }));
  }
}
