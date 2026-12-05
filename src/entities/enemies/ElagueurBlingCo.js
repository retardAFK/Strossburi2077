// Élagueur BlingCo (Baggersee, la forêt, 2026, fiche docs/designs/niveau-baggersee.md) : robot-bûcheron à scie circulaire
// qui coupe les vrais arbres et plante les faux. Sbire du kit Sbire.js qui charge en ligne droite ; gag : quand sa charge
// rate (TUNING.sbires.elagueur.sawMiss), il scie un arbre en plastique et le facture. Sans design : placeholder gris étiqueté.
import { Sbire } from './Sbire.js';
import { rng } from '../../core/Random.js';

export class ElagueurBlingCo extends Sbire {
  constructor(game, opts) {
    super(game, { ...opts, kind: 'elagueur', label: 'ÉLAGUEUR' });
    const recover = this.states.recover, self = this;
    this.states.recover = { ...recover, enter() {
      const line = self.game.levelTexts.sawMiss;
      if (!self.hitDone && line && rng() < self.S.sawMiss) { self.game.bubble(self, line, 1.4); self.game.events.emit('elagueur:miss', self); }
    } };
  }
}
