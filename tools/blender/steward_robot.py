# Validé par Maxime le 21/11/2026 (« parfait »).
# Sbire niveau 2 (Meinau 2026) : le Robot-Steward BlingCo. Choix de Maxime (21/11/2026) : robot, or et noir
# BlingCo, gag = le scanner de billets (il scanne tout, même les pigeons). Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\steward_robot.py", encoding="utf-8").read())
# Pivots standards (CLAUDE.md §6) : root, pelvis, torso, head, hipN/F, kneeN/F, footN/F, shN/F, elN/F, handN/F ;
# regarde vers +X. Pivots en plus : scanner_gun (le jeu le fait balayer), scanner (bout du scanner, origine du rayon).
# Style toon (02/12/2026) : même robot (chasuble dorée « STEWARD » à bande noire, voyant rouge, semelles dorées,
# casque noir à visière dorée, œil rouge, antenne) en version dessin animé : grosse tête-casque ronde, membres
# courts et épais, grosses mains en moufle dorées, grosses bottes. Noir = bleu nuit (pas de noir pur). Hauteur ~2,2.
import importlib, sys, os, math
import bpy
from mathutils import Vector
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
BLACK, BLACK_L, GOLD, GOLD_D, RED, STEEL = '#1c1f30', '#30364e', '#ffc02e', '#d98e14', '#ff1f45', '#9aa2b8'
HIP_H = 0.74


def letters(b, parent, txt, loc, h, col, back=False):
    """Inscription en relief (une lettre = un objet, pour que le contour encré des planches ne l'empâte pas)."""
    objs, x = [], 0.0
    dg = b.sc.view_layers[0].depsgraph
    for ch in txt:
        cu = bpy.data.curves.new('txt', 'FONT')
        cu.body, cu.size, cu.extrude = ch, h * 1.4, 0.006
        tmp = bpy.data.objects.new('txt', cu)
        b.sc.collection.objects.link(tmp)
        dg.update()
        me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
        bpy.data.objects.remove(tmp, do_unlink=True)
        xs = [v.co.x for v in me.vertices] or [0.0]
        w = max(xs) - min(xs)
        o = bpy.data.objects.new('p_txt', me)
        b.sc.collection.objects.link(o)
        me.materials.append(M(col))
        objs.append((o, x - min(xs), w))
        x += w + h * 0.16
    for o, off, w in objs:  # centré, posé sur la face avant (+X) ou arrière (-X), lisible de face
        o.parent = parent
        y = off - x / 2
        o.location = (loc[0], (y if not back else -y), loc[2] - h * 0.5)
        o.rotation_euler = (math.radians(90), 0, math.radians(90 if not back else -90))
    return objs


