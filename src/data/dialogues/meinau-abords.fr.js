// Dialogues du niveau 2 (la Meinau, abords du stade, 2026). Validés automatiquement pour l'instant
// (prompt 06) : status 'ok', note « auto — à relire par Maxime ». Les répliques des stewards viennent de meinau.fr.js.
// Relecture : node tools/dialogues-export.mjs → docs/dialogues/meinau-abords.md.
export default [
  { id: "abords.arrivee.1", who: "L'ULTRA", txt: "Arrêt Krimmeri. La Meinau, en 2026. Le stade est là, et BlingCo aussi : une file de portiques sur le parvis.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "abords.arrivee.2", who: "TUTO", txt: "Explore les abords : le parvis, le parking, le parc, la berge du Rhin tortu. Il y a plus d'une façon d'entrer dans le stade.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "abords.grilleB", who: "L'ULTRA", txt: "Une grille côté Rhin, réservée aux accrédités BlingCo. Leur chantier, de l'autre côté de la passerelle, doit en avoir une.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "abords.accreditation", who: "L'ULTRA", txt: "Une accréditation BlingCo « accès chantier et coursives ». Avec ça, la grille côté Rhin devrait s'ouvrir.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "abords.raccourci", who: "L'ULTRA", txt: "La borne du parking commande l'issue de secours. Une entrée discrète.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "abords.supporter", who: "SUPPORTER", txt: "Ils filtrent l'entrée avec leurs portiques. Paraît que côté parking, il y a une issue de secours...", status: "ok", note: "auto — à relire par Maxime" },
  { id: "abords.habitante", who: "HABITANTE", txt: "J'habite le quartier depuis quarante ans. Les soirs de match, tout le monde chante. Pas à leurs prix.", status: "ok", note: "auto — à relire par Maxime" },
  { id: "abords.jardinier", who: "JARDINIER", txt: "Les jardins familiaux, c'est sacré. BlingCo a saisi la parcelle du fond pour un « parking VIP ». Leur borne est plantée au milieu, derrière la clôture.", status: "draft", note: "brouillon (refonte exploration, 02/12/2026) : remplace « Des gamins ont perdu une écharpe par ici, du côté des cabanes. »" },
  // refonte exploration (02/12/2026) : parcelle saisie (bretzel), pont du parc (boucle par la rive est)
  { id: "abords.parcelle.ferme", who: "L'ULTRA", txt: "« Parcelle saisie, futur parking VIP ». Grille cadenassée, et leur borne trône au milieu. À pied, impossible de l'atteindre.", status: "draft", note: "brouillon (refonte exploration, 02/12/2026)" },
  { id: "abords.parcelle.ouverte", who: "L'ULTRA", txt: "La grille s'ouvre. Cette parcelle retourne aux jardiniers.", status: "draft", note: "brouillon (refonte exploration, 02/12/2026)" },
  { id: "abords.pont.ferme", who: "L'ULTRA", txt: "Le portail du pont est verrouillé de l'autre côté. Il faudra faire le tour par la rive est.", status: "draft", note: "brouillon (refonte exploration, 02/12/2026)" },
  { id: "abords.pont.ouvert", who: "L'ULTRA", txt: "Portail ouvert. Le parc et la rive est sont reliés.", status: "draft", note: "brouillon (refonte exploration, 02/12/2026)" },
  { id: "abords.riveEst", who: "L'ULTRA", txt: "La rive est du Rhin tortu. Le centre d'entraînement est grillagé, mais le chemin longe l'eau jusqu'au pont du parc.", status: "draft", note: "brouillon (refonte exploration, 02/12/2026)" }
];
