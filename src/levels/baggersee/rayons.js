// Baggersee, centre commercial, salle 3 : les rayons de l'hypermarché (entrée par les portiques antivol de la galerie).
// Infiltration : chariots-robots dans les allées, caméras-scanners au plafond ; les étagères et les palettes cachent.
// L'agent d'entretien et l'employé de nuit donnent des indices (palettes, court-circuit ; caisse de flèches court-circuit
// près de l'employé). Atteindre la porte de la réserve sans être repéré.
const PI = Math.PI;

export function rayons(game, { E, after, say }) {
  let spawned = false;
  const spawn = () => {
    if (spawned) return; spawned = true;
    game.spawn('chariot', -2.5, -61, 'rayons', { face: PI / 2, stealth: true, patrol: [[-2.5, -75], [-2.5, -61]] });
    game.spawn('chariot', 7.5, -75, 'rayons', { face: PI / 2, stealth: true, patrol: [[7.5, -62], [7.5, -75]] });
    game.spawn('chariot', -8, -78.5, 'rayons', { face: 0, stealth: true, patrol: [[8, -78.5], [-8, -78.5]] });
  };
  let entered = false; // par les portiques de la galerie ou par le marché noir
  E.on('bag:rayons', () => {
    if (entered) return; entered = true;
    game.setCheckpoint(0, -56.5, PI / 2); spawn();
    say(['bag.rayons.1']);
  });
  const portiques = game.trigger([-1.5, 1.5, -54, -55.5], () => E.emit('bag:rayons'));
  E.on('pnj:talk', id => { if (id === 'entretien') say(['bag.entretien']); if (id === 'employe') say(['bag.employe']); });
  const out = game.trigger([-1.5, 1.5, -86, -87.5], () => E.emit('bag:reserve'));

  E.on('debug:warp', id => {
    if (!after(id, 'galerie')) return;
    entered = true; portiques.done = true;
    if (id === 'rayons') { game.setCheckpoint(0, -56.5, PI / 2); return spawn(); }
    out.done = true;
    for (const e of game.entities) if (e.group === 'rayons' && e.alive) e.takeHit(99, 0, 1, 5, null);
  });
}
