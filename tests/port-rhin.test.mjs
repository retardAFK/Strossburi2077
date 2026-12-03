// Parcours du niveau 4 (Port du Rhin, 2026) avec de vrais lancers de gaffe-grappin : agents du quai (pancartes VENDU),
// palissade, moulin (gaffe confié, anneau au-dessus du bief, caisse tirée), puis l'exploration autour du bassin
// (carrefour, péniche des mariniers au grappin, pile VENDU, dédale de conteneurs vers le quai d'en face, passerelle levante),
// conteneur tiré, traversée du canal par les grues, chantier et boss, fin du niveau. Puis les points F2 d'un bout à l'autre.
// Les chemins à pied sont vérifiés sur les collisions du jeu (h.reachable).
import { launch, checker } from './helpers.mjs';

const T = checker('port-rhin');
const { browser, page, h } = await launch(T, { query: 'debug=1&level=port-rhin&seed=1' });
const tp = (x, z, face = Math.PI / 2) => h.run(([x, z, face]) => { const p = window.S3K.player; Object.assign(p, { x, z, face, vx: 0, vz: 0 }); p.sync(); }, [x, z, face]);
const pos = () => h.run(() => { const p = window.S3K.player; return { x: +p.x.toFixed(1), z: +p.z.toFixed(1), st: p.stateName }; });
const P = (x, z) => ({ x, z }), walk = (a, b) => h.reachable(a, b);
const ent = id => h.run(id => { const e = window.S3K.entities.find(e => e.id === id); return e && { x: e.x, z: e.z }; }, id);
// vrai lancer de grappin vers l'entité choisie (verrouillée), puis attente du retour du crochet
const grapple = async filter => {
  await h.run(f => { const g = window.S3K; g.inventory.equip('gaffe'); g.player.target = g.entities.find(e => new Function('e', 'return ' + f)(e)); }, filter);
  await h.until(() => window.S3K.inventory.items.gaffe.ready, 3000);
  await h.key('KeyF');
  await h.until(() => !window.S3K.inventory.items.gaffe.hook && !window.S3K.inventory.items.gaffe.zip, 4000); await h.wait(200);
};
const agents = () => h.run(() => window.S3K.entities.filter(e => e.constructor.name === 'AgentImmo' && e.alive).length);

await h.start(); await h.god();
await h.run(() => { window.__ech = []; window.S3K.events.on('echarpe:trouvee', id => window.__ech.push(id)); });
T.check('départ : le quai', (await h.state()).room.includes('QUAI'));
T.check('objets des niveaux 1 et 2 donnés (niveau lancé seul)', await h.run(() => window.S3K.inventory.has('boomerang') && window.S3K.inventory.has('arc')));
T.check('sans grappin : la péniche des mariniers et le quai est hors d\'atteinte à pied',
  !(await walk(P(0, -8), P(10, -12))) && !(await walk(P(0, -8), P(20, -20))));
await tp(-1, -2); await h.wait(300); await h.skipDialogs();
T.check('2 agents immobiliers', await agents() === 2);
T.check('pancarte VENDU plantée sur l\'Ultra quand un agent le touche', await h.run(() => {
  const g = window.S3K, a = g.entities.find(e => e.constructor.name === 'AgentImmo'), p = g.player; p.inv = 0;
  p.takeHit(0, 0, 1, 0, a); return g.entities.some(e => e.isPancarte && e.onPlayer);
}));
await h.key('F3'); await h.wait(1500);
T.check('vague 2 du quai', await agents() === 3);
await h.key('F3'); await h.wait(1200); await h.skipDialogs();
T.check('quai vidé → la palissade tombe', await h.run(() => window.S3K.world.doors.palissade.open));

await tp(-1, -28); await h.wait(400); await h.skipDialogs(); await h.wait(300); await h.skipDialogs();
T.check('moulin : gaffe-grappin confié', await h.run(() => window.S3K.inventory.equipped?.id === 'gaffe'));
await tp(-1, -34.5);
await grapple("e.isAnchor && e.id === 'bief'"); await h.skipDialogs();
let p = await pos();
T.check('anneau du bief : l\'Ultra est tiré de l\'autre côté', p.z < -40 && p.st === 'idle', JSON.stringify(p));
await tp(-1, -45);
await grapple("e.id === 'caisse'"); await h.wait(600);
T.check('caisse tirée au grappin : la sortie est libre', (await ent('caisse')).z > -48.5 && await walk(P(-1, -45), P(-1, -56)));

// le bassin : carrefour
await tp(-1, -55.5); await h.wait(300); await h.skipDialogs();
T.check('bassin : le carrefour', (await h.state()).room.includes('BASSIN'));
T.check('bassin : quai est, dédale et arrivée de la passerelle à pied',
  await walk(P(-1, -56), P(20, -20)) && await walk(P(-1, -56), P(19, -66)) && await walk(P(-1, -56), P(10.5, -62)));
T.check('bassin : les péniches derrière le conteneur, le quai d\'en face derrière la passerelle levée',
  !(await walk(P(-1, -56), P(-6, -63))) && !(await walk(P(10.5, -62), P(10.5, -88))));

