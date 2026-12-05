# Niveaux 5 et 6 · Le Baggersee (Illkirch-Graffenstaden) · 2026
Statut : **validé** (04/12/2026, par Maxime), écrit par Claude Code à partir du brief validé ; les questions ouvertes en fin de fiche
restent à trancher (en attendant, les propositions de la fiche s'appliquent).
Ce qui vient du brief ou d'une décision est marqué **(brief)** ou **(déc. N)** ; tout le reste est une proposition.
Plan : `baggersee-plan.svg` (v0, validé ; sa mention « À valider : entrée par la plongée ? » est tranchée par la déc. 14) ·
Brief : `brief-greybox-baggersee.md` · Décisions : `decisions-chapitre1.md` (11 à 14) · Sbires et boss du niveau 6 :
`vigiles-nuit.md`, `gerant-nuit.png` · Compagnon : Stork (`compagnons.md`)
Remplace le Marché 2000 (`niveau-marche2000.md`, `marche2000.md`) : son contenu passe dans le niveau 6 **(déc. 11)**.

Le Baggersee compte **deux niveaux**, comme la Meinau et le Kalt (abords puis intérieur) :
le **niveau 5, le lac**, au coucher du soleil, premier niveau aquatique du jeu ; le **niveau 6, le centre commercial**,
la nuit, où l'Ultra obtient **Stork**. Ils se placent après le Port du Rhin et avant le Kalt, où Stork sert pour le toit **(déc. 13)**.

## Le lieu et la satire
- **Le réel** (à faire relire par Maxime, voir « Faits à vérifier ») : un plan d'eau d'Illkirch-Graffenstaden, au sud de
  Strasbourg, né d'une ancienne gravière. On y trouve une plage de sable, des pelouses, du volley, des barbecues et un parcours
  de santé en forêt. Le centre commercial voisin est collé à la rive ouest et fait l'objet d'un projet de transformation
  (strasbourg.eu, ZAC Baggersee).
- **BlingCo** veut raser le site pour un méga-centre, le « BlingCo Lake Mall ». Ses pompes vident le lac pour
  l'« absorber », et une forêt en plastique remplace les vrais arbres **(déc. 12)**.
- **On défend** un lieu gratuit et populaire : les familles qui se baignent, grillent des saucisses et jouent au volley.
  La satire vise la privatisation (bracelets, péages, transats payants), jamais les baigneurs.
- **Différence avec le Port du Rhin** (industriel, grappin) : au Baggersee, c'est **la nature et la nage**.
  Le grappin y sert, mais ce n'est pas le thème.
- Pas de vraie marque : le centre s'appelle « BlingCo Lake Mall » **(brief)**. Les prix sont en BlingCoins (BC).

## Direction toon
- **2026 = réaliste (déc. 6)**. On montre le lieu tel qu'il est : eau vert-bleu, sable clair, pelouses, grands arbres,
  immeubles de la Canardière au nord, route en courbe au sud-ouest **(brief)**.
- **BlingCo est le seul élément « cyberpunk »** :
  - pompes chromées violet et or ;
  - néons ;
  - arbres en plastique d'un vert trop vert, avec étiquettes de prix ;
  - enseigne du centre ;
  - sbires du lac aux couleurs d'un « beach club » de luxe (blanc, or, turquoise de piscine).
- **Cel-shading 2 tons, contour encré, aplats saturés, `rbox` arrondies, pas de noir pur** : la nuit, on utilise
  `#1c1f30` / `#2a2238` (`style-toon.md`).
- **Le coucher de soleil baisse par étapes, liées à la progression et pas au chrono** : celui qui explore ne se fait pas
  surprendre par la nuit.
  - Les étapes : doré (tram, parking), orange (plage libérée), rose (radeau), violet (pompes), puis nuit devant le centre
    **(brief)**.
  - Ombres longues, reflets dorés sur l'eau, la trace blanche de l'ancien niveau du lac sur les rives (les pompes l'ont fait
    baisser).
  - En maquette grise, un simple dégradé suffit **(brief)**.
- **Sons** : clapotis, grillons qui montent avec la nuit, ronronnement des pompes. L'enceinte BlingCo « Lake Vibes » passe
  une pub en boucle ; quand la plage est libérée, elle se tait et les bruits de la plage reviennent (rires, ballon de volley).

---

## Niveau 5 · Le lac (abords) · coucher de soleil
Pas de boss, comme les abords de la Meinau et du Kalt. **Objectif donné par SCN** : entrer dans le BlingCo Lake Mall, d'où se
commandent les pompes. **Clé du chemin principal** : le **Lake Pass**, le bracelet VIP que BlingCo vend pour accéder à la plage
qui était gratuite. Il ouvre aussi la grille du parvis du centre.

### Déroulé salle par salle
1. **Le tram et le parking**
   - On part de l'arrêt Baggersee, sur l'avenue de Colmar **(brief)**. Plan d'ouverture : le lac au soleil couchant, les pompes,
     la trace de l'ancien niveau de l'eau.
   - Puis l'immense parking vide **(brief)**, satire en soi : un méga-centre, et personne. Le parvis du centre est fermé par une
     grille à lecteur « Lake Pass requis ». Au sud, une barrière de chantier BlingCo est fermée de l'autre côté (c'est la boucle,
     salle 7).
   - Une promenade longe la rive nord, sous les immeubles de la Canardière, jusqu'à la plage.
