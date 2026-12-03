# Port du Rhin, 2026 (niveau 4) : le paysage autour du niveau, à sa place dans le jeu (props x 0, z 0, rotY 0 ;
# Blender x = jeu x, Blender y = -jeu z). Repères réels, simplifiés et rapprochés (le brouillard du jeu commence à 45 m) :
#  - prh_rhin : le Rhin à l'est (le port est entre les bassins et le fleuve), la rive allemande en face (Kehl : berge
#    arborée, maisons à pignons, clocher, quelques immeubles), le quartier du port au sud (entrepôts bas) et, au nord,
#    d'autres silos du port en silhouette ;
#  - prh_deux_rives : la passerelle des Deux Rives au sud-est, entre Strasbourg et Kehl (deux tabliers qui se rejoignent
#    sur une plateforme au milieu du fleuve, suspendus à des mâts inclinés).
#   planche : blender -b --factory-startup --python tools/blender/port_fond.py  -> tools/blender/out/port_fond.png
#   export  : node tools/blender/build_all.mjs port_fond
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *
sys.path.insert(0, os.path.join(ROOT3, "tools", "blender"))
from port_quais import bx, overview_camera
from port_chantier import beam

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
WATER, WATER_L, GRASS, BANK, CONC = '#4a86b4', '#7ab4d8', '#7cbf5a', '#a39d90', '#bdb7aa'
ROOFS, WALLS = ('#b8503a', '#8e3f2c', '#a85a3a', '#5a6470'), ('#f2ead8', '#e8d6a8', '#f4f0e6', '#d8c8b0', '#e6c9a0')
LEAF, WHITE, SILO, WOOD = ('#4fae45', '#3f9a3e', '#66c457'), '#f4f4f0', '#d8d4c8', '#c8a070'


def maison(b, p, x, z, w, d, h, k):
    """Maison à pignon (pignon face au fleuve) : murs clairs, toit en tuiles, deux fenêtres."""
    bx(b, p, x - w / 2, x + w / 2, z + d / 2, z - d / 2, 0.0, h, WALLS[k % 5], 0.02)
    b.part('prism', (w + 0.6, d + 0.6, h * 0.55), (x, -z, h + h * 0.275), ROOFS[k % 4], p)
    for dz in (-d / 4, d / 4):
        bx(b, p, x - w / 2 - 0.1, x - w / 2, z + dz + 0.6, z + dz - 0.6, h * 0.55, h * 0.55 + 1.4, '#35507a')


