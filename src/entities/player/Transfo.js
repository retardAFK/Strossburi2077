// La transformation de l'écharpe en épée de satin (docs/designs/epee-satin.md, planche « transformation ») :
// cinématique en 4 temps, 1 l'Ultra tend l'écharpe à deux mains (le geste du chant), 2 il la lève, elle se raidit,
// 3 un ruban de lumière s'enroule autour, un cercle s'allume au sol, 4 l'épée de satin apparaît, brandie.
// Passable ({ok}) : l'épée est donnée quand même. Fins des temps et caméra : TUNING.epee.transfo.
import * as THREE from 'three';
import { pose } from '../../systems/Animator.js';
import { TRANSFO } from './SwordMoves.js';
import { TUNING } from '../../data/tuning.js';

const P = TUNING.epee.transfo, BLUE = 0x1f5fd0, WHITE = 0xf4f6ff, LIGHT = 0xcfe0ff;

export function playTransfo(game, onDone) {
  const p = game.player, S = game.renderer.scene, [t1, t2, t3, end] = P.t;
  // l'écharpe déroulée : 10 tronçons bleu / blanc, posés à chaque image entre les mains (puis à la verticale)
  const band = new THREE.Group();
  for (let i = 0; i < 10; i++) band.add(new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.13, 0.12), new THREE.MeshBasicMaterial({ color: i % 2 ? WHITE : BLUE })));
  S.add(band);
  const hn = new THREE.Vector3(), hf = new THREE.Vector3(), q = new THREE.Vector3();
  let lit = false, given = false, sparkT = 0;
  // caméra : de trois quarts face, puis en contre-plongée quand l'épée est levée
  const at = (da, d, h) => [p.x + Math.cos(p.face + da) * d, h, p.z - Math.sin(p.face + da) * d];
  const look = [p.x, 1.5, p.z], up = [p.x, 2.6, p.z];
  const shots = [
    { from: at(0.7, P.camDist, P.camH), to: at(0.35, P.camDist * 0.9, P.camH), look, dur: t2 },
    { from: at(0.35, P.camDist * 0.9, P.camH * 0.6), to: at(0.15, P.camDist * 0.85, P.camH * 0.5), look: up, dur: end - t2 }
  ];
  const tick = (t, dt) => {
    const J = p.obj.userData.J;
    pose(p.obj, t < t1 ? TRANSFO.tendue : t < t3 ? TRANSFO.levee : TRANSFO.epee);
    p.obj.updateMatrixWorld(true);
    J.handN.getWorldPosition(hn); J.handF.getWorldPosition(hf);
    band.visible = t < t3;
    band.children.forEach((s, i) => {
      if (t < t1) s.position.lerpVectors(hn, hf, (i + 0.5) / 10);                 // tendue entre les poings
      else {                                                                     // levée, raidie, puis en spirale
        const a = t >= t2 ? i * 0.8 + t * 9 : 0, r = t >= t2 ? 0.08 : 0;
        s.position.set(hn.x + Math.cos(a) * r, hn.y + 0.12 + i * 0.13, hn.z + Math.sin(a) * r);
      }
    });
    if (t >= t2 && t < t3 && (sparkT -= dt) <= 0) {                             // ruban de lumière qui s'enroule
      sparkT = 0.05; const a = t * 14, h = (t - t2) / (t3 - t2);
      game.particles.burst(hn.x + Math.cos(a) * 0.45, hn.y + h * 1.4, hn.z + Math.sin(a) * 0.45, 2, LIGHT, 1.5);
    }
    if (t >= t2 && !lit) { lit = true; game.fx.shockwave(p.x, p.z, 1.2); game.audio.play('ting'); }
    if (t >= t3 && !given) {                                                     // l'épée apparaît, brandie
      given = true; p.giveSword(); game.audio.play('pickup'); game.fx.shockwave(p.x, p.z, 2.2);
      p.sword.tipWorld(q); game.particles.burst(q.x, q.y, q.z, 18, WHITE, 5);
    }
    if (given) p.sword.update({ where: 'hand', roll: TRANSFO.epee.roll, glow: Math.max(0, 1 - (t - t3) * 0.8) });
    game.fx.update(dt, null); // ondes au sol (le jeu est figé pendant la cinématique)
  };
  game.audio.play('transfo');
  game.playCutscene(shots, [], () => {
    S.remove(band);
    p.giveSword(); p.sword.update({ where: 'hand' });
    onDone?.();
  }, tick);
}
