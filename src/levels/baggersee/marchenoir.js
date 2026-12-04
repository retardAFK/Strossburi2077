// Baggersee, centre commercial, passage optionnel : le marché noir. Derrière la porte violette de la galerie (elle
// s'ouvre quand l'Ultra s'en approche), un couloir d'étals où BlingCo Nuit revend x10 ce qu'il a confisqué, jusqu'aux
// transats et aux barbecues de la plage. Un robot-vigile en ronde, des étals pour se cacher, une caisse de flèches
// court-circuit au bout ; le couloir ressort dans les rayons, à l'est, après l'infiltration.
// Repéré ici → retour au point de reprise de la galerie.
const PI = Math.PI;

export function marcheNoir(game, { T, W, E, after, say }) {
  E.on('game:start', () => {
    game.spawn('vigile', 15, -34, 'noir', { face: -PI / 2, stealth: true, patrol: [[15, -60], [15, -34]] });
  });
  const door = game.trigger([8.4, 10, -36.6, -39.4], () => {
    W.setDoor('violette', true); game.hud.banner(...T.marcheNoir);
    say(['bag.noir.1']);
  });
  // sortie dans les rayons : la salle suivante démarre comme par les portiques de la galerie
  const out = game.trigger([9, 10.4, -60, -62], () => E.emit('bag:rayons'));

  E.on('debug:warp', id => {
    if (!after(id, 'galerie')) return;
    door.done = true; out.done = true;
    for (const e of game.entities) if (e.group === 'noir' && e.alive) e.takeHit(99, 0, 1, 5, null);
  });
}
