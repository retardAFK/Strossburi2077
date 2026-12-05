// Tous les réglages chiffrés du jeu (vitesses en unités/s, temps en s).
export const TUNING = {
  // manette (disposition standard) : zone morte radiale, courbe de réponse (>1 = plus doux au centre),
  // vibrations : activées par défaut, déclenchées quand la secousse caméra dépasse rumbleFrom
  pad: { deadzone: 0.18, curve: 1.6, rumble: true, rumbleFrom: 0.25, rumbleMs: 160 },
  // batch : décor statique fusionné par matière, par cases de `batch` mètres (core/StaticBatch.js ; 0 = coupé)
  // low : résolution quand le navigateur n'a pas de carte graphique (rendu logiciel : ~3 images/s en 854x480 sur la
  // Petite France) ou avec ?lowgfx=1 ; un PC ordinaire, même à puce graphique intégrée, tient 60 images/s en 854x480
  render: { width: 854, height: 480, fov: 55, fogNear: 14, fogFar: 40, batch: 16, low: { width: 214, height: 120 } },
  // boucle à 60 Hz : temps de jeu rattrapé au plus maxFrame s par image (au-delà, le jeu ralentit au lieu de sauter) ;
  // ?catchup=1 (tests) : jusqu'à catchup s, pour que le temps de jeu suive le temps réel sur une machine sans GPU (CI)
  loop: { maxFrame: 0.1, catchup: 0.5 },
  // style toon (core/Toon.js) : cel-shading 2 tons (seuil edge ± soft sur dot(normale, lumière) ; shadow = part de
  // lumière directe gardée côté ombre), lumières du décor (ciel / sol + soleil), contour encré autour des silhouettes
  // (threshold = écart relatif de profondeur avec le voisin, ink = assombrissement de la couleur du premier plan)
  toon: {
    on: true, shadow: 0.32, edge: 0.12, soft: 0.03,
    hemi: { sky: 0xdfe6ff, ground: 0x5a4a78, i: 0.85 }, key: { color: 0xfff0d8, i: 1.6, pos: [5, 12, 7] },
    outline: { on: true, threshold: 0.12, strength: 0.92, ink: [0.2, 0.15, 0.28] },
    // matières procédurales en aplats (systems/Textures.js) : tolérance du lissage (0-1), passes, agrandissement
    texTol: 0.1, texPasses: 2, texScale: 4,
    smoothUpscale: true, // image du jeu agrandie lissée plutôt qu'en gros pixels
    blob: { color: 0x1a1030, opacity: 0.32, size: 1.3 }, // ombre ronde sous les personnages (rayon = size x rayon de collision)
    // ciels de nuit trop noirs (luminance linéaire < below) : tirés vers un bleu nuit de dessin animé (part k)
    night: { below: 0.02, color: 0x22356e, k: 0.55 }
  },
  player: {
    hp: 6, speed: 8, lockSpeed: 6, radius: 0.55, invulnAfterHit: 1.0,
    roll: { speed: 15, duration: 0.38, invuln: 0.4 },
    // combo de l'écharpe, puis de l'épée de satin (mêmes valeurs : les boss sont réglés avec) : 3 coups, le dernier repousse fort
    combo: [
      { dmg: 1, range: 2.7, arc: 0.3, active: [0.07, 0.18], duration: 0.28, knock: 7 },
      { dmg: 1, range: 2.7, arc: 0.3, active: [0.07, 0.18], duration: 0.28, knock: 7 },
      { dmg: 2, range: 3.0, arc: 0.0, active: [0.10, 0.24], duration: 0.42, knock: 16 }
    ],
    comboWindow: 0.35, lockRange: 18
  },
  // épée de satin (docs/designs/epee-satin.md) : prise en main (pivot handN) et dans le dos (pivot torso), en repère Blender
  // (position, rotation XYZ en degrés, convertis par EpeeSatin.js) ; charge (maintenir {attack} après un coup : durée, vitesse
  // de marche) puis tourbillon (dégâts, portée, recul, durée, fenêtre de coup, tours) ; onde du 3e coup (visuelle) ; traînée
  // (nombre de points, couleurs) ; traîne de l'écharpe (amplitude en degrés) ; lueur de la lame chargée ; transformation (fin
  // de chaque temps, en s : tendue, levée, spirale, épée ; caméra : distance, hauteur)
  epee: {
    hand: { pos: [0.03, 0, -0.08], rot: [0, 150, 0] },
    back: { pos: [-0.33, 0.05, 0.75], rot: [35, 180, 0] },
    charge: 0.8, chargeSpeed: 0.45,
    spin: { dmg: 2, range: 3.2, knock: 12, duration: 0.45, active: [0.06, 0.36], turns: 1 },
    wave: 1.6,
    trail: { points: 12, head: 0xffffff, tail: 0x5f8fff, opacity: 0.8 },
    tailSway: 16, glow: 0x6fa8ff,
    transfo: { t: [1.2, 2.3, 3.1, 4.6], camDist: 4.2, camH: 1.7 }
  },
  consultant: { hp: 3, speed: 4.4, radius: 0.6, reach: 1.9, windup: 0.5, lunge: 11, lungeTime: 0.22, recover: 0.7, dmg: 1 },
  juriste: { hp: 3, speed: 3.6, radius: 0.65, keepDist: 8, throwEvery: 2.3, throwWindup: 0.5, projSpeed: 11, dmg: 1 },
  directeur: {
    hp: 12, speed: 3.0, radius: 1.3, slamWindup: 0.9, slamRange: 4.2, stunned: 1.8, dmg: 2,
    volleyEvery: 4, volleyCount: 3, summonAt: 0.5
  },
  // Petite France : androïdes de BlingCo Restauration
  serveur: {
    hp: 3, speed: 4.6, radius: 0.6, reach: 1.9, windup: 0.45, lunge: 10, lungeTime: 0.22, recover: 0.7, dmg: 1,
    throwMin: 4, throwMax: 8, throwEvery: 3.2, throwWindup: 0.5, plateSpeed: 9, trayBack: 1.4
  },
  sommelier: { hp: 3, speed: 3.4, radius: 0.6, keepDist: 8, fireRange: 15, fireEvery: 2.8, windup: 0.45, burst: 2, burstGap: 0.2, corkSpeed: 16, dmg: 1 },
  pickup: { heal: 2, dropChance: 0.35 },
  camera: {
    dist: 7.5, height: 4.4, bossDist: 9.5, bossHeight: 5.2, followRate: 1.6, lockRate: 6, posRate: 6, minHeight: 0.6,
    // souris : sens en rad/pixel ; pitch = angle au-dessus de l'horizontale (rad) ; recenterDelay en s (0 = jamais)
    mouse: { sens: 0.0025, invertY: false, pitchMin: -0.1, pitchMax: 1.1, recenterDelay: 2.5, posRate: 18 },
    pad: { speed: 2.6 }, // stick droit : rad/s à fond (sensibilité séparée de la souris)
    // visée de l'arc (vue par-dessus l'épaule) : recul (m), hauteur au-dessus des pieds, décalage à droite,
    // sensibilité (x souris / stick), angle vertical min / max / de départ (rad, + = vers le haut), lissage
    aim: { dist: 3.4, height: 2.4, side: 1.1, sens: 0.7, pitchMin: -0.45, pitchMax: 0.6, pitch0: -0.08, posRate: 14 }
  },
  // tactile (core/Touch.js) : rayon du joystick (px CSS), zone morte (0..1), sensibilité caméra (multiplie
  // les pixels glissés avant camera.mouse.sens), toucher = glisser de moins de tapMove px en moins de tapTime ms
  touch: { stickRadius: 56, deadzone: 0.15, lookSens: 1.8, tapMove: 14, tapTime: 300 },
  // terminaux piratables (tous niveaux) : portée de la touche E, marqueur néon au-dessus
  terminal: {
    useRange: 2.2,
    marker: { y: 3.1, size: 0.32, bob: 0.18, bobSpeed: 3, spin: 2.2, color: 0x38f2ff },
    debugDist: 1.6 // F2 (?debug=1) : distance devant le terminal
  },
  // interrupteurs d'énigme (bornes...) : portée de E, couleurs du voyant, clignotement (Hz x 2π)
  switches: { useRange: 2.2, onColor: 0x38f2ff, offColor: 0xffc040, blinkSpeed: 6 },
  puzzle: { pfBornesTime: 6, pfCiblesTime: 9 }, // Petite France : 3 bornes en 6 s (salle 1), 3 cibles en 9 s (salle 4)
  plaque: { useRange: 2.2, glitchTime: 1.2 }, // plaques historiques : portée de E, durée du glitch (s)
  water: { speed: 0.6 }, // montée / descente de l'eau (m/s)
  // écharpe à collectionner : hauteur du modèle (bas), hauteur du marqueur gris, rotation (rad/s), flottement (m, rad/s)
  echarpeObjet: { y: 0.45, greyY: 0.9, spin: 2, bob: 0.08, bobSpeed: 3 },
  door: { speed: 1.2, swing: 1.75 }, // portes du décor : part de l'animation par seconde, angle d'ouverture d'un battant (rad)
  // barque-plateforme : vitesse (m/s), demi-longueur / demi-largeur du pont, hauteur du pont au-dessus de l'eau
  boat: { speed: 3.2, halfLen: 1.5, halfWid: 0.65, deck: 0.3, useRange: 2.4, helmBias: 2 }, // helmBias : priorité basse de « larguer »
  lever: { useRange: 2.2, armAngle: 0.55 }, // leviers / vannes : portée de E, débattement du levier (rad)
  pnj: { useRange: 2.6 },
  chest: { useRange: 2.2, lidAngle: 1.8 },
  // bretzel-boomerang : portée (m), vitesse (m/s), courbe latérale (m), rayon de touche, retour (m), durée max (s)
  // cibles-TPE : couleurs des clés (ordre des néons)
  targets: { colors: { rouge: 0xff1a3c, or: 0xffc040, cyan: 0x38f2ff } },
  boomerang: { range: 11, speed: 15, curve: 0.7, radius: 0.55, catch: 0.9, maxTime: 4, height: 1.2, spin: 18, scale: 0.6, dmg: 1, knock: 6 },
  // Arc-Drapeau (docs/decisions.md, 21/11/2026 : valeurs de départ à régler dans le bac à sable)
  // cadence (s), portée (m), vitesse des flèches (m/s), rayon de touche, dégâts, recul, vitesse en visée (x vitesse
  // normale), flèche plantée visible (s), munitions max par flèche spéciale, hauteur de départ des flèches.
  // back : arc sur le dos (repère Blender, pieds à l'origine, rotation en degrés ordre ZXY, cf. docs/designs/arc-drapeau.md),
  // hand : arc en main pendant la visée (repère du modèle de l'Ultra, Y en haut, +X devant).
  arc: {
    cooldown: 0.6, range: 25, speed: 40, radius: 0.12, dmg: 1, knock: 3, aimSpeed: 0.5, stuck: 1.5, ammoMax: 10, height: 1.5,
    shotPose: 0.35, // s : l'arc reste en main après un tir sans visée
    back: { pos: [-0.42, 0.12, 1.28], rot: [32, 0, 90], torsoZ: 0.78 }, // torsoZ = HIP_H de tools/blender/ultra.py
    hand: { pos: [0.5, 1.1, 0.22] }
  },
  // ASR-67 (boss du niveau 1) : PV, seuils de phase, cadence, tickets, plats brûlants, charge, flammes du four
  asr: {
    hp: 24, phases: [0.66, 0.33], radius: 0.9, speed: 2.6, turn: 2.2, attackEvery: 2.6, dmg: 1, stunned: 2.2, recover: 0.7,
    tickets: 5, ticketSpread: 0.22, ticketSpeed: 10, ticketWindup: 0.6,
    plates: 3, plateGap: 0.45, plateRadius: 1.4, plateWarn: 0.9, plateLife: 2.6, plateJitter: 3,
    chargeWindup: 0.8, chargeSpeed: 13, chargeTime: 1.3, pillarReach: 1.3,
    flames: { arms: 3, length: 9, speed: 0.7, width: 0.45 }
  },
  // Videur-Maître d'hôtel : pare tout sauf le bretzel, qui l'assomme stun (s) ; recul subi réduit,
  // repousse l'Ultra quand il pare ; rappel de la winstubière au bout de hintAfter parades
  videur: { hp: 10, radius: 0.85, scale: 1.4, stun: 2.6, knockTaken: 0.3, pushBack: 7, hintAfter: 3 },
  // ---------------------------------------------------------------- partie 1 (socle) : sbires, flèches spéciales, caisses
  // sbires (kit générique entities/enemies/Sbire.js) : vision (portée, cône en cos, ouïe), vitesses, attaque
  sbires: {
    // Robot-Steward (Meinau 2026) : robot (court-circuit l'étourdit) ; s'arrête parfois pour scanner un pigeon
    steward: { hp: 3, radius: 0.5, height: 2.2, speed: 2, runSpeed: 4.2, wander: 4, view: 10, fov: 0.55, hear: 2.5,
      alertTime: 0.7, lose: 2.5, reach: 1.9, windup: 0.6, attack: 'lunge', lunge: 9, attackTime: 0.22, recover: 0.8, dmg: 1,
      robot: true, scanEvery: 7, scanTime: 2 },
    // agent immobilier-clone (Port du Rhin 2026) : plante des pancartes VENDU (TUNING.agentImmo)
    agent: { hp: 3, radius: 0.45, height: 1.9, speed: 2.3, runSpeed: 4.6, wander: 4, view: 10, fov: 0.5, hear: 2.5,
      alertTime: 0.6, lose: 2.5, reach: 1.8, windup: 0.5, attack: 'lunge', lunge: 10, attackTime: 0.22, recover: 0.8, dmg: 1 },
    // robot-vigile à lampe (Marché 2000) : guetteur (litView : portée quand l'Ultra est sous un néon allumé)
    vigile: { hp: 3, radius: 0.5, height: 2, speed: 1.8, runSpeed: 4.2, wander: 3, view: 7, fov: 0.82, hear: 1.2, litView: 13,
      alertTime: 1, lose: 2.5, reach: 1.9, windup: 0.6, attack: 'lunge', lunge: 9, attackTime: 0.22, recover: 0.8, dmg: 1, robot: true },
    // chariot-robot de rayon (Marché 2000) : guetteur à scanner court, rapide
    chariot: { hp: 2, radius: 0.55, height: 1.2, speed: 2.4, runSpeed: 5, wander: 3, view: 5.5, fov: 0.85, hear: 1, litView: 0,
      alertTime: 1, lose: 2, reach: 1.7, windup: 0.5, attack: 'lunge', lunge: 11, attackTime: 0.2, recover: 0.9, dmg: 1, robot: true },
    // physio cyborg BlingCo (Kalt) : armoire à glace, lent mais solide, coup de tampon
    physio: { hp: 4, radius: 0.55, height: 2.2, speed: 1.6, runSpeed: 3.8, wander: 3, view: 9, fov: 0.5, hear: 3,
      alertTime: 0.6, lose: 3, reach: 2, windup: 0.75, attack: 'lunge', lunge: 8, attackTime: 0.25, recover: 0.9, dmg: 1 },
    // agents de sécurité BlingCo de la place Kléber : péagiste (TPE-matraque), bouclier pub (pare de face), neigeur (tire)
    peagiste: { hp: 3, radius: 0.45, height: 1.9, speed: 2.2, runSpeed: 4.4, wander: 4, view: 10, fov: 0.5, hear: 2.5,
      alertTime: 0.6, lose: 2.5, reach: 1.8, windup: 0.55, attack: 'lunge', lunge: 10, attackTime: 0.22, recover: 0.8, dmg: 1 },
    bouclier: { hp: 3, radius: 0.5, height: 1.9, speed: 1.8, runSpeed: 3.4, wander: 3, view: 10, fov: 0.5, hear: 2.5,
      alertTime: 0.6, lose: 3, reach: 1.9, windup: 0.7, attack: 'lunge', lunge: 8, attackTime: 0.25, recover: 1, dmg: 1, shieldCos: 0.3 },
    neigeur: { hp: 2, radius: 0.45, height: 1.9, speed: 1.8, runSpeed: 3.2, wander: 3, view: 12, fov: 0.5, hear: 2.5,
      alertTime: 0.7, lose: 2.5, attack: 'shoot', shootRange: 9, windup: 0.8, attackTime: 0.3, recover: 1.4, projSpeed: 9, dmg: 1,
      shape: 'neige', slow: 0.6, slowTime: 1.2 },
    // Baggersee, le lac : Sauveteur Premium (robot maître-nageur, bouée-lasso qui attire l'Ultra : pull = recul inversé)
    sauveteur: { hp: 3, radius: 0.5, height: 2, speed: 1.8, runSpeed: 3.4, wander: 3, view: 11, fov: 0.5, hear: 3,
      alertTime: 0.6, lose: 3, attack: 'shoot', shootRange: 8, windup: 0.7, attackTime: 0.3, recover: 1.3, projSpeed: 10, dmg: 1,
      shape: 'bouee', pull: 22, robot: true },
    // Élagueur BlingCo (forêt) : robot-bûcheron à scie, charge en ligne droite ; rate parfois et scie un faux arbre (sawMiss)
    elagueur: { hp: 3, radius: 0.55, height: 2.1, speed: 1.8, runSpeed: 3.8, wander: 4, view: 10, fov: 0.5, hear: 2.5,
      alertTime: 0.6, lose: 3, reach: 2.6, windup: 0.7, attack: 'lunge', lunge: 13, attackTime: 0.3, recover: 1, dmg: 1,
      robot: true, sawMiss: 0.25 },
    test: { hp: 3, radius: 0.55, height: 1.9, speed: 2.2, runSpeed: 4.4, wander: 4, view: 11, fov: 0.5, hear: 2.5,
      alertTime: 0.6, lose: 2.5, reach: 1.9, windup: 0.5, attack: 'lunge', lunge: 10, attackTime: 0.22, recover: 0.7, dmg: 1, robot: true },
    testTireur: { hp: 3, radius: 0.55, height: 1.9, speed: 2, runSpeed: 3.6, wander: 3, view: 13, fov: 0.45, hear: 2.5,
      alertTime: 0.6, lose: 2.5, attack: 'shoot', shootRange: 9, windup: 0.6, attackTime: 0.3, recover: 1.2, projSpeed: 11, dmg: 1 }
  },
  // effets des flèches spéciales (entities/props/arrowEffects.js)
  arrowFx: {
    smoke: { radius: 3.2, life: 6, blind: 0.5 },   // fumigène : rayon (m), durée (s), aveuglement entretenu (s)
    short: { radius: 2.5, stun: 3 },               // court-circuit : rayon, étourdissement des robots (s)
    fire: { radius: 1.8, dmg: 1 }                  // enflammée : rayon, dégâts aux sbires
  },
  crates: { amount: 3, respawn: 8, useRange: 2.2 }, // caisses de flèches : quantité, réapparition (s), portée de E
  // ---------------------------------------------------------------- niveau 2 : la Meinau (2026)
  // tifo : couleurs des 5 crochets (ordre de la séquence montrée sur l'écran géant), durée d'une couleur à l'écran
  tifo: { colors: [0x1f5fd0, 0xf4f6ff, 0xd01a2a, 0xffd23f, 0x2ab04a], show: 0.9, pause: 2.2, arrowsAtLocal: 5, time: 600 },
  // Egboehly : 5 têtes (PV, morsure télégraphiée, repousse sauf bannière plantée), puis le pilote exposé
  egboehly: {
    headHp: 3, headRadius: 0.9, biteEvery: 2.6, aimTime: 0.8, biteTime: 0.45, biteReach: 6, recover: 1.1, dmg: 1,
    regrow: 7, spitEvery: 5, spitSpeed: 9, pilotHp: 6, pilotStun: 2.5, scale: 1.25
  },
  // ---------------------------------------------------------------- niveau 3 : Port du Rhin (2026)
  // gaffe-grappin : portée, vitesses (aller, retour, Ultra tiré vers un anneau), recharge, étourdissement des sbires tirés
  gaffe: { range: 13, speed: 28, back: 34, zip: 15, cooldown: 0.3, height: 1.3, hitR: 0.7, enemyPull: 5, stun: 1.6,
    hand: { pos: [0.42, 1.1, 0.37] }, scale: 1 }, // hand : poignée dans la main de l'Ultra toon (garde)
  // objets qu'on tire au grappin (conteneurs, caisses) : pas par traction (m), vitesse de glissement
  pull: { step: 4, speed: 7 },
  passerelle: { speed: 0.8 }, // passerelle levante du Port du Rhin : part de la descente faite par seconde
  // agent immobilier-clone : pancartes VENDU plantées (toutes les n s, max par agent), pancarte sur l'Ultra (s)
  agentImmo: { plantEvery: 6, plantMax: 2, onPlayer: 6 },
  // le Promoteur : PV, marche, largage de préfabriqués (télégraphe au sol, chute, durée au sol), renvoi au grappin
  promoteur: {
    hp: 9, scale: 1.4, speed: 1.6, dropEvery: 3.2, aimTime: 1.1, fallTime: 0.7, prefabLife: 7, prefabScale: 2.4,
    prefabR: 1.6, dropDmg: 1, returnDmg: 2, returnSpeed: 18, stun: 3, phases: [0.66, 0.33], phaseDrops: [1, 2, 3],
    agentsAt: [1, 2], contact: 1
  },
  // ---------------------------------------------------------------- niveau 6 : le Baggersee, centre commercial (ex-Marché 2000, la nuit)
  // néons de la cour : rayon du disque éclairé (m) · caméras-scanners : portée, demi-cône (cos), vitesse du balayage,
  // délai entre deux « repéré ! », coupure par la flèche court-circuit (s)
  neonCour: { radius: 3.2 },
  camScan: { range: 7, fov: 0.93, speed: 0.6, cooldown: 2, short: 8 },
  // infiltration : délai minimal entre deux « repéré ! » (s)
  stealth: { caughtCd: 1.5 },
  // Stork (version événement du Marché 2000) : taille, vitesses (envol, suivi, piqué), distance où elle rejoint l'Ultra d'un coup
  stork: { scale: 0.85, fly: 9, follow: 7, dive: 18, snap: 25 },
  perchoir: { range: 7 }, // PerchoirStork : distance à laquelle le piqué de Stork est proposé
  // nage et plongée (systems/Swim.js, lac du Baggersee) : vitesses (part de la vitesse à pied), endurance et air (s pour vider
  // la jauge), recharges (s pour la remplir), enfoncement dans l'eau (m), portée d'une bouée et d'un spot de bulles (m),
  // fondu des passages (s), dégâts d'une tasse bue (½ bretzel), voile sous l'eau, bulles (s), courant d'aspiration des pompes
  // (vitesse m/s, endurance vidée × drain)
  nage: { speed: 0.6, underSpeed: 0.5, endurance: 10, refill: 2, air: 12, airRefill: 1.5, sink: 0.95, buoyR: 1.6, spotR: 1.8,
    fade: 0.4, dmg: 1, tint: 'rgba(40,130,175,0.55)', bubbleEvery: 0.35, pull: 1.6, drain: 2 },
  // drone-bouée péage (lac) : PV (2 flèches), vitesses (patrouille, charge), vue, préparation, durée de charge, repos, dégâts
  // · sac-méduse (sous l'eau) : dérive (m/s), pulsation, ralenti au contact
  drone: { hp: 2, radius: 0.6, speed: 2.2, dash: 9, view: 8, windup: 0.6, dashTime: 0.5, recover: 1.2, dmg: 1, knock: 8 },
  // Baggersee, le lac : coucher de soleil par étapes liées à la progression (ciel et brouillard, couleur du soleil), sous l'eau ;
  // durée du glissement d'une étape à l'autre (s), fondu de fin de niveau avant le niveau 6 (s)
  lac: {
    sky: { dore: [0xf2c27a, 60, 150, 0xffe2a8], orange: [0xf0a060, 55, 140, 0xffc488], rose: [0xe896a8, 50, 130, 0xffb0bc],
      violet: [0x9a7ac4, 45, 120, 0xd0b4ff], nuit: [0x1c2040, 35, 100, 0x8a9ad0], under: [0x1f6a80, 3, 30, 0x9fe0ff] },
    skyTime: 2.5, endFade: 1.2
  },
  meduse: { radius: 0.6, drift: 0.9, roam: 3, pulse: 2.5, dmg: 1, slow: 0.5, slowTime: 1.5 },
  // le Gérant de nuit : PV, glisse derrière le comptoir, étiquettes x10 (visée, écart, rafale par phase, vitesse,
  // distance de départ devant le comptoir), scanner (portée, demi-cône en cos, arc de balayage, durée par phase),
  // tiroir ouvert (s), piqué de Stork, étourdissement
  gerant: {
    hp: 9, scale: 1.6, speed: 2.2, glideRange: 6, attackEvery: 2.4, dmg: 1, phases: [0.66, 0.33],
    labelAim: 0.6, labelGap: 0.12, labelSpread: 0.22, labels: [3, 5, 7], labelSpeed: 10, labelFrom: 3.8,
    labelSlow: 0.55, labelSlowTime: 1.6, // étiquette x10 reçue : vitesse de l'Ultra x0.55 pendant 1.6 s (réponse de Maxime : « ok pour ralentir »)
    scanRange: 22, scanCos: 0.995, scanArc: 1.1, scanTime: [2.6, 2.2, 1.8],
    openTime: 3.5, storkDmg: 3, stun: 2.5
  },
  // ---------------------------------------------------------------- niveau 5 : le Kalt
  // robot-cordon : PV, taille du modèle, longueur du cordon (m, = modèle x taille), retour à sa place (vitesse)
  cordon: { hp: 3, scale: 1.5, len: 2.55, speed: 1.5 },
  // sono de la salle : tempo, cycle (temps), temps de basses en début de cycle (portiques ouverts), flash du strobo (s),
  // durée pendant laquelle un ennemi « dans le noir » reste visible après le flash (s)
  sono: { bpm: 124, cycle: 8, bass: 4, flash: 0.08, glow: 0.1 },
  // Dylagne (version événement du Kalt) : taille, suivi, onde de choc de la grosse caisse (rayon, dégâts aux sbires,
  // recharge), soin passif (1 bretzel toutes les healEvery s si l'Ultra est blessé), distance où il rejoint l'Ultra d'un coup
  dylagne: { scale: 1, follow: 5, drumR: 5, drumDmg: 2, drumCd: 1.5, healEvery: 15, heal: 1, snap: 25 },
  // le Magnat du Carré VIP : PV, taille, vol (hauteur, rayon et vitesse de la ronde par phase), attaques en alternance :
  // bouteilles à étincelles (rafale par phase, visée, écart, angle, vitesse), pluie de bouchons (zones par phase, rayon,
  // avertissement, durée, dispersion) ; court-circuit → chute (s) → au sol (s, point faible), remontée (s) ; grosse caisse
  magnat: {
    hp: 10, scale: 1.5, hoverY: 4.2, landY: 0.2, orbit: 6, orbitSpeed: [0.45, 0.6, 0.75], attackEvery: 2.6, dmg: 1,
    phases: [0.66, 0.33], sparks: [3, 5, 7], sparkAim: 0.6, sparkGap: 0.14, sparkSpread: 0.24, sparkSpeed: 9,
    rain: [3, 4, 6], rainR: 1.3, rainWarn: 1.1, rainLife: 1.4, rainSpread: 4,
    fallTime: 0.7, landTime: 4.5, riseTime: 1.2, drumDmg: 3, stun: 1.5
  },
  // ---------------------------------------------------------------- niveau 6 : la place Kléber
  // horloge de la « signature » de la vente (s) : à chaque échéance, renfort d'agents (jamais d'échec), au plus `waves` fois
  kleber: { signature: 75, waves: 2, fakeEnd: 5 },
  // neige payante : temps de fonte sous la flèche enflammée (s)
  neige: { melt: 0.8 },
  // Marco CeKlair : PV, taille, charges de l'attelage au sol (visée, vitesse par phase, durée max), virage, cadeaux piégés
  // (nombre par phase, écart, temps de vol, zone : rayon, durée, dispersion), encastré dans un mur (s, point faible),
  // piqué de Stork, grosse caisse de Dylagne, étourdissement, slogan (bulle toutes les n s)
  marco: {
    hp: 12, scale: 1.6, speed: 2.4, attackEvery: 1.6, dmg: 1, phases: [0.66, 0.33],
    chargeAim: 0.9, chargeSpeed: [9, 10.5, 12], chargeMax: 3.2,
    gifts: [3, 4, 6], giftGap: 0.3, giftTime: 0.9, giftR: 1.3, giftLife: 1.6, giftSpread: 5,
    dazeTime: 3.5, storkDmg: 3, drumDmg: 3, stun: 1.5, sloganEvery: 4
  }
};
