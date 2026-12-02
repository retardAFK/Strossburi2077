# Niveau 1 (Petite France, futur) : le boss « Chef Addition-Salée » (design non retenu, remplacé par l'ASR-67).
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\chef.py", encoding="utf-8").read())
# ou en arrière-plan : blender -b --factory-startup --python tools/blender/chef.py
# Étape VALIDATION : produit seulement les planches tools/blender/out/chef_*.png.
# Mettre EXPORT = True une fois le design validé pour écrire assets/models/chef.glb.
# Style toon (02/12/2026) : adulte caricaturé (grosse tête ronde, gros nez, ventre énorme, petites jambes, grandes
# mains), même identité : veste croisée blanche à boutons « BlingCoin », foulard rouge, pantalon pied-de-poule,
# sabots blancs à liseré néon, moustache en crocs, monocle doré + étiquette de prix, toque géante = bouclier.
import importlib, sys, os, math
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = False
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
os.makedirs(SHEET_DIR, exist_ok=True)

# motif gardé (il a un sens) : pantalon à carreaux de cuisine, carreaux plus gros pour rester lisibles
s3k_lib.PATTERNS['chef_check'] = [[('#262a44' if ((x // 4) + (y // 4)) % 2 == 0 else '#f2f0ea') for x in range(16)] for y in range(16)]

SKIN, SKIN_D, CHEEK, HAIR = '#f4bc98', '#e29a7a', '#f59a8a', '#4a2c1c'
WHITE, GOLD, PINK, CYAN, RED, SLATE = '#f8f6f0', '#ffc23a', '#ff2e88', '#38f2ff', '#e8363e', '#2c3050'


def mitten(b, hd, sg):
    b.part('sph', (0.27, 0.25, 0.28), (0.02, 0, -0.1), SKIN, hd)
    b.part('sph', (0.11, 0.1, 0.13), (0.11, -sg * 0.11, -0.04), SKIN, hd)


def build_chef(b):
    """Gros chef étoilé du futur. Pivots standards (CLAUDE.md) + 'toque', 'tpe', 'roll', 'ladle'."""
    J = {}
    root = b.piv('root')
    hip_h, thigh, shin = 0.8, 0.3, 0.3
    pel = b.piv('pelvis', (0, 0, hip_h), root)
    tor = b.piv('torso', (0, 0, 0), pel)
    J.update(root=root, pelvis=pel, torso=tor, _hip_h=hip_h)
    b.part('rbox', (0.5, 0.7, 0.26), (0, 0, -0.04), 'tex:chef_check', pel)
    tw_x, tw_y, th = 0.8, 0.92, 0.88
    for side, far in (('N', False), ('F', True)):
        sg = 1 if far else -1
        h = b.piv('hip' + side, (0, sg * 0.2, 0), pel)
        b.part('rbox', (0.32, 0.32, thigh + 0.08), (0, 0, -thigh / 2), 'tex:chef_check', h)
        k = b.piv('knee' + side, (0, 0, -thigh), h)
        b.part('rbox', (0.3, 0.3, shin + 0.04), (0, 0, -shin / 2), 'tex:chef_check', k)
        ft = b.piv('foot' + side, (0, 0, -shin), k)
        b.part('rbox', (0.58, 0.36, 0.2), (0.08, 0, -0.1), WHITE, ft, r2=0.45)                  # gros sabots de cuisine
        b.part('rbox', (0.6, 0.38, 0.05), (0.08, 0, -0.18), PINK, ft, r2=0.4)                    # semelle néon
        J.update({'hip' + side: h, 'knee' + side: k, 'foot' + side: ft})
        s = b.piv('sh' + side, (0, sg * (tw_y / 2 + 0.1), th - 0.16), tor)
        b.part('sph', (0.32, 0.32, 0.32), (0, 0, 0), WHITE, s)
        b.part('rbox', (0.28, 0.28, 0.36), (0, 0, -0.16), WHITE, s)
        e = b.piv('el' + side, (0, 0, -0.34), s)
        b.part('rbox', (0.26, 0.26, 0.28), (0, 0, -0.12), WHITE, e)
        b.part('rbox', (0.3, 0.3, 0.08), (0, 0, -0.25), GOLD, e)                                 # manchette dorée
        hd = b.piv('hand' + side, (0, 0, -0.3), e)
        mitten(b, hd, sg)
        J.update({'sh' + side: s, 'el' + side: e, 'hand' + side: hd})

    # veste de chef croisée + ventre énorme, boutons « BlingCoin », ceinture néon, foulard rouge
    b.part('rbox', (tw_x, tw_y, th), (0, 0, th / 2), WHITE, tor, r2=0.45)
    b.part('sph', (0.96, 1.0, 0.78), (0.1, 0, 0.36), WHITE, tor)                                 # ventre
    for row in range(3):
        for sg in (-1, 1):
            p = on_ellipsoid((0.1, 0, 0.36), (0.48, 0.5, 0.39), sg * 18, 30 - row * 22, 0.01)
            b.part('cyl', (0.1, 0.1, 0.04), p, GOLD, tor, rot=(0, 90 - (30 - row * 22), sg * 18), seg=12)
    b.part('cyl', (0.92, 1.0, 0.08), (0.06, 0, 0.13), PINK, tor, seg=20)                            # ceinture néon
    b.part('rbox', (0.4, 0.62, 0.14), (0.16, 0, th - 0.02), RED, tor, r2=0.45)                   # foulard rouge
    knot = b.piv('fx_knot', (0.42, 0.08, th - 0.12), tor)
    knot.rotation_euler = (math.radians(20), 0, 0)
    b.part('rbox', (0.06, 0.16, 0.2), (0, 0, -0.06), RED, knot, r2=0.45)
    b.part('rbox', (0.04, 0.18, 0.1), (0.36, -0.3, th - 0.26), PINK, tor, rot=(0, -20, -30), r2=0.4)  # badge « ÉTOILÉ »

    # terminal de paiement greffé dans le dos = POINT FAIBLE (pivot 'tpe')
    tpe = b.piv('tpe', (-tw_x / 2 - 0.02, 0, th * 0.55), tor)
    b.part('rbox', (0.2, 0.5, 0.6), (-0.06, 0, 0), SLATE, tpe, r2=0.3)
    scr = b.part('rbox', (0.04, 0.38, 0.2), (-0.16, 0, 0.14), PINK, tpe, r2=0.3)
    scr.name = 'tpe_screen'
    for i in range(3):                                                                            # pavé numérique
        for j in range(2):
            b.part('rbox', (0.04, 0.1, 0.07), (-0.16, -0.11 + i * 0.11, -0.06 - j * 0.1), CYAN, tpe, r2=0.35)
    b.part('box', (0.03, 0.3, 0.05), (-0.16, 0, -0.27), '#fff3d6', tpe)                         # ticket qui sort
    for sg in (-1, 1):                                                                            # câbles vers la nuque
        b.part('cyl', (0.06, 0.06, 0.32), (0.02, sg * 0.16, 0.38), '#aab4cc', tpe, rot=(0, 50, 0), seg=8)

    # tête : ronde, gros nez, joues rouges, moustache en crocs, monocle doré, sourcils froncés
    head = b.piv('head', (0, 0, th + 0.02), tor)
    J['head'] = head
    hc, hr = (0.04, 0, 0.36), (0.38, 0.38, 0.37)
    b.part('cyl', (0.3, 0.3, 0.12), (0, 0, 0.02), SKIN, head)
    b.part('sph', [r * 2 for r in hr], hc, SKIN, head, seg=18)
    b.part('sph', (0.7, 0.74, 0.4), (0.08, 0, 0.2), SKIN, head, seg=16)                          # bajoues
    b.part('sph', (0.24, 0.22, 0.2), (0.44, 0, 0.3), SKIN_D, head, seg=14)                      # gros nez
    for sg in (-1, 1):
        b.part('sph', (0.14, 0.1, 0.18), (0.0, sg * 0.38, 0.36), SKIN_D, head)                   # oreilles
        b.part('sph', (0.16, 0.14, 0.12), on_ellipsoid((0.08, 0, 0.2), (0.35, 0.37, 0.2), sg * 42, 10), CHEEK, head)
        mu = b.piv('fx_moustache', (0.42, sg * 0.12, 0.2), head)
        mu.rotation_euler = (math.radians(sg * 18), 0, math.radians(sg * 16))
        b.part('rbox', (0.1, 0.22, 0.09), (0, 0, 0), HAIR, mu, r2=0.48)                          # moustache en crocs
        b.part('cone', (0.08, 0.08, 0.16), (0, sg * 0.13, 0.06), HAIR, mu, rot=(-sg * 50, 0, 0), r2=0.1)
        ey = on_ellipsoid(hc, hr, sg * 24, 6, 0.02)
        if sg < 0:  # monocle doré (verre teinté) + chaînette et étiquette de prix
            ring = b.piv('fx_monocle', on_ellipsoid(hc, hr, -24, 6, 0.03), head)
            ring.rotation_euler = (0, math.radians(-6), math.radians(-24))
            b.part('cyl', (0.25, 0.25, 0.03), (0, 0, 0), GOLD, ring, rot=(0, 90, 0), seg=16)
            b.part('cyl', (0.02, 0.02, 0.22), (0.02, -0.08, -0.17), GOLD, ring, rot=(20, 0, 0), seg=6)
            b.part('rbox', (0.03, 0.14, 0.09), (0.03, -0.12, -0.3), '#fff3d6', ring, rot=(-15, 0, 0), r2=0.3)
        toon_eye(b, head, ey, w=0.14, h=0.17, yaw=sg * 24, look=(0.0, 0.2), white='#dff6ff' if sg < 0 else '#fffaf0', pitch=6)
        toon_brow(b, head, on_ellipsoid(hc, hr, sg * 22, 24, -0.02), w=0.2, yaw=sg * 22, tilt=sg * 20, col=HAIR, t=0.06)
    b.part('rbox', (0.03, 0.16, 0.035), (0.39, 0, 0.1), '#8a3a2a', head, r2=0.45)               # bouche pincée
    b.part('sph', (0.56, 0.7, 0.4), (-0.12, 0, 0.5), HAIR, head, seg=16)                         # cheveux sous la toque

    # toque géante = BOUCLIER frontal (pivot 'toque')
    tq = b.piv('toque', (0, 0, 0.66), head)
    b.part('cyl', (0.8, 0.8, 0.16), (0, 0, 0.02), WHITE, tq, seg=18)                             # bandeau
    b.part('cyl', (0.82, 0.82, 0.05), (0, 0, -0.04), GOLD, tq, seg=18)                           # liseré or
    b.part('cyl', (0.74, 0.74, 0.46), (0, 0, 0.3), WHITE, tq, seg=18)
    b.part('sph', (0.98, 0.98, 0.42), (0, 0, 0.58), WHITE, tq, seg=18)                           # plis bouffants
    for i in range(6):
        a = i * math.pi / 3
        b.part('sph', (0.42, 0.42, 0.34), (math.cos(a) * 0.3, math.sin(a) * 0.3, 0.64), WHITE, tq)
    b.part('rbox', (0.05, 0.3, 0.2), (0.36, 0, 0.24), PINK, tq, r2=0.4)                          # enseigne « B » BlingCo
    b.part('rbox', (0.055, 0.12, 0.08), (0.375, 0, 0.24), GOLD, tq, r2=0.4)

    # arme : rouleau de tickets d'addition qui se déroule (main proche)
    roll = b.piv('roll', (0.08, 0, -0.16), J['handN'])
    b.part('cyl', (0.3, 0.3, 0.32), (0, 0, 0), '#fff3d6', roll, rot=(90, 0, 0), seg=16)
    b.part('cyl', (0.1, 0.1, 0.34), (0, 0, 0), GOLD, roll, rot=(90, 0, 0), seg=10)
    t = roll
    for i in range(4):                                                                            # ruban de ticket
        t = b.piv('fx_ticket', (0.13, 0, -0.04) if i == 0 else (0, 0, -0.2), t)
        t.rotation_euler = (0, math.radians(16 if i else 0), 0)
        b.part('box', (0.02, 0.26, 0.2), (0, 0, -0.1), '#fff3d6', t)
        b.part('box', (0.025, 0.16, 0.03), (0.004, 0, -0.07), RED, t)
    # main éloignée : louche-scanner
    ld = b.piv('ladle', (0.04, 0, -0.12), J['handF'])
    b.part('cyl', (0.06, 0.06, 0.8), (0, 0, 0.26), '#aab4cc', ld, seg=8)
    b.part('sph', (0.3, 0.3, 0.16), (0, 0, -0.16), '#aab4cc', ld, seg=14)
    b.part('cyl', (0.22, 0.22, 0.03), (0, 0, -0.1), CYAN, ld, seg=14)
    return J


POSE = dict(shN=35, elN=70, shF=15, elF=50, hipN=8, hipF=-8, kneeN=-6, torso=-4)
renders = []
sc = setup_scene("S3K_chef", 460, 460, style='funk')
b = B(sc)
J = build_chef(b)
apply_pose(J, POSE)
for label, yaw in (('face', 90), ('trois_quarts', 45), ('profil', 0), ('dos', 200)):
    for o in [o for o in sc.collection.objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 460, 1.6, yaw=yaw, ppu=110)
    p = os.path.join(SHEET_DIR, "chef_%s.png" % label)
    render_to(sc, p)
    renders.append(p)
if EXPORT:
    apply_pose(J, {})
    export_glb(sc, os.path.join(MODEL_DIR, "chef.glb"))
result = {"renders": renders}
