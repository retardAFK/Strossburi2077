# Style toon (cel-shading façon GameCube)
Statut : brouillon (02/12/2026), à valider par Maxime
Demande de Maxime : « redesign all the assets by using blender and make it looking like zelda windwaker style ».

On reprend une **technique générique** de dessin animé en 3D (cel-shading 2 tons, contour encré, proportions
cartoon, aplats saturés), **jamais** un personnage, un motif ou un design d'un jeu existant (`CLAUDE.md` §3) :
pas de tunique verte ni de bonnet pointu, pas de volutes de vent ou de nuages signature, pas d'yeux copiés.
Chaque personnage garde **son identité validée** (vêtements, couleurs, accessoires, gag) : on change le
*rendu* et les *proportions*, pas le personnage.

## Ce que fait la lib (`tools/s3k_lib.py`, style `ww` par défaut, `S3K_STYLE=classic` pour l'ancien)
- `rbox` plus arrondies (biseau 0,34, 3 segments sur les grandes pièces) avec **normales analytiques** : faces
  plates bien plates, arêtes rondes → la limite lumière / ombre est propre.
- `sph` lisses (12 segments mini), `cyl` / `cone` lisses sauf les bouchons ; `box`, `prism`, `gable` à facettes.
- Planches : Eevee, cel-shading 2 tons (ombre teintée violet-bleu), contour encré de ~2 px, fond ciel.
  Rien à faire dans les scripts : `setup_scene` + `render_to` s'en chargent.
- `export_glb(sc, chemin)` : export qui marche dans Blender ouvert comme en arrière-plan.
- Visages : `on_ellipsoid(centre, rayons, yaw, pitch)` (point sur la tête), `toon_eye(b, parent, loc, w, h, yaw, look)`
  (grand œil : blanc ovale, pupille, reflet), `toon_brow(b, parent, loc, w, yaw, tilt, col)` (sourcil épais).

## En jeu (`src/core/Toon.js`, réglages `TUNING.toon`)
Même cel-shading sur tous les matériaux Lambert, contour encré autour des silhouettes, nuits bleu nuit (plus de
noir), matières procédurales en aplats, rendu 854×480 (hauteur d'image d'une GameCube).

## Règles de redesign (personnages)
- **Proportions** : tête ≈ 1/3 de la hauteur (héros, PNJ, sbires humains), 1/3,5 à 1/4 pour les adultes
  caricaturés (promoteur, magnat...). Jambes courtes, bras courts et épais, **grandes mains en moufle** (`sph` +
  pouce), **grands pieds / chaussures**. Les boss peuvent exagérer (gros ventre, petites jambes).
- **Hauteur totale** à ±10 % de l'ancienne (hitbox, verrouillage, barres de vie sont réglés dessus).
- **Pivots** : mêmes noms et même hiérarchie (`root, pelvis, torso, head, hipN/F, kneeN/F, shN/F, elN/F, handN/F`)
  + tous les pivots spéciaux lus par le code (`grep -rn "J\." src`). Le personnage regarde vers +X.
- **Visages** : grands yeux (`toon_eye`) sauf si le design validé les cache (lunettes, visière, écran) : alors
  sourcils expressifs. Gros nez rond pour les adultes, bouche simple. Les androïdes / robots gardent leur
  écran-visage, plus grand et plus rond.
- **Couleurs** : palette validée gardée, un peu plus saturée ; **pas de noir pur** (bleu nuit / aubergine
  `#1c1f30`, `#2a2238`), blancs un peu chauds. Motifs pixel « bruit » remplacés par des aplats ; motifs qui ont
  un sens gardés (kelsch, rayures de l'écharpe, code-barres, logos).
- **Formes** : `rbox` / `sph` plutôt que des `box` ; peu de petites pièces (< 0,03) sauf décalcomanies ;
  silhouette lisible de loin.

## Décors et objets
Mêmes matières et repères réels qu'avant (grès rose des Vosges, colombages, fuselages de la tribune sud...),
en version toon : volumes un peu plus épais et arrondis, encadrements de fenêtres plus marqués, couleurs plus
franches, pas de noir pur. Les décors 2026 restent **reconnaissables** (décision du 23/11).

## Le héros (référence)
`tools/blender/ultra.py` : hauteur ~2,25 (bassin 0,78), tête ~1/3, moustache en deux lobes, lunettes de soleil
arrondies, sourcils décidés, casquette ronde + losange RCS, grosses baskets. Réglages liés : `TUNING.arc.back`
(`torsoZ` = bassin), `TUNING.arc.hand`, `TUNING.gaffe.hand`.
