// Registre des niveaux : pour chacun, ses données (layout), son script, ses textes,
// les modèles .glb à charger et les types d'entités que layout/script peuvent faire apparaître.
// Ajouter un niveau = un dossier levels/<id>/ + une entrée ici. Choix : ?level=<id> dans l'URL.
// debugOnly : accessible seulement avec ?debug=1 (bac à sable de test).
// sword: false : l'Ultra commence sans l'épée de satin (niveau 1, où il la gagne ; ancien prototype). Sinon il l'a.
import { TEXTS } from '../data/texts.fr.js';
import { Consultant } from '../entities/enemies/Consultant.js';
import { Juriste } from '../entities/enemies/Juriste.js';
import { Directeur } from '../entities/bosses/Directeur.js';
import { Serveur } from '../entities/enemies/Serveur.js';
import { Sommelier } from '../entities/enemies/Sommelier.js';
import { Terminal } from '../entities/props/Terminal.js';
import { Borne } from '../entities/props/Borne.js';
import { Plaque } from '../entities/props/Plaque.js';
import { Barque } from '../entities/props/Barque.js';
import { Lever } from '../entities/props/Lever.js';
import { Pnj } from '../entities/props/Pnj.js';
import { Coffre } from '../entities/props/Coffre.js';
import { Cible } from '../entities/props/Cible.js';
import { Asr67 } from '../entities/bosses/Asr67.js';
import { VideurMaitreHotel } from '../entities/enemies/VideurMaitreHotel.js';
import meinauLayout from './meinau-ouest/layout.js';
import meinauScript from './meinau-ouest/script.js';
import pfLayout from './petite-france/layout.js';
import pfScript from './petite-france/script.js';
import bacLayout from './bac-a-sable/layout.js';
import bacScript from './bac-a-sable/script.js';
import { Mannequin } from '../entities/props/Mannequin.js';
import { Sbire } from '../entities/enemies/Sbire.js';
import { CaisseFleches } from '../entities/props/CaisseFleches.js';
import { StewardRobot } from '../entities/enemies/StewardRobot.js';
import { Egboehly } from '../entities/bosses/Egboehly.js';
import { Figurant } from '../entities/props/Figurant.js';
import { Crochet } from '../entities/props/Crochet.js';
import { EcranGeant } from '../entities/props/EcranGeant.js';
import { TifoGeant } from '../entities/props/TifoGeant.js';
import { AgentImmo } from '../entities/enemies/AgentImmo.js';
import { Promoteur } from '../entities/bosses/Promoteur.js';
import { Anneau } from '../entities/props/Anneau.js';
import { Tractable } from '../entities/props/Tractable.js';
import { Pancarte } from '../entities/props/Pancarte.js';
import { VigileNuit } from '../entities/enemies/VigileNuit.js';
import { ChariotRobot } from '../entities/enemies/ChariotRobot.js';
import { GerantNuit } from '../entities/bosses/GerantNuit.js';
import { NeonCour } from '../entities/props/NeonCour.js';
import { CameraScanner } from '../entities/props/CameraScanner.js';
import { LettreNeon } from '../entities/props/LettreNeon.js';
import { StorkAllie } from '../entities/props/StorkAllie.js';
import { PerchoirStork } from '../entities/props/PerchoirStork.js';
import { SauveteurPremium } from '../entities/enemies/SauveteurPremium.js';
import { ElagueurBlingCo } from '../entities/enemies/ElagueurBlingCo.js';
import { DroneBouee } from '../entities/enemies/DroneBouee.js';
import { SacMeduse } from '../entities/props/SacMeduse.js';
import { Bouee } from '../entities/props/Bouee.js';
import bagLacLayout from './baggersee-abords/layout.js';
import bagLacScript from './baggersee-abords/script.js';
import bagLayout from './baggersee/layout.js';
import bagScript from './baggersee/script.js';
import { Physio } from '../entities/enemies/Physio.js';
import { RobotCordon } from '../entities/enemies/RobotCordon.js';
import { MagnatVip } from '../entities/bosses/MagnatVip.js';
import { Sono } from '../entities/props/Sono.js';
import { Projecteur } from '../entities/props/Projecteur.js';
import { DylagneAllie } from '../entities/props/DylagneAllie.js';
import kaltLayout from './kalt/layout.js';
import kaltScript from './kalt/script.js';
import kaltAbordsLayout from './kalt-abords/layout.js';
import kaltAbordsScript from './kalt-abords/script.js';
import { Peagiste } from '../entities/enemies/Peagiste.js';
import { AgentBouclier } from '../entities/enemies/AgentBouclier.js';
import { Neigeur } from '../entities/enemies/Neigeur.js';
import { MarcoCeKlair } from '../entities/bosses/MarcoCeKlair.js';
import { NeigePayante } from '../entities/props/NeigePayante.js';
import { TamponOfficiel } from '../entities/props/TamponOfficiel.js';
import { Monument } from '../entities/props/Monument.js';
import { BoulesSapin } from '../entities/props/BoulesSapin.js';
import kleberLayout from './kleber/layout.js';
import kleberScript from './kleber/script.js';
import prhLayout from './port-rhin/layout.js';
import prhScript from './port-rhin/script.js';
import mei2Layout from './meinau/layout.js';
import mei2Script from './meinau/script.js';
import abordsLayout from './meinau-abords/layout.js';
import abordsScript from './meinau-abords/script.js';
import { EcharpeMarqueur } from '../entities/props/EcharpeMarqueur.js';
import { ObjetQuete } from '../entities/props/ObjetQuete.js';

