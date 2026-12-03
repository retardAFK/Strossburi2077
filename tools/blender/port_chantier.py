# Port du Rhin, 2026 (niveau 4) : le portique à conteneurs au-dessus du dédale et le chantier « BlingCo LOFTS » (boss),
# modélisés à leur place dans le jeu (props x 0, z 0, rotY 0 ; Blender x = jeu x, Blender y = -jeu z).
#  - prh_portique : portique bleu et blanc, pieds dans les murs du dédale (x 12,5 / 26,5 ; z -64,5 / -93,5), chariot et
#    palonnier qui tient un conteneur au-dessus des piles ;
#  - prh_chantier : immeuble « BlingCo LOFTS » en construction au fond (squelette de béton, échafaudage, bâche géante,
#    derniers étages vitrés et dorés : le luxe posé sur du vide), grue à tour, palissades le long des murs du quai.
#   planche : blender -b --factory-startup --python tools/blender/port_chantier.py  -> tools/blender/out/port_chantier.png
#   export  : node tools/blender/build_all.mjs port_chantier
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *
sys.path.insert(0, os.path.join(ROOT3, "tools", "blender"))
from port_quais import bx, overview_camera

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
BLUE, BLUE_D, WHITE, ORANGE, IRON = '#2f5fae', '#22457e', '#f2f2ec', '#e0742c', '#3a3c48'
BETON, BETON_D, GLASS, GOLD, NAVY, GALVA, YEL = '#d2ccbf', '#b0aa9c', '#9fd0e8', '#ffc040', '#262a42', '#b8bcc4', '#f2b630'


def beam(b, p, a, c, s, col, w=None):
    """Poutre (épaisseur s, largeur w ou s) entre deux points (x, z, hauteur) du jeu."""
    dx, dz, dh = c[0] - a[0], -(c[1] - a[1]), c[2] - a[2]
    L = math.sqrt(dx * dx + dz * dz + dh * dh)
    yaw, pitch = math.degrees(math.atan2(dz, dx)), math.degrees(math.atan2(dh, math.hypot(dx, dz)))
    return b.part('box', (L, w or s, s), ((a[0] + c[0]) / 2, -(a[1] + c[1]) / 2, (a[2] + c[2]) / 2), col, p, rot=(0, -pitch, yaw))


def portique(b):
    r = b.piv('prh_portique')
    xs, zs = (12.5, 26.5), (-64.5, -93.5)
    for x in xs:
        for z in zs:
            bx(b, r, x - 0.45, x + 0.45, z + 0.45, z - 0.45, 0.0, 16.0, BLUE)                     # pieds
            bx(b, r, x - 0.6, x + 0.6, z + 0.9, z - 0.9, 0.0, 0.7, IRON)                          # bogies
        beam(b, r, (x, zs[0], 1.5), (x, zs[1], 14.5), 0.4, BLUE_D)                                 # contreventements
        beam(b, r, (x, zs[1], 1.5), (x, zs[0], 14.5), 0.4, BLUE_D)
        bx(b, r, x - 0.6, x + 0.6, zs[0] + 0.6, zs[1] - 0.6, 15.6, 17.4, BLUE)                    # poutres le long de z
        bx(b, r, x - 0.62, x + 0.62, zs[0] + 0.6, zs[1] - 0.6, 16.4, 16.6, WHITE)
    for z in zs:
        bx(b, r, 12.0, 27.0, z + 0.6, z - 0.6, 15.8, 17.2, BLUE)                                  # traverses
    bx(b, r, 23.6, 26.0, -64.0, -66.0, 13.2, 15.6, ORANGE, 0.1)                                   # cabine
    bx(b, r, 23.5, 26.1, -64.6, -65.6, 14.0, 15.0, '#35507a')
    # chariot, câbles, palonnier et conteneur suspendu au-dessus des piles
    bx(b, r, 16.0, 23.0, -76.4, -79.6, 17.4, 18.4, WHITE, 0.1)
    for x in (17.2, 21.8):
        for z in (-77.0, -79.0):
            b.part('cyl', (0.05, 0.05, 7.0), (x, -z, 14.0), IRON, r, seg=4)
    bx(b, r, 17.0, 22.0, -76.6, -79.4, 10.2, 10.6, YEL)
    bx(b, r, 17.5, 21.5, -76.8, -79.2, 7.6, 10.2, ORANGE, 0.02)
    for k in range(9):
        bx(b, r, 17.6 + k * 0.45, 17.75 + k * 0.45, -76.76, -79.24, 7.8, 10.0, '#b85a1e')
    return r


