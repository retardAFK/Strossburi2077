# L'épée-écharpe (PROPOSITION, à valider par Maxime) : l'écharpe en satin bleu et blanc de l'Ultra devient une épée.
# Trois apparences à comparer (fiche docs/designs/epee-echarpe.md) :
#   A « Écharpe tendue » : la lame EST l'écharpe, raidie, en bandes bleu / blanc, liseré blanc ; nœud d'écharpe en garde,
#     poignée enroulée, les deux franges de l'écharpe pendent du pommeau.
#   B « Lame de tribune » : lame d'acier à gouttière bleue ; l'écharpe s'enroule sur la garde et la poignée et flotte en
#     longue traîne derrière le pommeau (elle dessine les coups).
#   C « Sabre-écharpe » : lame courbe, âme d'acier et satin enroulé en spirale ; garde ronde bleu et blanc, franges au pommeau.
# Repère de l'épée : poignée centrée sur l'origine, lame vers +Z, tranchant dans le plan XZ, épaisseur en Y. Taille ~1,35
# (l'Ultra toon mesure ~2,25). Pivots : epee (racine, poignée), tip (pointe), tail (traîne, pour l'animer en jeu).
#   planche : blender -b --factory-startup --python tools/blender/epee_echarpe.py   → tools/blender/out/epee_*.png
# Pas d'export tant que la variante n'est pas choisie.
import importlib, sys, os, math
import bpy, bmesh
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
BLUE, BLUE_L, WHITE, STEEL, STEEL_D, NAVY = '#1f5fd0', '#3f86ff', '#f6f8ff', '#d4dae8', '#8e96ac', '#23263a'
s3k_lib.PATTERNS['satin_bw'] = s3k_lib._pattern_stripes('#1f5fd0', '#f6f8ff', w=4, vertical=False)
L0, L1 = 0.17, 1.2   # la lame va de L0 (garde) à L1 (pointe)


def _obj(b, me, col, parent, name='p_lame'):
    o = bpy.data.objects.new(name, me)
    b.sc.collection.objects.link(o)
    o.parent = parent
    me.materials.append(M(col))
    return o