2. **La plage privatisée (carrefour du niveau)**
   - Sur la rive nord-est **(brief)** : transats payants, filet de volley confisqué, barbecues sous scellés « Tradition Grillée
     Certifiée® », portique à bracelets.
   - **Combat** : deux vagues de Sauveteurs Premium sur le sable.
   - Plage libérée : les baigneurs reviennent, la lumière passe à l'orange, l'**écharpe 1** est accrochée au filet de volley
     rendu aux joueurs **(brief : écharpe de la plage)**.
   - Une baigneuse explique que les Lake Pass sortent de la borne du radeau « Lake Lounge », au milieu du lac.
   - **Tuto de nage** au ponton de la plage. On repère trois chemins : le lac (principal), le sentier de la forêt (sud-est),
     le retour au parking.
3. **Le lac : la traversée**
   - On nage de bouée en bouée ; chaque bouée et chaque ponton recharge l'endurance.
   - Des drones-bouées péage patrouillent ; on les évite, ou on les abat à l'arc depuis un ponton.
   - Une **ligne de bouées « Zone Premium : 5 BC / minute »** barre la surface : on **plonge dessous**. C'est le tuto de
     plongée : court, sans danger, bulles bien visibles.
4. **Le radeau « Lake Lounge »** (au milieu du lac)
   - Bar flottant VIP de BlingCo et deuxième point de repos. Petit combat contre deux Sauveteurs Premium, puis on pirate la
     borne à bracelets ({use}) : **Lake Pass** obtenu, la lumière passe au rose.
   - Depuis le radeau, on voit les pompes (ouest) et la forêt en plastique (sud).
5. **Les pompes et le ponton du centre**
   - On nage vers la rive ouest. Près des pompes, un **courant d'aspiration** tire l'Ultra vers les grilles : il vide
     l'endurance deux fois plus vite, mais ne tue pas.
   - On aborde au ponton de service, sous une lumière violette. On aperçoit le haut d'une vieille grille qui dépasse de l'eau
     (le lac a baissé), avec un anneau : c'est l'entrée B.
   - Un chemin longe la façade jusqu'au parvis. Le Lake Pass ouvre la grille, la nuit tombe : **entrée A**.

**Facultatif** (secrets, écharpes, autres entrées) :

6. **Sous l'eau : la vieille gravière**
   - Un spot de bulles au large de la plage mène au fond : gravier, restes de l'ancienne exploitation (un godet de drague
     rouillé), poches d'air, sacs-méduses.
   - L'**écharpe 2** est dans le godet **(brief : écharpe sous l'eau, secret)**.
   - Le passage ressort près de la rive sud, à l'orée de la forêt : c'est un raccourci.
