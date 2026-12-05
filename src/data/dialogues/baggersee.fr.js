// Dialogues du niveau 6 (le Baggersee, le centre commercial « BlingCo Lake Mall », la nuit, 2026). Repris du Marché 2000 :
// les répliques inchangées gardent leur statut (« auto — à relire par Maxime ») ; les nouvelles et les modifiées sont en
// brouillon. Satire de BlingCo Nuit (prix x10, le lac « absorbé »), jamais des employés, des baigneurs ni du quartier.
// Stork ne parle pas (cris et bulles d'icônes) : SCN parle pour elle.
// Relecture : node tools/dialogues-export.mjs → docs/dialogues/baggersee.md → dialogues-import.
export default [
  { id: "bag.parvis.1", who: "L'ULTRA", txt: "L'entrée principale. Mon Lake Pass ? Refusé : « accès de jour uniquement ». Je fais le tour par l'arrière.", status: "draft" },
  { id: "bag.arriere.1", who: "L'ULTRA", txt: "L'allée de service du BlingCo Lake Mall. Ça bouge : des robots-vigiles font leur ronde entre les conteneurs.", status: "draft" },
  { id: "bag.arriere.2", who: "TUTO", txt: "Reste hors des faisceaux. Sous un néon allumé, on te voit de loin : casse-les à l'arc ({throw}). Repéré ? Retour au début de l'allée.", status: "draft" },
  { id: "bag.arriere.3", who: "TUTO", txt: "Des flèches fumigènes ! Dans la fumée, les vigiles ne te voient plus. {arrow} : changer de flèche.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.galerie.1", who: "L'ULTRA", txt: "La galerie, rideaux baissés. Au milieu, la maquette de leur projet : le lac sous une verrière, des arbres en plastique, et trois petites pompes qui vident le lac miniature.", status: "draft" },
  { id: "bag.maquette", who: "L'ULTRA", txt: "Plus de pompes : le petit lac se remplit. Et le socle s'ouvre : une trappe, qui descend vers la réserve.", status: "draft" },
  { id: "bag.noir.1", who: "L'ULTRA", txt: "Le marché noir de BlingCo : les transats, les ballons de volley, les barbecues de la plage... revendus x10. Par ici, je ressors dans les rayons.", status: "draft" },
  { id: "bag.rayons.1", who: "L'ULTRA", txt: "Les rayons. Des chariots qui roulent tout seuls, des caméras qui scannent tout... même les allées vides.", status: "draft" },
  { id: "bag.entretien", who: "AGENT D'ENTRETIEN", txt: "Je fais les allées toutes les nuits. Les scanners, je les connais : derrière les palettes, ils ne te voient pas.", status: "draft" },
  { id: "bag.employe", who: "EMPLOYÉ DE NUIT", txt: "Vingt ans que je travaille ici. Maintenant, j'étiquette les étiquettes. Les caméras ? Une flèche court-circuit et elles dorment.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.quai", who: "L'ULTRA", txt: "Le quai de livraison, côté lac. Trempé, mais dedans. Et la réserve est occupée... par des amis.", status: "draft" },
  { id: "bag.reserve.1", who: "SCN", txt: "L'Ultra ! On tient la réserve depuis trois nuits. Attention, ils descendent !", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.reserve.2", who: "SCN", txt: "La réserve est à nous. Monte sur le toit : l'enseigne est éteinte, et là-haut, quelqu'un attend qu'on la rallume.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.gaine", who: "L'ULTRA", txt: "La gaine technique sort sur le toit. Leurs arbres en plastique cachaient des câbles... et une échelle. Évidemment.", status: "draft" },
  { id: "bag.toit.1", who: "L'ULTRA", txt: "L'enseigne, vue de derrière. Trois lettres éteintes... et un nid sur le coin, sous un filet « anti-nuisibles ».", status: "draft" },
  { id: "bag.toit.2", who: "TUTO", txt: "Rallume les lettres éteintes à l'arc, dans l'ordre du mot. De derrière, tout se lit à l'envers.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.toit.fail", who: "L'ULTRA", txt: "Tout s'éteint. Une enseigne, ça s'allume dans l'ordre où ça se lit.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.toit.ok", who: "L'ULTRA", txt: "LAKE MALL ! Le circuit saute, le filet tombe... et la cigogne se réveille.", status: "draft" },
  { id: "bag.stork", who: "SCN", txt: "C'est Stork. Elle veille sur le lac depuis le toit. Elle a choisi son camp : le tien. Redescends par l'escalier avant.", status: "draft" },
  { id: "bag.retour.1", who: "L'ULTRA", txt: "Revoilà la galerie. La grille des caisses est ouverte. Et sur la bannière, là-haut... une écharpe coincée. Stork ?", status: "draft" },
  { id: "bag.boss.1", who: "LE GÉRANT DE NUIT", txt: "Bienvenue au BlingCo Lake Mall, version Nuit ! Après 22 h, tout est x10. Votre présence aussi : x10.", status: "draft" },
  { id: "bag.boss.2", who: "TUTO", txt: "Quand il scanne, cache-toi derrière une palette. Quand il encaisse, son tiroir s'ouvre : {use}, et Stork pique dessus !", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.boss.phase1", who: "LE GÉRANT DE NUIT", txt: "Promotion spéciale : deux étiquettes achetées, cinq offertes !", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.boss.phase2", who: "LE GÉRANT DE NUIT", txt: "Fermeture exceptionnelle ! Les clients restent, les prix montent !", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.boss.end", who: "LE GÉRANT DE NUIT", txt: "Erreur de caisse... Rendu monnaie... impossible...", status: "ok", note: "auto — à relire par Maxime" },
  { id: "bag.end.1", who: "EMPLOYÉ DE NUIT", txt: "La caisse centrale commandait les pompes. Écoute : elles s'arrêtent. Le lac va remonter.", status: "draft" },
  { id: "bag.end.2", who: "SCN", txt: "Merci, l'Ultra. Et toi aussi, la cigogne. Au Kalt, on dit que la cave résiste encore.", status: "draft" }
];
