// Chargement des modèles Blender (.glb embarqués dans le build) et instanciation.
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { TUNING } from '../data/tuning.js';

export class Assets {
  constructor() { this.protos = {}; this.loader = new GLTFLoader(); }

  // sources : { nom: Uint8Array }
  async load(sources) {
    await Promise.all(Object.entries(sources).map(([name, bytes]) => new Promise((ok, ko) => {
      const buf = bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength);
      this.loader.parse(buf, '', g => {
        g.scene.traverse(o => {
          if (!o.isMesh) return;
          const old = o.material;
          if (old.map) { old.map.magFilter = old.map.minFilter = THREE.NearestFilter; }
          // toon : on garde les normales exportées par Blender (arrondis lisses, aplats nets)
          o.material = new THREE.MeshLambertMaterial({ color: old.color, map: old.map || null, flatShading: !TUNING.toon.on });
        });
        this.protos[name] = g.scene; ok();
      }, ko);
    })));
  }

  // Clone indépendant + index des pivots nommés (hipN, shN, head...) dans userData.J
  instance(name) {
    const model = this.protos[name].clone(true);
    model.traverse(m => { if (m.isMesh) m.material = m.material.clone(); });
    const J = {};
    model.traverse(n => { const k = n.name.replace(/\d+$/, ''); if (!J[k]) J[k] = n; });
    const holder = new THREE.Group();
    holder.add(model);
    holder.userData = { J, model };
    return holder;
  }
}

// recolore une instance (matières clonées : les autres instances du modèle ne changent pas), vers `hex` de la part k (0..1).
// Ex. les arbres en plastique du Baggersee, « d'un vert trop vert », taillés dans le modèle d'arbre des abords de la Meinau.
export function recolor(obj, hex, k) {
  const c = new THREE.Color(hex);
  obj.traverse(m => { if (m.isMesh) { m.material = m.material.clone(); m.material.color?.lerp(c, k); } });
}
