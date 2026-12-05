# Outils communs des décors du BlingCo Lake Mall (niveau 6) : couleurs, boîte donnée par ses bornes dans le repère du
# jeu, rendu de planche, et les pièces qui reviennent d'une salle à l'autre (palette filmée « Tradition Certifiée »,
# pile de cartons, rangée de produits). Importé par mall_galerie.py, mall_rayons.py et mall_dehors.py (et decor_kit.py
# à travers eux). Repère : Blender x = jeu x, Blender y = -jeu z, Blender z = hauteur.
import math, os, random
import bpy
from mathutils import Vector
from s3k_lib import *

NAVY, GOLD, VIO, PINK, CYAN_D, WHITE, STONE = '#262a42', '#ffc02e', '#6a32c4', '#e0408c', '#1e8a9a', '#f3f5f9', '#efe6d4'
SHUTTER, SHUTTER_D, LIT, LIT_C, DARK, STEEL = '#8a90a8', '#6e748c', '#fff0c8', '#bff4ff', '#2a2c36', '#9aa0b0'
WATER, WOOD, PLASTIC, KRAFT, KRAFT_D, RED, ORANGE = '#4ab8c8', '#c8955a', '#3cff5a', '#c89a5a', '#a87a44', '#d03040', '#ff8a2a'
CYAN, GRASS, MUD, ASPH, BLACK, BULB, YELLOW = '#38f2ff', '#5aa860', '#8c7452', '#4a4c5a', '#22222a', '#ffe08a', '#f0c020'
BLUE, GREEN, RACK_B, RACK_O, CONC = '#2a5aa8', '#2f7a4a', '#2a5ad0', '#ff8a2a', '#d8d2c4'
PRODUCTS = ('#e04848', '#f0c040', '#3a7ad8', '#3aa860', '#f08a3a', '#a060d0', '#f4f2ee', '#40c0c8', '#d8a070', '#ff6aa8')


class B(B):
    def part(self, kind, size, loc, col, parent=None, rot=(0, 0, 0), seg=8, r2=0.0, smooth=False):
        return super().part(kind, size, loc, col, parent, rot, seg, r2 or (0.08 if kind == 'rbox' else 0.0), smooth)


def g(x, z, y=0.0):
    return (x, -z, y)


def bx(b, p, x0, x1, z0, z1, y0, y1, col, k='box', rot=(0, 0, 0)):
    """Boîte donnée par ses bornes dans le repère du jeu (x, z ; hauteur y)."""
    return b.part(k, (abs(x1 - x0), abs(z1 - z0), y1 - y0), g((x0 + x1) / 2, (z0 + z1) / 2, (y0 + y1) / 2), col, p, rot=rot)


def palette(b, r, x, z, w, h):
    """Palette de cartons « Tradition Certifiée » (w x w au sol, hauteur h) : socle en bois, sangle violette, étiquette
    dorée sur chaque face (un aplat : les mots sont sur les panneaux du layout)."""
    bx(b, r, x - w / 2, x + w / 2, z + w / 2, z - w / 2, 0, 0.14, WOOD)
    for k in (-1, 1):
        bx(b, r, x - w / 2 - 0.005, x + w / 2 + 0.005, z + k * w / 4 + 0.08, z + k * w / 4 - 0.08, 0.03, 0.1, KRAFT_D)
    c, th = (w - 0.06) / 2, (h - 0.14) / 2
    for t in range(2):
        for i in range(2):
            for j in range(2):
                x0, z0, y0 = x - w / 2 + 0.03 + i * c, z + w / 2 - 0.03 - j * c, 0.14 + t * th
                bx(b, r, x0 + 0.01, x0 + c - 0.01, z0 - 0.01, z0 - c + 0.01, y0 + 0.01, y0 + th - 0.01,
                   KRAFT if (i + j + t) % 3 else KRAFT_D)
    bx(b, r, x - w / 2 + 0.01, x + w / 2 - 0.01, z + w / 2 - 0.01, z - w / 2 + 0.01, 0.14 + th * 1.4, 0.14 + th * 1.4 + 0.07, VIO)
    y = 0.14 + th * 0.55
    for sx, sz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        cx, cz = x + sx * (w / 2 + 0.01), z + sz * (w / 2 + 0.01)
        hw, hd = (0.015, 0.22) if sx else (0.22, 0.015)
        bx(b, r, cx - hw, cx + hw, cz + hd, cz - hd, y - 0.14, y + 0.14, GOLD)


def cartons(b, r, x0, x1, z0, z1, h=1.4, seed=1):
    """Pile de cartons entre ces bornes (quelques-uns aux couleurs de BlingCo), jusqu'à la hauteur h environ."""
    rnd = random.Random(seed)
    z = z0
    while z - 0.5 > z1 - 0.01:
        d = min(rnd.uniform(0.5, 0.8), z - z1)
        y, k = 0, 0
        while y < h - 0.3:
            t = rnd.uniform(0.35, 0.55)
            m = rnd.uniform(0, 0.06)
            bx(b, r, x0 + m, x1 - m, z - m, z - d + m, y, y + t, (KRAFT, KRAFT_D, KRAFT, VIO)[(k + int(z * 7)) % 4], 'rbox')
            y, k = y + t, k + 1
        z -= d


def produits(b, r, x0, x1, z0, z1, y, hmax, seed):
    """Rangée de produits posés sur une étagère de y à y + hmax, de z0 à z1 (lots de 0,5 à 1,3 m d'une même couleur)."""
    rnd = random.Random(seed)
    z = z0
    while z - 0.3 > z1:
        d = min(rnd.uniform(0.5, 1.3), z - z1)
        bx(b, r, x0, x1, z - 0.02, z - d + 0.02, y, y + rnd.uniform(0.55, 1.0) * hmax, rnd.choice(PRODUCTS))
        z -= d


def planche(name, pieces, shots):
    """Planche de présentation : les pièces dans une scène toon, une vue par (centre, angle, échelle, suffixe)."""
    sc = setup_scene(name, 1600, 1000)
    b = B(sc)
    for fn in pieces:
        fn(b)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
    paths = []
    for center, yaw, scale, suffix in shots:
        cam_d = bpy.data.cameras.new("cam"); cam_d.type = 'ORTHO'; cam_d.ortho_scale = scale; cam_d.clip_end = 600
        cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam)
        cam.rotation_euler = (math.radians(52), 0, math.radians(yaw))
        d = Vector((0, 0, -1)); d.rotate(cam.rotation_euler); cam.location = Vector(center) - d * 200; sc.camera = cam
        p = os.path.join(out, f"{name}{suffix}.png")
        render_to(sc, p)
        paths.append(p)
    print({"renders": paths})
