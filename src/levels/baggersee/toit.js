// Baggersee, centre commercial, salle 5 : le toit et l'enseigne « LAKE MALL » (arrivée C, par la gaine technique).
// Stork a fait son nid sur l'enseigne ; BlingCo a tendu dessus un filet « anti-nuisibles » branché sur le circuit.
// Énigme : rallumer à l'arc les 3 lettres éteintes dans l'ordre du mot ; vue du toit, de derrière, l'enseigne se lit à
// l'envers. Mauvais ordre : tout se rééteint. Réussi → le circuit saute, le filet tombe, Stork rejoint l'Ultra
// (StorkAllie, en attendant le compagnon invocable de l'étape F) ; l'escalier avant s'ouvre : il redescend dans la galerie.
import { OrderedSequence } from '../../systems/Puzzle.js';
import { passage } from './galerie.js';

const PI = Math.PI;

export function toit(game, { T, W, E, after, say }) {
  const puzzle = game.add(new OrderedSequence(game, { group: 'enseigne', order: [0, 1, 2], time: 600 }));
  const stork = () => game.entities.find(e => e.isStork);
  const arrive = () => { game.inventory.equip('arc'); say(['bag.toit.1', 'bag.toit.2']); };
  const enter = game.trigger([-1.5, 1.5, -109, -111], () => { game.setCheckpoint(0, -111, PI / 2); arrive(); });
  E.on('bag:arrivee', id => { if (id === 'C') { enter.done = true; say(['bag.gaine']); arrive(); } });
  E.on('puzzle:progress:enseigne', (n, total) => game.hud.banner(`${n} / ${total}`, '', 0.8));
  E.on('puzzle:failed:enseigne', () => { game.audio.play('hurt'); say(['bag.toit.fail']); });
  // l'escalier avant (ouvert quand Stork est là) : passage scripté vers la galerie
  const avant = game.trigger([-10, -8.6, -118, -121], () => {
    if (!W.doors.avant.open) return;
    avant.done = true;
    passage(game, { x: -8, z: -33.5, face: 0 }, () => E.emit('bag:retour'));
  }, false);
  const solved = () => {
    game.hud.banner(...T.enseigneDone, 3);
    stork()?.join();
    W.setPropVisible('filet', false); // le circuit saute : le filet tombe
    W.setDoor('avant', true);
  };
  E.on('puzzle:solved:enseigne', () => { solved(); say(['bag.toit.ok', 'bag.stork']); });

  E.on('debug:warp', id => {
    if (!after(id, 'toit')) return;
    enter.done = true; avant.done = true;
    if (!puzzle.solved) {
      puzzle.solved = true; E.emit('target:lock:enseigne');
      for (const e of game.entities) if (e.char && !e.lit) e.set(true);
      solved();
    }
    const s = stork(); if (s && s.stateName !== 'follow') { const p = s.slot(); Object.assign(s, p); s.setState('follow'); }
    if (id === 'retour') E.emit('bag:retour');
  });
}
