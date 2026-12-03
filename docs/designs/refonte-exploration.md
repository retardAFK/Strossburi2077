# Refonte « exploration + toon » des niveaux

Statut : **plan en cours de réalisation** (02/12/2026), demandé par Maxime : « tout habiller en toon » et
« des niveaux avec de l'exploration, pas de la ligne droite », en gardant un scénario et un gameplay cohérents.
Branche `style/toon-ww`, rien n'est poussé sans validation. Style : `docs/designs/style-toon.md`.

## Ce qui ne change pas
- L'histoire, l'ordre des niveaux (`docs/decisions.md`), les objets et l'ordre où on les obtient, les compagnons,
  les boss et leurs combats, les mécaniques (énigmes, infiltration, barque, grappin, flèches).
- Les règles de contenu (CLAUDE.md §3). Faits historiques : sourcés et relus par Maxime avant d'être affichés.
  Nouvelles répliques : brouillons dans `src/data/dialogues/<niveau>.fr.js`.
- Un nouveau personnage passe d'abord par une planche (CLAUDE.md §6), il reste en placeholder en attendant.

## Ce qu'un niveau doit avoir (grille de relecture)
1. **Un carrefour** : au moins une zone d'où partent 2 ou 3 branches faisables dans l'ordre qu'on veut.
2. **Une boucle** : un raccourci qui se débloque et ramène vers une zone déjà vue (pas de retour à pied en entier).
3. **Un retour avec un objet** : un passage vu tôt, impossible au début, qui s'ouvre avec l'objet obtenu dans le niveau
   (bretzel sur une borne lointaine, flèche sur une cible ou une corde, grappin sur un anneau, Stork ou Dylagne).
4. **Des secrets** : les 3 écharpes du niveau (décision du 23/11), plus coffres, caisses de flèches, plaques.
5. **Des repères réels** : on reconnaît le lieu (Ponts Couverts, barrage Vauban, Meinau, Rhin tortu, Kléber…).
6. **Plus de maquette grise** : blocs étiquetés et placeholders remplacés par des pièces toon.

## Audit (02/12/2026) : où on en est
| Niveau | Linéarité (1 couloir … 5 ouvert) | Gris / placeholders |
|---|---|---|
| Petite France | 1 : portes qui se referment, aucune bifurcation | décor déjà en .glb ; pile du pont, four, façade du cliffhanger en blocs |
| Meinau abords | 3 : 3 entrées, mais rien à découvrir ; fuite au nord du stade | tout en blocs gris étiquetés ; 5 figurants placeholders (**refait le 02/12**, voir plus bas) |
| Meinau intérieur | 3 : anneau et verrous à l'arc ; loges vides, kop en cul-de-sac | tout en blocs gris ; ancien du kop, le kop, buvetiers |
| Port du Rhin | 1 : chaque passage fermé par l'étape d'avant | décor en toile de fond seulement ; grues invisibles ; docker, marinière, mouette |
| Marché 2000 | 2 : 2 routes vers les rayons, le reste droit | intérieur générique ; cliente, employé, SCN |
| Kalt | 1 (version `main`) ; **PR #45 ouverte** (abords + intérieur, brief validé du 23/11) | public techno, projecteur |
| Place Kléber | 2 : tampons et verrous dans l'ordre libre | chalets en blocs ; statue, peuple parqué, générateur, foule du final |

Contrainte moteur : le sol est plat (y = 0). Un « étage » = une zone à part, reliée par un passage scripté
(comme la cuisine de l'ASR-67).

## Étape 0 : fondations (avant de déplacer des salles)
- **Tests** : `warpTo(nom)` dans `tests/helpers.mjs` au lieu de « N fois F2 » ; ennemis comptés par groupe ;
  coffres et plaques visés par `id`. Ajouter une salle ne doit plus casser les tests de boss.
- **Portes** : une apparence par type (rideau métallique, palissade, grille, porte de service) dans `World.js`.
- **Abords de la Meinau** : fermer la fuite au nord du stade (talus de la voie ferrée).

## Par niveau (propositions retenues, dans l'ordre de travail)
### 1. Petite France (2067)
- Les portes ne se referment plus derrière l'Ultra (sauf l'arène, pendant les vagues).
- **Boucle** : un passage à sens unique du barrage Vauban vers le quai haut, ouvert au levier côté barrage.
- **Retour au bretzel** : bornes et cibles hors de portée dans la ruelle et à l'écluse, vues avant d'avoir le bretzel ;
  elles ouvrent des recoins (écharpes, soin).
