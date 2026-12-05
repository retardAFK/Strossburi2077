// Parcours du niveau 5 (le Baggersee, le lac, au coucher de soleil) : arrivée au tram, décor toon, bords et rives fermés ;
// la nage (jauge, pas d'attaque, la tasse bue → dernier appui), la ligne « Zone Premium » (plongée courte), les drones-bouées ;
// la plage (2 vagues de Sauveteurs Premium → plage libérée, lumière orange, écharpe 1) ; le radeau (2 Sauveteurs, borne →
// Lake Pass) ; la grille du parvis → entrée A (sauvegarde) ; la grille arrachée au gaffe-grappin → la conduite → entrée B, et
// le niveau 6 commence à la réserve ; la gravière (écharpe 2, poches d'air, sortie à la forêt) ; l'Arbre Premium (écharpe 3) ;
// la barrière (boucle) ; la grille de service ; l'arbre creux → entrée C. Puis F2 partout.
import { launch, checker } from './helpers.mjs';

const T = checker('baggersee-abords');
const { browser, page, h } = await launch(T, { query: 'debug=1&level=baggersee-abords&seed=1' });
const tp = (x, z, face = 0) => h.run(([x, z, face]) => { const p = window.S3K.player; Object.assign(p, { x, z, face, vx: 0, vz: 0 }); p.sync(); }, [x, z, face]);
const blocked = (x, z, overWater = false) => h.run(([x, z, o]) => window.S3K.collision.resolve({ x, z, overWater: o }, 0.4), [x, z, overWater]);
const save = () => h.run(() => JSON.parse(localStorage.getItem('s3k.save') || 'null'));
const player = () => h.run(() => { const p = window.S3K.player; return { x: p.x, z: p.z, y: p.y, swimming: !!p.swimming, underwater: !!p.underwater, st: p.stateName }; });
const swim = (fn, arg) => h.run(([f, a]) => { const s = window.S3K.entities.find(e => e.dives && e.surfaces); return new Function('s', 'a', f)(s, a); }, [fn, arg]);
const sky = () => h.run(() => window.S3K.renderer.scene.background.getHexString());
const door = id => h.run(id => window.S3K.world.doors[id].open, id);
const alive = g => h.run(g => window.S3K.entities.filter(e => e.group === g && e.alive).length, g);
// élimine un groupe (pas F3 : les drones-bouées du lac doivent rester)
const kill = g => h.run(g => { for (const e of window.S3K.entities) if (e.group === g && e.alive) e.takeHit(99, 0, 1, 5, null); }, g);
const restart = async (query = 'debug=1&level=baggersee-abords&seed=1') => {
  await page.goto(page.url().split('?')[0] + '?' + query);
  await page.waitForFunction(() => window.S3K?.player, null, { timeout: 30000 });
  // titre puis ouverture : {ok} jusqu'à ce que le jeu démarre (la page vient d'être chargée, le premier appui peut se perdre)
  for (let i = 0; i < 8 && await h.run(() => window.S3K.mode) !== 'play'; i++) { await h.key('Enter'); await h.wait(150); }
  await h.god(); await h.skipDialogs();
  if (!(await h.until(() => window.S3K.mode === 'play' && !window.S3K.dialog.active, 4000))) console.log('relance : ' + JSON.stringify(await h.state()));
};

await h.start(); await h.god(); await h.skipDialogs();
await h.run(() => { window.__ech = []; window.__hits = 0; window.__pass = false; const g = window.S3K; g.events.on('lac:pass', () => { window.__pass = true; });
  g.events.on('echarpe:trouvee', id => window.__ech.push(id)); g.events.on('hit', e => { if (e === g.player) window.__hits++; }); });
