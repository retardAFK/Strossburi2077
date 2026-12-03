// Rendu Three.js en basse résolution, agrandi en pixels nets (look N64 / GameCube), style toon (core/Toon.js).
import * as THREE from 'three';
import { TUNING } from '../data/tuning.js';
import { installToon, ToonOutline } from './Toon.js';

// rendu logiciel du navigateur : SwiftShader (Chrome), llvmpipe (Linux), pilote de base de Windows...
function isSoftware(ctx) {
  let name = ctx.getParameter(ctx.RENDERER) || '';
  if (/^WebKit/i.test(name)) { const e = ctx.getExtension('WEBGL_debug_renderer_info'); if (e) name = ctx.getParameter(e.UNMASKED_RENDERER_WEBGL); }
  return /swiftshader|llvmpipe|softpipe|software|basic render/i.test(name);
}

export class Renderer {
  constructor(canvas, stage) {
    const R = TUNING.render, T = TUNING.toon;
    if (T.on) installToon(T); // avant la compilation du premier matériau
    this.gl = new THREE.WebGLRenderer({ canvas, antialias: false });
    // pas de carte graphique (rendu logiciel) : petite image, sinon quelques images/s
    this.software = isSoftware(this.gl.getContext());
    const S = this.software ? R.low : R;
    this.w = S.width; this.h = S.height;
    this.gl.setPixelRatio(1);
    this.gl.setSize(this.w, this.h, false);
    if (T.on && T.smoothUpscale) canvas.style.imageRendering = 'auto'; // toon : agrandissement lissé (GameCube sur écran HD)
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(R.fov, this.w / this.h, 0.1, 150);
    this.outline = T.on && T.outline.on ? new ToonOutline(this.gl, this.w, this.h, T.outline) : null;
    this.stage = stage;
    // zone réellement visible (visualViewport : barres de Safari) moins les encoches / coins arrondis
    // (env(safe-area-inset-*), lus via un élément témoin) ; le cadre (#wrap) est calé dessus
    const probe = document.createElement('div');
    probe.style.cssText = 'position:fixed;left:0;top:0;visibility:hidden;pointer-events:none;' +
      'padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)';
    document.body.appendChild(probe);
    const wrap = stage.parentElement;
    const fit = () => {
      const vv = window.visualViewport, cs = getComputedStyle(probe), px = v => parseFloat(v) || 0;
      const l = px(cs.paddingLeft), r = px(cs.paddingRight), t = px(cs.paddingTop), b = px(cs.paddingBottom);
      const W = (vv ? vv.width : innerWidth) - l - r, H = (vv ? vv.height : innerHeight) - t - b;
      Object.assign(wrap.style, { left: (vv ? vv.offsetLeft : 0) + l + 'px', top: (vv ? vv.offsetTop : 0) + t + 'px',
        width: W + 'px', height: H + 'px', right: 'auto', bottom: 'auto' });
      const s = Math.min(W / this.w, H / this.h);
      stage.style.width = Math.floor(this.w * s) + 'px';
      stage.style.height = Math.floor(this.h * s) + 'px';
      window.scrollTo(0, 0); // iOS : annule un éventuel décalage de la page après rotation
      window.dispatchEvent(new CustomEvent('s3k:viewport', { detail: { vv } })); // la couche tactile suit
    };
    addEventListener('resize', fit); addEventListener('orientationchange', () => setTimeout(fit, 250));
    window.visualViewport?.addEventListener('resize', fit);
    window.visualViewport?.addEventListener('scroll', fit);
    fit();
  }
  setAtmosphere(bg, fogNear, fogFar) {
    const c = new THREE.Color(bg), N = TUNING.toon.on && TUNING.toon.night;
    if (N && c.r * 0.2126 + c.g * 0.7152 + c.b * 0.0722 < N.below) c.lerp(new THREE.Color(N.color), N.k); // nuit toon, pas noire
    this.scene.background = c;
    this.scene.fog = new THREE.Fog(c, fogNear, fogFar);
    this.outline?.setFog(fogNear, fogFar);
  }
  render() {
    if (this.outline) this.outline.render(this.scene, this.camera);
    else this.gl.render(this.scene, this.camera);
  }
}
