// Décor du Baggersee, le lac (DONNÉES) : modèles toon déjà exportés (avenue de Colmar et tram des abords de la Meinau,
// voitures, arbres, bancs, lampadaires, bittes et pieux du Port du Rhin), posés par World (props), et volumes texturés
// (blocks) aux matières du lieu (TexturesLac.js) : centre commercial, barres de la Canardière, pontons et radeau en bois,
// pompes BlingCo, plage. Pas de bloc gris étiqueté : seuls les personnages sans design restent en placeholders.
import { TEXTS } from '../../data/texts.fr.js';
import { WATER_Y } from './layout-swim.js';

const PI = Math.PI;
const car = (x, z, v, rotY = 0) => ({ model: 'ma_voiture_' + v, x, z, rotY, box: [x - 1, x + 1, z - 2.2, z + 2.2] });
const tree = (x, z, model = 'ma_arbre') => ({ model, x, z, rotY: (x * 7 + z * 3) % 6, solid: 0.5 });
const lamp = (x, z, rotY = 0) => ({ model: 'ma_lampadaire', x, z, rotY, solid: 0.25 });
const bench = (x, z, rotY = 0) => ({ model: 'ma_banc', x, z, rotY, solid: 0.6 });
const bitte = (x, z) => ({ model: 'prh_bitte', x, z, solid: 0.3 });
const pieu = (x, z) => ({ model: 'prh_pieu', x, z, y: WATER_Y - 0.4 });
const bay = (x, z) => ({ x, z, w: 0.12, d: 4.6, h: 0.03, tex: 'ph_blanc' });          // ligne blanche du parking
const wood = (x, z, w, d) => ({ x, z, w, d, h: 0.65, y: WATER_Y, tex: 'plancher' }); // ponton, radeau : dessus à y ≈ 0
const rail = (x, z, w, d) => ({ x, z, w, d, h: 0.9, tex: 'plancher' });              // garde-corps en bois (collision : glass)
const block = (x, z, w, d, h, tex, y = 0, solid = true) => ({ x, z, w, d, h, y, tex, solid });

// forêt : vrais arbres (feuillus et peupliers) ; forêt en plastique : arbres à étiquette de prix
const FORET = [[-6, 18], [-2, 24], [4, 38], [-6, 44], [10, 46], [16, 20], [12, 36], [20, 46], [42, 20], [46, 30], [52, 18],
  [56, 26], [44, 44], [54, 40], [58, 47], [-8, 34], [2, 47], [50, 10], [56, 2], [44, -6], [57, -14], [26, 47], [36, 47]];
export const PLASTIC = [0x3cff5a, 0.55]; // vert trop vert
const PLASTIQUE = [[22, 22], [26, 26], [34, 22], [38, 27], [24, 37], [36, 36], [40, 40], [28, 41]];