def slab(b, pts, t, col, parent, y=0.0):
    """Plaque plate : polygone du plan XZ (liste de (x, z)), épaisseur t en Y (une tranche de lame)."""
    bm = bmesh.new()
    front = [bm.verts.new((x, y + t / 2, z)) for x, z in pts]
    back = [bm.verts.new((x, y - t / 2, z)) for x, z in pts]
    bm.faces.new(front); bm.faces.new(back[::-1])
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[i], back[i], back[j], front[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('lame'); bm.to_mesh(me); bm.free()
    return _obj(b, me, col, parent)


def lame(b, p, w, bands, t=0.035, bend=0.0, tip=0.22, edge=None):
    """Lame en tranches de L0 à L1 : demi-largeur w, `bands` couleurs qui alternent, courbure `bend` (sabre),
    pointe de longueur `tip`. `edge` : couleur du liseré sur les deux tranchants."""
    off = lambda z: bend * ((z - L0) / (L1 - L0)) ** 2
    z1 = L1 - tip
    n = len(bands)
    for i in range(n):
        za, zb = L0 + (z1 - L0) * i / n, L0 + (z1 - L0) * (i + 1) / n
        slab(b, [(off(za) - w, za), (off(za) + w, za), (off(zb) + w, zb), (off(zb) - w, zb)], t, bands[i], p)
    slab(b, [(off(z1) - w, z1), (off(z1) + w, z1), (off(L1) + w * 0.15, L1)], t, bands[n - 1] if not edge else edge, p)
    if edge:
        for s in (-1, 1):
            for i in range(6):
                za, zb = L0 + (z1 - L0) * i / 6, L0 + (z1 - L0) * (i + 1) / 6
                slab(b, [(off(za) + s * w, za), (off(za) + s * (w + 0.018), za), (off(zb) + s * (w + 0.018), zb),
                         (off(zb) + s * w, zb)], t * 0.7, edge, p)
    return b.piv('tip', (off(L1), 0, L1), p)


def franges(b, p, z, n=5, col=WHITE, length=0.16):
    for i in range(n):
        b.part('cyl', (0.022, 0.022, length), ((i - (n - 1) / 2) * 0.03, 0, z - length / 2), col, p, seg=6)


def traine(b, p, z, segs=4, w=0.12):
    """Bout d'écharpe qui pend du pommeau, en tronçons bleu / blanc (le jeu l'anime : pivot tail)."""
    t = b.piv('tail', (0, 0, z), p)
    for i in range(segs):
        b.part('rbox', (w, 0.025, 0.14), (-0.03 * i, 0, -0.07 - i * 0.14), (BLUE, WHITE)[i % 2], t, rot=(0, 8 * i, 0), r2=0.3)
    franges(b, t, -0.14 * segs - 0.02, 4, WHITE, 0.1)
    return t


def build_epee(b, var, parent=None):
    p = b.piv('epee', (0, 0, 0), parent)
    b.part('cyl', (0.075, 0.075, 0.26), (0, 0, 0), 'tex:satin_bw', p, seg=10)                # poignée enroulée
    if var == 'A':
        lame(b, p, 0.075, [BLUE, WHITE] * 4, t=0.04, edge=WHITE)
        b.part('sph', (0.2, 0.13, 0.15), (0, 0, 0.15), BLUE, p)                               # nœud de l'écharpe
        b.part('sph', (0.13, 0.12, 0.11), (0, 0.01, 0.15), WHITE, p)
        for s in (-1, 1):                                                                    # pans du nœud
            b.part('rbox', (0.08, 0.025, 0.2), (s * 0.12, 0, 0.06), (BLUE, WHITE)[s > 0], p, rot=(0, s * 35, 0), r2=0.3)
        traine(b, p, -0.13, segs=2)
    elif var == 'B':
        lame(b, p, 0.065, [STEEL] * 3, t=0.03)
        for i in range(3):                                                                   # gouttière bleue
            za, zb = L0 + 0.04 + i * 0.25, L0 + 0.24 + i * 0.25
            slab(b, [(-0.018, za), (0.018, za), (0.018, zb), (-0.018, zb)], 0.036, BLUE, p)
        b.part('rbox', (0.36, 0.08, 0.06), (0, 0, 0.15), STEEL_D, p, r2=0.4)                  # garde, écharpe nouée dessus
        b.part('rbox', (0.12, 0.1, 0.09), (0, 0, 0.15), BLUE, p, r2=0.4)
        b.part('sph', (0.11, 0.11, 0.11), (0, 0, -0.16), STEEL_D, p)                          # pommeau
        traine(b, p, -0.18, segs=5, w=0.11)
    else:
        lame(b, p, 0.07, [STEEL, BLUE, STEEL, WHITE] * 2, t=0.035, bend=0.16, edge=WHITE)
        b.part('cyl', (0.26, 0.26, 0.05), (0, 0, 0.15), NAVY, p, seg=16)                       # garde ronde
        b.part('cyl', (0.2, 0.2, 0.06), (0, 0, 0.15), WHITE, p, seg=16)
        b.part('cyl', (0.14, 0.14, 0.07), (0, 0, 0.15), BLUE, p, seg=16)
        b.part('sph', (0.1, 0.1, 0.1), (0, 0, -0.15), BLUE, p)
        franges(b, p, -0.19, 5, WHITE, 0.14)
    return p


def ultra(sc):
    """L'Ultra toon, construit par tools/blender/ultra.py (définitions seulement) : renvoie ses pivots J."""
    src = open(os.path.join(ROOT3, 'tools', 'blender', 'ultra.py'), encoding='utf-8').read().split('\nGUARD = dict(')[0]
    ns = {'__name__': 'ultra_defs'}
    exec(compile(src, 'ultra.py', 'exec'), ns)
    return ns['build_ultra'](ns['B'](sc))


def en_main(b, J, var):
    """L'épée dans la main proche : lame dans le prolongement de l'avant-bras, relevée de 30° côté pouce (poing fermé)."""
    e = build_epee(b, var, J['handN'])
    e.location = (0.03, 0, -0.08)
    e.rotation_euler = (0, math.radians(150), 0)
    return e


GUARD_EPEE = dict(shN=25, elN=70, shF=30, elF=60, hipN=10, kneeN=-10, hipF=-10, kneeF=-6, torso=6)   # = GUARD du jeu


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


if __name__ == "__main__":
    renders = []
    for var in 'ABC':
        sc = scene('S3K_epee_' + var, 460, 700)                                        # l'épée seule, à plat
        e = build_epee(B(sc), var)
        e.rotation_euler = (0, math.radians(-8), 0)
        sprite_camera(sc, 700, 0.12, yaw=0, ppu=290)
        p = os.path.join(SHEET_DIR, f'epee_{var}_seule.png'); render_to(sc, p); renders.append(p)
        sc = scene('S3K_epee_main_' + var, 560, 520)                                   # en garde, dans la main de l'Ultra
        J = ultra(sc); b = B(sc); e = en_main(b, J, var); apply_pose(J, GUARD_EPEE)
        sprite_camera(sc, 520, 1.2, yaw=12, ppu=170)                                  # presque de profil : la lame se lit
        p = os.path.join(SHEET_DIR, f'epee_{var}_main.png'); render_to(sc, p); renders.append(p)
    print({'renders': renders})
