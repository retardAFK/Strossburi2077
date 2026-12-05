# BlingCo Lake Mall, la nuit, 2026 (niveau 6, levels/baggersee) : les dehors du centre. Calé sur le layout (Blender x =
# jeu x, y = -jeu z), posé en (0, 0) par layout-decor.js. L'arrière : façade ouest (entrée principale sous auvent, vitrages,
# borne Lake Pass, appliques, descentes d'eau), façade arrière (porte de service hachurée, auvent violet), bennes à cartons,
# palettes vides, clôture côté lac (panneaux BlingCo), glissières côté parking, marquage au sol. Le toit : acrotères au sud
# et à l'est (vue sur le parking et le lac), structure de l'enseigne « LAKE MALL » (les lettres sont des entités), armoire
# du circuit, centrales de ventilation, gaine, lanterneaux éclairés, dalles de circulation, antenne. Pièce à part : le filet
# « anti-nuisibles » tendu sur le nid de Stork (caché par le script quand le circuit saute). Les murs et les sols sont ceux
# du layout (matières de TexturesMall.js) ; collisions : layout-decor.js (blockers). Style toon. Aucune marque réelle.
#   planche : blender -b --factory-startup --python tools/blender/mall_dehors.py
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- mall_dehors arriere:bm_arriere ...
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path[:0] = [os.path.join(ROOT3, "tools"), os.path.join(ROOT3, "tools", "blender")]
import s3k_lib, mall_lib
importlib.reload(s3k_lib)
importlib.reload(mall_lib)
from mall_lib import *

GLASS, FENCE = '#22366a', '#5a5e78'


def hachures(b, r, x0, x1, z0, z1, along_x=True):
    """Bande de sécurité jaune et noire (montant, linteau) entre ces bornes, en segments de 0,5 m."""
    n = max(1, round((abs(x1 - x0) if along_x else 3.0) / 0.5))
    for k in range(n):
        if along_x:
            bx(b, r, x0 + k * (x1 - x0) / n, x0 + (k + 1) * (x1 - x0) / n, z0, z1, 2.95, 3.25, (YELLOW, BLACK)[k % 2])
        else:
            bx(b, r, x0, x1, z0, z1, k * 3.0 / n, (k + 1) * 3.0 / n, (YELLOW, BLACK)[k % 2])


def benne(b, r, x, z, w, d, col):
    """Benne à cartons (w x d, 1,4 m) : caisse arrondie sur roulettes, couvercle entrouvert, cartons qui dépassent,
    plaque BlingCo sur les deux grandes faces."""
    bx(b, r, x - w / 2, x + w / 2, z + d / 2, z - d / 2, 0.12, 1.25, col, 'rbox')
    long_x = w >= d
    for s in (-1, 1):
        if long_x:
            bx(b, r, x - w / 2 - 0.03, x + w / 2 + 0.03, z + s * d / 4 + d / 4 * 0.95, z + s * d / 4 - d / 4 * 0.95, 1.25, 1.33, DARK, 'rbox')
            bx(b, r, x - 0.4, x + 0.4, z + s * (d / 2 + 0.01), z + s * (d / 2 + 0.03), 0.5, 0.9, GOLD)
        else:
            bx(b, r, x + s * w / 4 + w / 4 * 0.95, x + s * w / 4 - w / 4 * 0.95, z + d / 2 + 0.03, z - d / 2 - 0.03, 1.25, 1.33, DARK, 'rbox')
            bx(b, r, x + s * (w / 2 + 0.01), x + s * (w / 2 + 0.03), z + 0.4, z - 0.4, 0.5, 0.9, GOLD)
    for dx in (-w / 2 + 0.25, w / 2 - 0.25):
        for dz in (-d / 2 + 0.25, d / 2 - 0.25):
            b.part('cyl', (0.2, 0.2, 0.12), g(x + dx, z + dz, 0.1), BLACK, r, rot=(90, 0, 0), seg=8)
    bx(b, r, x - 0.5, x + 0.1, z + 0.2, z - 0.35, 1.2, 1.6, KRAFT, 'rbox', rot=(8, 12, 20))
    bx(b, r, x + 0.2, x + 0.7, z + 0.3, z - 0.1, 1.2, 1.5, KRAFT_D, 'rbox', rot=(-10, 6, -15))


