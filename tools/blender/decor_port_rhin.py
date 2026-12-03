# Décor Port du Rhin 2026 (niveau 3, le Promoteur) d'après la photo de Maxime : ancien moulin-entrepôt en pierre
# (tour carrée à toit pyramidal, grandes arcades), silos béton, bâtiment en bardage rouge à bande jaune, grue jaune,
# convoyeurs, quai de béton et bassin. BlingCo : bâche « LOFTS », préfabriqués empilés, palissade de chantier.
# Style toon (02/12/2026) : mêmes repères et même emprise (30 x 21 x 15), volumes arrondis, aplats francs au lieu des
# motifs pixel (pierre : chaînages d'angle et encadrements clairs ; eau : reflets en bandes), bittes et défenses au quai.
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\decor_port_rhin.py", encoding="utf-8").read())
# Export : blender -b --factory-startup -P tools/blender/decor_kit.py -- decor_port_rhin port:decor_port_rhin
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
STONE, STONE_L, STONE_D, ROOF = '#c2a67c', '#e2d0aa', '#9c8260', '#7a3e2e'
CONC, CONC_L, SILO, RED, YEL, GOLD = '#a29e94', '#c4c0b4', '#d8d4c8', '#b8242e', '#f6c41e', '#ffc040'
WIN, NAVY, WATER, WATER_L, STEEL = '#2a2846', '#232a48', '#2e6a8c', '#6ab0cc', '#8a90a6'


def blk(b, size, loc, col, parent, r=0.08, rot=(0, 0, 0)):
    """Volume de décor : boîte aux arêtes arrondies (arrondi relatif r, faible pour les grands volumes) ;
    r=0 : boîte simple (petits détails, fichier plus léger)."""
    return b.part('rbox' if r else 'box', size, loc, col, parent, rot=rot, r2=r)


def window(b, parent, x, y, z, w, h, frame=STONE_L):
    """Fenêtre de face (-Y) : encadrement clair marqué + vitre sombre."""
    blk(b, (w + 0.24, 0.12, h + 0.24), (x, y, z), frame, parent, r=0.2)
    blk(b, (w, 0.16, h), (x, y - 0.01, z), WIN, parent, r=0)


def quoins(b, parent, xs, y, z0, z1, side=0.5):
    """Chaînages d'angle : pierres claires alternées le long des arêtes verticales."""
    n = int((z1 - z0) / 0.9)
    for x in xs:
        for i in range(n):
            w = side * (1.3 if i % 2 else 0.8)
            blk(b, (w, side * 0.8, 0.4), (x - math.copysign(w / 2 - 0.12, x), y, z0 + 0.45 + i * 0.9), STONE_L, parent, r=0)


