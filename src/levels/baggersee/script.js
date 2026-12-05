// Niveau 6 : le Baggersee, le centre commercial « BlingCo Lake Mall », la nuit (fiche docs/designs/niveau-baggersee.md).
// Une salle = un fichier ; ce script les branche. Route A (parvis) : l'arrière et la galerie, les rayons (infiltration ;
// marché noir en option), la réserve (combat), le toit (énigme → Stork), retour dans la galerie par l'escalier avant,
// la ligne de caisses (boss). Arrivées B (quai → réserve) et C (gaine technique → toit) : arrivee.js.
// Répliques : registre data/dialogues/baggersee.fr.js (say(ids)).
import { arrivee } from './arrivee.js';
import { infiltration } from './infiltration.js';
import { arriere } from './arriere.js';
import { galerie } from './galerie.js';
import { marcheNoir } from './marchenoir.js';
import { rayons } from './rayons.js';
import { reserve } from './reserve.js';
import { toit } from './toit.js';
import { caisses } from './caisses.js';
import L from './layout.js';

// ordre des salles sur la route A (points F2) : 'debug:warp' vers une salle → les précédentes sont faites
const ORDER = ['arriere', 'galerie', 'rayons', 'reserve', 'toit', 'retour', 'caisses'];

export default function script(game) {
  const after = (id, room) => ORDER.indexOf(id) > ORDER.indexOf(room);
  const ctx = { T: game.levelTexts, W: game.world, E: game.events, L, after, say: (ids, cb) => game.dialog.sayIds(ids, cb) };
  arrivee(game, ctx);
  infiltration(game, ctx);
  arriere(game, ctx);
  galerie(game, ctx);
  marcheNoir(game, ctx);
  rayons(game, ctx);
  reserve(game, ctx);
  toit(game, ctx);
  caisses(game, ctx);
}
