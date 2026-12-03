# Port du Rhin, 2026 (niveau 4) : objets du port posés un par un par le layout (props et objets tirés au grappin).
#  - conteneur 4 x 2,4 x 2,6 (4 couleurs) : tôle nervurée, portes à crémones au bout +x (aussi les piles du dédale) ;
#  - pile de pancartes VENDU (3 x 3,2) et caisse de marinier (2 x 2) : à tirer au gaffe-grappin ;
#  - passerelle levante (3 x 20, deux tabliers sur pivots 'deckS' / 'deckN', levés à l'export, baissés par le jeu) ;
#  - bitte d'amarrage avec son pneu-défense (côté eau = -x), pieu d'amarrage (sous les anneaux des quais).
# Péniches et grues : port_engins.py.
# 2026 = réaliste : aucune marque réelle ; seul BlingCo (inventé) a ses couleurs. Style toon. Repère : origine au sol,
# au centre ; Blender x = jeu x, Blender y = -jeu z (rotY 0).
#   planche : blender -b --factory-startup --python tools/blender/port_objets.py  -> tools/blender/out/port_objets.png
#   export  : node tools/blender/build_all.mjs port_objets
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
WOOD, WOOD_D, STEEL, NAVY, GOLD, YEL = '#b88a54', '#8a6438', '#8a90a6', '#2c3348', '#ffc040', '#f2b630'
WHITE, RED, HULL, IRON, TYRE, GREEN = '#f2f2ec', '#d8202a', '#2a2e3c', '#3a3c48', '#26282f', '#3a7a4a'
CONC = '#bdb7aa'
SATIN = ('#1f58e0', '#f3f5f9')


class B(B):
    def part(self, kind, size, loc, col, parent=None, rot=(0, 0, 0), seg=8, r2=0.0, smooth=False):
        return super().part(kind, size, loc, col, parent, rot, seg, r2 or (0.12 if kind == 'rbox' else 0.0), smooth)


def conteneur(b, col):
    """Conteneur 4 x 2,4 x 2,6, long côté le long de x ; portes au bout +x."""
    r = b.piv('conteneur'); d = dk(col, 0.78)
    b.part('rbox', (4.0, 2.4, 2.6), (0, 0, 1.3), col, r, r2=0.04)
    for k in range(9):                                                                         # nervures des grands côtés
        for s in (-1, 1):
            b.part('box', (0.16, 0.06, 2.25), (-1.6 + k * 0.4, s * 1.21, 1.3), d, r)
    for y in (-0.6, 0.0, 0.6):
        b.part('box', (0.06, 0.18, 2.25), (-2.01, y, 1.3), d, r)                               # fond nervuré
    b.part('box', (0.05, 2.2, 2.35), (2.0, 0, 1.3), d, r)                                       # portes
    for y in (-0.8, -0.35, 0.35, 0.8):
        b.part('cyl', (0.06, 0.06, 2.3), (2.06, y, 1.3), '#d6d8e0', r, seg=6)                   # crémones
        b.part('box', (0.06, 0.08, 0.32), (2.08, y + 0.08, 1.0), '#d6d8e0', r)
    for x in (-1.92, 1.92):
        for y in (-1.12, 1.12):
            for z in (0.12, 2.48):
                b.part('box', (0.2, 0.2, 0.22), (x, y, z), IRON, r)                             # coins moulés
    b.part('box', (1.6, 0.03, 0.3), (-0.8, -1.25, 2.15), '#f4f2ea', r)                         # marquage au pochoir
    b.part('box', (0.6, 0.03, 0.3), (1.2, -1.25, 2.15), '#f4f2ea', r)
    return r


def conteneur_bleu(b): return conteneur(b, '#2a6aa0')
def conteneur_rouge(b): return conteneur(b, '#c0462e')
def conteneur_vert(b): return conteneur(b, '#3a8a5a')
def conteneur_jaune(b): return conteneur(b, '#e0a830')


