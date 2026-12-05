// Niveau 5 : le Baggersee, le lac (abords), 2026, au coucher de soleil (fiche docs/designs/niveau-baggersee.md, validée
// le 04/12). DONNÉES UNIQUEMENT ; décor : layout-decor.js ; lac, nage et fonds : layout-swim.js. Nord en haut (z négatif).
// Plan : avenue de Colmar et arrêt de tram Baggersee (ouest) · l'immense parking vide · le BlingCo Lake Mall (parvis et
// grille « Lake Pass requis » à l'ouest, quai des pompes à l'est, sur le lac) · le parc et la promenade de la rive nord,
// sous la Canardière · la plage privatisée (nord-est, carrefour) · le lac : bouées, ligne « Zone Premium » (plongée),
// radeau « Lake Lounge » au milieu · le sentier de la rive est · la forêt et la forêt en plastique (sud) · le chemin sud,
// fermé par une barrière de chantier côté parking (boucle : levier côté forêt).
// Rives : garde-corps (rambarde) au nord, le long du parc et au sud ; on se met à l'eau depuis la plage et les pontons.
// Le quai des pompes ne s'atteint qu'à la nage (grille de service au nord, levier côté quai : raccourci).
// Rectangles des zones et déclencheurs : [x min, x max, z max, z min] (Collision.inRect).
import { DECOR, PLASTIC } from './layout-decor.js';
import { WATERS, SWIM, FONDS, WATER_Y, GRAVIERE, CONDUITE } from './layout-swim.js';

const PI = Math.PI;
const WORLD = [-62, 60, 50, -62]; // dehors, la caméra reste dans le monde, pas dans la zone
const zone = (id, rect, cam = WORLD) => ({ id, rect, cam });
const floor = (rect, tex, y = 0) => ({ rect, tex, y, sky: true });
const rambarde = (x0, x1, z0, z1) => [x0, x1, z0, z1, 'rambarde']; // l'Ultra ne passe pas, le bretzel et les flèches si
const anneau = (x, z, lx, lz) => ({ type: 'anneau', x, z, y: 1.6, land: { x: lx, z: lz } });

