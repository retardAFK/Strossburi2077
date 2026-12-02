// Épée de satin (docs/designs/epee-satin.md) :
//  - bac à sable : l'Ultra l'a dès le départ, en main ; dans le dos pendant la visée à l'arc ;
//    combo de 3 coups (traînée), {attack} maintenu après un coup = charge, relâché = tourbillon qui touche tout autour,
//    relâché trop tôt = rien ; bouton tactile ÉCHARPE → ÉPÉE ;
//  - niveau 1 : pas d'épée au départ, le coffre du péage donne le bretzel puis la transformation (cinématique) ;
//  - niveaux suivants lancés seuls : l'épée est là.
import { launch, checker } from './helpers.mjs';

const T = checker('epee-satin');
const swordState = () => ({ has: !!window.S3K.player.sword, where: window.S3K.player.sword?.where || null,
  parent: window.S3K.player.sword?.model?.parent?.name || null, st: window.S3K.player.stateName });

// 1. bac à sable, à la manette (LB = viser)
{
  const { browser, page, h } = await launch(T, { query: 'level=bac-a-sable&debug=1&seed=1', pad: 'xbox' });
  const place = (x, z, face) => h.run(([x, z, face]) => { const g = window.S3K, p = g.player;
    Object.assign(p, { x, z, face, vx: 0, vz: 0, target: null }); g.camera.snapBehind(face); }, [x, z, face]);
  const hits = id => h.run(id => window.S3K.entities.find(e => e.id === id).hits, id);
  await h.start();
  let s = await h.run(swordState);
  T.check('bac à sable : épée de satin au départ, en main', s.has && s.where === 'hand' && /hand/.test(s.parent), JSON.stringify(s));
  T.check('modèle epee_satin chargé, avec pointe et traîne', await h.run(() => { const J = window.S3K.player.sword.J; return !!(J.tip && J.tail); }));

  // visée à l'arc (LB maintenu) : l'épée passe dans le dos
  await h.run(() => { const b = window.__pad.buttons[4]; b.pressed = true; b.value = 1; }); await h.wait(300);
  s = await h.run(swordState);
  T.check('visée à l\'arc : épée dans le dos', s.where === 'back' && /torso/.test(s.parent), JSON.stringify(s));
  await h.run(() => { const b = window.__pad.buttons[4]; b.pressed = false; b.value = 0; }); await h.wait(300);
  T.check('fin de visée : épée en main', (await h.run(swordState)).where === 'hand');

  // combo de 3 coups sur le mannequin proche (-6, -10), face à lui (face = π/2 : vers -z) ; traînée visible pendant un coup
  await place(-6, -8, Math.PI / 2); await h.wait(100);
  const h0 = await hits('proche');
  await page.keyboard.down('KeyJ'); await h.wait(60); await page.keyboard.up('KeyJ');
  await h.wait(90);
  T.check('coup d\'épée : la traînée suit la pointe', await h.run(() => window.S3K.player.sword.trail.mesh.visible));
  await h.key('KeyJ', 40); await h.wait(120); await h.key('KeyJ', 40); await h.wait(1000);
  T.check('combo de 3 coups : 3 touches', (await hits('proche')) - h0 >= 3, `${(await hits('proche')) - h0} touche(s)`);
  T.check('traînée effacée après le combo', !(await h.run(() => window.S3K.player.sword.trail.mesh.visible)));

  // charge relâchée trop tôt : rien
  await place(0, 0, Math.PI / 2); await h.wait(100);
  await page.keyboard.down('KeyJ'); await h.wait(450);
  T.check('{attack} maintenu après un coup : charge', (await h.run(swordState)).st === 'charge');
  await page.keyboard.up('KeyJ'); await h.wait(80);
  T.check('relâché trop tôt : pas de tourbillon', (await h.run(swordState)).st !== 'spin');
  await h.wait(400);

  // tourbillon : deux mannequins de part et d'autre, l'un devant, l'autre derrière
  await h.run(() => { const g = window.S3K, a = g.entities.find(e => e.id === 'loin'), b = g.entities.find(e => e.id === 'fosse');
    Object.assign(a, { x: 0, z: -2.2, x0: 0, z0: -2.2 }); Object.assign(b, { x: 0, z: 2.2, x0: 0, z0: 2.2 }); });
  await page.keyboard.down('KeyJ'); await h.wait(1300); // le 1er coup touche celui de devant : on compte après
  T.check('charge complète : lame chargée', await h.run(() => window.S3K.player.charged === true && window.S3K.player.sword.glow > 0.5));
  const a0 = await hits('loin'), b0 = await hits('fosse');
  await page.keyboard.up('KeyJ'); await h.wait(60);
  T.check('relâché : tourbillon', (await h.run(swordState)).st === 'spin');
  await h.wait(600);
  T.check('tourbillon : touche devant et derrière', (await hits('loin')) > a0 && (await hits('fosse')) > b0,
    `${(await hits('loin')) - a0} / ${(await hits('fosse')) - b0}`);
  T.check('après le tourbillon : retour en garde', (await h.run(swordState)).st === 'idle');
  await browser.close();
}

// 2. tactile : le bouton ÉCHARPE devient ÉPÉE
{
  const { browser, h } = await launch(T, { query: 'level=bac-a-sable&debug=1&touch=1&install=0' });
  T.check('tactile : bouton ÉPÉE', await h.run(() => document.querySelector('.t-attack span')?.textContent) === 'ÉPÉE');
  await browser.close();
}

// 3. niveau 1 : pas d'épée au départ ; le coffre du péage → bretzel puis transformation
{
  const { browser, h } = await launch(T, { query: 'level=petite-france&debug=1&seed=1' });
  await h.start();
  T.check('niveau 1 : pas d\'épée au départ', !(await h.run(swordState)).has);
  await h.warpTo('salle3-coffre');
  await h.run(() => { const g = window.S3K; g.events.on('player:sword', () => { window.__sword = (window.__sword || 0) + 1; }); });
  await h.run(() => { const g = window.S3K, c = g.entities.find(e => e.isChest); Object.assign(g.player, { x: c.x + c.fx * 1.5, z: c.z + c.fz * 1.5 }); });
  await h.wait(250); await h.key('KeyE'); await h.wait(300);
  T.check('coffre : bretzel-boomerang', await h.run(() => window.S3K.inventory.has('boomerang')));
  await h.skipDialogs();
  T.check('transformation : cinématique', (await h.state()).mode === 'cutscene');
  T.check('transformation : l\'épée apparaît pendant la cinématique', await h.until(() => !!window.S3K.player.sword, 8000));
  T.check('fin de la cinématique', await h.until(() => window.S3K.mode === 'play', 8000));
  T.check('événement player:sword émis une fois', await h.run(() => window.__sword) === 1);
  await h.skipDialogs();
  T.check('puis le Videur-Maître d\'hôtel entre', await h.until(() => window.S3K.entities.some(e => e.constructor.name === 'VideurMaitreHotel'), 4000));
  T.check('épée en main', (await h.run(swordState)).where === 'hand');
  await browser.close();
}

// 4. un niveau suivant lancé seul : l'épée est là
{
  const { browser, h } = await launch(T, { query: 'level=meinau-abords&debug=1' });
  T.check('abords de la Meinau : épée de satin au départ', (await h.run(swordState)).has);
  await browser.close();
}

await T.finish();
