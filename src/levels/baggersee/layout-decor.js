// Décor du BlingCo Lake Mall, la nuit (DONNÉES) : modèles toon des scripts tools/blender/mall_{galerie,rayons,dehors}.py,
// chacun modélisé à sa place dans le repère du niveau (posé en (0, 0)) ; pièces montrées ou cachées par les scripts (le lac
// de la maquette et la trappe du socle : galerie.js ; le filet du nid de Stork : toit.js) ; dehors, le parking et le lac la
// nuit (voitures et lampadaires des abords, matières de TexturesMall.js), et vus du toit, 9 m plus bas. Ici : les collisions
// du mobilier (blockers : elles cachent aussi l'Ultra des guetteurs) et les panneaux (noms des boutiques et des rayons,
// réclames BlingCo : TEXTS.baggersee.ads, par index). Murs, sols, portes et entités : layout.js.
const PI = Math.PI;
const ROOF = -9; // le pied du centre, vu du toit
const car = (x, z, v, rotY = 0, y = 0) => ({ model: 'ma_voiture_' + v, x, z, y, rotY });
const lamp = (x, z, y = 0, rotY = 0) => ({ model: 'ma_lampadaire', x, z, y, rotY });
const sq = (x, z, h) => [x - h, x + h, z - h, z + h];                    // obstacle carré centré
const sky = (rect, tex, y = 0) => ({ rect, tex, y, sky: true });
const MODELS = ['bm_arriere', 'bm_galerie', 'bm_noir', 'bm_rayons', 'bm_reserve', 'bm_toit', 'bm_caisses'];

