// Baggersee, le lac, salles 3 à 5. La traversée : de bouée en bouée, des drones-bouées péage patrouillent ; la ligne de
// bouées « Zone Premium » barre la surface : on plonge dessous (tuto de plongée). Le radeau « Lake Lounge », au milieu : deux
// Sauveteurs Premium, puis la borne à bracelets ({use}) → Lake Pass, lumière rose. Le quai des pompes (rive ouest, contre le
// centre) : courant d'aspiration devant les grilles, lumière violette ; le levier de la grille de service ouvre un raccourci
// vers le parc ; la vieille grille qui dépasse de l'eau, arrachée au gaffe-grappin, ouvre la conduite → entrée B.
import { Terminal } from '../../entities/props/Terminal.js';

const PI = Math.PI;

export function lac(game, { T, W, E, say, sky, swim, state, after, finish }) {
  E.on('game:start', () => {
    game.spawn('drone', 23, -45, null, { a: [23, -46], b: [23, -36], zone: [19.6, 27.4, -26, -49.4] });
    game.spawn('drone', -2, -20, null, { a: [-6, -20], b: [8, -20], zone: [-9.4, 10.4, -12, -30] });
    game.spawn('drone', 6, 10, null, { a: [-6, 10], b: [9, 10], zone: [-9.4, 10.4, 13.4, 5] });
  });
  // la traversée : la ligne « Zone Premium », puis plonger dessous
  const ligne = game.trigger([28.2, 34, -20, -40], () => { if (!game.player.swimming) return; ligne.done = true; say(['lac.ligne', 'lac.ligne.tuto']); }, false);
  E.on('swim:dive', id => { if (id === 'ligne') say(['lac.ligne.ok']); });

  // le radeau « Lake Lounge » : deux Sauveteurs Premium, puis la borne à bracelets
  let raft = false;
  const onRaft = () => {
    if (raft) return; raft = true;
    game.setCheckpoint(15, -21, PI);
    say(['lac.radeau.1'], () => { if (!state.pass) for (const x of [12.5, 17.5]) game.spawn('sauveteur', x, -20, 'radeau', { face: PI / 2 }); });
  };
  game.trigger([11, 19, -19, -25], onRaft);
  const borne = () => game.add(new Terminal(game, { x: 17.6, z: -23.6, rotY: 0, event: 'terminal:lakepass' }));
  game.onGroupCleared('radeau', () => { borne(); say(['lac.radeau.2']); });
  const pass = () => {
    if (state.pass) return; state.pass = true;
    sky.set('rose'); game.hud.banner(...T.passGot); E.emit('lac:pass');
  };
  E.on('terminal:lakepass', () => { pass(); say(['lac.pass']); });

  // le quai des pompes : lumière violette, raccourci par la grille de service
  let quai = false;
  const onQuai = () => { if (quai) return; quai = true; sky.set('violet'); game.setCheckpoint(-7, 2, 0); say(['lac.quai.1']); };
  game.trigger([-14, -10, 22, -14], onQuai); game.trigger([-10, -4, 4, 0], onQuai);
  E.on('lever:used', id => {
    if (id !== 'service' || W.doors.service.open) return;
    W.setDoor('service', true); E.emit('lever:enable:service', false); game.hud.banner(...T.serviceOpen);
  });
  // entrée B : la vieille grille arrachée → la conduite (spot de bulles) → le bassin du quai de livraison
  E.on('pull:moved', t => {
    const spot = swim.spot('conduite');
    if (t.id !== 'grille' || spot.on || t.x > 0) return;
    spot.on = true; game.hud.banner(...T.conduite); say(['lac.conduite']);
  });
  E.on('swim:dive', id => { if (id === 'conduite') say(['lac.conduite.dans']); });
  E.on('swim:surface', id => { if (id === 'quai') finish('B', T.endB); });

  E.on('debug:warp', id => {
    if (!after(id, 'radeau')) return;
    raft = true;
    for (const e of game.entities) if (e.group === 'radeau' && e.alive) e.takeHit(99, 0, 1, 5, null);
    pass();
  });
}
