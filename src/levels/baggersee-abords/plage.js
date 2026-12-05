// Baggersee, le lac, salle 2 : la plage privatisée, carrefour du niveau (rive nord-est). Transats payants, filet de volley
// confisqué, barbecues sous scellés, portique à bracelets. Deux vagues de Sauveteurs Premium sur le sable ; plage libérée :
// les baigneurs reviennent, la lumière passe à l'orange, l'écharpe 1 est au filet de volley rendu aux joueurs, la baigneuse
// indique la borne du radeau. Tuto de nage au ponton de la plage. Trois chemins : le lac, le sentier de la forêt, le parking.
import { EcharpeMarqueur } from '../../entities/props/EcharpeMarqueur.js';
import { Pickup } from '../../entities/props/Pickup.js';

const PI = Math.PI;
const WAVES = {
  plage1: [[32, -58, -PI / 2], [40, -54, PI], [48, -58, PI]],      // sur la plage nord, tournés vers la promenade
  plage2: [[46, -46, PI], [54, -36, PI], [46, -26, PI / 2]]       // sur la plage est
};

export function plage(game, { T, E, say, sky, state, after }) {
  let started = false;
  const spawn = g => { for (const [x, z, face] of WAVES[g]) game.spawn('sauveteur', x, z, g, { face }); };
  const start = () => {
    if (started) return; started = true;
    game.setCheckpoint(27, -56, 0);
    say(['lac.plage.1'], () => { if (!state.plage) spawn('plage1'); });
  };
  game.trigger([26, 60, -50, -62], start); game.trigger([40, 60, -20, -50], start);
  game.onGroupCleared('plage1', () => { if (state.plage) return; say(['lac.plage.2']); spawn('plage2'); });
  game.onGroupCleared('plage2', () => { liberate(); say(['lac.plage.libre']); });
  const liberate = () => {
    if (state.plage) return; state.plage = true;
    sky.set('orange'); game.hud.banner(...T.plageLibre);
    for (const id of ['baigneuse', 'volleyeur', 'volleyeuse', 'famille']) E.emit('pnj:show:' + id);
    game.add(new EcharpeMarqueur(game, { id: 'lac-plage', x: 50.7, z: -40, label: 'ÉCHARPE (PRINCIPALE)' }));
    game.add(new Pickup(game, { x: 44, z: -50 }));
    game.setCheckpoint(38, -42, PI);
  };
  // tuto de nage, au ponton de la plage
  game.trigger([34, 40, -36, -40], () => say(['lac.nage.1', 'lac.nage.2']));
  E.on('pnj:talk', id => { if (['baigneuse', 'volleyeur', 'famille'].includes(id)) say([`lac.${id}`]); });

  E.on('debug:warp', id => {
    if (!after(id, 'plage')) return;
    started = true;
    for (const e of game.entities) if (/^plage/.test(e.group || '') && e.alive) e.takeHit(99, 0, 1, 5, null);
    liberate();
  });
}