export const DECOR = {
  props: [
    ...MODELS.map(model => ({ model, x: 0, z: 0 })),
    { model: 'bm_maquette_eau', id: 'maquetteEau', x: 0, z: 0, hidden: true },
    { model: 'bm_trappe', id: 'trappe', x: 0, z: 0, hidden: true },
    { model: 'bm_filet', id: 'filet', x: 0, z: 0 },
    // le parking, au nord de l'allée (derrière les glissières)
    car(-6.5, 14, 'w'), car(-1.5, 13.5, 'r'), car(5.5, 14.2, 'b'), car(-3.5, 23, 'j', PI), car(9, 22.5, 'w', PI), car(-14, 15, 'b'),
    lamp(-9, 10.5), lamp(9, 10.5, 0, PI), lamp(0, 19), lamp(-16, 20), lamp(16, 20, 0, PI),
    // vus du toit : le parking au pied du centre, côté sud
    car(-6, -134, 'r', 0, ROOF), car(-1, -134.5, 'w', 0, ROOF), car(7, -135, 'j', 0, ROOF), car(-3, -143, 'b', PI, ROOF),
    car(4, -152, 'w', PI, ROOF), car(-12, -150, 'r', 0, ROOF),
    lamp(-9, -131, ROOF), lamp(5, -131, ROOF), lamp(-2, -146, ROOF), lamp(10, -146, ROOF), lamp(-14, -160, ROOF)
  ],
  floors: [
    sky([-40, 40, 40, 9], 'parkingNuit'), sky([10, 13, 9, -31], 'beton'), sky([13, 60, 9, -31], 'lacNuit', -0.6),
    sky([-40, 12, -129, -175], 'parkingNuit', ROOF), sky([12, 60, -100, -175], 'lacNuit', ROOF - 0.6)
  ],
  blocks: [
    { x: 13, z: -11, w: 0.2, d: 40, h: 0.6, y: -0.6, tex: 'beton' },                     // bord du quai, côté lac
    { x: 0, z: -128.85, w: 22.4, d: 1.5, h: 9, y: ROOF, tex: 'mall' },                    // façades sous le toit
    { x: 10.85, z: -117.5, w: 1.5, d: 23, h: 9.6, y: ROOF - 0.6, tex: 'mall' },
    { x: 52, z: -8, w: 10, d: 30, h: 18, y: -0.6, tex: 'immeuble' },                      // la Canardière, de l'autre côté du lac
    { x: 48, z: -150, w: 10, d: 26, h: 18, y: ROOF - 0.6, tex: 'immeuble' }
  ],
  blockers: [
    // l'arrière : bennes à cartons, balles de cartons, palettes, poteaux de l'auvent, borne Lake Pass
    [-6.5, -3.5, -7, -9], [3.5, 5.5, -12.5, -15.5], [-5, -2, -20, -22], [5.5, 7.5, -21, -23], [-9.2, -8, -27.1, -27.9],
    sq(-8.05, 3.5, 0.15), sq(-8.05, -3.5, 0.15), [-9.75, -9.25, -4.15, -4.65],
    // la galerie : devantures, distributeurs, maquette, bancs, palmiers
    [-10, -9.35, -30.6, -38.6], [-10, -9.35, -43.6, -53.6], [9.35, 10, -30.6, -36.6], [9.35, 10, -39.6, -53.6],
    [-7.1, -4.3, -31, -31.8], [4.3, 7.1, -31, -31.8], [-3, 3, -41, -45], [-7.7, -5.3, -47.6, -48.4], [5.3, 7.7, -35.6, -36.4],
    sq(-4.5, -34.5, 0.45), sq(4.5, -34.5, 0.45), sq(-4.5, -50.5, 0.45), sq(4.5, -50.5, 0.45),
    // le marché noir : étals (on se cache derrière), cartons au dos des boutiques
    ...[[13, -36], [17, -42], [13, -49], [17, -56]].map(([x, z]) => [x - 1, x + 1, z - 0.6, z + 0.6]),
    [11, 11.8, -40.5, -43], [11, 11.8, -52, -54.5],
    // les rayons : gondoles, palettes « Tradition Certifiée », vitrines réfrigérées, étagères, portiques antivol
    [-5.6, -4.4, -61, -75], [-0.6, 0.6, -61, -75], [4.4, 5.6, -61, -75],
    sq(2.5, -64, 0.6), sq(-7.5, -70, 0.6), sq(-2.5, -80.5, 0.6), sq(7.5, -57.5, 0.6),
    [-10, -9.3, -62, -84], [9.4, 10, -63.5, -72.5], [9.4, 10, -79, -83.5], sq(-1.85, -55.4, 0.15), sq(1.85, -55.4, 0.15),
    // la réserve : racks, transpalette, planque de SCN
    [-10, -8.9, -88, -99], [8.9, 10, -88, -94.6], [8.9, 10, -99.4, -107], [5.5, 7.5, -88, -89.2], [-9.7, -8.5, -100.9, -103.1],
    // le toit : centrales de ventilation, gaine, gaine technique (arrivée C), lanterneaux, armoire du circuit
    [6.8, 9.6, -114.5, -118.5], [-9.4, -6.4, -110, -113.2], [9.2, 9.9, -109.5, -114.5], [7.2, 8.8, -109, -109.9],
    [-5, -3, -114.5, -116.5], [2, 4, -112.5, -114.5], [8.85, 9.85, -126.25, -126.95],
    // la ligne de caisses : palettes contre le scanner du Gérant, caisses fermées, chariots, coffre-fort, cartes cadeaux
    sq(-29, -40, 0.7), sq(-19, -40, 0.7), sq(-24, -44.5, 0.7), ...[-38, -42, -46].map(z => [-36, -34.4, z - 0.35, z + 0.35]),
    [-30.6, -26.4, -30, -31.2], [-35.1, -33.9, -56.1, -57.1], [-33, -15, -57.4, -58]
  ],
  ads: [
    // dehors : l'enseigne de l'entrée principale, réclame de la façade, livraisons
    { x: -9.7, z: 0, rotY: PI / 2, w: 4.2, y: 4.9, idx: 0 }, { x: -9.9, z: -22, rotY: PI / 2, w: 3, y: 4.5, idx: 3 },
    { x: 0, z: -29.9, w: 3.4, y: 4.7, idx: 15 },
    // la galerie : les boutiques (au-dessus des bandeaux), le projet, l'entrée de l'hypermarché
    { x: -9.94, z: -34.6, rotY: PI / 2, w: 3, y: 4.3, idx: 2 }, { x: -9.94, z: -48.6, rotY: PI / 2, w: 3.4, y: 4.4, idx: 8 },
    { x: 9.94, z: -33.6, rotY: -PI / 2, w: 3, y: 4.3, idx: 9 }, { x: 9.94, z: -46.6, rotY: -PI / 2, w: 4, y: 4.6, idx: 10 },
    { x: -5.7, z: -31.06, rotY: PI, w: 3.6, y: 3.9, idx: 6 }, { x: 5.7, z: -31.06, rotY: PI, w: 3.6, y: 3.9, idx: 1 },
    { x: -5.75, z: -53.94, w: 4, y: 4.2, idx: 11 }, { x: 6, z: -53.9, w: 4, y: 4.4, idx: 7 },
    // les rayons : panneaux suspendus au-dessus des gondoles, réclame du fond
    { x: -5, z: -60.56, w: 2.4, y: 5.1, idx: 12 }, { x: 0, z: -60.56, w: 2.4, y: 5.1, idx: 13 }, { x: 5, z: -60.56, w: 2.4, y: 5.1, idx: 14 },
    { x: 0, z: -85.4, w: 4, y: 3.2, idx: 1 },
    // la réserve, le marché noir, la ligne de caisses
    { x: 9.9, z: -90, rotY: -PI / 2, w: 3, y: 4.4, idx: 16 },
    { x: 18.9, z: -38, rotY: -PI / 2, w: 3, y: 2.8, idx: 4 }, { x: 18.9, z: -50, rotY: -PI / 2, w: 3, y: 2.8, idx: 5 },
    { x: -35.9, z: -42, rotY: PI / 2, w: 3.4, y: 3.4, idx: 3 }, { x: -24, z: -57.9, w: 5, y: 4, idx: 0 }
  ],
  lights: [
    { x: 0, z: 14, y: 6, color: 0xffd8a0, i: 7, d: 18 },                                  // lampadaires du parking
    { x: 0, z: -142, y: -4, color: 0xffd8a0, i: 10, d: 28 }                              // le parking vu du toit
  ]
};
