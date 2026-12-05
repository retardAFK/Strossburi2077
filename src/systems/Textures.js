// Textures procédurales en pixels (canvas) : sols, murs, panneaux holo, graffitis.
// Une entrée de TEX = une matière utilisable par les layouts (floors[].tex, walls[][4]).
// Style toon (TUNING.toon.on) : les matières de TEX passent en aplats (flatten : le petit grain aléatoire est lissé,
// les vrais motifs - fenêtres, colombages, joints - restent nets), agrandies x4 puis filtrées (pas de scintillement).
import * as THREE from 'three';
import { LAC_TEX } from './TexturesLac.js';
import { MALL_TEX } from './TexturesMall.js';
import { TUNING } from '../data/tuning.js';

// lissage qui préserve les contours : chaque pixel prend la moyenne de ses voisins (5x5) de couleur proche
function flatten(c, tol, passes) {
  const g = c.getContext('2d'), w = c.width, h = c.height, lim = tol * 255;
  for (let p = 0; p < passes; p++) {
    const img = g.getImageData(0, 0, w, h), s = img.data, d = new Uint8ClampedArray(s);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const i = (y * w + x) * 4; let r = 0, gg = 0, b = 0, n = 0;
      for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) {
        const j = ((((y + dy) % h + h) % h) * w + (((x + dx) % w + w) % w)) * 4; // motif qui se répète : voisins en boucle
        if (Math.abs(s[j] - s[i]) <= lim && Math.abs(s[j + 1] - s[i + 1]) <= lim && Math.abs(s[j + 2] - s[i + 2]) <= lim) {
          r += s[j]; gg += s[j + 1]; b += s[j + 2]; n++;
        }
      }
      d[i] = r / n; d[i + 1] = gg / n; d[i + 2] = b / n;
    }
    img.data.set(d); g.putImageData(img, 0, 0);
  }
  const k = TUNING.toon.texScale, big = document.createElement('canvas');
  big.width = w * k; big.height = h * k;
  const bg = big.getContext('2d'); bg.imageSmoothingEnabled = false; bg.drawImage(c, 0, 0, w * k, h * k);
  return big;
}

