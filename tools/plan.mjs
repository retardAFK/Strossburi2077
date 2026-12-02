// Plan vu de dessus d'un niveau, dessiné depuis son layout (lecture seule) : sols, eau, murs, obstacles, rambardes,
// portes (couleur par style), herses, zones (nom), écharpes, leviers, bornes, coffres, cibles, points F2.
//   node tools/plan.mjs <niveau> [sortie.png] [px par mètre]     (ex. node tools/plan.mjs petite-france)
// Résultat : tools/_frames/plans/<niveau>.png (+ .svg). Sert à juger l'exploration (carrefours, boucles, recoins).
import { chromium } from 'playwright-core';
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [id = 'petite-france', outArg, pxArg] = process.argv.slice(2);
const L = (await import(pathToFileURL(resolve(`src/levels/${id}/layout.js`)).href)).default;
const S = +pxArg || 6, out = outArg || `tools/_frames/plans/${id}.png`;
const R = r => ({ x0: Math.min(r[0], r[1]), x1: Math.max(r[0], r[1]), z0: Math.min(r[2], r[3]), z1: Math.max(r[2], r[3]) });
// cadre : tous les sols du niveau
const fl = (L.floors || []).map(f => R(f.rect));
const bx = { x0: Math.min(...fl.map(r => r.x0)) - 4, x1: Math.max(...fl.map(r => r.x1)) + 4, z0: Math.min(...fl.map(r => r.z0)) - 4, z1: Math.max(...fl.map(r => r.z1)) + 4 };
const W = (bx.x1 - bx.x0) * S, H = (bx.z1 - bx.z0) * S;
const X = x => ((x - bx.x0) * S).toFixed(1), Z = z => ((z - bx.z0) * S).toFixed(1); // nord (z négatif) en haut
const rect = (r, a) => { const q = R(r); return `<rect x="${X(q.x0)}" y="${Z(q.z0)}" width="${((q.x1 - q.x0) * S).toFixed(1)}" height="${((q.z1 - q.z0) * S).toFixed(1)}" ${a}/>`; };
const FLOOR = { paves: '#d9cfc4', carrelage: '#e9e4f2', beton: '#c9c9cf', gres: '#e2b9a8', ph_gris: '#d3d3d8', moquette: '#c7b7d9',
  herbe: '#a9d99a', asphalte: '#9a9ca8', dalles: '#e4ded4', gravier: '#e8dcc0', terre: '#d2bb98' };
const DOOR = { rideau: '#7a7f92', palissade: '#b98a52', grille: '#4a5068', porte: '#a8322d' };
const parts = [];
for (const f of L.floors || []) parts.push(rect(f.rect, `fill="${FLOOR[f.tex] || '#dcdcdc'}"`));
for (const w of L.waters || []) parts.push(rect(w.rect, 'fill="#5aa7e8" opacity="0.85"'));
for (const b of L.blockers || []) parts.push(rect(b, 'fill="#8d8798" opacity="0.55"'));
for (const w of L.walls || []) parts.push(rect(w, 'fill="#3a3448"'));
for (const g of L.glass || []) parts.push(rect(g, `fill="${g[4] === 'rambarde' ? '#2fd0ff' : '#9ff'}"`));
for (const b of L.blocks || []) if (b.solid || b.label) parts.push(rect([b.x - b.w / 2, b.x + b.w / 2, b.z - b.d / 2, b.z + b.d / 2], 'fill="#6b6478"'));
for (const d of L.doors || []) parts.push(rect(d.rect, `fill="${d.color || DOOR[d.style] || DOOR.rideau}" stroke="#000" stroke-width="1"`));
for (const g of L.gates || []) parts.push(rect(g.rect, 'fill="#ff1a3c"'));
for (const l of L.lasers || []) parts.push(rect([l.x0, l.x1, l.z - 0.15, l.z + 0.15], 'fill="#ff1a3c"'));
const zoneLabels = [];
for (const z of L.zones || []) {
  const q = R(z.rect); if (q.x1 - q.x0 > 90) continue;
  parts.push(rect(z.rect, 'fill="none" stroke="#241a30" stroke-width="1.5" stroke-dasharray="6 4"'));
  zoneLabels.push(`<text x="${X(q.x0 + 0.5)}" y="${(+Z(q.z0) + 13).toFixed(1)}" font-size="12" font-weight="700" fill="#241a30">${z.id}</text>`);
}
const dot = (x, z, col, txt, r = 5) => parts.push(`<circle cx="${X(x)}" cy="${Z(z)}" r="${r}" fill="${col}" stroke="#000" stroke-width="1"/>` +
  (txt ? `<text x="${(+X(x) + 7).toFixed(1)}" y="${(+Z(z) + 4).toFixed(1)}" font-size="10" fill="#000">${txt}</text>` : ''));
for (const o of L.objects || []) {
  if (o.type === 'echarpe') dot(o.x, o.z, '#1f5fd0', 'écharpe', 6);
  else if (o.type === 'lever') dot(o.x, o.z, '#ffd23f', o.id);
  else if (o.type === 'coffre') dot(o.x, o.z, '#c98a2a', 'coffre ' + o.id);
  else if (o.type === 'cible') dot(o.x, o.z, '#ff2e88', null, 4);
  else if (o.type === 'pnj' || o.type === 'figurant') dot(o.x, o.z, '#7ad37a', null, 4);
  else if (o.x != null) dot(o.x, o.z, '#bbb', o.type, 3);
}
for (const s of L.switches || []) dot(s.x, s.z, '#38f2ff', s.group, 4);
(L.warps || []).forEach((w, i) => dot(w.x, w.z, '#fff', `F2·${i + 1} ${w.id}`, 4));
if (L.playerStart) dot(L.playerStart.x, L.playerStart.z, '#22c55e', 'départ', 6);
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" font-family="Segoe UI, sans-serif">
<rect width="100%" height="100%" fill="#2a2540"/>${parts.join('')}${zoneLabels.join('')}
<text x="8" y="18" font-size="14" font-weight="700" fill="#fff">${id} · nord en haut · 1 m = ${S} px</text></svg>`;
mkdirSync(dirname(out), { recursive: true });
writeFileSync(out.replace(/\.png$/, '.svg'), svg);
const exe = process.env.CHROME_PATH;
const browser = await chromium.launch({ ...(exe ? { executablePath: exe } : { channel: 'chrome' }), headless: true });
const page = await browser.newPage({ viewport: { width: Math.ceil(W), height: Math.ceil(H) } });
await page.setContent(`<body style="margin:0">${svg}</body>`);
await page.screenshot({ path: out }); await browser.close();
console.log(out, `${Math.round(W)}x${Math.round(H)}`);