export const DECOR = {
  props: [
    { model: 'ma_avenue', x: -68, z: -8 }, { model: 'ma_tram', x: -67, z: -2 },
    // l'immense parking vide : quatre voitures
    car(-58.7, -16, 'w'), car(-48.3, -11, 'r', PI), car(-43.1, 3, 'b'), car(-53.5, 8, 'j', PI),
    lamp(-54, -26), lamp(-54, -6), lamp(-54, 14), lamp(-42, 18, PI), lamp(-30, -54), lamp(-10, -54), lamp(10, -54),
    // la promenade de la rive nord, sous la Canardière ; le parc
    ...[[-36, -40], [-28, -34], [-20, -42], [-50, -44], [-58, -36], [-16, -24], [-30, -22], [-46, -56]].map(([x, z]) => tree(x, z)),
    ...[[-6, -58], [4, -60], [14, -58]].map(([x, z]) => tree(x, z, 'ma_peuplier')),
    bench(-20, -56.8), bench(0, -56.8), bench(16, -56.8),
    // la forêt, les rives, la haie du chemin sud
    ...FORET.map(([x, z]) => tree(x, z, (x + z) % 3 ? 'ma_arbre' : 'ma_peuplier')), ...PLASTIQUE.map(([x, z]) => ({ ...tree(x, z), tint: PLASTIC })),
    ...[-58, -50, -42, -30, -22, -14].map(x => tree(x, 37, 'ma_peuplier')),
    // quai des pompes, pontons, radeau
    bitte(-10.5, -13), bitte(-10.5, 6), bitte(-10.5, 12), bitte(-4.5, 0.5), bitte(-4.5, 3.5),
    bitte(34.5, -36.5), bitte(34.5, -39.5), bitte(18.5, -24.5), bitte(11.5, -19.5),
    pieu(11.2, -25.2), pieu(18.8, -25.2), pieu(11.2, -18.8), pieu(18.8, -18.8), pieu(-4.2, -0.2), pieu(-4.2, 4.2),
    { model: 'prh_caisse', x: -12.6, z: 16, solid: 0.6 }, { model: 'prh_caisse', x: -12.6, z: 18, solid: 0.6 }
  ],
  blocks: [
    // les barres de la Canardière (bord nord)
    ...[[-50, 18], [-26, 22], [-2, 16], [22, 20], [46, 18]].map(([x, h]) => block(x, -68, 20, 10, h, 'immeuble', 0, false)),
    // le BlingCo Lake Mall : volume, acrotère doré, auvent de l'entrée (façade ouest, côté parvis)
    block(-24, 4, 20, 36, 10, 'mall'), block(-24, 4, 20.4, 36.4, 0.6, 'pompe', 10, false), block(-35, 4, 2, 8, 0.4, 'pompe', 3.6, false),
    // les pompes BlingCo, contre la façade est ; les grilles d'aspiration et les tuyaux plongent dans le lac
    block(-13, -10, 2, 2.4, 2.8, 'pompe'), block(-13, -5, 2, 2.4, 2.8, 'pompe'), block(-13, 10, 2, 2.4, 2.8, 'pompe'),
    block(-10.15, -8, 0.3, 12, 1.2, 'pompe', -0.9, false),
    block(-7, -10, 6, 0.8, 0.8, 'pompe', -1.1, false), block(-7, -5, 6, 0.8, 0.8, 'pompe', -1.1, false),
    // pontons et radeau « Lake Lounge » (bar flottant VIP : comptoir)
    wood(37, -38, 6.2, 4.2), wood(-7, 2, 6.2, 4.2), wood(15, -22, 8.2, 6.2), block(15, -24.3, 5, 1, 1.1, 'pompe'),
    // garde-corps : rive nord, rive du parc, rive sud (la forêt), fond du quai
    rail(7, -50.15, 34, 0.15), rail(-10.15, -32, 0.15, 36), rail(15, 14.15, 50, 0.15), rail(-12, 21.85, 4, 0.15),
    rail(-10.15, 18, 0.15, 8),
    // la plage privatisée : portique à bracelets, transats payants, filet de volley confisqué, barbecues sous scellés,
    // l'enceinte « Lake Vibes »
    block(24, -57.6, 0.4, 0.4, 3, 'pompe'), block(24, -52.4, 0.4, 0.4, 3, 'pompe'), block(24, -55, 0.5, 5.6, 0.4, 'pompe', 3, false),
    ...[30, 34, 38, 42, 46, 50, 54].map(x => block(x, -59.5, 0.9, 1.9, 0.35, 'plancher', 0, false)),
    ...[-46, -38, -30].map(z => block(56, z, 1.9, 0.9, 0.35, 'plancher', 0, false)),
    block(50, -44, 0.2, 0.2, 2.5, 'beton'), block(50, -36, 0.2, 0.2, 2.5, 'beton'), block(50, -40, 0.06, 8, 0.9, 'filet', 1.5, false),
    block(44, -56, 1.2, 0.8, 0.9, 'rouille'), block(48, -56, 1.2, 0.8, 0.9, 'rouille'), block(46, -56, 4.6, 0.1, 0.12, 'pompe', 0.95, false),
    block(57, -24, 1.4, 1.4, 3.2, 'pompe'),
    // parcours de santé (agrès en bois)
    block(0, 26.5, 3, 0.25, 1.6, 'plancher'), block(14, 33.5, 0.25, 3, 1.1, 'plancher'), block(44, 33.5, 3, 0.25, 2, 'plancher'),
    // la souche de l'« Arbre Premium » (écharpe 3) et le parking : lignes des places
    block(30, 34, 1, 1, 0.35, 'terre', 0, false),
    ...[-16, -11, 3, 8].flatMap(z => [0, 1, 2, 3, 4, 5, 6, 7].map(k => bay(-60 + k * 2.6, z)))
  ],
  ads: [
    { x: -34.1, z: 4, rotY: -PI / 2, w: 10, y: 7, idx: 0 }, { x: -13.9, z: 4, rotY: PI / 2, w: 12, y: 7, idx: 0 },
    { x: -24, z: -14.1, rotY: PI, w: 8, y: 6.5, idx: 7 },
    { x: 24, z: -55, rotY: -PI / 2, w: 4, y: 4.6, idx: 1 }, { x: 15, z: -24.85, w: 4, y: 2.6, idx: 2 },
    { x: 57, z: -24.75, rotY: PI, w: 2.4, y: 4.2, idx: 5 }, { x: 28.3, z: -30, rotY: PI / 2, w: 3, y: 1.4, idx: 6 },
    { x: 40.5, z: 30, rotY: PI / 2, w: 4, y: 3, idx: 3 },
    ...PLASTIQUE.map(([x, z]) => ({ x: x + 0.8, z: z + 0.8, rotY: PI / 4, w: 1.4, y: 1.4, idx: 4 }))
  ],
  // indice de l'entrée C : l'autocollant sur l'arbre creux
  graffiti: [{ text: TEXTS.baggerseeAbords.sticker, color: '#e0b040', x: 32, z: 31.6, y: 1.2 }]
};
