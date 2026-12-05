// Baggersee, le lac : la lumière du coucher de soleil, par étapes liées à la progression et pas au chrono (fiche) :
// doré (tram, parking), orange (plage libérée), rose (Lake Pass), violet (pompes), nuit (devant le centre). Une étape ne
// recule jamais. Sous l'eau : bleu, brouillard court (le temps de la plongée). Le ciel, le brouillard et le soleil (lumière
// directionnelle du décor) glissent d'une étape à l'autre en TUNING.lac.skyTime s. Réglages : TUNING.lac.sky.
import * as THREE from 'three';
import { TUNING } from '../../data/tuning.js';

const ORDER = ['dore', 'orange', 'rose', 'violet', 'nuit'];

export function sky(game) {
  const S = TUNING.lac.sky, R = game.renderer;
  const sun = R.scene.children.find(o => o.isDirectionalLight);
  const cur = { bg: new THREE.Color(S.dore[0]), near: S.dore[1], far: S.dore[2], sun: new THREE.Color(S.dore[3]) };
  let step = 'dore', under = false, from = null, k = 1;
  const apply = () => { R.setAtmosphere(cur.bg.getHex(), cur.near, cur.far); sun?.color.copy(cur.sun); };
  const go = (name, instant) => {
    const t = S[name];
    if (instant) { cur.bg.setHex(t[0]); cur.near = t[1]; cur.far = t[2]; cur.sun.setHex(t[3]); k = 1; return apply(); }
    from = { bg: cur.bg.clone(), near: cur.near, far: cur.far, sun: cur.sun.clone(), to: t }; k = 0;
  };
  game.add({
    removed: false,
    update(dt) {
      if (k >= 1 || !from) return;
      k = Math.min(1, k + dt / TUNING.lac.skyTime);
      const t = from.to;
      cur.bg.copy(from.bg).lerp(new THREE.Color(t[0]), k); cur.sun.copy(from.sun).lerp(new THREE.Color(t[3]), k);
      cur.near = from.near + (t[1] - from.near) * k; cur.far = from.far + (t[2] - from.far) * k;
      apply();
    }
  });
  return {
    get step() { return step; },
    set(name, instant = false) {
      if (ORDER.indexOf(name) <= ORDER.indexOf(step)) return;
      step = name; if (!under) go(name, instant);
    },
    under(on) { if (on === under) return; under = on; go(on ? 'under' : step, true); } // pendant le fondu de la plongée
  };
}