export function canvasTex(w, h, draw, rx = 1, ry = 1, flat = false) {
  let c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const T = TUNING.toon, toon = flat && T.on;
  if (toon) c = flatten(c, T.texTol, T.texPasses);
  const t = new THREE.CanvasTexture(c);
  if (toon) { t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4; }
  else t.magFilter = t.minFilter = THREE.NearestFilter;
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(rx, ry);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}
export const TEX = {
  beton: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#5a5f72'; g.fillRect(0, 0, 32, 32);
    for (let i = 0; i < 40; i++) { g.fillStyle = Math.random() < 0.5 ? '#525769' : '#62677b'; g.fillRect(Math.random() * 32 | 0, Math.random() * 32 | 0, 2, 2); }
    g.fillStyle = '#4a4e60'; g.fillRect(0, 31, 32, 1); g.fillRect(31, 0, 1, 32);
  }, rx, ry, true),
  // mur de coursive : béton + bandeau bleu et blanc peint par les supporters
  mur: (rx, ry) => canvasTex(32, 64, g => {
    g.fillStyle = '#6a6f82'; g.fillRect(0, 0, 32, 64);
    for (let i = 0; i < 50; i++) { g.fillStyle = Math.random() < 0.5 ? '#62677a' : '#72778a'; g.fillRect(Math.random() * 32 | 0, Math.random() * 64 | 0, 2, 2); }
    g.fillStyle = '#1f5fd0'; g.fillRect(0, 40, 32, 6); g.fillStyle = '#f4f6ff'; g.fillRect(0, 46, 32, 3); g.fillStyle = '#1f5fd0'; g.fillRect(0, 49, 32, 3);
    g.fillStyle = '#3a3e50'; g.fillRect(0, 60, 32, 4);
  }, rx, ry, true),
  sol: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#3c4052'; g.fillRect(0, 0, 32, 32);
    for (let i = 0; i < 30; i++) { g.fillStyle = Math.random() < 0.5 ? '#373b4c' : '#424659'; g.fillRect(Math.random() * 32 | 0, Math.random() * 32 | 0, 2, 2); }
    g.fillStyle = '#ffd23f'; g.fillRect(0, 0, 2, 32);
  }, rx, ry, true),
  // Petite France : pavés de grès, grès rose des Vosges, carrelage de food court
  paves: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#2c2630'; g.fillRect(0, 0, 32, 32);
    for (let y = 0; y < 32; y += 4) for (let x = (y / 4) % 2 * 2; x < 34; x += 4) {
      g.fillStyle = ['#6a5a5e', '#5e5054', '#73636a'][(x * 7 + y * 3) % 3]; g.fillRect(x, y, 3, 3);
      g.fillStyle = '#8a787c'; g.fillRect(x, y, 3, 1);
    }
  }, rx, ry, true),
  gres: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#b4646a'; g.fillRect(0, 0, 32, 32);
    for (let i = 0; i < 40; i++) { g.fillStyle = Math.random() < 0.5 ? '#a8585e' : '#c0727a'; g.fillRect(Math.random() * 32 | 0, Math.random() * 32 | 0, 2, 2); }
    g.fillStyle = '#7a3c42'; for (let y = 0; y < 32; y += 8) { g.fillRect(0, y, 32, 1); g.fillRect((y / 8) % 2 * 16, y, 1, 8); }
  }, rx, ry, true),
  carrelage: (rx, ry) => canvasTex(16, 16, g => {   // dalles de 1 m (4 par motif), une rose sur huit
    g.fillStyle = '#d6d0e0'; g.fillRect(0, 0, 16, 16);
    g.fillStyle = '#b8b0c8'; for (let i = 0; i < 16; i += 4) for (let j = (i / 4) % 2 * 4; j < 16; j += 8) g.fillRect(j, i, 4, 4);
    g.fillStyle = '#e05a9c'; g.fillRect(4, 4, 4, 4);
    g.fillStyle = '#8a8298'; for (let i = 0; i < 16; i += 4) { g.fillRect(0, i, 16, 1); g.fillRect(i, 0, 1, 16); }
  }, rx, ry, true),
  // eau de l'Ill la nuit : bleu sombre, reflets de néons
  eau: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#0c1c3a'; g.fillRect(0, 0, 32, 32);
    for (let i = 0; i < 18; i++) { g.fillStyle = ['#16305a', '#1f5fd0', '#38f2ff', '#ff2e88'][i % 7 === 0 ? 2 + (i % 2) : i % 2]; g.fillRect(Math.random() * 30 | 0, Math.random() * 32 | 0, 3 + (Math.random() * 4 | 0), 1); }
  }, rx, ry, true),
  moquette: (rx, ry) => canvasTex(16, 16, g => {
    g.fillStyle = '#5a1840'; g.fillRect(0, 0, 16, 16);
    g.fillStyle = '#d8a830'; for (let i = 0; i < 16; i += 4) { g.fillRect(i, i, 2, 2); g.fillRect(15 - i, i, 2, 2); }
  }, rx, ry, true),
  // Place Kléber : façades alsaciennes en grès rose des Vosges (la pierre de Strasbourg, même teinte que le grès de la
  // map 1), colombages sombres, fenêtres éclairées (une sur trois éteinte), soubassement en grès plus foncé (motif 4 m × 6 m)
  kl_facade: (rx, ry) => canvasTex(64, 96, g => {
    g.fillStyle = '#a65a60'; g.fillRect(0, 0, 64, 96);
    for (let i = 0; i < 90; i++) { g.fillStyle = Math.random() < 0.5 ? '#9a5056' : '#b46a70'; g.fillRect(Math.random() * 64 | 0, Math.random() * 96 | 0, 2, 2); }
    for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) {
      g.fillStyle = (r + c) % 3 ? '#f0c878' : '#1a1a2a'; g.fillRect(4 + c * 16, 10 + r * 20, 8, 11);   // fenêtres
      g.fillStyle = '#7a3c42'; g.fillRect(3 + c * 16, 21 + r * 20, 10, 1);                           // appuis
    }
    g.fillStyle = '#3a2418';                                                                              // colombages
    for (let c = 0; c <= 4; c++) g.fillRect(c * 16 - 1, 0, 2, 82);
    for (let r = 0; r < 4; r++) g.fillRect(0, 6 + r * 20, 64, 2);
    g.fillStyle = '#7a3c42'; g.fillRect(0, 82, 64, 14);                                                  // soubassement en grès
    g.fillStyle = '#6a3238'; for (let x = 0; x < 64; x += 8) g.fillRect(x, 82, 1, 14);
  }, rx, ry, true),
  // chalet du marché de Noël permanent : planches de bois (comme les vrais chalets), liseré néon rose BlingCo en haut
  kl_chalet: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#7a5236'; g.fillRect(0, 0, 32, 32);
    g.fillStyle = '#5e3e28'; for (let x = 0; x < 32; x += 4) g.fillRect(x, 0, 1, 32);
    g.fillStyle = '#8a6040'; for (let i = 0; i < 12; i++) g.fillRect((i * 11) % 32, (i * 7) % 32, 2, 1);
    g.fillStyle = '#ff2e88'; g.fillRect(0, 0, 32, 2);
  }, rx, ry, true),
  // l'Aubette (côté nord de la place, néoclassique, Blondel 1765-1772), illuminée pour le Grand Sapin : pierre claire,
  // arcades au rez-de-chaussée, hautes fenêtres éclairées, pilastres, corniche et guirlande lumineuse (motif 4 m × 6 m)
  kl_aubette: (rx, ry) => canvasTex(64, 96, g => {
    g.fillStyle = '#b9a687'; g.fillRect(0, 0, 64, 96);
    for (let i = 0; i < 70; i++) { g.fillStyle = Math.random() < 0.5 ? '#ad9a7c' : '#c4b193'; g.fillRect(Math.random() * 64 | 0, Math.random() * 96 | 0, 2, 1); }
    g.fillStyle = '#d6c6a6'; g.fillRect(0, 0, 3, 96); g.fillRect(31, 0, 3, 60);                        // pilastres
    g.fillStyle = '#9c8a6c'; g.fillRect(0, 8, 64, 4); g.fillRect(0, 58, 64, 3);                         // corniche, bandeau
    for (const x of [8, 40]) { g.fillStyle = '#ffd890'; g.fillRect(x, 20, 14, 28); g.fillStyle = '#9c8a6c'; g.fillRect(x + 6, 20, 2, 28); } // fenêtres
    g.fillStyle = '#2a2430';                                                                            // arcades
    for (const x of [6, 38]) { g.fillRect(x, 70, 20, 26); g.beginPath(); g.arc(x + 10, 70, 10, Math.PI, 0); g.fill(); }
    g.fillStyle = '#ffe9a8'; for (let x = 2; x < 64; x += 6) g.fillRect(x, 5, 2, 2);                   // guirlande
  }, rx, ry, true),
  // maquette grise : volume blanc à dessiner (ex. façade en fuselages de la tribune sud de la Meinau), panneaux réguliers
  ph_blanc: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#e4e8ee'; g.fillRect(0, 0, 32, 32);
    g.fillStyle = '#c4cad4'; g.fillRect(0, 15, 32, 2); g.fillRect(15, 0, 2, 32);
  }, rx, ry, true),
  // maquette grise : gris neutre uni (sols et volumes sans matière finale)
  ph_gris: (rx, ry) => canvasTex(16, 16, g => {
    g.fillStyle = '#8a8e96'; g.fillRect(0, 0, 16, 16);
    g.fillStyle = '#7e828a'; g.fillRect(0, 15, 16, 1); g.fillRect(15, 0, 1, 16);
  }, rx, ry, true),
  // parterre de fleurs (réaménagement de 2007) : vert sombre, fleurs claires
  kl_parterre: (rx, ry) => canvasTex(16, 16, g => {
    g.fillStyle = '#1f3a22'; g.fillRect(0, 0, 16, 16);
    for (let i = 0; i < 14; i++) { g.fillStyle = ['#2c5230', '#e8e0d0', '#d81e2c'][i % 3]; g.fillRect((i * 7) % 16, (i * 5) % 16, 2, 2); }
  }, rx, ry, true),
  // grandes dalles mouillées de la place (motif dalle_mouillee de la planche, éclairci)
  kl_dalle: (rx, ry) => canvasTex(16, 16, g => {
    for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) {
      g.fillStyle = x % 8 === 0 || y % 8 === 0 ? '#3a3440' : (x + y) % 11 === 0 ? '#6a6274' : '#544c5c'; g.fillRect(x, y, 1, 1);
    }
  }, rx, ry),
  // Meinau 2026, de jour (matières réelles) : un motif = 4 m au sol (3 m pour l'eau)
  herbe: (rx, ry) => speckle(rx, ry, '#6cbf4e', ['#62b247', '#78ca58', '#5aa843'], 26, 3),
  asphalte: (rx, ry) => speckle(rx, ry, '#5d6070', ['#565969', '#666979'], 40, 2),
  gravier: (rx, ry) => speckle(rx, ry, '#d9cba8', ['#c6b690', '#e8dcc0', '#b8a882'], 50, 2),
  terre: (rx, ry) => speckle(rx, ry, '#a88a62', ['#9c7e58', '#b89a70'], 16, 4),
  dalles: (rx, ry) => canvasTex(32, 32, g => {                                         // dalles du parvis : 1 m
    for (let y = 0; y < 32; y += 8) for (let x = 0; x < 32; x += 8) { g.fillStyle = ['#d2cbbf', '#cbc4b7', '#d8d1c5'][(x + y * 3) / 8 % 3]; g.fillRect(x, y, 8, 8); }
    g.fillStyle = '#b4ada2'; for (let i = 0; i < 32; i += 8) { g.fillRect(0, i, 32, 1); g.fillRect(i, 0, 1, 32); }
  }, rx, ry, true),
  riviere: (rx, ry) => speckle(rx, ry, '#3f8fc8', ['#6fb6e6', '#2f78b0', '#e8f6ff'], 18, 5),
  // Meinau 2026, intérieur (de jour) : pelouse tondue en bandes de 2 m, béton clair des coursives (joints de 4 m),
  // enceinte en béton peinte par les supporters (bandeau bleu et blanc, plinthe), faïence des vestiaires (carreaux de 50 cm)
  pelouse: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#5cb446'; g.fillRect(0, 0, 32, 32); g.fillStyle = '#4ea23b'; g.fillRect(16, 0, 16, 32);
  }, rx, ry, true),
  coursive: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#c4bdb0'; g.fillRect(0, 0, 32, 32);
    for (let i = 0; i < 40; i++) { g.fillStyle = Math.random() < 0.5 ? '#bbb4a7' : '#ccc5b8'; g.fillRect(Math.random() * 32 | 0, Math.random() * 32 | 0, 2, 2); }
    g.fillStyle = '#a9a296'; g.fillRect(0, 31, 32, 1); g.fillRect(31, 0, 1, 32);
  }, rx, ry, true),
  enceinte: (rx, ry) => canvasTex(32, 64, g => {
    g.fillStyle = '#d6d0c4'; g.fillRect(0, 0, 32, 64);
    for (let i = 0; i < 50; i++) { g.fillStyle = Math.random() < 0.5 ? '#ccc6ba' : '#dfd9cd'; g.fillRect(Math.random() * 32 | 0, Math.random() * 60 | 0, 2, 2); }
    g.fillStyle = '#1f58e0'; g.fillRect(0, 42, 32, 5); g.fillStyle = '#f3f5f9'; g.fillRect(0, 47, 32, 3); g.fillStyle = '#1f58e0'; g.fillRect(0, 50, 32, 3);
    g.fillStyle = '#8e877c'; g.fillRect(0, 60, 32, 4); g.fillStyle = '#c2bbae'; g.fillRect(31, 0, 1, 60);
  }, rx, ry, true),
  faience: (rx, ry) => canvasTex(16, 16, g => {
    g.fillStyle = '#e2e9f0'; g.fillRect(0, 0, 16, 16);
    g.fillStyle = '#c0c9d4'; for (let i = 0; i < 16; i += 2) { g.fillRect(0, i, 16, 1); g.fillRect(i, 0, 1, 16); }
  }, rx, ry, true),
  // Port du Rhin 2026, de jour : béton clair des quais (dalles de 2 m, joints, taches d'huile), plancher du moulin
  // (lames de chêne), brique des entrepôts (rangs de 25 cm, joints clairs)
  quai: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#c9c3b6'; g.fillRect(0, 0, 32, 32);
    for (let i = 0; i < 40; i++) { g.fillStyle = Math.random() < 0.5 ? '#bfb9ac' : '#d2ccbf'; g.fillRect(Math.random() * 32 | 0, Math.random() * 32 | 0, 2, 2); }
    g.fillStyle = '#b1ab9e'; g.fillRect(0, 15, 32, 1); g.fillRect(15, 0, 1, 32); g.fillRect(0, 31, 32, 1); g.fillRect(31, 0, 1, 32);
  }, rx, ry, true),
  plancher: (rx, ry) => canvasTex(32, 32, g => {
    for (let y = 0; y < 32; y += 4) { g.fillStyle = ['#b7864e', '#a97a45', '#c08f57'][y / 4 % 3]; g.fillRect(0, y, 32, 4); }
    g.fillStyle = '#7e5630'; for (let y = 0; y < 32; y += 4) { g.fillRect(0, y, 32, 1); g.fillRect((y * 7) % 32, y, 1, 4); }
  }, rx, ry, true),
  brique: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#e0d2bf'; g.fillRect(0, 0, 32, 32);
    for (let y = 0; y < 32; y += 4) for (let x = (y / 4) % 2 * 4; x < 36; x += 8) {
      g.fillStyle = ['#b5573e', '#a84d36', '#c06247'][(x + y) % 3]; g.fillRect(x - 4, y, 7, 3);
    }
  }, rx, ry, true),
  pierre: (rx, ry) => canvasTex(32, 32, g => {   // pierre de taille beige (moulin du Port du Rhin), assises de 1 m
    g.fillStyle = '#ccb088'; g.fillRect(0, 0, 32, 32);
    for (let i = 0; i < 40; i++) { g.fillStyle = Math.random() < 0.5 ? '#c0a47c' : '#d8bf98'; g.fillRect(Math.random() * 32 | 0, Math.random() * 32 | 0, 2, 2); }
    g.fillStyle = '#a08660'; for (let y = 0; y < 32; y += 8) { g.fillRect(0, y, 32, 1); g.fillRect((y / 8) % 2 * 16 + 4, y, 1, 8); }
  }, rx, ry, true),
  ...LAC_TEX, // Baggersee, le lac (TexturesLac.js)
  ...MALL_TEX // Baggersee, le centre commercial (TexturesMall.js)
};

