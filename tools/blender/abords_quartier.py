# Abords de la Meinau, 2026 (niveau 2) : les bords du quartier, d'après le plan validé le 23/11
# (docs/designs/meinau-abords-plan.svg). Pièces posées à leur place exacte par le layout (props, rotY 0) :
#  - ma_tram (origine jeu (-55, -45)) : la rame à l'arrêt Krimmeri, le quai, l'abri ;
#  - ma_avenue (origine jeu (-56, 0)) : la double voie du tram sur gazon, l'avenue de Colmar et ses immeubles (bord ouest) ;
#  - ma_talus (origine jeu (0, -52.4)) : le talus de la voie ferrée, caténaires, buissons (bord nord) ;
#  - ma_maisons (origine jeu (0, 52.4)) : haie, rue et maisons des rues des Ciriers / Stoedel (bord sud).
# 2026 = réaliste : tram générique (aucune livrée réelle), maisons à crépi pastel et tuiles. Style toon.
# Repère : Blender x = jeu x - origine x, Blender y = -(jeu z - origine z) (le nord du jeu, z négatif, est vers +y).
#   planche : blender -b --factory-startup --python tools/blender/abords_quartier.py
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- abords_quartier tram:ma_tram avenue:ma_avenue ...
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
s3k_lib.PATTERNS['ma_traverses'] = [[('#6e5644' if x < 5 else '#a29a8c') for x in range(16)] for y in range(16)]
WHITE, GLASS, GLASS_D, TEAL, GREY, GREY_D, STEEL = '#f3f5f9', '#9cc8e8', '#35507a', '#2a9ab0', '#8a90a0', '#4a4e60', '#9aa0b0'
GRASS, GRASS_D, ASPH, PAVE, BALLAST = '#6cbf4e', '#5aa84a', '#5d6070', '#cfc8bc', '#a29a8c'
LEAF = ('#4fae45', '#66c457', '#3f9a3e')
CREPI = ('#f2e4c6', '#eac9a8', '#d9e2c8', '#f2d6d0', '#dcd6ea', '#f4ecd0')
TUILE = ('#b8503c', '#9a4a38', '#c4664a')
SHUT = ('#4f7d62', '#3f6fa0', '#8a5a3a')


class B(B):
    def part(self, kind, size, loc, col, parent=None, rot=(0, 0, 0), seg=8, r2=0.0, smooth=False):
        return super().part(kind, size, loc, col, parent, rot, seg, r2 or (0.12 if kind == 'rbox' else 0.0), smooth)


def tree(b, p, x, y, s=1.0, tall=False):
    """Arbre simple (fond de décor) : tronc et deux boules, ou peuplier si tall."""
    b.part('cyl', (0.45 * s, 0.45 * s, 2.4 * s), (x, y, 1.2 * s), '#7a5236', p, seg=6)
    if tall:
        b.part('sph', (2.0 * s, 2.0 * s, 6.5 * s), (x, y, 5.0 * s), LEAF[2], p, seg=8)
    else:
        b.part('sph', (3.4 * s, 3.4 * s, 2.8 * s), (x, y, 3.7 * s), LEAF[0], p, seg=8)
        b.part('sph', (2.2 * s, 2.2 * s, 2.0 * s), (x + 0.8 * s, y + 0.5 * s, 4.5 * s), LEAF[1], p, seg=8)


