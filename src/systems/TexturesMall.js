// Matières du BlingCo Lake Mall (niveau 6, le Baggersee, 2026, la nuit), ajoutées à TEX (Textures.js) : dallage poli de la
// galerie (grandes dalles crème, joints dorés), murs intérieurs de la galerie (enduit clair, plinthe sombre, filet doré,
// bandeau haut), sol et murs de l'hypermarché (dalles de vinyle, bandeau violet BlingCo, filet orange), parpaings de la
// réserve (bande de sécurité jaune et noire), sol du quai (béton, lignes jaunes), mur du marché noir (peinture écaillée,
// affiches arrachées), toiture (membrane et gravillons), parking de nuit (places tracées). La façade extérieure reprend
// 'mall' (TexturesLac.js, la même que vue du lac). Un motif = 4 m au sol ; sur un mur, 4 m de large sur toute la hauteur.
import { canvasTex, speckle } from './Textures.js';

const rnd = n => Math.random() * n | 0;
const rect = (g, c, x, y, w, h) => { g.fillStyle = c; g.fillRect(x, y, w, h); };

export const MALL_TEX = {
  mallSol: (rx, ry) => canvasTex(32, 32, g => {             // dalles de 2 m alternées, joints dorés, reflet en biais
    rect(g, '#e6dcc8', 0, 0, 32, 32); rect(g, '#d6c9b0', 16, 0, 16, 16); rect(g, '#d6c9b0', 0, 16, 16, 16);
    for (let i = 0; i < 6; i++) { rect(g, '#f4eddc', 3 + i * 2, 11 - i, 2, 1); rect(g, '#f4eddc', 19 + i * 2, 27 - i, 2, 1); }
    rect(g, '#c9a23a', 0, 0, 32, 1); rect(g, '#c9a23a', 0, 16, 32, 1); rect(g, '#c9a23a', 0, 0, 1, 32); rect(g, '#c9a23a', 16, 0, 1, 32);
  }, rx, ry, true),
  mallMur: (rx, ry) => canvasTex(32, 48, g => {             // 8 px par mètre ; en haut le bandeau sombre de l'étage
    rect(g, '#2c2a48', 0, 0, 32, 8); rect(g, '#c9a23a', 0, 8, 32, 1);
    rect(g, '#ece4d4', 0, 9, 32, 36); rect(g, '#ddd3c0', 15, 9, 1, 36); rect(g, '#ddd3c0', 31, 9, 1, 36);
    rect(g, '#c9a23a', 0, 44, 32, 1); rect(g, '#3a3656', 0, 45, 32, 3);
  }, rx, ry, true),
  hyperSol: (rx, ry) => canvasTex(32, 32, g => {            // dalles de vinyle de 1 m en damier, joints gris, une dalle bleue
    rect(g, '#cdd2dc', 0, 0, 32, 32);
    for (let y = 0; y < 32; y += 8) for (let x = (y / 8) % 2 * 8; x < 32; x += 16) rect(g, '#b4bac8', x, y, 8, 8);
    for (let k = 0; k < 32; k += 8) { rect(g, '#9ea4b4', k, 0, 1, 32); rect(g, '#9ea4b4', 0, k, 32, 1); }
    rect(g, '#7f9ad0', 17, 9, 7, 7);
  }, rx, ry, true),
  hyperMur: (rx, ry) => canvasTex(32, 48, g => {            // bandeau violet BlingCo, mur blanc, filet orange, soubassement gris
    rect(g, '#5a3486', 0, 0, 32, 8); rect(g, '#e0b040', 0, 8, 32, 1);
    rect(g, '#f2f2f4', 0, 9, 32, 21); rect(g, '#e2e4ea', 15, 9, 1, 21);
    rect(g, '#ff8a2a', 0, 30, 32, 2); rect(g, '#cfd3dc', 0, 32, 32, 14); rect(g, '#4a4e60', 0, 46, 32, 2);
  }, rx, ry, true),
  parpaing: (rx, ry) => canvasTex(64, 96, g => {            // 16 px par mètre : parpaings de 50 x 25 cm, bande de sécurité à 1 m
    rect(g, '#6e7280', 0, 0, 64, 96);
    for (let y = 0; y < 96; y += 4) for (let x = (y / 4) % 2 * 4 - 4; x < 64; x += 8) rect(g, ['#8a8e9a', '#848894', '#9094a0'][rnd(3)], x + 1, y + 1, 7, 3);
    rect(g, '#1e2030', 0, 72, 64, 8); for (let x = -8; x < 64; x += 8) for (let k = 0; k < 8; k++) rect(g, '#f0c020', x + k, 72 + k, 4, 1);
    rect(g, '#4a4e5c', 0, 92, 64, 4);
  }, rx, ry, true),
  quaiSol: (rx, ry) => canvasTex(32, 32, g => {             // béton lissé, ligne jaune des allées, taches d'huile
    rect(g, '#7a7e8a', 0, 0, 32, 32);
    for (let i = 0; i < 30; i++) rect(g, ['#727682', '#828692'][i % 2], rnd(32), rnd(32), 2, 2);
    rect(g, '#6e727e', 8 + rnd(12), 6 + rnd(16), 3, 2); rect(g, '#f0c020', 0, 0, 2, 32);
  }, rx, ry, true),
  noirMur: (rx, ry) => canvasTex(32, 48, g => {             // peinture violette écaillée, coulures, affiches arrachées
    rect(g, '#3a3048', 0, 0, 32, 48);
    for (let i = 0; i < 8; i++) rect(g, '#4a4058', rnd(28), rnd(40), 3 + rnd(5), 2 + rnd(4));
    for (let i = 0; i < 4; i++) rect(g, '#2e2638', rnd(32), 10 + rnd(20), 1, 8 + rnd(10));
    const px = rnd(8), py = 14 + rnd(10);
    rect(g, '#b8aca0', px, py, 7, 9); rect(g, '#3a3048', px + 5, py, 2, 2); rect(g, '#c87aa0', 17 + rnd(8), 18 + rnd(8), 6, 8);
    rect(g, '#241e2e', 0, 45, 32, 3);
  }, rx, ry, true),
  toiture: (rx, ry) => canvasTex(32, 32, g => {             // membrane d'étanchéité, lés soudés tous les mètres, gravillons
    rect(g, '#5e6474', 0, 0, 32, 32);
    for (let x = 0; x < 32; x += 8) rect(g, '#535969', x, 0, 1, 32);
    for (let i = 0; i < 26; i++) rect(g, ['#727888', '#4e5464'][i % 2], rnd(32), rnd(32), 1, 1);
  }, rx, ry, true),
  parkingNuit: (rx, ry) => canvasTex(32, 32, g => {         // bitume, places de 2 m et allée
    rect(g, '#34364a', 0, 0, 32, 32);
    for (let i = 0; i < 24; i++) rect(g, ['#3c3e52', '#2e3042'][i % 2], rnd(32), rnd(32), 2, 1);
    rect(g, '#cfd3e0', 0, 0, 1, 18); rect(g, '#cfd3e0', 16, 0, 1, 18); rect(g, '#cfd3e0', 0, 18, 32, 1);
  }, rx, ry, true),
  lacNuit: (rx, ry) => speckle(rx, ry, '#1c3a52', ['#24485e', '#163044', '#b89cff'], 12, 4) // le lac la nuit, reflets violets
};
