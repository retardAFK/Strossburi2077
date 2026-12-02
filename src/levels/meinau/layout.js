// Niveau 3 : la Meinau, intérieur du stade, 2026. Plan validé le 23/11 (docs/designs/meinau-interieur-plan.svg), habillé en
// toon le 02/12 (refonte exploration) : décor tools/blender/interieur_{bol,salles}.py → mi_*.glb (layout-decor.js). DONNÉES.
// Plan : x = (x_plan − 340) × 0,12 ; z = (y_plan − 340) × 0,12 (nord en haut, z négatif = nord).
// Coursive en anneau (le carrefour) autour des tribunes, pelouse au centre. Ouest : local du kop (Arc-Drapeau), le kop (tifo),
// vomitoire du kop vers la coursive sud (levier côté kop : boucle), loges VIP (verrou Arc-Drapeau, facultatives : flèches,
// soin). Est : vestiaires (écharpe), sous-sols techniques (verrou Arc-Drapeau) et le terminal BlingCo. Accès pelouse par le
// tunnel sud : tifo déployé + terminal piraté. Arrivées : A sud, B est, C ouest (niveau 2).
import { TUNING } from '../../data/tuning.js';
import { DECOR } from './layout-decor.js';

const PI = Math.PI, HOOK = TUNING.tifo.colors;
const WARM = 0xffe8c8, WHITE = 0xffffff, BLUE = 0x1f5fd0;

