# BlingCo Lake Mall, la nuit, 2026 (niveau 6, levels/baggersee) : l'hypermarché (les rayons), la réserve et le quai de
# livraison, la ligne de caisses (salle du boss). Calé sur le layout (Blender x = jeu x, y = -jeu z), posé en (0, 0) par
# layout-decor.js. Rayons : 3 gondoles garnies (têtes de gondole « Tradition Certifiée »), vitrines réfrigérées au mur
# ouest, étagères au mur est, portiques antivol, palettes, panneaux « x10 » suspendus. Réserve : racks à palettes, transpalette,
# planque de SCN (matelas, lampe, écharpe bleu et blanc), quai (butoirs, zone hachurée), porte du toit. Caisses : le
# comptoir-caisse du Gérant, trois caisses fermées, chariots emboîtés, étagères des cartes cadeaux, coffre-fort.
# Collisions : layout-decor.js (blockers). Style toon. Aucune marque réelle ; les mots sont sur les panneaux du layout.
#   planche : blender -b --factory-startup --python tools/blender/mall_rayons.py
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- mall_rayons rayons:bm_rayons ...
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path[:0] = [os.path.join(ROOT3, "tools"), os.path.join(ROOT3, "tools", "blender")]
import s3k_lib, mall_lib
importlib.reload(s3k_lib)
importlib.reload(mall_lib)
from mall_lib import *


def gondole(b, r, x, seed):
    """Gondole (x ± 0,6, z -61..-75, 2,5 m) : 4 étagères garnies de chaque côté, bandeau violet, têtes de gondole en
    pyramide de boîtes dorées « Tradition Certifiée » avec leur panneau rouge « x10 »."""
    bx(b, r, x - 0.6, x + 0.6, -61.55, -74.45, 0, 0.15, '#4a4e60')
    bx(b, r, x - 0.04, x + 0.04, -61.6, -74.4, 0.15, 2.35, '#d8dce6')
    bx(b, r, x - 0.62, x + 0.62, -61.6, -74.4, 2.32, 2.5, VIO, 'rbox')
    bx(b, r, x - 0.63, x + 0.63, -61.7, -74.3, 2.36, 2.4, GOLD)
    for s in (-1, 1):
        for k, y in enumerate((0.15, 0.7, 1.25, 1.8)):
            bx(b, r, x + s * 0.05, x + s * 0.56, -61.6, -74.4, y, y + 0.03, '#c8ccd6')
            bx(b, r, x + s * 0.55, x + s * 0.58, -61.6, -74.4, y - 0.04, y + 0.05, WHITE)
            produits(b, r, x + s * 0.08, x + s * 0.5, -61.65, -74.35, y + 0.03, 0.45, seed * 31 + k * 7 + s)
            for t in range(4):
                z = -63 - t * 3.6
                bx(b, r, x + s * 0.58, x + s * 0.59, z + 0.1, z - 0.1, y - 0.03, y + 0.04, GOLD)
    for zf, d in ((-61, -1), (-75, 1)):
        for k, (w, y0, y1, col) in enumerate(((1.1, 0, 0.5, GOLD), (0.85, 0.5, 0.9, '#c89a3a'), (0.55, 0.9, 1.25, RED))):
            bx(b, r, x - w / 2, x + w / 2, zf, zf + d * 0.5, y0, y1, col)
        b.part('cyl', (0.05, 0.05, 0.9), g(x, zf + d * 0.25, 1.7), STEEL, r, seg=6)
        bx(b, r, x - 0.45, x + 0.45, zf + d * 0.22, zf + d * 0.28, 2.0, 2.5, RED, 'rbox')
        bx(b, r, x - 0.25, x + 0.25, zf + d * 0.19, zf + d * 0.31, 2.12, 2.38, GOLD)


def frigos(b, r, z0, z1):
    """Vitrines réfrigérées contre le mur ouest (x -10..-9.3) : portes vitrées bleutées, rayons de produits, bandeau violet."""
    n = round((z0 - z1) / 2.2)
    for i in range(n):
        za, zb = z0 - i * (z0 - z1) / n, z0 - (i + 1) * (z0 - z1) / n
        bx(b, r, -10, -9.32, za - 0.02, zb + 0.02, 0, 2.3, '#e8eaf0', 'rbox')
        bx(b, r, -9.32, -9.29, za - 0.1, zb + 0.1, 0.25, 2.0, LIT_C)
        for k in range(4):
            produits(b, r, -9.29, -9.27, za - 0.15, zb + 0.15, 0.35 + k * 0.42, 0.3, i * 13 + k)
        bx(b, r, -10, -9.28, za, zb, 2.1, 2.4, VIO)
        bx(b, r, -9.29, -9.27, (za + zb) / 2 + 0.03, (za + zb) / 2 - 0.03, 0.25, 2.0, STEEL)