def arriere(b):
    """L'arrière (x -10..10, z 8..-30, plein air)."""
    r = b.piv('bm_arriere')
    # entrée principale (façade ouest, rideau du layout en z -2..2) : vitrages, auvent, caisson de l'enseigne, borne
    for z0 in (2.05, -3.65):
        bx(b, r, -10, -9.92, z0 + 1.6, z0, 0.1, 3.0, GLASS)
        for k in range(3):
            bx(b, r, -9.94, -9.88, z0 + k * 0.8 + 0.03, z0 + k * 0.8 - 0.03, 0, 3.05, GOLD)
    bx(b, r, -10, -7.8, 3.8, -3.8, 3.4, 3.65, WHITE, 'rbox')
    bx(b, r, -7.85, -7.75, 3.8, -3.8, 3.38, 3.66, GOLD)
    for z in (3.5, -3.5):
        b.part('cyl', (0.16, 0.16, 3.4), g(-8.05, z, 1.7), GOLD, r, seg=8)
    for z in (-2.5, 0, 2.5):
        bx(b, r, -9.2, -8.6, z + 0.2, z - 0.2, 3.36, 3.4, LIT)
    bx(b, r, -10, -9.75, 2.4, -2.4, 3.85, 5.95, NAVY, 'rbox')                                 # caisson de l'enseigne (layout)
    bx(b, r, -9.76, -9.72, 2.45, -2.45, 3.8, 3.86, GOLD)
    bx(b, r, -9.75, -9.25, -4.15, -4.65, 0, 1.6, GOLD, 'rbox')                                # borne Lake Pass : refusé
    bx(b, r, -9.27, -9.23, -4.2, -4.6, 1.0, 1.45, RED)
    # façade ouest : appliques, descentes d'eau, coffret électrique
    for z in (6, -9, -17, -25):
        bx(b, r, -10, -9.8, z + 0.25, z - 0.25, 3.0, 3.25, LIT, 'rbox')
    for z in (-12.5, -28.5):
        b.part('cyl', (0.14, 0.14, 6), g(-9.88, z, 3), STEEL, r, seg=6)
    bx(b, r, -10, -9.7, -10.4, -11.4, 0.8, 2.0, '#a8b0bc', 'rbox')
    # façade arrière (z -30) : porte de service, auvent violet, lampe, zone hachurée au sol, appliques
    for x in (-1.65, 1.65):
        hachures(b, r, x - 0.15, x + 0.15, -29.85, -30.05, along_x=False)
    hachures(b, r, -1.8, 1.8, -29.85, -30.05)
    bx(b, r, -2.0, 2.0, -29.3 + 0.7, -29.3 - 0.7, 3.45, 3.6, VIO, 'rbox')
    bx(b, r, -0.2, 0.2, -29.85, -29.95, 3.26, 3.42, LIT, 'rbox')
    for k in range(6):
        bx(b, r, -2.4 + k * 0.85, -2.1 + k * 0.85, -27.6, -29.9, 0.005, 0.012, YELLOW, rot=(0, 0, 30))
    bx(b, r, -2.6, 2.6, -27.5, -27.62, 0.005, 0.012, YELLOW)
    for x in (-6, 6):
        bx(b, r, x - 0.25, x + 0.25, -29.8, -30, 3.0, 3.25, LIT, 'rbox')
    # bennes à cartons (sur leurs collisions du layout), balles de cartons, palettes vides
    benne(b, r, -5, -8, 3, 2, GREEN)
    benne(b, r, 4.5, -14, 2, 3, NAVY)
    benne(b, r, -3.5, -21, 3, 2, NAVY)
    for k in range(2):
        bx(b, r, 5.55, 7.45, -21.05, -22.95, k * 0.7, k * 0.7 + 0.68, KRAFT if k else KRAFT_D, 'rbox')
        for dz in (-0.5, 0.5):
            bx(b, r, 5.5, 7.5, -22 + dz + 0.04, -22 + dz - 0.04, k * 0.7 + 0.1, k * 0.7 + 0.6, BLACK)
    for k in range(6):
        bx(b, r, -9.2, -8.0, -27.1, -27.9, k * 0.14, k * 0.14 + 0.12, WOOD)
    # côté lac : clôture (x 10.5) et panneaux BlingCo ; côté parking : glissières (z 8.5) ; marquage au sol
    for k in range(16):
        z = 8 - k * 2.5
        bx(b, r, 10.45, 10.55, z + 0.05, z - 0.05, 0, 2.4, FENCE)
        if k < 15:
            for y in (0.15, 1.25, 2.3):
                bx(b, r, 10.48, 10.52, z, z - 2.5, y, y + 0.05, FENCE)
            for i in range(1, 5):
                bx(b, r, 10.485, 10.515, z - i * 0.5 + 0.015, z - i * 0.5 - 0.015, 0.15, 2.35, FENCE)
    for z in (-2, -14, -26):
        bx(b, r, 10.4, 10.44, z + 0.5, z - 0.5, 1.1, 1.8, VIO, 'rbox')
        bx(b, r, 10.39, 10.4, z + 0.3, z - 0.3, 1.3, 1.6, GOLD)
    for k in range(7):
        x = -9.8 + k * 2.8 + 1.4
        bx(b, r, x - 1.38, x + 1.38, 8.8, 8.2, 0, 0.8, WHITE, 'rbox')
        bx(b, r, x - 1.39, x + 1.39, 8.82, 8.18, 0.45, 0.6, RED)
    for x in (-9.3, 9.3):
        bx(b, r, x - 0.06, x + 0.06, 7.5, -29.5, 0.005, 0.012, YELLOW)
    return r


