// Le héros : l'Ultra de la Meinau. Écharpe en satin (combo 3 coups), roulade, verrouillage.
// Aux Ponts Couverts (niveau 1), l'écharpe devient l'épée de satin (giveSword) : même combo, plus la charge et le
// tourbillon (SwordMoves.js), l'épée en main ou dans le dos (EpeeSatin.js). Émet 'player:sword' quand il la reçoit.
// aiming : posé par l'objet équipé (Arc-Drapeau) ; en visée, l'Ultra marche lentement face à la caméra et ne frappe pas.
import * as THREE from 'three';
import { Entity, faceOf, angDiff } from '../Entity.js';
import { pose, walkPose, walkBob } from '../../systems/Animator.js';
import { SWORD_GUARD, CHARGE, SPIN, comboPose, swordStates } from './SwordMoves.js';
import { EpeeSatin } from './EpeeSatin.js';
import { TUNING } from '../../data/tuning.js';

const T = TUNING.player, E = TUNING.epee;
const GUARD = { shN: 25, elN: 70, shF: 30, elF: 60, torso: 4 };
const AIM = { shN: 90, elN: 0, shF: 85, elF: 95, torso: 0 }; // bras tendu qui tient l'arc, l'autre bande la corde

export class Ultra extends Entity {
  constructor(game, opts) {
    super(game, { ...opts, r: T.radius, hp: T.hp, model: 'ultra' });
    this.target = null; this.aiming = false; this.sword = null; this.combo = 0; this.comboTimer = 0; this.walkT = 0; this.checkpoint = { x: opts.x, z: opts.z, face: opts.face };
    this.whip = this.makeWhip();
    this.states = {
      idle: { update: this.moveUpdate },
      run: { update: this.moveUpdate },
      attack: { enter: this.attackEnter, update: this.attackUpdate },
      roll: { enter: this.rollEnter, update: this.rollUpdate },
      ...swordStates, // charge, spin : seulement avec l'épée de satin
      hurt: { update(dt) { if (this.t > 0.3) this.setState('idle'); } },
      dead: { enter() { this.game.audio.play('die'); }, update(dt) { if (this.t > 1.6) this.respawn(); } }
    };
    this.setState('idle');
  }
  // l'écharpe déroulée pendant le coup : un ruban bleu/blanc qui part de la main
  makeWhip() {
    const g = new THREE.Group();
    for (let i = 0; i < 8; i++) {
      const s = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.06, 0.16), new THREE.MeshBasicMaterial({ color: i % 2 ? 0xf4f6ff : 0x1f5fd0 }));
      s.position.x = 0.2 + i * 0.32; g.add(s);
    }
    g.visible = false; this.game.renderer.scene.add(g);
    return g;
  }
  // l'écharpe devient l'épée de satin (une seule fois)
  giveSword() {
    if (this.sword) return;
    this.sword = new EpeeSatin(this.game, this);
    this.game.events.emit('player:sword');
  }
  get enemies() { return this.game.entities.filter(e => e.isEnemy && e.alive); }
  // ce qu'on peut verrouiller : les ennemis, plus les cibles / crochets (`lockable`) si l'objet équipé le permet (arc)
  get lockables() {
    const props = this.game.inventory.equipped?.locksProps;
    return this.game.entities.filter(e => e.alive && (e.isEnemy || (props && e.lockable)));
  }

  moveUpdate(dt) {
    const I = this.game.input;
    const wet = this.swimming || this.underwater; // dans l'eau (systems/Swim.js) : ni attaque ni roulade ({roll} = plonger)
    if (I.pressed.attack && !this.aiming && !wet) return this.setState('attack');
    const dir = this.inputDir();
    if (I.pressed.roll && !wet) { this.rollDir = dir || { x: this.fx, z: this.fz }; return this.setState('roll'); }
    if (dir) {
      const swim = this.swimming ? TUNING.nage.speed : this.underwater ? TUNING.nage.underSpeed : 1;
      const sp = (this.aiming ? T.speed * TUNING.arc.aimSpeed : this.target ? T.lockSpeed : T.speed) * (this.slowT > 0 ? this.slowK : 1) * swim;
      this.x += dir.x * sp * dt; this.z += dir.z * sp * dt;
      if (!this.target && !this.aiming) this.face += angDiff(this.face, faceOf(dir.x, dir.z)) * Math.min(1, dt * 14);
      this.walkT += dt * (this.target ? 9 : 11);
      if (this.stateName !== 'run') this.stateName = 'run';
    } else this.stateName = 'idle';
    if (this.target) this.faceTo(this.target.x, this.target.z);
    if (this.aiming) { const f = this.game.camera.forward(); this.face = faceOf(f.x, f.z); }
  }
  attackEnter() {
    if (this.comboTimer <= 0) this.combo = 0;
    this.move = T.combo[this.combo % T.combo.length];
    this.moveIdx = this.combo % T.combo.length;
    this.combo++; this.hitSet = new Set(); this.buffered = false; this.waved = false;
    this.game.audio.play(this.sword ? 'blade' : 'whip');
    const fwd = this.inputDir(); if (fwd && !this.target) this.face = faceOf(fwd.x, fwd.z);
  }
  attackUpdate(dt) {
    const m = this.move, I = this.game.input;
    if (this.target) this.faceTo(this.target.x, this.target.z);
    if (I.pressed.attack) this.buffered = true;
    if (this.t >= m.active[0] && this.t <= m.active[1]) {
      const hits = this.game.combat.swing(this, { range: m.range, arc: m.arc, dmg: m.dmg, knock: m.knock, targets: this.game.hittables(), hitSet: this.hitSet });
      if (hits.length) { this.game.hitstop = this.moveIdx === 2 ? 0.08 : 0.05; this.game.camera.shake = this.moveIdx === 2 ? 0.3 : 0.12; }
    }
    // épée : onde au sol au 3e coup (visuelle) ; {attack} encore maintenu à la fin d'un coup = la lame se charge
    if (this.sword && this.moveIdx === 2 && !this.waved && this.t >= m.active[0]) {
      this.waved = true; this.game.fx.shockwave(this.x + this.fx * 1.6, this.z + this.fz * 1.6, E.wave);
    }
    if (this.t >= m.duration && this.sword && I.held.attack && !this.buffered) return this.setState('charge');
    if (this.t >= m.duration) {
      this.comboTimer = T.comboWindow;
      if (this.buffered && this.combo < T.combo.length) this.setState('attack');
      else { if (this.combo >= T.combo.length) this.combo = 0; this.setState('idle'); }
    }
  }
  rollEnter() { this.inv = Math.max(this.inv, T.roll.invuln); this.face = faceOf(this.rollDir.x, this.rollDir.z); this.game.audio.play('roll'); }
  rollUpdate(dt) {
    this.x += this.rollDir.x * T.roll.speed * dt; this.z += this.rollDir.z * T.roll.speed * dt;
    if (this.t > T.roll.duration) this.setState('idle');
  }
  inputDir() {
    const a = this.game.input.axis(); if (!a.x && !a.y) return null;
    const f = this.game.camera.forward(), r = this.game.camera.right();
    const dx = f.x * a.y + r.x * a.x, dz = f.z * a.y + r.z * a.x, l = Math.hypot(dx, dz);
    return { x: dx / l, z: dz / l };
  }
  toggleLock() {
    if (this.target) { this.target = null; return; }
    let best = null, bd = T.lockRange;
    for (const e of this.lockables) { const d = this.dist(e); if (d < bd) { bd = d; best = e; } }
    this.target = best;
    if (!best) this.game.camera.snapBehind(this.face);
  }
  takeHit(dmg, nx, nz, knock, from) {
    if (this.inv > 0 || this.stateName === 'dead') return;
    super.takeHit(dmg, nx, nz, knock * 1.2, from);
    this.inv = T.invulnAfterHit; this.game.audio.play('hurt'); this.game.hud.flash(0.35); this.game.camera.shake = 0.35;
  }
  onHurt() { this.setState('hurt'); }
  onDeath() { this.setState('dead'); }
  respawn() {
    Object.assign(this, { x: this.checkpoint.x, z: this.checkpoint.z, face: this.checkpoint.face, hp: this.maxHp, alive: true, inv: 1.5, target: null, vx: 0, vz: 0 });
    if (this.aiming) { this.aiming = false; this.game.camera.endAim(this.face); }
    this.game.camera.snapBehind(this.face);
    this.game.events.emit('player:respawn');
    this.setState('idle');
  }
  heal(n) { this.hp = Math.min(this.maxHp, this.hp + n); }
  // ralenti un moment (étiquettes x10 du Gérant...) : { k: facteur de vitesse, t: durée, text: bulle }
  slowDown({ k, t, text }) { this.slowK = k; this.slowT = t; if (text) this.game.bubble(this, text, 1); }

  update(dt) {
    this.comboTimer -= dt; this.slowT = Math.max(0, (this.slowT || 0) - dt);
    if (this.game.input.pressed.lock && this.alive) this.toggleLock();
    if (this.target && (!this.target.alive || this.dist(this.target) > T.lockRange + 4)) this.target = null;
    super.update(dt);
    this.animate();
  }
  animate() {
    const o = this.obj, s = this.stateName, sw = this.sword, guard = sw ? SWORD_GUARD : GUARD;
    o.userData.model.rotation.z = 0; o.userData.model.rotation.y = 0;
    this.whip.visible = false;
    const arm = this.aiming || this.game.inventory.equipped?.inHand; // arc en main (visée ou tir)
    let roll = 0, trail = false, glow = 0;
    if (this.swimming || this.underwater) { // nage (systems/Swim.js) : brasse, couché sur l'eau
      const k = Math.sin(this.walkT * 0.6);
      pose(o, { torso: 55, head: -35, shN: 150 + k * 25, shF: 150 - k * 25, elN: 30, elF: 30, hipN: -15 + k * 20, hipF: -15 - k * 20 });
    } else if (arm && (s === 'run' || s === 'idle')) {
      const w = s === 'run' ? walkPose(this.walkT, {}, 20) : {};
      pose(o, { ...w, ...AIM }, s === 'run' ? walkBob(this.walkT) : 0);
    } else if (s === 'run') pose(o, walkPose(this.walkT, { ...guard, torso: 10 }), walkBob(this.walkT));
    else if (s === 'attack' && sw) {
      const q = comboPose(this.moveIdx, this.t, this.move); pose(o, q); roll = q.roll || 0;
      trail = this.t > this.move.active[0] * 0.5 && this.t < this.move.active[1] + 0.06;
    } else if (s === 'charge') {
      pose(o, CHARGE, walkBob(this.walkT) * 0.5); roll = CHARGE.roll; glow = this.charged ? 1 : Math.min(1, this.t / E.charge) * 0.4;
    } else if (s === 'spin') {
      const k = Math.min(1, this.t / E.spin.duration);
      pose(o, SPIN); roll = SPIN.roll; trail = true;
      o.userData.model.rotation.y = k * (2 - k) * Math.PI * 2 * E.spin.turns; // un tour, qui ralentit à la fin
    } else if (s === 'attack') {
      const k = Math.min(1, this.t / this.move.active[1]), big = this.moveIdx === 2;
      const side = this.moveIdx === 1 ? 'F' : 'N';
      pose(o, { ...GUARD, ['sh' + side]: 160 - k * 130, ['el' + side]: 20 - k * 20, torso: -8 + k * (big ? 30 : 18), hipN: 20, hipF: -20, kneeF: -10 });
      // ruban de l'écharpe qui fouette en arc devant l'Ultra
      if (this.t > this.move.active[0] * 0.5 && this.t < this.move.active[1] + 0.05) {
        const w = this.whip; w.visible = true;
        const sweep = (big ? 2.4 : 1.6) * (k - 0.5) * (this.moveIdx === 1 ? -1 : 1);
        w.position.set(this.x, 1.3 + (big ? 0.3 * Math.sin(k * 3) : 0), this.z);
        w.rotation.set(0, this.face + sweep, big ? 0.3 : 0);
        w.scale.x = this.move.range / 2.8;
      }
    } else if (s === 'roll') {
      pose(o, { hipN: 110, kneeN: -130, hipF: 100, kneeF: -130, shN: 90, elN: 90, shF: 90, elF: 90, torso: 50, head: 30 }, -0.5);
      o.userData.model.rotation.z = -this.t / T.roll.duration * Math.PI * 2;
    } else if (s === 'hurt') pose(o, { torso: -25, head: -20, shN: -30, shF: -20, elN: 30, elF: 30, hipN: 10, kneeN: -15 });
    else if (s === 'dead') pose(o, { torso: -40, head: -30, shN: 150, shF: 140, hipN: 20, kneeN: -40 }, -Math.min(1, this.t * 2) * 0.6);
    else pose(o, guard, Math.sin(this.time * 3) * 0.03);
    const back = arm && (s === 'run' || s === 'idle'); // arc en main : l'épée dans le dos ; elle revient pour frapper
    sw?.update({ where: back ? 'back' : 'hand', roll, trail, glow });
    o.visible = !(this.inv > 0 && s !== 'roll' && Math.floor(this.time * 20) % 2);
  }
}