def port(b):
    r = b.piv('port_rhin')
    # bassin : eau en aplat + reflets en bandes ; quai de béton (margelle, échelles, bittes, défenses)
    blk(b, (30, 8, 0.1), (0, -7, -1.0), WATER, r, r=0.2)
    for x, y, w in ((-11, -5, 3.0), (-4, -8.5, 4.0), (3, -6, 2.5), (9, -9, 3.5), (-8, -10, 2.0), (12, -4.5, 2.0)):
        blk(b, (w, 0.22, 0.04), (x, y, -0.93), WATER_L, r, r=0)
    blk(b, (30, 1.2, 1.4), (0, -2.6, -0.3), CONC, r, r=0.06)
    blk(b, (30, 1.36, 0.2), (0, -2.62, 0.42), CONC_L, r, r=0.25)                                  # margelle
    for x in range(-14, 15, 3):
        for dx in (-0.16, 0.16):
            blk(b, (0.08, 0.1, 1.3), (x + dx, -3.24, -0.35), NAVY, r, r=0)                         # échelles de quai
        for z in (-0.8, -0.4, 0.0):
            blk(b, (0.36, 0.08, 0.06), (x, -3.24, z), NAVY, r, r=0)
    for x in range(-13, 14, 4):
        b.part('cyl', (0.36, 0.36, 0.4), (x + 1.5, -2.5, 0.72), NAVY, r)                              # bittes d'amarrage
        b.part('cyl', (0.5, 0.5, 0.12), (x + 1.5, -2.5, 0.94), NAVY, r)
        b.part('cyl', (0.7, 0.7, 0.3), (x + 0.5, -3.28, -0.5), '#3a3450', r, rot=(90, 0, 0))     # pneus-défenses
    blk(b, (30, 12, 0.1), (0, 4, 0.4), '#8e887c', r, r=0.2)                                     # terre-plein
    # moulin : tour carrée (toit pyramidal, chaînages, hautes fenêtres, grande arcade)
    m = b.piv('moulin', (-7, 3, 0.45), r)
    blk(b, (3.2, 3.2, 9), (0, 0, 4.5), STONE, m, r=0.05)
    quoins(b, m, (-1.6, 1.6), -1.45, 0.0, 8.6)
    b.part('cone', (4.6, 4.6, 1.6), (0, 0, 9.95), ROOF, m, seg=4, rot=(0, 0, 45))
    blk(b, (3.6, 3.6, 0.36), (0, 0, 9.05), STONE_L, m, r=0.25)                                   # corniche
    for x in (-0.7, 0.7):
        window(b, m, x, -1.62, 2.5, 0.42, 1.0)                                                     # hautes fenêtres
        window(b, m, x, -1.62, 8.1, 0.42, 0.6)
    b.part('cyl', (1.56, 1.56, 0.12), (0, -1.6, 6.8), STONE_L, m, rot=(90, 0, 0))               # grande arcade cintrée
    window(b, m, 0, -1.62, 5.6, 1.3, 2.4)
    b.part('cyl', (1.3, 1.3, 0.16), (0, -1.63, 6.8), WIN, m, rot=(90, 0, 0))
    # nef à arcades aveugles (cintres ronds)
    nef = b.piv('nef', (-1.5, 3.2, 0.45), r)
    blk(b, (9, 4.5, 6.5), (0, 0, 3.25), STONE, nef, r=0.05)
    quoins(b, nef, (4.5,), -2.1, 0.0, 6.3)
    b.part('prism', (9.3, 4.9, 1.1), (0, 0, 7.05), ROOF, nef)
    blk(b, (9.3, 4.8, 0.3), (0, 0, 6.5), STONE_L, nef, r=0.25)                                    # corniche
    for i in range(-4, 5):
        blk(b, (0.72, 0.1, 2.0), (i * 0.95, -2.27, 3.85), STONE_D, nef, r=0)
        b.part('cyl', (0.72, 0.72, 0.1), (i * 0.95, -2.27, 4.85), STONE_D, nef, rot=(90, 0, 0))
    # silos (bagues de béton) + gaine d'escalier + bâtiment en bardage rouge à bande jaune
    for x in (6.5, 8.0, 9.5, 11.0):
        b.part('cyl', (1.5, 1.5, 12), (x, 4.2, 6.4), SILO, r)
        for z in (3.0, 7.0, 11.0):
            b.part('cyl', (1.56, 1.56, 0.14), (x, 4.2, z), CONC_L, r)
        b.part('cyl', (1.6, 1.6, 0.3), (x, 4.2, 12.5), CONC, r)
    blk(b, (0.34, 0.34, 13.5), (5.6, 3.2, 7.2), '#6a6a80', r, r=0.2)                              # gaine d'escalier
    blk(b, (3.2, 3.0, 5.5), (4.2, 2.0, 3.2), RED, r, r=0.05)
    for x in (3.0, 3.6, 4.2):
        blk(b, (0.1, 3.04, 5.3), (x, 2.0, 3.2), '#9a1c26', r, r=0)                              # nervures du bardage
    blk(b, (0.34, 0.1, 5.5), (4.9, 0.48, 3.2), YEL, r, r=0.2)                                     # bande jaune
    blk(b, (3.4, 3.2, 0.24), (4.2, 2.0, 6.0), '#e8e4dc', r, r=0.25)                               # acrotère
    # bloc béton central (fenêtres en bande), convoyeurs couverts, grue jaune
    blk(b, (4.5, 4.0, 4.2), (1.6, 1.5, 2.55), CONC, r, r=0.05)
    for x in (0.3, 1.6, 2.9):
        blk(b, (0.9, 0.14, 0.7), (x, -0.5, 3.4), WIN, r, r=0)
    blk(b, (10, 0.7, 0.6), (-1.5, 1.2, 6.4), '#8a8ea2', r, rot=(0, 8, 0), r=0.15)                  # convoyeur
    blk(b, (10.1, 0.76, 0.12), (-1.5, 1.2, 6.72), '#5a5e74', r, rot=(0, 8, 0), r=0.3)
    blk(b, (6, 0.6, 0.5), (5.5, 1.0, 6.0), '#8a8ea2', r, r=0.15)
    blk(b, (6.1, 0.66, 0.12), (5.5, 1.0, 6.28), '#5a5e74', r, r=0.3)
    gr = b.piv('grue', (0.6, -0.8, 0.45), r)
    blk(b, (1.0, 1.0, 3.8), (0, 0, 1.9), YEL, gr, r=0.1)
    for z in (0.6, 1.5, 2.4, 3.3):
        blk(b, (1.06, 1.06, 0.12), (0, 0, z), '#d89a10', gr, r=0)                               # entretoises
    blk(b, (1.3, 1.1, 0.9), (0.1, 0, 4.2), YEL, gr, r=0.15)                                       # cabine
    blk(b, (0.2, 0.8, 0.5), (0.72, 0, 4.25), WIN, gr, r=0.2)
    blk(b, (0.32, 0.32, 4.5), (1.4, 0, 4.6), YEL, gr, rot=(0, 35, 0), r=0.2)                    # flèche
    b.part('cyl', (0.05, 0.05, 2.6), (2.7, 0, 5.2), NAVY, gr)                                      # câble
    blk(b, (0.24, 0.24, 0.22), (2.7, 0, 3.85), '#e0303a', gr, r=0.3)                              # crochet
    # tags sur les soubassements (culture populaire du port) : taches de couleur arrondies
    for x, y, c in ((-8.2, 1.33, '#ff4fa3'), (-5.0, 0.89, '#38f2ff'), (2.6, -0.56, '#ffd23f')):
        blk(b, (1.5, 0.06, 0.6), (x, y, 1.15), c, r, r=0.45)
        blk(b, (0.7, 0.07, 0.4), (x + 0.4, y - 0.005, 1.55), c, r, r=0.45)
        blk(b, (1.0, 0.08, 0.12), (x - 0.1, y - 0.01, 1.15), '#2a2238', r, r=0)
    # BlingCo / le Promoteur : bâche « LOFTS » géante, palissade de chantier, préfabriqués empilés sur le quai
    blk(b, (6.5, 0.1, 2.6), (-1.5, 0.9, 4.6), '#f6f2ea', r, r=0.15)
    blk(b, (6.0, 0.12, 0.8), (-1.5, 0.89, 5.2), GOLD, r, r=0.25)                                # « BlingCo LOFTS »
    blk(b, (6.0, 0.12, 0.5), (-1.5, 0.89, 4.2), NAVY, r, r=0.25)                                # « à partir de 9 999 €/m² »
    for x in range(-12, 13, 2):
        blk(b, (1.9, 0.1, 1.2), (x, -1.7, 1.05), '#f6f2ea' if (x // 2) % 2 else NAVY, r, r=0.15)  # palissade
        blk(b, (0.14, 0.18, 1.4), (x + 1.0, -1.7, 1.1), '#5a5e74', r, r=0)
    for x, y, z, c in ((9, -1.0, 1.05, '#f6f0e2'), (10.4, -1.0, 1.05, '#3e5286'), (9.7, -1.0, 2.25, '#b4583a')):
        blk(b, (1.2, 1.2, 1.2), (x, y, z), c, r, r=0.2)
        blk(b, (0.5, 0.1, 0.4), (x, y - 0.6, z + 0.1), '#4af0ff' if c == '#f6f0e2' else WIN, r, r=0)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


sc = scene("S3K_decor_port_rhin", 1100, 700)
port(B(sc))
sprite_camera(sc, 1100, 5.0, yaw=-15, ppu=32)
p = os.path.join(SHEET_DIR, "decor_port_rhin.png"); render_to(sc, p)
result = {"renders": [p]}