def ventilation(b, r, x0, x1, z0, z1, h):
    """Centrale de traitement d'air : caisson gris, ventilateurs sur le dessus, ouïes sur les côtés."""
    bx(b, r, x0, x1, z0, z1, 0, h, '#c8ccd4', 'rbox')
    bx(b, r, x0 - 0.05, x1 + 0.05, z0 + 0.05, z1 - 0.05, 0, 0.12, '#6e7280')
    n = max(1, round(abs(z0 - z1) / 2))
    for k in range(n):
        z = z0 - (k + 0.5) * (z0 - z1) / n
        b.part('cyl', (min(x1 - x0, 1.8) * 0.8, min(x1 - x0, 1.8) * 0.8, 0.1), g((x0 + x1) / 2, z, h + 0.05), DARK, r, seg=14)
        for a in (0, 60, 120):
            b.part('box', (min(x1 - x0, 1.8) * 0.7, 0.1, 0.04), g((x0 + x1) / 2, z, h + 0.12), STEEL, r, rot=(0, 0, a))
    for k in range(5):
        bx(b, r, x0 - 0.02, x0 + 0.02, z0 - 0.4 - k * 0.3, z0 - 0.5 - k * 0.3, 0.3, h - 0.3, '#8a90a0')


def toit(b):
    """Le toit (x -10..10, z -108..-128, plein air ; murs du layout au nord et à l'ouest)."""
    r = b.piv('bm_toit')
    bx(b, r, -10, 10.6, -128, -128.6, 0, 1.1, CONC, 'rbox')                                  # acrotères
    bx(b, r, -10, 10.65, -127.95, -128.65, 1.1, 1.16, STEEL)
    bx(b, r, 10, 10.6, -108, -128, 0, 1.1, CONC, 'rbox')
    bx(b, r, 9.95, 10.65, -108, -128, 1.1, 1.16, STEEL)
    # structure de l'enseigne derrière les lettres (z -127.6), et le support du nid de Stork (x -8.6)
    for k in range(11):
        x = -9.4 + k * 1.6
        bx(b, r, x - 0.05, x + 0.05, -128.1, -128.2, 1.1, 3.35, FENCE)
    for y in (1.75, 3.15):
        bx(b, r, -9.5, 6.7, -128.1, -128.2, y - 0.05, y + 0.05, FENCE)
    bx(b, r, -9.2, -8.0, -127.3, -128.1, 1.94, 2.02, FENCE)
    bx(b, r, -9.0, 9.2, -127.85, -127.98, 1.16, 1.28, DARK)                                  # câble du circuit
    bx(b, r, 8.85, 9.85, -126.25, -126.95, 0, 1.6, '#a8b0bc', 'rbox')                        # armoire du circuit
    b.part('prism', (0.4, 0.04, 0.5), g(9.35, -126.22, 1.05), YELLOW, r, rot=(90, 0, 0))
    bx(b, r, 9.25, 9.45, -126.2, -126.26, 1.35, 1.5, RED)
    bx(b, r, 9.2, 9.5, -126.95, -127.9, 1.2, 1.3, DARK)
    # centrales de ventilation, gaine posée le long de l'acrotère, gaine technique (arrivée C), lanterneaux
    ventilation(b, r, 6.8, 9.6, -114.5, -118.5, 1.5)
    ventilation(b, r, -9.4, -6.4, -110, -113.2, 1.2)
    bx(b, r, 9.2, 9.9, -109.5, -114.5, 0.15, 0.75, STEEL, 'rbox')
    for z in (-110.5, -113.5):
        bx(b, r, 9.3, 9.8, z + 0.1, z - 0.1, 0, 0.15, DARK)
    bx(b, r, 7.2, 8.8, -109, -109.9, 0, 1.8, '#8a90a0', 'rbox')
    bx(b, r, 7.55, 8.45, -109.88, -109.94, 0.2, 1.3, '#0a0a14')
    for k in range(4):
        bx(b, r, 7.3, 8.7, -109.9, -109.93, 1.4 + k * 0.08, 1.44 + k * 0.08, STEEL)
    for x, z in ((-4, -115.5), (3, -113.5)):
        bx(b, r, x - 1, x + 1, z + 1, z - 1, 0, 0.35, CONC, 'rbox')
        b.part('sph', (1.8, 1.8, 0.7), g(x, z, 0.35), LIT_C, r, seg=12)
    # dalles de circulation de la porte du toit à l'enseigne ; appliques ; antenne sur le mur nord
    for k in range(20):
        z = -109.6 - k * 0.85
        bx(b, r, -0.5, 0.5, z, z - 0.6, 0, 0.03, '#9a9890')
    bx(b, r, -0.25, 0.25, -108.95, -109.15, 3.4, 3.65, LIT, 'rbox')
    bx(b, r, -9.95, -9.75, -119.25, -119.75, 3.4, 3.65, LIT, 'rbox')
    b.part('cyl', (0.1, 0.1, 3.0), g(-6, -108.5, 7.5), STEEL, r, seg=6)
    b.part('sph', (0.9, 0.9, 0.3), g(-6, -108.9, 7.0), WHITE, r, rot=(70, 0, 0), seg=10)
    return r


