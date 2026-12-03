# Validé par Maxime le 21/11/2026 (« excellent »).
# Sbires du Kalt (2026) — choix de Maxime (21/11/2026) : « physio + robot-cordon » ; gag « un peu des 3 » :
# panneau « PAS CE SOIR » (refoule tout le monde, même les sbires), tampon VIP / REFOULÉ sur le front, mètre ruban
# pour mesurer les baskets (dress code absurde). Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\physio_kalt.py", encoding="utf-8").read())
# Style toon (02/12/2026) : même identité (armoire à glace en costume sombre, chemise blanche, cravate fine, crâne rasé,
# lunettes noires, oreillette, brassard doré — maintenant bien visible sur le bras gauche —, bras droit mécanique à tampon,
# panneau rouge, mètre ruban jaune) ; carrure énorme, tête ~1/4, grosses mains et chaussures, costume bleu nuit à revers
# plus clairs (jamais noir pur). Robot-cordon : potelet doré plus trapu, yeux LED cyan, cordon de velours épais.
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
C = dict(suit='#2c3150', suit_l='#454c78', suit_d='#21243c', shirt='#f6f1e6', tie='#2a2238', gold='#ffc63a',
         gold_d='#d99a1c', red='#d81a3a', skin='#c98b5f', skin_d='#a86c48', steel='#aab4cc', steel_d='#6e7896',
         glass='#1c1f30', lens='#33427e', white='#fffaf0', tape='#ffd23f', shoe='#262a40', sole='#41476e',
         brow='#4a2e1e', cyan='#46f2ff', navy='#30365e', velvet='#c8183a')


def set_pose(J, p):
    """Pose en degrés « vers l'avant » (même convention que systems/Animator.js)."""
    for k, v in p.items():
        J[k].rotation_euler = (0, -math.radians(v), 0)


