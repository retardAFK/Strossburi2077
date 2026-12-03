# Abords de la Meinau, 2026 (niveau 2) : le long du Rhin tortu, d'après le plan validé le 23/11. Pièces posées à leur
# place exacte par le layout (props, rotY 0) :
#  - ma_jardins (origine jeu (2.2, 37.2)) : jardins familiaux (clôtures en bois, cabanes, potagers, tournesols) et la
#    parcelle « saisie » par BlingCo (clôture de chantier bleu nuit et or, piquets « futur parking VIP ») ;
#  - ma_chantier (origine jeu (45, -25)) : terrain vague, chantier BlingCo (palissades, pelleteuse, bungalow, tas de
#    sable, barrières), clôture de chantier au bord est ;
#  - ma_centre (origine jeu (45.6, 22)) : centre d'entraînement grillagé (terrain, mâts d'éclairage, pavillon bleu et blanc) ;
#  - ma_passerelle (origine au centre, tablier le long de x) : passerelle piétonne sur le Rhin tortu (deux exemplaires).
# 2026 = réaliste : aucune marque ni écusson réel ; seul BlingCo (inventé) a ses couleurs. Style toon.
# Repère : Blender x = jeu x - origine x, Blender y = -(jeu z - origine z).
#   planche : blender -b --factory-startup --python tools/blender/abords_rive.py
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- abords_rive jardins:ma_jardins ...
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
s3k_lib.PATTERNS['ma_terrain'] = [[('#52bd4c' if (y // 4) % 2 else '#44ad41') for x in range(16)] for y in range(16)]
WOOD, WOOD_D, SOIL, GRASS, NAVY, GOLD = '#b08a5a', '#8a6438', '#7a5236', '#6cbf4e', '#262a42', '#ffc02e'
WHITE, BLUE, GLASS_D, STEEL, YEL, TYRE, CONC = '#f3f5f9', '#1f58e0', '#35507a', '#9aa0b0', '#f2b630', '#2a2c38', '#bab2a4'
FENCE_G = '#3a7a4a'
LEAF = ('#4fae45', '#66c457', '#3f9a3e')
SHED = ('#6fa06a', '#c9874a', '#7f9fc6', '#b86a5a')


class B(B):
    def part(self, kind, size, loc, col, parent=None, rot=(0, 0, 0), seg=8, r2=0.0, smooth=False):
        return super().part(kind, size, loc, col, parent, rot, seg, r2 or (0.12 if kind == 'rbox' else 0.0), smooth)


def fence(b, p, a, c, h=1.2, step=2.0, post=WOOD_D, rail=WOOD, rails=(0.45, 1.0), pw=0.14):
    """Clôture droite de a à c (x, y) : poteaux tous les `step` m et lisses horizontales."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    L = math.hypot(dx, dy); n = max(1, round(L / step))
    for k in range(n + 1):
        t = k / n
        b.part('rbox', (pw, pw, h), (a[0] + dx * t, a[1] + dy * t, h / 2), post, p)
    ang = math.degrees(math.atan2(dy, dx))
    for z in rails:
        b.part('rbox', (L, 0.07, 0.1), ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2, z), rail, p, rot=(0, 0, ang), r2=0.3)


def cabane(b, p, x, y, col, door_dir=1):
    """Cabane de jardin 3 x 3 : planches peintes, toit à deux pans, porte et fenêtre à jardinière."""
    c = b.piv('cabane', (x, y, 0), p)
    b.part('rbox', (2.9, 2.9, 2.2), (0, 0, 1.1), col, c)
    b.part('gable', (3.4, 3.4, 1.1), (0, 0, 2.75), '#5a6470', c)
    b.part('rbox', (0.9, 0.12, 1.8), (0.5, door_dir * 1.47, 0.9), WOOD_D, c)
    b.part('box', (0.7, 0.12, 0.6), (-0.7, door_dir * 1.47, 1.4), GLASS_D, c)
    b.part('rbox', (0.8, 0.25, 0.2), (-0.7, door_dir * 1.6, 1.0), '#e05a5a', c)               # jardinière fleurie


def tree(b, p, x, y, s=1.0):
    b.part('cyl', (0.45 * s, 0.45 * s, 2.4 * s), (x, y, 1.2 * s), '#7a5236', p, seg=6)
    b.part('sph', (3.4 * s, 3.4 * s, 2.8 * s), (x, y, 3.7 * s), LEAF[0], p, seg=8)
    b.part('sph', (2.2 * s, 2.2 * s, 2.0 * s), (x + 0.8 * s, y + 0.5 * s, 4.5 * s), LEAF[1], p, seg=8)


def jardins(b):
    r = b.piv('ma_jardins')
    fence(b, r, (-11, 11.8), (11, 11.8)); fence(b, r, (-10.8, 11.8), (-10.8, -11.8))
    fence(b, r, (-11, -11.8), (11, -11.8)); fence(b, r, (10.8, 4.2), (10.8, -11.8))
    for y in (4.2, 11.8):                                                                    # portillon ouvert (est)
        b.part('rbox', (0.22, 0.22, 1.5), (10.8, y, 0.75), WOOD_D, r)
    b.part('rbox', (1.6, 0.08, 1.0), (11.5, 10.9, 0.6), WOOD, r, rot=(0, 0, 60))
    for i, (x, y) in enumerate(((-6.2, 6.2), (3.8, 6.7), (-5.2, -6.8))):
        cabane(b, r, x, y, SHED[i], -1 if i == 2 else 1)
    cabane(b, r, 7.3, -4.8, SHED[3], 1)                                                       # cabane de la parcelle saisie
    for x, y in ((-7, 0.5), (-7, -2.6), (-1.5, 2.2), (-1.5, -0.9), (-8, -9.3), (-1, -9.6), (4.2, 9.6)):
        b.part('rbox', (2.6, 1.2, 0.3), (x, y, 0.15), SOIL, r, r2=0.3)                      # potagers
        for k in (-0.8, 0, 0.8):
            b.part('sph', (0.6, 0.6, 0.5), (x + k, y, 0.45), LEAF[int(k * 10) % 3], r, seg=6)
    for x, y in ((-9.8, 10.2), (-9.8, 8.8), (-9.8, 7.4)):                                    # tournesols
        b.part('cyl', (0.08, 0.08, 1.8), (x, y, 0.9), LEAF[2], r, seg=6)
        b.part('cyl', (0.6, 0.6, 0.1), (x + 0.1, y, 1.85), '#ffcc22', r, rot=(0, 70, 0), seg=10)
    b.part('cyl', (0.8, 0.8, 1.0), (-4.2, 4.0, 0.5), '#3f6fd0', r, seg=10)                   # récupérateur d'eau
    b.part('rbox', (1.4, 1.4, 1.0), (-9.6, -10.4, 0.5), WOOD_D, r)                           # composteur
    # parcelle saisie : clôture de chantier BlingCo (bleu nuit, lisses or), grille posée par le jeu (porte 'parcelle')
    kw = dict(h=1.6, step=2.0, post=NAVY, rail=GOLD, rails=(0.5, 1.0, 1.5), pw=0.12)
    fence(b, r, (0.8, 1.2), (2.8, 1.2), **kw); fence(b, r, (4.8, 1.2), (10.65, 1.2), **kw)
    fence(b, r, (0.8, 1.2), (0.8, -11.65), **kw)
    b.part('rbox', (1.4, 0.08, 0.8), (7.5, 1.12, 1.0), GOLD, r)                               # panneau « saisi »
    b.part('rbox', (1.2, 0.09, 0.5), (7.5, 1.1, 1.0), NAVY, r)
    for x, y in ((3.2, -3.5), (5.0, -6.5), (3.4, -9.6), (9.6, -9.0)):                          # piquets « futur parking VIP »
        b.part('cyl', (0.06, 0.06, 0.9), (x, y, 0.45), '#f0ece2', r, seg=6)
        b.part('cyl', (0.07, 0.07, 0.2), (x, y, 0.85), '#ff6a1a', r, seg=6)
    return r


def pelleteuse(b, p, x, y):
    e = b.piv('pelleteuse', (x, y, 0), p)
    for s in (-1, 1):
        b.part('rbox', (4.2, 0.8, 0.8), (0, s * 1.2, 0.4), TYRE, e, r2=0.4)
    b.part('rbox', (3.0, 2.4, 1.1), (0, 0, 1.3), YEL, e)
    b.part('rbox', (1.3, 1.3, 1.4), (0.6, 0.55, 2.55), YEL, e)
    b.part('rbox', (1.34, 1.1, 0.8), (0.65, 0.55, 2.7), GLASS_D, e)
    b.part('rbox', (0.8, 2.2, 0.9), (-1.6, 0, 1.6), '#3a3e50', e)                              # contrepoids
    b.part('rbox', (3.4, 0.4, 0.4), (2.2, -0.4, 2.8), YEL, e, rot=(0, -32, 0))                 # flèche
    b.part('rbox', (2.2, 0.35, 0.35), (3.95, -0.4, 2.2), YEL, e, rot=(0, 55, 0))               # balancier
    b.part('rbox', (0.9, 1.0, 0.7), (4.5, -0.4, 0.9), '#5a5e6e', e)                             # godet


def chantier(b):
    r = b.piv('ma_chantier')
    b.part('rbox', (10, 0.3, 2.4), (-5, 15, 1.2), NAVY, r)                                     # palissade nord
    b.part('rbox', (10.04, 0.34, 0.3), (-5, 15, 2.1), GOLD, r)
    b.part('rbox', (4.2, 0.36, 1.3), (-6.5, 14.8, 1.2), '#e8eef6', r)
    b.part('rbox', (0.3, 14, 2.4), (11, -5, 1.2), NAVY, r)                                     # palissade est
    b.part('rbox', (0.34, 14.04, 0.3), (11, -5, 2.1), GOLD, r)
    pelleteuse(b, r, -9, -17)
    bg = b.piv('bungalow', (3, 11, 0), r)                                                      # bungalow BlingCo
    for x in (-2.4, 2.4):
        b.part('rbox', (0.6, 3.6, 0.5), (x, 0, 0.25), CONC, bg)
    b.part('rbox', (6, 4, 2.7), (0, 0, 1.85), '#eef0f4', bg)
    b.part('rbox', (6.1, 4.1, 0.25), (0, 0, 3.2), BLUE, bg)
    b.part('rbox', (1.0, 0.12, 2.0), (1.5, -2.02, 1.5), BLUE, bg)
    for x in (-1.6, -0.2):
        b.part('box', (1.1, 0.12, 0.8), (x, -2.02, 2.0), GLASS_D, bg)
    b.part('rbox', (1.6, 0.1, 0.5), (-0.9, -2.06, 2.75), NAVY, bg)
    b.part('rbox', (1.0, 0.12, 0.16), (-0.9, -2.1, 2.75), GOLD, bg)
    b.part('rbox', (1.2, 0.8, 0.3), (1.5, -2.6, 0.15), CONC, bg)
    b.part('rbox', (1.2, 1.2, 2.3), (9, 13, 1.15), '#3a7ac0', r)                              # toilettes de chantier
    for x, y, s, col in ((-3, -11, 1.0, '#d8b880'), (6, -14, 1.3, '#d8b880'), (8, 3, 0.9, '#9a9aa4')):
        b.part('sph', (3.2 * s, 3.0 * s, 1.4 * s), (x, y, 0.3 * s), col, r, seg=10)           # tas de sable, gravier
    for x, y in ((-6, 9), (-3, 9), (6.5, -4)):                                                  # barrières de chantier
        b.part('rbox', (2.4, 0.3, 0.25), (x, y, 0.85), '#e8e8ec', r)
        b.part('rbox', (0.8, 0.32, 0.26), (x - 0.6, y, 0.85), '#e0303a', r)
        b.part('rbox', (0.8, 0.32, 0.26), (x + 0.7, y, 0.85), '#e0303a', r)
        for d in (-1.0, 1.0):
            b.part('rbox', (0.12, 0.7, 0.9), (x + d, y, 0.45), '#e8e8ec', r)
    hk = dict(h=2.0, step=3.5, post='#c8ccd6', rail='#b0b6c2', rails=(0.3, 1.0, 1.9), pw=0.1)
    fence(b, r, (16.5, 27.4), (16.5, -25), **hk)                                                # clôture du bord est
    b.part('box', (22, 54, 0.04), (28, 1, -0.03), GRASS, r)
    for y in range(-22, 26, 8):
        tree(b, r, 21 + (y % 3), y, 1.1)
    return r


def centre(b):
    r = b.piv('ma_centre')
    b.part('box', (32.6, 43.6, 0.05), (0, 0, 0.0), GRASS, r)
    b.part('box', (24, 34, 0.08), (0, 0, 0.02), 'tex:ma_terrain', r)                          # terrain d'entraînement
    for x, y, lx, ly in ((0, 17, 24, 0.15), (0, -17, 24, 0.15), (12, 0, 0.15, 34), (-12, 0, 0.15, 34), (0, 0, 24, 0.15)):
        b.part('box', (lx, ly, 0.09), (x, y, 0.03), WHITE, r)
    b.part('cyl', (6.2, 6.2, 0.09), (0, 0, 0.03), WHITE, r, seg=20)
    b.part('cyl', (5.9, 5.9, 0.1), (0, 0, 0.035), 'tex:ma_terrain', r, seg=20)
    for s in (-1, 1):                                                                          # buts
        b.part('rbox', (3.6, 0.12, 0.12), (0, s * 17.6, 1.6), WHITE, r)
        for x in (-1.8, 1.8):
            b.part('rbox', (0.12, 0.12, 1.6), (x, s * 17.6, 0.8), WHITE, r)
    kw = dict(h=3.0, step=3.0, post=FENCE_G, rail=FENCE_G, rails=(0.15, 1.5, 2.95), pw=0.12)
    fence(b, r, (-16.4, 22), (-16.4, -22), **kw); fence(b, r, (-16.4, 21.8), (16.4, 21.8), **kw)
    fence(b, r, (-16.4, -22), (16.4, -22), **kw); fence(b, r, (16.4, 22), (16.4, -22), **kw)
    for sx in (-1, 1):                                                                         # mâts d'éclairage
        for sy in (-1, 1):
            b.part('cyl', (0.35, 0.35, 11), (sx * 14.5, sy * 19.5, 5.5), STEEL, r, seg=8)
            b.part('rbox', (1.8, 0.5, 1.1), (sx * 14.5, sy * 19.5, 11.2), '#f4f0c8', r)
    pv = b.piv('pavillon', (10.4, -16, 0), r)                                                  # pavillon du centre
    b.part('rbox', (8, 5, 3.6), (0, 0, 1.8), WHITE, pv)
    b.part('rbox', (8.1, 5.1, 0.5), (0, 0, 2.9), BLUE, pv)
    b.part('rbox', (8.4, 5.4, 0.2), (0, 0, 3.7), '#5a5e72', pv)
    for x in (-2.5, 0, 2.5):
        b.part('box', (1.6, 0.12, 1.1), (x, 2.52, 1.6), GLASS_D, pv)
    for y in (-3.5, 3.5):                                                                      # bancs de touche
        b.part('rbox', (1.0, 3.0, 1.5), (-13.2, y, 0.75), NAVY, r)
        b.part('rbox', (0.9, 2.8, 1.3), (-12.9, y, 0.7), '#8fc0e0', r)
    b.part('box', (20, 44, 0.04), (26, 0, -0.03), GRASS, r)                                     # au-delà du bord est
    for y in range(-20, 22, 7):
        tree(b, r, 20 + (y % 4), y, 1.1)
    return r


def passerelle(b):
    r = b.piv('ma_passerelle')
    b.part('rbox', (5.8, 2.3, 0.12), (0, 0, 0.03), WOOD, r)                                    # tablier au ras du sol
    for s in (-1, 1):
        b.part('rbox', (6.0, 0.2, 0.7), (0, s * 1.2, -0.2), WHITE, r)                           # poutres
        b.part('rbox', (6.0, 0.1, 0.08), (0, s * 1.12, 1.08), WHITE, r)                          # main courante
        b.part('rbox', (6.0, 0.06, 0.06), (0, s * 1.12, 0.6), STEEL, r)
        for k in range(6):
            b.part('cyl', (0.07, 0.07, 1.05), (-2.85 + k * 1.14, s * 1.12, 0.55), WHITE, r, seg=6)
    for x in (-3.0, 3.0):
        b.part('rbox', (0.7, 2.7, 0.9), (x, 0, -0.4), CONC, r)                                  # culées
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_abords_rive", 1500, 820)
win = bpy.context.window; prev = win.scene; win.scene = sc
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
for o in sc.collection.all_objects:
    if o.parent is None and o.type == 'EMPTY':
        o.location = (13.5, 2.0, 0)
b = B(sc)
jardins(b).location = (0, 0, 0)
passerelle(b).location = (18, 8, 0)
pelleteuse(b, b.piv('engin', (19, -6, 0)), 0, 0)
sprite_camera(sc, 1500, 2.0, yaw=-32, ppu=34)
p = os.path.join(SHEET_DIR, "abords_rive.png"); render_to(sc, p); renders.append(p)
print({"renders": renders})