- **Recoin à la barque** : un quai bas caché, accessible seulement quand l'eau est basse.
- **Carrefour** : une ruelle optionnelle avant l'écluse, avec des enseignes en fer forgé « sous licence » à restaurer.
- Habillage : pile du pont, four, Serveur central ; façade du cliffhanger avec `decor_meinau_ext`.

**Fait (02/12/2026)** : la **rive ouest** (`layout-rive.js` + `rive.js`, test `petite-france-rive`), branche facultative
depuis le quai A de l'écluse : rue du Bain-aux-Plantes → place Benjamin-Zix (carrefour, terrasse sous licence : 3 sbires,
écharpe) → cour de la winstub (fermée tant que la winstubière est en cage, écharpe + soin) → bord de l'Ill (2 serveurs,
rambarde) → cave de tanneur (borne sur la pile, au bretzel : écharpe) → passerelle vers le barrage (grille ouverte au levier
côté barrage : boucle). Portes de l'entrée et du péage rouvertes après les vagues. Écharpe en .glb (`tools/blender/echarpe.py`).
Reste : recoin à la barque, enseignes en fer forgé, habillage de la pile, du four et de la façade du cliffhanger.
Plan vu de dessus : `node tools/plan.mjs petite-france`.

### 2. Meinau, abords (2026)
- Garder les 3 entrées (A portique, B accréditation, C raccourci) ; fermer la fuite nord.
- **Retour au bretzel** : bornes derrière les clôtures du parc et des jardins (cabanes, écharpe, soin).
- Indices visibles pour l'entrée C (graffiti SCN, PNJ qui oriente).
- **Boucle de la berge** à sens unique (rive est → terrain vague).
- Habillage : `decor_meinau_ext` pour le stade, tram, parking, parc, berge, chantier, en toon.