// modèles exportés par tools/blender/*.py (embarqués dans le build par esbuild, chargés à la demande)
import ultra from '../../assets/models/ultra.glb';
import consultant from '../../assets/models/consultant.glb';
import juriste from '../../assets/models/juriste.glb';
import directeur from '../../assets/models/directeur.glb';
import drone from '../../assets/models/drone.glb';
import terminal from '../../assets/models/terminal.glb';
import portique from '../../assets/models/portique.glb';
import serveur from '../../assets/models/serveur.glb';
import sommelier from '../../assets/models/sommelier.glb';
import pf_maison_a from '../../assets/models/pf_maison_a.glb';
import pf_maison_b from '../../assets/models/pf_maison_b.glb';
import pf_maison_b_licence from '../../assets/models/pf_maison_b_licence.glb';
import pf_maison_c from '../../assets/models/pf_maison_c.glb';
import pf_quai from '../../assets/models/pf_quai.glb';
import pf_lampadaire from '../../assets/models/pf_lampadaire.glb';
import pf_compteur from '../../assets/models/pf_compteur.glb';
import pf_borne from '../../assets/models/pf_borne.glb';
import pf_herse_laser from '../../assets/models/pf_herse_laser.glb';
import pnj_celle_du_stade from '../../assets/models/pnj_celle_du_stade.glb';
import pnj_winstubiere from '../../assets/models/pnj_winstubiere.glb';
import pf_pont from '../../assets/models/pf_pont.glb';
import pf_barque from '../../assets/models/pf_barque.glb';
import pf_vanne from '../../assets/models/pf_vanne.glb';
import pf_levier from '../../assets/models/pf_levier.glb';
import pf_cage from '../../assets/models/pf_cage.glb';
import pf_tour_peage from '../../assets/models/pf_tour_peage.glb';
import pf_coffre from '../../assets/models/pf_coffre.glb';
import bretzel_boomerang from '../../assets/models/bretzel_boomerang.glb';
import pf_cible_tpe from '../../assets/models/pf_cible_tpe.glb';
import pf_vitre from '../../assets/models/pf_vitre.glb';
import pf_arche_barrage from '../../assets/models/pf_arche_barrage.glb';
import asr from '../../assets/models/asr.glb';
import pnj_celui_du_stade from '../../assets/models/pnj_celui_du_stade.glb';
import arc_drapeau from '../../assets/models/arc_drapeau.glb';
import steward_robot from '../../assets/models/steward_robot.glb';
import egboehly from '../../assets/models/egboehly.glb';
import agent_immo from '../../assets/models/agent_immo.glb';
import pancarte_vendu from '../../assets/models/pancarte_vendu.glb';
import promoteur from '../../assets/models/promoteur.glb';
import prefab_boite from '../../assets/models/prefab_boite.glb';
import prefab_bureau from '../../assets/models/prefab_bureau.glb';
import prefab_loft from '../../assets/models/prefab_loft.glb';
import prh_moulin from '../../assets/models/prh_moulin.glb';
import prh_entrepots from '../../assets/models/prh_entrepots.glb';
import prh_quai_ouest from '../../assets/models/prh_quai_ouest.glb';
import prh_portique from '../../assets/models/prh_portique.glb';
import prh_chantier from '../../assets/models/prh_chantier.glb';
import prh_rhin from '../../assets/models/prh_rhin.glb';
import prh_deux_rives from '../../assets/models/prh_deux_rives.glb';
import prh_peniche from '../../assets/models/prh_peniche.glb';
import prh_peniche_m from '../../assets/models/prh_peniche_m.glb';
import prh_grue_a from '../../assets/models/prh_grue_a.glb';
import prh_grue_b from '../../assets/models/prh_grue_b.glb';
import prh_passerelle from '../../assets/models/prh_passerelle.glb';
import prh_pieu from '../../assets/models/prh_pieu.glb';
import prh_bitte from '../../assets/models/prh_bitte.glb';
import prh_conteneur_b from '../../assets/models/prh_conteneur_b.glb';
import prh_conteneur_r from '../../assets/models/prh_conteneur_r.glb';
import prh_conteneur_v from '../../assets/models/prh_conteneur_v.glb';
import prh_conteneur_j from '../../assets/models/prh_conteneur_j.glb';
import prh_pile_vendu from '../../assets/models/prh_pile_vendu.glb';
import prh_caisse from '../../assets/models/prh_caisse.glb';
import gaffe_grappin from '../../assets/models/gaffe_grappin.glb';
import epee_satin from '../../assets/models/epee_satin.glb';
import vigile_nuit from '../../assets/models/vigile_nuit.glb';
import chariot_robot from '../../assets/models/chariot_robot.glb';
import gerant_nuit from '../../assets/models/gerant_nuit.glb';
import stork from '../../assets/models/stork.glb';
import physio_kalt from '../../assets/models/physio_kalt.glb';
import robot_cordon from '../../assets/models/robot_cordon.glb';
import magnat_vip from '../../assets/models/magnat_vip.glb';
import dylagne from '../../assets/models/dylagne.glb';
import agent_kleber_peagiste from '../../assets/models/agent_kleber_peagiste.glb';
import agent_kleber_bouclier from '../../assets/models/agent_kleber_bouclier.glb';
import agent_kleber_neigeur from '../../assets/models/agent_kleber_neigeur.glb';
import marco_ceklair from '../../assets/models/marco_ceklair.glb';
import cadeau_interdiction from '../../assets/models/cadeau_interdiction.glb';
import cadeau_billet from '../../assets/models/cadeau_billet.glb';
import decor_kleber from '../../assets/models/decor_kleber.glb';
import echarpe from '../../assets/models/echarpe.glb';
// abords de la Meinau (tools/blender/abords_*.py)
import mi_bol from '../../assets/models/mi_bol.glb';
import mi_coursive from '../../assets/models/mi_coursive.glb';
import mi_local from '../../assets/models/mi_local.glb';
import mi_loges from '../../assets/models/mi_loges.glb';
import mi_vestiaires from '../../assets/models/mi_vestiaires.glb';
import mi_soussols from '../../assets/models/mi_soussols.glb';
import ma_stade from '../../assets/models/ma_stade.glb';
import ma_tram from '../../assets/models/ma_tram.glb';
import ma_avenue from '../../assets/models/ma_avenue.glb';
import ma_talus from '../../assets/models/ma_talus.glb';
import ma_maisons from '../../assets/models/ma_maisons.glb';
import ma_jardins from '../../assets/models/ma_jardins.glb';
import ma_chantier from '../../assets/models/ma_chantier.glb';
import ma_centre from '../../assets/models/ma_centre.glb';
import ma_passerelle from '../../assets/models/ma_passerelle.glb';
import ma_voiture_r from '../../assets/models/ma_voiture_r.glb';
import ma_voiture_b from '../../assets/models/ma_voiture_b.glb';
import ma_voiture_w from '../../assets/models/ma_voiture_w.glb';
import ma_voiture_j from '../../assets/models/ma_voiture_j.glb';
import ma_arbre from '../../assets/models/ma_arbre.glb';
import ma_peuplier from '../../assets/models/ma_peuplier.glb';
import ma_banc from '../../assets/models/ma_banc.glb';
import ma_lampadaire from '../../assets/models/ma_lampadaire.glb';
// BlingCo Lake Mall (niveau 6) : tools/blender/mall_{galerie,rayons,dehors}.py
import bm_arriere from '../../assets/models/bm_arriere.glb';
import bm_galerie from '../../assets/models/bm_galerie.glb';
import bm_noir from '../../assets/models/bm_noir.glb';
import bm_rayons from '../../assets/models/bm_rayons.glb';
import bm_reserve from '../../assets/models/bm_reserve.glb';
import bm_toit from '../../assets/models/bm_toit.glb';
import bm_caisses from '../../assets/models/bm_caisses.glb';
import bm_maquette_eau from '../../assets/models/bm_maquette_eau.glb';
import bm_trappe from '../../assets/models/bm_trappe.glb';
import bm_filet from '../../assets/models/bm_filet.glb';

