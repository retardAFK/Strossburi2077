// Niveau 4 : le Port du Rhin, 2026 (fiche docs/designs/niveau-port-rhin.md ; refonte « exploration », plan
// docs/designs/refonte-exploration.md). DONNÉES UNIQUEMENT. Repère : x à droite, z négatif = vers le fond (le nord).
// 1 quai de départ + palissade (z 8 → -26) · 2 vieux moulin (→ -54) · 3 le bassin : carrefour à la sortie du moulin
// · 4 quai est le long du bassin (péniche des mariniers au milieu, pile VENDU) · 5 conteneurs et péniches (grues) puis
// quai d'en face · 6 dédale de conteneurs (2e route vers le quai d'en face) · 7 quai du chantier (boss).
// Passerelle levante au-dessus du canal : levier côté quai d'en face (boucle vers le bassin). Décor : layout-decor.js.
import { DECOR } from './layout-decor.js';

const PI = Math.PI;
const BLUE = 0x1f5fd0, GOLD = 0xffc040, CYAN = 0x38f2ff;
const W = -0.8; // niveau de l'eau
const eau = (id, rect, more = {}) => ({ id, rect, levels: [W], tex: 'riviere', bank: 'quai', ...more });

export default {
  id: 'port-rhin',
  bg: 0x9fc8ec, fog: [45, 140], // ciel de jour
  playerStart: { x: 0, z: 5, face: PI / 2 },
  opening: {
    shots: [
      { from: [6, 5, 6], to: [4, 6, -2], look: [74, 8, 44], lookTo: [12, 1, -16], dur: 6 }, // passerelle des Deux Rives → bassin
      { from: [0, 3, 4], to: [-1, 2.6, -12], look: [0, 2, -26], lookTo: [0, 2, -26], dur: 6 },
      { from: [24, 16, -50], to: [16, 13, -66], look: [0, 0, -78], lookTo: [0, 0, -110], dur: 6 }
    ],
    captionAt: [0.4, 6, 12]
  },
  zones: [
    { id: 'quai', rect: [-6, 4, 8, -26] },
    { id: 'moulin', rect: [-6, 4, -26, -54] },
    { id: 'quaiEst', rect: [4, 30, 8, -54] },
    { id: 'conteneurs', rect: [-12, 8.5, -60.5, -64], cam: [-12, 12, -54.5, -94] }, // derrière la barrière : quai des péniches
    { id: 'bassin', rect: [-12, 26, -54, -64] },
    { id: 'dedale', rect: [12, 27, -64, -94], cam: [12, 27, -54.5, -94] },
    { id: 'conteneurs', rect: [-12, 12, -64, -94], cam: [-12, 12, -54.5, -94] },
    { id: 'chantier', rect: [-14, 14, -94, -122], boss: true }
  ],
  floors: [
    { rect: [-6, 4, 8, -26], tex: 'quai', sky: true },
    { rect: [-6, 4, -26, -36], tex: 'plancher' }, { rect: [-6, 4, -39, -50], tex: 'plancher' }, { rect: [-2, 0, -50, -54], tex: 'plancher' },
    { rect: [15, 26, 8, -54], tex: 'quai', sky: true }, { rect: [26, 29, -30, -34], tex: 'quai', sky: true },
    { rect: [-12, 26, -54, -64], tex: 'quai', sky: true }, { rect: [13, 26, -64, -94], tex: 'quai', sky: true },
    { rect: [-12, 13, -84, -94], tex: 'quai', sky: true }, { rect: [-14, 14, -94, -122], tex: 'quai', sky: true }
  ],
  walls: [
    [-7, -6, 8, -26, 'brique'], [-7, -6, -26, -50, 'pierre'], [4, 5, -26, -50, 'pierre'],
    [-7, -2, -50, -51, 'pierre'], [0, 5, -50, -51, 'pierre'], [-3, -2, -51, -54, 'pierre'], [0, 5, -51, -54, 'pierre'],
    [-13, -2, -53, -54, 'brique'], [-13, -12, -54, -94, 'brique'],
    [12, 13, -64, -86, 'quai'], [12, 13, -93, -94, 'quai'],
    [-13, -3, -94, -95, 'quai'], [3, 27, -94, -95, 'quai'], [-15, -14, -95, -122, 'quai'], [14, 15, -95, -122, 'quai']
  ],
  // bords du niveau (le décor fait le mur) : sud, entrepôts du quai est (recoin de la pile VENDU), dédale de conteneurs
  blockers: [
    [-8, 27, 8, 9], [26, 27, 8, -29.6], [26, 29, -29.6, -30], [29, 30, -29.6, -34.4], [26, 29, -34, -34.4], [26, 27, -34.4, -94],
    [-15, 15, -122, -123], [0, 5.4, -54, -54.5], // tour de l'horloge du moulin (elle déborde sur le bassin)
    [8.5, 9, -61.2, -64], // clôture : l'arrivée de la passerelle ne mène pas aux péniches
    [17, 21, -67, -76.8], [17, 21, -79.2, -86], [21, 26, -82, -86] // piles de conteneurs du dédale
  ],
  // bassin (la péniche des mariniers au milieu), bief du moulin, canal des péniches : de l'eau (le crochet passe
  // au-dessus, pas l'Ultra) ; sous la passerelle levante, l'eau ne bloque pas (ses barrières, si)
  waters: [
    eau('bassin', [4, 15, 8, -5]), eau('b2', [4, 8, -5, -19]), eau('b3', [12, 15, -5, -19]), eau('b4', [4, 15, -19, -26]),
    eau('b5', [5, 15, -26, -54]), eau('bief', [-6, 4, -36, -39]),
    eau('c1', [-12, 9, -64, -67]), eau('c2', [-12, -9, -67, -73]), eau('c3', [-3, 9, -67, -73]), eau('c4', [-12, 9, -73, -75]),
    eau('c5', [-12, -3, -75, -81]), eau('c6', [3, 9, -75, -81]), eau('c7', [-12, 9, -81, -84]), eau('pont', [9, 12, -64, -84], { walk: true })
  ],
  // barrière de préfabriqués empilés sur le bassin (le conteneur bouche le passage), péniches (pont à fleur de quai)
  blocks: [
    { x: -10, z: -60, w: 4, d: 2.4, h: 2.6, tex: 'beton', solid: true }, { x: 2.25, z: -60, w: 12.5, d: 2.4, h: 2.6, tex: 'beton', solid: true },
    ...DECOR.blocks
  ],
  doors: [
    { id: 'palissade', rect: [-6, 4, -25.5, -26.5], open: false, style: 'palissade' },
    // passerelle levante : barrières aux deux bouts tant qu'elle est levée
    { id: 'passerelleS', rect: [9, 12, -63.5, -64], open: false, style: 'grille', h: 1.2 },
    { id: 'passerelleN', rect: [9, 12, -84, -84.5], open: false, style: 'grille', h: 1.2 }
  ],
  gates: [{ id: 'chantier', model: 'pf_herse_laser', x: 0, z: -94.5, rotY: PI / 2, rect: [-3, 3, -94.2, -94.8] }],
  props: [
    { model: 'prefab_loft', x: -10, y: 2.6, z: -60, scale: 2.4, rotY: 0.3 }, { model: 'prefab_boite', x: 6, y: 2.6, z: -60, scale: 2.4 },
    { model: 'prefab_bureau', x: 9, y: 0, z: -90, scale: 2.4, solid: 1.4 }, { model: 'prefab_boite', x: -9, y: 0, z: -88, scale: 2.4, solid: 1.4 },
    ...DECOR.props
  ],
  objects: [
    { type: 'figurant', id: 'mouette', label: 'MOUETTE', x: 3, z: -4 }, { type: 'pancarte', x: 3.2, z: -5 },
    // dockers et mariniers retranchés dans le moulin (placeholders : pas encore de design)
    { type: 'figurant', id: 'dockers', label: 'DOCKER', x: -3.5, z: -31, rotY: PI / 2, talk: true },
    { type: 'figurant', id: 'dockers2', label: 'MARINIÈRE', x: 2, z: -31.5, rotY: PI / 2 },
    // tuto du grappin : anneau de l'autre côté du bief, caisse qui bouche la sortie
    { type: 'anneau', id: 'bief', x: -1, z: -41.5, y: 2.4, land: { x: -1, z: -40.6 } },
    { type: 'tractable', id: 'caisse', model: 'prh_caisse', label: 'CAISSE DE MARINIER', x: -1, z: -52, w: 2, d: 2, h: 1.8, axis: 'z', min: -52, max: -48, color: 0x8a6a4a },
    // la péniche des mariniers, amarrée au milieu du bassin : on n'y monte qu'au grappin (mât), on en repart par les bollards
    { type: 'anneau', id: 'peniche', x: 10, z: -9, y: 3.2, land: { x: 10, z: -10.4 } },
    { type: 'anneau', id: 'quaiOuest', x: 3.4, z: -14, y: 1.6, land: { x: 2.3, z: -14 } },
    { type: 'anneau', id: 'quaiEst', x: 15.6, z: -14, y: 1.6, land: { x: 16.7, z: -14 } },
    { type: 'figurant', id: 'marinier', label: 'MARINIER', x: 10.6, z: -16.2, rotY: PI / 2, talk: true },
    { type: 'echarpe', id: 'prh-peniche', x: 9.2, z: -6.2, label: 'ÉCHARPE (OBJET)' },
    // quai est : pile de pancartes VENDU devant un recoin des entrepôts (à tirer au grappin)
    { type: 'tractable', id: 'pileVendu', model: 'prh_pile_vendu', label: 'PILE VENDU', x: 27.5, z: -32, w: 3, d: 3.2, h: 2.4, axis: 'x', min: 23.5, max: 27.5, color: 0xd8d0c0 },
    { type: 'echarpe', id: 'prh-recoin', x: 28, z: -32, label: 'ÉCHARPE (SECRÈTE)' },
    // conteneur qui bouche la barrière, anneaux des grues au-dessus des péniches, bollard du quai d'en face
    { type: 'tractable', id: 'conteneur', model: 'prh_conteneur_b', label: 'CONTENEUR', x: -6, z: -60, w: 4, d: 2.4, h: 2.6, axis: 'z', min: -60, max: -56, color: 0x2a6aa0 },
    { type: 'anneau', id: 'grue1', x: -6, z: -70.5, y: 3.4, post: false, land: { x: -6, z: -69 } },
    { type: 'anneau', id: 'grue2', x: 0, z: -78.5, y: 3.4, post: false, land: { x: 0, z: -77.5 } },
    { type: 'anneau', id: 'bollard', x: 0, z: -86.6, y: 1.8, land: { x: 0, z: -85.4 } },
    // dédale : un conteneur à tirer libère le couloir ouest ; une écharpe au fond du couloir est
    { type: 'tractable', id: 'conteneurDedale', model: 'prh_conteneur_r', label: 'CONTENEUR', x: 15, z: -78, w: 4, d: 2.4, h: 2.6, axis: 'x', min: 15, max: 19, color: 0xc0462e },
    { type: 'echarpe', id: 'prh-dedale', x: 23.5, z: -80.6, label: 'ÉCHARPE (PRINCIPALE)' },
    // levier de la passerelle, côté quai d'en face
    { type: 'lever', id: 'passerelle', model: 'pf_levier', x: 7.6, z: -86.6, rotY: PI, prompt: 'lever' }
  ],
  ads: [
    { x: -5.9, z: -8, rotY: PI / 2, w: 3.2, y: 3, idx: 0 }, { x: -1, z: -25.4, w: 4, y: 3.8, idx: 1 },
    { x: 3.9, z: -44, rotY: -PI / 2, w: 2.6, y: 3.4, idx: 2 }, { x: 25.8, z: -12, rotY: -PI / 2, w: 3.4, y: 3.4, idx: 3 },
    { x: 0, z: -121.5, w: 5, y: 4.5, idx: 0 }
  ],
  neons: [{ x: -5.8, y: 5.2, z: -38, len: 22, axis: 'z', color: GOLD }, { x: 0, y: 4.4, z: -94.6, len: 6, axis: 'x', color: CYAN }],
  lights: [
    { x: -1, z: -32, color: GOLD, i: 12 }, { x: -1, z: -45, color: GOLD, i: 12 }, { x: 0, z: -78, y: 8, color: BLUE, i: 10, d: 24 }
  ],
  warps: [
    { id: 'quai', x: 0, z: 5, face: PI / 2 }, { id: 'moulin', x: -1, z: -28, face: PI / 2 },
    { id: 'bassin', x: -1, z: -56, face: 0 }, { id: 'quaiEst', x: 20, z: -48, face: -PI / 2 },
    { id: 'peniches', x: -6, z: -63, face: PI / 2 }, { id: 'dedale', x: 23.5, z: -65, face: PI / 2 },
    { id: 'chantier', x: 0, z: -97, face: PI / 2 }
  ]
};