def tour_grue(b, p, x, z, h=30.0, jib=34.0):
    """Grue à tour jaune : mât en treillis, flèche vers -x, contre-flèche et lest, chariot au-dessus du chantier."""
    for dx in (-0.8, 0.8):
        for dz in (-0.8, 0.8):
            bx(b, p, x + dx - 0.1, x + dx + 0.1, z + dz + 0.1, z + dz - 0.1, 0.0, h, YEL)
    for k in range(int(h / 2.5)):
        y = k * 2.5
        bx(b, p, x - 0.9, x + 0.9, z + 0.9, z - 0.9, y + 1.15, y + 1.3, YEL)
        beam(b, p, (x - 0.8, z - 0.82, y), (x + 0.8, z - 0.82, y + 2.5), 0.08, '#c8901a')
        beam(b, p, (x + 0.82, z - 0.8, y), (x + 0.82, z + 0.8, y + 2.5), 0.08, '#c8901a')
    bx(b, p, x - 1.3, x + 1.3, z + 1.1, z - 1.1, h, h + 2.0, YEL, 0.1)                           # cabine et pivot
    bx(b, p, x - 1.32, x + 0.2, z + 1.12, z - 0.4, h + 0.8, h + 1.7, '#35507a')
    bx(b, p, x - jib, x, z + 0.6, z - 0.6, h + 2.0, h + 3.0, YEL)                                 # flèche
    for k in range(int(jib / 2)):
        beam(b, p, (x - k * 2, z, h + 2.0), (x - k * 2 - 2, z, h + 3.0), 0.08, '#c8901a')
    bx(b, p, x, x + 10, z + 0.6, z - 0.6, h + 2.0, h + 2.8, YEL)                                  # contre-flèche
    bx(b, p, x + 7, x + 10, z + 1.0, z - 1.0, h + 0.4, h + 2.4, BETON_D, 0.05)                   # lest
    bx(b, p, x - 0.5, x + 0.5, z + 0.5, z - 0.5, h + 3.0, h + 7.0, YEL)                           # pointe
    beam(b, p, (x, z, h + 7.0), (x - jib * 0.7, z, h + 3.0), 0.06, IRON)                          # tirants
    beam(b, p, (x, z, h + 7.0), (x + 9, z, h + 2.8), 0.06, IRON)
    tx, py = x - jib * 0.8, 23.0
    bx(b, p, tx - 0.6, tx + 0.6, z + 0.7, z - 0.7, h + 1.5, h + 2.0, IRON)                        # chariot
    b.part('cyl', (0.05, 0.05, h + 1.5 - py - 0.7), (tx, -z, (h + 1.5 + py + 0.7) / 2), IRON, p, seg=4)
    bx(b, p, tx - 1.2, tx + 1.2, z + 1.2, z - 1.2, py, py + 0.2, '#8a6438')                      # palette de préfabriqués
    for k, c in enumerate(('#f6f0e2', '#3e5286', '#b4583a')):
        bx(b, p, tx - 1.1 + k * 0.75, tx - 0.4 + k * 0.75, z + 0.4, z - 0.4, py + 0.2, py + 0.9, c, 0.15)


def chantier(b):
    r = b.piv('prh_chantier')
    bx(b, r, -16.0, 16.0, -122.5, -142.0, -0.02, 0.0, BETON_D)
    xs, zs = (-13.0, -6.5, 0.0, 6.5, 13.0), (-125.0, -132.0, -139.0)
    for k in range(6):                                                                            # dalles
        y = 0.4 + k * 3.2
        bx(b, r, -13.6, 13.6, -124.4, -139.6, y - 0.35, y, BETON, 0.02)
    for x in xs:
        for z in zs:
            bx(b, r, x - 0.25, x + 0.25, z + 0.25, z - 0.25, 0.0, 16.4, BETON_D)                  # poteaux
    for y in (10.0, 13.2):                                                                        # derniers étages vitrés, dorés
        bx(b, r, -13.4, 13.4, -124.5, -124.6, y, y + 2.85, GLASS)
        for k in range(13):
            bx(b, r, -13.0 + k * 2.17, -12.85 + k * 2.17, -124.42, -124.7, y, y + 2.85, GOLD)
    bx(b, r, -6.0, 6.0, -127.0, -137.0, 16.4, 19.2, GLASS)                                        # penthouse
    bx(b, r, -6.3, 6.3, -126.7, -137.3, 19.2, 19.6, GOLD)
    for x in range(-13, 14, 2):                                                                    # échafaudage
        for z in (-123.3, -124.1):
            bx(b, r, x - 0.05, x + 0.05, z + 0.05, z - 0.05, 0.0, 10.0, GALVA)
    for y in (0.4, 3.6, 6.8, 10.0):
        bx(b, r, -13.2, 13.2, -123.2, -124.2, y - 0.06, y, '#a77b4c')
        bx(b, r, -13.2, 13.2, -123.25, -123.35, y + 1.0, y + 1.06, GALVA)
    bx(b, r, -9.0, 9.0, -123.0, -123.1, 3.6, 9.6, '#f6f2ea')                                     # bâche « BlingCo LOFTS »
    bx(b, r, -8.4, 8.4, -122.92, -123.0, 6.6, 8.8, GOLD)
    bx(b, r, -7.0, 7.0, -122.92, -123.0, 4.4, 5.8, NAVY)
    tour_grue(b, r, 19.0, -131.0)
    for s in (-1, 1):                                                                             # palissades sur les murs du quai
        for k in range(14):
            z = -95.6 - k * 1.9
            bx(b, r, s * 13.9, s * 14.0, z, z - 1.85, 0.0, 2.4, WHITE if k % 2 else NAVY)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


if __name__ == "__main__":
    sc = scene("S3K_port_chantier", 1600, 1100)
    b = B(sc)
    portique(b); chantier(b)
    overview_camera(sc, 1600, (8, 106, 12), yaw=-30, ppu=12.5)
    p = os.path.join(SHEET_DIR, "port_chantier.png"); render_to(sc, p)
    print({"renders": [p]})
