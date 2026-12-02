# Épée-écharpe
Statut : brouillon (proposition du 02/12/2026, à valider par Maxime). Rien n'est intégré en jeu.
Type : arme (évolution de l'arme de départ, l'écharpe en satin bleu et blanc)
Rôle en jeu : à un moment fort de l'histoire, l'écharpe de l'Ultra devient une épée. Elle remplace le combo de l'écharpe
(même bouton {attack}) et ajoute une attaque chargée.

Scripts : `tools/blender/epee_echarpe.py` (apparence, 3 variantes) · `tools/blender/epee_mouvements.py` (poses, variante A ;
`S3K_VAR=B` ou `C` pour une autre). Rendus : `tools/blender/out/epee_*.png`. **Pas d'export `.glb`** tant que la variante
n'est pas choisie. Planche validée → `docs/designs/epee-echarpe.png`.

## Apparence : 3 variantes
- **A « Écharpe tendue » (recommandée)** : la lame EST l'écharpe, raidie. Bandes bleu / blanc, liseré blanc sur les deux
  tranchants, pointe blanche. Le nœud de l'écharpe fait la garde (deux pans), poignée enroulée en satin, un bout d'écharpe
  et ses franges pendent du pommeau. On comprend au premier coup d'œil que c'est l'écharpe : elle reste « arme de départ
  et signe de ralliement ».
- **B « Lame de tribune »** : lame d'acier à gouttière bleue, garde droite en acier où l'écharpe est nouée, longue traîne
  bleu et blanc qui flotte derrière le pommeau et dessine les coups. Plus « épée classique » : l'écharpe devient un accessoire.
- **C « Sabre-écharpe »** : lame courbe en bandes acier / bleu / blanc, garde ronde marine, blanc, bleu, franges au pommeau.
  Plus originale, mais la courbe se lit moins comme une écharpe.

Taille : ≈ 1,35 (l'Ultra toon ≈ 2,25). Couleurs : bleu `#1f5fd0`, blanc `#f6f8ff`, acier `#d4dae8` / `#8e96ac`, marine `#23263a`.
Pivots du futur `.glb` : `epee` (poignée, origine) · `tip` (pointe, suivie par la traînée) · `tail` (bout d'écharpe, animé en jeu).
Repère : lame vers +Z, plat de la lame dans le plan XZ. Tenue dans la main proche (`handN`), dans le prolongement de l'avant-bras.
L'Ultra garde son écharpe au cou : son look ne change pas, comme avec l'écharpe-fouet actuelle.

## Mouvements (planche `epee_mouvements`)
- **Garde** : lame devant, pointe haute (la pose `GUARD` actuelle d'`Ultra.js`, avec l'épée).
- **Combo de 3 coups** ({attack}, mêmes fenêtres d'enchaînement que l'écharpe) :
  1. taille horizontale de droite à gauche ;
  2. revers de gauche à droite ;
  3. coup vertical à deux mains, onde au sol et gros recul.
  Une traînée bleu et blanc suit la pointe.
- **Attaque chargée** : maintenir {attack} ≈ 0,8 s, la lame brille ; relâcher = **tourbillon** (touche tout autour).
- **Rangée dans le dos**, en diagonale (pivot `torso`), quand l'Arc-Drapeau ou la gaffe-grappin est en main. Elle ressort au
  coup suivant. Roulade, verrouillage, bretzel : inchangés.

## La « phase » : l'écharpe devient l'épée (planche `epee_transfo`)
Cinématique courte (≈ 4 s, `game.playCutscene`) en 4 temps :
1. l'Ultra tend l'écharpe à deux mains, le geste du chant en tribune ;
2. il la lève, elle se raidit ;
3. un ruban de lumière s'enroule autour, un cercle s'allume au sol ;
4. l'épée brandie brille.

Puis une bannière (texte à écrire dans `texts.fr.js`, brouillon relu par Maxime).

### Quand ? (à trancher)
1. **Place Kléber 2026, pendant Marco CeKlair (recommandé)**. C'est le niveau 7, la fin de la partie 1. À la dernière phase
   du boss, le peuple de la place (libéré par les tampons) entonne le chant, écharpes levées. Le chant de tout un peuple raidit
   le satin, et l'on finit le combat à l'épée.
   - Un vrai temps fort pour clore la partie 1.
   - La partie 2 (2067, plus dure) commence avec l'épée.
   - Le niveau 7 ne donne aujourd'hui aucun objet.
2. **Début de la partie 2, Petite France v2 (niveau 8, 2067)**. À l'arrivée du paradoxe, SCN fait de l'écharpe une épée avec
   un « satin à mémoire de forme ». On refait le niveau 1 avec l'épée, et la différence se sent. Mais c'est moins « mérité ».
3. **Meinau 2026, local du kop (niveau 3)**. Le thème est parfait (les anciens du kop), mais c'est trop tôt : l'écharpe-fouet
   n'aurait servi qu'un niveau et demi, et l'Arc-Drapeau se gagne déjà là.

## Gameplay (valeurs de départ, à régler en jeu, dans `tuning.js`)
- **Combo** (remplace celui de l'écharpe) :
  - dégâts 2 / 2 / 3 (au lieu de 1 / 1 / 2) ;
  - portée 3,2 / 3,2 / 3,6 (au lieu de 2,7 / 2,7 / 3,0) ;
  - arc plus large pour les coups 1 et 2 ;
  - onde du coup 3 : rayon 2.
- **Tourbillon** : 0,8 s de charge (l'Ultra marche au ralenti), 3 dégâts, rayon 3,5, recul fort.
- **Boss de la partie 2** : leurs PV seront à revoir avec l'épée. Ceux de la partie 1 ne changent pas (sauf la fin de Marco
  avec l'option 1).
- **Énigmes nouvelles** (partie 2) : la lame tranche les rubans de chantier « Propriété BlingCo » et les cordes ; le
  tourbillon active plusieurs interrupteurs disposés en cercle.

## À ajouter au moteur (après validation seulement)
- **Animations** (`systems/Animator.js`) : `pose()` ne tourne aujourd'hui chaque pivot que sur un axe (avant / arrière).
  Les coups d'épée demandent quatre rotations de plus, toutes à 0 par défaut pour ne rien changer aux poses existantes :
  - `tw` : le buste pivote (axe vertical) ;
  - `sw` : le bras balaie à l'horizontale ;
  - `ab` : le bras s'écarte sur le côté ;
  - `yaw` : tout le corps tourne, pour le tourbillon.
- **L'arme** : l'épée devient l'arme de base, hors du sélecteur d'objets. Traînée de la pointe dans `systems/Fx.js` ;
  onde et tourbillon dans `systems/Combat.js`.
- **Le modèle** : `assets/models/epee_echarpe.glb`, exporté par le script une fois la variante choisie.
- **Les tests** : `tests/epee.test.mjs` au bac à sable (combo, charge, tourbillon, épée dans le dos), plus le test du boss
  concerné.

## Questions ouvertes
1. Variante A, B ou C ?
2. Moment de la phase : option 1, 2 ou 3 ?
3. L'écharpe-fouet est-elle remplacée par l'épée (recommandé : un seul bouton d'attaque), ou peut-on encore la choisir ?
4. Nom en jeu : « Épée-écharpe » ?

## Citations de Maxime
« peux tu rajouter une phase ou l'echarpe deviens une épée echarpe stp ? validons les designs de l'épée stp mouvement apparence etc »