def build_steward(b, pose=None):
    pose = pose or {}
    rot = lambda o, k: setattr(o, 'rotation_euler', (0, -math.radians(pose.get(k, 0)), 0))
    root = b.piv('root')
    pel = b.piv('pelvis', (0, 0, HIP_H), root)
    b.part('rbox', (0.36, 0.5, 0.2), (0, 0, 0), BLACK_L, pel)
    for side, sg in (('N', -1), ('F', 1)):
        h = b.piv('hip' + side, (0, sg * 0.14, -0.02), pel)
        rot(h, 'hip' + side)
        b.part('rbox', (0.24, 0.24, 0.32), (0, 0, -0.13), BLACK_L, h)
        k = b.piv('knee' + side, (0, 0, -0.28), h)
        rot(k, 'knee' + side)
        b.part('rbox', (0.27, 0.27, 0.08), (0, 0, 0), GOLD, k, r2=0.4)                      # genouillère dorée
        b.part('rbox', (0.22, 0.22, 0.28), (0, 0, -0.12), BLACK, k)
        ft = b.piv('foot' + side, (0, 0, -0.26), k)
        b.part('rbox', (0.46, 0.3, 0.16), (0.07, 0, -0.07), BLACK, ft, r2=0.42)              # grosse botte
        b.part('rbox', (0.5, 0.33, 0.08), (0.07, 0, -0.14), GOLD, ft, r2=0.4)                # semelle dorée
    tor = b.piv('torso', (0, 0, 0.02), pel)
    rot(tor, 'torso')
    b.part('rbox', (0.5, 0.62, 0.64), (0, 0, 0.32), BLACK, tor, r2=0.4)                      # corps en tonneau
    # chasuble dorée « STEWARD » par-dessus (devant + dos), bande noire, voyant de statut rouge
    b.part('rbox', (0.56, 0.68, 0.52), (0, 0, 0.33), GOLD, tor, r2=0.3)
    b.part('rbox', (0.58, 0.7, 0.07), (0, 0, 0.42), BLACK, tor, r2=0.4)
    for back in (False, True):
        sx = -1 if back else 1
        b.part('rbox', (0.03, 0.46, 0.13), (sx * 0.285, 0, 0.21), BLACK, tor, r2=0.4)       # bandeau de l'inscription
        letters(b, tor, "STEWARD", (sx * 0.3, 0, 0.21), 0.07, GOLD, back)
    b.part('sph', (0.06, 0.12, 0.12), (0.285, -0.18, 0.52), RED, tor)                        # voyant de statut
    b.part('sph', (0.03, 0.04, 0.04), (0.31, -0.205, 0.55), '#ffd0d8', tor)
    b.part('rbox', (0.34, 0.44, 0.1), (0, 0, 0.64), BLACK_L, tor, r2=0.45)                   # col / cou
    # tête-casque : grosse, ronde, bleu nuit ; visière dorée enveloppante, œil rouge qui balaie, oreillettes, antenne
    hd = b.piv('head', (0, 0, 0.64), tor)
    rot(hd, 'head')
    b.part('sph', (0.68, 0.64, 0.6), (0, 0, 0.3), BLACK_L, hd, seg=16)
    b.part('sph', (0.42, 0.6, 0.27), (0.16, 0, 0.32), GOLD, hd, seg=16)                      # visière dorée
    b.part('sph', (0.08, 0.2, 0.13), (0.36, -0.07, 0.32), RED, hd, seg=12)                   # œil rouge (balaie)
    b.part('sph', (0.03, 0.06, 0.04), (0.395, -0.1, 0.36), '#ffe0e6', hd)                    # reflet
    for i in range(3):                                                                       # grille de haut-parleur
        b.part('rbox', (0.03, 0.16 - i * 0.03, 0.025), (0.3, 0, 0.13 - i * 0.045), STEEL, hd, r2=0.45)
    for sg in (-1, 1):
        b.part('cyl', (0.2, 0.2, 0.06), (0, sg * 0.33, 0.3), GOLD, hd, rot=(90, 0, 0), seg=14)  # oreillettes
        b.part('cyl', (0.1, 0.1, 0.07), (0, sg * 0.345, 0.3), GOLD_D, hd, rot=(90, 0, 0), seg=10)
    b.part('cyl', (0.035, 0.035, 0.16), (-0.04, 0.12, 0.64), STEEL, hd, seg=8)               # antenne
    b.part('sph', (0.1, 0.1, 0.1), (-0.04, 0.12, 0.74), RED, hd)
    # bras courts et épais, épaulettes et mains dorées ; droit (N) : SCANNER DE BILLETS
    for side, sg in (('N', -1), ('F', 1)):
        sh = b.piv('sh' + side, (0, sg * 0.43, 0.52), tor)
        rot(sh, 'sh' + side)
        b.part('sph', (0.27, 0.27, 0.24), (0, 0, 0.0), GOLD, sh)                             # épaulette
        b.part('rbox', (0.2, 0.2, 0.28), (0, 0, -0.13), BLACK_L, sh)
        el = b.piv('el' + side, (0, 0, -0.26), sh)
        rot(el, 'el' + side)
        b.part('rbox', (0.19, 0.19, 0.24), (0, 0, -0.1), BLACK, el)
        b.part('rbox', (0.22, 0.22, 0.06), (0, 0, -0.2), GOLD_D, el, r2=0.4)                 # poignet
        hn = b.piv('hand' + side, (0, 0, -0.25), el)
        b.part('sph', (0.24, 0.22, 0.24), (0.02, 0, -0.07), GOLD_D, hn)                      # main en moufle
        b.part('sph', (0.1, 0.09, 0.11), (0.09, -sg * 0.09, -0.02), GOLD_D, hn)              # pouce
        if side == 'N':
            gun = b.piv('scanner_gun', (0.08, 0, -0.06), hn)
            b.part('rbox', (0.11, 0.1, 0.18), (0, 0, -0.04), BLACK, gun)                       # poignée
            b.part('rbox', (0.4, 0.15, 0.15), (0.16, 0, 0.05), GOLD, gun, r2=0.4)              # corps du scanner
            b.part('rbox', (0.22, 0.16, 0.04), (0.14, 0, 0.12), BLACK, gun, r2=0.4)            # écran du scanner
            b.part('rbox', (0.05, 0.13, 0.1), (0.36, 0, 0.05), RED, gun, r2=0.4)               # fenêtre laser
            b.piv('scanner', (0.39, 0, 0.05), gun)
    return root