def physio(b, pose=None):
    """Physio humain-cyborg : armoire à glace en costume sombre, brassard doré, oreillette, bras droit mécanique
    (tampon VIP/REFOULÉ), main gauche : panneau « PAS CE SOIR » ; mètre ruban à la ceinture."""
    J = {}
    root = b.piv('root')
    pel = b.piv('pelvis', (0, 0, 0.78), root)
    J.update(root=root, pelvis=pel)
    b.part('rbox', (0.44, 0.62, 0.26), (0, 0, -0.03), C['suit'], pel)
    for side, sg in (('N', -1), ('F', 1)):
        h = b.piv('hip' + side, (0, sg * 0.17, 0), pel)
        b.part('rbox', (0.31, 0.3, 0.36), (0, 0, -0.15), C['suit'], h)
        k = b.piv('knee' + side, (0, 0, -0.3), h)
        b.part('rbox', (0.28, 0.28, 0.32), (0, 0, -0.14), C['suit'], k)
        ft = b.piv('foot' + side, (0, 0, -0.29), k)
        b.part('rbox', (0.52, 0.33, 0.18), (0.09, 0, -0.09), C['shoe'], ft, r2=0.42)         # gros souliers vernis
        b.part('rbox', (0.54, 0.35, 0.05), (0.09, 0, -0.17), C['sole'], ft, r2=0.4)
        b.part('rbox', (0.14, 0.12, 0.03), (0.24, 0, -0.005), C['sole'], ft, r2=0.45)        # reflet du vernis
        J.update({'hip' + side: h, 'knee' + side: k, 'foot' + side: ft})
    tor = b.piv('torso', (0, 0, 0.05), pel)
    J['torso'] = tor
    b.part('rbox', (0.6, 0.92, 0.8), (0, 0, 0.4), C['suit'], tor, r2=0.35)                  # carrure énorme
    b.part('rbox', (0.64, 1.06, 0.32), (0, 0, 0.66), C['suit'], tor, r2=0.45)               # épaules
    b.part('rbox', (0.04, 0.24, 0.5), (0.3, 0, 0.5), C['shirt'], tor, r2=0.4)               # chemise
    b.part('rbox', (0.035, 0.075, 0.38), (0.322, 0, 0.46), C['tie'], tor, r2=0.4)           # cravate fine
    b.part('rbox', (0.045, 0.11, 0.07), (0.325, 0, 0.68), C['tie'], tor, r2=0.4)
    for sg in (-1, 1):
        b.part('rbox', (0.05, 0.12, 0.46), (0.31, sg * 0.15, 0.52), C['suit_l'], tor, rot=(sg * 12, 0, 0), r2=0.4)  # revers
    tape = b.piv('metre', (0.12, -0.49, 0.1), tor)                                           # mètre ruban jaune
    b.part('cyl', (0.18, 0.18, 0.09), (0, 0, 0), C['tape'], tape, rot=(90, 0, 0), seg=14)
    b.part('cyl', (0.07, 0.07, 0.1), (0, 0, 0), C['steel_d'], tape, rot=(90, 0, 0), seg=10)
    b.part('rbox', (0.3, 0.025, 0.04), (0.2, -0.01, -0.06), C['tape'], tape, r2=0.3)
    hd = b.piv('head', (0.02, 0, 0.84), tor)
    J['head'] = hd
    b.part('cyl', (0.36, 0.38, 0.16), (0, 0, 0.02), C['skin'], hd, seg=14)                  # cou épais
    b.part('sph', (0.46, 0.44, 0.52), (0.02, 0, 0.28), C['skin'], hd, seg=16)                # crâne rasé
    b.part('sph', (0.5, 0.5, 0.32), (0.05, 0, 0.15), C['skin'], hd, seg=16)                  # mâchoire carrée
    b.part('sph', (0.15, 0.13, 0.14), (0.27, 0, 0.24), C['skin_d'], hd)                      # nez
    for sg in (-1, 1):
        b.part('sph', (0.08, 0.06, 0.13), (0.0, sg * 0.23, 0.27), C['skin_d'], hd)            # oreilles
        lens = b.piv('fx_lens', (0.225, sg * 0.1, 0.34), hd)
        lens.rotation_euler = (0, 0, math.radians(sg * 20))
        b.part('rbox', (0.05, 0.17, 0.11), (0, 0, 0), C['glass'], lens, r2=0.4)              # lunettes noires
        b.part('rbox', (0.03, 0.14, 0.075), (0.015, 0, 0), C['lens'], lens, r2=0.4)
        b.part('box', (0.02, 0.05, 0.02), (0.032, -0.03, 0.02), '#ffffff', lens, rot=(-25, 0, 0))
        b.part('box', (0.24, 0.02, 0.03), (0.1, sg * 0.215, 0.35), C['glass'], hd)            # branches
        toon_brow(b, hd, (0.22, sg * 0.1, 0.43), w=0.15, yaw=sg * 20, tilt=sg * 18, col=C['brow'], t=0.045)
        b.part('rbox', (0.03, 0.06, 0.03), (0.275, sg * 0.075, 0.1), '#6a2a2a', hd, rot=(-sg * 30, 0, 0), r2=0.45)
    b.part('box', (0.04, 0.06, 0.04), (0.24, 0, 0.35), C['glass'], hd)                         # pont des lunettes
    b.part('rbox', (0.03, 0.1, 0.03), (0.28, 0, 0.11), '#6a2a2a', hd, r2=0.45)                # bouche fermée
    b.part('sph', (0.05, 0.05, 0.05), (0.01, -0.255, 0.26), '#e8eaf4', hd)                    # oreillette + fil
    b.part('rbox', (0.02, 0.02, 0.24), (-0.04, -0.23, 0.13), '#e8eaf4', hd, rot=(12, 0, 0))
    for side, sg in (('N', -1), ('F', 1)):
        sh = b.piv('sh' + side, (0, sg * 0.53, 0.66), tor)
        el = b.piv('el' + side, (0, 0, -0.3), sh)
        hn = b.piv('hand' + side, (0, 0, -0.29), el)
        J.update({'sh' + side: sh, 'el' + side: el, 'hand' + side: hn})
        if side == 'N':                                                                       # bras cyborg + tampon
            b.part('sph', (0.3, 0.3, 0.3), (0, 0, 0), C['steel_d'], sh)
            b.part('rbox', (0.22, 0.22, 0.3), (0, 0, -0.15), C['steel'], sh, r2=0.4)
            b.part('cyl', (0.07, 0.07, 0.28), (0.1, -0.06, -0.15), C['steel_d'], sh, seg=10)  # vérin
            b.part('sph', (0.2, 0.2, 0.2), (0, 0, 0), C['steel_d'], el)
            b.part('rbox', (0.25, 0.25, 0.26), (0, 0, -0.14), C['steel'], el, r2=0.4)
            b.part('cyl', (0.13, 0.13, 0.12), (0, 0, -0.03), C['gold_d'], hn, seg=12)           # tampon
            b.part('cyl', (0.28, 0.28, 0.12), (0, 0, -0.1), C['gold'], hn, seg=16)
            b.part('cyl', (0.29, 0.29, 0.04), (0, 0, -0.17), C['red'], hn, seg=16)
            b.piv('tampon', (0.02, 0, -0.19), hn)
        else:                                                                                 # bras humain, brassard doré
            b.part('sph', (0.32, 0.32, 0.32), (0, 0, 0), C['suit'], sh)
            b.part('rbox', (0.27, 0.27, 0.32), (0, 0, -0.15), C['suit'], sh, r2=0.4)
            b.part('cyl', (0.31, 0.31, 0.11), (0, 0, -0.13), C['gold'], sh, seg=16)           # brassard BlingCo
            b.part('cyl', (0.315, 0.315, 0.03), (0, 0, -0.13), C['gold_d'], sh, seg=16)
            b.part('rbox', (0.25, 0.25, 0.26), (0, 0, -0.14), C['suit'], el, r2=0.4)
            b.part('rbox', (0.27, 0.27, 0.06), (0, 0, -0.26), C['shirt'], el, r2=0.4)         # poignet de chemise
            b.part('sph', (0.27, 0.25, 0.28), (0.02, 0, -0.08), C['skin'], hn)               # main en moufle
            b.part('sph', (0.11, 0.1, 0.13), (0.1, -0.09, -0.03), C['skin'], hn)
            pn = b.piv('panneau', (0.1, 0, 0.05), hn)
            b.part('rbox', (0.045, 0.045, 0.92), (0, 0, 0.44), C['steel'], pn, r2=0.4)         # manche : panneau levé
            b.part('rbox', (0.045, 0.54, 0.32), (0.01, 0, 1.04), C['red'], pn, r2=0.3)        # « PAS CE SOIR »
            b.part('rbox', (0.05, 0.44, 0.1), (0.016, 0, 1.06), C['white'], pn, r2=0.35)
            for y in (-0.13, 0, 0.13):
                b.part('rbox', (0.052, 0.09, 0.035), (0.02, y, 1.06), C['red'], pn, r2=0.4)
    set_pose(J, pose or {})
    return root


