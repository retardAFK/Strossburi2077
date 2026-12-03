# Port du Rhin, 2026 (niveau 4) : les bâtiments autour du bassin, modélisés à leur place dans le jeu (props x 0, z 0,
# rotY 0 ; Blender x = jeu x, Blender y = -jeu z). Les murs du jeu (6 m) restent : ces pièces les complètent au-dessus
# et derrière. D'après le décor validé (decor_port_rhin.py, photo de Maxime) : moulin en pierre à tour carrée et toit
# pyramidal, nef à arcades, silos en béton, bardage rouge à bande jaune, grues jaunes.
#  - prh_moulin : toit et corniche du moulin, façade est à arcades sur le bassin (la bâche « LOFTS » de BlingCo la cache
#    à moitié), tour de l'horloge au coin nord-est, portail sud (palissade) et porte nord vers le bassin ;
#  - prh_entrepots : quai est (entrepôt en bardage rouge, recoin de chargement de la pile VENDU, entrepôt en brique à
#    toits en dents de scie, garde-corps sur la vue du Rhin), silos et leur galerie de convoyeur jusqu'au moulin ;
#  - prh_quai_ouest : entrepôt en brique du quai de départ, fond du bassin au sud (mur de quai, garde-corps), terre-plein
#    des grues derrière le mur ouest du canal.
#   planche : blender -b --factory-startup --python tools/blender/port_quais.py  -> tools/blender/out/port_quais.png
#   export  : node tools/blender/build_all.mjs port_quais
import importlib, sys, os, math
import bpy
from mathutils import Vector
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
STONE, STONE_L, STONE_D, ROOF, SLATE = '#d0b48a', '#ecdcb8', '#a88c64', '#9a4a36', '#5a6470'
BRICK, BRICK_D, RED, RED_D, YEL = '#b5543c', '#8e3f2c', '#c8323a', '#9a2430', '#f6c41e'
CONC, CONC_L, SILO, WIN, NAVY, GOLD = '#bdb7aa', '#d8d3c6', '#e2ded2', '#2f3a5a', '#262a42', '#ffc040'
STEEL, IRON, WHITE = '#9aa0b0', '#3a3c48', '#f6f2ea'


def bx(b, p, x0, x1, z0, z1, y0, y1, col, r2=0.0):
    """Boîte en coordonnées du jeu : x0..x1, z0..z1 (au sol), y0..y1 (hauteur). r2 : arêtes arrondies (relatif)."""
    return b.part('rbox' if r2 else 'box', (abs(x1 - x0), abs(z1 - z0), y1 - y0),
                  ((x0 + x1) / 2, -(z0 + z1) / 2, (y0 + y1) / 2), col, p, r2=r2)


def arch_x(b, p, x, z, y, w, h, frame=STONE_L, side=1):
    """Fenêtre cintrée sur une façade face à +x (side 1) ou -x : encadrement clair, vitre sombre, cintre rond."""
    bx(b, p, x, x + side * 0.1, z + w / 2 + 0.2, z - w / 2 - 0.2, y - 0.2, y + h, frame)
    bx(b, p, x, x + side * 0.14, z + w / 2, z - w / 2, y, y + h, WIN)
    b.part('cyl', (w + 0.4, w + 0.4, 0.1), (x + side * 0.05, -z, y + h), frame, p, rot=(0, 90, 0), seg=12)
    b.part('cyl', (w, w, 0.14), (x + side * 0.07, -z, y + h), WIN, p, rot=(0, 90, 0), seg=12)


def railing(b, p, a, c, col=YEL, h=1.05):
    """Garde-corps de a (x, z) à c : poteaux tous les 1,5 m, lisse haute et lisse basse."""
    L = math.hypot(c[0] - a[0], c[1] - a[1]); n = max(1, round(L / 1.5))
    for k in range(n + 1):
        t = k / n
        b.part('box', (0.08, 0.08, h), (a[0] + (c[0] - a[0]) * t, -(a[1] + (c[1] - a[1]) * t), h / 2), col, p)
    ang = math.degrees(math.atan2(-(c[1] - a[1]), c[0] - a[0]))
    for z in (h, h * 0.5):
        b.part('box', (L, 0.07, 0.07), ((a[0] + c[0]) / 2, -(a[1] + c[1]) / 2, z), col, p, rot=(0, 0, ang))


