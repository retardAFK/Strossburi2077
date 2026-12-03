// Décor du Port du Rhin (DONNÉES) : modèles .glb des scripts tools/blender/port_*.py, posés par World (props) à leur
// place exacte (x, z = origine dans le jeu, rotY 0), et ponts des péniches (blocs : le sol où l'on marche).
// Collisions : layout.js (walls, blockers, waters).
export const DECOR = {
  props: [],
  blocks: [
    { x: -6, z: -70, w: 6, d: 6, h: 0.5, y: -0.4, tex: 'plancher' }, { x: 0, z: -78, w: 6, d: 6, h: 0.5, y: -0.4, tex: 'plancher' },
    { x: 10, z: -12, w: 4, d: 14, h: 0.5, y: -0.4, tex: 'plancher' } // la péniche des mariniers
  ]
};