def etageres(b, r, z0, z1, seed):
    """Étagères basses (1,8 m) contre le mur est (x 9.4..10), garnies."""
    bx(b, r, 9.4, 10, z0, z1, 0, 0.12, '#4a4e60')
    bx(b, r, 9.94, 10, z0, z1, 0.12, 1.8, '#d8dce6')
    for k, y in enumerate((0.12, 0.66, 1.2)):
        bx(b, r, 9.42, 9.94, z0, z1, y, y + 0.03, '#c8ccd6')
        produits(b, r, 9.46, 9.9, z0 - 0.05, z1 + 0.05, y + 0.03, 0.42, seed + k)
    bx(b, r, 9.4, 10, z0, z1, 1.76, 1.86, VIO, 'rbox')


def rayons(b):
    r = b.piv('bm_rayons')
    for k, x in enumerate((-5, 0, 5)):
        gondole(b, r, x, k + 1)
        for dx in (-1.1, 1.1):                                                         # tiges du panneau de rayon (layout)
            b.part('cyl', (0.03, 0.03, 0.3), g(x + dx, -60.62, 5.85), STEEL, r, seg=4)
        bx(b, r, x - 1.32, x + 1.32, -60.6, -60.66, 4.44, 5.76, NAVY, 'rbox')
    frigos(b, r, -62, -84)
    etageres(b, r, -63.5, -72.5, 40)
    etageres(b, r, -79, -83.5, 50)
    for x in (-1.85, 1.85):                                                            # portiques antivol
        bx(b, r, x - 0.15, x + 0.15, -55.3, -55.5, 0, 1.6, '#d8dce6', 'rbox')
        bx(b, r, x - 0.16, x + 0.16, -55.28, -55.52, 0.4, 1.3, CYAN)
        bx(b, r, x - 0.17, x + 0.17, -55.26, -55.54, 1.6, 1.7, GOLD, 'rbox')
    for x, z in ((2.5, -64), (-7.5, -70), (-2.5, -80.5), (7.5, -57.5)):
        palette(b, r, x, z, 1.2, 1.2)
    for x in (-7.8, -2.5, 2.5, 7.8):                                                   # losanges « x10 » suspendus
        for z in (-66, -72):
            b.part('cyl', (0.02, 0.02, 0.5), g(x, z, 5.75), STEEL, r, seg=4)
            b.part('box', (0.6, 0.05, 0.6), g(x, z, 5.2), RED, r, rot=(0, 45, 0))
            b.part('box', (0.3, 0.06, 0.3), g(x, z, 5.2), GOLD, r, rot=(0, 45, 0))
    return r


def rack(b, r, xf, xb, z0, z1, bays, seed):
    """Rack à palettes contre un mur (face avant en xf, fond en xb) : montants bleus, lisses orange, 3 niveaux de cartons."""
    rnd = random.Random(seed)
    L = (z0 - z1) / bays
    for i in range(bays + 1):
        for x in (xf, xb):
            bx(b, r, x - 0.05, x + 0.05, z0 - i * L + 0.05, z0 - i * L - 0.05, 0, 3.4, RACK_B)
    for y in (1.2, 2.4):
        for x in (xf, xb):
            bx(b, r, x - 0.05, x + 0.05, z0, z1, y - 0.12, y, RACK_O)
    for i in range(bays):
        for y in (0, 1.2, 2.4):
            za, zb = z0 - i * L - 0.15, z0 - (i + 1) * L + 0.15
            bx(b, r, min(xf, xb) + 0.08, max(xf, xb) - 0.08, za, zb, y, y + 0.12, WOOD)
            h = rnd.uniform(0.5, 0.95)
            col = rnd.choice((KRAFT, KRAFT, KRAFT_D, VIO, GOLD))
            bx(b, r, min(xf, xb) + 0.12, max(xf, xb) - 0.12, za - 0.05, zb + 0.05, y + 0.12, y + 0.12 + h, col, 'rbox')


