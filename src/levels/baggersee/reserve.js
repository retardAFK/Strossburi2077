// Baggersee, centre commercial, salle 4 : la réserve, planque de SCN (écharpe du chemin principal), porte du quai de
// livraison côté lac (arrivée B). Les sbires de BlingCo descendent : combat en 2 vagues (vigiles et chariots en mode
// combat). Réserve vidée → l'escalier du toit s'ouvre.
const PI = Math.PI, IN = -PI / 2; // tournés vers l'entrée (+z)

export function reserve(game, { T, W, E, after, say }) {
  let started = false, skipped = false;
  const start = () => {
    if (started) return; started = true;
    if (game.player.z > -88) game.setCheckpoint(0, -88.5, PI / 2); // (arrivée B : point de reprise déjà au quai)
    E.emit('pnj:show:scn'); E.emit('pnj:show:scn2');
    say(['bag.reserve.1'], () => {
      if (skipped) return;
      game.spawn('vigile', -4, -98, 'reserve1', { face: IN }); game.spawn('vigile', 4, -99, 'reserve1', { face: IN });
      game.spawn('chariot', 0, -102, 'reserve1', { face: IN });
    });
  };
  E.on('bag:reserve', start);
  E.on('bag:arrivee', id => { if (id === 'B') { say(['bag.quai']); start(); } });
  game.onGroupCleared('reserve1', () => {
    for (const [t, x, z] of [['vigile', -6, -103], ['vigile', 6, -103], ['chariot', -2, -105], ['chariot', 2, -105]]) game.spawn(t, x, z, 'reserve2', { face: IN });
  });
  const cleared = () => { W.setDoor('escalier', true); game.hud.banner(...T.reserveOpen); game.setCheckpoint(0, -104, PI / 2); };
  game.onGroupCleared('reserve2', () => { cleared(); say(['bag.reserve.2']); });
  E.on('pnj:talk', id => { if (id === 'scn') say(['bag.reserve.2']); });

  E.on('debug:warp', id => {
    if (!after(id, 'rayons')) return;
    if (id === 'reserve') return start();
    started = skipped = true; E.emit('pnj:show:scn'); E.emit('pnj:show:scn2');
    for (const e of game.entities) if (/^reserve/.test(e.group || '') && e.alive) e.takeHit(99, 0, 1, 5, null);
    W.setDoor('escalier', true);
  });
}
