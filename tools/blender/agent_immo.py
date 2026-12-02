# Validé par Maxime le 21/11/2026 (« parfait »).
# Sbire niveau 3 (Port du Rhin 2026) : l'Agent immobilier-clone, mini-copie du Promoteur (start-up boy).
# Choix de Maxime (21/11/2026) : « agents immobiliers-clones » ; gag = ils posent des pancartes VENDU partout
# (même sur les mouettes et sur l'Ultra). Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\agent_immo.py", encoding="utf-8").read())
# Pivots standards (CLAUDE.md §6) + footN/F + `pancarte` (main gauche, la pancarte qu'il plante). Regarde vers +X.
# Style toon (02/12/2026) : grosse tête (~1/3), membres courts et épais, mains en moufle, grosses baskets ; même
# identité (costume bleu, doudoune sans manches à logo, cravate rouge, undercut + houppe, lunettes rondes, écouteur,
# sourire de vendeur, tablette « offre de prêt », pancarte VENDU + 3 de rechange dans le dos). Hauteur ~1,9.
import importlib, sys, os, math
import bpy, bmesh
from mathutils import Euler, Matrix
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
SUIT, VEST, SKIN, SKIN_D = '#5a6ea2', '#1e2c58', '#f0b48a', '#da946c'
RED, WHITE, SHIRT, DARK = '#e8303a', '#fbfaf2', '#f2f0ea', '#1c1f30'
HAIR, HAIR_L, FRAME, WOOD = '#5a3a22', '#8e6232', '#3a2414', '#c98b52'
HIP = 0.66  # hauteur du bassin


def pancarte(b, parent, loc, k=1.0, rot=(0, 0, 0)):
    """Pancarte « VENDU » : piquet en bois, panneau blanc, bandeau rouge (pied du piquet = origine)."""
    p = b.piv('pancarte', loc, parent)
    p.rotation_euler = [math.radians(a) for a in rot]
    p.scale = (k, k, k)
    b.part('rbox', (0.05, 0.05, 0.56), (0, 0, 0.28), WOOD, p, r2=0.3)
    b.part('rbox', (0.055, 0.36, 0.25), (0.01, 0, 0.6), WHITE, p, r2=0.18)
    b.part('rbox', (0.065, 0.3, 0.09), (0.01, 0, 0.6), RED, p, r2=0.25)                      # « VENDU »
    return p


def grin(b, parent, loc, r, col, bend=0.0, rot=(0, 0, 0), depth=0.05):
    """Demi-disque (bord plat en haut) dans le plan YZ, courbé (x -= bend * y²) sur le visage : sourire."""
    bm, n = bmesh.new(), 12
    ring = [(r * math.cos(math.pi * (1 + i / n)), 0.8 * r * math.sin(math.pi * (1 + i / n))) for i in range(n + 1)]
    fr, bk = [[bm.verts.new((s * depth / 2 - bend * y * y, y, z)) for y, z in ring] for s in (1, -1)]
    for f in [fr, bk[::-1], [fr[0], fr[n], bk[n], bk[0]]] + [[fr[i + 1], fr[i], bk[i], bk[i + 1]] for i in range(n)]:
        bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('s3k_grin')
    bm.to_mesh(me); bm.free()
    me.materials.append(M(col))
    o = bpy.data.objects.new('p_grin', me)
    b.sc.collection.objects.link(o)
    o.parent, o.location, o.rotation_euler = parent, loc, [math.radians(a) for a in rot]
    return o


