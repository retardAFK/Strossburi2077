# Niveau 1 (Petite France, futur) : le boss « Androïde de Service Restauration » (ASR-67). Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\asr.py", encoding="utf-8").read())
# ou en arrière-plan : blender -b --factory-startup --python tools/blender/asr.py
# Produit : assets/models/asr.glb + planches tools/blender/out/asr_*.png
# Style toon (02/12/2026) : silhouette de chef exagérée (gros ventre-vitrine réfrigérée, petites jambes, gros bras),
# tête-écran sans visage (fente capteur rouge + sourire en pixels cyan), toque = dissipateur cannelé (bouclier).
# Pivots spéciaux : 'tpe' (point faible dans le dos, le jeu le fait pulser), 'whisk' (le jeu le fait tourner sur
# son axe X : il est monté sur 'whisk_mount', aligné sur l'avant-bras), 'toque', 'printer'.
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
os.makedirs(SHEET_DIR, exist_ok=True)

s3k_lib.PATTERNS['barcode'] = [[('#1c1f30' if x in (0, 1, 3, 6, 7, 9, 12, 13, 15) else '#f6f3ec') for x in range(16)] for y in range(16)]
SHELL, SEAM, JOINT, CHROME, DARK, SLATE = '#f6f3ec', '#cfd0e6', '#3c4160', '#aab4cc', '#1c1f30', '#2c3050'
GOLD, PINK, CYAN, RED, FIN = '#ffc23a', '#ff2e88', '#38f2ff', '#ff2a48', '#dde2ee'


def joint(b, parent, r=0.2):
    """Rotule mécanique apparente au niveau d'un pivot."""
    b.part('sph', (r, r, r), (0, 0, 0), JOINT, parent)