def reserve(b):
    r = b.piv('bm_reserve')
    rack(b, r, -8.95, -9.95, -88, -99, 3, 1)
    rack(b, r, 8.95, 9.95, -88, -94.6, 2, 2)
    rack(b, r, 8.95, 9.95, -99.4, -107, 2, 3)
    # transpalette chargé (x 5.5..7.5, z -88..-89.2)
    for z in (-88.25, -88.95):
        bx(b, r, 5.6, 7.0, z + 0.09, z - 0.09, 0.02, 0.1, RED)
    palette(b, r, 6.25, -88.6, 1.1, 1.0)
    bx(b, r, 7.0, 7.4, -88.3, -88.9, 0, 0.35, RED, 'rbox')
    b.part('cyl', (0.05, 0.05, 1.1), (7.45, 88.6, 0.85), BLACK, r, rot=(0, -20, 0), seg=6)
    bx(b, r, 7.55, 7.75, -88.35, -88.85, 1.3, 1.42, RED, 'rbox')
    # la planque de SCN (coin sud-ouest) : matelas sur palette, sac de couchage, lampe, thermos, radio, écharpe au mur
    bx(b, r, -9.7, -8.5, -100.9, -103.1, 0, 0.14, WOOD)
    bx(b, r, -9.62, -8.58, -101, -103, 0.14, 0.36, '#d8d0e8', 'rbox')
    b.part('cyl', (0.3, 0.3, 1.0), g(-9.1, -101.3, 0.5), BLUE, r, rot=(0, 90, 0), seg=8)
    bx(b, r, -9.8, -9.3, -103.6, -104.1, 0, 0.45, KRAFT, 'rbox')
    b.part('cyl', (0.14, 0.14, 0.24), g(-9.55, -103.85, 0.57), DARK, r, seg=8)
    b.part('sph', (0.14, 0.14, 0.14), g(-9.55, -103.85, 0.74), BULB, r, seg=6)
    b.part('cyl', (0.1, 0.1, 0.3), g(-9.45, -104.6, 0.15), RED, r, seg=8)
    bx(b, r, -9.9, -9.5, -105.2, -105.6, 0, 0.25, DARK, 'rbox')
    for i in range(8):
        bx(b, r, -9.99, -9.96, -102.6 - i * 0.3, -102.9 - i * 0.3, 2.0, 2.45, ('#1f58e0', WHITE)[i % 2])
    # le quai : butoirs, montants jaune et noir, zone hachurée au sol devant la porte (x 10, z -96..-98)
    for z in (-95.75, -98.25):
        bx(b, r, 9.75, 9.98, z + 0.15, z - 0.15, 0.4, 0.9, BLACK, 'rbox')
        for k in range(6):
            bx(b, r, 9.88, 10, z + 0.12, z - 0.12, k * 0.5, k * 0.5 + 0.5, (YELLOW, BLACK)[k % 2])
    bx(b, r, 7.4, 9.9, -95.6, -95.7, 0.005, 0.012, YELLOW)
    bx(b, r, 7.4, 9.9, -98.3, -98.4, 0.005, 0.012, YELLOW)
    for k in range(4):
        bx(b, r, 7.6 + k * 0.6, 7.75 + k * 0.6, -95.75, -98.25, 0.005, 0.012, YELLOW, rot=(0, 0, 25))
    # porte du toit (z -108) : montants jaune et noir, panneau triangle
    for x in (-1.65, 1.65):
        for k in range(6):
            bx(b, r, x - 0.12, x + 0.12, -107.85, -108, k * 0.5, k * 0.5 + 0.5, (YELLOW, BLACK)[k % 2])
    b.part('prism', (0.7, 0.05, 0.6), g(0, -107.45, 3.65), YELLOW, r, rot=(90, 0, 0))
    for x, z in ((-4, -92), (4, -92), (-4, -102), (4, -102)):                          # suspensions d'atelier
        b.part('cyl', (0.02, 0.02, 0.9), g(x, z, 5.5), DARK, r, seg=4)
        b.part('cone', (0.6, 0.6, 0.3), g(x, z, 4.95), GREEN, r, r2=0.15, seg=10)
        b.part('sph', (0.22, 0.22, 0.16), g(x, z, 4.8), BULB, r, seg=6)
    return r