// quai est et péniche des mariniers (au grappin, par le mât ; on en repart par les bollards)
await tp(20, -48, -Math.PI / 2); await h.wait(300); await h.skipDialogs();
T.check('quai est', (await h.state()).room.includes('QUAI EST'));
await tp(16.5, -9, Math.PI);
await grapple("e.isAnchor && e.id === 'peniche'"); await h.skipDialogs();
p = await pos();
T.check('mât de la péniche : l\'Ultra monte à bord', p.x > 8 && p.x < 12 && p.z < -5 && p.z > -19, JSON.stringify(p));
T.check('péniche : l\'écharpe et le soin sont sur le pont', await walk(P(p.x, p.z), P(9.2, -6.2)) && await walk(P(p.x, p.z), P(11, -6.4)));
await tp(9.2, -6.4); await h.wait(400);
await tp(10, -12); await grapple("e.isAnchor && e.id === 'quaiOuest'"); await h.skipDialogs();
p = await pos();
T.check('bollard du quai ouest : retour au quai de départ', p.x < 4 && p.x > -6, JSON.stringify(p));
await tp(3, -9); await grapple("e.isAnchor && e.id === 'peniche'"); await h.skipDialogs();
await tp(10, -12); await grapple("e.isAnchor && e.id === 'quaiEst'"); await h.skipDialogs();
p = await pos();
T.check('bollard du quai est : on traverse le bassin', p.x > 15, JSON.stringify(p));

// pile VENDU devant le recoin des entrepôts
T.check('recoin fermé par la pile VENDU', !(await walk(P(21, -32), P(28, -32))));
await tp(20, -32, 0);
await grapple("e.id === 'pileVendu'"); await h.wait(800); await h.skipDialogs();
T.check('pile VENDU tirée : le recoin est ouvert', (await ent('pileVendu')).x < 25 && await walk(P(20, -32), P(28, -32)));
await tp(28, -32); await h.wait(400);

// dédale de conteneurs : 2e route vers le quai d'en face
await tp(19, -65); await h.wait(300); await h.skipDialogs();
T.check('dédale', (await h.state()).room.includes('DÉDALE'));
T.check('dédale : couloir ouest bouché, quai d\'en face hors d\'atteinte', !(await walk(P(15, -70), P(11, -89))));
T.check('dédale : l\'écharpe au fond du couloir est', await walk(P(23, -68), P(23.5, -80.6)));
await tp(23.5, -80.6); await h.wait(400);
await tp(23.5, -78, Math.PI);
await grapple("e.id === 'conteneurDedale'"); await h.wait(800);
T.check('dédale : conteneur tiré, le couloir ouest mène au quai d\'en face', (await ent('conteneurDedale')).x > 18 && await walk(P(15, -70), P(11, -89)));
await tp(11.5, -89.5, Math.PI); await h.wait(400); await h.skipDialogs();
T.check('quai d\'en face par le dédale : agents', await agents() === 2);
await h.key('F3'); await h.wait(1200); await h.skipDialogs();
T.check('quai vidé → herse du chantier ouverte', await h.run(() => window.S3K.world.gates.chantier.open === true));
T.check('les 3 écharpes du niveau ramassées', await h.run(() => window.__ech.length) === 3, await h.run(() => window.__ech.join(',')));

// passerelle levante : levier côté quai d'en face → raccourci vers le bassin
await tp(7.6, -85.2, -Math.PI / 2); await h.wait(300);
await h.key('KeyE'); await h.wait(600); await h.skipDialogs();
T.check('levier : passerelle baissée, retour au bassin à pied', await h.run(() => window.S3K.world.doors.passerelleS.open) && await walk(P(10.5, -88), P(-1, -56)));

// la route des grues : conteneur de la barrière, péniche, péniche, bollard
await tp(-6, -57);
await grapple("e.id === 'conteneur'"); await h.wait(600);
T.check('conteneur tiré : la barrière s\'ouvre', (await ent('conteneur')).z > -57 && await walk(P(-1, -56), P(-6, -63)));
await tp(-6, -63); await h.wait(300); await h.skipDialogs();
for (const id of ['grue1', 'grue2', 'bollard']) { await grapple(`e.isAnchor && e.id === '${id}'`); await h.skipDialogs(); }
p = await pos();
T.check('canal traversé par les grues (péniche, péniche, quai d\'en face)', p.z < -84, JSON.stringify(p));

await tp(0, -97.5); await h.wait(500); await h.skipDialogs();
T.check('chantier : combat contre le Promoteur lancé', await h.run(() => window.S3K.entities.find(e => e.isBoss)?.stateName === 'walk'));
T.check('il largue un préfabriqué', await h.until(() => window.S3K.entities.some(e => e.isPrefab && e.state === 'ground'), 8000));
await grapple("e.isPrefab && e.state === 'ground'");
T.check('préfabriqué renvoyé au grappin → Promoteur sonné', await h.until(() => window.S3K.entities.find(e => e.isBoss).stateName === 'stunned', 3000));
await h.run(() => { const g = window.S3K, b = g.entities.find(e => e.isBoss); while (b.alive) { b.setState('stunned'); b.takeHit(1, 0, 1, 5, g.player); } });
await h.wait(400); await h.skipDialogs(); await h.wait(300); await h.skipDialogs();
T.check('fin du niveau atteinte', await h.until(() => window.S3K.mode === 'end', 5000));

await page.reload(); await page.waitForFunction(() => window.S3K?.player, null, { timeout: 30000 });
await h.start();
const rooms = [];
for (let i = 0; i < 7; i++) { await h.warp(); await h.wait(300); rooms.push((await h.state()).room); }
T.check('F2 : toutes les salles', ['MOULIN', 'BASSIN', 'QUAI EST', 'CONTENEURS ET', 'DÉDALE', 'CHANTIER'].every(r => rooms.some(x => x.includes(r))), rooms.join(' | '));
await T.finish(browser);
