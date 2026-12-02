// Petite France, la rive ouest (facultative, layout-rive.js) : rue du Bain-aux-Plantes, place Benjamin-Zix
// (terrasse sous licence : 3 sbires), cour de la winstub (rouvre quand la winstubière est libérée, salle 2),
// bord de l'Ill (2 serveurs ; borne sur pile : seul le bretzel l'atteint → cave), passerelle vers le barrage (levier côté barrage).
// Trois écharpes à trouver : place (en explorant), cour (après la salle 2), cave (retour avec le bretzel).
import { Pickup } from '../../entities/props/Pickup.js';

const PI = Math.PI;

export function rive(game, { W, E }) {
  const say = (...ids) => game.dialog.sayIds(ids);
  game.add(new Pickup(game, { x: -40, z: -56.3 })); // un soin au fond de la cour

  game.trigger([-12, -8, -52.6, -57.6], () => say('pf.rue.1'));

  // place : la terrasse sous licence se défend
  game.trigger([-36, -22, -47, -68], () => {
    game.setCheckpoint(-24, -55, PI);
    say('pf.zix.1');
    game.spawn('serveur', -30, -56.5, 'zix', { face: 0 });
    game.spawn('serveur', -27.5, -63.5, 'zix', { face: 0 });
    game.spawn('sommelier', -33, -60, 'zix', { face: 0 });
  });
  game.onGroupCleared('zix', () => say('pf.zix.2'));

  // cour de la winstub : fermée tant que sa patronne est en cage
  E.on('pnj:hide:winstubiere', () => W.setDoor('cour', true));
  game.trigger([-36, -33, -52.6, -57.4], () => { if (!W.doors.cour.open) say('pf.cour.ferme'); });
  game.trigger([-41, -37, -52.3, -57.4], () => say('pf.cour.mot'));

  // bord de l'Ill : deux serveurs remontent la rue à la rencontre de l'Ultra
  game.trigger([-29, -22, -69, -73], () => {
    game.spawn('serveur', -26.5, -94, 'quaiOuest', { face: -PI / 2 });
    game.spawn('serveur', -24.5, -99, 'quaiOuest', { face: -PI / 2 });
  });

  // bord de l'Ill : la borne sur la pile (indice, puis rappel une fois le bretzel en main)
  const borne = game.trigger([-29, -22, -106, -111], () => {
    if (W.doors.cave.open) return;
    say(game.inventory.has('boomerang') ? 'pf.quai.borneBretzel' : 'pf.quai.borne');
  });
  E.on('chest:opened', id => { if (id === 'peage') borne.done = false; });
  E.on('switch:on', s => {
    if (s.group !== 'cave' || W.doors.cave.open) return;
    W.setDoor('cave', true);
    say('pf.cave.ouverte');
  });

  // passerelle : grille fermée côté barrage ; le levier l'ouvre pour de bon (raccourci en boucle)
  game.trigger([-22, -12, -150.4, -155.1], () => { if (!W.doors.passerelle.open) say('pf.grille.ferme'); });
  E.on('lever:used', id => {
    if (id !== 'passerelle' || W.doors.passerelle.open) return;
    W.setDoor('passerelle', true);
    E.emit('lever:enable:passerelle', false);
    say('pf.passerelle');
  });
}
