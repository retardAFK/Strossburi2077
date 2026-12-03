// Port du Rhin, exploration autour du bassin (refonte du 03/12/2026, docs/designs/refonte-exploration.md) :
// - le bassin, carrefour à la sortie du moulin : conteneurs (nord), dédale et quai est (est), passerelle levante ;
// - la péniche des mariniers au milieu du bassin : on y monte au grappin (mât), on en repart par les bollards (soin, écharpe) ;
// - le quai est : une pile de pancartes VENDU bouche un recoin des entrepôts (à tirer au grappin → écharpe) ;
// - le dédale de conteneurs : un conteneur à tirer, 2e route vers le quai d'en face (écharpe au fond du couloir est) ;
// - la passerelle levante au-dessus du canal : levier côté quai d'en face, elle ramène au bassin (boucle).
import { Pickup } from '../../entities/props/Pickup.js';
import { TUNING } from '../../data/tuning.js';

const PI = Math.PI;

export function bassin(game, { T, W, E, say }) {
  const once = (rect, ids, fn) => game.trigger(rect, () => { say(ids); fn?.(); });
  once([-12, 26, -54, -55.5], ['prh.bassin.1']);
  once([15, 26, -40, -54], ['prh.quaiest.1']);
  once([13, 26, -64, -67], ['prh.dedale.1'], () => game.setCheckpoint(23.5, -65, PI / 2));
  game.add(new Pickup(game, { x: 11, z: -6.4 })); // un soin sur la péniche des mariniers

  // la péniche : premier passage → les mariniers saluent l'Ultra
  let aboard = false;
  E.on('gaffe:land', a => {
    if (a.id !== 'peniche' || aboard) return;
    aboard = true; say(['prh.peniche.1']);
  });
  E.on('pnj:talk', id => { if (id === 'marinier') say(['prh.peniche.2']); });

  // la pile VENDU tirée : le recoin est ouvert
  let pile = false;
  E.on('pull:moved', o => {
    if (o.id !== 'pileVendu' || pile) return;
    pile = true; say(['prh.recoin']);
  });

  // passerelle levante : fermée tant qu'on n'a pas actionné le levier, de l'autre côté du canal ; ses deux tabliers
  // (pivots 'deckS' / 'deckN' du modèle) sont levés dans le .glb et se baissent ensemble
  const J = W.props.passerelle?.userData.J || {};
  const leaves = [J.deckS, J.deckN].filter(Boolean).map(o => ({ o, up: o.rotation.x }));
  const tilt = k => { for (const l of leaves) l.o.rotation.x = l.up * (1 - k); };
  let down = 0, lowering = false;
  W.anim.push(() => { if (lowering && down < 1) { down = Math.min(1, down + TUNING.passerelle.speed / 60); tilt(down); } });
  game.trigger([9, 12, -61.5, -63.5], () => { if (!W.doors.passerelleS.open) say(['prh.passerelle.ferme']); });
  const lower = (quiet = false) => {
    if (W.doors.passerelleS.open) return;
    W.setDoor('passerelleS', true); W.setDoor('passerelleN', true); E.emit('lever:enable:passerelle', false);
    lowering = true;
    if (quiet) { down = 1; tilt(1); return; }
    game.audio.play('heavy'); game.camera.shake = 0.2;
    game.hud.banner(...T.passerelle); say(['prh.passerelle.ouverte']);
  };
  E.on('lever:used', id => { if (id === 'passerelle') lower(); });

  E.on('debug:warp', id => { if (id === 'chantier') lower(true); });
}
