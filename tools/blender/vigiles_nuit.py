# Validé par Maxime le 21/11/2026 (« top »).
# Sbires du Marché 2000 (2026, la nuit) — choix de Maxime (21/11/2026) : « les deux » = robot-vigile à lampe torche
# (dehors) + chariot-robot de rayon (dans les rayons) ; gag : ils collent des étiquettes de prix x10 sur tout.
# Couleurs « BlingCo Nuit » (violet) comme le Gérant de nuit. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\vigiles_nuit.py", encoding="utf-8").read())
# Style toon (02/12/2026) : même identité (robot violet à tête-projecteur, badge doré, ceinturon + rouleau d'étiquettes,
# étiqueteuse orange ; caddie motorisé à gyrophare violet, scanner rouge, bras-étiqueteuse), formes rondes et trapues,
# grosse tête-projecteur (l'objectif fait l'œil, visière en sourcils froncés), grosses mains et bottes, bleu nuit au lieu
# du noir. Hauteurs gardées (vigile ~2,1, chariot ~1,2) ; pivots `lampe`, `panier` (z 0,5 lu par le jeu), `bras`, `scanner`.
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
C = dict(vio='#6a32c4', vio_d='#45228e', vio_l='#9a72f0', gold='#ffc63a', navy='#30365e', navy_l='#4a5590',
         steel='#aab4cc', steel_d='#6e7896', red='#ff2448', white='#fffaf0', beam='#fff6c0', orange='#ff7f1f',
         wire='#cdd4e4', wire_d='#8e97ae')


def set_pose(J, p):
    """Pose en degrés « vers l'avant » (même convention que systems/Animator.js)."""
    for k, v in p.items():
        J[k].rotation_euler = (0, -math.radians(v), 0)


def etiquette(b, parent, loc, rot=(0, 0, 0), k=1.0):
    e = b.piv('etiquette', loc, parent)
    e.rotation_euler = [math.radians(a) for a in rot]
    e.scale = (k, k, k)
    b.part('rbox', (0.02, 0.18, 0.1), (0, 0, 0), C['white'], e, r2=0.3)
    b.part('rbox', (0.026, 0.14, 0.042), (0.002, 0, 0.012), C['red'], e, r2=0.3)              # « x10 »
    return e


def mitten(b, parent, col, sg):
    """Grosse main en moufle (sphère + pouce), pivot au poignet."""
    b.part('sph', (0.24, 0.22, 0.25), (0.02, 0, -0.08), col, parent)
    b.part('sph', (0.1, 0.09, 0.12), (0.1, -sg * 0.09, -0.03), col, parent)