def pigeon(b, loc):
    """Pigeon de la Meinau (victime du scan) : rond, grands yeux, un « billet » scotché sur le dos."""
    p = b.piv('pigeon', loc)
    b.part('sph', (0.3, 0.2, 0.2), (0, 0, 0.14), '#8f97b0', p)                               # corps
    b.part('sph', (0.22, 0.16, 0.16), (-0.04, 0, 0.16), '#7c84a0', p)                        # ailes repliées
    b.part('rbox', (0.16, 0.12, 0.04), (-0.17, 0, 0.17), '#4e5670', p, rot=(0, -20, 0), r2=0.4)  # queue
    b.part('sph', (0.13, 0.15, 0.1), (0.09, 0, 0.21), '#5fae8a', p)                          # cou irisé
    b.part('sph', (0.15, 0.14, 0.14), (0.13, 0, 0.29), '#7c84a0', p)                         # tête
    b.part('cone', (0.045, 0.045, 0.07), (0.22, 0, 0.28), '#e8a030', p, rot=(0, 90, 0), seg=8)
    for sg in (-1, 1):
        toon_eye(b, p, on_ellipsoid((0.13, 0, 0.29), (0.075, 0.07, 0.07), sg * 50, 12), w=0.05, h=0.06,
                 yaw=sg * 50, iris='#e8602a')
        b.part('rbox', (0.06, 0.03, 0.06), (0.02, sg * 0.05, 0.03), '#e8a030', p, r2=0.4)    # pattes
    b.part('rbox', (0.15, 0.1, 0.012), (-0.03, 0, 0.245), '#fff6dc', p, rot=(0, -6, 0), r2=0.3)  # billet
    b.part('rbox', (0.03, 0.1, 0.014), (-0.03, 0, 0.247), RED, p, rot=(0, -6, 0), r2=0.3)
    b.part('rbox', (0.02, 0.13, 0.016), (0.03, 0, 0.25), '#e8d8a8', p, rot=(0, -6, 0), r2=0.3)   # scotch
    return p


def beam(b, a, c, col, w=0.035):
    """Rayon droit entre deux points du monde."""
    d = Vector(c) - Vector(a)
    o = b.part('cyl', (w, w, d.length), tuple((Vector(a) + Vector(c)) / 2), col, None, seg=8)
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    return o


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


GAG = dict(shN=38, elN=12, head=-18, hipN=8, hipF=-6, torso=8)   # bras tendu : il scanne le pigeon
GUN_DOWN = 100                                                     # degrés : scanner pointé vers le bas
renders = []
sc = scene("S3K_steward", 440, 440)
build_steward(B(sc))
for label, yaw in (('trois_quarts', 35), ('face', 90), ('profil', 0)):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 440, 1.1, yaw=yaw, ppu=170)
    p = os.path.join(SHEET_DIR, f"steward_{label}.png"); render_to(sc, p); renders.append(p)
sc2 = scene("S3K_steward_gag", 640, 440)
bb = B(sc2)
build_steward(bb, GAG)
gun = next(o for o in sc2.objects if o.name.startswith('scanner_gun'))
gun.rotation_euler = (0, math.radians(GUN_DOWN), 0)                                      # le scanner vise le sol
sc2.view_layers[0].update()
tip = next(o for o in sc2.objects if o.name.startswith('scanner') and o is not gun).matrix_world.translation
d = gun.matrix_world.to_3x3() @ Vector((1, 0, 0))
pig = tip + d * ((0.3 - tip.z) / d.z)                                                     # le pigeon, au bout du rayon
pigeon(bb, (pig.x + 0.05, pig.y, 0)).scale = (1.25, 1.25, 1.25)
beam(bb, tip, pig, RED)                                                                   # rayon vers le pigeon
before = set(sc2.objects)
win = bpy.context.window; prev = win.scene; win.scene = sc2
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
for o in sc2.objects:
    if o not in before and o.parent is None:
        o.location = (-0.6, 1.9, 0)                                                         # l'Ultra à côté, pour l'échelle
sprite_camera(sc2, 640, 1.25, yaw=50, ppu=135)
p = os.path.join(SHEET_DIR, "steward_gag.png"); render_to(sc2, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    s = scene("S3K_exp_steward", 64, 64)
    build_steward(B(s))
    export_glb(s, os.path.join(MODEL_DIR, "steward_robot.glb"))
    result["glb"] = "steward_robot.glb"