export const DEFAULT_LEVEL = 'petite-france'; // l'ancien prototype reste accessible avec ?level=meinau-ouest
// Partie 1, dans l'ordre (docs/decisions.md). Seuls les niveaux déjà inscrits dans LEVELS sont joués ;
// la fin d'un niveau lance le suivant (systems/Progress.js). La partie 2 (2067) viendra plus tard.
export const CAMPAIGN_ORDER = ['petite-france', 'meinau-abords', 'meinau', 'port-rhin', 'baggersee-abords', 'baggersee', 'kalt-abords', 'kalt', 'kleber'];

export const LEVELS = {
  'meinau-ouest': {
    sword: false, layout: meinauLayout, script: meinauScript, texts: TEXTS, subtitle: TEXTS.subtitle,
    models: { ultra, epee_satin, consultant, juriste, directeur, drone, terminal, portique },
    types: { consultant: Consultant, juriste: Juriste, directeur: Directeur, terminal: Terminal }
  },
  'petite-france': {
    sword: false, layout: pfLayout, script: pfScript, texts: TEXTS.pf, subtitle: TEXTS.pf.subtitle,
    models: { ultra, epee_satin, serveur, sommelier, terminal, pf_maison_a, pf_maison_b, pf_maison_b_licence, pf_maison_c,
      pf_quai, pf_lampadaire, pf_compteur, pf_borne, pf_herse_laser, pnj_celle_du_stade,
      pnj_winstubiere, pf_pont, pf_barque, pf_vanne, pf_levier, pf_cage, drone, pf_tour_peage, pf_coffre, bretzel_boomerang,
      pf_cible_tpe, pf_vitre, pf_arche_barrage, asr, pnj_celui_du_stade, echarpe },
    types: { serveur: Serveur, sommelier: Sommelier, terminal: Terminal, borne: Borne, plaque: Plaque,
      barque: Barque, lever: Lever, pnj: Pnj, coffre: Coffre, videur: VideurMaitreHotel, cible: Cible, asr: Asr67,
      echarpe: EcharpeMarqueur }
  },
  'meinau-abords': {
    layout: abordsLayout, script: abordsScript, texts: TEXTS.meinauAbords, subtitle: TEXTS.meinauAbords.subtitle,
    models: { ultra, epee_satin, steward_robot, bretzel_boomerang, terminal, echarpe, pf_borne, pf_levier, ma_stade, ma_tram, ma_avenue,
      ma_talus, ma_maisons, ma_jardins, ma_chantier, ma_centre, ma_passerelle, ma_voiture_r, ma_voiture_b, ma_voiture_w,
      ma_voiture_j, ma_arbre, ma_peuplier, ma_banc, ma_lampadaire },
    types: { steward: StewardRobot, figurant: Figurant, terminal: Terminal, echarpe: EcharpeMarqueur, objet: ObjetQuete,
      borne: Borne, lever: Lever }
  },
  meinau: {
    layout: mei2Layout, script: mei2Script, texts: TEXTS.meinau, subtitle: TEXTS.meinau.subtitle,
    models: { ultra, epee_satin, steward_robot, egboehly, arc_drapeau, bretzel_boomerang, pf_cible_tpe, pf_herse_laser, terminal, echarpe,
      pf_levier, mi_bol, mi_coursive, mi_local, mi_loges, mi_vestiaires, mi_soussols },
    types: { steward: StewardRobot, egboehly: Egboehly, figurant: Figurant, crochet: Crochet, ecran: EcranGeant,
      tifo: TifoGeant, caisse: CaisseFleches, cible: Cible, terminal: Terminal, echarpe: EcharpeMarqueur, lever: Lever }
  },
  'port-rhin': {
    layout: prhLayout, script: prhScript, texts: TEXTS.portRhin, subtitle: TEXTS.portRhin.subtitle,
    models: { ultra, epee_satin, agent_immo, pancarte_vendu, promoteur, prefab_boite, prefab_bureau, prefab_loft, gaffe_grappin,
      arc_drapeau, bretzel_boomerang, pf_herse_laser, pf_levier, echarpe, ma_lampadaire,
      prh_moulin, prh_entrepots, prh_quai_ouest, prh_portique, prh_chantier, prh_rhin, prh_deux_rives, prh_peniche, prh_peniche_m, prh_grue_a,
      prh_grue_b, prh_passerelle, prh_pieu, prh_bitte, prh_conteneur_b, prh_conteneur_r, prh_conteneur_v, prh_conteneur_j, prh_pile_vendu, prh_caisse },
    types: { agent: AgentImmo, promoteur: Promoteur, anneau: Anneau, tractable: Tractable, pancarte: Pancarte, figurant: Figurant,
      echarpe: EcharpeMarqueur, lever: Lever }
  },
  'baggersee-abords': {
    layout: bagLacLayout, script: bagLacScript, texts: TEXTS.baggerseeAbords, subtitle: TEXTS.baggerseeAbords.subtitle,
    models: { ultra, epee_satin, arc_drapeau, bretzel_boomerang, gaffe_grappin, terminal, echarpe, pf_levier, ma_tram, ma_avenue,
      ma_voiture_r, ma_voiture_b, ma_voiture_w, ma_voiture_j, ma_arbre, ma_peuplier, ma_banc, ma_lampadaire, prh_bitte, prh_pieu, prh_caisse },
    types: { sauveteur: SauveteurPremium, elagueur: ElagueurBlingCo, drone: DroneBouee, meduse: SacMeduse, bouee: Bouee, anneau: Anneau,
      tractable: Tractable, lever: Lever, figurant: Figurant, echarpe: EcharpeMarqueur, terminal: Terminal }
  },
  baggersee: {
    layout: bagLayout, script: bagScript, texts: TEXTS.baggersee, subtitle: TEXTS.baggersee.subtitle,
    models: { ultra, epee_satin, vigile_nuit, chariot_robot, gerant_nuit, stork, arc_drapeau, bretzel_boomerang, gaffe_grappin, pf_cible_tpe, echarpe,
      bm_arriere, bm_galerie, bm_noir, bm_rayons, bm_reserve, bm_toit, bm_caisses, bm_maquette_eau, bm_trappe, bm_filet,
      ma_voiture_r, ma_voiture_b, ma_voiture_w, ma_voiture_j, ma_lampadaire },
    types: { vigile: VigileNuit, chariot: ChariotRobot, gerant: GerantNuit, neon: NeonCour, camera: CameraScanner,
      lettre: LettreNeon, stork: StorkAllie, figurant: Figurant, caisse: CaisseFleches, cible: Cible, echarpe: EcharpeMarqueur,
      perchoir: PerchoirStork }
  },
  'kalt-abords': {
    layout: kaltAbordsLayout, script: kaltAbordsScript, texts: TEXTS.kaltAbords, subtitle: TEXTS.kaltAbords.subtitle,
    models: { ultra, epee_satin, physio_kalt, robot_cordon, arc_drapeau, bretzel_boomerang, gaffe_grappin },
    types: { physio: Physio, cordon: RobotCordon, figurant: Figurant, tractable: Tractable, echarpe: EcharpeMarqueur }
  },
  kalt: {
    layout: kaltLayout, script: kaltScript, texts: TEXTS.kalt, subtitle: TEXTS.kalt.subtitle,
    models: { ultra, epee_satin, physio_kalt, robot_cordon, magnat_vip, dylagne, arc_drapeau, bretzel_boomerang, gaffe_grappin },
    types: { physio: Physio, cordon: RobotCordon, magnat: MagnatVip, sono: Sono, projo: Projecteur, dylagne: DylagneAllie,
      figurant: Figurant, caisse: CaisseFleches, tractable: Tractable, echarpe: EcharpeMarqueur }
  },
  kleber: {
    layout: kleberLayout, script: kleberScript, texts: TEXTS.kleber, subtitle: TEXTS.kleber.subtitle,
    models: { ultra, epee_satin, agent_kleber_peagiste, agent_kleber_bouclier, agent_kleber_neigeur, marco_ceklair, cadeau_interdiction,
      cadeau_billet, stork, dylagne, terminal, arc_drapeau, bretzel_boomerang, gaffe_grappin, decor_kleber },
    types: { peagiste: Peagiste, bouclier: AgentBouclier, neigeur: Neigeur, marco: MarcoCeKlair, neige: NeigePayante,
      tampon: TamponOfficiel, tractable: Tractable, projo: Projecteur, stork: StorkAllie, dylagne: DylagneAllie,
      terminal: Terminal, figurant: Figurant, caisse: CaisseFleches, monument: Monument, boules: BoulesSapin }
  },
  'bac-a-sable': {
    debugOnly: true, layout: bacLayout, script: bacScript, texts: TEXTS.bac, subtitle: TEXTS.bac.subtitle,
    models: { ultra, epee_satin, arc_drapeau, bretzel_boomerang, pf_cible_tpe, pf_herse_laser },
    types: { cible: Cible, mannequin: Mannequin, sbire: Sbire, caisse: CaisseFleches } // sbire / caisse : tests du socle
  }
};
export const CAMPAIGN = CAMPAIGN_ORDER.filter(id => LEVELS[id]);
