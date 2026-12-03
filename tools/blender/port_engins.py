# Port du Rhin, 2026 (niveau 4) : les engins du port, posés un par un par le layout (props).
#  - péniche du canal (12 x 6,4, pont de 6 x 6 au milieu, le jeu y pose son plancher), timonerie à +x ;
#  - péniche des mariniers (20 x 4,8), habitée : jardinières, vélo, corde à linge, fanion bleu et blanc au mât (ils sont
#    de la résistance) ; le mât porte l'anneau du grappin ;
#  - grue portuaire à flèche sur portique (portée 10 ou 16 m), crochet au bout de la flèche (l'anneau y pend).
# 2026 = réaliste : aucune marque réelle. Style toon. Repère : origine au sol, au centre ; Blender x = jeu x, y = -jeu z.
#   planche : blender -b --factory-startup --python tools/blender/port_engins.py  -> tools/blender/out/port_engins.png
#   export  : node tools/blender/build_all.mjs port_engins
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *
sys.path.insert(0, os.path.join(ROOT3, "tools", "blender"))
from port_objets import B, WOOD_D, NAVY, YEL, WHITE, RED, HULL, IRON, GREEN, CONC, SATIN

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")


def cabine(b, p, x, w, l, col, roof=GREEN):
    """Timonerie de péniche (logement + poste de pilotage), centrée en x, largeur w (y), longueur l (x)."""
    b.part('rbox', (l, w, 1.7), (x, 0, 0.85), col, p, r2=0.1)
    b.part('box', (l + 0.04, w + 0.04, 0.45), (x, 0, 1.15), '#35507a', p)                       # bandeau vitré
    b.part('rbox', (l + 0.3, w + 0.3, 0.18), (x, 0, 1.78), roof, p, r2=0.3)
    b.part('rbox', (1.5, w * 0.55, 1.1), (x + l / 2 - 0.9, 0, 2.4), col, p, r2=0.12)           # poste de pilotage
    b.part('box', (1.54, w * 0.55 + 0.04, 0.5), (x + l / 2 - 0.9, 0, 2.55), '#35507a', p)
    b.part('rbox', (1.8, w * 0.65, 0.14), (x + l / 2 - 0.9, 0, 3.0), roof, p, r2=0.3)
    b.part('cyl', (0.3, 0.3, 1.4), (x - l / 2 + 0.5, w / 2 - 0.5, 2.4), IRON, p, seg=8)         # cheminée
    b.part('cyl', (0.32, 0.32, 0.2), (x - l / 2 + 0.5, w / 2 - 0.5, 2.9), RED, p, seg=8)


def coque(b, p, l, w, deck):
    """Coque noire à liston rouge (longueur l en x, largeur w), pont de `deck` m laissé libre au milieu, gaillard à l'avant (-x)."""
    b.part('rbox', (l, w, 1.5), (0, 0, -0.75), HULL, p, r2=0.08)
    b.part('rbox', (l + 0.1, w + 0.1, 0.22), (0, 0, -0.62), '#a83a30', p, r2=0.3)               # liston
    for s in (-1, 1):
        b.part('rbox', (l, 0.22, 0.34), (0, s * (w / 2 - 0.11), 0.17), HULL, p, r2=0.3)        # bastingage
    fore = (l - deck) / 2
    b.part('rbox', (fore, w, 0.95), (-l / 2 + fore / 2, 0, 0.47), HULL, p, r2=0.1)               # gaillard d'avant
    b.part('cyl', (0.6, 0.6, 0.9), (-l / 2 + fore / 2, 0, 1.1), IRON, p, rot=(90, 0, 0), seg=10)  # guindeau
    b.part('box', (0.9, 0.06, 0.4), (-l / 2 + 0.6, -w / 2 - 0.02, 0.0), WHITE, p)                # plaque d'immatriculation
    return fore


def peniche(b):
    """Péniche du canal (12 x 6,4) : pont de chargement de 6 x 6 au milieu (le jeu y pose son plancher), timonerie à +x."""
    r = b.piv('peniche')
    coque(b, r, 12.0, 6.4, 6.0)
    cabine(b, r, 4.6, 5.6, 2.6, WHITE)
    b.part('cyl', (0.8, 0.8, 0.14), (3.25, -2.85, 0.9), '#f05a28', r, rot=(90, 0, 0), seg=12)    # bouée
    return r