T.check('départ : arrêt de tram Baggersee', (await h.state()).room.includes('BAGGERSEE'));
T.check('objets des niveaux précédents donnés (bretzel, arc, gaffe)', await h.run(() => ['boomerang', 'arc', 'gaffe'].every(i => window.S3K.inventory.has(i))));
T.check('décor toon : avenue, tram, voitures, arbres en .glb ; pas de bloc gris étiqueté', await h.run(() => {
  const g = window.S3K, L = g.level.layout;
  return ['ma_avenue', 'ma_tram', 'ma_arbre', 'prh_bitte'].every(m => g.assets.protos[m]) && !L.labels?.length && L.blocks.every(b => !b.label);
}));
T.check('bords fermés (avenue, Canardière, forêt, bord est)', await blocked(-63, 0) && await blocked(0, -62.5) && await blocked(0, 50.5) && await blocked(60.5, 0));
T.check('rives : garde-corps au nord, le long du parc et au sud', await blocked(5, -50) && await blocked(-10.1, -30) && await blocked(10, 14.1));
T.check('le lac arrête les sbires à pied, pas l\'Ultra', await blocked(0, -20) && !(await blocked(0, -20, true)));
T.check('ligne « Zone Premium » : on ne la traverse pas à la nage', await blocked(28, -30, true));
T.check('3 drones-bouées péage sur le lac', await h.run(() => window.S3K.entities.filter(e => e.overWater && e.isEnemy && e.alive).length) === 3);

// la grille du parvis, sans Lake Pass
await tp(-37, 4, 0); await h.wait(200); await tp(-35.5, 4, 0); await h.wait(300); await h.skipDialogs();
T.check('parvis : grille fermée sans Lake Pass', !(await door('entree')) && (await h.state()).mode === 'play');

// la plage : deux vagues de Sauveteurs Premium, puis la plage libérée
const sky0 = await sky();
await tp(30, -56, 0); await h.wait(300); await h.skipDialogs(); await h.wait(300);
T.check('plage : 1re vague, 3 Sauveteurs Premium', await alive('plage1') === 3);
T.check('Sauveteur Premium : la bouée-lasso attire l\'Ultra', await h.run(() => {
  const g = window.S3K, s = g.entities.find(e => e.group === 'plage1' && e.alive), p = g.player;
  const d0 = Math.hypot(p.x - s.x, p.z - s.z); s.faceTo(p.x, p.z); s.shoot();
  const b = g.entities[g.entities.length - 1]; Object.assign(b, { x: p.x - b.fx * 0.5, z: p.z - b.fz * 0.5 }); p.inv = 0;
  b.update(0.016); for (let i = 0; i < 10; i++) p.update(0.016);
  return Math.hypot(p.x - s.x, p.z - s.z) < d0 - 1;
}));
await kill('plage1'); await h.wait(1500); await h.skipDialogs(); await h.wait(300);
T.check('plage : 2e vague', await alive('plage2') === 3);
await kill('plage2'); await h.wait(1500); await h.skipDialogs(); await h.wait(3000);
T.check('plage libérée : les baigneurs reviennent', await h.run(() => window.S3K.entities.some(e => e.id === 'baigneuse' && e.obj.visible)));
T.check('plage libérée : la lumière passe à l\'orange', (await sky()) !== sky0, `${sky0} → ${await sky()}`);
await tp(50.7, -40.6); await h.wait(300);
T.check('écharpe 1 au filet de volley', await h.run(() => window.__ech.includes('lac-plage')));

// la nage
await tp(36, -38, Math.PI); await h.wait(300); await h.skipDialogs(); await tp(31, -42, Math.PI); await h.wait(400);
let p = await player();
T.check('dans l\'eau : l\'Ultra nage (il s\'enfonce)', p.swimming && p.y < -0.5, JSON.stringify(p));
T.check('jauge d\'endurance affichée', await h.run(() => getComputedStyle(document.getElementById('gauge')).display === 'block'));
await h.key('KeyJ'); await h.wait(100);
T.check('pas d\'attaque dans l\'eau', (await player()).st !== 'attack');
T.check('le gaffe-grappin marche dans l\'eau (le reste non)', await h.run(() => {
  const inv = window.S3K.inventory; inv.equip('arc'); const arc = inv.equipped; let used = false; const u = arc.use; arc.use = () => { used = true; }; inv.use(); arc.use = u;
  inv.equip('gaffe'); return !used;
}));
const hits0 = await h.run(() => window.__hits);
await swim('s.stamina = 0.02;'); await h.wait(1200);
p = await player();
T.check('endurance à zéro : il boit la tasse, retour au dernier appui (ponton), ½ bretzel', !p.swimming && p.x > 33.5 && await h.run(() => window.__hits) > hits0, JSON.stringify(p));

