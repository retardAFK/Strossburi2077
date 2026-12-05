// Baggersee, le lac, salles 6 et 7 (facultatives : secrets, écharpes, autres entrées).
// Sous l'eau, la vieille gravière : sacs-méduses, poches d'air, l'écharpe 2 dans le godet de drague rouillé ; on ressort à
// l'orée de la forêt (raccourci). La forêt et la forêt en plastique : des Élagueurs BlingCo coupent les vrais arbres et
// plantent les faux ; l'« Arbre Premium, 2 999 BC », arraché au gaffe-grappin, découvre la vraie souche et l'écharpe 3 ; au
// bout du parcours de santé, le levier rouvre la barrière de chantier du parking (boucle) ; un arbre creux bourdonne comme une
// clim (« Accès technique BlingCo ») : {use}, on entre dans la gaine technique → entrée C (le toit du centre).
const PI = Math.PI;

export function foret(game, { T, W, E, say, finish }) {
  E.on('game:start', () => {
    game.spawn('elagueur', 22, 25, 'foret', { patrol: [[18, 25], [30, 25]] });
    game.spawn('elagueur', 36, 41, 'foret', { patrol: [[42, 39], [26, 43]] });
    game.spawn('elagueur', 47, 22, 'foret', { patrol: [[47, 16], [47, 34]] });
  });
  game.trigger([-10, 60, 50, 14], () => { game.setCheckpoint(game.player.x, game.player.z, game.player.face); say(['lac.foret.1']); });
  // la vieille gravière
  E.on('swim:dive', id => { if (id === 'graviere') say(['lac.graviere.1']); });
  E.on('swim:surface', id => { if (id === 'foret') say(['lac.graviere.sortie']); });
  // l'Arbre Premium
  let arbre = false;
  E.on('pull:moved', t => {
    if (t.id !== 'arbrePremium' || arbre || t.z > 30.01) return;
    arbre = true; game.hud.banner(...T.arbre); say(['lac.arbre']);
  });
  E.on('lever:used', id => {
    // la barrière de chantier (boucle vers le parking)
    if (id === 'barriere' && !W.doors.barriere.open) {
      W.setDoor('barriere', true); E.emit('lever:enable:barriere', false); game.hud.banner(...T.barriereOpen); say(['lac.barriere.ouverte']);
    }
    // l'arbre creux : la gaine technique (entrée C)
    if (id === 'gaine') { E.emit('lever:enable:gaine', false); say(['lac.gaine'], () => finish('C', T.endC)); }
  });
  E.on('pnj:talk', id => { if (id === 'joggeuse') say(['lac.joggeuse']); });
  game.trigger([30, 34, 33, 29], () => game.bubble(game.player, T.hum, 1.4)); // il bourdonne
  E.on('debug:warp', id => { if (id === 'foret') game.setCheckpoint(10, 26, 0); else if (id === 'graviere') game.setCheckpoint(4, 17, -PI / 2); });
}
