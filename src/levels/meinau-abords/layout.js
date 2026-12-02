// Niveau 2 : la Meinau, abords du stade, 2026, de jour. Plan validé le 23/11 (docs/designs/brief-greybox-meinau.md,
// docs/designs/meinau-abords-plan.svg), habillé en toon et rouvert à l'exploration le 02/12 (docs/designs/refonte-exploration.md).
// DONNÉES UNIQUEMENT ; décor (modèles .glb) : layout-decor.js. Plan calé sur la vue satellite, nord en haut (z négatif) :
// x = (x_plan − 344) × 0,2 ; z = (y_plan − 344) × 0,2. Zones ouvertes reliées : arrivée tram (ouest) · parking · parvis sud ·
// parc et jardins familiaux (sud) · berge du Rhin tortu · terrain vague, chantier BlingCo (par la passerelle) · rive est
// (chemin le long du centre d'entraînement grillagé, jusqu'au pont du parc : boucle).
// Entrées du stade (→ niveau 3) : A portique (parvis) · B grille côté Rhin (accréditation BlingCo, trouvée sur le chantier)
// · C issue de secours (secret, borne du parking). Décisions de Maxime du 23/11 : passerelle, accréditation, terrain vague = BlingCo.
// Rhin tortu : plusieurs rectangles d'eau qui se touchent (berges seulement côté terre, systems/Water.js) ; sous les
// passerelles, l'eau ne bloque pas (walk) et le tablier du modèle la recouvre.
import { TEXTS } from '../../data/texts.fr.js';
import { DECOR } from './layout-decor.js';

const PI = Math.PI;
const RIVER = { levels: [-0.45], tex: 'riviere', bank: 'terre' };
const river = (id, rect, walk = false) => ({ id, rect, ...RIVER, walk });
const herbe = rect => ({ rect, tex: 'herbe', sky: true });
const over = (rect, tex, y = 0.01) => ({ rect, tex, y, sky: true }); // sol posé sur l'herbe
const glassX = (x0, x1, z) => [x0, x1, z + 0.15, z - 0.15, 'rambarde'];   // clôture le long de x (le bretzel passe)
const glassZ = (x, z0, z1) => [x - 0.15, x + 0.15, z1, z0, 'rambarde'];   // clôture le long de z

