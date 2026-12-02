// Coups de l'épée de satin (docs/designs/epee-satin.md, planche tools/blender/epee_mouvements.py) : poses clés reprises
// de la planche (mêmes angles, en degrés, voir systems/Animator.js) et états « charge » et « tourbillon » de l'Ultra.
// Combo : chaque coup passe par 3 poses (armé → impact au milieu de la fenêtre de coup → fin), interpolées.
// roll = rotation du poignet (plat de la lame), appliquée à l'épée par EpeeSatin.
import { TUNING } from '../../data/tuning.js';

const P = TUNING.epee, T = TUNING.player;
const G = { hipN: 14, kneeN: -14, hipF: -14, kneeF: -8 }; // jambes fléchies, pied avant

export const SWORD_GUARD = { shN: 25, elN: 70, swN: -15, shF: 30, elF: 60, torso: 6 };
export const CHARGE = { ...G, hipN: 25, kneeN: -35, shN: 35, elN: 5, swN: -85, tw: -50, shF: 40, elF: 70, torso: 10, roll: 90 };
export const SPIN = { ...G, shN: 90, elN: 0, swN: -10, shF: 60, elF: 40, torso: 4, roll: 90 };
// transformation : écharpe tendue à deux mains (le geste du chant), puis levée et raidie, puis l'épée brandie
export const TRANSFO = {
  tendue: { shN: 100, abN: -35, shF: 100, abF: 35, head: -6, torso: -4 },
  levee: { shN: 160, abN: -25, shF: 10, elF: 30, head: -18, torso: -6 },
  epee: { ...G, shN: 160, abN: -25, shF: 30, elF: 100, head: -12, torso: -6, roll: 60 }
};
const C1_FIN = { ...G, shN: 88, swN: 60, tw: 35, shF: 10, elF: 80, torso: 12 };
const KEYS = [
  [{ ...G, shN: 80, elN: 20, swN: -75, tw: -40, shF: 20, elF: 70, torso: 8, roll: -90 },     // 1 : taille, droite → gauche
    { ...G, shN: 88, swN: 10, tw: 10, shF: 25, elF: 70, torso: 14, roll: -90 }, { ...C1_FIN, roll: -90 }],
  [{ ...C1_FIN, roll: 90 }, { ...G, shN: 88, shF: 30, elF: 60, torso: 12, roll: 90 },          // 2 : revers, gauche → droite
    { ...G, shN: 85, swN: -80, tw: -40, shF: 40, elF: 50, torso: 10, roll: 90 }],
  [{ ...G, shN: 175, elN: 30, shF: 150, elF: 40, torso: -10, head: -10 },                     // 3 : vertical, à deux mains
    { ...G, hipN: 40, kneeN: -50, shN: 60, shF: 55, elF: 10, torso: 30, head: 10 },
    { ...G, hipN: 45, kneeN: -60, shN: 40, shF: 40, elF: 20, torso: 38, head: 12 }]
];

const smooth = k => k * k * (3 - 2 * k);
export function mix(a, b, k) {
  const o = {};
  for (const key of new Set([...Object.keys(a), ...Object.keys(b)])) o[key] = (a[key] || 0) + ((b[key] || 0) - (a[key] || 0)) * k;
  return o;
}
// pose du coup i (0, 1, 2) au temps t ; move = TUNING.player.combo[i]
export function comboPose(i, t, move) {
  const [a, b, c] = KEYS[i], mid = (move.active[0] + move.active[1]) / 2;
  return t < mid ? mix(a, b, smooth(t / mid)) : mix(b, c, smooth(Math.min(1, (t - mid) / (move.duration - mid))));
}

// états ajoutés à l'Ultra quand il a l'épée (appelés avec this = l'Ultra)
export const swordStates = {
  // {attack} maintenu à la fin d'un coup : la lame se charge (marche lente, l'Ultra garde son cap) ;
  // relâché une fois chargée = tourbillon, relâché trop tôt = rien ; la roulade annule
  charge: {
    enter() { this.charged = false; this.combo = 0; }, // la charge termine le combo
    update(dt) {
      const I = this.game.input;
      if (I.pressed.roll) { this.rollDir = this.inputDir() || { x: this.fx, z: this.fz }; return this.setState('roll'); }
      if (!I.held.attack) return this.setState(this.charged ? 'spin' : 'idle');
      const dir = this.inputDir();
      if (dir) { this.x += dir.x * T.speed * P.chargeSpeed * dt; this.z += dir.z * T.speed * P.chargeSpeed * dt; this.walkT += dt * 6; }
      if (this.target) this.faceTo(this.target.x, this.target.z);
      if (!this.charged && this.t >= P.charge) { this.charged = true; this.game.audio.play('ting'); this.game.events.emit('player:charged'); }
    }
  },
  // tourbillon : un tour complet, touche tout autour une fois
  spin: {
    enter() { this.hitSet = new Set(); this.game.audio.play('blade'); this.game.events.emit('player:spin'); },
    update() {
      const S = P.spin;
      if (this.t >= S.active[0] && this.t <= S.active[1]) {
        const hits = this.game.combat.swing(this, { range: S.range, arc: -1, dmg: S.dmg, knock: S.knock, targets: this.game.hittables(), hitSet: this.hitSet });
        if (hits.length) { this.game.hitstop = 0.06; this.game.camera.shake = 0.25; }
      }
      if (this.t >= S.duration) this.setState('idle');
    }
  }
};