7. **La forêt et la forêt en plastique**
   - Côté sud **(brief)**, on suit le parcours de santé (agrès, panneaux).
   - Au milieu, la forêt en plastique : arbres creux, étiquettes de prix **(brief)**. Des Élagueurs BlingCo coupent les vrais
     arbres et plantent les faux.
   - L'« Arbre Premium, 2 999 BC », arraché au **gaffe-grappin**, laisse voir la vraie souche, avec l'**écharpe 3** nouée
     dessus **(brief : écharpe derrière un objet)**.
   - **Boucle** : au bout du parcours, un levier ouvre la barrière de chantier de la salle 1, qui ramène au parking.

### Les trois entrées du centre (brief)
Elles sont transmises au niveau 6 par la sauvegarde, comme à la Meinau (`completeLevel(texte, { entry })`).
| Entrée | Où, comment | Arrivée au niveau 6 |
|---|---|---|
| **A · parvis** (normale) | Lake Pass du radeau | devant l'entrée principale |
| **B · quai de livraison** (objet requis, **déc. 14**) | depuis le ponton des pompes, le **gaffe-grappin** arrache la grille par son anneau ; on **plonge** dans la vieille conduite, qui mène au bassin du quai côté lac | la réserve |
| **C · toit / enseigne** (secret) | un arbre creux de la forêt en plastique bourdonne comme une clim (petit autocollant « Accès technique BlingCo ») ; {use} : on entre dans la gaine technique (passage scripté) | le toit, au pied de l'enseigne |

Indice pour C : un joggeur du parcours de santé a vu un Élagueur entrer dans un arbre et ne jamais ressortir.

### Nage et plongée
Valeurs de départ dans `tuning.js` (`TUNING.nage`), à régler dans le bac à sable.
- **Où** : seulement dans les plans d'eau marqués `swim` (le lac). L'Ill, le Rhin et les bassins des autres niveaux restent des
  murs (quais, courant) : rien ne change ailleurs.
- **En surface**
  - On nage à **60 %** de la vitesse à pied.
  - Pas d'épée, d'arc ni de bretzel : l'Ultra garde la tête hors de l'eau.
  - **Le gaffe-grappin marche** sur les anneaux des bouées et des pontons : il tire l'Ultra jusqu'à l'anneau, ce qui économise
    l'endurance.
- **Endurance**
  - Une jauge bleue sous les bretzels de vie. Elle se vide en **≈ 10 s** de nage et se recharge en ≈ 2 s sur un appui :
    bouée, ponton, radeau, rive.
  - À zéro, l'Ultra **boit la tasse** : fondu, il revient au dernier appui et perd **½ bretzel**.
- **Plongée**
  - On ne plonge que sur les **spots de bulles**, là où c'est profond : {roll}, la même action que la roulade.
  - Le fond est une **zone à part, reliée par un passage scripté**, comme un étage (le moteur a un sol plat).
  - Sous l'eau :
    - on avance à **50 %** de la vitesse ;
    - une **jauge d'air** (≈ 12 s) se remplit dans les poches d'air et les bulles ;
    - on remonte par {roll} sur un autre spot ;
    - teinte bleue, son étouffé, rayons de lumière en aplats.
  - Sans air, l'Ultra remonte au spot d'entrée et perd ½ bretzel.
  - La ligne de bouées (salle 3) n'est qu'une plongée courte, sans zone : {roll} au bord, l'Ultra passe dessous.
- **Combat** : **aucun dans l'eau**. Les combats ont lieu sur la plage, les pontons, le radeau et dans la forêt. Dans l'eau, on
  évite ou on contourne, ce qui garde la nage lisible au tactile.
- **Commandes** : mêmes actions au clavier, à la manette et au tactile. Les textes n'écrivent pas de touche
  (« {roll} : plonger »). Les versions tactiles iront dans `TEXTS.touch.overrides`.

### Sbires (nouveaux, sans design : placeholders gris étiquetés, planches à faire dans Cowork)
Machines à états `idle / chase / windup / attack / hurt / die` :
- **Sauveteur Premium** (plage, radeau)
  - Robot maître-nageur blanc et or, sifflet, lunettes miroir. Il verbalise les baigneurs « non premium ».
  - Attaque : il lance une **bouée-lasso** qui attire l'Ultra vers lui.
  - Il reste au sec.
