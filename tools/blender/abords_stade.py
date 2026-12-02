# Abords de la Meinau, 2026 (niveau 2) : le stade vu de l'extérieur. Tribune sud en « fuselages » blancs (brief validé
# le 23/11 : la vraie tribune sud 2026, façade en fuselages d'A340), tribunes ouest / est / nord en bardage beige sur
# soubassement béton avec les grands pylônes inclinés (photos de Maxime, voir decor_meinau.py), toit en anneau, gradins
# bleus et pelouse vus du ciel (plans d'ouverture). Entrées du niveau 3 : A (portique BlingCo du parvis), B (porte bleue
# côté Rhin tortu, lecteur de badge), C (issue de secours ouest, porte verte entre deux murets). File des portiques sur le
# parvis. 2026 = réaliste : aucun logo ni sponsor réel, le cyberpunk est réservé à BlingCo (portique, écrans, sangles).
# Style toon (docs/designs/style-toon.md). Repère : origine = centre du stade, jeu (-0.8, -32.2) ;
# Blender x = jeu x + 0.8, Blender y = -(jeu z + 32.2) (voir g2b).
#   planche : blender -b --factory-startup --python tools/blender/abords_stade.py  -> tools/blender/out/abords_stade.png
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- abords_stade stade:ma_stade
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
s3k_lib.PATTERNS['ma_bardage'] = [[('#d6caa6' if x % 4 else '#bcae8a') for x in range(16)] for y in range(16)]
s3k_lib.PATTERNS['ma_pelouse'] = [[('#52bd4c' if (x // 4) % 2 else '#42aa40') for x in range(16)] for y in range(16)]
CONC, CONC_D, BEIGE, BLUE, BLUE_L = '#bab2a4', '#9e968a', '#cfaa86', '#1f58e0', '#3f86ff'
WHITE, GLASS, DARK, WIN = '#f3f5f9', '#86b6dc', '#1d2030', '#35507a'
ROOF, ROOF_D, NAVY, GOLD, CYAN, EXIT, STEEL = '#e4e0d8', '#5a5e72', '#262a42', '#ffc02e', '#38f2ff', '#2f9a55', '#9aa0b0'
X, Y = 23.0, 18.6     # demi-largeur (jeu x) et demi-profondeur (jeu z) du stade
FY = -20.2            # axe de la façade sud (jeu z -12)


class B(B):
    """Décor : arêtes arrondies mais discrètes par défaut (murs, gradins, pylônes restent architecturaux)."""
    def part(self, kind, size, loc, col, parent=None, rot=(0, 0, 0), seg=8, r2=0.0, smooth=False):
        return super().part(kind, size, loc, col, parent, rot, seg, r2 or (0.12 if kind == 'rbox' else 0.0), smooth)


def g2b(gx, gz):
    """Position en jeu -> Blender (repère du stade)."""
    return (gx + 0.8, -(gz + 32.2))


def walls(b, r):
    b.part('rbox', (2 * X, 2 * Y, 3.2), (0, 0, 1.6), CONC, r)                                  # soubassement béton
    b.part('rbox', (2 * X + 0.1, 2 * Y + 0.1, 0.35), (0, 0, 3.25), BLUE, r)                      # liseré bleu
    for sx, sy, lx, ly in ((0, Y - 1.25, 2 * X - 0.3, 2.2), (0, -(Y - 1.25), 2 * X - 0.3, 2.2),
                           (X - 1.25, 0, 2.2, 2 * Y - 4.6), (-(X - 1.25), 0, 2.2, 2 * Y - 4.6)):
        b.part('rbox', (lx, ly, 9.8), (sx, sy, 8.1), 'tex:ma_bardage', r)                        # tribunes bardées
        b.part('rbox', (lx + 0.5, ly + 0.5, 0.9), (sx, sy, 13.4), ROOF_D, r)                     # bandeau haut
    for sx, sy, lx, ly in ((0, Y - 3.2, 2 * X + 1.2, 7.4), (0, -(Y - 3.2), 2 * X + 1.2, 7.4),
                           (X - 3.2, 0, 7.4, 2 * Y - 13.6), (-(X - 3.2), 0, 7.4, 2 * Y - 13.6)):
        b.part('rbox', (lx, ly, 0.45), (sx, sy, 14.1), ROOF, r)                                  # toit en anneau


def stands(b, r):
    """Gradins bleus et pelouse : vus d'en haut (plans d'ouverture), cachés au sol par les murs."""
    for k in range(8):                                        # 8 rangées, du toit (12,4 m) au bord de la pelouse (4,3 m)
        i, top = 2.2 + k * 1.15, 12.4 - k * 1.15
        col = WHITE if k == 3 else (BLUE, BLUE_L)[k % 2]
        b.part('rbox', (2 * (X - i), 1.15, top), (0, Y - i - 0.575, top / 2), col, r)
        b.part('rbox', (2 * (X - i), 1.15, top), (0, -(Y - i - 0.575), top / 2), col, r)
        b.part('rbox', (1.15, 2 * (Y - i) - 2.3, top), (X - i - 0.575, 0, top / 2), col, r)
        b.part('rbox', (1.15, 2 * (Y - i) - 2.3, top), (-(X - i - 0.575), 0, top / 2), col, r)
    b.part('box', (2 * (X - 11.4), 2 * (Y - 11.4), 0.3), (0, 0, 3.4), 'tex:ma_pelouse', r)   # pelouse, sur le soubassement
    b.part('box', (0.14, 2 * (Y - 11.4), 0.32), (0, 0, 3.4), WHITE, r)
    b.part('cyl', (4.2, 4.2, 0.31), (0, 0, 3.4), WHITE, r, seg=20)
    b.part('cyl', (3.9, 3.9, 0.33), (0, 0, 3.4), 'tex:ma_pelouse', r, seg=20)
    for sx in (-1, 1):                                                                          # mâts d'éclairage
        for sy in (-1, 1):
            b.part('cyl', (0.5, 0.5, 6), (sx * (X - 1.5), sy * (Y - 1.5), 17.4), STEEL, r, seg=8)
            b.part('rbox', (2.4, 0.6, 1.4), (sx * (X - 1.5), sy * (Y - 1.5), 20.8), '#f4f0c8', r, rot=(0, 0, 45 * sx * sy))


def pylons(b, r):
    """Grands pylônes beiges inclinés vers l'extérieur, avec leur tirant (côtés ouest, est, nord)."""
    for side in (-1, 1):
        ys = (-16.5, -10.5, 4.5, 10.5, 16.5) if side < 0 else (-16.5, -10.5, -4.5, 8.5, 14.5)
        for y in ys:
            p = b.piv('pylone', (side * (X + 0.05), y, 0), r)
            p.rotation_euler = (0, math.radians(side * 8), 0)
            b.part('rbox', (0.7, 0.8, 16.5), (0, 0, 8.25), BEIGE, p)
            b.part('rbox', (1.0, 1.1, 0.6), (0, 0, 0.3), CONC_D, p)
            b.part('rbox', (3.4, 0.16, 0.16), (-side * 1.6, 0, 15.6), '#5a4a3a', p, rot=(0, side * 22, 0))
    for x in (-18, -9, 0, 9, 18):
        p = b.piv('pylone', (x, Y + 0.05, 0), r)
        p.rotation_euler = (math.radians(-8), 0, 0)
        b.part('rbox', (0.8, 0.7, 16.5), (0, 0, 8.25), BEIGE, p)
        b.part('rbox', (1.1, 1.0, 0.6), (0, 0, 0.3), CONC_D, p)


def doors(b, r):
    # C : issue de secours ouest (porte verte, panneau lumineux), entre les deux murets de l'alcôve
    b.part('rbox', (0.25, 2.6, 2.6), (-X - 0.02, -3.4, 1.3), EXIT, r)
    b.part('rbox', (0.2, 1.0, 0.45), (-X - 0.1, -3.4, 3.0), '#3fdc78', r)
    b.part('rbox', (0.22, 0.5, 0.12), (-X - 0.13, -3.4, 3.0), WHITE, r)
    for y in (-6.6, -0.2):
        b.part('rbox', (3.0, 0.4, 2.2), (-X - 1.5, y, 1.1), CONC, r)
    # B : porte bleue côté Rhin tortu, lecteur de badge BlingCo
    b.part('rbox', (0.25, 2.4, 2.8), (X + 0.02, 2.2, 1.4), BLUE, r)
    b.part('rbox', (0.25, 0.5, 0.7), (X + 0.1, 3.8, 1.4), NAVY, r)
    b.part('rbox', (0.2, 0.3, 0.12), (X + 0.2, 3.8, 1.55), GOLD, r)
    # entrées bleues fermées (les autres jours de match)
    for x, y in ((-X - 0.02, 12.0), (-X - 0.02, -14.0), (X + 0.02, -12.0), (X + 0.02, 12.5), (-12, Y + 0.02), (12, Y + 0.02)):
        b.part('rbox', (0.25, 2.2, 2.6) if abs(x) > X else (2.2, 0.25, 2.6), (x, y, 1.3), BLUE, r)


def facade_sud(b, r):
    """Tribune sud 2026 : rez-de-chaussée vitré, quatre « fuselages » blancs couchés et leurs rangées de hublots."""
    f = b.piv('facade_sud', (0, FY, 0), r)
    b.part('rbox', (2 * X, 2.4, 3.6), (0, 0.2, 1.8), GLASS, f)
    for x in range(-22, 23, 4):
        if abs(x + 2.05) > 2.6:
            b.part('rbox', (0.5, 2.8, 3.7), (x, 0, 1.85), WHITE, f)
    b.part('rbox', (4.4, 0.3, 3.3), (-2.05, -1.1, 1.65), DARK, f)                                # entrée A (tunnel)
    b.part('rbox', (5.6, 0.4, 0.45), (-2.05, -1.3, 3.6), GOLD, f)                                # bandeau BlingCo
    for z in (5.3, 8.5, 11.7, 14.9):
        b.part('cyl', (3.1, 3.1, 2 * X + 0.2), (0, 0, z), WHITE, f, rot=(0, 90, 0), seg=16)
        for k in range(30):
            x = -X + 1.0 + k * (2 * X - 2.0) / 29
            b.part('cyl', (0.36, 0.5, 0.1), (x, -1.57, z + 0.25), WIN, f, rot=(90, 0, 0), seg=6)
    for sx in (-1, 1):
        b.part('rbox', (1.2, 3.6, 17.2), (sx * X, 0, 8.6), WHITE, f)
    b.part('rbox', (2 * X + 1.2, 3.8, 0.6), (0, 0, 16.9), WHITE, f)


def portique(b, r):
    """Portique A de BlingCo (le laser est dessiné par le jeu) et les barrières de la file sur le parvis."""
    for gx in (-5.6, -0.2):
        x, y = g2b(gx, -9.4)
        b.part('rbox', (1.0, 2.2, 2.6), (x, y, 1.3), NAVY, r)
        b.part('rbox', (1.1, 2.3, 0.25), (x, y, 2.7), GOLD, r)
        b.part('rbox', (0.6, 0.1, 0.8), (x, y - 1.12, 1.6), CYAN, r)                              # écran « score de crédit »
    x, y = g2b(-2.9, -9.4)
    b.part('rbox', (6.4, 0.6, 0.5), (x, y, 3.05), NAVY, r)
    b.part('rbox', (6.42, 0.62, 0.14), (x, y, 3.05), GOLD, r)
    for gx in (-8, -5, -2):                                                                     # file : jeu z -4.5 à 2.5
        x, y = g2b(gx, -1)
        for k in range(5):
            b.part('cyl', (0.1, 0.1, 1.05), (x, y - 3.5 + k * 1.75, 0.52), STEEL, r, seg=6)
        b.part('rbox', (0.08, 7.0, 0.08), (x, y, 1.05), STEEL, r, r2=0.3)
        b.part('rbox', (0.04, 7.0, 0.14), (x, y, 0.82), GOLD, r, r2=0.3)


def stade(b):
    r = b.piv('ma_stade')
    walls(b, r); stands(b, r); pylons(b, r); doors(b, r); facade_sud(b, r); portique(b, r)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_abords_stade", 1500, 900)
win = bpy.context.window; prev = win.scene; win.scene = sc
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))   # l'Ultra devant la file, pour l'échelle
finally:
    win.scene = prev
for o in sc.collection.all_objects:
    if o.parent is None and o.type == 'EMPTY':
        o.location = (*g2b(-11, -4), 0); o.rotation_euler = (0, 0, math.radians(60))
stade(B(sc))
sprite_camera(sc, 1500, 7.0, yaw=-38, ppu=22)
p = os.path.join(SHEET_DIR, "abords_stade.png"); render_to(sc, p); renders.append(p)
print({"renders": renders})