export default {
  id: 'meinau',
  bg: 0x9fb8d8, fog: [40, 120],
  playerStart: { x: 0, z: 28, face: PI / 2 }, // entrée A (le niveau 2 peut en choisir une autre : script, arrivee.js)
  opening: {
    shots: [
      { from: [-10, 3, 28], to: [10, 3, 28], look: [0, 2, 0], lookTo: [0, 3, 0], dur: 6 },
      { from: [-24, 4, -20], to: [-24, 5, -6], look: [0, 1, 0], lookTo: [0, 1, 0], dur: 6 },
      { from: [0, 22, 30], to: [0, 18, 20], look: [0, 0, 0], lookTo: [0, 0, -4], dur: 6 }
    ],
    captionAt: [0.4, 6, 12]
  },
  zones: [
    { id: 'local', rect: [-28.8, -18, -17, -24] },
    { id: 'kop', rect: [-28.8, -20.4, 16.8, -17] },
    { id: 'loges', rect: [-44, -36, 22, 4] },
    { id: 'vestiaires', rect: [36, 44, -4, -25] },
    { id: 'soussols', rect: [36, 44, 26, 9] },
    { id: 'acces', rect: [-2, 2, 24, 16.8] },
    { id: 'pelouse', rect: [-20.4, 20.4, 16.8, -16.8], boss: true },
    { id: 'coursive', rect: [-36, 36, 31, -31] }
  ],
  floors: [
    // la coursive (couverte), la pelouse et le kop (à ciel ouvert), le tunnel, le vomitoire, les annexes
    { rect: [-36, 36, -24, -31], tex: 'coursive' }, { rect: [-36, 36, 31, 24], tex: 'coursive' },
    { rect: [-36, -28.8, 24, -24], tex: 'coursive' }, { rect: [28.8, 36, 24, -24], tex: 'coursive' },
    { rect: [-28.8, -18, -17, -24], tex: 'coursive' }, { rect: [-2, 2, 24, 16.8], tex: 'coursive' },
    { rect: [-26.4, -24, 24, 16.8], tex: 'coursive' },
    { rect: [-28.8, -20.4, 16.8, -17], tex: 'coursive', sky: true }, { rect: [-20.4, 20.4, 16.8, -16.8], tex: 'pelouse', sky: true },
    { rect: [-44, -36, 22, 4], tex: 'moquette' }, { rect: [36, 44, -4, -25], tex: 'faience' }, { rect: [36, 44, 26, 9], tex: 'coursive' }
  ],
  walls: [
    // enceinte : portes des loges (ouest) et des vestiaires / sous-sols (est)
    [-37, 37, -31, -32, 'enceinte'], [-37, 37, 32, 31, 'enceinte'],
    [-37, -36, 31, 14, 'enceinte'], [-37, -36, 12, -31, 'enceinte'],
    [36, 37, 31, 18, 'enceinte'], [36, 37, 16, -13, 'enceinte'], [36, 37, -15, -31, 'enceinte'],
    // annexes
    [-45, -44, 23, 3, 'enceinte'], [-45, -36, 23, 22, 'enceinte'], [-45, -36, 4, 3, 'enceinte'],
    [44, 45, -3, -26, 'enceinte'], [36, 45, -3, -4, 'enceinte'], [36, 45, -25, -26, 'enceinte'],
    [44, 45, 27, 8, 'enceinte'], [36, 45, 27, 26, 'enceinte'], [36, 45, 9, 8, 'enceinte'],
    // local du kop (porte nord sur la coursive, porte sud vers le kop) et dos du kop
    [-29.4, -28.8, 16.8, -24, 'enceinte'], [-28.8, -24, -23.4, -24, 'enceinte'], [-22, -18, -23.4, -24, 'enceinte'],
    [-18.6, -18, -17, -24, 'enceinte'], [-28.8, -26, -16.6, -17, 'enceinte'], [-24, -18, -16.6, -17, 'enceinte']
  ],
  // collisions du décor (mi_*.glb) : tribunes pleines (le tunnel sud et le vomitoire du kop les traversent), balustrade
  // du kop, mâts, buvettes, escaliers barrés, portiques A, mobilier des annexes
  blockers: [
    [-18, 28.8, -16.8, -24], [20.4, 28.8, 16.8, -16.8], [-28.8, -26.4, 24, 16.8], [-24, -2, 24, 16.8], [2, 28.8, 24, 16.8],
    [-20.6, -20.2, 16.8, -16.8], ...[14, 10, -10, -14].map(z => [-28.6, -28.2, z + 0.2, z - 0.2]),
    ...[-16.8, 7.2].map(x => [x - 1.5, x + 1.5, -28.6, -31]), ...[-21.6, 16.8].map(x => [x - 1.5, x + 1.5, 31, 28.6]),
    [-28.6, -24.7, -24, -25.6], [24.7, 28.6, -24, -25.6], [24.7, 28.6, 25.6, 24], [-2.6, 2.9, 30.2, 29.8],
    [-19.7, -18.6, -19.4, -21.8], [-19.7, -18.6, -22.4, -23.4], [-19.7, -18.6, -17.5, -18.5],               // local du kop
    [-43.8, -43, 10, 5], [-41, -38.4, 8.65, 5.75], [-40.5, -37.9, 18.95, 16.05], [-42.7, -37.3, 22, 21.1],  // loges
    [-44, -41.4, 16.4, 14],
    [41.5, 42.5, -9, -21], [38.1, 38.9, -6.5, -9.5], [38.1, 38.9, -18.5, -21.5],                              // vestiaires
    [38.4, 39.6, 12.6, 11.4], [40.6, 43.5, 15.45, 14.55], [38.1, 39.9, 23.9, 22.1], [42.95, 44, 10.3, 9.3],   // sous-sols
    [42.95, 44, 13.9, 12.9]
  ],
  blocks: [],
  doors: [
    { id: 'local', rect: [-26, -24, -16.6, -17], open: false, style: 'porte', color: '#1f5fd0' },
    { id: 'loges', rect: [-37, -36, 14, 12], open: false, style: 'porte', color: '#c9a227' },
    { id: 'soussols', rect: [36, 37, 18, 16], open: false, style: 'porte', color: '#5d6478' },
    { id: 'vomitoire', rect: [-26.4, -24, 24, 23.4], open: false, style: 'grille', h: 3.2 }
  ],
  gates: [{ id: 'pelouse', model: 'pf_herse_laser', x: 0, z: 17, rotY: PI / 2, rect: [-2, 2, 17.3, 16.7] }],
  terminals: [{ x: 43.3, z: 11.6, rotY: PI, event: 'terminal:pelouse' }], // dans les sous-sols, derrière le verrou
  objects: [
    // local du kop : l'ancien (placeholder) qui confie l'Arc-Drapeau, 3 cibles du tuto au mur ouest
    { type: 'figurant', id: 'local', label: 'ANCIEN DU KOP', x: -21, z: -20.5, rotY: PI, hidden: true, talk: true },
    { type: 'cible', group: 'tutoArc', key: 'rouge', x: -28.3, z: -18.6, rotY: 0 },
    { type: 'cible', group: 'tutoArc', key: 'or', x: -28.3, z: -20.6, rotY: 0 },
    { type: 'cible', group: 'tutoArc', key: 'cyan', x: -28.3, z: -22.6, rotY: 0 },
    // le kop (tribune ouest) : 5 crochets du tifo face à la pelouse, l'écran géant sur la tribune est, le tifo derrière
    { type: 'crochet', group: 'tifo', key: 0, color: HOOK[0], x: -21.2, z: -8, y: 2.4 }, { type: 'crochet', group: 'tifo', key: 1, color: HOOK[1], x: -21.2, z: -4, y: 2.4 },
    { type: 'crochet', group: 'tifo', key: 2, color: HOOK[2], x: -21.2, z: 0, y: 2.4 }, { type: 'crochet', group: 'tifo', key: 3, color: HOOK[3], x: -21.2, z: 4, y: 2.4 },
    { type: 'crochet', group: 'tifo', key: 4, color: HOOK[4], x: -21.2, z: 8, y: 2.4 },
    { type: 'caisse', arrow: 'banniere', x: -27, z: -14 }, { type: 'caisse', arrow: 'banniere', x: -17, z: 12 }, // kop, pelouse
    { type: 'caisse', arrow: 'banniere', x: -37.9, z: 4.9 },                                                     // loges VIP
    { type: 'ecran', x: 20.2, z: 0, y: 4.3, w: 5, rotY: -PI / 2 },
    { type: 'tifo', x: -28.4, z: 0, y: 3.4, w: 16, h: 5, rotY: PI / 2 },
    { type: 'figurant', id: 'kop', label: 'LE KOP', x: -26, z: -6, hidden: true, chant: ['ALLEZ !', 'PAS À VENDRE !', "ICI, C'EST CHEZ NOUS !"] },
    { type: 'figurant', id: 'kop', label: 'LE KOP', x: -26, z: 6, hidden: true, chant: ['PAS À VENDRE !', 'ALLEZ !'] },
    // vomitoire du kop : le levier est côté kop, la grille côté coursive sud (boucle)
    { type: 'lever', id: 'vomitoire', model: 'pf_levier', x: -23, z: 15.8, rotY: 0, prompt: 'lever' },
    // verrous Arc-Drapeau : une cible BlingCo à côté de chaque porte (loges, sous-sols)
    { type: 'cible', group: 'verrouLoges', key: 'loges', x: -35.4, z: 15.6, rotY: 0 },
    { type: 'cible', group: 'verrouSoussols', key: 'soussols', x: 35.4, z: 19.6, rotY: PI },
    // buvettes : PNJ derrière le comptoir, qui donnent des indices (placeholders)
    { type: 'figurant', id: 'buvette1', label: 'BUVETIER', x: -16.8, z: -30.2, rotY: -PI / 2, talk: true },
    { type: 'figurant', id: 'buvette2', label: 'BUVETIÈRE', x: 7.2, z: -30.2, rotY: -PI / 2, talk: true },
    { type: 'figurant', id: 'buvette3', label: 'BUVETIER', x: -21.6, z: 30.2, rotY: PI / 2, talk: true },
    { type: 'figurant', id: 'buvette4', label: 'BUVETIÈRE', x: 16.8, z: 30.2, rotY: PI / 2, talk: true },
    // écharpes (3)
    { type: 'echarpe', id: 'interieur-pelouse', x: 13, z: -15.4, label: 'ÉCHARPE (PRINCIPALE)' },
    { type: 'echarpe', id: 'interieur-vestiaires', x: 43.3, z: -15, label: 'ÉCHARPE (SECRÈTE)' },
    { type: 'echarpe', id: 'interieur-soussols', x: 41.5, z: 21, label: 'ÉCHARPE (OBJET)' }
  ],
  ...DECOR,
  // ordre du tifo montré sur l'écran (indices de couleur des crochets)
  tifoOrder: [2, 0, 4, 1, 3],
  ads: [{ x: 0, z: -30.9, w: 4, y: 3.6, idx: 0 }, { x: 35.9, z: -6, rotY: -PI / 2, w: 3, y: 3.4, idx: 1 }, { x: -35.9, z: -12, rotY: PI / 2, w: 3, y: 3.4, idx: 2 }],
  neons: [],
  lights: [
    // coursive : néons chauds ; pelouse : projecteurs blancs ; kop : bleu
    { x: 0, z: -27.5, y: 5, color: WARM, i: 10, d: 30 }, { x: 0, z: 27.5, y: 5, color: WARM, i: 10, d: 30 },
    { x: -32.4, z: 0, y: 5, color: WARM, i: 10, d: 30 }, { x: 32.4, z: 0, y: 5, color: WARM, i: 10, d: 30 },
    { x: 0, z: 0, y: 14, color: WHITE, i: 30, d: 50 }, { x: -24, z: 0, y: 8, color: BLUE, i: 12, d: 24 },
    { x: -23, z: -20.5, y: 4, color: WHITE, i: 8, d: 14 }, { x: -40, z: 13, y: 4.5, color: 0xffd080, i: 8, d: 16 },
    { x: 40, z: -14, y: 4.5, color: WHITE, i: 8, d: 16 }, { x: 40, z: 17, y: 4.5, color: 0xc8f0ff, i: 8, d: 16 }
  ],
  warps: [
    { id: 'A', x: 0, z: 28, face: PI / 2 }, { id: 'local', x: -23, z: -21, face: -PI / 2 },
    { id: 'kop', x: -25, z: -12, face: 0 }, { id: 'loges', x: -38.5, z: 13, face: PI },
    { id: 'terminal', x: 41.5, z: 11.6, face: 0 }, { id: 'pelouse', x: 0, z: 15, face: PI / 2 }
  ],
  // arrivées depuis le niveau 2 (sauvegarde : entry)
  entries: { A: { x: 0, z: 28, face: PI / 2 }, B: { x: 32.4, z: -16.8, face: PI }, C: { x: -32.4, z: -4.8, face: 0 } }
};