**Fait (02/12/2026)** : décor toon complet (`tools/blender/abords_{stade,quartier,objets,rive}.py` → 17 modèles `ma_*.glb`,
posés par `layout-decor.js`) : stade (tribune sud en fuselages, bardage beige et pylônes, portique BlingCo), tram à l'arrêt
Krimmeri et avenue de Colmar, talus de la voie ferrée, maisons du sud, voitures, arbres, jardins familiaux, chantier, centre
d'entraînement, deux passerelles. Sols de jour (herbe, enrobé, dalles, gravier, terre). Fuites fermées (nord du stade, deux trous du
Rhin tortu, sud du centre). Rhin tortu en plans d'eau continus (`systems/Water.js`). **Retour au bretzel** : la parcelle saisie
par BlingCo dans les jardins (borne au milieu, hors de portée à pied et de l'écharpe → grille, écharpe, soin). **Boucle** : la rive
est (chemin gardé le long du centre) mène au pont du parc, verrouillé côté rive est (levier). Indice de l'entrée C : graffiti
« LE KOP, PAR ICI » près de l'alcôve. Reste : les figurants (supporters, habitante, jardinier) en placeholders, en attente de planche.

### 3. Meinau, intérieur
- **Les deux branches de l'anneau demandent l'arc** : terminal déplacé dans les sous-sols, derrière le verrou
  (c'est la boucle du plan validé, « terminal sous-sols »).
- **Loges VIP habitées** : la loge d'où le pilote dirige l'hydre (coffre de flèches, plaque sur le stade à sourcer).
- **Raccourci** kop → pelouse une fois le tifo déployé (portillon de la balustrade), sans contourner la herse du boss.
- Habillage : `decor_meinau_bol` (pelouse, sièges, tribunes), coursives, buvettes, vestiaires.

**Fait (02/12/2026)** : décor toon (`tools/blender/interieur_bol.py` : pelouse, tribunes en gradins bleus, toit, LED BlingCo, kop ;
`interieur_salles.py` : coursive, local du kop, loges, vestiaires, sous-sols → 6 modèles `mi_*.glb`), matières de jour (pelouse
tondue, béton clair, enceinte au bandeau bleu et blanc, faïence). **Carrefour** : la coursive ; une fois l'arc en main, kop, sous-sols
et loges dans l'ordre qu'on veut. Le **terminal** est dans les sous-sols, derrière le verrou (les deux moitiés de l'accès pelouse
demandent l'arc). **Boucle** : le vomitoire du kop, grille côté coursive sud, levier côté kop (à la place du portillon vers la pelouse,
qui aurait contourné le déclencheur du boss). **Loges habitées** : bar, salons, vitrines « souvenirs du club » à vendre, pupitre de
l'hydre, caisse de flèches-bannières et soin. 4 répliques en brouillon. Pas de plaque historique (à sourcer d'abord).
Reste : anciens du kop, le kop, buvetiers en placeholders (planches de personnages à faire).

### 4. Port du Rhin
- **Carrefour du bassin** : le quai mène au moulin, aux conteneurs et à une 3ᵉ branche (péniche des mariniers).
- **Retour au grappin** : anneaux sur les bollards pour traverser le bassin ; pile VENDU cachant un recoin.
- **Deux routes vers le chantier** : les grues, ou un labyrinthe de conteneurs à tirer.
- **Boucle** : passerelle du quai d'en face vers le quai de départ.
- Habillage : moulin, grues visibles, péniches ; repères en fond (passerelle des Deux Rives, rive de Kehl).

**Fait (03/12/2026)** : `bassin.js` + `layout.js` refait (test `port-rhin`). Le bassin devient le carrefour à la sortie du moulin :
quai est (péniche des mariniers au milieu du bassin : on y monte au grappin par le mât, on en repart par les bollards des deux
quais ; soin, écharpe), pile de pancartes VENDU à tirer au grappin devant un recoin des entrepôts (écharpe), dédale de conteneurs
(un conteneur à tirer : 2ᵉ route vers le quai d'en face, écharpe), passerelle levante au-dessus du canal, baissée au levier côté
quai d'en face : retour au bassin (la boucle ramène au carrefour, pas au quai de départ). Décor toon : `tools/blender/port_*.py`
(planches `port_objets`, `port_engins`, `port_quais`, `port_chantier`, `port_fond`), d'après le décor validé du moulin (pierre beige, tour
carrée, silos, bardage rouge, grues jaunes) ; murs du moulin en pierre (texture `pierre`). Plan : `node tools/plan.mjs port-rhin`.

### 5. Marché 2000
- **Ouverture dans les rues** autour du bloc (ce que `decor_marche2000` modélise déjà) ; le magasin vu de la rue.
- **Rayons en quadrillage** ; une caméra coupée au court-circuit ouvre une chambre froide (écharpe).
- **Boucle** : échelle de secours du toit vers la cour ; perchoirs de Stork pour revenir chercher des objets.
- Le marché noir ressort aussi vers la réserve.

### 6. Kalt
- Attendre la fusion de la PR #45, puis la rebaser et y appliquer la grille : double entrée de la cave (soupirail),
  trappe du toit avec Stork, boucle cave → arrière-cours.

### 7. Place Kléber
- **Place en étoile** autour de la statue : les 3 tampons dans 3 directions reconnaissables
  (Aubette au nord, rue des Grandes Arcades, Homme-de-Fer).
- **Plusieurs façons de passer les péages** (borne, barrière tirée au grappin, grosse caisse de Dylagne).
- Secrets aux flèches (bâches à brûler, drone publicitaire, perchoir de Stork) ; raccourci de l'Aubette vers les péages.
- Pas de secret dans le caveau sous la statue (sépulture).

## À valider par Maxime
**Validé le 02/12/2026** : tous les designs faits jusque-là (style toon des 72 modèles, écharpe, rive ouest de la
Petite France, décor des abords de la Meinau : planches `abords_{stade,quartier,objets,rive}`).
Puis l'intérieur du stade (planches `interieur_bol`, `interieur_salles*`, captures en jeu), validé le même jour.
**Validé le 03/12/2026** : le Port du Rhin (parcours autour du bassin, planches `port_{objets,engins,quais,chantier,fond}`,
captures en jeu) : moulin en pierre beige, boucle vers le bassin, repères réels simplifiés et rapprochés, bâche « BlingCo LOFTS ».
- Le plan ci-dessus, niveau par niveau (captures avant / après à chaque niveau).
- Les faits historiques ajoutés (pont du Faisan, barrage Vauban, stade) avant affichage.
- Les nouveaux designs de personnages (docker, marinière, anciens du kop, buvetiers, public…).
- Le sort de la PR #45 (Kalt) avant d'y toucher.