def robot_cordon(b):
    """Robot-cordon : potelet doré motorisé sur chenilles, qui déroule son cordon de velours rouge et bloque le passage.
    Le jeu masque toutes les pièces qui dépassent y > 0,8 quand il est étourdi (cordon décroché) : le cordon y est entier."""
    r = b.piv('robot_cordon')
    for y in (-0.11, 0.11):                                                                   # chenilles
        b.part('rbox', (0.44, 0.13, 0.17), (0, y, 0.09), C['navy'], r, r2=0.45)
        for x in (-0.13, 0.13):
            b.part('cyl', (0.1, 0.1, 0.14), (x, y, 0.09), C['steel'], r, rot=(90, 0, 0), seg=10)
    b.part('rbox', (0.34, 0.26, 0.1), (0, 0, 0.2), C['suit_l'], r, r2=0.4)
    b.part('cyl', (0.26, 0.26, 0.08), (0, 0, 0.28), C['gold_d'], r, seg=16)                  # pied du potelet
    b.part('cyl', (0.14, 0.14, 0.66), (0, 0, 0.62), C['gold'], r, seg=14)                   # potelet
    b.part('cyl', (0.18, 0.18, 0.05), (0, 0, 0.5), C['gold_d'], r, seg=14)
    b.part('sph', (0.32, 0.32, 0.3), (0, 0, 1.03), C['gold'], r)                             # tête-boule
    b.part('sph', (0.08, 0.08, 0.06), (0.06, -0.07, 1.13), '#fff2c0', r)
    for sg in (-1, 1):                                                                        # « yeux » LED froncés
        b.part('rbox', (0.04, 0.075, 0.1), (0.145, sg * 0.06, 1.04), C['cyan'], r, rot=(sg * 22, 0, 0), r2=0.45)
    b.part('sph', (0.1, 0.1, 0.1), (0, 0.09, 0.9), C['gold_d'], r)                           # crochet du cordon
    ys = [0.12, 0.84, 1.04, 1.24, 1.44, 1.6]                                                  # cordon de velours (léger creux)
    pts = [(y, 0.9 - 0.12 * math.sin(math.pi * (y - 0.12) / 1.48)) for y in ys]
    for (y0, z0), (y1, z1) in zip(pts, pts[1:]):
        L = math.hypot(y1 - y0, z1 - z0)
        ang = math.degrees(math.atan2(-(y1 - y0), z1 - z0))
        b.part('cyl', (0.09, 0.09, L + 0.02), (0, (y0 + y1) / 2, (z0 + z1) / 2), C['velvet'], r, rot=(ang, 0, 0), seg=10)
    for y, z in pts[1:-1]:
        b.part('sph', (0.095, 0.095, 0.095), (0, y, z), C['velvet'], r)
    b.part('rbox', (0.08, 0.14, 0.09), (0, 1.64, 0.88), C['gold'], r, r2=0.45)                # mousqueton doré
    b.piv('cordon_fin', (0, 1.6, 0.88), r)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_physio", 980, 520)
bb = B(sc)
p1 = physio(bb, dict(shN=50, elN=25, shF=8, elF=12)); p1.location = (0, -0.9, 0)
rc = robot_cordon(bb); rc.location = (0.6, 0.2, 0)
# dress code : une basket mesurée au mètre ruban
bb.part('rbox', (0.4, 0.18, 0.15), (1.2, -1.2, 0.09), C['white'], None, r2=0.42)
bb.part('rbox', (0.42, 0.2, 0.05), (1.2, -1.2, 0.025), '#e2b878', None, r2=0.4)
bb.part('rbox', (0.56, 0.03, 0.04), (1.2, -1.32, 0.17), C['tape'], None, r2=0.3)
for label, yaw in (('trois_quarts', 35), ('face', 90)):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 980, 1.0, yaw=yaw, ppu=170)
    sc.view_layers[0].update()  # sinon la lumière toon lit une matrice de caméra périmée
    p = os.path.join(SHEET_DIR, f"physio_{label}.png"); render_to(sc, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    out = []
    for name, fn in (("physio_kalt", physio), ("robot_cordon", robot_cordon)):
        s = scene("S3K_exp_" + name, 64, 64)
        fn(B(s))
        export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
        out.append(name)
    result["glb"] = out
