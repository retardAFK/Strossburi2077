// Petite France, la rive ouest (exploration facultative, levels/petite-france/layout-rive.js + rive.js) :
// ouverture depuis le quai A de l'écluse, rue du Bain-aux-Plantes, place Benjamin-Zix (3 sbires), écharpe de la place ;
// cour fermée puis rouverte quand la winstubière est libérée (écharpe) ; borne sur la pile hors de portée de l'écharpe,
// atteinte au bretzel → cave (écharpe) ; grille de la passerelle fermée, le levier du barrage l'ouvre (raccourci) ;
// les portes de l'entrée et du péage se rouvrent après leurs vagues.
import { launch, checker } from './helpers.mjs';

const T = checker('petite-france-rive');
const { browser, h } = await launch(T, { query: 'debug=1&level=petite-france&seed=1' });
const PI = Math.PI;
const tp = (x, z, face = 0) => h.run(([x, z, face]) => { const p = window.S3K.player; Object.assign(p, { x, z, face, vx: 0, vz: 0, target: null }); p.sync(); }, [x, z, face]);
const blocked = (x, z) => h.run(([x, z]) => !!window.S3K.collision.resolve({ x, z }, 0.4), [x, z]);
const room = async () => (await h.state()).room;
const door = id => h.run(id => window.S3K.world.doors[id].open, id);
const alive = g => h.run(g => window.S3K.entities.filter(e => e.group === g && e.alive).length, g);
const found = id => h.run(id => window.__ech.includes(id), id);

await h.start(); await h.god(); await h.skipDialogs();
await h.run(() => { window.__ech = []; window.S3K.events.on('echarpe:trouvee', id => window.__ech.push(id)); });

// quai A → rue : le mur ouest de l'écluse est ouvert
T.check('quai A : ouverture vers la rue du Bain-aux-Plantes', !(await blocked(-8.5, -55)) && await blocked(-8.5, -60));
await tp(-14, -55, PI); await h.wait(300); await h.skipDialogs();
T.check('rue du Bain-aux-Plantes', (await room()).includes('BAIN-AUX-PLANTES'));
T.check('rue : façades fermées des deux côtés', await blocked(-14, -50) && await blocked(-14, -60.5));

// place : la terrasse sous licence se défend
await tp(-24, -55, PI); await h.wait(400); await h.skipDialogs();
T.check('place Benjamin-Zix', (await room()).includes('BENJAMIN-ZIX'));
T.check('place : 3 sbires de la terrasse', await alive('zix') === 3);
await h.key('F3'); await h.wait(500); await h.skipDialogs();
T.check('place : sbires battus', await alive('zix') === 0);
await tp(-34.4, -65.6); await h.wait(300);
T.check('écharpe de la place ramassée', await found('pf-place'));

// cour de la winstub : fermée tant que la winstubière est en cage
T.check('cour fermée (winstubière en cage)', !(await door('cour')) && await blocked(-36.3, -55));
await h.run(() => window.S3K.events.emit('state:eau', 2)); // canal au plus haut : la cage saute (salle 2)
await h.wait(1500); await h.skipDialogs();
T.check('winstubière libérée → cour ouverte', await door('cour') && !(await blocked(-36.3, -55)));
await tp(-39, -54.8); await h.wait(300); await h.skipDialogs();
T.check('cour : écharpe de la winstub ramassée', (await room()).includes('WINSTUB') && await found('pf-cour'));

// bord de l'Ill : deux serveurs remontent la rue ; rambarde, cave et passerelle fermées
await tp(-25.5, -71, PI / 2); await h.wait(300);
T.check("bord de l'Ill : 2 serveurs à la rencontre de l'Ultra", await alive('quaiOuest') === 2);
await h.key('F3'); await h.wait(400); await h.skipDialogs();
await tp(-25.5, -90, PI / 2); await h.wait(300); await h.skipDialogs();
T.check("bord de l'Ill", (await room()).includes("BORD DE L'ILL"));
T.check("rambarde : on ne tombe pas dans l'Ill", await blocked(-21.5, -116));
T.check('cave fermée', !(await door('cave')) && await blocked(-29.3, -122));
T.check('passerelle : grille fermée côté barrage', !(await door('passerelle')) && await blocked(-0.5, -152.7));

// barrage, bretzel en main : portes rouvertes, levier de la passerelle
await h.warpTo('salle4'); await h.skipDialogs(); await h.key('F3'); await h.wait(500); await h.skipDialogs();
T.check('portes rouvertes après les vagues (entrée, péage)', await door('entree') && await door('peage'));
await tp(1.6, -155.9, PI / 2); await h.wait(200); await h.key('KeyE'); await h.wait(400); await h.skipDialogs();
T.check('levier du barrage → passerelle ouverte (raccourci)', await door('passerelle') && !(await blocked(-0.5, -152.7)));

// la borne sur la pile : le bretzel l'atteint depuis le quai → cave
await h.run(() => { const p = window.S3K.player; Object.assign(p, { x: -23, z: -116, target: null }); p.faceTo(-14, -116); p.sync(); });
await h.wait(150); await h.key('KeyF');
T.check('bretzel sur la borne de la pile → cave ouverte', await h.until(() => window.S3K.world.doors.cave.open, 4000));
await h.skipDialogs();
await tp(-32, -122); await h.wait(300); await h.skipDialogs();
T.check('cave : écharpe secrète ramassée', (await room()).includes('CAVE') && await found('pf-cave'));

await T.finish(browser);
