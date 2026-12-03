// Dialogues NOUVEAUX du niveau 1 (Petite France, 2067) : la rive ouest, ajoutée pour l'exploration (02/12/2026,
// docs/designs/refonte-exploration.md), et l'épée de satin aux Ponts Couverts (docs/designs/epee-satin.md). Brouillons d'IA (status 'draft') : seul Maxime les passe en 'ok'.
// Satire de la mise sous licence (BlingCo), jamais des gens ni des traditions. Aucun fait historique ici.
// Les textes validés pendant la démo restent dans TEXTS.pf (texts.fr.js).
export default [
  { id: 'pf.rue.1', who: "L'ULTRA", txt: "Une ruelle de l'autre côté de l'écluse. Pas de néons, pas de péage... BlingCo a dû l'oublier.", status: 'draft' },
  { id: 'pf.zix.1', who: 'ANDROÏDE SERVEUR', txt: "Place Benjamin-Zix, terrasse sous licence ! La chaise, c'est 15 BC. Rester debout, c'est 20.", status: 'draft' },
  { id: 'pf.zix.2', who: "L'ULTRA", txt: "Une place, c'est fait pour s'asseoir avec les voisins. Pas pour louer sa chaise.", status: 'draft' },
  { id: 'pf.cour.ferme', who: "L'ULTRA", txt: "« Winstub fermée, fonds racheté par BlingCo. » C'est sûrement chez la dame de la cage, sur le quai de l'écluse.", status: 'draft' },
  { id: 'pf.cour.mot', who: 'MOT DE LA WINSTUBIÈRE', txt: "« Merci, l'écharpe ! La cour est à toi. Un supporter a oublié son écharpe au comptoir : elle t'ira mieux qu'à BlingCo. »", status: 'draft' },
  { id: 'pf.quai.borne', who: "L'ULTRA", txt: "Une borne sur une pile, au milieu de l'Ill. Trop loin pour l'écharpe : il me faudrait un truc qui revient tout seul.", status: 'draft' },
  { id: 'pf.quai.borneBretzel', who: "L'ULTRA", txt: "La borne sur la pile... Le bretzel devrait l'atteindre ({throw}).", status: 'draft' },
  { id: 'pf.cave.ouverte', who: "L'ULTRA", txt: "Une porte de cave s'est ouverte, là, sur le quai.", status: 'draft' },
  { id: 'pf.grille.ferme', who: "L'ULTRA", txt: "Une grille vers le barrage, fermée de l'autre côté. Il doit y avoir un levier là-bas.", status: 'draft' },
  { id: 'pf.passerelle', who: "L'ULTRA", txt: "La passerelle est ouverte : un raccourci vers la place et la rue. Pratique pour revenir.", status: 'draft' },
  // salle 3, coffre du péage ouvert : l'écharpe devient l'épée de satin
  { id: 'pf.epee.1', who: 'LA WINSTUBIÈRE', txt: "Tu entends ? Les commerçants chantent dans les tours ! Lève ton écharpe, petit, comme au stade !", status: 'draft' },
  { id: 'pf.epee.2', who: "L'ULTRA", txt: "Le satin s'est raidi... C'est une lame !", status: 'draft' },
  { id: 'pf.epee.3', who: 'LA WINSTUBIÈRE', txt: "Une ville qui chante, ça ne se vend pas. Ton épée de satin non plus. Va !", status: 'draft' }
];