def tram(b):
    r = b.piv('ma_tram')
    for y0, ln in ((-5.5, 5.0), (0.0, 5.4), (5.5, 5.0)):                                    # 3 caisses articulées
        c = b.piv('caisse', (0, y0, 0), r)
        b.part('rbox', (2.6, ln, 2.6), (0, 0, 1.75), WHITE, c, r2=0.2)
        b.part('rbox', (2.66, ln - 0.6, 1.05), (0, 0, 2.2), GLASS_D, c, r2=0.2)
        b.part('rbox', (2.68, ln + 0.02, 0.2), (0, 0, 1.3), TEAL, c, r2=0.3)
        b.part('rbox', (2.4, ln - 0.3, 0.45), (0, 0, 0.42), GREY, c)
        for k in (-1, 1):
            b.part('rbox', (0.06, 1.2, 1.9), (1.33, k * ln / 4, 1.35), '#d8dce6', c, r2=0.2)  # portes côté quai
    for s in (-1, 1):                                                                       # nez arrondis
        b.part('sph', (2.6, 2.2, 2.6), (0, s * 8.0, 1.75), WHITE, r, seg=12)
        b.part('sph', (2.2, 1.4, 1.3), (0, s * 8.55, 2.3), GLASS_D, r, seg=12)
        for x in (-0.8, 0.8):
            b.part('rbox', (0.4, 0.1, 0.2), (x, s * 9.05, 1.0), '#fff4c8', r, r2=0.4)
    b.part('rbox', (1.2, 1.0, 0.2), (0, 0, 3.15), GREY_D, r)                                # pantographe
    b.part('rbox', (0.08, 0.08, 1.35), (0, -0.35, 3.83), GREY_D, r, rot=(31, 0, 0))
    b.part('rbox', (0.08, 0.08, 1.35), (0, -0.35, 4.98), GREY_D, r, rot=(-31, 0, 0))
    b.part('rbox', (1.6, 0.1, 0.06), (0, 0, 5.55), GREY_D, r)
    b.part('rbox', (2.2, 26, 0.32), (2.6, 0, 0.16), PAVE, r)                                 # quai
    b.part('rbox', (0.3, 26, 0.34), (1.65, 0, 0.17), '#f0ece2', r)
    b.part('rbox', (0.08, 4.6, 2.0), (3.5, -3, 1.3), GLASS, r)                              # abri
    b.part('rbox', (1.5, 5.0, 0.15), (3.0, -3, 2.65), '#2f3a52', r)
    for y in (-5.2, -0.8):
        b.part('rbox', (0.15, 0.15, 2.4), (3.5, y, 1.4), GREY_D, r)
    b.part('rbox', (0.45, 2.0, 0.1), (3.2, -3, 0.75), '#b07a48', r)
    b.part('cyl', (0.14, 0.14, 2.8), (3.2, 2.0, 1.7), GREY_D, r, seg=6)                     # totem de l'arrêt
    b.part('rbox', (0.12, 0.9, 1.1), (3.2, 2.0, 2.6), '#1f58e0', r)
    b.part('rbox', (0.5, 0.6, 1.5), (3.3, 3.6, 0.9), '#3a6a9a', r)                          # distributeur de titres
    return r


def avenue(b):
    r = b.piv('ma_avenue')
    L = 104.8
    b.part('box', (30, L, 0.04), (-21, 0, -0.03), GRASS, r)                                 # sol au-delà du bord
    b.part('box', (6.4, L, 0.06), (-0.6, 0, 0.0), GRASS_D, r)                               # voie du tram sur gazon
    for x in (1.0, -2.2):
        for d in (-0.72, 0.72):
            b.part('box', (0.1, L, 0.12), (x + d, 0, 0.06), STEEL, r)
        b.part('box', (0.04, L, 0.04), (x, 0, 5.6), '#3a3e50', r)                          # fil de contact
    for y in range(-48, 49, 12):                                                            # poteaux de caténaire
        b.part('cyl', (0.22, 0.22, 6.2), (-0.6, y, 3.1), GREY_D, r, seg=6)
        b.part('rbox', (4.4, 0.1, 0.1), (-0.6, y, 5.9), GREY_D, r)
    b.part('box', (3.4, L, 0.05), (4.3, 0, 0.0), PAVE, r)                                   # trottoir (bord du jeu)
    b.part('box', (8.2, L, 0.05), (-7.9, 0, 0.0), ASPH, r)                                  # avenue de Colmar
    for y in range(-50, 51, 6):
        b.part('box', (0.15, 2.6, 0.06), (-7.9, y, 0.01), '#f0ece2', r)
    b.part('box', (1.2, L, 0.06), (-12.6, 0, 0.0), PAVE, r)
    for i, yc in enumerate((-42, -21, 0, 21, 42)):                                          # immeubles de l'avenue
        h, n = (13.5, 4) if i % 2 == 0 else (16.5, 5)
        b.part('rbox', (10, 17, h), (-18.2, yc, h / 2), CREPI[(i * 2) % len(CREPI)], r)
        b.part('rbox', (10.4, 17.4, 0.5), (-18.2, yc, h + 0.25), '#7a6a64', r)
        for k in range(3):
            b.part('rbox', (0.12, 3.2, 2.0), (-13.16, yc - 5.4 + k * 5.4, 1.3), GLASS, r)  # vitrines
        for f in range(1, n):
            for k in range(5):
                b.part('box', (0.12, 1.4, 1.4), (-13.16, yc - 6.4 + k * 3.2, 1.3 + f * 3), GLASS_D, r)
    for y in (-31.5, -10.5, 10.5, 31.5):
        tree(b, r, -14.5, y)
    return r


