# Compagnons invocables : Stork et Dylagne
Statut : validé (21/11/2026, par Maxime, dans Cowork)
Type : compagnons

Modèles : `assets/models/stork.glb`, `assets/models/dylagne.glb` (générés par `tools/blender/compagnons.py`,
ne pas éditer à la main) · Planche : `docs/designs/compagnons.png`
Style validé : mélange « supporters du kop » + « membres de SCN ». Expression : **cris + bulles d'icônes**, aucun texte.

## Stork, la cigogne (rôle : attaquante)
- Cigogne d'Alsace : plumage blanc, rémiges et queue noires, long bec et pattes rouge-orangé.
- Kop : écharpe bleu-blanc. SCN : lunettes de vol à verres cyan + oreillette.
- Taille : arrive à la taille de l'Ultra (≈ 1,1).
- Pivots : `root`, `body`, `legN/legF`, `wingN/wingF` (battements), `neck`, `head`, `beak` (point d'impact du piqué).

## Dylagne, le ragondin (rôle : « heal et dégât de zone »)
- Ragondin trapu : pelage brun, ventre clair, incisives orange, moustaches, queue plate.
- Kop : bob bleu-blanc + **grosse caisse de tribune** sur le ventre avec mailloche → coup de grosse caisse = onde de choc de zone.
- SCN : sacoche noire à croix cyan sur le dos (soin) + antenne bricolée.
- Taille : aux genoux de l'Ultra (≈ 0,6).
- Pivots : `root`, `body`, `legN/legF`, `tail`, `head`, `drum` (centre de l'onde de choc), `pack` (origine de l'effet de soin).

## Gameplay (tranché le 21/11/2026, détail dans `docs/decisions.md`)
Stork au Baggersee (centre commercial, à la place du Marché 2000), Dylagne au Kalt ; invocation partout avec recharge (+ endroits spéciaux d'énigme) ;
un seul à la fois ; un bouton par compagnon.

## Citations de Maxime
« Attaquante » · « Heal et dégât de zone » · « mélange 1 et 3 » · « Cris + bulles d'icônes » · « parfait »
