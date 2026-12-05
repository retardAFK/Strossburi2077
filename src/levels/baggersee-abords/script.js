// Niveau 5 : le Baggersee, le lac, au coucher de soleil (fiche docs/designs/niveau-baggersee.md). Pas de boss. Objectif
// donné par SCN : entrer dans le BlingCo Lake Mall, d'où se commandent les pompes. Une salle = un fichier ; ce script les
// branche, crée la nage (systems/Swim.js) et la lumière par étapes (sky.js).
// Trois entrées vers le niveau 6, transmises par la sauvegarde (completeLevel(texte, { entry })) : A (parvis, Lake Pass du
// radeau, depart.js), B (la vieille conduite sous la grille arrachée au gaffe-grappin, lac.js), C (l'arbre creux de la forêt
// en plastique, foret.js). À chacune, la nuit tombe et l'enseigne s'allume, puis le niveau 6.
// Répliques : registre data/dialogues/baggersee-abords.fr.js (say(ids)).
import { Swim } from '../../systems/Swim.js';
import { TUNING } from '../../data/tuning.js';
import { sky } from './sky.js';
import { depart } from './depart.js';
import { plage } from './plage.js';
import { lac } from './lac.js';
import { foret } from './foret.js';
import L from './layout.js';

// ordre des points F2 : 'debug:warp' vers un point → ce qui le précède sur le chemin principal est fait
const ORDER = ['tram', 'plage', 'lac', 'radeau', 'quai', 'foret', 'graviere'];

export default function script(game) {
  const T = game.levelTexts, E = game.events;
  const ctx = {
    T, W: game.world, E, L, sky: sky(game), swim: game.add(new Swim(game, L)), state: { pass: false, plage: false, done: false },
    after: (id, room) => ORDER.indexOf(id) > ORDER.indexOf(room),
    say: (ids, cb) => game.dialog.sayIds(ids, cb)
  };
  // fin du niveau, par l'une des trois entrées : la nuit tombe, l'enseigne du centre s'allume, puis le niveau 6
  ctx.finish = (entry, text) => {
    if (ctx.state.done) return; ctx.state.done = true;
    ctx.sky.set('nuit'); game.hud.banner(...T.enseigne, TUNING.lac.endFade + 1);
    setTimeout(() => game.completeLevel(text, { entry }), TUNING.lac.endFade * 1000);
  };
  E.on('swim:under', on => ctx.sky.under(on));
  depart(game, ctx);
  plage(game, ctx);
  lac(game, ctx);
  foret(game, ctx);
}