def filet(b):
    """Le filet « anti-nuisibles » de BlingCo sur le nid de Stork (x -9.8..-7.4, z -126.7..-128, y 1.1..3.5), plaques rouges."""
    r = b.piv('bm_filet')
    for x in (-9.8, -7.4):
        for z in (-126.7, -128):
            bx(b, r, x - 0.03, x + 0.03, z + 0.03, z - 0.03, 1.1, 3.5, STEEL)
    for k in range(9):                                                                         # mailles : face avant et dessus
        x = -9.8 + k * 0.3
        bx(b, r, x - 0.012, x + 0.012, -126.69, -126.71, 1.1, 3.5, DARK)
        bx(b, r, x - 0.012, x + 0.012, -126.7, -128, 3.49, 3.51, DARK)
    for k in range(9):
        y = 1.1 + k * 0.3
        bx(b, r, -9.8, -7.4, -126.69, -126.71, y - 0.012, y + 0.012, DARK)
        for x in (-9.8, -7.4):
            bx(b, r, x - 0.01, x + 0.01, -126.7, -128, y - 0.012, y + 0.012, DARK)
    for z in (-126.98, -127.28, -127.58, -127.88):
        bx(b, r, -9.8, -7.4, z + 0.012, z - 0.012, 3.49, 3.51, DARK)
    for x in (-9.2, -8.0):
        bx(b, r, x - 0.2, x + 0.2, -126.66, -126.68, 2.2, 2.5, RED)
        b.part('prism', (0.18, 0.02, 0.18), g(x, -126.65, 2.35), YELLOW, r, rot=(90, 0, 0))
    return r


def scene(name, w, h):
    planche(name, (arriere, toit, filet), (((0, 11, 0), -24, 40, ''), ((0, 118, 0), -24, 26, '_toit')))


scene("mall_dehors", 1600, 1000)
