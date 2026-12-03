// Décor du Port du Rhin (DONNÉES) : modèles .glb des scripts tools/blender/port_*.py, posés par World (props).
// Les pièces d'ensemble (moulin, entrepôts du quai est et silos, quai ouest, portique du dédale, chantier, Rhin et Kehl,
// passerelle des Deux Rives) sont modélisées à leur place : x 0, z 0, rotY 0. Les objets sont posés un par un.
// Bittes d'amarrage : leur pneu pend côté eau (-x du modèle) ; conteneurs : 4 x 2,4, long côté en x (rotY 0).
const PI = Math.PI;
const set = model => ({ model, x: 0, z: 0 });
const COLORS = ['b', 'r', 'v', 'j'];
// pile de h conteneurs (2,6 m par étage), couleurs alternées à partir de k
const pile = (x, z, h, k, rotY = 0, box) => Array.from({ length: h }, (_, i) =>
  ({ model: 'prh_conteneur_' + COLORS[(k + i * 3) % 4], x, y: i * 2.6, z, rotY, ...(i === 0 && box ? { box } : {}) }));
const bitte = (x, z, rotY) => ({ model: 'prh_bitte', x, z, rotY, solid: 0.3 });
const lamp = (x, z, rotY) => ({ model: 'ma_lampadaire', x, z, rotY, solid: 0.25 });

export const DECOR = {
  props: [
    ...['prh_moulin', 'prh_entrepots', 'prh_quai_ouest', 'prh_portique', 'prh_chantier', 'prh_rhin', 'prh_deux_rives'].map(set),
    // péniches : celle des mariniers au milieu du bassin (timonerie au nord), deux sur le canal ; grues sur le quai ouest
    { model: 'prh_peniche_m', x: 10, z: -12, rotY: PI / 2 },
    { model: 'prh_peniche', x: -6, z: -70, rotY: PI }, { model: 'prh_peniche', x: 0, z: -78 },
    { model: 'prh_grue_a', x: -16, z: -70.5 }, { model: 'prh_grue_b', x: -16, z: -78.5 },
    // passerelle levante (tabliers 'deckS' / 'deckN' baissés par bassin.js)
    { id: 'passerelle', model: 'prh_passerelle', x: 10.5, z: -74 },
    // pieux sous les anneaux des quais
    { model: 'prh_pieu', x: 3.4, z: -14 }, { model: 'prh_pieu', x: 15.6, z: -14 }, { model: 'prh_pieu', x: 0, z: -86.6 },
    // bittes le long de l'eau : quai de départ, quai est, bout du bassin, canal (côté barrière, quai d'en face)
    ...[5, -9, -21].map(z => bitte(3.55, z, PI)), ...[4, -6, -22, -30, -38, -46].map(z => bitte(15.45, z, 0)),
    ...[7, 12].map(x => bitte(x, -54.45, PI / 2)), ...[-10, -1.5, 5].map(x => bitte(x, -63.55, -PI / 2)),
    ...[-9, -4.5, 4.5].map(x => bitte(x, -84.45, PI / 2)),
    lamp(-5.6, 0, 0), lamp(-5.6, -18, 0), lamp(25.4, -4, PI), lamp(25.4, -24, PI), lamp(25.4, -44, PI),
    // dédale : piles du milieu (dans les blockers du layout), bordure est, conteneurs contre l'entrepôt du quai est
    ...[[-68.2, 2], [-70.6, 3], [-73.0, 2], [-75.4, 3]].flatMap(([z, h], k) => pile(19, z, h, k)),
    ...[[-80.4, 3], [-82.8, 2], [-84.8, 2]].flatMap(([z, h], k) => pile(19, z, h, k + 1)),
    ...pile(22.2, -84, 2, 2, PI / 2), ...pile(24.6, -84, 3, 3, PI / 2),
    ...[3, 2, 3, 3, 2, 3, 2].flatMap((h, k) => pile(27.4, -66.5 - k * 4, h, k, PI / 2)),
    ...pile(24.6, 5, 2, 1, PI / 2, [23.4, 25.8, 3, 7])
  ],
  blocks: [
    // ponts des péniches du canal (on y atterrit au grappin) et de la péniche des mariniers
    { x: -6, z: -70, w: 6, d: 6, h: 0.5, y: -0.4, tex: 'plancher' }, { x: 0, z: -78, w: 6, d: 6, h: 0.5, y: -0.4, tex: 'plancher' },
    { x: 10, z: -12, w: 4, d: 14, h: 0.5, y: -0.4, tex: 'plancher' }
  ]
};