export default {
  id: 'baggersee-abords',
  bg: 0xf2c27a, fog: [60, 150], // coucher de soleil doré ; les étapes de la lumière : sky.js
  playerStart: { x: -60, z: -2, face: 0 },
  opening: {
    shots: [
      { from: [40, 7, -52], to: [26, 7, -50], look: [0, 1, 0], lookTo: [-10, 2, 4], dur: 6 },
      { from: [12, 4, -14], to: [4, 4, -10], look: [-14, 2, -6], lookTo: [-14, 3, -4], dur: 6 },
      { from: [-48, 6, 16], to: [-56, 5, 4], look: [-30, 4, 2], lookTo: [-24, 5, -2], dur: 6 }
    ],
    captionAt: [0.4, 6, 12]
  },
  zones: [
    zone('graviere', GRAVIERE, GRAVIERE), zone('conduite', CONDUITE, CONDUITE),
    zone('tram', [-62, -56, 12, -16]), zone('parvis', [-40, -34, 22, -14]),
    zone('quai', [-14, -10, 22, -14]), zone('quai', [-10, -4, 4, 0]), zone('radeau', [11, 19, -19, -25]),
    zone('plage', [24, 60, -50, -62]), zone('plage', [40, 60, -20, -50]), zone('sentier', [40, 60, 14, -20]),
    zone('foret', [-10, 60, 50, 14]), zone('chemin', [-62, -10, 50, 22]), zone('parking', [-62, -40, 22, -30]),
    zone('lac', [-10, 40, 14, -50]), zone('promenade', [-62, 24, -30, -62]), zone('promenade', [-40, -10, -14, -30])
  ],
  floors: [
    floor([-62, -10, -30, -62], 'herbe'), floor([-40, -10, -14, -30], 'herbe'), floor([-62, -40, 22, -30], 'asphalte'),
    floor([-40, -14, 22, -14], 'dalles'), floor([-14, -10, 22, -14], 'beton'), floor([-10, 24, -50, -62], 'herbe'),
    floor([24, 60, -50, -62], 'sable'), floor([40, 60, -20, -50], 'sable'), floor([40, 60, 14, -20], 'terre'),
    floor([-10, 60, 50, 14], 'herbe'), floor([-62, -10, 50, 22], 'herbe'),
    floor([-40, 24, -50, -56], 'gravier', 0.01), floor([-36, -10, 33, 23], 'gravier', 0.01), floor([-10, 52, 32, 28], 'gravier', 0.012),
    ...FONDS.floors
  ],
  waters: WATERS,
  swim: SWIM,
  walls: FONDS.walls,
  blockers: [
    [-80, -62, 80, -80],                                                  // l'avenue de Colmar et le tram
    [-62, 61, -62, -63], [-62, 61, 51, 50], [60, 61, 51, -63],            // la Canardière (nord), la forêt (sud), bord est
    [-62, -10, 50, 34],                                                   // la haie du chemin sud
    [-36, -34, 22.3, 21.7]                                                // angle du centre : la barrière ferme le chemin
  ],
  glass: [
    rambarde(-10, 24, -49.7, -50.3), rambarde(-10.3, -10, -14, -50), rambarde(-10, 40, 14.3, 14), // rives nord, du parc, sud
    rambarde(-10.3, -10, -2, -14),                                        // grilles d'aspiration des pompes
    rambarde(-14, -10, 22.2, 21.7), rambarde(-10.3, -10, 22, 14),         // fond du quai
    rambarde(27.8, 28.2, 14, -50)                                         // ligne de bouées « Zone Premium » : on plonge dessous
  ],
  ...DECOR,
  blocks: [...DECOR.blocks, ...FONDS.blocks],
  doors: [
    { id: 'entree', rect: [-34.6, -34, 7, 1], open: false, style: 'grille', h: 3.4 },      // entrée du centre : Lake Pass requis
    { id: 'service', rect: [-14, -10, -13.7, -14.3], open: false, style: 'grille', h: 2.4 }, // grille de service du quai
    { id: 'barriere', rect: [-36.3, -35.7, 34, 22], open: false, style: 'palissade' }       // barrière de chantier BlingCo
  ],
  objects: [
    ...SWIM.bouees.map(b => ({ type: 'bouee', ...b, y: WATER_Y })), { type: 'bouee', line: [28, -50, 28, 14], y: WATER_Y, step: 2.4 },
    anneau(11.6, -22, 12.6, -22), anneau(-4.4, 2, -5.4, 2), anneau(34.4, -38, 35.4, -38),           // radeau, pontons
    // la vieille grille de la conduite (entrée B), qui dépasse de l'eau : on l'arrache au gaffe-grappin depuis le ponton
    { type: 'tractable', id: 'grille', x: 1.6, z: 2, w: 0.4, d: 3, h: 1.4, axis: 'x', min: -3.4, max: 1.6, label: 'GRILLE', color: 0x7a5a3a },
    // l'« Arbre Premium, 2 999 BC » : arraché au gaffe-grappin, il laisse voir la vraie souche (écharpe 3)
    { type: 'tractable', id: 'arbrePremium', x: 30, z: 34, w: 1.4, d: 1.4, h: 4, axis: 'z', min: 30, max: 34, model: 'ma_arbre', tint: PLASTIC, label: 'ARBRE PREMIUM' },
    { type: 'lever', id: 'service', model: 'pf_levier', x: -11, z: -12.6, rotY: 0 },             // côté quai : raccourci
    { type: 'lever', id: 'barriere', model: 'pf_levier', x: -33.5, z: 31.6, rotY: PI },          // côté forêt : boucle
    { type: 'lever', id: 'gaine', model: 'ma_arbre', x: 32, z: 31, prompt: 'gaine', solid: 0.6, tint: PLASTIC }, // l'arbre creux (entrée C)
    // baigneurs, volleyeurs, famille du barbecue (reviennent quand la plage est libérée), joggeuse du parcours de santé
    { type: 'figurant', id: 'baigneuse', label: 'BAIGNEUSE', x: 44, z: -30, rotY: PI, talk: true, hidden: true },
    { type: 'figurant', id: 'volleyeur', label: 'VOLLEYEUR', x: 48.5, z: -42, rotY: 0, talk: true, hidden: true },
    { type: 'figurant', id: 'volleyeuse', label: 'VOLLEYEUSE', x: 51.5, z: -38, rotY: PI, hidden: true },
    { type: 'figurant', id: 'famille', label: 'FAMILLE', x: 46, z: -54, rotY: -PI / 2, talk: true, hidden: true },
    { type: 'figurant', id: 'joggeuse', label: 'JOGGEUSE', x: 8, z: 30, rotY: PI, talk: true },
    // sous l'eau : sacs-méduses ; écharpes (la plage : quand elle est libérée, script)
    { type: 'meduse', x: 412, z: -13, phase: 0 }, { type: 'meduse', x: 424, z: -33, phase: 2 }, { type: 'meduse', x: 436, z: -6, phase: 4 },
    { type: 'echarpe', id: 'lac-graviere', x: 426.6, z: -24, label: 'ÉCHARPE (SECRÈTE)' },
    { type: 'echarpe', id: 'lac-foret', x: 30, z: 34, label: 'ÉCHARPE (OBJET)' }
  ],
  neons: [],
  lights: [
    { x: -50, z: -4, y: 10, color: 0xffd8a0, i: 10, d: 44 }, { x: 40, z: -44, y: 10, color: 0xffc890, i: 12, d: 44 },
    { x: 15, z: -22, y: 8, color: 0xffb070, i: 8, d: 30 }, { x: 20, z: 32, y: 10, color: 0xffd8a0, i: 10, d: 44 },
    { x: 422, z: -18, y: 9, color: 0x9fe0ff, i: 12, d: 50 }
  ],
  warps: [
    { id: 'tram', x: -60, z: -2, face: 0 }, { id: 'plage', x: 30, z: -56, face: 0 }, { id: 'lac', x: 36, z: -38, face: PI },
    { id: 'radeau', x: 15, z: -21, face: PI }, { id: 'quai', x: -6, z: 2, face: 0 }, { id: 'foret', x: 10, z: 26, face: 0 },
    { id: 'graviere', x: 404, z: -35, face: 0 }
  ]
};
