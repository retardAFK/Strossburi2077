// Style toon façon GameCube : cel-shading et contour encré.
// - installToon(T) : toutes les MeshLambertMaterial passent en 2 tons (lumière directe en marche d'escalier,
//   ombre gardée à T.shadow) : un seul patch du shader de Three, aucun matériau à changer dans le jeu.
// - ToonOutline : on rend la scène dans une texture (couleur + profondeur), puis un passage plein écran trace un
//   trait sombre juste autour des silhouettes (là où un voisin est nettement plus près), qui s'efface dans le brouillard.
import * as THREE from 'three';

let installed = false;
export function installToon(T) {
  if (installed || !T) return;
  installed = true;
  const f = v => Number(v).toFixed(3);
  THREE.ShaderChunk.lights_lambert_pars_fragment = THREE.ShaderChunk.lights_lambert_pars_fragment.replace(
    'float dotNL = saturate( dot( geometryNormal, directLight.direction ) );',
    `float dotNL = dot( geometryNormal, directLight.direction );
	dotNL = mix( ${f(T.shadow)}, 1.0, smoothstep( ${f(T.edge - T.soft)}, ${f(T.edge + T.soft)}, dotNL ) );`);
}

const VERT = /* glsl */`varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;
const FRAG = /* glsl */`
#include <packing>
uniform sampler2D tColor; uniform sampler2D tDepth;
uniform vec2 texel; uniform float near, far, thr, strength, fadeNear, fadeFar;
uniform vec3 ink;
varying vec2 vUv;
float dist(vec2 uv) { return -perspectiveDepthToViewZ(texture2D(tDepth, uv).x, near, far); }
void main() {
  vec4 c = texture2D(tColor, vUv);
  float z = dist(vUv), zn = z; vec2 best = vUv;
  vec2 o[4]; o[0] = vec2(texel.x, 0.0); o[1] = vec2(-texel.x, 0.0); o[2] = vec2(0.0, texel.y); o[3] = vec2(0.0, -texel.y);
  for (int i = 0; i < 4; i++) { float d = dist(vUv + o[i]); if (d < zn) { zn = d; best = vUv + o[i]; } }
  if ((z - zn) > thr * zn) {
    vec3 fg = texture2D(tColor, best).rgb;
    float k = strength * (1.0 - smoothstep(fadeNear, fadeFar, zn));
    c.rgb = mix(c.rgb, fg * ink, k);
  }
  gl_FragColor = c;
  #include <colorspace_fragment>
}`;

export class ToonOutline {
  constructor(gl, w, h, O) {
    this.gl = gl;
    this.rt = new THREE.WebGLRenderTarget(w, h, {
      type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter,
      depthTexture: new THREE.DepthTexture(w, h)
    });
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT, fragmentShader: FRAG, depthTest: false, depthWrite: false,
      uniforms: {
        tColor: { value: this.rt.texture }, tDepth: { value: this.rt.depthTexture },
        texel: { value: new THREE.Vector2(1 / w, 1 / h) }, near: { value: 0.1 }, far: { value: 150 },
        thr: { value: O.threshold }, strength: { value: O.strength }, ink: { value: new THREE.Color(...O.ink) },
        fadeNear: { value: 20 }, fadeFar: { value: 60 }
      }
    });
    this.scene = new THREE.Scene();
    this.scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat));
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  }
  // le trait s'efface avec le brouillard du niveau (rien à tracer dans le lointain)
  setFog(near, far) { this.mat.uniforms.fadeNear.value = near; this.mat.uniforms.fadeFar.value = far; }
  render(scene, camera) {
    const g = this.gl, u = this.mat.uniforms;
    u.near.value = camera.near; u.far.value = camera.far;
    g.setRenderTarget(this.rt); g.render(scene, camera);
    g.setRenderTarget(null); g.render(this.scene, this.cam);
  }
}