export default {
  id: 'meinau-abords',
  bg: 0x9fc8ec, fog: [55, 160], // ciel de jour
  playerStart: { x: -38, z: -45, face: 0 },
  opening: {
    shots: [
      { from: [-44, 6, -40], to: [-36, 5, -38], look: [0, 6, -30], lookTo: [0, 8, -14], dur: 6 },
      { from: [-10, 5, 12], to: [2, 5, 10], look: [-2, 8, -12], lookTo: [-2, 10, -12], dur: 6 },
      { from: [10, 14, 40], to: [-10, 14, 36], look: [0, 0, 20], lookTo: [0, 2, 0], dur: 6 }
    ],
    captionAt: [0.4, 6, 12]
  },
  zones: [
    { id: 'tram', rect: [-50, -26.8, -38.8, -52.4] },
    { id: 'parking', rect: [-50, -23.8, -6.8, -38.8] },
    { id: 'jardins', rect: [-8.8, 13.2, 49.2, 25.2] },
    { id: 'parvis', rect: [-23.8, 17, 12, -10.4] },
    { id: 'riveEst', rect: [23.5, 29.2, 20.5, -4.5] },
    { id: 'riveEst', rect: [20.5, 29.2, 52.4, 20.5] },
    { id: 'riveEst', rect: [29.2, 62, 52.4, 44] },
    { id: 'berge', rect: [16, 25, 52.4, -52.4] },
    { id: 'parc', rect: [-50, 16, 52.4, 12] },
    { id: 'terrain', rect: [26, 62, 0, -52.4] },
    { id: 'centre', rect: [26, 62, 52.4, 0] },
    { id: 'nord', rect: [-62, 62, 52.4, -52.4] }
  ],
  // herbe partout sauf sur le Rhin tortu ; enrobé, dalles, gravier et terre posés dessus
  floors: [
    herbe([-62, 18.5, 52.4, -52.4]), herbe([18.5, 21.5, 18.5, -52.4]), herbe([21.5, 25, -6.5, -52.4]),
    herbe([20.5, 62, 52.4, 20.5]), herbe([23.5, 62, 20.5, -4.5]), herbe([27, 62, -4.5, -52.4]),
    over([-50, -23.8, -38.8, -52.4], 'dalles'), over([-50, -23.8, -6.8, -38.8], 'asphalte'),         // tram, parking
    over([-23.8, 25, -6.8, -52.4], 'dalles'), over([-23.8, 21.5, 12, -6.8], 'dalles'),               // tour du stade, parvis
    over([15.5, 18.5, 52.4, 12], 'gravier'), over([-48, 15.5, 24, 21.6], 'gravier', 0.012),          // berge, allée du parc
    over([-31, -28.6, 52.4, 12], 'gravier'), over([27, 62, -4.5, -52.4], 'terre'),                    // allée, terrain vague
    over([23.5, 28.6, 20.5, -4.5], 'gravier'), over([20.5, 28.6, 52.4, 20.5], 'gravier')              // chemin de la rive est
  ],
  waters: [
    river('rhinN', [25, 27, -22.6, -52.4]), river('sousPasserelle', [25, 27, -20.2, -22.6], true),
    river('rhinB', [25, 27, -6.5, -20.2]), river('coude1', [21.5, 27, -4.5, -6.5]), river('rhinC', [21.5, 23.5, 18.5, -4.5]),
    river('coude2', [18.5, 23.5, 20.5, 18.5]), river('rhinS', [18.5, 20.5, 38.8, 20.5]),
    river('sousPont', [18.5, 20.5, 41.2, 38.8], true), river('rhinSud', [18.5, 20.5, 52.4, 41.2])
  ],
  walls: [],
  blockers: [
    [-62, -50, 52.4, -52.4],                                                       // le tram et l'avenue de Colmar
    [-63, 63, -52.4, -53.4], [-63, 63, 53.4, 52.4], [-63, -62, 53.4, -53.4], [62, 63, 53.4, -53.4], // talus, maisons, bords
    [-23.8, 22.2, -13.6, -52.4], [-23.8, 22.2, -10.4, -13.6],                       // le stade jusqu'au talus, tribune sud
    [-6.1, -5.1, -8.3, -10.5], [-0.7, 0.3, -8.3, -10.5],                           // poteaux du portique A
    [-26.8, -23.8, -25.4, -25.8], [-26.8, -23.8, -31.8, -32.2],                    // murets de l'alcôve C
    [35, 45, -39.85, -40.15], [55.85, 56.15, -13, -27], [33.4, 41, -6.3, -9.7],    // chantier : palissades, pelleteuse
    [45, 51, -34, -38], [53.4, 54.6, -37.4, -38.6], [40.4, 43.6, -12.5, -15.5],    // bungalow, toilettes, tas de sable
    [48.9, 53.1, -9.05, -12.95], [51.6, 54.4, -26.65, -29.35], [61.4, 62, 0, -52.4], // tas, gravier, clôture du bord est
    [37.8, 40.2, -33.65, -34.35], [40.8, 43.2, -33.65, -34.35], [50.3, 52.7, -20.65, -21.35], // barrières de chantier
    [-5.5, -2.5, 32.5, 29.5], [4.5, 7.5, 32, 29], [-4.5, -1.5, 45.5, 42.5], [8, 11, 43.5, 40.5] // cabanes des jardins
  ],
  // clôtures basses : l'Ultra ne passe pas, le bretzel si (tag 'rambarde')
  glass: [
    glassZ(-8, -4.5, 2.5), glassZ(-5, -4.5, 2.5), glassZ(-2, -4.5, 2.5),                              // file des portiques
    glassX(-8.8, 13.2, 25.4), glassZ(-8.6, 25.4, 49), glassX(-8.8, 13.2, 49), glassZ(13, 33, 49),     // jardins familiaux
    glassX(3, 5, 36), glassX(7, 12.85, 36), glassZ(3, 36, 48.85),                                       // parcelle saisie
    glassZ(29.2, 0, 44), glassX(29.2, 62, 0.2), glassX(29.2, 62, 44)                                  // centre d'entraînement
  ],
  blocks: [],
  doors: [
    { id: 'raccourci', rect: [-26.8, -26, -25.4, -32.2], open: false, style: 'porte', color: '#4f7d62' }, // côté parking de l'alcôve C
    { id: 'grilleB', rect: [22.2, 24.6, -32.6, -33.4], open: false, style: 'grille' }, // grille côté Rhin : l'accréditation l'ouvre
    { id: 'parcelle', rect: [5, 7, 36.2, 35.8], open: false, style: 'grille', h: 1.8 }, // parcelle saisie : la borne au bretzel
    { id: 'pontSud', rect: [20.5, 21.1, 41.2, 38.8], open: false, style: 'grille', h: 2.2 } // pont du parc : levier côté rive est
  ],
  lasers: [{ id: 'portique', x0: -5.1, x1: -0.7, z: -8.5 }],
  // borne BlingCo plantée au milieu de la parcelle saisie : hors de portée à pied et de l'écharpe, pas du bretzel
  switches: [{ group: 'parcelle', x: 7, z: 42, rotY: PI / 2 }],
  objects: [
    // borne du parking (cachée entre les voitures) : ouvre le raccourci vers l'issue de secours C
    { type: 'terminal', x: -47.5, z: -27, rotY: 0, event: 'terminal:parking' },
    // levier du portail du pont du parc, côté rive est (hors d'atteinte depuis le pont)
    { type: 'lever', id: 'pontSud', model: 'pf_levier', x: 23, z: 37, rotY: 0, prompt: 'lever' },
    // supporters et habitants (placeholders, designs attendus)
    { type: 'figurant', id: 'supporter', label: 'SUPPORTER', x: -14, z: 6, rotY: PI / 2, talk: true },
    { type: 'figurant', label: 'SUPPORTRICE', x: -12.5, z: 7, rotY: PI / 2 },
    { type: 'figurant', id: 'habitante', label: 'HABITANTE', x: -30, z: 30, rotY: 0, talk: true },
    { type: 'figurant', id: 'jardinier', label: 'JARDINIER', x: 0, z: 36, rotY: PI, talk: true },
    { type: 'figurant', label: 'SUPPORTER', x: -40, z: -44, rotY: 0 },
    // l'accréditation BlingCo, devant le bungalow du chantier : elle ouvre la grille B
    { type: 'objet', id: 'accreditation', x: 48, z: -33, label: 'ACCRÉDITATION BLINGCO' },
    // écharpes (3) : parking (entre les voitures), parcelle saisie (bretzel), terrain vague (après la passerelle)
    { type: 'echarpe', id: 'abords-parking', x: -38.4, z: -18.2, label: 'ÉCHARPE (PRINCIPALE)' },
    { type: 'echarpe', id: 'abords-jardins', x: 11.5, z: 46.5, label: 'ÉCHARPE (SECRÈTE)' },
    { type: 'echarpe', id: 'abords-terrain', x: 45.6, z: -12.2, label: 'ÉCHARPE (OBJET)' }
  ],
  ...DECOR,
  graffiti: [{ text: TEXTS.meinauAbords.graffiti[0], color: '#3f86ff', x: -25.3, z: -25.37, y: 1.3 }], // indice de l'entrée C
  ads: [{ x: -3, z: -10.3, w: 6, y: 4.5, idx: 0 }, { x: -24, z: 5, rotY: PI / 2, w: 3, y: 3, idx: 1 }, { x: 40, z: -39.7, w: 5, y: 3.6, idx: 2 }],
  neons: [],
  lights: [
    { x: -38, z: -40, y: 10, color: 0xffffff, i: 10, d: 40 }, { x: -2, z: 0, y: 10, color: 0xffffff, i: 12, d: 40 },
    { x: -20, z: 32, y: 10, color: 0xfff4e0, i: 10, d: 44 }, { x: 40, z: -10, y: 10, color: 0xffffff, i: 8, d: 44 }
  ],
  warps: [
    { id: 'tram', x: -38, z: -45, face: 0 }, { id: 'parking', x: -30, z: -28, face: 0 },
    { id: 'parvis', x: -4, z: 5, face: PI / 2 }, { id: 'berge', x: 20, z: -6, face: PI / 2 }, { id: 'parc', x: -20, z: 20, face: -PI / 2 },
    { id: 'terrain', x: 32, z: -21.4, face: 0 }, { id: 'jardins', x: 6, z: 34.5, face: -PI / 2 }, { id: 'riveEst', x: 25.5, z: 30, face: -PI / 2 }
  ]
};
