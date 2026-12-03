// Niveau 2 : la Meinau, abords du stade (2026). Zones ouvertes, trois façons d'entrer dans le stade
// (niveau 3), transmises au niveau suivant par la sauvegarde (completeLevel(texte, { entry })) :
//  - A : le portique du parvis, coupé une fois les stewards-robots du parvis éliminés (entrée normale) ;
//  - B : la grille côté Rhin tortu, qu'ouvre l'accréditation BlingCo trouvée sur le chantier du terrain vague (par la
//    passerelle, gardé par deux stewards) ;
//  - C : l'issue de secours ouest (secret), derrière le raccourci du parking qu'ouvre la borne cachée entre les voitures.
// Exploration : la parcelle saisie des jardins (borne au bretzel → écharpe, soin) ; la rive est, gardée, mène au pont du
// parc dont le portail s'ouvre au levier, côté rive est (boucle terrain vague → parc).
// Répliques : data/dialogues/meinau-abords.fr.js (+ celles des stewards, meinau.fr.js).
import { BretzelBoomerang } from '../../items/BretzelBoomerang.js';
import { Pickup } from '../../entities/props/Pickup.js';

const PI = Math.PI;

export default function script(game) {
  const T = game.levelTexts, W = game.world, E = game.events, say = (ids, cb) => game.dialog.sayIds(ids, cb);

  E.on('game:start', () => {
    game.audio.music('coursive');
    // niveau lancé seul (?level=meinau-abords, sans sauvegarde) : l'Ultra a quand même le bretzel du niveau 1
    if (!game.inventory.has('boomerang')) game.inventory.give(new BretzelBoomerang(game));
    game.setCheckpoint(-38, -45, 0);
    say(['abords.arrivee.1', 'abords.arrivee.2']);
    // stewards-robots en ronde sur le parvis, devant la file des portiques
    game.spawn('steward', -12, 4, 'parvis', { face: 0, patrol: [[8, 4], [-12, 4]] });
    game.spawn('steward', 6, 7, 'parvis', { face: PI, patrol: [[-16, 7], [6, 7]] });
    game.spawn('steward', -3, -6, 'parvis', { face: 0, patrol: [[10, -6], [-14, -6]] });
    // le chantier BlingCo du terrain vague, gardé
    game.spawn('steward', 40, -30, 'chantier', { face: PI, patrol: [[34, -30], [52, -30]] });
    game.spawn('steward', 46, -18, 'chantier', { face: 0, patrol: [[52, -18], [34, -18]] });
    // la rive est, le long du centre d'entraînement
    game.spawn('steward', 25.5, 12, 'riveEst', { face: -PI / 2, patrol: [[25.5, 32], [25.5, 4]] });
  });
  // entrée A : parvis vidé → le portique est coupé
  game.onGroupCleared('parvis', () => { W.setLaser('portique', false); game.hud.banner(...T.portiqueOpen); game.setCheckpoint(-3, -4, PI / 2); });
  game.trigger([-5, -0.7, -9.2, -10.4], () => game.completeLevel(T.endA, { entry: 'A' }));
  // entrée B : la grille côté Rhin ; l'accréditation BlingCo (chantier du terrain vague) l'ouvre
  let accreditation = false;
  const grille = game.trigger([22.2, 24.4, -29, -32.6], () => {
    if (accreditation) { W.setDoor('grilleB', true); game.hud.banner(...T.grilleOpen); return; }
    game.bubble(game.player, T.grilleB, 1.6); say(['abords.grilleB']);
  });
  E.on('objet:pris', id => {
    if (id !== 'accreditation') return;
    accreditation = true; grille.done = false; // on repasse devant la grille : elle s'ouvre
    game.hud.banner(...T.accreditation); say(['abords.accreditation']);
  });
  game.trigger([22.2, 24.6, -33.6, -35], () => game.completeLevel(T.endB, { entry: 'B' }));
  // entrée C : la borne du parking ouvre le raccourci de l'issue de secours
  E.on('terminal:parking', () => { W.setDoor('raccourci', true); game.hud.banner(...T.raccourci); say(['abords.raccourci']); });
  game.trigger([-26, -23.8, -26.4, -31.2], () => game.completeLevel(T.endC, { entry: 'C' }));
  // jardins familiaux : la parcelle saisie, borne au milieu (seul le bretzel l'atteint) → écharpe et soin
  game.add(new Pickup(game, { x: 4.5, z: 47.5 }));
  game.trigger([4, 8, 35.8, 33], () => { if (!W.doors.parcelle.open) say(['abords.parcelle.ferme']); });
  E.on('switch:on', s => {
    if (s.group !== 'parcelle' || W.doors.parcelle.open) return;
    W.setDoor('parcelle', true); game.hud.banner(...T.parcelleOpen); say(['abords.parcelle.ouverte']);
  });
  // rive est : le pont du parc, verrouillé côté rive est ; le levier l'ouvre pour de bon (boucle)
  game.add(new Pickup(game, { x: 40, z: 48 }));
  game.trigger([23.5, 29.2, 2, -4.5], () => say(['abords.riveEst']));
  game.trigger([16, 20.5, 41.2, 38.8], () => { if (!W.doors.pontSud.open) say(['abords.pont.ferme']); });
  E.on('lever:used', id => {
    if (id !== 'pontSud' || W.doors.pontSud.open) return;
    W.setDoor('pontSud', true); E.emit('lever:enable:pontSud', false);
    game.hud.banner(...T.pontOpen); say(['abords.pont.ouvert']);
  });
  // PNJ du quartier
  E.on('pnj:talk', id => { if (['supporter', 'habitante', 'jardinier'].includes(id)) say([`abords.${id}`]); });

  E.on('debug:warp', id => {
    if (id === 'tram') return;
    for (const e of game.entities) if (e.group === 'parvis' && e.alive) e.takeHit(99, 0, 1, 5, null);
  });
}
