# BlingCo Lake Mall, la nuit, 2026 (niveau 6, levels/baggersee) : la galerie et le hall, le marché noir. Calé sur le
# layout (repère du jeu, Blender x = jeu x, y = -jeu z) : chaque pièce est modélisée à sa place, posée en (0, 0) par
# layout-decor.js. Galerie : devantures (rideaux baissés ; vitrines éclairées de l'épicerie premium et de BlingCo Sport),
# distributeurs d'« eau du lac », bancs, palmiers en plastique, la maquette du projet (le lac pompé sous sa verrière, le
# centre, la forêt en plastique). Pièces à part : le lac rempli de la maquette et la trappe du socle (montrés par le
# script au sabotage). Marché noir : étals de ce que BlingCo a confisqué au lac (barbecues, transats, ballons, bouées),
# guirlande d'ampoules, bâches, cartons. Noms des boutiques : panneaux du layout (ads, texts.fr.js), jamais dans le modèle.
# Collisions : layout-decor.js (blockers). Style toon. Aucune marque réelle.
#   planche : blender -b --factory-startup --python tools/blender/mall_galerie.py
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- mall_galerie galerie:bm_galerie ...
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path[:0] = [os.path.join(ROOT3, "tools"), os.path.join(ROOT3, "tools", "blender")]
import s3k_lib, mall_lib
importlib.reload(s3k_lib)
importlib.reload(mall_lib)
from mall_lib import *