// la ligne « Zone Premium » : plongée courte dessous
await tp(29.6, -30, Math.PI); await h.wait(300); await h.skipDialogs(); await swim('s.stamina = 1;');
await h.key('Space'); await h.wait(900); await h.skipDialogs();
p = await player();
T.check('ligne « Zone Premium » : {roll} sur les bulles → de l\'autre côté', p.x < 27.5 && p.swimming, JSON.stringify(p));

// drone-bouée : il fonce sur un nageur ; 2 flèches l'abattent
const hits1 = await h.run(() => window.__hits);
await swim('s.stamina = 1;');
await h.run(() => { const d = window.S3K.entities.find(e => e.overWater && e.isEnemy && e.x < 12 && e.z < -10); Object.assign(window.S3K.player, { x: d.x + 3, z: d.z, inv: 0 }); });
await h.wait(2500);
T.check('drone-bouée : il fonce sur l\'Ultra qui nage', await h.run(() => window.__hits) > hits1);
T.check('drone-bouée : 2 flèches l\'abattent', await h.run(() => {
  const d = window.S3K.entities.find(e => e.overWater && e.isEnemy && e.alive); d.inv = 0; d.takeHit(1, 1, 0, 1, null); d.inv = 0; d.takeHit(1, 1, 0, 1, null); return !d.alive;
}));

// le radeau : deux Sauveteurs Premium, puis la borne à bracelets → Lake Pass
await tp(15, -21, Math.PI); await h.wait(300); await h.skipDialogs(); await h.wait(300);
T.check('radeau « Lake Lounge » : 2 Sauveteurs Premium', await alive('radeau') === 2);
await kill('radeau'); await h.wait(1500); await h.skipDialogs();
T.check('radeau vidé : la borne à bracelets apparaît', await h.run(() => window.S3K.entities.some(e => e.isTerminal && e.alive)));
await tp(17.6, -22.3, -Math.PI / 2); await h.wait(200); await h.key('KeyE'); await h.wait(400); await h.skipDialogs();
T.check('borne piratée : Lake Pass', await h.run(() => window.__pass));
// entrée A : la grille du parvis s'ouvre avec le Lake Pass
await tp(-37, 4, 0); await h.wait(200); await tp(-35.5, 4, 0); await h.wait(300); await h.skipDialogs();
T.check('Lake Pass : la grille de l\'entrée principale s\'ouvre', await door('entree'));
T.check('entrée A → fin du niveau 5', await h.until(() => window.S3K.mode === 'end', 6000));
T.check('sauvegarde : niveau 6, entrée A', (await save())?.level === 'baggersee' && (await save())?.entry === 'A', JSON.stringify(await save()));

// entrée B : le quai des pompes (à la nage), la vieille grille au gaffe-grappin, la conduite
await restart();
await h.run(() => { window.__ech = []; window.S3K.events.on('echarpe:trouvee', id => window.__ech.push(id)); });
await tp(-6, 2, 0); await h.wait(300); await h.skipDialogs();
T.check('quai des pompes', (await h.state()).room.includes('POMPES'));
T.check('grille de service fermée', !(await door('service')) && await blocked(-12, -14));
await h.run(() => window.S3K.inventory.equip('gaffe')); await h.key('KeyF'); await h.wait(1500); await h.skipDialogs();
T.check('gaffe-grappin : la vieille grille est arrachée, la conduite s\'ouvre', await swim('return s.spot("conduite").on'));
await tp(1.5, 2, 0); await h.wait(300); await h.key('Space'); await h.wait(900); await h.skipDialogs();
p = await player();
T.check('plongée : la vieille conduite (sous l\'eau, jauge d\'air, voile bleu)', p.underwater && (await h.state()).room.includes('CONDUITE') &&
  await h.run(() => document.getElementById('tint').style.opacity === '1'), JSON.stringify(p));
