// Niveau 6 : le Baggersee, le centre commercial « BlingCo Lake Mall », la nuit, 2026 (fiche docs/designs/niveau-baggersee.md).
// Reprend le contenu du Marché 2000. DONNÉES UNIQUEMENT. Maquette grise. Repère : x à droite, z négatif = vers le fond.
// 1 l'arrière, allée de service (z 8 → -30) · 2 la galerie et le hall, maquette du projet (→ -54) · 3 les rayons (→ -86)
// · 4 la réserve, porte du quai côté lac (→ -108) · 5 le toit et l'enseigne (→ -128) · B la ligne de caisses, à l'ouest de
// la galerie (x -36 → -11), le Gérant derrière son comptoir. Le marché noir (x 11 → 19) relie la galerie aux rayons.
// L'escalier avant du toit redescend dans la galerie (passage scripté, comme un étage) : la boucle du bâtiment.
const PI = Math.PI;
const VIO = 0xa98bff, PINK = 0xff4fa3, CYAN = 0x38f2ff, ORANGE = 0xff7a1a;
// enseigne « LAKE MALL » au bord du toit, lue depuis le parking : vue du toit, de derrière, elle se lit à l'envers
const WORD = ['L', 'A', 'K', 'E', 'M', 'A', 'L', 'L'], OFF = [1, 3, 6]; // lettres éteintes : A, E, L (ordre du mot)
const letterX = i => 5.6 - i * 1.4 - (i >= 4 ? 0.8 : 0); // espace entre LAKE et MALL

