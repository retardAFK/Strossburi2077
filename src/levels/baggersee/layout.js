// Niveau 6 : le Baggersee, le centre commercial « BlingCo Lake Mall », la nuit, 2026 (fiche docs/designs/niveau-baggersee.md).
// Reprend le contenu du Marché 2000. DONNÉES UNIQUEMENT ; décor (modèles toon, mobilier, panneaux, dehors) : layout-decor.js.
// Repère : x à droite, z négatif = vers le fond.
// 1 l'arrière, allée de service (z 8 → -30) · 2 la galerie et le hall, maquette du projet (→ -54) · 3 les rayons (→ -86)
// · 4 la réserve, porte du quai côté lac (→ -108) · 5 le toit et l'enseigne (→ -128) · B la ligne de caisses, à l'ouest de
// la galerie (x -36 → -11), le Gérant derrière son comptoir. Le marché noir (x 11 → 19) relie la galerie aux rayons.
// L'escalier avant du toit redescend dans la galerie (passage scripté, comme un étage) : la boucle du bâtiment.
import { DECOR } from './layout-decor.js';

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
    { rect: [-10, 10, -30, -54], tex: 'mallSol' },
    { rect: [10, 19, -32, -64], tex: 'beton' },
    { rect: [-10, 10, -54, -86], tex: 'hyperSol' },
    { rect: [-10, 10, -86, -108], tex: 'quaiSol' },
    { rect: [-10, 10, -108, -128], tex: 'toiture', sky: true },
    { rect: [-36, -11, -30, -58], tex: 'hyperSol' },
    ...DECOR.floors
  ],
  // murs : chaque face prend la matière de sa salle (les murs partagés sont en deux demi-épaisseurs) ; dehors, la façade
  // du centre ('mall', comme vue du lac au niveau 5)
  walls: [
    // ouest : façade de l'allée et entrée principale (rideau) ; galerie | caisses (grille) ; rayons, réserve
    [-11, -10, 8, 2, 'mall'], [-11, -10, -2, -30, 'mall'],
    [-11, -10.5, -30, -39, 'hyperMur'], [-10.5, -10, -30, -39, 'mallMur'], [-11, -10.5, -43, -54, 'hyperMur'], [-10.5, -10, -43, -54, 'mallMur'],
    [-11, -10, -54, -86, 'hyperMur'], [-11, -10, -86, -108, 'parpaing'],
    // est : galerie (porte violette), rayons (sortie du marché noir), réserve (porte du quai) ; l'allée : clôture (blockers)
    [10, 10.5, -30, -37, 'mallMur'], [10.5, 11, -30, -37, 'noirMur'], [10, 10.5, -39, -54, 'mallMur'], [10.5, 11, -39, -54, 'noirMur'],
    [10, 10.5, -54, -60, 'hyperMur'], [10.5, 11, -54, -60, 'noirMur'], [10, 11, -62, -86, 'hyperMur'],
    [10, 11, -86, -96, 'parpaing'], [10, 11, -98, -108, 'parpaing'],
    // le marché noir : couloir d'étals entre la galerie et les rayons
    [11, 20, -31, -31.5, 'mall'], [11, 20, -31.5, -32, 'noirMur'], [19, 20, -32, -64, 'noirMur'], [11, 20, -64, -65, 'noirMur'],
    // cloisons entre les salles (passage au milieu)
    [-11, -1.5, -30, -30.5, 'mall'], [1.5, 11, -30, -30.5, 'mall'], [-11, -1.5, -30.5, -31, 'mallMur'], [1.5, 11, -30.5, -31, 'mallMur'],
    [-11, -1.5, -54, -54.5, 'mallMur'], [1.5, 11, -54, -54.5, 'mallMur'], [-11, -1.5, -54.5, -55, 'hyperMur'], [1.5, 11, -54.5, -55, 'hyperMur'],
    [-11, -1.5, -86, -86.5, 'hyperMur'], [1.5, 11, -86, -86.5, 'hyperMur'], [-11, -1.5, -86.5, -87, 'parpaing'], [1.5, 11, -86.5, -87, 'parpaing'],
    [-11, -1.5, -108, -108.5, 'parpaing'], [1.5, 11, -108, -108.5, 'parpaing'], [-11, -1.5, -108.5, -109, 'mall'], [1.5, 11, -108.5, -109, 'mall'],
    // le toit : façades plus hautes au nord et à l'ouest (escalier avant) ; au sud et à l'est, l'acrotère (blockers)
    [-11, -10, -109, -118, 'mall'], [-11, -10, -121, -128, 'mall'],
    // la ligne de caisses
    [-37, -36, -29, -59, 'hyperMur'], [-37, -11, -29, -30, 'hyperMur'], [-37, -11, -58, -59, 'hyperMur']
  ],
  blockers: [
    [-11, 11, 8, 9], [-13, -11, -117, -122],
    [10, 11, 8, -30],                              // la clôture de l'allée, côté lac
    [10, 11, -109, -128], [-11, 11, -128, -129],   // les acrotères du toit (vue sur le parking et le lac)
    ...DECOR.blockers
  ],
  blocks: DECOR.blocks,
  // le comptoir arrête l'Ultra mais pas les flèches, le bretzel ni les étiquettes renvoyées
  glass: [[-33, -15, -50.2, -50.8]],
  doors: [
    { id: 'principale', rect: [-11, -10, 2, -2], open: false, style: 'rideau' },
    { id: 'violette', rect: [10, 11, -37, -39], open: false, style: 'porte', color: '#7a3cff' },
    { id: 'caisses', rect: [-11, -10, -39, -43], open: false, style: 'grille' },
    { id: 'quai', rect: [10, 11, -96, -98], open: false, style: 'rideau' },
    { id: 'escalier', rect: [-1.5, 1.5, -107.5, -108.5], open: false, style: 'porte', color: '#5a6478' },
    { id: 'avant', rect: [-11, -10, -118, -121], open: false, style: 'porte', color: '#5a6478' }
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
  ads: DECOR.ads,
  neons: [
    { x: -9.8, y: 5.75, z: -42, len: 22, axis: 'z', color: CYAN }, { x: 9.8, y: 5.75, z: -42, len: 22, axis: 'z', color: CYAN },
    { x: -9.8, y: 3.6, z: -70, len: 28, axis: 'z', color: VIO }, { x: 9.8, y: 3.6, z: -70, len: 28, axis: 'z', color: VIO },
    { x: 0, y: 3.9, z: -109.08, len: 3, axis: 'x', color: ORANGE }, { x: -24, y: 4.2, z: -57.8, len: 16, axis: 'x', color: PINK },
    { x: 18.8, y: 3.8, z: -48, len: 30, axis: 'z', color: VIO }
  ],
  lights: [
    { x: 0, z: -8, y: 7, color: 0x6a5acd, i: 8, d: 24 }, { x: 0, z: -22, y: 7, color: 0x6a5acd, i: 8, d: 24 },
    { x: 0, z: -36, y: 5, color: 0xd8f4ff, i: 9, d: 20 }, { x: 0, z: -48, y: 5, color: CYAN, i: 8, d: 18 },
    { x: 0, z: -62, y: 4, color: 0xc8d8ff, i: 9, d: 18 }, { x: 0, z: -78, y: 4, color: 0xc8d8ff, i: 9, d: 18 },
    { x: 0, z: -97, y: 4, color: 0xffc040, i: 12, d: 22 }, { x: 0, z: -118, y: 7, color: ORANGE, i: 10, d: 26 },
    { x: 15, z: -40, y: 4, color: 0x9a4dff, i: 7, d: 16 }, { x: 15, z: -56, y: 4, color: 0x9a4dff, i: 7, d: 16 },
    { x: -24, z: -36, y: 5, color: 0xffffff, i: 16, d: 26 }, { x: -24, z: -52, y: 5, color: VIO, i: 16, d: 22 },
    ...DECOR.lights
  ],
  props: DECOR.props,
  // F2 : dans l'ordre de la route A (ORDER, script.js)
  warps: [
    { id: 'arriere', x: -7, z: 0, face: PI }, { id: 'galerie', x: 0, z: -32, face: PI / 2 },
    { id: 'rayons', x: 0, z: -56, face: PI / 2 }, { id: 'reserve', x: 0, z: -88, face: PI / 2 },
    { id: 'toit', x: 0, z: -110, face: PI / 2 }, { id: 'retour', x: -8, z: -33.5, face: 0 },
    { id: 'caisses', x: -13, z: -41, face: PI }
  ]
};
