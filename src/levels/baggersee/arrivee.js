// Baggersee, centre commercial : l'arrivée. L'Ultra entre par l'accès choisi au niveau 5 (sauvegarde : entry A, B ou C ;
// A par défaut, ex. ?level=baggersee). A : parvis, devant l'entrée principale ; B : quai de livraison → la réserve ;
// C : gaine technique → le toit. Émet 'bag:arrivee' (id) : chaque salle démarre ce qui la concerne.
import { ITEMS } from '../../items/index.js';

// niveau lancé seul (sans sauvegarde) : l'Ultra a les objets des niveaux précédents
export function giveEarlierItems(game) {
  for (const id of ['boomerang', 'arc', 'gaffe']) if (!game.inventory.has(id)) game.inventory.give(new ITEMS[id](game));
}

export function arrivee(game, { E, L }) {
  E.on('game:start', () => {
    game.audio.music('coursive');
    giveEarlierItems(game); game.inventory.equip('arc');
    const saved = game.progress?.fromSave?.entry, id = L.entries[saved] ? saved : 'A', at = L.entries[id], p = game.player;
    Object.assign(p, { x: at.x, z: at.z, face: at.face }); p.sync();
    game.setCheckpoint(at.x, at.z, at.face);
    E.emit('bag:arrivee', id);
  });
}