export default {
  id: 'baggersee',
  bg: 0x0b0a18, fog: [16, 58],
  playerStart: { x: -7, z: 0, face: PI },
  // arrivées depuis le niveau 5 (sauvegarde : entry) ; A par défaut (niveau lancé seul)
  entries: {
    A: { x: -7, z: 0, face: PI },             // parvis : devant l'entrée principale
    B: { x: 8.2, z: -97, face: PI },          // quai de livraison → la réserve
    C: { x: 8, z: -111, face: PI / 2 }        // gaine technique → le toit
  },
  opening: {
    shots: [
      { from: [4, 6, 10], to: [2, 5, 5], look: [-11, 2, 0], lookTo: [-11, 2.4, -2], dur: 6 },
      { from: [0, 3, 6], to: [0, 2.6, -6], look: [0, 1.5, -26], lookTo: [0, 1.5, -28], dur: 6 },
      { from: [0, 6, -112], to: [-3, 5, -118], look: [0, 2.5, -127.5], lookTo: [-7, 3, -127.5], dur: 6 }
    ],
    captionAt: [0.4, 6, 12]
  },
  zones: [
    { id: 'arriere', rect: [-10, 10, 8, -30] },
    { id: 'galerie', rect: [-10, 10, -30, -54] },
    { id: 'marchenoir', rect: [10, 19, -32, -64] },
    { id: 'rayons', rect: [-10, 10, -54, -86] },
    { id: 'reserve', rect: [-10, 10, -86, -108] },
    { id: 'toit', rect: [-10, 10, -108, -128] },
    { id: 'caisses', rect: [-36, -11, -30, -58], boss: true }
  ],
  floors: [
    { rect: [-10, 10, 8, -30], tex: 'asphalte', sky: true },
    { rect: [-10, 10, -30, -54], tex: 'carrelage' },
    { rect: [10, 19, -32, -64], tex: 'beton' },
    { rect: [-10, 10, -54, -86], tex: 'carrelage' },
    { rect: [-10, 10, -86, -108], tex: 'beton' },
    { rect: [-10, 10, -108, -128], tex: 'beton', sky: true },
    { rect: [-36, -11, -30, -58], tex: 'carrelage' }
  ],
  walls: [
    // ouest : entrée principale (rideau), grille des caisses, puis rayons et réserve
    [-11, -10, 8, 2, 'mur'], [-11, -10, -2, -39, 'mur'], [-11, -10, -43, -108, 'mur'],
    // est : galerie (porte violette), rayons (sortie du marché noir), réserve (porte du quai)
    [10, 11, 8, -37, 'mur'], [10, 11, -39, -60, 'mur'], [10, 11, -62, -96, 'mur'], [10, 11, -98, -108, 'mur'],
    // le marché noir : couloir d'étals entre la galerie et les rayons
    [11, 20, -31, -32, 'mur'], [19, 20, -32, -64, 'mur'], [11, 20, -64, -65, 'mur'],
    // cloisons entre les salles (passage au milieu)
    [-11, -1.5, -30, -31, 'mur'], [1.5, 11, -30, -31, 'mur'],
    [-11, -1.5, -54, -55, 'mur'], [1.5, 11, -54, -55, 'mur'],
    [-11, -1.5, -86, -87, 'mur'], [1.5, 11, -86, -87, 'mur'],
    [-11, -1.5, -108, -109, 'beton'], [1.5, 11, -108, -109, 'beton'],
    // le toit : escalier avant (ouest), bord de l'enseigne
    [-11, -10, -109, -118, 'beton'], [-11, -10, -121, -128, 'beton'], [10, 11, -109, -128, 'beton'], [-11, 11, -128, -129, 'beton'],
    // la ligne de caisses
    [-37, -36, -29, -59, 'mur'], [-37, -11, -29, -30, 'mur'], [-37, -11, -58, -59, 'mur']
  ],
  blockers: [[-11, 11, 8, 9], [-13, -11, -117, -122]],
  blocks: [
    // l'arrière : conteneurs à cartons et bennes qui cachent des lampes
    { x: -5, z: -8, w: 3, d: 2, h: 1.4, tex: 'beton', solid: true }, { x: 4.5, z: -14, w: 2, d: 3, h: 1.4, tex: 'beton', solid: true },
    { x: -3.5, z: -21, w: 3, d: 2, h: 1.4, tex: 'beton', solid: true }, { x: 6.5, z: -22, w: 2, d: 2, h: 1.4, tex: 'beton', solid: true },
    // la galerie : la maquette du projet BlingCo (le lac sous une verrière, la forêt en plastique) et des bancs
    { x: 0, z: -43, w: 6, d: 4, h: 0.8, tex: 'sol', solid: true },
    { x: -6.5, z: -48, w: 2.4, d: 0.8, h: 0.5, tex: 'beton', solid: true }, { x: 6.5, z: -36, w: 2.4, d: 0.8, h: 0.5, tex: 'beton', solid: true },
    // le marché noir : étals de ce que BlingCo a confisqué (on se cache derrière)
    { x: 13, z: -36, w: 2, d: 1.2, h: 1.2, tex: 'sol', solid: true }, { x: 17, z: -42, w: 2, d: 1.2, h: 1.2, tex: 'sol', solid: true },
    { x: 13, z: -49, w: 2, d: 1.2, h: 1.2, tex: 'sol', solid: true }, { x: 17, z: -56, w: 2, d: 1.2, h: 1.2, tex: 'sol', solid: true },
    // les rayons : 3 étagères, et des palettes « Tradition Certifiée » pour se cacher des scanners
    { x: -5, z: -68, w: 1.2, d: 14, h: 2.4, tex: 'mur', solid: true }, { x: 0, z: -68, w: 1.2, d: 14, h: 2.4, tex: 'mur', solid: true },
    { x: 5, z: -68, w: 1.2, d: 14, h: 2.4, tex: 'mur', solid: true },
    { x: 2.5, z: -64, w: 1.2, d: 1.2, h: 1.2, tex: 'sol', solid: true }, { x: -7.5, z: -70, w: 1.2, d: 1.2, h: 1.2, tex: 'sol', solid: true },
    { x: -2.5, z: -80.5, w: 1.2, d: 1.2, h: 1.2, tex: 'sol', solid: true }, { x: 7.5, z: -57.5, w: 1.2, d: 1.2, h: 1.2, tex: 'sol', solid: true },
    // la ligne de caisses : palettes contre le scanner du Gérant, et son comptoir-caisse (visuel ; obstacle = vitre)
    { x: -29, z: -40, w: 1.4, d: 1.4, h: 1.3, tex: 'sol', solid: true }, { x: -19, z: -40, w: 1.4, d: 1.4, h: 1.3, tex: 'sol', solid: true },
    { x: -24, z: -44.5, w: 1.4, d: 1.4, h: 1.3, tex: 'sol', solid: true },
    { x: -24, z: -50.5, w: 18, d: 0.6, h: 1.1, tex: 'beton' }
  ],
  // le comptoir arrête l'Ultra mais pas les flèches, le bretzel ni les étiquettes renvoyées
  glass: [[-33, -15, -50.2, -50.8]],
  doors: [
    { id: 'principale', rect: [-11, -10, 2, -2], open: false, style: 'rideau' },
    { id: 'violette', rect: [10, 11, -37, -39], open: false, style: 'porte', color: '#7a3cff' },
    { id: 'caisses', rect: [-11, -10, -39, -43], open: false, style: 'grille' },
    { id: 'quai', rect: [10, 11, -96, -98], open: false, style: 'rideau' },
    { id: 'escalier', rect: [-1.5, 1.5, -107.5, -108.5], open: false },
    { id: 'avant', rect: [-11, -10, -118, -121], open: false }
  ],
  objects: [
    { type: 'caisse', x: -8, z: 4, arrow: 'fumigene' },
    { type: 'neon', id: 'n1', x: 2.5, z: -5, color: PINK }, { type: 'neon', id: 'n2', x: -7.5, z: -15, color: VIO },
    { type: 'neon', id: 'n3', x: 2.6, z: -28.5, color: CYAN },
    // la galerie : caméras-scanners, les 3 pompes miniatures de la maquette (à casser : bretzel, flèches), la bannière
    { type: 'camera', x: -9.3, z: -34, from: 0.1, to: 0.9 }, { type: 'camera', x: 9.3, z: -52.5, from: -2.9, to: -2.2 },
    { type: 'cible', group: 'maquette', key: 0, x: -3.8, z: -43 }, { type: 'cible', group: 'maquette', key: 1, x: 0, z: -40.4 },
    { type: 'cible', group: 'maquette', key: 2, x: 3.8, z: -43 },
    { type: 'perchoir', id: 'banniere', x: 6, z: -53.3, y: 3.6, label: 'BANNIÈRE BLINGCO' },
    { type: 'camera', x: -9.3, z: -56, from: 0.1, to: 0.9 }, { type: 'camera', x: 9.3, z: -84.5, from: -2.9, to: -2.2 },
    { type: 'figurant', id: 'entretien', label: "AGENT D'ENTRETIEN", x: -8.5, z: -60.5, rotY: 0, talk: true },
    { type: 'figurant', id: 'employe', label: 'EMPLOYÉ DE NUIT', x: 8.5, z: -74, rotY: PI, talk: true },
    { type: 'figurant', id: 'scn', label: 'SCN', x: -7.5, z: -104, rotY: PI / 2, talk: true, hidden: true },
    { type: 'figurant', id: 'scn2', label: 'SCN', x: -5.5, z: -105, rotY: PI / 2, hidden: true },
    { type: 'caisse', x: 8.8, z: -77.5, arrow: 'court_circuit' },
    { type: 'caisse', x: 18, z: -62.5, arrow: 'court_circuit' },
    // écharpes : la planque de SCN (chemin principal) ; maquette et bannière : posées par galerie.js
    { type: 'echarpe', id: 'reserve', x: -8.6, z: -106.6 },
    ...WORD.map((char, i) => ({ type: 'lettre', x: letterX(i), z: -127.6, y: 2.4, rotY: PI, char, lit: !OFF.includes(i),
      group: 'enseigne', key: OFF.indexOf(i) })),
    { type: 'stork', x: -8.6, z: -127.4, y: 2.2 }
  ],
  ads: [
    { x: -9.9, z: -24, rotY: PI / 2, w: 3, y: 3, idx: 0 }, { x: 0, z: -85.4, w: 4, y: 3.2, idx: 1 },
    { x: 9.9, z: -90, rotY: -PI / 2, w: 3, y: 3, idx: 2 }, { x: -35.9, z: -42, rotY: PI / 2, w: 3.4, y: 3.4, idx: 3 },
    { x: -24, z: -57.9, w: 5, y: 4, idx: 0 },
    { x: 18.9, z: -38, rotY: -PI / 2, w: 3, y: 2.8, idx: 4 }, { x: 18.9, z: -50, rotY: -PI / 2, w: 3, y: 2.8, idx: 5 },
    { x: -9.9, z: -46, rotY: PI / 2, w: 3.4, y: 3.2, idx: 6 }, { x: 6, z: -53.9, w: 4, y: 4.4, idx: 7 }
  ],
  neons: [
    { x: -9.8, y: 3.8, z: -42, len: 22, axis: 'z', color: CYAN }, { x: 9.8, y: 3.8, z: -42, len: 22, axis: 'z', color: CYAN },
    { x: -9.8, y: 3.6, z: -70, len: 28, axis: 'z', color: VIO }, { x: 9.8, y: 3.6, z: -70, len: 28, axis: 'z', color: VIO },
    { x: 0, y: 3.4, z: -108.4, len: 3, axis: 'x', color: ORANGE }, { x: -24, y: 4.2, z: -57.8, len: 16, axis: 'x', color: PINK },
    { x: 18.8, y: 3.2, z: -48, len: 30, axis: 'z', color: VIO }
  ],
  lights: [
    { x: 0, z: -8, y: 7, color: 0x6a5acd, i: 8, d: 24 }, { x: 0, z: -22, y: 7, color: 0x6a5acd, i: 8, d: 24 },
    { x: 0, z: -36, y: 5, color: 0xd8f4ff, i: 9, d: 20 }, { x: 0, z: -48, y: 5, color: CYAN, i: 8, d: 18 },
    { x: 0, z: -62, y: 4, color: 0xc8d8ff, i: 9, d: 18 }, { x: 0, z: -78, y: 4, color: 0xc8d8ff, i: 9, d: 18 },
    { x: 0, z: -97, y: 4, color: 0xffc040, i: 12, d: 22 }, { x: 0, z: -118, y: 7, color: ORANGE, i: 10, d: 26 },
    { x: 15, z: -40, y: 4, color: 0x9a4dff, i: 7, d: 16 }, { x: 15, z: -56, y: 4, color: 0x9a4dff, i: 7, d: 16 },
    { x: -24, z: -36, y: 5, color: 0xffffff, i: 16, d: 26 }, { x: -24, z: -52, y: 5, color: VIO, i: 16, d: 22 }
  ],
  // F2 : dans l'ordre de la route A (ORDER, script.js)
  warps: [
    { id: 'arriere', x: -7, z: 0, face: PI }, { id: 'galerie', x: 0, z: -32, face: PI / 2 },
    { id: 'rayons', x: 0, z: -56, face: PI / 2 }, { id: 'reserve', x: 0, z: -88, face: PI / 2 },
    { id: 'toit', x: 0, z: -110, face: PI / 2 }, { id: 'retour', x: -8, z: -33.5, face: 0 },
    { id: 'caisses', x: -13, z: -41, face: PI }
  ]
};
