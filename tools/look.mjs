// Capture ponctuelle : place l'Ultra en (x, z), tourné vers `face` (degrés, 0 = +X, 90 = -Z), et photographie la vue.
//   node tools/look.mjs <niveau> <x> <z> [face] [sortie.png] [--js "<code exécuté avant la photo (g = window.S3K)>"]
//   ex. node tools/look.mjs port-rhin -1 -22 90 tools/_frames/look/palissade.png --js "g.world.setDoor('palissade', true)"
// Plusieurs vues d'un coup : séparer les groupes « x z face sortie » par « + ». Prérequis : npm run build.
import { chromium } from 'playwright-core';
import { mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const argv = process.argv.slice(2), jsAt = argv.indexOf('--js');
const js = jsAt >= 0 ? argv.splice(jsAt, 2)[1] : '';
const [level, ...rest] = argv;
const shots = rest.join(' ').split('+').map(s => s.trim().split(/\s+/)).filter(a => a.length >= 2);
const exe = process.env.CHROME_PATH;
const browser = await chromium.launch({ ...(exe ? { executablePath: exe } : { channel: 'chrome' }), headless: true });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on('pageerror', e => console.log('erreur de page :', e.message));
const wait = ms => page.waitForTimeout(ms);
const key = async code => { await page.keyboard.down(code); await wait(80); await page.keyboard.up(code); await wait(80); };
await page.goto(pathToFileURL(resolve('dist/index.html')).href + `?debug=1&seed=1&level=${level}&install=0`);
await page.waitForFunction(() => window.S3K?.world && window.S3K.player, null, { timeout: 60000 });
await key('Enter'); await key('Enter');
for (let i = 0; i < 60 && await page.evaluate(() => window.S3K.dialog.active); i++) await key('Enter');
for (const [x, z, face = '90', out = `tools/_frames/look/${level}_${x}_${z}.png`] of shots) {
  await page.evaluate(([x, z, f, js]) => {
    const g = window.S3K, p = g.player, a = f * Math.PI / 180;
    Object.assign(p, { x, z, face: a, vx: 0, vz: 0, target: null }); p.sync?.();
    g.camera.snapBehind(a);
    if (js) new Function('g', js)(g);
  }, [+x, +z, +face, js]);
  await wait(1500);
  for (let i = 0; i < 60 && await page.evaluate(() => window.S3K.dialog.active); i++) await key('Enter');
  mkdirSync(dirname(out), { recursive: true });
  await page.screenshot({ path: out }); console.log(out);
}
await browser.close();
