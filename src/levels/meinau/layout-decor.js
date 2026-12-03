// Décor de l'intérieur de la Meinau (DONNÉES) : modèles .glb des scripts tools/blender/interieur_{bol,salles}.py, posés par
// World (props). Chaque pièce est modélisée à sa place dans le repère du niveau : origine (0, 0), rotY 0.
// Leurs collisions sont dans layout.js (blockers) ; murs et sols restent ceux du layout (matières de Textures.js).
export const DECOR = {
  props: ['mi_bol', 'mi_coursive', 'mi_local', 'mi_loges', 'mi_vestiaires', 'mi_soussols'].map(model => ({ model, x: 0, z: 0 }))
};