// matière unie + taches aléatoires (n taches de w x 2 px)
export function speckle(rx, ry, base, cols, n, w) {
  return canvasTex(32, 32, g => {
    g.fillStyle = base; g.fillRect(0, 0, 32, 32);
    for (let i = 0; i < n; i++) { g.fillStyle = cols[i % cols.length]; g.fillRect(Math.random() * 32 | 0, Math.random() * 32 | 0, w, 2); }
  }, rx, ry, true);
}

export function adTexture(l1, l2, hue) {
  return canvasTex(128, 64, (g, w, h) => {
    g.fillStyle = '#0a0c24'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 2) { g.fillStyle = 'rgba(255,255,255,0.04)'; g.fillRect(0, y, w, 1); }
    g.strokeStyle = hue; g.lineWidth = 3; g.strokeRect(2, 2, w - 4, h - 4);
    g.textAlign = 'center'; g.fillStyle = hue; g.font = 'bold 15px monospace'; g.fillText(l1, w / 2, 27, w - 10);
    g.fillStyle = '#ffffff'; g.font = 'bold 10px monospace'; g.fillText(l2, w / 2, 47, w - 10);
  });
}
// écran géant : silhouette sans visage (tête, épaules, costard) sur fond rouge sombre à lignes de balayage
export function silhouetteTexture() {
  return canvasTex(96, 64, (g, w, h) => {
    g.fillStyle = '#2a0610'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 2) { g.fillStyle = 'rgba(255,46,136,0.10)'; g.fillRect(0, y, w, 1); }
    g.fillStyle = '#050208';
    g.beginPath(); g.arc(w / 2, 24, 10, 0, Math.PI * 2); g.fill();                    // tête
    g.beginPath(); g.moveTo(w / 2 - 26, h); g.quadraticCurveTo(w / 2 - 24, 36, w / 2, 36);
    g.quadraticCurveTo(w / 2 + 24, 36, w / 2 + 26, h); g.fill();                          // épaules
    g.fillStyle = '#ffc040'; g.fillRect(w / 2 - 1, 40, 2, h - 40);                       // cravate dorée
    g.strokeStyle = '#ff2e88'; g.lineWidth = 2; g.strokeRect(1, 1, w - 2, h - 2);
  });
}
export function graffitiTexture(text, color) {
  return canvasTex(128, 32, (g, w, h) => {
    g.clearRect(0, 0, w, h); g.textAlign = 'center'; g.font = 'bold italic 22px sans-serif';
    g.fillStyle = '#0a0a14'; g.fillText(text, w / 2 + 2, 25); g.fillStyle = color; g.fillText(text, w / 2, 23);
  });
}