def head(b, hd):
    """Tête de start-up boy : lunettes rondes sur grands yeux, sourire de vendeur, houppe gominée, écouteur."""
    hc, hr = (0.02, 0, 0.28), (0.29, 0.28, 0.29)
    b.part('sph', (hr[0] * 2, hr[1] * 2, hr[2] * 2), hc, SKIN, hd, seg=16)
    b.part('sph', (0.52, 0.5, 0.3), (0.05, 0, 0.15), SKIN, hd, seg=16)                       # joues / mâchoire
    b.part('sph', (0.14, 0.12, 0.13), (0.33, 0, 0.24), SKIN_D, hd, seg=12)                   # nez rond
    for sg in (-1, 1):
        b.part('sph', (0.09, 0.07, 0.13), (0.01, sg * 0.28, 0.27), SKIN_D, hd)                 # oreilles
        loc = on_ellipsoid(hc, hr, sg * 24, 10, inset=0.015)
        fr = b.piv('fx_glasses', loc, hd)
        fr.rotation_euler = (0, math.radians(-10), math.radians(sg * 24))
        b.part('cyl', (0.2, 0.2, 0.03), (-0.004, 0, 0), FRAME, fr, rot=(0, 90, 0), seg=16)    # monture ronde
        b.part('cyl', (0.165, 0.165, 0.03), (0.004, 0, 0), '#e4f4ff', fr, rot=(0, 90, 0), seg=16)  # verre
        toon_eye(b, hd, loc, w=0.1, h=0.13, yaw=sg * 24, pitch=10, look=(-sg * 0.2, 0.1))
        toon_brow(b, hd, on_ellipsoid(hc, hr, sg * 22, 30, inset=-0.01), w=0.13, yaw=sg * 22, tilt=-sg * 12,
                  col=HAIR, t=0.035)                                                              # sourcils levés (zèle)
        b.part('box', (0.02, 0.025, 0.02), (0.12, sg * 0.29, 0.3), FRAME, hd)                   # branches
    b.part('rbox', (0.05, 0.06, 0.025), (0.3, 0, 0.33), FRAME, hd, r2=0.45)                   # pont des lunettes
    # sourire de vendeur XXL : grand « D » de dents blanches bordé de rouge, courbé sur le visage
    grin(b, hd, (0.29, 0, 0.13), 0.12, '#8a2e2a', bend=2.4, rot=(0, 14, 0))
    grin(b, hd, (0.302, 0, 0.125), 0.1, WHITE, bend=2.4, rot=(0, 14, 0))
    b.part('box', (0.02, 0.17, 0.012), (0.33, 0, 0.09), '#c8c4d0', hd, rot=(0, 14, 0))       # entre les dents
    # undercut (côtés courts, plus foncés) + houppe gominée qui monte vers l'avant
    b.part('sph', (0.6, 0.57, 0.5), (-0.03, 0, 0.36), HAIR, hd, seg=16)
    b.part('rbox', (0.3, 0.36, 0.14), (0.05, 0, 0.58), HAIR_L, hd, rot=(0, -18, 0), r2=0.45)
    b.part('sph', (0.22, 0.4, 0.22), (0.17, 0, 0.64), HAIR_L, hd, rot=(0, -30, 0))           # vague de la houppe
    b.part('sph', (0.06, 0.06, 0.07), (0.03, -0.31, 0.26), '#ffffff', hd)                    # écouteur sans fil


def build_agent(b, pose=None):
    pose = pose or {}
    rot = lambda o, k: setattr(o, 'rotation_euler', (0, math.radians(pose.get(k, 0)), 0))
    root = b.piv('root')
    pel = b.piv('pelvis', (0, 0, HIP), root)
    b.part('rbox', (0.3, 0.42, 0.2), (0, 0, -0.03), SUIT, pel)                               # bassin
    thigh, shin = 0.26, 0.24
    for side, sg in (('N', -1), ('F', 1)):
        h = b.piv('hip' + side, (0, sg * 0.11, 0), pel)
        rot(h, 'hip' + side)
        b.part('rbox', (0.21, 0.21, thigh + 0.08), (0, 0, -thigh / 2), SUIT, h)
        k = b.piv('knee' + side, (0, 0, -thigh), h)
        b.part('rbox', (0.19, 0.19, shin + 0.04), (0, 0, -shin / 2), SUIT, k)
        ft = b.piv('foot' + side, (0, 0, -shin), k)
        b.part('rbox', (0.42, 0.26, 0.16), (0.07, 0, -0.08), WHITE, ft, r2=0.42)              # baskets de start-up
        b.part('rbox', (0.44, 0.28, 0.05), (0.07, 0, -0.14), '#d6dae6', ft, r2=0.4)          # semelle
        b.part('rbox', (0.12, 0.16, 0.04), (0.17, 0, -0.005), '#3a4a7a', ft, r2=0.45)         # lacets
    tor = b.piv('torso', (0, 0, 0.02), pel)
    th = 0.5
    b.part('rbox', (0.34, 0.46, th), (0, 0, th / 2), SUIT, tor)                              # veste de costume
    # doudoune sans manches (matelassée : boudins), ouverte sur chemise blanche + cravate rouge
    b.part('rbox', (0.05, 0.12, 0.36), (0.15, 0, 0.3), SHIRT, tor, r2=0.3)
    b.part('rbox', (0.04, 0.065, 0.28), (0.175, 0, 0.28), RED, tor, r2=0.35)                 # cravate
    b.part('rbox', (0.05, 0.09, 0.06), (0.18, 0, 0.43), RED, tor, r2=0.4)                    # noeud
    for z in (0.11, 0.25, 0.39):
        b.part('rbox', (0.28, 0.5, 0.15), (-0.06, 0, z), VEST, tor, r2=0.45)
        for sg in (-1, 1):
            b.part('rbox', (0.36, 0.2, 0.15), (0.01, sg * 0.145, z), VEST, tor, r2=0.45)
    b.part('rbox', (0.03, 0.1, 0.07), (0.19, 0.15, 0.4), WHITE, tor, r2=0.35)             # logo « disruptif »
    b.part('rbox', (0.3, 0.34, 0.07), (0, 0, th - 0.01), SHIRT, tor, r2=0.45)                # col de chemise
    for side, sg in (('N', -1), ('F', 1)):
        sh = b.piv('sh' + side, (0, sg * 0.31, th - 0.1), tor)
        rot(sh, 'sh' + side)
        b.part('rbox', (0.17, 0.17, 0.26), (0, 0, -0.1), SUIT, sh)
        el = b.piv('el' + side, (0, 0, -0.22), sh)
        rot(el, 'el' + side)
        b.part('rbox', (0.16, 0.16, 0.2), (0, 0, -0.09), SUIT, el)
        b.part('rbox', (0.17, 0.17, 0.05), (0, 0, -0.19), SHIRT, el)                         # poignet de chemise
        hn = b.piv('hand' + side, (0, 0, -0.22), el)
        b.part('sph', (0.2, 0.18, 0.21), (0.02, 0, -0.06), SKIN, hn)                         # main en moufle
        b.part('sph', (0.08, 0.08, 0.1), (0.08, -sg * 0.075, -0.02), SKIN, hn)               # pouce
        if side == 'F':
            pancarte(b, hn, (0.05, 0, -0.2))
        else:  # tablette « offre de prêt », écran vers l'extérieur
            b.part('rbox', (0.22, 0.04, 0.28), (0.08, -0.1, -0.08), DARK, hn, r2=0.25)
            b.part('rbox', (0.17, 0.02, 0.22), (0.08, -0.115, -0.08), '#38f2ff', hn, r2=0.25)
            b.part('box', (0.1, 0.022, 0.03), (0.08, -0.117, -0.02), WHITE, hn)
            b.part('box', (0.06, 0.022, 0.03), (0.06, -0.117, -0.1), '#2ab04a', hn)
    hd = b.piv('head', (0.02, 0, th + 0.04), tor)
    head(b, hd)
    # pile de pancartes dans le dos (il en a toujours une de rechange)
    for k in range(3):
        pancarte(b, tor, (-0.24, -0.1 + k * 0.1, 0.08), k=0.6, rot=(0, -14, 0))
    return root


