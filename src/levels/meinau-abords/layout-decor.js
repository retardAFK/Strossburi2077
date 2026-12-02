// Décor des abords de la Meinau (DONNÉES) : modèles .glb des scripts tools/blender/abords_*.py, posés par World (props).
// Les pièces d'ensemble (stade, tram, avenue, talus, maisons, jardins, chantier, centre) sont modélisées à leur place :
// x, z = leur origine dans le jeu, rotY 0. Leurs collisions sont dans layout.js (blockers, glass).
const PI = Math.PI;
const car = (x, z, v, rotY = 0) => ({ model: 'ma_voiture_' + v, x, z, rotY, box: [x - 1, x + 1, z - 2.2, z + 2.2] });
const tree = (x, z, model = 'ma_arbre') => ({ model, x, z, rotY: (x * 7 + z * 3) % 6, solid: 0.5 });
const bench = (x, z, rotY = 0) => ({ model: 'ma_banc', x, z, rotY, solid: 0.6 });
const lamp = (x, z, rotY = 0) => ({ model: 'ma_lampadaire', x, z, rotY, solid: 0.25 });
const bay = (x, z) => ({ x, z, w: 0.12, d: 4.6, h: 0.03, tex: 'ph_blanc' }); // ligne blanche du parking

export const DECOR = {
  props: [
    { model: 'ma_stade', x: -0.8, z: -32.2 }, { model: 'ma_tram', x: -55, z: -45 }, { model: 'ma_avenue', x: -56, z: 0 },
    { model: 'ma_talus', x: 0, z: -52.4 }, { model: 'ma_maisons', x: 0, z: 52.4 }, { model: 'ma_jardins', x: 2.2, z: 37.2 },
    { model: 'ma_chantier', x: 45, z: -25 }, { model: 'ma_centre', x: 45.6, z: 22 },
    { model: 'ma_passerelle', x: 26, z: -21.4 }, { model: 'ma_passerelle', x: 19.5, z: 40 },
    // parking ouest : trois rangées, une voiture tous les 3 m
    car(-45, -32, 'r', PI), car(-42, -32, 'w'), car(-36, -32, 'b', PI), car(-33, -32, 'j'),
    car(-45, -22, 'b'), car(-39, -22, 'w', PI), car(-36, -22, 'r'), car(-30, -22, 'b', PI),
    car(-45, -12, 'w', PI), car(-42, -12, 'j'), car(-33, -12, 'r', PI),
    // parc de l'Extenwoerthfeld
    ...[[-44, 17], [-38, 27], [-30, 17], [-24, 27], [-44, 34], [-34, 40], [-26, 46], [-40, 48], [-16, 17], [-14, 38],
      [12, 17], [-4, 17], [-20, 36], [-47, 44], [-11, 50]].map(([x, z]) => tree(x, z)),
    // berges du Rhin tortu : peupliers
    ...[[15, 14], [15, 30], [15, 46], [28.6, -32], [28.6, -44], [23.6, -46], [24.5, 48]].map(([x, z]) => tree(x, z, 'ma_peuplier')),
    bench(-38, 20.2), bench(-20, 20.2), bench(2, 20.2),
    lamp(-44, 20.4), lamp(-26, 20.4), lamp(-8, 20.4), lamp(-49, -30), lamp(-49, -16), lamp(-20, 10, PI), lamp(14, 10)
  ],
  blocks: [-32, -22, -12].flatMap(z => [0, 1, 2, 3, 4, 5, 6].map(k => bay(-46.5 + k * 3, z)))
};
