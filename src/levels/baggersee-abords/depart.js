// Baggersee, le lac, salle 1 : l'arrêt de tram Baggersee, sur l'avenue de Colmar, et l'immense parking vide du centre.
// SCN donne l'objectif. L'entrée principale du BlingCo Lake Mall (parvis, façade ouest) est fermée par une grille à lecteur
// « Lake Pass requis » : le Lake Pass sort de la borne du radeau (lac.js) ; avec lui, la grille s'ouvre → entrée A.
// La barrière de chantier du chemin sud est fermée de l'autre côté (le levier est côté forêt : foret.js).
import { ITEMS } from '../../items/index.js';

export function depart(game, { T, W, E, say, state, finish }) {
  E.on('game:start', () => {
    game.audio.music('coursive');
    // niveau lancé seul (sans sauvegarde) : l'Ultra a les objets des niveaux précédents
    for (const id of ['boomerang', 'arc', 'gaffe']) if (!game.inventory.has(id)) game.inventory.give(new ITEMS[id](game));
    game.inventory.equip('gaffe');
    game.setCheckpoint(-60, -2, 0);
    say(['lac.arrivee.1', 'lac.arrivee.2']);
  });
  game.trigger([-62, -40, 22, -30], () => say(['lac.parking']));
  // la grille du parvis : sans Lake Pass, refusé (on repasse devant quand on l'a : elle s'ouvre)
  const grille = game.trigger([-36.4, -34.6, 7.4, 0.6], () => {
    if (!state.pass) { game.bubble(game.player, T.passRequired, 1.6); say(['lac.parvis.ferme']); return; }
    W.setDoor('entree', true); say(['lac.parvis.ouvert']); finish('A', T.endA);
  });
  E.on('lac:pass', () => { grille.done = false; });
  game.trigger([-39.5, -36.3, 34, 22.3], () => { if (!W.doors.barriere.open) say(['lac.barriere.ferme']); });
}