def build_asr(b):
    J = {}
    root = b.piv('root')
    hip_h, thigh, shin = 0.8, 0.3, 0.3
    pel = b.piv('pelvis', (0, 0, hip_h), root)
    tor = b.piv('torso', (0, 0, 0.04), pel)
    J.update(root=root, pelvis=pel, torso=tor, _hip_h=hip_h)
    b.part('rbox', (0.52, 0.72, 0.26), (0, 0, -0.04), JOINT, pel)                               # bassin mécanique
    tw_x, tw_y, th = 0.84, 1.0, 0.92
    for side, far in (('N', False), ('F', True)):
        sg = 1 if far else -1
        h = b.piv('hip' + side, (0, sg * 0.22, 0), pel)
        joint(b, h, 0.24)
        b.part('cyl', (0.13, 0.13, thigh), (0, 0, -thigh / 2), CHROME, h, seg=10)                 # vérin nu
        b.part('rbox', (0.3, 0.28, 0.2), (0.02, 0, -0.14), SHELL, h)                              # carénage cuisse
        k = b.piv('knee' + side, (0, 0, -thigh), h)
        joint(b, k)
        b.part('rbox', (0.3, 0.3, shin + 0.02), (0, 0, -shin / 2), SHELL, k)
        b.part('rbox', (0.03, 0.08, shin * 0.6), (0.15, 0, -shin / 2), RED, k, r2=0.4)          # voyant rouge tibia
        ft = b.piv('foot' + side, (0, 0, -shin), k)
        b.part('rbox', (0.6, 0.38, 0.16), (0.08, 0, -0.1), SLATE, ft, r2=0.45)                    # gros pied antidérapant
        b.part('rbox', (0.64, 0.4, 0.06), (0.08, 0, -0.17), JOINT, ft, r2=0.4)
        b.part('rbox', (0.07, 0.36, 0.06), (0.37, 0, -0.12), CYAN, ft, r2=0.4)
        J.update({'hip' + side: h, 'knee' + side: k, 'foot' + side: ft})
        s = b.piv('sh' + side, (0, sg * (tw_y / 2 + 0.1), th - 0.16), tor)
        joint(b, s, 0.28)
        b.part('rbox', (0.27, 0.27, 0.36), (0, 0, -0.17), SHELL, s)
        e = b.piv('el' + side, (0, 0, -0.36), s)
        joint(b, e, 0.21)
        b.part('cyl', (0.13, 0.13, 0.3), (0, 0, -0.14), CHROME, e, seg=10)                       # avant-bras squelettique
        b.part('rbox', (0.25, 0.25, 0.16), (0, 0, -0.1), SHELL, e)
        hd = b.piv('hand' + side, (0, 0, -0.32), e)
        J.update({'sh' + side: s, 'el' + side: e, 'hand' + side: hd})

    # torse : grosse coque d'électroménager, ventre = vitrine réfrigérée avec 3 plats sous plastique
    b.part('rbox', (tw_x, tw_y, th), (0, 0, th / 2), SHELL, tor, r2=0.42)
    b.part('rbox', (tw_x + 0.02, tw_y + 0.02, 0.04), (0, 0, th * 0.74), SEAM, tor)               # joint de coque
    b.part('rbox', (0.12, 0.66, 0.42), (tw_x / 2 - 0.02, 0, 0.36), SLATE, tor, r2=0.35)          # cadre de vitrine
    b.part('rbox', (0.04, 0.56, 0.32), (tw_x / 2 + 0.03, 0, 0.36), '#9fe4f6', tor, r2=0.25)      # fond givré
    for i, c in enumerate(('#f0c060', '#d84a3a', '#fbeed0')):                                  # plats « authentiques »
        b.part('rbox', (0.1, 0.17, 0.04), (tw_x / 2 + 0.05, -0.18 + i * 0.18, 0.24), '#ffffff', tor, r2=0.45)
        b.part('sph', (0.1, 0.14, 0.11), (tw_x / 2 + 0.06, -0.18 + i * 0.18, 0.3), c, tor)
    b.part('box', (0.02, 0.04, 0.16), (tw_x / 2 + 0.06, 0.22, 0.46), '#ffffff', tor, rot=(35, 0, 0))  # reflet
    b.part('rbox', (0.06, 0.66, 0.07), (tw_x / 2 + 0.02, 0, 0.62), PINK, tor, r2=0.4)            # bandeau prix néon
    b.part('box', (0.02, 0.3, 0.11), (tw_x / 2 - 0.035, 0.18, th - 0.17), 'tex:barcode', tor)   # code-barres poitrine
    b.part('rbox', (0.05, 0.13, 0.13), (tw_x / 2 - 0.03, -0.22, th - 0.17), GOLD, tor, r2=0.45)  # logo BlingCo
    b.part('cyl', (0.66, 0.74, 0.08), (0, 0, th + 0.01), JOINT, tor, seg=16)                     # collerette
    # tablier réglementaire en plastique (seul rappel du métier)
    b.part('rbox', (0.05, 0.66, 0.36), (tw_x / 2 - 0.03, 0, -0.06), '#fbfbff', tor, rot=(0, -6, 0), r2=0.4)
    b.part('rbox', (0.055, 0.67, 0.05), (tw_x / 2 - 0.01, 0, -0.2), PINK, tor, rot=(0, -6, 0))

    # terminal de paiement greffé dans le dos = POINT FAIBLE (pivot 'tpe'), branché par câbles
    tpe = b.piv('tpe', (-tw_x / 2 - 0.02, 0, th * 0.55), tor)
    b.part('rbox', (0.22, 0.56, 0.66), (-0.07, 0, 0), SLATE, tpe, r2=0.3)
    scr = b.part('rbox', (0.04, 0.44, 0.22), (-0.18, 0, 0.15), PINK, tpe, r2=0.3)
    scr.name = 'tpe_screen'
    for i in range(3):
        for j in range(2):
            b.part('rbox', (0.04, 0.11, 0.08), (-0.18, -0.13 + i * 0.13, -0.06 - j * 0.12), CYAN, tpe, r2=0.35)
    for sg in (-1, 1):
        b.part('cyl', (0.07, 0.07, 0.34), (0.02, sg * 0.17, 0.4), PINK, tpe, rot=(0, 50, 0), seg=8)
    b.part('sph', (0.12, 0.12, 0.12), (-0.18, 0.24, 0.3), RED, tpe)                              # voyant clignotant

    # tête : PAS de visage. Grand écran noir, fente capteur rouge qui balaie, sourire en pixels.
    head = b.piv('head', (0, 0, th + 0.06), tor)
    J['head'] = head
    b.part('cyl', (0.18, 0.18, 0.14), (0, 0, 0.02), CHROME, head, seg=10)                        # cou-vérin
    b.part('rbox', (0.66, 0.72, 0.56), (0, 0, 0.32), SHELL, head, r2=0.42)
    b.part('rbox', (0.14, 0.6, 0.42), (0.29, 0, 0.3), DARK, head, r2=0.4)                        # écran-visage
    b.part('rbox', (0.03, 0.44, 0.075), (0.365, 0, 0.38), RED, head, r2=0.45)                     # fente capteur
    b.part('sph', (0.05, 0.11, 0.11), (0.38, -0.07, 0.38), '#fff4f0', head)                      # point qui balaie
    p = 0.05
    for i, dz in zip(range(-4, 5), (3, 2, 1, 0, 0, 0, 1, 2, 3)):                                  # sourire pixel
        b.part('box', (0.03, p, p * 0.9), (0.365, i * p, 0.17 + dz * p * 0.6), CYAN, head)
    for sg in (-1, 1):
        b.part('cyl', (0.22, 0.22, 0.06), (0, sg * 0.37, 0.3), JOINT, head, rot=(90, 0, 0), seg=14)  # oreillettes
        b.part('cyl', (0.13, 0.13, 0.065), (0, sg * 0.375, 0.3), CYAN, head, rot=(90, 0, 0), seg=12)
    for sg in (-1, 1):                                                                            # antennes d'oreillette
        b.part('cyl', (0.03, 0.03, 0.2), (-0.04, sg * 0.42, 0.46), CHROME, head, rot=(sg * -20, 0, 0), seg=6)
        b.part('sph', (0.07, 0.07, 0.07), (-0.04, sg * 0.455, 0.56), RED, head)

    # « toque » = dissipateur thermique cannelé qui sert de BOUCLIER frontal (pivot 'toque')
    tq = b.piv('toque', (0, 0, 0.56), head)
    b.part('cyl', (0.7, 0.7, 0.14), (0, 0, 0.02), JOINT, tq, seg=18)
    b.part('cyl', (0.72, 0.72, 0.045), (0, 0, 0.07), CYAN, tq, seg=18)                           # anneau néon
    b.part('box', (0.02, 0.26, 0.06), (0.35, 0, 0.0), 'tex:barcode', tq)                        # code-barres front
    b.part('cyl', (0.5, 0.5, 0.4), (0, 0, 0.28), FIN, tq, seg=16)
    for i in range(10):                                                                           # ailettes
        a = i * math.pi / 5
        b.part('rbox', (0.17, 0.07, 0.42), (math.cos(a) * 0.26, math.sin(a) * 0.26, 0.28), FIN, tq,
               rot=(0, 0, math.degrees(a)), r2=0.45)
    b.part('sph', (0.78, 0.78, 0.32), (0, 0, 0.52), '#f4f6fb', tq, seg=18)                      # dôme bouffant
    for i in range(6):
        a = i * math.pi / 3 + math.pi / 6
        b.part('sph', (0.34, 0.34, 0.26), (math.cos(a) * 0.24, math.sin(a) * 0.24, 0.6), '#f4f6fb', tq)
    b.part('rbox', (0.05, 0.22, 0.13), (0.34, 0, 0.3), PINK, tq, r2=0.4)                         # étiquette BlingCo

    # bras proche : imprimante à additions (canon à tickets)
    pr = b.piv('printer', (0.04, 0, -0.06), J['handN'])
    b.part('rbox', (0.36, 0.34, 0.36), (0, 0, -0.14), SLATE, pr, r2=0.35)
    b.part('rbox', (0.05, 0.26, 0.05), (0.18, 0, -0.27), DARK, pr)                                # fente
    b.part('rbox', (0.05, 0.08, 0.08), (0.18, 0.1, -0.05), GOLD, pr, r2=0.45)                     # voyant €
    t = pr
    for i in range(4):                                                                            # ticket qui s'enroule
        t = b.piv('fx_ticket', (0.19, 0, -0.29) if i == 0 else (0, 0, -0.16), t)
        t.rotation_euler = (0, math.radians(12 if i == 0 else 18), 0)
        b.part('box', (0.02, 0.2, 0.17), (0, 0, -0.08), '#fff3d6', t)
        b.part('box', (0.025, 0.12, 0.025), (0.004, 0, -0.06), RED, t)
    # bras éloigné : fouet rotatif industriel, axe = avant-bras (le jeu le fait tourner sur X)
    mount = b.piv('whisk_mount', (0.02, 0, -0.04), J['handF'])
    mount.rotation_euler = (0, math.radians(90), 0)
    wk = b.piv('whisk', (0, 0, 0), mount)
    b.part('cyl', (0.16, 0.16, 0.22), (0.08, 0, 0), SLATE, wk, rot=(0, 90, 0), seg=12)          # moteur
    b.part('cyl', (0.06, 0.06, 0.16), (0.24, 0, 0), CHROME, wk, rot=(0, 90, 0), seg=8)
    for i in range(4):
        b.part('sph', (0.5, 0.3, 0.03), (0.52, 0, 0), '#c8d0e2', wk, rot=(i * 45, 0, 0))
    return J


POSE = dict(shN=40, elN=60, shF=30, elF=50, hipN=6, hipF=-6, kneeN=-6)
for old in [x for x in bpy.data.scenes if x.name.startswith("S3K_asr")]:
    bpy.data.scenes.remove(old)
renders = []
sc = setup_scene("S3K_asr", 460, 460, style='funk')
b = B(sc)
J = build_asr(b)
apply_pose(J, POSE)
for label, yaw in (('face', 90), ('trois_quarts', 45), ('profil', 0), ('dos', 200)):
    for o in [o for o in sc.collection.objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 460, 1.6, yaw=yaw, ppu=110)
    p = os.path.join(SHEET_DIR, "asr_%s.png" % label)
    render_to(sc, p)
    renders.append(p)
if EXPORT:
    apply_pose(J, {})
    export_glb(sc, os.path.join(MODEL_DIR, "asr.glb"))
result = {"renders": renders}