def vigile(b, pose=None):
    """Robot-vigile à tête-projecteur (pivot `lampe`, origine du faisceau) et étiqueteuse au poing (main N)."""
    J = {}
    root = b.piv('root')
    pel = b.piv('pelvis', (0, 0, 0.74), root)
    J.update(root=root, pelvis=pel)
    b.part('rbox', (0.38, 0.54, 0.24), (0, 0, -0.02), C['navy'], pel)
    for side, sg in (('N', -1), ('F', 1)):
        h = b.piv('hip' + side, (0, sg * 0.15, 0), pel)
        b.part('rbox', (0.26, 0.26, 0.32), (0, 0, -0.14), C['vio_d'], h)                     # cuisse
        k = b.piv('knee' + side, (0, 0, -0.28), h)
        b.part('sph', (0.21, 0.21, 0.21), (0, 0, 0), C['steel_d'], k)                         # rotule
        b.part('rbox', (0.24, 0.24, 0.26), (0, 0, -0.14), C['navy'], k)                       # tibia
        ft = b.piv('foot' + side, (0, 0, -0.27), k)
        b.part('rbox', (0.46, 0.3, 0.19), (0.07, 0, -0.08), C['navy'], ft, r2=0.42)          # grosse botte
        b.part('rbox', (0.49, 0.32, 0.06), (0.07, 0, -0.17), C['navy_l'], ft, r2=0.4)        # semelle
        J.update({'hip' + side: h, 'knee' + side: k, 'foot' + side: ft})
    tor = b.piv('torso', (0, 0, 0.05), pel)
    J['torso'] = tor
    b.part('rbox', (0.5, 0.62, 0.56), (0, 0, 0.3), C['vio'], tor, r2=0.42)                   # buste en tonneau
    b.part('rbox', (0.54, 0.8, 0.2), (0, 0, 0.5), C['vio'], tor, r2=0.45)                    # carrure
    b.part('rbox', (0.05, 0.12, 0.3), (0.255, 0, 0.3), C['vio_l'], tor, r2=0.45)             # arête du plastron
    b.part('rbox', (0.05, 0.34, 0.15), (0.27, 0, 0.38), C['gold'], tor, r2=0.4)              # badge « SÉCURITÉ NUIT »
    b.part('rbox', (0.03, 0.24, 0.04), (0.295, 0, 0.38), C['vio_d'], tor, r2=0.4)
    b.part('rbox', (0.56, 0.68, 0.13), (0, 0, 0.05), C['navy'], tor)                         # ceinturon
    b.part('rbox', (0.05, 0.14, 0.1), (0.285, 0, 0.05), C['gold'], tor, r2=0.4)              # boucle
    roll = b.piv('rouleau', (-0.02, -0.36, 0.04), tor)                                       # rouleau d'étiquettes
    b.part('cyl', (0.2, 0.2, 0.1), (0, 0, 0), C['white'], roll, rot=(90, 0, 0), seg=14)
    b.part('cyl', (0.21, 0.21, 0.03), (0, -0.02, 0), C['red'], roll, rot=(90, 0, 0), seg=14)
    b.part('cyl', (0.07, 0.07, 0.11), (0, 0, 0), C['steel_d'], roll, rot=(90, 0, 0), seg=10)
    etiquette(b, roll, (0.1, -0.02, -0.09), rot=(0, 30, 0), k=0.6)                           # étiquette qui pend
    # tête-projecteur : tambour bleu nuit, bande violette, gros objectif = l'œil, visière en sourcils froncés, gyrophare
    hd = b.piv('head', (0, 0, 0.54), tor)
    J['head'] = hd
    b.part('cyl', (0.22, 0.22, 0.12), (0, 0, 0.04), C['steel_d'], hd, seg=12)                # cou
    b.part('cyl', (0.58, 0.58, 0.36), (0, 0, 0.27), C['navy'], hd, seg=18)
    b.part('sph', (0.58, 0.58, 0.4), (0, 0, 0.45), C['navy'], hd, seg=18)                    # dôme
    b.part('cyl', (0.62, 0.62, 0.08), (0, 0, 0.12), C['vio'], hd, seg=18)                    # bande violette
    b.part('cyl', (0.42, 0.42, 0.1), (0.25, 0, 0.3), C['steel'], hd, rot=(0, 90, 0), seg=18)  # bague de l'objectif
    b.part('cyl', (0.33, 0.33, 0.06), (0.3, 0, 0.3), C['beam'], hd, rot=(0, 90, 0), seg=18)   # projecteur allumé
    b.part('sph', (0.03, 0.09, 0.06), (0.335, -0.07, 0.37), '#ffffff', hd)                    # reflet
    b.piv('lampe', (0.33, 0, 0.3), hd)
    for sg in (-1, 1):
        toon_brow(b, hd, (0.265, sg * 0.1, 0.53), w=0.16, yaw=sg * 28, tilt=sg * 16, col=C['vio_d'], t=0.065)
    b.part('cyl', (0.14, 0.14, 0.05), (0, 0, 0.66), C['steel'], hd, seg=12)
    b.part('sph', (0.15, 0.15, 0.13), (0, 0, 0.72), C['red'], hd)                            # gyrophare
    for side, sg in (('N', -1), ('F', 1)):
        sh = b.piv('sh' + side, (0, sg * 0.42, 0.47), tor)
        b.part('sph', (0.27, 0.27, 0.27), (0, 0, 0), C['vio'], sh)                           # épaule ronde
        b.part('rbox', (0.2, 0.2, 0.26), (0, 0, -0.14), C['vio_d'], sh)
        el = b.piv('el' + side, (0, 0, -0.26), sh)
        b.part('sph', (0.17, 0.17, 0.17), (0, 0, 0), C['steel_d'], el)
        b.part('rbox', (0.19, 0.19, 0.22), (0, 0, -0.12), C['navy'], el)
        b.part('rbox', (0.22, 0.22, 0.06), (0, 0, -0.21), C['vio'], el, r2=0.4)              # manchette
        hn = b.piv('hand' + side, (0, 0, -0.25), el)
        mitten(b, hn, C['steel'], sg)
        J.update({'sh' + side: sh, 'el' + side: el, 'hand' + side: hn})
        if side == 'N':                                                                       # étiqueteuse orange
            b.part('rbox', (0.3, 0.13, 0.17), (0.14, 0, -0.02), C['orange'], hn, r2=0.4)
            b.part('rbox', (0.08, 0.1, 0.16), (0.08, 0, -0.14), C['navy'], hn, r2=0.4)       # poignée
            etiquette(b, hn, (0.3, 0, -0.02), k=0.75)
    set_pose(J, pose or {})
    return root


