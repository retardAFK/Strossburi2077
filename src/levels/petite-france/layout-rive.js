// Niveau 1, la rive ouest : exploration facultative (refonte du 02/12/2026, docs/designs/refonte-exploration.md).
// Depuis le quai A de l'écluse : rue du Bain-aux-Plantes → place Benjamin-Zix (terrasse sous licence, cour de la
// winstub qui rouvre quand la winstubière est libérée) → bord de l'Ill vers le sud (borne sur pile, seul le bretzel
// l'atteint → cave) → passerelle vers le barrage (grille, ouverte au levier côté barrage : raccourci en boucle).
// DONNÉES uniquement, fusionnées dans layout.js. Rectangles : [x0, x1, zHaut, zBas]. Maisons pf_* : façade vers +x à
// rotY 0, 5 m de profondeur derrière l'origine (rotY PI : façade vers -x ; PI/2 : vers -z ; -PI/2 : vers +z).
const PI = Math.PI;
const CYAN = 0x38f2ff, PINK = 0xff2e88, GOLD = 0xffc040;

export const RIVE = {
  zones: [
    { id: 'bainPlantes', rect: [-22, -8, -52.6, -57.6], cam: [-24, -6, -47, -60] },
    { id: 'cour', rect: [-41, -36, -52.3, -57.4], cam: [-42, -28, -50, -60] },
    { id: 'zix', rect: [-36, -22, -47, -68], cam: [-37, -20, -46, -70] },
    { id: 'cave', rect: [-35, -29, -119, -125], cam: [-36, -22, -116, -128] },
    { id: 'quaiOuest', rect: [-29, -22, -68, -155.1], cam: [-30, -6, -66, -157] },
    { id: 'passerelle', rect: [-22, 0, -150.4, -155.1], cam: [-30, 4, -146, -159] }
  ],
  floors: [
    // les sols passent sous les façades (pas de vide entre le pavé et les maisons)
    { rect: [-22, -8, -50.5, -59.7], tex: 'paves', sky: true },       // rue du Bain-aux-Plantes
    { rect: [-38, -20, -44.5, -70.5], tex: 'paves', sky: true },      // place Benjamin-Zix
    { rect: [-41, -36, -52.3, -57.4], tex: 'paves', sky: true },      // cour de la winstub
    { rect: [-31, -20, -70.5, -104], tex: 'paves', sky: true }, { rect: [-31, -22, -104, -155.1], tex: 'paves', sky: true }, // bord de l'Ill
    { rect: [-35, -29, -119, -125], tex: 'beton' },                   // cave de tanneur
    { rect: [-22, 0, -150.4, -155.1], tex: 'paves', sky: true }       // passerelle du barrage
  ],
  walls: [
    [-22, -21, -62.6, -68, 'gres'],                                    // angle place / rue
    [-42, -41, -52.3, -57.4, 'gres'],                                  // fond de la cour
    [-36.6, -36, -52.3, -53, 'gres'], [-36.6, -36, -56.7, -57.4, 'gres'], // portail de la cour
    [-36, -35, -118.5, -125.5, 'gres'], [-35, -29, -118.5, -119, 'gres'], [-35, -29, -125, -125.5, 'gres'], // cave
    [-29.6, -29, -119, -120.5, 'gres'], [-29.6, -29, -123.5, -125, 'gres'],
    [-30, -21, -155.1, -156, 'gres']                                   // bout du quai
  ],
  blockers: [
    [-21, -9, -47.6, -52.6], [-22, -20.4, -47, -52.6],                 // rue : rangée nord
    [-37, -20, -41, -47],                                              // place : façades nord
    [-21, -9, -57.6, -62.6], [-22, -20.4, -57.6, -62.6],               // rue : rangée sud
    [-41, -36, -46.3, -52.3], [-41, -36, -57.4, -68.7],                // place : façades ouest
    [-37, -29, -68, -74],                                              // place : façade sud
    [-35, -29, -73, -118.5], [-35, -29, -125.5, -155],                 // quai : façades ouest
    [-22, -16, -68, -104]                                              // quai : façades est (avant la rivière)
  ],
  // rambardes basses (tag 'rambarde') : l'Ultra ne passe pas, le bretzel, les flèches et le grappin passent au-dessus
  glass: [[-22.2, -21.6, -104, -150.4, 'rambarde'], [-22, 0, -149.8, -150.4, 'rambarde'], [-22, 0, -155.1, -155.7, 'rambarde']],
  // pile dans l'Ill qui porte la borne de la cave (8 m de la rambarde : hors de portée de l'écharpe)
  blocks: [{ x: -14, z: -116, w: 1.8, d: 1.8, h: 1.25, y: -1.25 }],
  switches: [{ group: 'cave', x: -14, z: -116, rotY: PI }],
  objects: [
    { type: 'lever', id: 'passerelle', model: 'pf_levier', x: 1.6, z: -157.2, rotY: 0, prompt: 'lever' },
    { type: 'echarpe', id: 'pf-place', x: -34.4, z: -66.4, label: 'ÉCHARPE (PRINCIPALE)' },
    { type: 'echarpe', id: 'pf-cour', x: -39, z: -54.8, label: 'ÉCHARPE (WINSTUB)' },
    { type: 'echarpe', id: 'pf-cave', x: -32, z: -122, label: 'ÉCHARPE (SECRÈTE)' }
  ],
  doors: [
    { id: 'cour', rect: [-36.6, -36, -53, -56.7], open: false, style: 'porte', color: '#a8322d' },
    { id: 'cave', rect: [-29.6, -29, -120.5, -123.5], open: false, style: 'porte', color: '#6b4a2e' },
    { id: 'passerelle', rect: [-1, 0, -150.4, -155.1], open: false, style: 'grille' }
  ],
  tables: [{ x: -31, z: -55, color: CYAN }, { x: -26.5, z: -60 }, { x: -31, z: -62.5, color: CYAN }],
  props: [
    // rue du Bain-aux-Plantes
    { model: 'pf_maison_a', x: -12, z: -51.6, rotY: PI / 2 }, { model: 'pf_maison_b_licence', x: -17.7, z: -51.6, rotY: PI / 2 },
    { model: 'pf_maison_c', x: -12, z: -58.6, rotY: -PI / 2 }, { model: 'pf_maison_b', x: -17.7, z: -58.6, rotY: -PI / 2 },
    // place Benjamin-Zix : maisons au nord, à l'ouest (la cour entre les deux premières) et au sud
    { model: 'pf_maison_a', x: -33.5, z: -46, rotY: PI / 2 }, { model: 'pf_maison_b_licence', x: -27.8, z: -46, rotY: PI / 2 },
    { model: 'pf_maison_c', x: -23, z: -46, rotY: PI / 2 },
    { model: 'pf_maison_a', x: -37, z: -49.3 }, { model: 'pf_maison_b', x: -37, z: -60.1 }, { model: 'pf_maison_c', x: -37, z: -65.8 },
    { model: 'pf_maison_c', x: -32.5, z: -69, rotY: -PI / 2 },
    { model: 'pf_lampadaire', x: -23, z: -50, rotY: PI, solid: 0.2 }, { model: 'pf_lampadaire', x: -35.2, z: -61, rotY: 0, solid: 0.2 },
    // terrasse sous licence : un compteur par table (la chaise se paie à la minute)
    { model: 'pf_compteur', x: -29.6, z: -55, solid: 0.25 }, { model: 'pf_compteur', x: -25.1, z: -60, solid: 0.25 },
    { model: 'pf_compteur', x: -29.6, z: -62.5, solid: 0.25 },
    // bord de l'Ill : maisons ouest (la cave entre deux), maisons est jusqu'à la rivière, quai
    { model: 'pf_maison_a', x: -30, z: -77 }, { model: 'pf_maison_b', x: -30, z: -82.7 }, { model: 'pf_maison_c', x: -30, z: -88.4 },
    { model: 'pf_maison_a', x: -30, z: -94.4 }, { model: 'pf_maison_b_licence', x: -30, z: -100.1 },
    { model: 'pf_maison_c', x: -30, z: -110 }, { model: 'pf_maison_a', x: -30, z: -116 },
    { model: 'pf_maison_b', x: -30, z: -128 }, { model: 'pf_maison_c', x: -30, z: -133.9 }, { model: 'pf_maison_a', x: -30, z: -139.9 },
    { model: 'pf_maison_b', x: -30, z: -145.6 },
    { model: 'pf_maison_a', x: -21, z: -71, rotY: PI }, { model: 'pf_maison_b', x: -21, z: -76.7, rotY: PI },
    { model: 'pf_maison_c', x: -21, z: -82.4, rotY: PI }, { model: 'pf_maison_a', x: -21, z: -88.4, rotY: PI },
    { model: 'pf_maison_b_licence', x: -21, z: -94.1, rotY: PI }, { model: 'pf_maison_c', x: -21, z: -99.8, rotY: PI },
    { model: 'pf_lampadaire', x: -22.8, z: -112, rotY: PI, solid: 0.2 }, { model: 'pf_lampadaire', x: -22.8, z: -134, rotY: PI, solid: 0.2 },
    { model: 'pf_compteur', x: -22.7, z: -122.5, solid: 0.25 },
    { model: 'pf_tour_peage', x: -12, z: -140 }
  ],
  ads: [
    { x: -29, z: -47.6, w: 4, y: 4.2, idx: 15 },
    { x: -35.9, z: -54.85, rotY: PI / 2, w: 3, y: 4.3, idx: 16 },
    { x: -22.9, z: -122.5, rotY: -PI / 2, w: 1.6, y: 2.6, idx: 17 }
  ],
  neons: [
    { x: -21.9, y: 0.9, z: -127.2, len: 46.4, axis: 'z', color: CYAN },
    { x: -11, y: 0.9, z: -150.1, len: 22, axis: 'x', color: PINK }, { x: -11, y: 0.9, z: -155.4, len: 22, axis: 'x', color: PINK }
  ],
  lights: [
    { x: -15, z: -55, color: GOLD, i: 10 }, { x: -29, z: -52, color: PINK, i: 14, d: 18 }, { x: -29, z: -63, color: CYAN, i: 14, d: 18 },
    { x: -38.5, z: -55, color: GOLD, i: 8 }, { x: -25.5, z: -85, color: GOLD, i: 10 }, { x: -25.5, z: -100, color: PINK, i: 10 },
    { x: -24, z: -116, color: CYAN, i: 12, d: 16 }, { x: -14, z: -116, y: 3, color: GOLD, i: 10 }, { x: -32, z: -122, y: 3, color: GOLD, i: 8 },
    { x: -24, z: -138, color: PINK, i: 12, d: 16 }, { x: -11, z: -152.7, color: CYAN, i: 12, d: 16 }
  ]
};