def boutique(b, r, s, z0, z1, col, vitrine=None):
    """Devanture contre le mur ouest (s = 1 : façade vers +x) ou est (s = -1) de la galerie, de z0 à z1 (z0 > z1), 0,65 m de
    profondeur. Rideau métallique baissé, ou vitrine éclairée garnie par la fonction `vitrine`."""
    X = lambda d: -10 * s + s * d
    for z in (z0 - 0.22, z1 + 0.22):                                                    # pilastres
        bx(b, r, X(0), X(0.62), z + 0.22, z - 0.22, 0, 2.9, STONE, 'rbox')
    bx(b, r, X(0), X(0.64), z0, z1, 2.9, 3.5, col, 'rbox')                              # bandeau
    bx(b, r, X(0.63), X(0.66), z0 - 0.3, z1 + 0.3, 3.08, 3.14, GOLD)
    if not vitrine:
        bx(b, r, X(0.1), X(0.18), z0 - 0.44, z1 + 0.44, 0, 2.85, SHUTTER)
        for k in range(9):
            bx(b, r, X(0.18), X(0.21), z0 - 0.44, z1 + 0.44, 0.25 + k * 0.3, 0.29 + k * 0.3, SHUTTER_D)
        zc = (z0 + z1) / 2
        bx(b, r, X(0.18), X(0.26), zc + 0.12, zc - 0.12, 0.1, 0.32, GOLD, 'rbox')           # cadenas
        return
    bx(b, r, X(0.02), X(0.06), z0 - 0.44, z1 + 0.44, 0.3, 2.85, LIT)                     # fond éclairé
    bx(b, r, X(0.06), X(0.58), z0 - 0.44, z1 + 0.44, 0, 0.35, NAVY)                      # estrade
    bx(b, r, X(0.56), X(0.62), z0 - 0.44, z1 + 0.44, 2.72, 2.9, NAVY)                    # imposte
    n = int((z0 - z1) // 1.6)
    for k in range(n + 1):                                                               # montants dorés
        z = z0 - 0.44 - k * (z0 - z1 - 0.88) / n
        bx(b, r, X(0.56), X(0.62), z + 0.03, z - 0.03, 0.35, 2.72, GOLD)
    vitrine(b, r, X, s, z0 - 0.6, z1 + 0.6)


def etiquette(b, r, X, z, y=1.7):
    """Étiquette de prix suspendue dans une vitrine : carton blanc, gros « x10 » doré (un aplat, sans texte)."""
    bx(b, r, X(0.46), X(0.5), z + 0.32, z - 0.32, y - 0.22, y + 0.22, WHITE)
    bx(b, r, X(0.5), X(0.51), z + 0.22, z - 0.22, y - 0.1, y + 0.1, GOLD)


def eau(b, r, X, s, z0, z1):
    """Épicerie premium : gradins de bouteilles d'« eau du lac », bouchons dorés."""
    for t, (d, y) in enumerate(((0.44, 0.35), (0.3, 0.7), (0.16, 1.05))):
        if t:
            bx(b, r, X(d - 0.08), X(d + 0.08), z0, z1, y - 0.35, y, STONE)
        z = z0 - 0.12
        while z > z1 + 0.1:
            b.part('cyl', (0.13, 0.13, 0.3), g(X(d), z, y + 0.15), WATER, r, seg=6)
            b.part('cyl', (0.06, 0.06, 0.05), g(X(d), z, y + 0.32), GOLD, r, seg=6)
            z -= 0.36
    etiquette(b, r, X, (z0 + z1) / 2)


def sport(b, r, X, s, z0, z1):
    """BlingCo Sport : planches de paddle appuyées au fond, bouées, étiquettes « à la minute »."""
    cols, z, k = (ORANGE, CYAN, PINK, YELLOW), z0 - 0.3, 0
    while z > z1 + 0.3:
        if k % 3 == 2:
            b.part('cyl', (0.7, 0.7, 0.14), g(X(0.34), z, 1.0), RED, r, rot=(0, 90, 0), seg=12)
            b.part('cyl', (0.3, 0.3, 0.16), g(X(0.34), z, 1.0), LIT, r, rot=(0, 90, 0), seg=10)
            for a in (0, 90):
                bx(b, r, X(0.33), X(0.43), z + 0.36, z - 0.36, 0.96, 1.04, WHITE, rot=(a, 0, 0))
        else:
            b.part('rbox', (0.1, 0.62, 2.3), g(X(0.22), z, 1.5), cols[k % 4], r, rot=(0, -6 * s, 0))
            b.part('box', (0.11, 0.1, 2.0), g(X(0.23), z, 1.5), WHITE, r, rot=(0, -6 * s, 0))
        z -= 0.85
        k += 1
    for z in (z0 - 1.5, z1 + 1.5):
        etiquette(b, r, X, z, 2.2)


def distributeur(b, r, xc):
    """Deux distributeurs d'« eau du lac » contre la cloison nord de la galerie (façade vers le sud, z -31.8)."""
    for dx, col in ((-0.7, VIO), (0.7, NAVY)):
        x = xc + dx
        bx(b, r, x - 0.62, x + 0.62, -31, -31.78, 0, 2.0, col, 'rbox')
        bx(b, r, x - 0.52, x + 0.22, -31.7, -31.8, 0.45, 1.85, LIT_C)
        for k in range(4):
            for j in range(3):
                bx(b, r, x - 0.45 + j * 0.24, x - 0.33 + j * 0.24, -31.8, -31.82, 0.6 + k * 0.32, 0.82 + k * 0.32, WATER)
        bx(b, r, x + 0.3, x + 0.5, -31.78, -31.84, 1.1, 1.5, GOLD, 'rbox')
        bx(b, r, x - 0.5, x + 0.5, -31.78, -31.84, 0.12, 0.34, DARK)


def banc(b, r, x, z):
    """Banc du hall (2,4 x 0,8 m) : pieds d'acier, lattes de bois."""
    for dx in (-1.0, 1.0):
        bx(b, r, x + dx - 0.08, x + dx + 0.08, z + 0.34, z - 0.34, 0, 0.42, STEEL)
    for k in range(3):
        bx(b, r, x - 1.2, x + 1.2, z + 0.4 - k * 0.27, z + 0.17 - k * 0.27, 0.42, 0.5, WOOD, 'rbox')


def palmier(b, r, x, z):
    """Palmier en plastique dans un bac crème à filet doré, avec son étiquette de prix (rayon de collision 0,45 m)."""
    b.part('cyl', (0.9, 0.9, 0.7), g(x, z, 0.35), STONE, r, seg=12)
    b.part('cyl', (0.96, 0.96, 0.07), g(x, z, 0.7), GOLD, r, seg=12)
    b.part('cyl', (0.8, 0.8, 0.04), g(x, z, 0.74), '#5a4632', r, seg=12)
    for k, (w, y) in enumerate(((0.2, 1.0), (0.17, 1.5), (0.14, 1.95))):
        b.part('cyl', (w, w, 0.5), g(x, z, y), '#8a6a44', r, seg=6)
    for k in range(6):
        a = k * 60 + 15
        b.part('box', (1.1, 0.32, 0.05), (x + 0.5 * math.cos(math.radians(a)), -z + 0.5 * math.sin(math.radians(a)), 2.1),
               PLASTIC, r, rot=(0, 32, a))
    bx(b, r, x + 0.1, x + 0.12, z - 0.1, z - 0.32, 1.25, 1.45, GOLD)


def maquette(b, r):
    """Maquette du projet BlingCo (socle x -3..3, z -41..-45) : le lac pompé (boue) sous sa verrière, le centre et son
    parking, la route, la forêt en plastique, la plaque dorée. Les 3 pompes miniatures sont des cibles du layout."""
    bx(b, r, -3.1, 3.1, -40.9, -45.1, 0, 0.08, DARK)
    bx(b, r, -3, 3, -41, -45, 0.08, 0.76, NAVY, 'rbox')
    bx(b, r, -3.02, 3.02, -40.98, -45.02, 0.64, 0.7, GOLD)
    bx(b, r, -2.9, 2.9, -41.1, -44.9, 0.74, 0.82, GRASS)
    bx(b, r, -0.7, 1.9, -42.2, -44.2, 0.8, 0.84, MUD)
    bx(b, r, 0.5, 1.0, -43.0, -43.4, 0.84, 0.85, WATER)
    for k in range(4):                                                                    # arceaux de la verrière
        z = -42.3 - k * 0.6
        for i in range(8):
            a0, a1 = math.pi * i / 8, math.pi * (i + 1) / 8
            x0, y0, x1, y1 = 0.6 + 1.3 * math.cos(a0), 0.84 + 0.9 * math.sin(a0), 0.6 + 1.3 * math.cos(a1), 0.84 + 0.9 * math.sin(a1)
            b.part('box', (math.hypot(x1 - x0, y1 - y0) + 0.03, 0.04, 0.04), g((x0 + x1) / 2, z, (y0 + y1) / 2), LIT_C, r,
                   rot=(0, -math.degrees(math.atan2(y1 - y0, x1 - x0)), 0))
    bx(b, r, 0.58, 0.62, -42.3, -44.1, 1.72, 1.76, LIT_C)
    bx(b, r, -2.6, -1.2, -41.5, -42.5, 0.82, 1.2, WHITE, 'rbox')                         # le centre commercial
    bx(b, r, -2.65, -1.15, -41.45, -42.55, 1.2, 1.25, VIO)
    bx(b, r, -2.0, -1.8, -42.5, -42.56, 1.0, 1.12, GOLD)
    bx(b, r, -2.7, -1.1, -42.9, -44.6, 0.82, 0.835, ASPH)                                # son parking, ses voitures
    for k, col in enumerate((RED, WHITE, CYAN, YELLOW, WHITE, ORANGE)):
        x, z = -2.5 + (k % 3) * 0.5, -43.3 - (k // 3) * 0.8
        bx(b, r, x - 0.06, x + 0.06, z + 0.12, z - 0.12, 0.835, 0.9, col)
    bx(b, r, -1.1, -0.7, -42.95, -43.2, 0.82, 0.835, ASPH)
    for k in range(9):                                                                    # la forêt en plastique
        b.part('cone', (0.3, 0.3, 0.5), g(2.15 + (k % 3) * 0.28, -41.5 - (k // 3) * 1.1 - (k % 2) * 0.3, 1.07), PLASTIC, r, seg=6)
    bx(b, r, -0.8, 0.8, -45, -45.04, 0.24, 0.56, GOLD)
    bx(b, r, -0.7, 0.7, -45.04, -45.05, 0.3, 0.5, NAVY)


def galerie(b):
    r = b.piv('bm_galerie')
    boutique(b, r, 1, -30.6, -38.6, NAVY, eau)        # épicerie premium : l'eau du lac en bouteille
    boutique(b, r, 1, -43.6, -53.6, PINK)             # Lake Fashion
    boutique(b, r, -1, -30.6, -36.6, CYAN_D)          # souvenirs du lac
    boutique(b, r, -1, -39.6, -53.6, VIO, sport)      # BlingCo Sport
    for x in (-5.7, 5.7):
        distributeur(b, r, x)
    for x, z in ((-6.5, -48), (6.5, -36)):
        banc(b, r, x, z)
    for x, z in ((-4.5, -34.5), (4.5, -34.5), (-4.5, -50.5), (4.5, -50.5)):
        palmier(b, r, x, z)
    maquette(b, r)
    return r


def maquette_eau(b):
    """Le lac de la maquette, rempli quand ses 3 pompes sont cassées (montré par le script)."""
    r = b.piv('bm_maquette_eau')
    bx(b, r, -0.65, 1.85, -42.25, -44.15, 0.84, 0.88, WATER)
    for x, z in ((-0.2, -42.7), (1.2, -43.6), (0.4, -43.9)):
        bx(b, r, x, x + 0.3, z, z - 0.06, 0.88, 0.885, LIT_C)
    return r


def trappe(b):
    """La trappe ouverte dans le sol au pied du socle (x -3.4..-1.4, z -45..-46.4) : cadre jaune et noir, échelle, abattant."""
    r = b.piv('bm_trappe')
    bx(b, r, -3.2, -1.6, -45.15, -46.25, 0.005, 0.015, '#0a0a14')
    for i in range(8):
        for z0 in (-45, -46.25):
            bx(b, r, -3.4 + i * 0.25, -3.15 + i * 0.25, z0, z0 - 0.15, 0, 0.03, (BLACK, YELLOW)[i % 2])
    for j in range(4):
        for x0 in (-3.4, -1.6):
            bx(b, r, x0, x0 + 0.2, -45.15 - j * 0.275, -45.425 - j * 0.275, 0, 0.03, (YELLOW, BLACK)[j % 2])
    for x in (-2.7, -2.1):
        bx(b, r, x - 0.03, x + 0.03, -45.22, -45.28, 0, 0.55, STEEL)
    bx(b, r, -2.7, -2.1, -45.22, -45.28, 0.45, 0.5, STEEL)
    bx(b, r, -3.2, -1.6, -46.4, -46.46, 0, 1.1, STEEL, 'rbox')
    for k in range(3):
        bx(b, r, -3.1, -1.7, -46.38, -46.4, 0.25 + k * 0.3, 0.3 + k * 0.3, SHUTTER_D)
    return r


def etal(b, r, x, z, s, col):
    """Étal du marché noir (2 x 1,2 m, x le long du couloir) : plateau de bois, bâche tendue dessous, carton « x10 » côté
    allée (s = 1 : l'allée est à l'est de l'étal)."""
    bx(b, r, x - 0.96, x + 0.96, z + 0.56, z - 0.56, 0.08, 0.72, col)
    bx(b, r, x - 1, x + 1, z + 0.6, z - 0.6, 0.72, 0.8, WOOD, 'rbox')
    for dx in (-0.9, 0.9):
        for dz in (-0.5, 0.5):
            bx(b, r, x + dx - 0.04, x + dx + 0.04, z + dz + 0.04, z + dz - 0.04, 0, 0.1, DARK)
    xs = x + s * 1.0
    bx(b, r, xs - 0.02, xs + 0.02, z + 0.25, z - 0.25, 0.82, 1.22, WHITE)
    bx(b, r, xs - 0.025, xs + 0.025, z + 0.16, z - 0.16, 0.95, 1.1, RED)


def bbq(b, r, x, z):
    b.part('sph', (0.62, 0.62, 0.5), g(x - 0.4, z, 1.08), BLACK, r)
    bx(b, r, x - 0.5, x - 0.3, z + 0.03, z - 0.03, 1.34, 1.38, STEEL)
    b.part('sph', (0.46, 0.46, 0.38), g(x + 0.5, z - 0.1, 1.0), RED, r)
    bx(b, r, x + 0.0, x + 0.3, z + 0.3, z + 0.05, 0.8, 1.3, KRAFT, 'rbox')


def transats(b, r, x, z):
    for k, col in enumerate((BLUE, ORANGE, BLUE)):
        y = 0.8 + k * 0.08
        bx(b, r, x - 0.85, x + 0.85, z + 0.3, z - 0.3, y, y + 0.05, WOOD)
        for i in range(5):
            bx(b, r, x - 0.75 + i * 0.3, x - 0.6 + i * 0.3, z + 0.25, z - 0.25, y + 0.05, y + 0.07, (col, WHITE)[i % 2])


def volley(b, r, x, z):
    for k, col in enumerate((WHITE, YELLOW, BLUE, WHITE, YELLOW, WHITE)):
        b.part('sph', (0.24, 0.24, 0.24), g(x - 0.6 + (k % 3) * 0.26, z - 0.15 + (k // 3) * 0.28, 0.92 + (k // 3) * 0.12), col, r, seg=8)
    b.part('cyl', (0.16, 0.16, 1.0), g(x + 0.45, z, 0.88), DARK, r, rot=(90, 0, 0), seg=8)


def plage(b, r, x, z):
    bx(b, r, x - 0.8, x - 0.2, z + 0.25, z - 0.2, 0.8, 1.14, BLUE, 'rbox')
    bx(b, r, x - 0.82, x - 0.18, z + 0.27, z - 0.22, 1.14, 1.2, WHITE, 'rbox')
    b.part('cyl', (0.62, 0.62, 0.12), g(x + 0.45, z + 0.1, 0.86), RED, r, seg=12)
    b.part('cyl', (0.26, 0.26, 0.13), g(x + 0.45, z + 0.1, 0.865), WOOD, r, seg=10)
    b.part('cyl', (0.2, 0.2, 1.7), g(x, z - 0.38, 0.92), ORANGE, r, rot=(0, 90, 0), seg=8)


def noir(b):
    """Le marché noir (x 11..19, z -32..-64) : 4 étals de ce que BlingCo a confisqué au lac (sur leurs collisions du layout),
    guirlande d'ampoules au-dessus de l'allée (ronde du vigile en x 15), bâches au mur est, cartons au dos des boutiques."""
    r = b.piv('bm_noir')
    for x, z, fn, col in ((13, -36, bbq, BLUE), (17, -42, transats, GREEN), (13, -49, volley, RED), (17, -56, plage, BLUE)):
        etal(b, r, x, z, 1 if x < 15 else -1, col)
        fn(b, r, x, z)
    for k in range(13):                                                                # ampoules nues pendues au plafond
        x, z = (12.3, 17.7)[k % 2], -33 - k * 2.5
        b.part('cyl', (0.02, 0.02, 2.5), g(x, z, 4.75), DARK, r, seg=4)
        bx(b, r, x - 0.05, x + 0.05, z + 0.05, z - 0.05, 3.36, 3.5, DARK)
        b.part('sph', (0.16, 0.16, 0.2), g(x, z, 3.28), BULB, r, seg=6)
    for z, col in ((-44, BLUE), (-58.5, '#8a8458')):
        bx(b, r, 18.92, 18.98, z + 1.2, z - 1.2, 0.5, 2.6, col)
        for dz in (-1.0, 0, 1.0):
            bx(b, r, 18.9, 18.99, z + dz + 0.05, z + dz - 0.05, 2.55, 2.7, STEEL)
    cartons(b, r, 11, 11.8, -40.5, -43, 1.5, 3)
    cartons(b, r, 11, 11.8, -52, -54.5, 1.2, 4)
    return r


def scene(name, w, h):
    planche(name, (galerie, noir, maquette_eau, trappe), (((0, 42, 0), -24, 34, ''), ((0, 43, 0), -30, 9, '_maquette'),
                                                          ((15, 48, 0), -20, 22, '_noir')))


scene("mall_galerie", 1600, 1000)
