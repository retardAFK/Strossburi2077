// Baggersee, centre commercial, salle B : la ligne de caisses (à l'ouest de la galerie, grille ouverte au retour du toit).
// Boss le Gérant de nuit BlingCo derrière son comptoir-caisse. Première utilisation de Stork en combat : quand il
// « encaisse », son tiroir s'ouvre → {use} : piqué de Stork (gros dégâts) ; flèche, bretzel ou épée y font 1 (sans Stork,
// on n'est jamais bloqué). Phases : chariots-robots en renfort. Battu : la caisse centrale coupe les pompes, le lac remonte.
const PI = Math.PI, BOSS = { x: -24, z: -53.5 };

export function caisses(game, { T, E, say }) {
  const boss = game.spawn('gerant', BOSS.x, BOSS.z, null, { face: -PI / 2 });
  const stork = () => game.entities.find(e => e.isStork && e.stateName !== 'nest');
  let started = false;
  const start = game.trigger([-14, -11, -36, -46], () => {
    started = true;
    game.setCheckpoint(-13, -41, PI);
    game.audio.music('boss');
    game.hud.showBoss(T.boss); game.hud.setBoss(1);
    say(['bag.boss.1', 'bag.boss.2'], () => boss.start());
  });
  E.on('gerant:open', b => stork()?.offer(b, () => b.takeStork()));
  E.on('gerant:close', () => stork()?.cancelOffer());
  E.on('boss:phase', n => {
    say([n === 1 ? 'bag.boss.phase1' : 'bag.boss.phase2']);
    game.spawn('chariot', -34, -34, 'renforts' + n, { face: 0 });
    game.spawn('chariot', -14, -34, 'renforts' + n, { face: PI });
  });
  // mort de l'Ultra : le Gérant revient au milieu de son comptoir et recommence
  E.on('player:respawn', () => {
    if (!started || !boss.alive) return;
    Object.assign(boss, { x: BOSS.x, z: BOSS.z }); if (boss.stateName !== 'die') boss.start();
  });
  E.on('boss:defeated', b => {
    if (b !== boss) return;
    stork()?.cancelOffer();
    for (const e of [...game.entities]) if (e.isEnemy && e.alive && e !== boss) e.takeHit(99, 0, 1, 5, null);
    game.hud.showBoss(null); game.audio.music(null);
    say(['bag.boss.end', 'bag.end.1', 'bag.end.2'], () => game.completeLevel(T.end));
  });
  E.on('debug:warp', id => { if (id === 'caisses') start.done = false; });
}