await swim('s.air = 0.5;'); await tp(403, 47); await h.wait(600);
T.check('poche d\'air : la jauge d\'air remonte', await swim('return s.air > 0.5'));
await tp(403, 61.5, -Math.PI / 2); await h.wait(200); await h.key('Space');
T.check('au bout de la conduite → fin du niveau 5, entrée B', await h.until(() => window.S3K.mode === 'end', 6000) && (await save())?.entry === 'B', JSON.stringify(await save()));
// le niveau 6 reprend la sauvegarde : l'Ultra arrive au quai de livraison (la réserve)
await page.goto(page.url().split('?')[0] + '?debug=1&seed=1');
await page.waitForFunction(() => window.S3K?.player, null, { timeout: 30000 });
await h.start(); await h.skipDialogs();
const pb = await h.state();
T.check('niveau 6 : arrivée B, au quai de livraison', Math.hypot(pb.x - 8.2, pb.z + 97) < 1.5, `${pb.x.toFixed(1)}, ${pb.z.toFixed(1)}`);
await h.run(() => localStorage.removeItem('s3k.save'));

// la gravière, l'Arbre Premium, la barrière, la grille de service, l'arbre creux (entrée C)
await restart();
await h.run(() => { window.__ech = []; window.S3K.events.on('echarpe:trouvee', id => window.__ech.push(id)); });
await tp(36, -13, Math.PI); await h.wait(200); await tp(34, -13, Math.PI); await h.wait(300); await h.key('Space'); await h.wait(900); await h.skipDialogs();
T.check('spot au large de la plage → la vieille gravière', (await player()).underwater && (await h.state()).room.includes('GRAVIÈRE'));
await tp(426.6, -24); await h.wait(300);
T.check('écharpe 2 dans le godet de drague', await h.run(() => window.__ech.includes('lac-graviere')));
await tp(410, -18); await swim('s.air = 0.01;'); await h.wait(1200); await h.skipDialogs();
p = await player();
T.check('sans air : retour au spot de plongée', !p.underwater && Math.hypot(p.x - 34, p.z + 13) < 1.5, JSON.stringify(p));
await h.key('Space'); await h.wait(900); await h.skipDialogs();
await tp(440, 0, 0); await h.wait(200); await h.key('Space'); await h.wait(900); await h.skipDialogs();
p = await player();
T.check('remontée : à l\'orée de la forêt (raccourci)', !p.underwater && p.z > 14.3 && (await h.state()).room.includes('FORÊT'), JSON.stringify(p));
await tp(30, 28.4, -Math.PI / 2); await h.wait(200); await h.key('KeyF'); await h.wait(1500); await h.skipDialogs();
T.check('Arbre Premium arraché au gaffe-grappin', await h.run(() => window.S3K.entities.find(e => e.id === 'arbrePremium').z < 30.5));
await tp(30, 33.6); await h.wait(300);
T.check('écharpe 3 sur la vraie souche', await h.run(() => window.__ech.includes('lac-foret')));
T.check('3 Élagueurs BlingCo dans la forêt', await alive('foret') === 3);
T.check('barrière du chemin sud fermée', !(await door('barriere')) && await blocked(-36, 28));
await tp(-33.5, 30.4, Math.PI); await h.wait(200); await h.key('KeyE'); await h.wait(400); await h.skipDialogs();
T.check('levier côté forêt → barrière ouverte (boucle vers le parking)', await door('barriere') && !(await blocked(-36, 28)));
await tp(-11, -11.4, Math.PI / 2); await h.wait(300); await h.skipDialogs(); await h.key('KeyE'); await h.wait(400); await h.skipDialogs();
T.check('levier du quai → grille de service ouverte (raccourci)', await door('service'));
await tp(32, 29.6, -Math.PI / 2); await h.wait(300); await h.skipDialogs(); await h.key('KeyE'); await h.wait(400); await h.skipDialogs();
T.check('arbre creux ({use}) → la gaine technique → fin du niveau 5, entrée C', await h.until(() => window.S3K.mode === 'end', 6000) && (await save())?.entry === 'C', JSON.stringify(await save()));
await h.run(() => localStorage.removeItem('s3k.save'));

// F2 partout
await restart();
const rooms = [];
for (let i = 0; i < 7; i++) { await h.warp(); await h.wait(300); await h.skipDialogs(); rooms.push((await h.state()).room); }
T.check('F2 : tram, plage, lac, radeau, quai, forêt, gravière',
  ['BAGGERSEE', 'PLAGE', 'LE LAC', 'RADEAU', 'POMPES', 'FORÊT', 'GRAVIÈRE'].every(r => rooms.some(x => x.includes(r))), rooms.join(' | '));
await T.finish(browser);