def mouette(b, loc):
    m = b.piv('mouette', loc)
    b.part('sph', (0.32, 0.18, 0.17), (0, 0, 0.15), WHITE, m)
    b.part('sph', (0.14, 0.13, 0.13), (0.15, 0, 0.27), WHITE, m)
    b.part('cone', (0.05, 0.05, 0.09), (0.25, 0, 0.26), '#f0b020', m, rot=(0, 90, 0))
    for sg in (-1, 1):
        b.part('rbox', (0.22, 0.05, 0.08), (-0.05, sg * 0.1, 0.19), '#9aa3c0', m, rot=(sg * 12, 0, 0), r2=0.45)  # ailes
        toon_eye(b, m, (0.19, sg * 0.055, 0.3), w=0.035, h=0.045, yaw=sg * 40)
        b.part('cyl', (0.025, 0.025, 0.08), (0.0, sg * 0.04, 0.04), '#f0a030', m)             # pattes
    b.part('rbox', (0.1, 0.12, 0.05), (-0.17, 0, 0.17), '#9aa3c0', m, rot=(0, -15, 0))       # queue
    pancarte(b, m, (-0.03, 0, 0.22), k=0.5)                                                  # VENDU planté sur la mouette
    return m


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_agent_immo", 440, 440)
build_agent(B(sc))
for label, yaw in (('trois_quarts', 35), ('face', 90), ('profil', 0)):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 440, 0.95, yaw=yaw, ppu=200)
    p = os.path.join(SHEET_DIR, f"agent_immo_{label}.png"); render_to(sc, p); renders.append(p)
sc2 = scene("S3K_agent_immo_gag", 640, 440)
bb = B(sc2)
build_agent(bb, dict(shF=-40, elF=-20, hipN=12, hipF=-10))
mouette(bb, (0.95, 0.35, 0))
before = set(sc2.objects)
win = bpy.context.window; prev = win.scene; win.scene = sc2
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
imported = [o for o in sc2.objects if o not in before]
for o in imported:
    if o.parent is None:
        o.rotation_mode = 'XYZ'
        o.location, o.rotation_euler = (-0.75, -1.6, 0), (0, 0, math.radians(125))   # l'Ultra s'en va, de dos
# même sur le dos de l'Ultra : rotation de Pancarte.js (repère three.js -> Blender) ; recul x = -0.38 pour l'Ultra toon,
# plus épais (Pancarte.js : -0.25, la pancarte y rentre dans la capuche)
tor_u = next(o for o in imported if o.name.startswith('torso'))
C = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))
pc = pancarte(bb, tor_u, (-0.38, 0, 0.1))
pc.rotation_euler = (C @ Euler((0.3, math.pi / 2, 0.2), 'XYZ').to_matrix() @ C.inverted()).to_euler()
sprite_camera(sc2, 640, 1.1, yaw=50, ppu=135)
p = os.path.join(SHEET_DIR, "agent_immo_gag.png"); render_to(sc2, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    out = []
    for name, fn in (("agent_immo", build_agent), ("pancarte_vendu", lambda b: pancarte(b, None, (0, 0, 0)))):
        s = scene("S3K_exp_" + name, 64, 64)
        fn(B(s))
        export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
        out.append(name)
    result["glb"] = out
