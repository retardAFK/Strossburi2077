// Baggersee, centre commercial, salle 2 : la galerie et le hall. Rideaux des boutiques baissés, caméras-scanners
// (infiltration). Au centre, la maquette du projet BlingCo (le lac absorbé, la forêt en plastique) : casser ses 3 pompes
// miniatures (bretzel, flèches) → le lac de la maquette se remplit, le socle s'ouvre : écharpe (secret) et trappe vers la
// réserve (raccourci). La grille de la ligne de caisses reste fermée jusqu'au retour par l'escalier avant du toit
// ('bag:retour') : la grille s'ouvre, les caméras s'éteignent, et l'écharpe coincée sur la bannière tombe au piqué de
// Stork (PerchoirStork).
import { EcharpeMarqueur } from '../../entities/props/EcharpeMarqueur.js';

const PI = Math.PI;

export function galerie(game, { T, W, E, after, say }) {
  let entered = false;
  E.on('bag:galerie', () => {
    if (entered) return; entered = true;
    game.setCheckpoint(0, -32, PI / 2);
    say(['bag.galerie.1']);
  });
  // la maquette : 3 pompes miniatures, dans n'importe quel ordre
  const hit = new Set();
  let trappe = null;
  const sabotage = () => {
    game.hud.banner(...T.maquette, 3); game.audio.play('pickup');
    E.emit('target:lock:maquette');
    W.setPropVisible('maquetteEau', true); W.setPropVisible('trappe', true); // le lac se remplit, le socle s'ouvre
    game.add(new EcharpeMarqueur(game, { id: 'maquette', x: 1.8, z: -45.8 }));
    // la trappe du socle : passage scripté vers la réserve (comme un étage)
    trappe = game.trigger([-3.4, -1.4, -45, -46.4], () => passage(game, { x: -6, z: -88, face: PI / 2 }, () => E.emit('bag:reserve')));
  };
  E.on('target:hit', t => {
    if (t.group !== 'maquette' || hit.has(t.key)) return;
    hit.add(t.key);
    if (hit.size < 3) return game.hud.banner(`${hit.size} / 3`, '', 0.8);
    sabotage(); say(['bag.maquette']);
  });
  // retour par l'escalier avant du toit, avec Stork
  E.on('bag:retour', () => {
    game.setCheckpoint(-8, -33.5, 0);
    // le Gérant attend l'Ultra : les caméras de la galerie s'éteignent
    for (const e of game.entities) if (e.isCamera && e.z > -54) e.off = Infinity;
    W.setDoor('caisses', true); game.hud.banner(...T.caissesOpen, 3);
    say(['bag.retour.1']);
  });
  E.on('perchoir:done', id => {
    if (id !== 'banniere') return;
    game.add(new EcharpeMarqueur(game, { id: 'banniere', x: 6, z: -51.8 }));
  });

  E.on('debug:warp', id => {
    if (!after(id, 'galerie')) return;
    entered = true;
    if (after(id, 'toit') && !W.doors.caisses.open) { W.setDoor('caisses', true); game.setCheckpoint(-8, -33.5, 0); }
    if (trappe) trappe.done = true;
  });
}

// passage scripté (escalier, trappe) : fondu au noir, l'Ultra change d'étage, puis la suite
export function passage(game, at, then) {
  const p = game.player;
  game.events.emit('hud:fade', 1);
  setTimeout(() => {
    Object.assign(p, { x: at.x, z: at.z, face: at.face, vx: 0, vz: 0, target: null }); p.sync();
    game.setCheckpoint(at.x, at.z, at.face);
    game.events.emit('hud:fade', 0);
    then?.();
  }, 400);
}
