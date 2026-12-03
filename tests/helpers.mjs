// Outils communs aux tests : lancement du Chrome installé (playwright-core, sans téléchargement de navigateur),
// manette simulée, lecture de l'état du jeu (window.S3K), passage des dialogues, salles suivantes (F2 en debug).
// Chaque test est un script autonome : `node tests/<nom>.test.mjs` (ou tous : `npm test`).
import { chromium } from 'playwright-core';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';

export const PADS = {
  xbox: 'Xbox Wireless Controller (STANDARD GAMEPAD Vendor: 045e Product: 0b13)',
  ps: 'DualSense Wireless Controller (STANDARD GAMEPAD Vendor: 054c Product: 0ce6)'
};

// petit compteur de vérifications ; finish() ferme Chrome et rend le code de sortie
export function checker(name) {
  let failures = 0; const t0 = Date.now();
  return {
    check(label, ok, info = '') { console.log(`${ok ? 'OK   ' : 'ÉCHEC'} ${label}${info ? ' — ' + info : ''}`); if (!ok) failures++; },
    fail(label) { console.log('ÉCHEC ' + label); failures++; },
    async finish(browser) {
      await browser?.close();
      console.log(`${name} : ${failures ? failures + ' échec(s)' : 'tout passe'} (${((Date.now() - t0) / 1000).toFixed(1)} s)`);
      process.exit(failures ? 1 : 0);
    }
  };
}

// ouvre dist/index.html avec les paramètres donnés ; pad = 'xbox' | 'ps' installe une manette simulée (window.__pad)
export async function launch(T, { query = 'debug=1', pad = null } = {}) {
  // Chrome installé par défaut ; CHROME_PATH=<binaire> pour un autre Chromium (conteneur, CI sans Chrome)
  // S3K_NOGPU=1 : rendu logiciel (SwiftShader), comme la CI sans carte graphique, pour reproduire ses lenteurs
  const exe = process.env.CHROME_PATH, args = process.env.S3K_NOGPU ? ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] : [];
  const browser = await chromium.launch({ ...(exe ? { executablePath: exe } : { channel: process.env.CHROME_CHANNEL || 'chrome' }), headless: true, args });
  const page = await browser.newPage();
  // ?catchup=1 sur toutes les pages : le temps de jeu suit le temps réel même à quelques images/s (CI sans GPU),
  // les attentes des tests (en ms réelles) gardent leur sens
  const goto = page.goto.bind(page);
  page.goto = (url, opts) => goto(/[?&]catchup=/.test(url) ? url : url + (url.includes('?') ? '&' : '?') + 'catchup=1', opts);
  page.on('pageerror', e => T.fail('erreur de page : ' + e.message));
  // toute erreur dans la console du jeu fait échouer le test (sauf polices Google bloquées hors ligne)
  page.on('console', m => { if (m.type() === 'error' && !/fonts\.(googleapis|gstatic)|ERR_INTERNET_DISCONNECTED|net::ERR/.test(m.text())) T.fail('console : ' + m.text()); });
  if (pad) await page.addInitScript(id => {
    window.__pad = { id, index: 0, connected: true, mapping: 'standard', timestamp: 0,
      buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })), axes: [0, 0, 0, 0] };
    navigator.getGamepads = () => [window.__pad.connected ? window.__pad : null];
  }, PADS[pad]);
  await page.goto(pathToFileURL(resolve('dist/index.html')).href + '?' + query);
  await page.waitForFunction(() => window.S3K?.world && window.S3K.player, null, { timeout: 30000 });
  return { browser, page, h: helpers(page) };
}

