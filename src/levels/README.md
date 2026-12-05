# src/levels — les niveaux (des données + des scripts)

`index.js` est le registre (+ `CAMPAIGN` : l'ordre de la partie 1, niveaux déjà inscrits) : pour chaque niveau, `layout`, `script`, `texts`, `subtitle`, `models` (les `.glb` à charger)
et `types` (les classes que layout et script peuvent créer). Le niveau est choisi par `?level=<id>` (défaut : `DEFAULT_LEVEL`).
`sword: false` : l'Ultra commence sans l'épée de satin (la Petite France, où il la gagne, et l'ancien prototype) ; sinon il l'a.

| Dossier | Niveau |
|---|---|
| `petite-france/` | Niveau 1, Petite France (futur) : `layout.js` (données, + `layout-rive.js` pour la rive ouest), `script.js` qui branche `salle1.js` … `salle5.js` et `rive.js` (exploration facultative) |
| `meinau-abords/` | Niveau 2, la Meinau en 2026, abords du stade (habillés en toon) : `layout.js` (zones ouvertes, Rhin tortu, bords fermés, entrées A/B/C), `layout-decor.js` (modèles `ma_*.glb`), `script.js` (stewards du parvis → portique A, borne du parking → issue C, grille B, parcelle saisie au bretzel, pont du parc au levier, PNJ) |
| `meinau/` | Niveau 3, la Meinau en 2026, intérieur du stade (habillé en toon) : `layout.js` (anneau, tribunes, annexes), `layout-decor.js` (modèles `mi_*.glb`), `arrivee.js` (entrée A/B/C de la sauvegarde, stewards, buvettes, verrous Arc-Drapeau), `local.js` (Arc-Drapeau, tuto de tir), `kop.js` (tifo, tribune ouest), `annexes.js` (loges VIP, sous-sols et terminal, vomitoire du kop au levier), `acces.js` (tifo + terminal → tunnel), `pelouse.js` (boss Egboehly) ; répliques dans `data/dialogues/meinau.fr.js` |
| `port-rhin/` | Niveau 4, le Port du Rhin en 2026 (habillé en toon) : `layout.js` (quais, bassin, canal, dédale), `layout-decor.js` (modèles `prh_*.glb`), `quai.js` (agents, palissade), `moulin.js` (gaffe-grappin, bief, caisse), `bassin.js` (carrefour, péniche des mariniers au grappin, pile VENDU, dédale, passerelle levante au levier : boucle), `conteneurs.js` (conteneur, grues au-dessus des péniches), `chantier.js` (boss le Promoteur) |
| `baggersee-abords/` | Niveau 5, le Baggersee en 2026 : le lac au coucher de soleil (habillé dès la maquette) : `layout.js` + `layout-decor.js` (modèles toon réutilisés) + `layout-swim.js` (le lac nageable, bouées, spots de plongée, gravière et conduite sous l'eau), `sky.js` (lumière par étapes), `depart.js` (tram, parking, grille du parvis → entrée A), `plage.js` (2 vagues → plage libérée, tuto de nage), `lac.js` (ligne « Zone Premium », drones, radeau → Lake Pass, quai des pompes, grille au grappin → conduite → entrée B), `foret.js` (gravière, Arbre Premium, barrière = boucle, arbre creux → entrée C) |
| `baggersee/` | Niveau 6, le Baggersee en 2026 : le centre commercial « BlingCo Lake Mall » la nuit (reprend le Marché 2000, habillé en toon) : `layout.js` + `layout-decor.js` (modèles `bm_*` de `tools/blender/mall_*.py`, collisions du mobilier, panneaux, parking et lac vus de dehors), `arrivee.js` (entrée A/B/C de la sauvegarde), `infiltration.js` (« repéré ! » → retour au début de la salle), `arriere.js` (Lake Pass refusé, vigiles à lampe, néons à casser, fumigènes), `galerie.js` (maquette du projet → écharpe + trappe, retour par l'escalier avant : bannière au piqué de Stork, grille des caisses ; `passage()` scripté), `marchenoir.js` (passage optionnel derrière la porte violette), `rayons.js` (chariots-robots, caméras-scanners, palettes), `reserve.js` (planque de SCN, 2 vagues, arrivée B), `toit.js` (enseigne « LAKE MALL » → Stork, arrivée C, escalier avant), `caisses.js` (boss le Gérant de nuit) |
| `kalt-abords/` | Niveau 7, le Kalt la nuit en 2026, les abords (maquette grise) : `layout.js` (rue, grille, cour, Kalt révélé, ruelle, arrière-cours), `script.js` (videurs, robots-cordons du portique → entrée « cour », palettes → soupirail → entrée « cave », toit fermé) |
| `kalt/` | Niveau 8, le Kalt la nuit en 2026, l'intérieur (maquette grise) : `arrivee.js` (entrée cour ou cave, escaliers), `main.js` (rythme + lumières), `etage.js` (Mezza, régie → porte de la cave, artspace), `cave.js` (Dylagne, rideau du Carré VIP), `piste.js` (boss le Magnat) |
| `kleber/` | Niveau 9, la place Kléber la nuit en 2026, fin de la partie 1 (maquette grise) : `peages.js` (borne du péage à pirater ; Stork et Dylagne rejoignent l'Ultra), `chalets.js` (labyrinthe : 3 tampons officiels, flèche enflammée, neige payante, étal au grappin, horloge de la signature), `sapin.js` (3 verrous : Stork, Dylagne, court-circuit), `estrade.js` (boss Marco CeKlair, faux final, paradoxe, « À suivre ») |
| `meinau-ouest/` | Prototype : tribune ouest de la Meinau (futur), boss Directeur ; recyclé plus tard dans le final (`docs/decisions.md`) |
| `bac-a-sable/` | Salle grise de réglage (`?level=bac-a-sable&debug=1`) : cibles, mannequins, fossé, grille, mur haut ; donne le bretzel et l'arc |

**`layout.js` = DONNÉES uniquement** : `zones` (rect + `cam`), `floors`, `walls`, `blockers`, `doors`, `gates`, `waters`,
`switches`, `plaques`, `objects: [{ type, ... }]`, `props` (`.glb`), `ads`, `neons`, `lights`, `opening` (cinématique),
`warps` (points de passage de F2 en debug). Rectangles `[x0, x1, zHaut, zBas]` ; z négatif = vers le fond.
Sols : `y` pour poser un sol sur un autre (allée sur l'herbe). Eaux : `tex`, `bank`, `walk` (voir `systems/Water.js`) ;
des rectangles d'eau qui se touchent forment une seule rivière. Portes : `style`, `color`, `h` (voir `systems/Doors.js`).

**`salleN.js`** : événements scénarisés, avec l'API de `Game` : `trigger(rect, fn)`, `spawn(type, x, z, groupe, {face})`,
`onGroupCleared(groupe, fn)`, `say(lignes, suite)`, `setCheckpoint(x, z, face)`, `playCutscene(...)`, `win(texte)`,
et le bus (`E.on('puzzle:solved:<g>', …)`). Chaque salle répond aussi à `debug:warp` pour se remettre en état.

## Ajouter un niveau
1. Fiche du lieu validée dans `docs/designs/niveau-<id>.md` (sinon on ne commence pas).
2. `levels/<id>/layout.js` + `script.js` (+ un `salleN.js` par salle), maquette grise d'abord, `warps` pour F2.
3. L'inscrire dans `levels/index.js` (`models`, `types`, `texts`) sans toucher au moteur.
4. Textes dans `data/texts.fr.js` (ou brouillons de dialogues, voir le prompt 05), réglages dans `data/tuning.js`.
5. Tests : parcours du niveau (modèle : `tests/niveau1.test.mjs`) et un test par boss.
