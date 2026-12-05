// Nage et plongée (générique ; premier usage : le lac du Baggersee, fiche docs/designs/niveau-baggersee.md).
// Eaux nageables : les waters du layout marquées swim (collision 'swim' : l'Ultra y entre, les sbires à pied non).
// Données du layout, `swim` : { bouees: [{ x, z }], dives: [{ id, x, z, r, to: { x, z, face }, on? }],
//   under: [rect], surfaces: [{ id, x, z, r, to }], air: [{ x, z, r }], currents: [{ rect, x, z }] }.
// Courant (aspiration des pompes) : dans son rect, l'Ultra est tiré vers (x, z) et l'endurance fond × TUNING.nage.drain.
// En surface : vitesse TUNING.nage.speed, ni attaque ni roulade, objets bloqués sauf le gaffe-grappin (Inventory) ;
// l'endurance baisse, se recharge sur la terre ferme et accroché aux bouées ; à zéro, l'Ultra boit la tasse (retour au
// dernier appui, dégâts). Plongée : {roll} sur un spot de bulles actif → passage scripté vers le fond (zone `under`, un
// « étage » à part : le moteur a un sol plat), jauge d'air rechargée dans les poches d'air ; {roll} sur un spot de
// remontée → retour en surface. Sans air : retour au spot de départ, dégâts.
// Événements : 'swim:enter', 'swim:leave', 'swim:tasse', 'swim:dive' (id), 'swim:surface' (id), 'swim:under' (bool) ; HUD : 'hud:gauge'
// (type, valeur 0..1 ou null), 'hud:tint' (couleur CSS ou null).
import { Collision } from '../core/Collision.js';
import { TUNING } from '../data/tuning.js';

const N = TUNING.nage;
const norm = r => [Math.min(r[0], r[1]), Math.max(r[0], r[1]), Math.max(r[2], r[3]), Math.min(r[2], r[3])];
const near = (p, list) => list.find(s => s.on !== false && Math.hypot(p.x - s.x, p.z - s.z) < (s.r || N.spotR));

export class Swim {
  constructor(game, layout) {
    const d = layout.swim || {};
    Object.assign(this, { game, removed: false, busy: false, stamina: 1, air: 1, last: null, from: null, bubbleT: 0, shown: null });
    this.waters = (layout.waters || []).filter(w => w.swim).map(w => norm(w.rect));
    this.bouees = d.bouees || []; this.dives = d.dives || []; this.surfaces = d.surfaces || []; this.pockets = d.air || [];
    this.under = (d.under || []).map(norm); this.currents = (d.currents || []).map(c => ({ ...c, rect: norm(c.rect) }));
    game.player.overWater = true;
    game.events.on('player:respawn', () => this.reset());
  }
  inWater(x, z) { return this.waters.some(r => Collision.inRect(x, z, r)); }
  spot(id) { return this.dives.find(s => s.id === id) || this.surfaces.find(s => s.id === id); }
  reset() {
    const p = this.game.player, was = p.underwater;
    Object.assign(p, { swimming: false, underwater: false, y: 0 });
    Object.assign(this, { stamina: 1, air: 1, busy: false });
    this.game.events.emit('hud:tint', null); this.gauge(null);
    if (was) this.game.events.emit('swim:under', false); // mort sous l'eau : retour au point de reprise, à l'air libre
  }
  gauge(kind, v) {
    const key = kind ? `${kind}:${Math.round(v * 50)}` : null;
    if (key !== this.shown) { this.shown = key; this.game.events.emit('hud:gauge', kind, kind ? v : null); }
  }
  // passage scripté (plongée, remontée, tasse bue) : fondu au noir, l'Ultra change de place, puis la suite
  go(at, then) {
    const g = this.game, p = g.player; this.busy = true;
    g.events.emit('hud:fade', 1);
    setTimeout(() => {
      Object.assign(p, { x: at.x, z: at.z, face: at.face ?? p.face, vx: 0, vz: 0, target: null }); p.sync();
      g.camera.snapBehind(p.face); g.camera.cut();
      g.events.emit('hud:fade', 0); this.busy = false; then?.();
    }, N.fade * 1000);
  }
  hurt() { const p = this.game.player; p.inv = 0; p.takeHit(N.dmg, 0, 0, 0, null); }
  update(dt) {
    const g = this.game, p = g.player, I = g.input;
    this.bubbles(dt);
    if (!p.alive || this.busy || p.aboard) return;
    const under = this.under.some(r => Collision.inRect(p.x, p.z, r));
    if (under !== !!p.underwater) {
      p.underwater = under; g.events.emit('hud:tint', under ? N.tint : null); g.events.emit('swim:under', under);
      if (under) { this.air = 1; p.swimming = false; p.y = 0; }
    }
    if (under) {
      const pocket = this.pockets.some(a => Math.hypot(p.x - a.x, p.z - a.z) < a.r);
      this.air = pocket ? Math.min(1, this.air + dt / N.airRefill) : this.air - dt / N.air;
      this.gauge('air', Math.max(0, this.air));
      const s = I.pressed.roll && near(p, this.surfaces);
      if (s) return this.go(s.to, () => g.events.emit('swim:surface', s.id));
      if (this.air <= 0) { g.events.emit('swim:tasse'); this.go(this.from || this.last, () => this.hurt()); }
      return;
    }
    if (this.inWater(p.x, p.z)) {
      if (!p.swimming) { p.swimming = true; g.events.emit('swim:enter'); }
      p.y += (-N.sink - p.y) * Math.min(1, dt * 8); // il s'enfonce dans l'eau
      const b = this.bouees.find(o => Math.hypot(p.x - o.x, p.z - o.z) < N.buoyR);
      const c = this.currents.find(o => Collision.inRect(p.x, p.z, o.rect));
      if (c) { const dx = c.x - p.x, dz = c.z - p.z, l = Math.hypot(dx, dz) || 1; p.x += dx / l * N.pull * dt; p.z += dz / l * N.pull * dt; }
      if (b) this.stamina = Math.min(1, this.stamina + dt / N.refill);
      else this.stamina -= dt / N.endurance * (c ? N.drain : 1);
      this.gauge('nage', Math.max(0, this.stamina));
      const s = I.pressed.roll && near(p, this.dives);
      if (s) { this.from = { x: p.x, z: p.z, face: p.face }; return this.go(s.to, () => g.events.emit('swim:dive', s.id)); }
      if (this.stamina <= 0) { g.events.emit('swim:tasse'); this.go(this.last, () => { this.leave(); this.hurt(); }); }
      return;
    }
    this.leave();
    this.last = { x: p.x, z: p.z, face: p.face }; // dernier appui : la terre ferme
    this.stamina = Math.min(1, this.stamina + dt / N.refill);
    this.gauge(this.stamina < 1 ? 'nage' : null, this.stamina);
  }
  leave() {
    const p = this.game.player;
    if (p.swimming) { p.swimming = false; this.game.events.emit('swim:leave'); }
    if (p.y < 0 && !p.aboard) p.y = Math.min(0, p.y + this.game.dt * 6); // il remonte sur la rive
  }
  // bulles au-dessus des spots de plongée actifs, des spots de remontée et des poches d'air
  bubbles(dt) {
    if ((this.bubbleT -= dt) > 0) return;
    this.bubbleT = N.bubbleEvery;
    for (const s of [...this.dives, ...this.surfaces, ...this.pockets]) if (s.on !== false) this.game.particles.burst(s.x, 0.1, s.z, 3, 0xe8f6ff, 1.5);
  }
}
