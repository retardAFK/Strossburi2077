// Régénère TOUS les modèles (.glb) et planches à partir des scripts Blender, en arrière-plan (Blender jamais ouvert).
//   node tools/blender/build_all.mjs [script ...]     (ex. node tools/blender/build_all.mjs ultra sbires)
// Blender : variable BLENDER, sinon l'installation Windows par défaut. 4 Blender en parallèle (variable JOBS).
// L'Ultra passe en premier : d'autres planches l'importent pour l'échelle. Les décors sans export passent par decor_kit.py.
import { spawn } from 'node:child_process';

const BLENDER = process.env.BLENDER || 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe';
const JOBS = +process.env.JOBS || 4;
const CHARS = ['sbires', 'asr', 'chef', 'meinau_cast', 'salles_pf', 'decor_pf', 'steward_robot', 'egboehly', 'arc_drapeau',
  'compagnons', 'agent_immo', 'promoteur', 'gaffe_grappin', 'vigiles_nuit', 'gerant_nuit', 'physio_kalt', 'magnat_vip',
  'agents_kleber', 'marco_ceklair', 'fleches', 'al2prout', 'epee_satin', 'epee_mouvements'];
// décors : le script rend sa planche, decor_kit exporte les pièces (fonction:modèle)
const DECORS = {
  decor_meinau: ['tribune_ext:decor_meinau_ext', 'stade_bol:decor_meinau_bol'],
  decor_port_rhin: ['port:decor_port_rhin'],
  decors_nuit: ['marche2000:decor_marche2000', 'kalt:decor_kalt', 'kalt_exterieur:decor_kalt_ext'],
  decor_kleber: ['kleber:decor_kleber'],
  abords_stade: ['stade:ma_stade'],
  abords_quartier: ['tram:ma_tram', 'avenue:ma_avenue', 'talus:ma_talus', 'maisons:ma_maisons'],
  abords_objets: ['voiture_rouge:ma_voiture_r', 'voiture_bleue:ma_voiture_b', 'voiture_blanche:ma_voiture_w',
    'voiture_jaune:ma_voiture_j', 'arbre:ma_arbre', 'peuplier:ma_peuplier', 'banc:ma_banc', 'lampadaire:ma_lampadaire'],
  abords_rive: ['jardins:ma_jardins', 'chantier:ma_chantier', 'centre:ma_centre', 'passerelle:ma_passerelle'],
  port_objets: ['conteneur_bleu:prh_conteneur_b', 'conteneur_rouge:prh_conteneur_r', 'conteneur_vert:prh_conteneur_v',
    'conteneur_jaune:prh_conteneur_j', 'pile_vendu:prh_pile_vendu', 'caisse:prh_caisse', 'passerelle:prh_passerelle',
    'bitte:prh_bitte', 'pieu:prh_pieu'],
  port_engins: ['peniche:prh_peniche', 'peniche_m:prh_peniche_m', 'grue_courte:prh_grue_a', 'grue_longue:prh_grue_b'],
  port_quais: ['moulin:prh_moulin', 'entrepots:prh_entrepots', 'quai_ouest:prh_quai_ouest'],
  port_chantier: ['portique:prh_portique', 'chantier:prh_chantier'],
  port_fond: ['rhin:prh_rhin', 'deux_rives:prh_deux_rives'],
  interieur_bol: ['bol:mi_bol'],
  interieur_salles: ['coursive:mi_coursive', 'local:mi_local', 'loges:mi_loges', 'vestiaires:mi_vestiaires', 'soussols:mi_soussols'],
  mall_galerie: ['galerie:bm_galerie', 'noir:bm_noir', 'maquette_eau:bm_maquette_eau', 'trappe:bm_trappe'],
  mall_rayons: ['rayons:bm_rayons', 'reserve:bm_reserve', 'caisses:bm_caisses'],
  mall_dehors: ['arriere:bm_arriere', 'toit:bm_toit', 'filet:bm_filet']
};

const run = (label, args) => new Promise(ok => {
  const t0 = Date.now(), p = spawn(BLENDER, ['-b', '--factory-startup', ...args], { stdio: ['ignore', 'pipe', 'pipe'] });
  let log = '';
  p.stdout.on('data', d => { log += d; }); p.stderr.on('data', d => { log += d; });
  p.on('close', code => {
    const bad = code !== 0 || /Traceback|Error:/.test(log);
    console.log(`${bad ? 'ÉCHEC' : 'ok   '} ${label} (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
    if (bad) console.log(log.split('\n').filter(l => /Traceback|Error|line \d+/.test(l)).slice(-8).join('\n'));
    ok(!bad);
  });
});
const script = s => () => run(s, ['--python', `tools/blender/${s}.py`]);
const decor = (s, pieces) => [script(s), () => run(`${s} (export)`, ['-P', 'tools/blender/decor_kit.py', '--', s, ...pieces])];

const only = process.argv.slice(2);
const want = s => !only.length || only.includes(s);
const tasks = [...CHARS.filter(want).map(script), ...Object.entries(DECORS).filter(([s]) => want(s)).flatMap(([s, p]) => decor(s, p))];
let fails = 0;
if (want('ultra')) fails += !(await script('ultra')());
const queue = [...tasks];
await Promise.all(Array.from({ length: JOBS }, async () => { while (queue.length) fails += !(await queue.shift()()); }));
console.log(fails ? `${fails} échec(s)` : 'tout est régénéré');
process.exit(fails ? 1 : 0);