def pancarte(b, p, loc, rot, s=1.0):
    """Pancarte VENDU : panneau blanc, bandeau rouge, piquet."""
    c = b.piv('pancarte', loc, p); c.rotation_euler = [math.radians(a) for a in rot]
    b.part('rbox', (1.2 * s, 0.06, 0.8 * s), (0, 0, 0), WHITE, c, r2=0.2)
    b.part('box', (1.0 * s, 0.08, 0.28 * s), (0, 0, 0.05), RED, c)
    b.part('box', (0.07, 0.07, 1.0 * s), (0, 0.06, -0.7 * s), WOOD, c)


def pile_vendu(b):
    """Pile de pancartes VENDU sur deux palettes (3 x 3,2 x 2,4), sanglée, une grande pancarte plantée au sommet."""
    r = b.piv('pile_vendu')
    for y in (-0.8, 0.8):
        b.part('rbox', (2.8, 1.5, 0.16), (0, y, 0.08), WOOD_D, r, r2=0.2)                       # palettes
    for i in range(7):                                                                          # panneaux empilés en vrac
        a = (i * 37) % 30 - 15
        pancarte(b, r, (0.2 * ((i % 3) - 1), 0.3 * ((i % 2) * 2 - 1), 0.45 + i * 0.24), (88, 0, a), 1.9)
    for i, (x, y, a) in enumerate(((-1.3, -1.2, -12), (1.3, 1.1, 14), (-1.25, 1.3, 8))):
        pancarte(b, r, (x, y, 1.0), (-10 if i % 2 else 10, 0, 90 + a), 1.3)                     # pancartes appuyées
    for x in (-0.7, 0.7):
        b.part('box', (0.08, 3.0, 0.08), (x, 0, 2.18), NAVY, r)                                 # sangles
    pancarte(b, r, (0.2, 0, 2.95), (0, 0, 8), 1.4)                                               # pancarte plantée
    return r


def caisse(b):
    """Caisse de marinier en bois (2 x 2 x 1,8) : planches, cornières, glène de cordage, bouée."""
    r = b.piv('caisse')
    b.part('rbox', (2.0, 2.0, 1.8), (0, 0, 0.9), WOOD, r, r2=0.06)
    for z in (0.35, 0.8, 1.25):
        for s in (-1, 1):
            b.part('box', (2.02, 0.04, 0.05), (0, s * 1.0, z), WOOD_D, r)
            b.part('box', (0.04, 2.02, 0.05), (s * 1.0, 0, z), WOOD_D, r)
    for x in (-0.95, 0.95):
        for y in (-0.95, 0.95):
            b.part('box', (0.16, 0.16, 1.82), (x, y, 0.9), IRON, r)                             # cornières
    b.part('cyl', (1.0, 1.0, 0.16), (0.1, 0.1, 1.88), '#d8c08a', r, seg=12)                      # glène de cordage
    b.part('cyl', (0.45, 0.45, 0.18), (0.1, 0.1, 1.89), '#a8905a', r, seg=10)
    b.part('cyl', (0.9, 0.9, 0.14), (0, -1.05, 1.0), '#f05a28', r, rot=(90, 0, 0), seg=14)       # bouée
    b.part('cyl', (0.45, 0.45, 0.16), (0, -1.06, 1.0), WOOD_D, r, rot=(90, 0, 0), seg=10)
    for a in (45, 135, 225, 315):                                                              # bandes blanches
        b.part('box', (0.22, 0.17, 0.14), (0.34 * math.cos(math.radians(a)), -1.08, 1.0 + 0.34 * math.sin(math.radians(a))),
               WHITE, r, rot=(0, -a, 0))
    return r