def moulin(b):
    r = b.piv('prh_moulin')
    bx(b, r, -7.3, 5.3, -25.6, -50.1, 6.0, 6.5, STONE_L, 0.1)                                  # corniche
    b.part('gable', (13.2, 24.9, 3.4), (-1.0, 37.85, 8.2), ROOF, r)                             # toit (faîtage le long de z)
    b.part('gable', (12.4, 0.5, 3.0), (-1.0, 25.85, 7.9), STONE, r)                              # pignon sud
    b.part('cyl', (1.6, 1.6, 0.2), (-1.0, 25.6, 7.5), STONE_L, r, rot=(90, 0, 0), seg=12)       # oculus
    b.part('cyl', (1.1, 1.1, 0.24), (-1.0, 25.58, 7.5), WIN, r, rot=(90, 0, 0), seg=12)
    # portail sud (la palissade de BlingCo le ferme) : linteau à claveaux clairs et sombres
    bx(b, r, -7.3, 5.3, -25.5, -26.0, 3.0, 6.0, STONE, 0.04)
    for k in range(11):
        bx(b, r, -6.0 + k * 0.91, -5.15 + k * 0.91, -25.45, -25.55, 3.0, 3.9, STONE_L if k % 2 else STONE_D)
    # façade est sur le bassin : soubassement mouillé, pilastres, fenêtres cintrées
    bx(b, r, 5.0, 5.18, -26.0, -50.0, -0.8, 1.0, STONE_D)
    for k in range(8):
        z = -26.3 - k * 3.4
        bx(b, r, 5.0, 5.22, z, z - 0.6, 0.0, 6.0, STONE_L)
        if k < 7:
            arch_x(b, r, 5.0, z - 2.0, 3.0, 1.2, 1.8)
    # la bâche « BlingCo LOFTS » tendue sur la façade (satire : le patrimoine caché sous la pub)
    bx(b, r, 5.25, 5.35, -34.5, -46.0, 0.8, 5.8, WHITE, 0.02)
    bx(b, r, 5.36, 5.42, -35.2, -45.3, 3.6, 5.2, GOLD)                                          # « BlingCo LOFTS »
    bx(b, r, 5.36, 5.42, -36.5, -44.0, 1.6, 2.6, NAVY)                                          # « à partir de 9 999 €/m² »
    for z in (-34.6, -45.9):
        bx(b, r, 5.2, 5.4, z + 0.1, z - 0.1, 0.6, 6.0, IRON)                                    # cordes
    # tour de l'horloge (coin nord-est) : chaînages d'angle, fenêtres, horloge face au bassin, toit pyramidal
    bx(b, r, 0.1, 5.2, -50.1, -54.4, 0.0, 15.5, STONE, 0.02)
    for cx, cz in ((0.1, -54.4), (5.2, -54.4), (5.2, -50.1)):
        sx, sz = (1 if cx < 2 else -1), (1 if cz < -52 else -1)                                   # vers l'intérieur
        for i in range(17):
            wx, wz = (0.75, 0.45) if i % 2 else (0.45, 0.75)
            bx(b, r, cx - sx * 0.06, cx + sx * wx, cz - sz * 0.06, cz + sz * wz, 0.3 + i * 0.9, 0.7 + i * 0.9, STONE_L)
    bx(b, r, -0.1, 5.4, -49.9, -54.6, 15.5, 16.0, STONE_L, 0.1)                                 # corniche
    b.part('cone', (7.6, 7.6, 3.6), (2.65, 52.25, 17.8), ROOF, r, seg=4, rot=(0, 0, 45))
    for y in (7.0, 10.6):
        arch_x(b, r, 5.2, -52.25, y, 0.6, 1.1)
    arch_x(b, r, 5.2, -52.25, 12.8, 1.2, 1.4)
    b.part('cyl', (2.0, 2.0, 0.16), (2.65, 54.45, 12.6), STONE_L, r, rot=(90, 0, 0), seg=16)    # horloge
    b.part('cyl', (1.7, 1.7, 0.2), (2.65, 54.47, 12.6), WHITE, r, rot=(90, 0, 0), seg=16)
    bx(b, r, 2.6, 2.7, -54.58, -54.62, 12.6, 13.35, IRON)                                        # aiguilles (10 h 10)
    b.part('box', (0.08, 0.04, 0.6), (2.4, 54.6, 12.75), IRON, r, rot=(0, -60, 0))
    for y in (7.0, 10.0):
        bx(b, r, 2.35, 2.95, -54.4, -54.52, y, y + 1.1, WIN)
    # porte nord du moulin (couloir x -2..0) : linteau, clé de voûte, piédroits clairs
    bx(b, r, -2.0, 0.0, -53.9, -54.15, 3.0, 6.0, STONE)
    bx(b, r, -1.25, -0.75, -54.15, -54.25, 2.8, 3.6, STONE_L)
    for x0, x1 in ((-2.6, -2.0), (0.0, 0.1)):
        bx(b, r, x0, x1, -54.0, -54.15, 0.0, 3.0, STONE_L)
    return r