def peniche_m(b):
    """Péniche des mariniers (20 x 4,8), habitée : pont libre de 14 m, mât (anneau du grappin à x -3), fanion bleu
    et blanc (ils sont de la résistance), jardinières, vélo, corde à linge."""
    r = b.piv('peniche_m')
    coque(b, r, 20.0, 4.8, 14.0)
    cabine(b, r, 8.5, 4.4, 3.0, '#f6f0dc', roof='#2f6f9a')
    b.part('cyl', (0.38, 0.38, 4.8), (-3, 0, 2.4), WOOD_D, r, seg=8)                              # mât
    b.part('box', (0.9, 0.04, 0.3), (-2.55, 0, 4.45), SATIN[0], r)                                # fanion
    b.part('box', (0.6, 0.05, 0.3), (-2.4, 0, 4.15), SATIN[1], r)
    for x in range(-6, 7, 2):                                                                     # jardinières sur le bastingage
        s = 1 if (x // 2) % 2 else -1
        b.part('rbox', (0.8, 0.3, 0.3), (x, s * 2.2, 0.5), '#c9874a', r, r2=0.3)
        b.part('sph', (0.7, 0.35, 0.35), (x, s * 2.2, 0.75), ('#e0303a', '#ffcc22', '#66c457')[(x + 6) // 2 % 3], r, seg=6)
    b.part('cyl', (0.05, 0.05, 10.0), (2.0, 0, 2.7), '#d8c08a', r, rot=(0, 90, 0), seg=4)       # corde à linge (mât -> cabine)
    for k, c in enumerate(('#e05a5a', SATIN[0], '#f6f6f6', SATIN[1])):
        b.part('box', (0.5, 0.03, 0.5), (0.4 + k * 1.3, 0, 2.42), c, r)
    for x in (7.0, 8.2):                                                                          # vélo sur le toit
        b.part('cyl', (0.7, 0.7, 0.06), (x, -1.4, 2.25), IRON, r, rot=(90, 0, 0), seg=10)
    b.part('box', (1.2, 0.06, 0.06), (7.6, -1.4, 2.45), '#e0303a', r)
    return r


def grue(b, reach):
    """Grue portuaire à flèche sur portique (rails le long de y) ; crochet au bout de la flèche, à `reach` m en +x, à 4 m."""
    r = b.piv('grue'); dark = '#c8901a'
    for x in (-2, 2):
        b.part('box', (0.3, 12.0, 0.2), (x, 0, 0.1), IRON, r)                                    # rails
        for y in (-2, 2):
            b.part('rbox', (0.6, 0.6, 6.0), (x, y, 3.0), YEL, r, r2=0.15)                       # pieds du portique
            b.part('rbox', (0.9, 1.2, 0.6), (x, y, 0.4), IRON, r, r2=0.2)                       # bogies
    for z in (2.5, 5.7):
        for x in (-2, 2):
            b.part('box', (0.3, 4.3, 0.3), (x, 0, z), dark, r)
        for y in (-2, 2):
            b.part('box', (4.3, 0.3, 0.3), (0, y, z), dark, r)
    b.part('cyl', (3.8, 3.8, 0.6), (0, 0, 6.3), IRON, r, seg=16)                                  # couronne
    b.part('rbox', (4.2, 3.0, 2.6), (-0.8, 0, 7.9), YEL, r, r2=0.08)                              # salle des machines
    b.part('rbox', (1.4, 1.2, 1.4), (1.6, -1.0, 7.6), YEL, r, r2=0.12)                            # cabine
    b.part('box', (0.06, 1.0, 0.7), (2.31, -1.0, 7.8), '#35507a', r)
    b.part('rbox', (1.6, 3.0, 1.6), (-3.4, 0, 7.6), CONC, r, r2=0.08)                             # contrepoids
    for y in (-0.9, 0.9):
        b.part('box', (0.3, 0.3, 5.2), (-0.8, y * 0.8, 11.4), dark, r, rot=(y * 8, -12, 0))     # chevalet
    ax, az, tx, tz = 1.0, 8.6, reach, 15.5
    L, a = math.hypot(tx - ax, tz - az), math.degrees(math.atan2(tz - az, tx - ax))
    mx, mz = (ax + tx) / 2, (az + tz) / 2
    b.part('rbox', (L, 0.7, 0.7), (mx, 0, mz), YEL, r, rot=(0, -a, 0), r2=0.12)                   # flèche
    for k in range(1, int(L / 1.6)):
        t = k * 1.6 / L
        b.part('box', (0.08, 0.74, 0.74), (ax + (tx - ax) * t, 0, az + (tz - az) * t), dark, r, rot=(0, -a, 0))
    hx, hz = -0.4, 14.0
    L2, a2 = math.hypot(tx - hx, tz - hz), math.degrees(math.atan2(tz - hz, tx - hx))
    b.part('cyl', (0.06, 0.06, L2), ((hx + tx) / 2, 0, (hz + tz) / 2), IRON, r, rot=(0, 90 - a2, 0), seg=4)  # hauban
    b.part('cyl', (0.06, 0.06, tz - 4.4), (tx, 0, (tz + 4.4) / 2), IRON, r, seg=4)               # câble
    b.part('rbox', (0.5, 0.5, 0.6), (tx, 0, 4.4), YEL, r, r2=0.2)                                 # moufle
    b.part('box', (0.52, 0.52, 0.12), (tx, 0, 4.35), IRON, r)
    return r


def grue_courte(b): return grue(b, 10.0)
def grue_longue(b): return grue(b, 16.0)



def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


if __name__ == "__main__":
    sc = scene("S3K_port_engins", 1600, 900)
    win = bpy.context.window; prev = win.scene; win.scene = sc
    try:
        bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
    finally:
        win.scene = prev
    for o in sc.collection.all_objects:
        if o.parent is None and o.type == 'EMPTY':
            o.location = (-4.0, -2.0, 0)
    b = B(sc)
    peniche(b).location = (-12, 2, 0)
    peniche_m(b).location = (-12, -9, 0)
    grue_longue(b).location = (2, 2, 0)
    sprite_camera(sc, 1600, 4.0, yaw=-28, ppu=28)
    p = os.path.join(SHEET_DIR, "port_engins.png"); render_to(sc, p)
    print({"renders": [p]})