def talus(b):
    r = b.piv('ma_talus')
    L = 126
    b.part('box', (L, 26, 0.04), (0, 13, -0.03), GRASS, r)
    b.part('prism', (L, 16, 3.6), (0, 9, 1.8), GRASS_D, r)                                  # talus
    b.part('rbox', (L, 5.4, 1.5), (0, 9, 3.0), BALLAST, r)                                  # ballast
    b.part('box', (L, 4.6, 0.06), (0, 9, 3.78), 'tex:ma_traverses', r)
    for y in (7.8, 10.2):
        for d in (-0.72, 0.72):
            b.part('box', (L, 0.1, 0.12), (0, y + d, 3.85), STEEL, r)
        b.part('box', (L, 0.04, 0.04), (0, y, 9.0), '#3a3e50', r)
    for x in range(-60, 61, 12):                                                            # mâts de caténaire
        b.part('cyl', (0.25, 0.25, 6.5), (x, 11.8, 6.6), GREY_D, r, seg=6)
        b.part('rbox', (0.1, 5.0, 0.1), (x, 9.4, 9.3), GREY_D, r)
    for k in range(25):                                                                     # buissons au pied
        x = -60 + k * 5 + (k * 7 % 3) - 1
        b.part('sph', (2.6, 1.9, 1.7 + (k % 3) * 0.3), (x, 1.9, 0.7), LEAF[k % 3], r, seg=8)
    for k in range(14):                                                                     # peupliers au loin
        tree(b, r, -58 + k * 9, 19 + (k % 2) * 2, s=1.2, tall=True)
    return r


def maison(b, p, x, i):
    """Maison des rues voisines : deux niveaux, crépi pastel, volets, toit de tuiles, cheminée ; façade vers +y."""
    h = 6.0 if i % 3 else 8.6
    y0 = -11.5
    b.part('rbox', (9, 7, h), (x, y0, h / 2), CREPI[i % len(CREPI)], p)
    b.part('prism', (9.8, 8.0, 3.4), (x, y0, h + 1.7), TUILE[i % len(TUILE)], p)
    b.part('rbox', (0.7, 0.7, 1.8), (x + 2.6, y0 - 1.0, h + 2.4), '#9a6a5a', p)
    for f in range(int(h // 2.8)):
        for k, dx in enumerate((-2.8, 0, 2.8)):
            z = 1.5 + f * 2.8
            if f == 0 and k == 1:
                b.part('rbox', (1.1, 0.16, 2.1), (x, y0 + 3.52, 1.05), '#7a4a32', p)       # porte d'entrée
                continue
            b.part('box', (1.0, 0.12, 1.2), (x + dx, y0 + 3.52, z), GLASS_D, p)
            for s in (-1, 1):
                b.part('rbox', (0.45, 0.1, 1.2), (x + dx + s * 0.75, y0 + 3.54, z), SHUT[i % len(SHUT)], p)
    b.part('rbox', (8.0, 0.1, 0.8), (x, -6.6, 0.4), '#f4f0e6', p)                          # clôture du jardin


def maisons(b):
    r = b.piv('ma_maisons')
    b.part('box', (126, 24, 0.04), (0, -12, -0.03), GRASS, r)
    b.part('rbox', (126, 0.9, 1.2), (0, -0.45, 0.6), LEAF[2], r)                            # haie du bord
    b.part('box', (126, 1.4, 0.05), (0, -1.6, 0.0), PAVE, r)
    b.part('box', (126, 4.4, 0.05), (0, -4.3, 0.0), ASPH, r)                                # la rue
    for i in range(10):
        x = -55 + i * 12.2
        maison(b, r, x, i)
        tree(b, r, x + 6.1, -9.0, s=0.9)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_abords_quartier", 1500, 760)
win = bpy.context.window; prev = win.scene; win.scene = sc
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
for o in sc.collection.all_objects:
    if o.parent is None and o.type == 'EMPTY':
        o.location = (-10.4, -8.5, 0.32)
b = B(sc)
tram(b).location = (-13, 0, 0)
m = b.piv('maisons_planche', (12, -2, 0))      # façades tournées vers la caméra
m.rotation_euler = (0, 0, math.pi)
for i in range(3):
    maison(b, m, -12.2 + i * 12.2, i)
sprite_camera(sc, 1500, 4.0, yaw=-30, ppu=30)
p = os.path.join(SHEET_DIR, "abords_quartier.png"); render_to(sc, p); renders.append(p)
print({"renders": renders})