def entrepots(b):
    r = b.piv('prh_entrepots')
    # entrepôt en bardage rouge (bande jaune), face au quai est
    bx(b, r, 26.0, 38.0, 8.5, -29.6, 0.0, 9.0, RED, 0.01)
    bx(b, r, 25.9, 38.2, 8.6, -29.7, 9.0, 9.4, CONC_L)                                         # acrotère
    for k in range(32):
        z = 7.8 - k * 1.2
        if not (-9.8 > z > -14.2):                                                               # (place de la pub)
            bx(b, r, 25.88, 26.0, z + 0.1, z - 0.1, 0.2, 8.8, RED_D)
    for z in (5.5, -26.0):
        bx(b, r, 25.84, 26.0, z + 0.35, z - 0.35, 0.0, 9.0, YEL)
    for z in (1.5, -19.5):
        bx(b, r, 25.86, 26.0, z + 2.0, z - 2.0, 0.0, 4.4, '#8a8e9e')                             # portes roulantes
        for y in (0.6, 1.4, 2.2, 3.0, 3.8):
            bx(b, r, 25.82, 25.86, z + 2.0, z - 2.0, y, y + 0.06, '#6a6e7e')
        bx(b, r, 25.8, 26.0, z + 2.2, z - 2.2, 4.4, 4.8, IRON)
    for k in range(10):
        bx(b, r, 25.86, 26.0, 6.4 - k * 3.6, 4.6 - k * 3.6, 6.8, 7.6, WIN)                     # fenêtres hautes
    # recoin de chargement (pile VENDU devant) : porte roulante à moitié levée, auvent, lampe
    bx(b, r, 29.6, 31.0, -29.6, -34.4, 0.0, 7.0, BRICK)
    bx(b, r, 29.55, 29.6, -30.4, -33.6, 0.0, 2.0, '#15161f')
    bx(b, r, 29.5, 29.6, -30.4, -33.6, 2.0, 4.2, '#8a8e9e')
    bx(b, r, 26.0, 29.6, -29.6, -34.4, 4.4, 4.6, STEEL)
    bx(b, r, 26.0, 31.0, -29.6, -34.4, 7.0, 7.3, CONC_L)
    b.part('rbox', (0.3, 0.5, 0.25), (29.4, 32.0, 3.6), '#fff4c8', r, r2=0.3)
    # entrepôt en brique, toits en dents de scie
    bx(b, r, 26.0, 38.0, -34.4, -56.0, 0.0, 7.5, BRICK, 0.01)
    for k in range(6):
        z = -35.8 - k * 3.6
        bx(b, r, 25.86, 26.0, z + 0.3, z - 0.3, 0.0, 7.5, BRICK_D)                               # pilastres
        if k < 5:
            arch_x(b, r, 26.0, z - 1.8, 3.6, 1.4, 1.6, frame=CONC_L, side=-1)
    for z in (-38.0, -45.2, -52.4):
        b.part('prism', (12.4, 7.2, 2.4), (32.0, -z, 8.7), SLATE, r)
    # vue sur le Rhin (bout du bassin) : terre-plein, garde-corps
    bx(b, r, 26.0, 44.0, -56.0, -64.5, -0.02, 0.0, CONC)
    railing(b, r, (26.8, -56.0), (26.8, -64.4))
    # silos (bagues de béton), tête de silo, tour d'escalier, galerie du convoyeur jusqu'à la tour du moulin
    for k in range(5):
        z = -36.0 - k * 4.6
        b.part('cyl', (4.6, 4.6, 24.0), (41.0, -z, 12.0), SILO, r, seg=16)
        for y in (6.0, 12.0, 18.0):
            b.part('cyl', (4.72, 4.72, 0.3), (41.0, -z, y), CONC_L, r, seg=16)
    bx(b, r, 38.4, 43.6, -33.4, -56.8, 24.0, 28.0, CONC, 0.02)
    for k in range(7):
        bx(b, r, 38.3, 38.4, -34.6 - k * 3.2, -36.4 - k * 3.2, 25.4, 26.6, WIN)
    bx(b, r, 38.2, 43.8, -33.2, -57.0, 28.0, 28.4, CONC_L)
    bx(b, r, 39.0, 43.0, -57.0, -59.6, 0.0, 30.0, '#a8a296', 0.02)
    ax, ay, tx, ty, z = 5.2, 12.0, 38.4, 22.0, -52.25
    L, a = math.hypot(tx - ax, ty - ay), math.degrees(math.atan2(ty - ay, tx - ax))
    b.part('rbox', (L, 1.8, 1.8), ((ax + tx) / 2, -z, (ay + ty) / 2), STEEL, r, rot=(0, -a, 0), r2=0.06)
    for k in range(1, int(L / 2.0)):
        t = k * 2.0 / L
        b.part('box', (0.14, 1.86, 1.86), (ax + (tx - ax) * t, -z, ay + (ty - ay) * t), '#6a7080', r, rot=(0, -a, 0))
    b.part('box', (L - 1, 1.84, 0.4), ((ax + tx) / 2, -z, (ay + ty) / 2 + 0.3), WIN, r, rot=(0, -a, 0))
    return r