- **Drone-bouée péage** (lac)
  - Bouée à hélice avec compteur « 5 BC / min ». Elle patrouille en ligne et fonce sur les nageurs : −½ bretzel, recul.
  - On l'abat à l'arc (2 flèches) depuis un appui.
- **Sac-méduse** (sous l'eau)
  - Sac plastique « BlingCo Lake Mall » qui dérive en pulsant. Au contact, il colle : ralentit l'Ultra, −½ bretzel.
  - C'est un obstacle mobile, pas tuable : les déchets du centre.
- **Élagueur BlingCo** (forêt)
  - Robot-bûcheron à scie circulaire, qui pose des étiquettes de prix sur tout. Il charge en ligne droite.
  - Gag : il rate parfois et scie un arbre en plastique.

**Peuple libéré** : baigneurs, familles du barbecue, volleyeurs, joggeurs du parcours de santé. Ils ne donnent pas d'objet
(Stork vient au niveau 6), mais ils reviennent pour la bataille de Kléber.

### Fin et lien avec le niveau 6
- À n'importe laquelle des trois entrées : la nuit tombe (fondu), l'enseigne « BlingCo Lake Mall » s'allume en violet, et
  `completeLevel(texte, { entry: 'A' | 'B' | 'C' })` est appelé.
- Le niveau 6 lancé seul (`?level=`) part de l'entrée A.
- Points de reprise : tram, plage, radeau, ponton des pompes, forêt.
- Points F2 : plage, lac, radeau, pompes, sous l'eau, forêt.

---

## Niveau 6 · BlingCo Lake Mall (intérieur) · la nuit
**Reprise du Marché 2000 (déc. 11)**, déjà jouable dans `levels/marche2000` :
- infiltration de `systems/Stealth.js` (repéré → retour au début de la salle, sans dégâts) ;
- robots-vigiles à lampe et chariots-robots (`vigiles-nuit.md`, validés le 21/11) ;
- caméras-scanners, néons, palettes, fumigènes ;
- passage du marché noir ;
- énigme de l'enseigne, Stork, boss le Gérant de nuit (validé le 21/11).

**Nouveau** : le décor devient un centre commercial de périphérie, et la **maquette du projet BlingCo** est dans le hall **(brief)**.

**Le bâtiment**, organisé comme un vrai centre :
- devant (côté parking) : l'entrée principale et la galerie marchande ;
- au milieu : la ligne de caisses, entre la galerie et l'hypermarché ;
- derrière (côté lac) : la réserve et le quai de livraison ;
- au-dessus : le toit plat et l'enseigne, avec deux escaliers, l'un depuis la réserve et l'autre qui descend aux caisses.

Le tout forme une **boucle** : galerie → rayons → réserve → toit → caisses → galerie.

### Déroulé salle par salle (arrivée A)
1. **L'arrière**
   - Le Lake Pass ne marche plus : « Lake Pass Jour, accès refusé après 21 h. Passez au Lake Pass Nuit Platinum (499 BC). »
   - On fait le tour par l'allée de service (conteneurs à cartons, néons) : robots-vigiles à lampe, néons à casser à l'arc,
     première flèche fumigène (comme au Marché 2000).
   - La porte de service mène à la galerie.
2. **La galerie et le hall**
   - Les rideaux des boutiques sont baissés et des caméras-scanners balaient le hall.
   - **La maquette du projet** est au centre : le lac sous une verrière, la forêt en plastique, trois pompes miniatures.
   - **Saboter** la maquette, c'est casser les 3 pompes miniatures (bretzel, flèches). Le lac de la maquette se remplit, le socle
     s'ouvre : **écharpe** (secret **(brief)**) et trappe vers la réserve (raccourci).
   - La ligne de caisses est barrée par une grille. On y aperçoit le Gérant de nuit qui compte la caisse.
3. **Le marché noir** (facultatif)
   - Une boutique à la porte violette. Dans le couloir d'étals, BlingCo Nuit revend x10 ce qu'il a confisqué, y compris les
     transats, ballons et barbecues de la plage.
   - Il ressort dans les rayons, après l'infiltration : c'est un raccourci, déjà dans le code.
4. **Les rayons**
   - On entre dans l'hypermarché par les portiques antivol.
   - Chariots-robots (étiqueteuses « x10 »), caméras-scanners, palettes pour se cacher. Un employé de nuit au réassort donne
     les indices.
5. **La réserve** (arrivée B, par le quai)
   - Planque de SCN, puis descente des sbires : combat en deux vagues.
   - L'**écharpe du chemin principal** est cachée dans la planque.
   - L'escalier mène au toit.
6. **Le toit et l'enseigne : c'est ici qu'on obtient Stork** (arrivée C, par la gaine technique)
   - Stork a fait son nid sur l'enseigne « BlingCo Lake Mall ». BlingCo a tendu dessus un filet « anti-nuisibles », branché
     sur le circuit de l'enseigne.
   - **Énigme**, la même que celle du Marché 2000 : rallumer à l'arc les **3 lettres éteintes** de « LAKE MALL », dans l'ordre
     du mot. Vue du toit, de derrière, l'enseigne se lit à l'envers. Une erreur rééteint tout.
   - Réussi : le circuit saute, le filet tombe, **Stork sort de son nid et rejoint l'Ultra**. L'escalier avant s'ouvre.
7. **Retour avec Stork**
   - L'escalier avant descend côté galerie.
   - Une **écharpe** est coincée sur la bannière géante du hall, trop haut pour l'Ultra. Le piqué de Stork la fait tomber : c'est
     l'écharpe à objet, première utilisation libre de Stork.
   - La grille des caisses s'ouvre.

**B. Boss le Gérant de nuit BlingCo**, à la ligne de caisses (son comptoir-caisse)
- Tête-écran, ventre-caisse, bras étiqueteuse et scanner, comme sur sa planche.
- Quand il « encaisse », son **tiroir-caisse s'ouvre** : {use}, **piqué de Stork**, gros dégâts. Flèche, bretzel ou épée n'y
  font qu'1 point : sans Stork, on n'est jamais bloqué.
- Phases : chariots-robots en renfort (code actuel, `bosses/GerantNuit.js`).
- **Fin** :
  - le Gérant battu, la caisse centrale coupe les pompes ; on les entend s'arrêter, et le dernier plan montre le lac qui remonte
    sous la lune ;
  - le niveau se termine, et la suite est le Kalt **(déc. 13)**.

### Selon l'entrée (sauvegarde)
- **A · parvis** : tout le déroulé, de 1 à B.
- **B · quai** : arrivée dans la réserve (5), puis toit (6) et caisses. L'infiltration est sautée : c'est la récompense de la
  plongée. La porte de la réserve vers les rayons s'ouvre de l'intérieur, pour revenir chercher les écharpes.
- **C · toit** : arrivée au pied de l'enseigne (6), Stork tout de suite, puis l'escalier avant et les caisses. C'est la
  récompense du secret le plus caché du niveau 5 ; le reste du centre est ouvert depuis le toit.

### Sbires et boss
Tous ont un design validé (21/11) :
- robot-vigile à lampe (dehors, l'arrière) ;
- chariot-robot (rayons, réserve, renforts du boss) ;
- caméras-scanners (galerie, rayons) ;
- boss : le Gérant de nuit.

Aucun nouveau sbire n'est nécessaire.

---

## Pour le code
- **Niveau 6 habillé le 05/12** (la maquette grise « ressemblait à rien ») : `tools/blender/mall_{galerie,rayons,dehors}.py` → `bm_*.glb`,
  posés par `levels/baggersee/layout-decor.js` ; matières `systems/TexturesMall.js` ; collisions de jeu inchangées (les blocs gris sont
  devenus des blockers sous les modèles), noms des boutiques et des rayons sur les panneaux (`TEXTS.baggersee.ads`).
- **Niveau 6, fait le 05/12** (maquette grise) : `levels/marche2000` est devenu `levels/baggersee`, sur le modèle
  `meinau-abords` / `meinau` et `kalt-abords` / `kalt` :
  - layout recalé sur le bâtiment ci-dessus ;
  - hall, maquette et arrivées B et C ajoutés ;
  - enseigne « LAKE MALL », avec A, E et L éteintes ;
  - bannière au piqué de Stork (`props/PerchoirStork.js`, générique) ;
  - tests `baggersee` et `boss-gerant` (même instantané `gerant.json`) ;
  - `CLAUDE.md`, `compagnons.md` et `niveau-marche2000.md` mis à jour.
- **Niveau 5, fait le 05/12** (habillé dès la maquette) : `levels/baggersee-abords`, joué entre le Port du Rhin et le niveau 6 :
  - nage et plongée génériques `systems/Swim.js` (eaux `swim`, endurance, air, bouées, spots de bulles, fonds à part, courant) et
    `TUNING.nage` aux valeurs de départ de la fiche ; jauge et voile bleu dans le HUD ;
  - les fonds (gravière, conduite) sont des zones loin à l'est, reliées par un fondu ; la ligne « Zone Premium » est une plongée
    courte d'un côté à l'autre ;
  - quatre sbires en placeholders (`SauveteurPremium`, `DroneBouee`, `SacMeduse`, `ElagueurBlingCo`) ;
  - décor : avenue et tram des abords de la Meinau, voitures, arbres, bancs, lampadaires (`ma_*`), bittes et pieux (`prh_*`), arbres
    en plastique recolorés ; matières `sable`, `lac`, `berge`, `mall`, `immeuble`, `rouille`, `pompe`, `filet` (`TexturesLac.js`) ;
  - test `baggersee-abords` (parcours, nage, plongée, entrées A/B/C, arrivée B au niveau 6, F2).
- Textes affichés : le nom de la voie de l'arrêt de tram n'est pas écrit en jeu tant que la question 1 n'est pas tranchée.
- Textes dans `texts.fr.js`, répliques en brouillon dans `src/data/dialogues/baggersee*.fr.js`.

## Questions ouvertes
1. **Faits à vérifier et à sourcer**, avant d'écrire un texte en jeu :
   - le Baggersee est une ancienne gravière, et le sens de « Bagger » ;
   - les lignes de tram de l'arrêt Baggersee (A et E ?) et le nom de la voie (avenue de Colmar ?) ;
   - le projet de transformation du centre (ZAC Baggersee, source strasbourg.eu) ;
   - la commune exacte de chaque rive.
2. **Designs à faire** (Cowork) :
   - les 4 sbires du lac (Sauveteur Premium, drone-bouée péage, sac-méduse, Élagueur BlingCo) ;
   - le radeau « Lake Lounge », les pompes, l'arbre en plastique, la maquette du hall ;
   - les PNJ baigneurs ;
   - les planches de décor du lac (coucher de soleil) et du centre (nuit).
3. **Le Lake Pass** comme clé du chemin principal, et son gag au niveau 6 (pass de jour refusé la nuit) : d'accord ?
4. **L'entrée C**, très courte (Stork puis le boss) : on la garde comme récompense, ou on ajoute un verrou (ex. badge de nuit
   à prendre dans la réserve) ?
5. **L'énigme de l'enseigne** : quelles lettres éteintes dans « LAKE MALL » ? Le filet « anti-nuisibles » sur le nid
   convient-il pour justifier l'énigme ?
6. **La nage limitée aux plans d'eau `swim`** (pas dans l'Ill ni le Rhin) : d'accord ?
7. **Valeurs de départ** : nage 60 %, endurance 10 s, air 12 s, ½ bretzel par tasse bue. À régler en jouant.
8. **La fin du niveau 6** (pompes coupées, le lac remonte) : d'accord pour ce moment d'histoire ?
9. **Ordre de campagne** : `decisions-chapitre1.md` découpait aussi le Port du Rhin et Kléber en abords + intérieur.
   Le tableau de `decisions.md` garde le Port du Rhin et Kléber en un seul niveau chacun (tels qu'ils sont construits) :
   à confirmer.

## Citations de Maxime
« Garder l'absurde » (déc. 12) · « Baggersee avant le Kalt » (déc. 13)
