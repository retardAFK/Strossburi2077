// Meinau intérieur : les annexes de l'anneau (refonte exploration, 02/12/2026). Loges VIP (verrou Arc-Drapeau, facultatives) :
// caisse de flèches-bannières (layout) et soin. Sous-sols (verrou Arc-Drapeau) : le terminal qui ouvre le tunnel de la pelouse.
// Vomitoire du kop : grille fermée côté coursive sud, levier côté kop → raccourci kop → coursive sud, à deux pas du tunnel.
import { Pickup } from '../../entities/props/Pickup.js';

export function annexes(game, { T, W, E, say }) {
  game.add(new Pickup(game, { x: -43, z: 12.4 }));
  const loges = game.trigger([-44, -37.5, 22, 4], () => say(['mei.loges']));
  const soussols = game.trigger([37.2, 44, 26, 9], () => say(['mei.soussols']));
  game.trigger([-27, -23.4, 26.5, 24.2], () => { if (!W.doors.vomitoire.open) say(['mei.vomitoire.ferme']); });
  E.on('lever:used', id => {
    if (id !== 'vomitoire' || W.doors.vomitoire.open) return;
    W.setDoor('vomitoire', true); E.emit('lever:enable:vomitoire', false);
    game.hud.banner(...T.vomitoireOpen); say(['mei.vomitoire.ouvert']);
  });

  // F2 : les annexes s'ouvrent (verrous déjà touchés)
  E.on('debug:warp', id => {
    if (id === 'loges') { W.setDoor('loges', true); loges.done = true; }
    if (id === 'terminal') { W.setDoor('soussols', true); soussols.done = true; }
  });
}