def quai_ouest(b):
    r = b.piv('prh_quai_ouest')
    # entrepôt en brique du quai de départ : étage au-dessus du mur du jeu, toit en ardoise, portes de chargement
    bx(b, r, -16.0, -7.0, 8.5, -25.6, 0.0, 6.0, BRICK)
    bx(b, r, -16.0, -5.95, 8.5, -25.6, 6.0, 8.0, BRICK, 0.01)
    bx(b, r, -16.2, -5.8, 8.7, -25.8, 8.0, 8.3, CONC_L)
    b.part('gable', (10.6, 34.6, 3.2), (-10.9, 8.55, 9.9), SLATE, r)
    for k in range(9):
        z = 6.5 - k * 3.6
        bx(b, r, -5.95, -5.84, z, z - 1.4, 6.5, 7.6, WIN)
    for z in (3.0, -15.0, -21.0):
        bx(b, r, -5.95, -5.86, z + 1.2, z - 1.2, 0.0, 3.2, '#8a6438')                           # portes de chargement
        bx(b, r, -5.95, -5.8, z + 1.4, z - 1.4, 3.2, 3.5, CONC_L)
        bx(b, r, -5.86, -5.8, z + 0.04, z - 0.04, 0.0, 3.2, '#5a4028')
    for z in (-2.0, -11.6):
        bx(b, r, -5.95, -5.86, z + 0.8, z - 0.8, 4.0, 5.0, WIN)
    # fond du bassin au sud : mur de quai sur l'eau, garde-corps sur toute la largeur
    bx(b, r, 4.0, 15.0, 8.0, 9.0, -0.8, 0.3, CONC)
    railing(b, r, (-6.0, 8.6), (26.0, 8.6), col=STEEL)
    # derrière le mur ouest du canal : terre-plein et rails des grues, hangar bas
    bx(b, r, -26.0, -13.0, -54.0, -95.0, -0.02, 0.0, CONC)
    bx(b, r, -34.0, -24.0, -58.0, -92.0, 0.0, 6.5, BRICK_D)
    for z in (-62.0, -70.0, -78.0, -86.0):
        b.part('prism', (10.4, 8.0, 2.4), (-29.0, -z, 7.7), SLATE, r)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


def overview_camera(sc, frame_px, center, yaw, ppu, dist=160):
    """Caméra orthographique de planche sur un point quelconque (pièces modélisées à leur place dans le jeu)."""
    cd = bpy.data.cameras.new("s3k_cam"); cd.type = 'ORTHO'; cd.ortho_scale = frame_px / ppu; cd.clip_end = 600
    cam = bpy.data.objects.new("s3k_cam", cd); sc.collection.objects.link(cam)
    cam.rotation_euler = (math.radians(58), 0, math.radians(yaw))
    d = Vector((0, 0, -1)); d.rotate(cam.rotation_euler)
    cam.location = Vector(center) - d * dist
    sc.camera = cam


def murs_du_jeu(b):
    """Planche seulement : les murs (6 m), les sols et l'eau que le jeu pose lui-même, pour voir les pièces en place."""
    r = b.piv('jeu')
    for x0, x1, z0, z1 in ((-7, -6, -26, -50), (4, 5, -26, -50), (-7, -2, -50, -51), (0, 5, -50, -54), (-3, -2, -51, -54)):
        bx(b, r, x0, x1, z0, z1, 0.0, 6.0, '#ccb088')
    for x0, x1, z0, z1 in ((-7, -6, 8, -26), (-13, -2, -53, -54)):
        bx(b, r, x0, x1, z0, z1, 0.0, 6.0, BRICK)
    for x0, x1, z0, z1 in ((-6, 4, 8, -26), (15, 26, 8, -54), (-12, 26, -54, -64)):
        bx(b, r, x0, x1, z0, z1, -0.05, 0.0, '#c9c3b6')
    bx(b, r, 4, 15, 8, -26, -0.85, -0.8, '#4a86b4'); bx(b, r, 5, 15, -26, -54, -0.85, -0.8, '#4a86b4')


if __name__ == "__main__":
    sc = scene("S3K_port_quais", 1600, 1100)
    b = B(sc)
    moulin(b); entrepots(b); quai_ouest(b); murs_du_jeu(b)
    overview_camera(sc, 1600, (14, 26, 6), yaw=-35, ppu=12.5)
    p = os.path.join(SHEET_DIR, "port_quais.png"); render_to(sc, p)
    print({"renders": [p]})