def passerelle(b):
    """Passerelle levante (3 x 20) : deux tabliers de 10 m sur pivots 'deckS' (bout sud, jeu z +10) et 'deckN',
    levés à 70° ; le jeu les baisse (rotation.x -> 0). Culées en béton, poteaux de manœuvre aux charnières."""
    r = b.piv('passerelle')
    for s, name in ((-1, 'deckS'), (1, 'deckN')):
        for x in (-1.9, 1.9):
            b.part('rbox', (0.5, 0.5, 2.2), (x, s * 10.1, 1.1), YEL, r, r2=0.2)                 # poteaux de manœuvre
            b.part('rbox', (0.6, 0.6, 0.3), (x, s * 10.1, 2.25), IRON, r, r2=0.3)
        b.part('rbox', (4.2, 1.2, 1.4), (0, s * 10.6, -0.7), CONC, r, r2=0.1)                    # culée
        p = b.piv(name, (0, s * 10, 0), r)
        p.rotation_euler = (math.radians(-70 * s), 0, 0)
        y0 = -s * 4.97                                                                           # milieu du tablier
        b.part('rbox', (3.0, 9.94, 0.22), (0, y0, -0.09), '#a77b4c', p, r2=0.1)                 # platelage
        for k in range(7):
            b.part('box', (3.0, 0.05, 0.02), (0, -s * (0.7 + k * 1.4), 0.025), WOOD_D, p)
        for x in (-1.5, 1.5):
            b.part('box', (0.16, 9.94, 0.6), (x, y0, -0.3), STEEL, p)                            # poutres de rive
            b.part('box', (0.08, 9.94, 0.08), (x, y0, 1.05), YEL, p)                             # main courante
            b.part('box', (0.05, 9.94, 0.05), (x, y0, 0.55), YEL, p)
            for k in range(8):
                b.part('box', (0.07, 0.07, 1.05), (x, -s * (0.3 + k * 1.33), 0.52), YEL, p)
        for k in range(4):                                                                       # bout du tablier rayé
            b.part('box', (0.75, 0.06, 0.3), (-1.125 + k * 0.75, -s * 9.94, 0.0), RED if k % 2 else WHITE, p)
    return r


def bitte(b):
    """Bitte d'amarrage en fonte et pneu-défense pendu côté eau (-x), sur la face du quai."""
    r = b.piv('bitte')
    b.part('cyl', (0.5, 0.5, 0.55), (0, 0, 0.28), NAVY, r, seg=10)
    b.part('cyl', (0.7, 0.7, 0.14), (0, 0, 0.6), NAVY, r, seg=10)
    b.part('cyl', (0.8, 0.8, 0.28), (-0.62, 0, -0.42), TYRE, r, rot=(0, 90, 0), seg=12)          # pneu
    b.part('cyl', (0.36, 0.36, 0.3), (-0.62, 0, -0.42), '#16171c', r, rot=(0, 90, 0), seg=8)
    b.part('cyl', (0.04, 0.04, 0.85), (-0.3, 0, 0.05), '#d8c08a', r, rot=(0, -40, 0), seg=4)    # cordage
    return r


def pieu(b):
    """Pieu d'amarrage (trois pieux de bois cerclés), sous les anneaux des quais (1,45 m)."""
    r = b.piv('pieu')
    for a in (90, 210, 330):
        x, y = 0.2 * math.cos(math.radians(a)), 0.2 * math.sin(math.radians(a))
        b.part('cyl', (0.32, 0.32, 1.45), (x, y, 0.72), '#7a5a3a', r, seg=8)
        b.part('cyl', (0.34, 0.34, 0.06), (x, y, 1.44), '#5a4028', r, seg=8)
    for z in (0.5, 1.15):
        b.part('cyl', (0.78, 0.78, 0.1), (0, 0, z), IRON, r, seg=12)                              # cerclages
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


if __name__ == "__main__":
    sc = scene("S3K_port_objets", 1600, 900)
    win = bpy.context.window; prev = win.scene; win.scene = sc
    try:
        bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
    finally:
        win.scene = prev
    for o in sc.collection.all_objects:
        if o.parent is None and o.type == 'EMPTY':
            o.location = (-3.0, 2.5, 0)
    b = B(sc)
    for i, fn in enumerate((conteneur_bleu, conteneur_rouge, conteneur_vert, conteneur_jaune)):
        fn(b).location = (-13 + (i % 2) * 4.6, 6 - (i // 2) * 3.2, 0)
    pile_vendu(b).location = (-3, 6, 0)
    caisse(b).location = (0.5, 6.5, 0)
    bitte(b).location = (2.6, 8, 0); pieu(b).location = (4, 8, 0)
    passerelle(b).location = (10, 4, 0)
    sprite_camera(sc, 1600, 3.0, yaw=-28, ppu=36)
    p = os.path.join(SHEET_DIR, "port_objets.png"); render_to(sc, p)
    print({"renders": [p]})