def caisses(b):
    """La ligne de caisses (x -36..-11, z -30..-58) : comptoir du Gérant (x -33..-15, z -50.5), trois caisses fermées au
    mur ouest, chariots emboîtés au mur nord, palettes, étagères des cartes cadeaux et coffre-fort derrière le comptoir."""
    r = b.piv('bm_caisses')
    bx(b, r, -33, -15, -50.2, -50.8, 0, 1.0, NAVY, 'rbox')
    bx(b, r, -33.1, -14.9, -50.12, -50.88, 1.0, 1.08, WHITE, 'rbox')
    bx(b, r, -33, -15, -50.17, -50.2, 0.8, 0.86, GOLD)
    for x in (-31, -27.5, -20.5, -17):
        bx(b, r, x - 0.3, x + 0.3, -50.16, -50.19, 0.2, 0.62, GOLD, 'rbox')
        bx(b, r, x - 0.17, x + 0.17, -50.15, -50.17, 0.3, 0.52, VIO)
    for x0, x1, seed in ((-30, -26.6, 7), (-21.4, -18, 8)):                            # tapis et articles
        bx(b, r, x0, x1, -50.25, -50.75, 1.08, 1.12, BLACK)
        for k in range(4):
            x = x0 + 0.4 + k * 0.85
            bx(b, r, x - 0.15, x + 0.15, -50.35, -50.65, 1.12, 1.3 + 0.08 * (k % 2), PRODUCTS[(k + seed) % 10])
    for x in (-32, -16):                                                               # caisses enregistreuses
        bx(b, r, x - 0.3, x + 0.3, -50.3, -50.75, 1.08, 1.25, DARK, 'rbox')
        bx(b, r, x - 0.25, x + 0.25, -50.4, -50.48, 1.25, 1.6, CYAN, 'rbox', rot=(-15, 0, 0))
    for x in (-33.1, -14.9):                                                           # lampes de caisse
        b.part('cyl', (0.07, 0.07, 1.4), g(x, -50.5, 1.75), STEEL, r, seg=6)
        bx(b, r, x - 0.15, x + 0.15, -50.35, -50.65, 2.45, 2.7, GOLD, 'rbox')
    for z in (-38, -42, -46):                                                          # caisses fermées
        bx(b, r, -36, -34.4, z + 0.35, z - 0.35, 0, 0.92, WHITE, 'rbox')
        bx(b, r, -35.9, -34.6, z + 0.25, z - 0.25, 0.92, 0.96, BLACK)
        b.part('cyl', (0.07, 0.07, 1.3), g(-34.6, z, 1.6), STEEL, r, seg=6)
        bx(b, r, -34.75, -34.45, z + 0.15, z - 0.15, 2.05, 2.3, RED, 'rbox')
    for x, z in ((-29, -40), (-19, -40), (-24, -44.5)):
        palette(b, r, x, z, 1.4, 1.3)
    for k in range(6):                                                                 # chariots emboîtés
        x = -30 + k * 0.6
        for y in (0.42, 1.0):
            bx(b, r, x - 0.42, x + 0.42, -30.42, -30.98, y, y + 0.03, '#b8c0cc')
        for dx in (-0.4, 0.4):
            for z in (-30.45, -30.95):
                bx(b, r, x + dx - 0.015, x + dx + 0.015, z + 0.015, z - 0.015, 0.15, 1.0, '#b8c0cc')
        bx(b, r, x + 0.42, x + 0.48, -30.45, -30.95, 1.0, 1.06, VIO)
    bx(b, r, -30.5, -26.5, -30.5, -30.9, 0, 0.12, DARK)
    bx(b, r, -33, -15, -57.95, -58, 0, 2.3, WHITE)                                     # étagères des cartes cadeaux
    for k, y in enumerate((0.6, 1.2, 1.8)):
        bx(b, r, -33, -15, -57.5, -57.95, y, y + 0.04, '#c8ccd6')
        x = -32.9
        while x < -15.3:
            w = 0.5 + (x * 7 % 1) * 0.6
            bx(b, r, x, min(x + w, -15.1), -57.65, -57.9, y + 0.04, y + 0.36, PRODUCTS[int(-x * 3) % 10])
            x += w + 0.05
    bx(b, r, -35.1, -33.9, -56.1, -57.1, 0, 1.4, '#7a8090', 'rbox')                   # coffre-fort
    bx(b, r, -35.0, -34.0, -56.08, -56.12, 0.12, 1.28, '#8a90a0')
    b.part('cyl', (0.3, 0.3, 0.06), g(-34.5, -56.05, 0.85), GOLD, r, rot=(90, 0, 0), seg=12)
    bx(b, r, -34.75, -34.65, -56.02, -56.08, 0.4, 0.7, GOLD)
    return r


def scene(name, w, h):
    planche(name, (rayons, reserve, caisses), (((0, 70, 0), -24, 34, ''), ((0, 97, 0), -24, 26, '_reserve'),
                                               ((-24, 44, 0), -24, 30, '_caisses')))


scene("mall_rayons", 1600, 1000)
