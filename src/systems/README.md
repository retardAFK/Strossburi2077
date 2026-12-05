# src/systems — règles de jeu génériques

Réutilisées par tous les niveaux. Dépendent de `core/` et de `data/`, jamais des entités ou des niveaux précis.

| Fichier | Rôle et API |
|---|---|
| `World.js` | Construit le décor depuis `layout.js` : sols (`sky`, `y` pour poser un sol sur un autre), murs, `blockers`, portes (`setDoor`), lasers (`setLaser(id, on, quiet)`), herses (`setGate`), eaux (`setWaterLevel`), props `.glb` (`setPropVisible`, `removeProp` : props à `id` ; les autres sont fusionnés par `core/StaticBatch.js`), hologrammes, tables, blocs, écrans |
| `Doors.js` | Apparence et animation des portes du layout selon `style` : `rideau` (défaut, s'enroule), `palissade` et `grille` (s'enfoncent dans le sol), `porte` (battant de couleur `color` sous un linteau). `h` : hauteur propre. Le jeu ne lit que `open` et `box` |
| `Water.js` | Plans d'eau du layout (`waters`) : surface animée (`tex`, `eau` par défaut), berges (`bank`) seulement côté terre, si bien que plusieurs rectangles qui se touchent forment une rivière ; `walk` : pas de collision (dessous d'une passerelle) ; `swim` : eau nageable (`Swim.js`) |
| `Textures.js` | Textures procédurales en pixels (`TEX.paves`, `gres`, `carrelage`, `eau`…, de jour : `herbe`, `asphalte`, `dalles`, `gravier`, `terre`, `riviere` ; stade de 2026 : `pelouse`, `coursive`, `enceinte`, `faience`), panneaux holo, silhouette |
| `TexturesLac.js` | Matières du Baggersee, le lac, ajoutées à `TEX` : `sable`, `lac`, `berge` (trace blanche de l'ancien niveau), `mall`, `immeuble`, `rouille`, `pompe`, `filet` |
| `TexturesMall.js` | Matières du BlingCo Lake Mall (niveau 6), ajoutées à `TEX` : `mallSol`, `mallMur`, `hyperSol`, `hyperMur`, `parpaing`, `quaiSol`, `noirMur`, `toiture`, `parkingNuit`, `lacNuit` |
| `Swim.js` | Nage et plongée (générique) : eaux `swim` du layout (collision 'swim' : l'Ultra y entre, `overWater`), endurance (bouées, rive), tasse bue → dernier appui ; `layout.swim` : bouées, spots de plongée / remontée (fondu vers un fond à part), poches d'air, courants ; HUD 'hud:gauge' / 'hud:tint' |
| `Combat.js` | `swing(attaquant, {range, arc, dmg, knock, targets, hitSet})`, `blast(x, z, r, dmg, knock, cibles)` |
| `Interact.js` | `interact(e, texte, portée)` → true si E à portée (l'objet le plus proche a la main) ; `clearPrompt(e)` |
| `Puzzle.js` | `TimedSwitchGroup` (interrupteurs à minuterie), `OrderedSequence` (cibles dans l'ordre), `MultiState` (état à plusieurs niveaux) |
| `Inventory.js` | `give(objet)`, `has(id)`, `equipped`, changement d'objet ; clic droit / F → `use()` de l'objet équipé (interface `items/Weapon.js`) |
| `Dialog.js` | File de répliques à machine à écrire ; `game.say(lignes, suite)` ; les jetons `{use}`… sont remplacés |
| `Hud.js` | Vie, zone, barre de boss (`showBoss`, `setBoss`), bandeaux (`banner`), indication d'action, sous-titres, fondu, glitch |
| `Prompts.js` | Dernier appareil utilisé ; `format(texte, 'html' | 'text')` remplace `{action}` par une icône ou un libellé |
| `Menus.js` | Titre, pause, « passer », écran « Commandes » (deux colonnes clavier / manette) |
| `Cutscene.js` | Plans de caméra + sous-titres minutés ; lancé par `game.playCutscene(plans, sous-titres, suite, tick)` ; `tick(t, dt)` facultatif anime ce qui est à l'écran (les entités sont figées) |
| `Progress.js` | Campagne de la partie 1 : sauvegarde locale (niveau, objets, flèches, compagnons), « Continuer / Nouvelle partie », `complete(texte)` → niveau suivant |
| `Stealth.js` | Infiltration : `spots(game, guetteur, angle, { range, cos, litRange })` (faisceau, obstacles via `clearLine`, fumée `inSmoke`, lumières `isLit`) |
| `Beam.js` | Faisceau visible au sol (`beamMesh`, `beamAlert`) pour les guetteurs |
| `Placeholder.js` | `placeholder(game, nom, hauteur, 'perso' \| 'boite')` : silhouette grise étiquetée pour tout élément sans design validé |
| `Animator.js` | `pose(holder, {pivot: degrés})`, `walkPose`, `walkBob`, `tint` (télégraphie). En plus de l'avant / arrière : `tw` (buste qui pivote), `swN/swF` (bras qui balaie), `abN/abF` (bras écarté), pour les coups d'épée |
| `Fx.js` / `Particles.js` | Réticule, ondes de choc, étoiles, bulles de texte ; `particles.burst(x, y, z, n, couleur, vitesse)` |

Événements émis / écoutés : voir `docs/EVENTS.md` (`hud:*`, `input:*`, `puzzle:*`, `switch:*`, `target:*`, `state:*`, `inventory:changed`).

## Ajouter une brique d'énigme générique
1. Dans `Puzzle.js` : une classe avec `removed = false` et `update(dt)`, qu'on ajoute avec `game.add(...)`.
2. Elle écoute des événements d'entités (`switch:on`, `target:hit`…) au lieu de garder des références directes.
3. Elle émet `puzzle:progress:<groupe>`, `puzzle:failed:<groupe>`, `puzzle:solved:<groupe>`.
4. Chiffres dans `data/tuning.js`, textes (bandeaux) dans `data/texts.fr.js`.
5. L'utiliser dans un `levels/<id>/salleN.js`, ajouter un test dans `tests/enigmes-*.test.mjs`, relancer `node tools/list-events.mjs`.
