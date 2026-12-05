// Baggersee, centre commercial, salle 1 : l'arrière. Au parvis, l'entrée principale refuse le Lake Pass la nuit (gag) :
// on fait le tour par l'allée de service. Infiltration : deux robots-vigiles à lampe font leur ronde ; trois néons
// éclairent l'allée (sous un néon, on est vu de loin) : les casser à l'arc. Première flèche fumigène trouvée ici
// (caisse au départ). Atteindre la porte de service sans être repéré → la galerie.
const PI = Math.PI;

export function arriere(game, { T, W, E, after, say }) {
  E.on('game:start', () => {
    // vigiles en mode infiltration : leurs rondes passent devant les conteneurs et devant la porte de service
    game.spawn('vigile', -7, -11.5, 'cour', { face: 0, stealth: true, patrol: [[7, -11.5], [-7, -11.5]] });
    game.spawn('vigile', 6, -26, 'cour', { face: PI, stealth: true, patrol: [[-6, -26], [6, -26]] });
  });
  E.on('bag:arrivee', id => {
    if (id !== 'A') return;
    game.hud.banner(...T.lakePass, 3);
    say(['bag.parvis.1', 'bag.arriere.1', 'bag.arriere.2']);
  });
  // le rideau de l'entrée principale : rappel du gag si l'Ultra y revient
  let gagT = 0;
  game.trigger([-10, -8.6, 2, -2], () => { if (game.time > gagT) { gagT = game.time + 4; game.hud.banner(...T.lakePass, 2); } }, false);
  let smokeTuto = false;
  E.on('crate:opened', type => { if (type === 'fumigene' && !smokeTuto) { smokeTuto = true; say(['bag.arriere.3']); } });
  let dark = false;
  E.on('neon:off', () => {
    if (dark || game.entities.some(e => e.isLight && e.on)) return;
    dark = true; game.hud.banner(...T.neonsOff);
  });
  const out = game.trigger([-1.5, 1.5, -30, -31.5], () => E.emit('bag:galerie'));

  E.on('debug:warp', id => {
    if (!after(id, 'arriere')) return;
    out.done = true; smokeTuto = true;
    for (const e of game.entities) { if (e.isLight) e.off(); if (e.group === 'cour' && e.alive) e.takeHit(99, 0, 1, 5, null); }
  });
}