export function helpers(page) {
  const wait = ms => page.waitForTimeout(ms);
  // deux images du jeu (sa boucle lit la manette au début de chaque image). Une touche qui recharge la page
  // (nouvelle partie) détruit le contexte pendant l'attente : ce n'est pas une erreur
  const frames = () => page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))).catch(() => {});
  const h = {
    wait, frames,
    // état résumé du jeu
    state: () => page.evaluate(() => { const g = window.S3K, p = g.player; return {
      mode: g.mode, x: p.x, z: p.z, st: p.stateName, dialog: g.dialog.active, hp: p.hp,
      room: document.querySelector('#room')?.textContent || '', caption: document.querySelector('#caption')?.textContent || '' }; }),
    run: (fn, arg) => page.evaluate(fn, arg), // exécuter du code dans la page (accès à window.S3K)
    // touche : une image avant (le jeu a vu la dernière téléportation) et une après (il a traité l'appui) ;
    // sans GPU (CI), le jeu tourne à quelques images/s et 80 ms ne suffisent pas
    key: async (code, ms = 80) => { await frames(); await page.keyboard.down(code); await wait(ms); await page.keyboard.up(code); await wait(80); await frames(); },
    // bouton de la manette simulée (indice de la disposition standard). La manette est lue une fois par image :
    // on attend une image après l'appui et après le relâché, sinon un appui court tombe entre deux images (CI sans GPU)
    btn: async (i, ms = 120) => {
      await page.evaluate(i => { const b = window.__pad.buttons[i]; b.pressed = true; b.value = 1; }, i); await wait(ms); await frames();
      await page.evaluate(i => { const b = window.__pad.buttons[i]; b.pressed = false; b.value = 0; }, i); await wait(120); await frames();
    },
    // passe les dialogues ouverts (Entrée, ou A si une manette simulée est branchée)
    skipDialogs: async (viaPad = false) => {
      for (let i = 0; i < 60 && (await h.state()).dialog; i++) viaPad ? await h.btn(0) : await h.key('Enter');
    },
    // ouverture → titre → jeu
    start: async (viaPad = false) => {
      for (let i = 0; i < 2; i++) viaPad ? await h.btn(0) : await h.key('Enter');
      await h.skipDialogs(viaPad);
    },
    // debug F2 : salle suivante (points de passage du layout)
    warp: async () => { await h.key('F2'); await wait(250); await h.skipDialogs(); },
    // F2 jusqu'au point de passage `id` (les scripts remettent chaque salle en état au passage) ;
    // ajouter une salle au layout ne casse donc pas les tests qui visent une salle par son nom
    warpTo: async id => {
      const cur = () => page.evaluate(() => { const g = window.S3K; return g.level.layout.warps?.[g.debugWarp ?? -1]?.id; });
      for (let i = 0; i < 40; i++) { if (await cur() === id) return true; await h.warp(); }
      throw new Error(`warpTo : point de passage « ${id} » introuvable`);
    },
    // chemin à pied de a { x, z } à b, d'après les collisions du jeu (murs, eau, portes fermées, obstacles) :
    // parcours d'une grille de 0,5 m avec le rayon du joueur, dans le cadre des sols du niveau
    reachable: (a, b) => page.evaluate(([a, b]) => {
      const g = window.S3K, C = g.collision, R = g.player.r * 0.9, S = 0.5, fl = g.level.layout.floors.map(f => f.rect);
      const X0 = Math.min(...fl.map(r => Math.min(r[0], r[1]))) - 1, X1 = Math.max(...fl.map(r => Math.max(r[0], r[1]))) + 1;
      const Z0 = Math.min(...fl.map(r => Math.min(r[2], r[3]))) - 1, Z1 = Math.max(...fl.map(r => Math.max(r[2], r[3]))) + 1;
      const nx = Math.ceil((X1 - X0) / S), nz = Math.ceil((Z1 - Z0) / S), seen = new Uint8Array(nx * nz);
      const free = (x, z) => !C.boxes.some(w => w.on && x > w.x0 - R && x < w.x1 + R && z > w.z0 - R && z < w.z1 + R)
        && !C.circles.some(c => c.on && Math.hypot(x - c.x, z - c.z) < c.r + R);
      const cell = p => [Math.round((p.x - X0) / S), Math.round((p.z - Z0) / S)], [bi, bj] = cell(b);
      const q = [cell(a)];
      while (q.length) {
        const [i, j] = q.pop();
        if (i < 0 || j < 0 || i >= nx || j >= nz || seen[i + j * nx]) continue;
        seen[i + j * nx] = 1;
        if (Math.abs(i - bi) <= 1 && Math.abs(j - bj) <= 1) return true;
        if (!free(X0 + i * S, Z0 + j * S)) continue;
        q.push([i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]);
      }
      return false;
    }, [a, b]),
    // attend une condition évaluée dans la page (fonction sans argument), jusqu'à ms
    until: (fn, ms = 20000) => page.waitForFunction(fn, null, { timeout: ms, polling: 100 }).then(() => true, () => false),
    // l'Ultra ne perd plus de vie (les tests de boss ne testent pas la survie)
    god: () => page.evaluate(() => { clearInterval(window.__god); window.__god = setInterval(() => { const p = window.S3K.player; p.hp = p.maxHp; }, 50); })
  };
  return h;
}
