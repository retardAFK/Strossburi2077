// Matières du Baggersee, le lac (niveau 5, 2026, coucher de soleil), ajoutées à TEX (Textures.js) : sable de la plage, eau
// verte du lac (reflets dorés), rive en terre avec la trace blanche de l'ancien niveau de l'eau (les pompes l'ont fait
// baisser), façade du centre commercial (bardage clair, bandeau vitré), barres d'immeubles de la Canardière (crépi clair,
// fenêtres dont certaines éclairées au soir tombant), métal rouillé de l'ancienne gravière, carter violet et or des pompes
// BlingCo (fiche : « pompes chromées violet et or »). Un motif = 4 m au sol, 3 m sur un bloc.
import { canvasTex, speckle } from './Textures.js';

export const LAC_TEX = {
  sable: (rx, ry) => speckle(rx, ry, '#ead6a4', ['#dcc48e', '#f4e6c0', '#cdb27a'], 40, 2),
  lac: (rx, ry) => speckle(rx, ry, '#2e8a9a', ['#48a6b4', '#22707e', '#ffd88a'], 14, 4),
  berge: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#8c7452'; g.fillRect(0, 0, 32, 32); g.fillStyle = '#ece6d4'; g.fillRect(0, 0, 32, 7);
    g.fillStyle = '#76603f'; for (let i = 0; i < 18; i++) g.fillRect(Math.random() * 32 | 0, 9 + (Math.random() * 22 | 0), 3, 2);
  }, rx, ry, true),
  mall: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#e2ddd2'; g.fillRect(0, 0, 32, 32); g.fillStyle = '#b8b2a6'; g.fillRect(0, 0, 32, 1); g.fillRect(15, 0, 1, 18);
    g.fillStyle = '#2a3448'; g.fillRect(0, 20, 32, 8); g.fillStyle = '#ffd88a'; g.fillRect(3, 21, 6, 1); g.fillRect(19, 21, 6, 1);
    g.fillStyle = '#c9a23a'; g.fillRect(0, 29, 32, 1);
  }, rx, ry, true),
  immeuble: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#e8e0d0'; g.fillRect(0, 0, 32, 32); g.fillStyle = '#c8bca8'; g.fillRect(0, 26, 32, 2);
    [[3, '#ffd27a'], [19, '#4a5a70']].forEach(([x, c], i) => { g.fillStyle = c; g.fillRect(x, 10, 10, 13); g.fillStyle = '#9a8c78'; g.fillRect(x, 16 - i, 10, 1); });
  }, rx, ry, true),
  filet: (rx, ry) => canvasTex(16, 16, g => { // filet de volley : mailles blanches
    g.fillStyle = '#24324a'; g.fillRect(0, 0, 16, 16); g.fillStyle = '#f4f2ee'; for (let i = 0; i < 16; i += 4) { g.fillRect(i, 0, 1, 16); g.fillRect(0, i, 16, 1); }
  }, rx, ry),
  rouille: (rx, ry) => speckle(rx, ry, '#8a4a2a', ['#a05a30', '#6a3a22', '#b8703a'], 30, 3),
  pompe: (rx, ry) => canvasTex(32, 32, g => {
    g.fillStyle = '#5a3486'; g.fillRect(0, 0, 32, 32); g.fillStyle = '#e0b040'; g.fillRect(0, 3, 32, 3);
    g.fillStyle = '#7a54a6'; for (let x = 2; x < 32; x += 8) g.fillRect(x, 12, 2, 2);
  }, rx, ry, true)
};