def chariot(b):
    """Chariot-robot de rayon : caddie motorisé, bras articulé + étiqueteuse, scanner rouge, gyrophare violet."""
    root = b.piv('chariot')
    b.part('rbox', (0.96, 0.54, 0.1), (0, 0, 0.21), C['steel_d'], root)                      # châssis
    for x in (0.36, -0.36):
        for y in (0.23, -0.23):
            b.part('cyl', (0.2, 0.2, 0.09), (x, y, 0.1), C['navy'], root, rot=(90, 0, 0), seg=14)   # roues
            b.part('cyl', (0.09, 0.09, 0.1), (x, y, 0.1), C['steel'], root, rot=(90, 0, 0), seg=10)
    # « visage » : le scanner rouge à l'avant (pivot `scanner`), sous le panier
    b.part('rbox', (0.12, 0.42, 0.14), (0.46, 0, 0.31), C['navy'], root, r2=0.4)
    b.part('rbox', (0.05, 0.34, 0.07), (0.52, 0, 0.32), C['red'], root, r2=0.45)
    b.part('rbox', (0.03, 0.08, 0.03), (0.545, -0.1, 0.34), '#ffd0d8', root, r2=0.45)
    b.piv('scanner', (0.54, 0, 0.32), root)
    basket = b.piv('panier', (0, 0, 0.5), root)
    b.part('rbox', (0.88, 0.52, 0.05), (0, 0, -0.2), C['wire_d'], basket)
    for y in (-0.265, 0.265):                                                                # parois (grille en aplat)
        b.part('rbox', (0.88, 0.04, 0.44), (0, y, 0.02), C['wire'], basket, r2=0.3)
        for x in (-0.3, -0.15, 0, 0.15, 0.3):
            b.part('rbox', (0.035, 0.02, 0.34), (x, y * 1.08, 0.02), C['wire_d'], basket, r2=0.3)
    for x in (-0.43, 0.43):
        b.part('rbox', (0.04, 0.53, 0.44), (x, 0, 0.02), C['wire'], basket, r2=0.3)
        for y in (-0.12, 0, 0.12):
            b.part('rbox', (0.02, 0.035, 0.34), (x * 1.06, y, 0.02), C['wire_d'], basket, r2=0.3)
    for y in (-0.27, 0.27):
        b.part('rbox', (0.92, 0.06, 0.06), (0, y, 0.25), C['steel'], basket, r2=0.45)        # rebord
    for x in (-0.45, 0.45):
        b.part('rbox', (0.06, 0.6, 0.06), (x, 0, 0.25), C['steel'], basket, r2=0.45)
    b.part('rbox', (0.5, 0.38, 0.34), (-0.05, 0, 0.1), C['vio'], basket, r2=0.4)             # « moteur » qui dépasse
    b.part('sph', (0.32, 0.26, 0.14), (-0.05, 0, 0.27), C['vio_l'], basket)
    b.part('rbox', (0.04, 0.3, 0.13), (0.465, 0, 0.06), C['gold'], basket, r2=0.4)           # plaque BlingCo Nuit
    b.part('rbox', (0.02, 0.2, 0.04), (0.485, 0, 0.06), C['vio_d'], basket, r2=0.4)
    etiquette(b, basket, (-0.46, -0.2, 0.08), rot=(0, 0, 180), k=1.0)                        # elle s'en colle aussi
    # poignée-mât, guidon rouge, gyrophare violet
    b.part('cyl', (0.08, 0.08, 0.66), (-0.52, 0, 0.56), C['steel'], root, seg=10)
    b.part('rbox', (0.09, 0.62, 0.09), (-0.52, 0, 0.86), C['red'], root, r2=0.45)
    b.part('cyl', (0.14, 0.14, 0.06), (-0.52, 0, 0.92), C['steel_d'], root, seg=12)
    b.part('sph', (0.2, 0.2, 0.18), (-0.52, 0, 1.0), C['vio_l'], root)
    b.part('sph', (0.06, 0.06, 0.05), (-0.47, -0.04, 1.05), '#ffffff', root)
    # bras articulé + étiqueteuse
    arm = b.piv('bras', (0.3, 0.2, 0.75), root)
    b.part('sph', (0.12, 0.12, 0.12), (0, 0, 0), C['steel_d'], arm)
    b.part('rbox', (0.08, 0.08, 0.38), (0.1, 0, 0.16), C['steel'], arm, rot=(0, 32, 0), r2=0.45)
    b.part('sph', (0.1, 0.1, 0.1), (0.2, 0, 0.31), C['steel_d'], arm)
    b.part('rbox', (0.08, 0.08, 0.3), (0.34, 0, 0.35), C['steel'], arm, rot=(0, 75, 0), r2=0.45)
    b.part('rbox', (0.24, 0.12, 0.15), (0.53, 0, 0.36), C['orange'], arm, r2=0.4)
    etiquette(b, arm, (0.665, 0, 0.36), k=0.75)
    return root


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_vigiles", 980, 480)
bb = B(sc)
v = vigile(bb, dict(shN=35, elN=25, shF=-8, elF=10, head=-4)); v.location = (0, -1.0, 0)
c = chariot(bb); c.location = (0.2, 1.0, 0)
# le gag : étiquettes x10 collées partout (bouteille d'eau, carton au sol)
bb.part('cyl', (0.16, 0.16, 0.42), (1.1, -0.4, 0.21), '#3aa8ff', None, seg=14)               # bouteille d'eau
bb.part('cyl', (0.07, 0.07, 0.08), (1.1, -0.4, 0.46), '#f4f8ff', None, seg=10)
etiquette(bb, None, (1.19, -0.4, 0.24), k=0.8)
bb.part('rbox', (0.4, 0.4, 0.3), (1.0, 0.1, 0.15), '#d9b27a', None)                            # carton
etiquette(bb, None, (1.205, 0.1, 0.18), k=1.0)
for label, yaw in (('trois_quarts', 35), ('face', 90)):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 980, 0.95, yaw=yaw, ppu=170)
    sc.view_layers[0].update()  # sinon la lumière toon lit une matrice de caméra périmée (face avant dans l'ombre)
    p = os.path.join(SHEET_DIR, f"vigiles_{label}.png"); render_to(sc, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    out = []
    for name, fn in (("vigile_nuit", vigile), ("chariot_robot", chariot), ("etiquette_x10", lambda b: etiquette(b, None, (0, 0, 0)))):
        s = scene("S3K_exp_" + name, 64, 64)
        fn(B(s))
        export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
        out.append(name)
    result["glb"] = out