def rhin(b):
    r = b.piv('prh_rhin')
    bx(b, r, 38.0, 46.0, 120.0, -260.0, -0.02, 0.0, CONC)                                          # terre-plein du port
    bx(b, r, 45.6, 46.0, 120.0, -260.0, -1.6, 0.0, BANK)                                           # enrochement
    bx(b, r, 46.0, 112.0, 120.0, -260.0, -1.7, -1.6, WATER)                                        # le Rhin
    for k in range(16):
        x, z = 52 + (k * 37) % 52, 100 - k * 22
        bx(b, r, x, x + 0.5, z, z - 8 - k % 4 * 2, -1.58, -1.56, WATER_L)                              # reflets
    bx(b, r, 112.0, 112.4, 120.0, -260.0, -1.6, 0.4, BANK)                                         # rive de Kehl
    bx(b, r, 112.0, 190.0, 120.0, -260.0, 0.38, 0.4, GRASS)
    for k in range(40):                                                                             # arbres de la berge
        x, z = 116.0 + (k % 3) * 2.5, 110 - k * 9.0
        b.part('cyl', (0.5, 0.5, 3.0), (x, -z, 1.9), '#7a5236', r, seg=6)
        b.part('sph', (4.6, 4.6, 4.0), (x, -z, 5.2), LEAF[k % 3], r, seg=8)
    for k in range(18):                                                                             # Kehl : maisons
        x, z = 128.0 + (k * 13) % 30, 90 - k * 17.0
        maison(b, r, x, z, 7.0 + k % 3, 9.0, 7.0 + (k * 5) % 5, k)
    for x, z, h in ((150, 40, 22), (146, -30, 18), (154, -110, 24)):                                # immeubles
        bx(b, r, x - 6, x + 6, z + 5, z - 5, 0.4, h, WALLS[2], 0.02)
        for y in range(3, h - 1, 3):
            bx(b, r, x - 6.1, x - 6.0, z + 4, z - 4, y, y + 1.2, '#35507a')
    cx, cz = 134.0, -60.0                                                                            # église et clocher
    bx(b, r, cx - 5, cx + 5, cz + 9, cz - 9, 0.4, 10.0, '#e8d6b0', 0.02)
    b.part('prism', (18.6, 10.6, 5.0), (cx, -cz, 12.5), '#8e3f2c', r, rot=(0, 0, 90))
    bx(b, r, cx - 2.5, cx + 2.5, cz + 12, cz + 7, 0.4, 24.0, '#e8d6b0', 0.02)
    b.part('cone', (5.4, 5.4, 10.0), (cx, -(cz + 9.5), 29.0), '#3e6a5a', r, seg=8)
    # quartier du port au sud (derrière le quai de départ) : entrepôts bas, rue
    bx(b, r, -30.0, 46.0, 60.0, 9.0, -0.02, 0.0, CONC)
    for k, (x, w) in enumerate(((-24, 14), (-6, 16), (14, 12), (30, 14))):
        bx(b, r, x - w / 2, x + w / 2, 38.0, 26.0, 0.0, 6.0 + k % 2 * 2, ('#b5543c', '#d8d0c0', '#8a8e9e', '#c8a070')[k], 0.02)
        b.part('prism', (w + 0.4, 12.4, 2.0), (x, -32.0, 7.0 + k % 2 * 2), '#5a6470', r)
    # au nord : autres silos du port, en silhouette dans le brouillard
    for k in range(4):
        b.part('cyl', (6.0, 6.0, 30.0), (-30.0 + k * 6.2, 175.0, 15.0), SILO, r, seg=12)
    bx(b, r, -34.0, -9.0, -171.0, -179.0, 30.0, 34.0, CONC)
    return r


def deux_rives(b):
    """Passerelle des Deux Rives (rapprochée) : deux tabliers depuis chaque rive vers une plateforme au milieu du Rhin,
    l'un presque plat, l'autre en arc ; quatre mâts blancs inclinés vers les rives ; haubans."""
    r = b.piv('prh_deux_rives')
    cx, cz, x0, x1 = 79.0, 44.0, 46.0, 112.0
    b.part('cyl', (9.0, 9.0, 0.5), (cx, -cz, 5.6), WHITE, r, seg=16)                               # plateforme
    b.part('cyl', (8.6, 8.6, 0.1), (cx, -cz, 5.9), WOOD, r, seg=16)
    flat = lambda xe, t: (xe + (cx - xe) * t, cz - 3.0 + 3.0 * t, 1.0 + 4.6 * t)
    arc = lambda xe, t: (xe + (cx - xe) * t, cz + 3.0 - 3.0 * t, 1.0 + 5.0 * t + 5.0 * math.sin(math.pi * t))
    for side, xe in ((-1, x0), (1, x1)):
        n = 8
        for k in range(n):
            for f in (flat, arc):                                                                   # tabliers (plat, en arc)
                a, c = f(xe, k / n), f(xe, (k + 1) / n)
                beam(b, r, a, c, 0.35, WHITE, w=2.6)
                beam(b, r, (a[0], a[1], a[2] + 0.2), (c[0], c[1], c[2] + 0.2), 0.06, WOOD, w=2.3)
        for dz, f in ((-8.0, flat), (8.0, arc)):                                                     # mâts inclinés, haubans
            top = (xe - side * 9.0, cz + dz * 1.3, 30.0)
            beam(b, r, (xe - side * 2.0, cz + dz, 0.4), top, 0.9, WHITE)
            for k in range(1, 6):
                beam(b, r, top, f(xe, k / 6), 0.08, '#d8dce4')
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


if __name__ == "__main__":
    sc = scene("S3K_port_fond", 1600, 1000)
    b = B(sc)
    rhin(b); deux_rives(b)
    overview_camera(sc, 1600, (80, 0, 4), yaw=-60, ppu=6, dist=300)
    p = os.path.join(SHEET_DIR, "port_fond.png"); render_to(sc, p)
    print({"renders": [p]})
