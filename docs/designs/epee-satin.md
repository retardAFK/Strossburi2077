# L'épée de satin
Statut : validé (02/12/2026, par Maxime : variante B, au même moment que le bretzel, remplace l'écharpe-fouet, nom
« l'épée de satin »)
Type : arme (évolution de l'arme de départ, l'écharpe en satin bleu et blanc)
Rôle en jeu : aux Ponts Couverts (niveau 1, salle 3), au moment où l'Ultra reçoit le bretzel-boomerang, son écharpe devient
l'épée de satin. Elle remplace l'écharpe-fouet pour le reste du jeu : même bouton {attack}, même combo, plus une attaque chargée.

Modèle : `assets/models/epee_satin.glb` (généré par `tools/blender/epee_satin.py`, ne pas éditer à la main).
Planche : `docs/designs/epee-satin.png`. Poses : `tools/blender/epee_mouvements.py` (rendus `tools/blender/out/epee_mvt_*.png`).
Les variantes A « Écharpe tendue » et C « Sabre-écharpe » sont écartées (proposition du commit 87c784b).

## Apparence (variante B « Lame de tribune »)
- Lame d'acier `#d4dae8` à gouttière bleue `#1f5fd0`, pointe en acier.
- Garde droite acier foncé `#8e96ac`, l'écharpe nouée dessus (nœud bleu). Pommeau rond acier.
- Poignée enroulée de satin bleu et blanc (motif `satin_bw`).
- Longue traîne d'écharpe derrière le pommeau : 5 tronçons bleu / blanc et des franges blanches. Elle flotte et dessine les coups.
- Taille ≈ 1,35 (l'Ultra toon ≈ 2,25). L'Ultra garde son écharpe au cou : son look ne change pas.

## Pivots du .glb
`epee` (poignée, origine) · `tip` (pointe : la traînée du coup la suit) · `tail` (traîne d'écharpe, balancée en jeu).
Repère Blender : lame vers +Z, plat de la lame dans le plan XZ.
- En main : pivot `handN`, position (0,03 ; 0 ; −0,08), rotation (0, 150°, 0), plus la rotation du poignet `roll` de chaque pose.
- Dans le dos : pivot `torso`, position (−0,33 ; 0,05 ; 0,75), rotation (35°, 180°, 0).

Ces valeurs sont dans `TUNING.epee` ; `entities/player/EpeeSatin.js` les convertit en repère Three.

## Mouvements (planche, repris tels quels en jeu : `entities/player/SwordMoves.js`)
- **Garde** : lame devant, pointe haute.
- **Combo de 3 coups** ({attack}) :
  1. taille de droite à gauche ;
  2. revers ;
  3. coup vertical à deux mains, avec une onde au sol.

  Chaque coup passe par 3 poses (armé, impact, fin), et une traînée blanc → bleu suit la pointe.
- **Charge** : {attack} encore maintenu à la fin d'un coup. La lame basse derrière se charge : l'Ultra marche lentement,
  la lame s'éclaire, puis la pointe scintille. **Relâcher** une fois chargée déclenche le **tourbillon**, un tour complet
  qui touche tout autour. Relâcher trop tôt ne fait rien ; la roulade annule.
- **Dans le dos** pendant la visée et le tir à l'arc ; elle revient en main pour frapper.

## La transformation (cinématique, `entities/player/Transfo.js`)
Coffre du péage ouvert → bretzel-boomerang. La winstubière entend les commerçants chanter dans les tours (brouillon `pf.epee.1`).
Puis la cinématique en 4 temps (≈ 4,6 s, passable) :
1. l'Ultra tend l'écharpe à deux mains, le geste du chant ;
2. il la lève, elle se raidit ;
3. un ruban de lumière s'enroule, un cercle s'allume au sol ;
4. l'épée de satin apparaît, brandie.

Ensuite : bannière « ÉPÉE DE SATIN », répliques `pf.epee.2` et `pf.epee.3` (brouillons), tutos de l'épée et du bretzel, puis le
Videur-Maître d'hôtel. Les niveaux suivants commencent avec l'épée (`sword: false` seulement pour la Petite France et l'ancien
prototype `meinau-ouest`, dans `levels/index.js`).

## Réglages (`TUNING.epee`, valeurs de départ)
- **Combo** : les mêmes valeurs que l'écharpe (`TUNING.player.combo` : 1 / 1 / 2 dégâts). Les boss sont réglés avec, et l'épée
  arrive dès le niveau 1. À revoir à l'étape des réglages.
- **Charge** : 0,8 s, marche à 45 % de la vitesse.
- **Tourbillon** : 2 dégâts, portée 3,2, recul 12, 0,45 s.
- **Onde du 3ᵉ coup** : visuelle seulement.

## Textes
- **Bannière** : `TEXTS.pf.epeeGot`. **Tuto** : `TEXTS.pf.epeeTuto`, avec sa version tactile.
- **Bouton tactile** : il passe de ÉCHARPE à ÉPÉE (`TEXTS.touch.sword`).
- **Indices du Videur** : « l'épée » au lieu de « l'écharpe ».

## Encore ouvert
- Les répliques `pf.epee.*` (brouillons, à relire).
- Les dégâts de l'épée (étape des réglages).
- Les énigmes à la lame (rubans « Propriété BlingCo », cordes) pour la partie 2.
- Les bulles « ANTI-ÉCHARPE ! » des cibles et des sbires gardés : on les garde (l'épée est faite de l'écharpe) ou on les renomme ?

## Citations de Maxime
« peux tu rajouter une phase ou l'echarpe deviens une épée echarpe stp ? validons les designs de l'épée stp mouvement apparence etc »
« B le moment c'est au meme moment que le bretzel elle remplace l'echarpe fouet, le nom c'est l'épée de satin »
