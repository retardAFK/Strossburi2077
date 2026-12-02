// Décor statique regroupé : les morceaux de même matière, proches les uns des autres (même case de `cell` mètres),
// sont fusionnés en un seul mesh. Une maison toon fait ~40 morceaux : sans ça, la Petite France demande ~2 500 appels
// de dessin par image (lent sur téléphone, et sur les machines sans GPU de la CI). Le décor regroupé ne bouge plus,
// ne change plus de couleur et ne peut plus être caché : on n'y met que les modèles posés une fois pour toutes.
import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

// même matière = même type, couleur et texture (les matières sont clonées à chaque instance)
const matKey = m => [m.type, m.color?.getHexString(), m.map?.uuid || '', m.flatShading ? 1 : 0].join('|');
const geoKey = g => Object.keys(g.attributes).sort().map(k => {
  const a = g.attributes[k]; return `${k}:${a.itemSize}:${a.normalized ? 1 : 0}:${a.array.constructor.name}`;
}).join(',') + (g.index ? '|i' : '|n');

// roots : objets posés dans `scene` ; renvoie le nombre de morceaux fusionnés
export function batchStatic(scene, roots, cell = 16) {
  const groups = new Map(), c = new THREE.Vector3();
  for (const r of roots) {
    r.updateMatrixWorld(true);
    r.traverse(o => {
      if (!o.isMesh || o.isSkinnedMesh || o.morphTargetInfluences || Array.isArray(o.material)) return;
      if (o.material.transparent || !isShown(o) || Object.keys(o.geometry.morphAttributes).length) return;
      const g = o.geometry, flip = o.matrixWorld.determinant() < 0;
      if (flip && !g.index) return; // miroir sans index : on laisse tel quel
      if (!g.boundingSphere) g.computeBoundingSphere();
      c.copy(g.boundingSphere.center).applyMatrix4(o.matrixWorld);
      const key = `${matKey(o.material)}#${geoKey(g)}#${Math.floor(c.x / cell)},${Math.floor(c.z / cell)}`;
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(o);
    });
  }
  let n = 0;
  for (const list of groups.values()) {
    if (list.length < 2) continue;
    const merged = mergeGeometries(list.map(bake));
    if (!merged) continue; // attributs incompatibles : on laisse les morceaux tels quels
    const m = new THREE.Mesh(merged, list[0].material);
    m.matrixAutoUpdate = false; m.updateMatrix();
    scene.add(m);
    for (const o of list) o.removeFromParent();
    n += list.length;
  }
  return n;
}

// géométrie posée dans le monde ; un objet en miroir (échelle négative) retourne ses triangles
function bake(o) {
  const g = o.geometry.clone().applyMatrix4(o.matrixWorld);
  if (o.matrixWorld.determinant() < 0) {
    const ix = g.index.array;
    for (let i = 0; i < ix.length; i += 3) { const t = ix[i + 1]; ix[i + 1] = ix[i + 2]; ix[i + 2] = t; }
  }
  return g;
}

function isShown(o) {
  for (let a = o; a; a = a.parent) if (!a.visible) return false;
  return true;
}
