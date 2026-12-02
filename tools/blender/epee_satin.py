# L'épée de satin (fiche docs/designs/epee-satin.md, validée par Maxime le 02/12/2026, variante B « Lame de tribune ») :
# l'écharpe en satin bleu et blanc de l'Ultra devient une épée aux Ponts Couverts (niveau 1), en même temps que le bretzel.
# Lame d'acier à gouttière bleue ; l'écharpe est nouée sur la garde, enroulée sur la poignée, et flotte en longue traîne
# derrière le pommeau (elle dessine les coups). Variantes A et C écartées : voir le commit 87c784b.
# Repère : poignée centrée sur l'origine, lame vers +Z, plat de la lame dans le plan XZ, épaisseur en Y. Taille ≈ 1,35
# (l'Ultra toon ≈ 2,25). Pivots : epee (racine, poignée), tip (pointe : la traînée du coup), tail (traîne, animée en jeu).
#   blender -b --factory-startup --python tools/blender/epee_satin.py
#   → tools/blender/out/epee_seule.png, epee_main.png (planches) et assets/models/epee_satin.glb
import importlib, sys, os, math
import bpy, bmesh
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
EXPORT = True
BLUE, WHITE, STEEL, STEEL_D = '#1f5fd0', '#f6f8ff', '#d4dae8', '#8e96ac'
s3k_lib.PATTERNS['satin_bw'] = s3k_lib._pattern_stripes('#1f5fd0', '#f6f8ff', w=4, vertical=False)
L0, L1 = 0.17, 1.2   # la lame va de L0 (garde) à L1 (pointe)


def slab(b, pts, t, col, parent):
    """Plaque plate : polygone du plan XZ (liste de (x, z)), épaisseur t en Y (une tranche de lame)."""
    bm = bmesh.new()
    front = [bm.verts.new((x, t / 2, z)) for x, z in pts]
    back = [bm.verts.new((x, -t / 2, z)) for x, z in pts]
    bm.faces.new(front); bm.faces.new(back[::-1])
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[i], back[i], back[j], front[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('lame'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('p_lame', me)
    b.sc.collection.objects.link(o)
    o.parent = parent
    me.materials.append(M(col))
    return o


def lame(b, p, w=0.065, t=0.03, tip=0.22, slices=3):
    """Lame d'acier en tranches de L0 à L1, demi-largeur w, pointe de longueur tip, gouttière bleue au milieu."""
    z1 = L1 - tip
    for i in range(slices):
        za, zb = L0 + (z1 - L0) * i / slices, L0 + (z1 - L0) * (i + 1) / slices
        slab(b, [(-w, za), (w, za), (w, zb), (-w, zb)], t, STEEL, p)
    slab(b, [(-w, z1), (w, z1), (w * 0.15, L1)], t, STEEL, p)
    for i in range(3):                                                                      # gouttière bleue
        za, zb = L0 + 0.04 + i * 0.25, L0 + 0.24 + i * 0.25
        slab(b, [(-0.018, za), (0.018, za), (0.018, zb), (-0.018, zb)], t * 1.2, BLUE, p)
    return b.piv('tip', (0, 0, L1), p)


def traine(b, p, z, segs=5, w=0.11):
    """Bout d'écharpe qui pend du pommeau, en tronçons bleu / blanc, franges au bout (le jeu l'anime : pivot tail)."""
    t = b.piv('tail', (0, 0, z), p)
    for i in range(segs):
        b.part('rbox', (w, 0.025, 0.14), (-0.03 * i, 0, -0.07 - i * 0.14), (BLUE, WHITE)[i % 2], t, rot=(0, 8 * i, 0), r2=0.3)
    for i in range(4):
        b.part('cyl', (0.022, 0.022, 0.1), ((i - 1.5) * 0.03 - 0.03 * segs, 0, -0.14 * segs - 0.07), WHITE, t, seg=6)
    return t


def build_epee(b, parent=None):
    p = b.piv('epee', (0, 0, 0), parent)
    b.part('cyl', (0.075, 0.075, 0.26), (0, 0, 0), 'tex:satin_bw', p, seg=10)                # poignée : satin enroulé
    lame(b, p)
    b.part('rbox', (0.36, 0.08, 0.06), (0, 0, 0.15), STEEL_D, p, r2=0.4)                      # garde droite
    b.part('rbox', (0.12, 0.1, 0.09), (0, 0, 0.15), BLUE, p, r2=0.4)                          # l'écharpe nouée dessus
    b.part('sph', (0.11, 0.11, 0.11), (0, 0, -0.16), STEEL_D, p)                              # pommeau
    traine(b, p, -0.18)
    return p


def ultra(sc):
    """L'Ultra toon, construit par tools/blender/ultra.py (définitions seulement) : renvoie ses pivots J."""
    src = open(os.path.join(ROOT3, 'tools', 'blender', 'ultra.py'), encoding='utf-8').read().split('\nGUARD = dict(')[0]
    ns = {'__name__': 'ultra_defs'}
    exec(compile(src, 'ultra.py', 'exec'), ns)
    return ns['build_ultra'](ns['B'](sc))


# prise en main : lame dans le prolongement de l'avant-bras, relevée de 30° côté pouce (mêmes valeurs dans TUNING.epee.hand)
HAND_POS, HAND_ROT = (0.03, 0, -0.08), (0, 150, 0)


def en_main(b, J):
    e = build_epee(b, J['handN'])
    e.location = HAND_POS
    e.rotation_euler = [math.radians(a) for a in HAND_ROT]
    return e


GUARD_EPEE = dict(shN=25, elN=70, shF=30, elF=60, hipN=10, kneeN=-10, hipF=-10, kneeF=-6, torso=6)   # = GUARD du jeu


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


if __name__ == "__main__":
    renders = []
    sc = scene('S3K_epee', 460, 700)                                                   # l'épée seule, à plat
    e = build_epee(B(sc)); e.rotation_euler = (0, math.radians(-8), 0)
    sprite_camera(sc, 700, 0.12, yaw=0, ppu=290)
    p = os.path.join(SHEET_DIR, 'epee_seule.png'); render_to(sc, p); renders.append(p)
    sc = scene('S3K_epee_main', 560, 520)                                              # en garde, presque de profil
    J = ultra(sc); en_main(B(sc), J); apply_pose(J, GUARD_EPEE)
    sprite_camera(sc, 520, 1.2, yaw=12, ppu=170)
    p = os.path.join(SHEET_DIR, 'epee_main.png'); render_to(sc, p); renders.append(p)
    result = {'renders': renders}
    if EXPORT:
        s = scene('S3K_exp_epee', 64, 64)
        build_epee(B(s))
        export_glb(s, os.path.join(MODEL_DIR, 'epee_satin.glb'))
        result['glb'] = ['epee_satin']
    print(result)
