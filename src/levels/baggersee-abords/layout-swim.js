// Baggersee, le lac (DONNÉES) : le plan d'eau nageable, la nage et la plongée (systems/Swim.js), et les deux fonds,
// « étages » à part loin à l'est (le moteur a un sol plat) : la vieille gravière (secret, écharpe 2, sort à l'orée de la
// forêt) et la vieille conduite (entrée B, vers le quai de livraison du centre).
// Le lac (x −10..40, z −50..14) = plusieurs rectangles d'eau qui se touchent, découpés autour des îlots en bois (le radeau
// « Lake Lounge », le ponton de la plage, le ponton des pompes) : berges seulement côté terre (systems/Water.js).
// Rectangles des zones et déclencheurs : [x min, x max, z max, z min] (Collision.inRect).
const PI = Math.PI;
export const WATER_Y = -0.6; // le lac a baissé : la trace blanche de l'ancien niveau reste sur les rives (texture 'berge')
const LAC = { levels: [WATER_Y], tex: 'lac', bank: 'berge', swim: true };
const lac = (id, rect) => ({ id, rect, ...LAC });

export const RAFT = [11, 19, -19, -25], PONTON_PLAGE = [34, 40, -36, -40], PONTON_POMPES = [-10, -4, 4, 0];

export const WATERS = [
  lac('lacNO', [-10, 11, -50, 0]), lac('lacPompes', [-4, 11, 0, 4]), lac('lacSO', [-10, 11, 4, 14]),
  lac('lacN', [11, 19, -50, -25]), lac('lacS', [11, 19, -19, 14]),
  lac('lacNE', [19, 40, -50, -40]), lac('lacPonton', [19, 34, -40, -36]), lac('lacE', [19, 40, -36, 14])
];

// les fonds (loin des rives : le brouillard du coucher de soleil les cache)
export const GRAVIERE = [400, 444, 4, -40], CONDUITE = [400, 406, 64, 30];

export const SWIM = {
  // bouées de repos (l'endurance s'y recharge)
  bouees: [{ x: 24, z: -33 }, { x: 5, z: -12 }, { x: 32, z: -9 }, { x: 4, z: 9 }],
  dives: [
    // la ligne de bouées « Zone Premium » : plongée courte, on ressort de l'autre côté (tuto de plongée)
    { id: 'ligne', x: 29.4, z: -30, to: { x: 26.6, z: -30, face: PI } },
    { id: 'ligneRetour', x: 26.6, z: -30, to: { x: 29.4, z: -30, face: 0 } },
    // au large de la plage : le fond de la vieille gravière
    { id: 'graviere', x: 34, z: -13, to: { x: 404, z: -35, face: 0 } },
    // la vieille conduite, sous la grille arrachée au gaffe-grappin (entrée B)
    { id: 'conduite', x: 1.5, z: 2, on: false, to: { x: 403, z: 33, face: -PI / 2 } }
  ],
  surfaces: [
    { id: 'graviereRetour', x: 404, z: -37.5, to: { x: 34, z: -13, face: PI } },
    { id: 'foret', x: 440, z: 0, to: { x: 4, z: 16.5, face: -PI / 2 } },   // ressort à l'orée de la forêt (raccourci)
    { id: 'quai', x: 403, z: 61.5, to: { x: 403, z: 61.5, face: -PI / 2 } } // le bassin du quai de livraison (fin, entrée B)
  ],
  under: [GRAVIERE, CONDUITE],
  air: [{ x: 414, z: -19, r: 1.6 }, { x: 432, z: -13, r: 1.6 }, { x: 403, z: 47, r: 1.5 }],
  // aspiration des pompes, devant les grilles du quai
  currents: [{ rect: [-10, -2, -2, -14], x: -10.5, z: -8 }]
};

// décor des fonds : sol, parois, rochers, le godet de drague rouillé de l'ancienne exploitation (écharpe 2 dedans)
const rock = (x, z, w, d, h) => ({ x, z, w, d, h, tex: 'terre', solid: true });
const rust = (x, z, w, d, h, y = 0) => ({ x, z, w, d, h, y, tex: 'rouille', solid: true });
export const FONDS = {
  floors: [{ rect: [400, 444, 4, -40], tex: 'gravier', sky: true }, { rect: [400, 406, 64, 30], tex: 'beton', sky: true }],
  walls: [
    [399, 445, -40, -41, 'terre'], [399, 445, 5, 4, 'terre'], [399, 400, 5, -41, 'terre'], [444, 445, 5, -41, 'terre'],
    [399, 407, 30, 29, 'beton'], [399, 407, 65, 64, 'beton'], [399, 400, 65, 29, 'beton'], [406, 407, 65, 29, 'beton']
  ],
  blocks: [
    rock(411, -29, 7, 3, 2.5), rock(421, -7, 3, 9, 3), rock(437, -28, 5, 5, 2), rock(410, -4, 4, 4, 1.6), rock(432, 0, 5, 2, 1.2),
    // le godet : fond, flancs et dos, ouvert côté ouest ; le bras de la drague qui remonte vers la surface
    { x: 426, z: -24, w: 4, d: 3.2, h: 0.4, tex: 'rouille' }, rust(426, -25.75, 4, 0.3, 2), rust(426, -22.25, 4, 0.3, 2),
    rust(428.15, -24, 0.3, 3.8, 2.4), { x: 429, z: -24, w: 0.5, d: 0.5, h: 6, tex: 'rouille' }
  ]
};
