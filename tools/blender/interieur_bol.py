# Intérieur de la Meinau, 2026 (niveau 3) : le bol du stade, calé sur le plan validé le 23/11
# (docs/designs/meinau-interieur-plan.svg, layout levels/meinau) : pelouse (lignes, buts, poteaux de corner), tribunes nord, est
# et sud en gradins bleus, toit en porte-à-faux, tunnel des joueurs au sud, panneaux LED BlingCo autour du terrain, le kop en
# tribune ouest (terrasse debout, bâches bleu et blanc, mâts à drapeaux) et le vomitoire du kop vers la coursive sud (boucle).
# 2026 = réaliste : sièges bleus des photos de Maxime (decor_meinau.py), aucun logo ni sponsor réel ; seuls les panneaux de
# BlingCo (inventé) brillent. Style toon. Repère : origine = centre de la pelouse, jeu (0, 0) ; Blender x = jeu x, y = -jeu z.
# Le sol (pelouse, béton) est dessiné par le jeu (layout floors) ; les collisions sont dans le layout (blockers).
#   planche : blender -b --factory-startup --python tools/blender/interieur_bol.py
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- interieur_bol bol:mi_bol
import importlib, sys, os, math
import bpy
from mathutils import Vector
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
BLUE, BLUE_L, WHITE, CONC, CONC_D, ROOF = '#1f58e0', '#3f86ff', '#f3f5f9', '#bab2a4', '#8e877c', '#e4e0d8'
WALL = '#c2baac'                # mur du fond des tribunes (béton clair, comme l'enceinte)
NAVY, GOLD, STEEL, RED, DARK = '#262a42', '#ffc02e', '#9aa0b0', '#d03040', '#2a2c36'
PX, PZ = 20.4, 16.8            # demi-pelouse (jeu x, jeu z)
RISE, ROWS, TOP = 1.0, 6, 9.6  # hauteur d'une rangée, nombre de rangées, haut du mur du fond (porte le toit)
VOM = (-26.4, -24.0)           # vomitoire du kop (jeu x), à travers la tribune sud-ouest


class B(B):
    def part(self, kind, size, loc, col, parent=None, rot=(0, 0, 0), seg=8, r2=0.0, smooth=False):
        return super().part(kind, size, loc, col, parent, rot, seg, r2 or (0.1 if kind == 'rbox' else 0.0), smooth)


def stand(b, p, a0, a1, y0, sign, depth, axis='x', roof=True):
    """Tribune en gradins le long de `axis` (de a0 à a1) ; la 1re rangée part de y0, elles montent dans le sens `sign`
    sur `depth` m. Mur du fond dans l'emprise (collision du layout), toit en porte-à-faux posé dessus."""
    L, c, row = a1 - a0, (a0 + a1) / 2, (depth - 0.6) / ROWS
    box = lambda l, w, h, d, z: ((l, w, h), (c, d, z)) if axis == 'x' else ((w, l, h), (d, c, z))
    for k in range(ROWS):
        top, d = 0.7 + k * RISE, y0 + sign * (k + 0.5) * row
        b.part('rbox', *box(L, row, top, d, top / 2), CONC, p)
        seat = WHITE if k == 3 else (BLUE, BLUE_L)[k % 2]                               # rangée de sièges, bord avant
        b.part('rbox', *box(L - 0.2, 0.42, 0.42, d - sign * row * 0.3, top + 0.2), seat, p)
    back = y0 + sign * (depth - 0.3)
    b.part('rbox', *box(L, 0.6, TOP, back, TOP / 2), WALL, p)
    for h, z, col in ((0.47, 1.8, BLUE), (0.28, 1.42, WHITE), (0.28, 1.14, BLUE)):      # bandeau des supporters, côté coursive
        b.part('box', *box(L - 0.1, 0.04, h, back + sign * 0.31, z), col, p)
    if roof:
        b.part('rbox', *box(L + 0.4, 6.4, 0.4, back - sign * 3.0, TOP + 0.2), ROOF, p)
        b.part('rbox', *box(L + 0.4, 0.3, 0.8, back - sign * 6.1, TOP - 0.1), BLUE, p)       # bandeau bleu du toit
        for k in range(int(L // 6)):                                                    # projecteurs sous le toit
            q = a0 + 3 + k * 6
            b.part('rbox', (1.2, 0.5, 0.35) if axis == 'x' else (0.5, 1.2, 0.35),
                   (q, back - sign * 5.6, TOP - 0.3) if axis == 'x' else (back - sign * 5.6, q, TOP - 0.3), '#fff6c8', p)


def pitch(b, p):
    W = 0.14
    for x, y, lx, ly in ((0, PZ - 0.6, 2 * PX - 1.2, W), (0, -PZ + 0.6, 2 * PX - 1.2, W), (PX - 0.6, 0, W, 2 * PZ - 1.2),
                         (-PX + 0.6, 0, W, 2 * PZ - 1.2), (0, 0, W, 2 * PZ - 1.2)):
        b.part('box', (lx, ly, 0.03), (x, y, 0.02), WHITE, p)                            # lignes de touche, médiane
    for k in range(28):                                                              # rond central
        a = 2 * math.pi * k / 28
        b.part('box', (1.05, W, 0.03), (4.5 * math.cos(a), 4.5 * math.sin(a), 0.02), WHITE, p, rot=(0, 0, math.degrees(a) + 90))
    for s in (-1, 1):                                                                # surfaces de réparation, buts
        xb = s * (PX - 0.6)
        b.part('box', (W, 13, 0.03), (xb - s * 5.5, 0, 0.02), WHITE, p)
        for y in (-6.5, 6.5):
            b.part('box', (5.5, W, 0.03), (xb - s * 2.75, y, 0.02), WHITE, p)
        b.part('rbox', (0.14, 5.0, 0.14), (xb, 0, 2.0), WHITE, p, r2=0.3)
        for y in (-2.5, 2.5):
            b.part('rbox', (0.14, 0.14, 2.0), (xb, y, 1.0), WHITE, p, r2=0.3)
            b.part('rbox', (1.4, 0.06, 0.06), (xb + s * 0.7, y, 0.06), '#d8dce6', p)
        b.part('rbox', (0.05, 5.0, 2.0), (xb + s * 1.3, 0, 1.0), '#e8ecf2', p)            # filet (fond)
        for y in (-PZ + 0.6, PZ - 0.6):                                                  # poteaux de corner
            b.part('cyl', (0.06, 0.06, 1.5), (xb, y, 0.75), WHITE, p, seg=6)
            b.part('rbox', (0.04, 0.4, 0.3), (xb, y + 0.2, 1.35), RED, p)


def led(b, p):
    """Panneaux LED BlingCo au bord de la pelouse (ouverts devant le tunnel sud, place pour l'écran géant à l'est)."""
    for x0, x1 in ((-PX + 1, -2.6), (2.6, PX - 1)):
        for k, x in enumerate(range(int(x0), int(x1) - 2, 3)):
            b.part('rbox', (2.8, 0.15, 0.8), (x + 1.4, -PZ + 0.25, 0.4), (NAVY, GOLD)[k % 2], p)
    for k, x in enumerate(range(-int(PX) + 1, int(PX) - 2, 3)):
        b.part('rbox', (2.8, 0.15, 0.8), (x + 1.4, PZ - 0.25, 0.4), (GOLD, NAVY)[k % 2], p)
    for k, y in enumerate(range(-int(PZ) + 1, int(PZ) - 2, 3)):
        if abs(y + 1.4) > 3.5:
            b.part('rbox', (0.15, 2.8, 0.8), (PX - 0.25, y + 1.4, 0.4), (NAVY, GOLD)[k % 2], p)


def kop(b, p):
    """Le kop (tribune ouest, debout) : bâches bleu et blanc au mur du fond, mâts à drapeaux, nez de marche peints,
    balustrade face à la pelouse (collision : layout)."""
    for k in range(12):
        b.part('rbox', (0.08, 2.6, 1.6), (-28.7, -15.6 + k * 2.8, 1.6), BLUE if k % 2 else WHITE, p, r2=0.3)
    for y in (-14, -10, 10, 14):                                                     # mâts (hors de la zone du tifo)
        b.part('cyl', (0.12, 0.12, 4.8), (-28.4, y, 2.4), STEEL, p, seg=6)
        b.part('rbox', (0.05, 1.6, 1.0), (-28.35, y + 0.85, 4.1), BLUE, p, r2=0.3)
        b.part('rbox', (0.06, 1.6, 0.3), (-28.35, y + 0.85, 4.1), WHITE, p, r2=0.3)
    for k in range(5):
        b.part('box', (0.12, 33.4, 0.03), (-27.6 + k * 1.4, 0, 0.02), '#a8a194', p)
    b.part('rbox', (0.4, 33.6, 1.1), (-20.4, 0, 0.55), STEEL, p, r2=0.3)
    b.part('rbox', (0.5, 33.7, 0.1), (-20.4, 0, 1.12), BLUE, p, r2=0.3)


def bol(b):
    r = b.piv('mi_bol')
    pitch(b, r); led(b, r); kop(b, r)
    stand(b, r, -18, 28.8, PZ, 1, 7.2)                                               # tribune nord
    stand(b, r, -PZ, PZ, PX, 1, 8.4, axis='y')                                       # tribune est
    stand(b, r, -28.8, VOM[0], -PZ, -1, 7.2, roof=False)                             # tribune sud : coin du kop,
    stand(b, r, VOM[1], -2, -PZ, -1, 7.2); stand(b, r, 2, 28.8, -PZ, -1, 7.2)        # vomitoire, tunnel des joueurs
    b.part('rbox', (VOM[1] - VOM[0] + 0.6, 0.8, TOP - 3.2), ((VOM[0] + VOM[1]) / 2, -PZ - 6.9, 3.2 + (TOP - 3.2) / 2), CONC_D, r)
    t = b.piv('tunnel', (0, -PZ - 3.6, 0), r)                                         # tunnel des joueurs (bouche, auvent)
    for x in (-2.2, 2.2):
        b.part('rbox', (0.4, 7.2, 3.4), (x, 0, 1.7), CONC_D, t)
    b.part('rbox', (4.8, 7.2, 0.5), (0, 0, 3.6), CONC_D, t)
    b.part('rbox', (4.4, 1.6, 0.25), (0, 3.9, 2.9), BLUE, t, rot=(-12, 0, 0))
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_interieur_bol", 1600, 1000)
win = bpy.context.window; prev = win.scene; win.scene = sc
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
for o in sc.collection.all_objects:
    if o.parent is None and o.type == 'EMPTY':
        o.location = (-24, 2, 0); o.rotation_euler = (0, 0, math.radians(90))
b = B(sc)
bol(b)
g = b.piv('sol')                                                                     # sol de la planche (en jeu : layout)
b.part('box', (2 * PX, 2 * PZ, 0.04), (0, 0, -0.03), '#58b043', g)
for k in range(10):
    b.part('box', (2 * PX / 10, 2 * PZ, 0.04), (-PX + (k + 0.5) * 2 * PX / 10, 0, -0.02), ('#5cb446', '#4ea23b')[k % 2], g)
b.part('box', (8.4, 33.8, 0.04), (-24.6, 0, -0.03), '#c4bdb0', g)
b.part('box', (74, 64, 0.04), (0, 0, -0.06), '#c4bdb0', g)
cam_d = bpy.data.cameras.new("cam"); cam_d.type = 'ORTHO'; cam_d.ortho_scale = 78; cam_d.clip_end = 600
cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam)
cam.rotation_euler = (math.radians(42), 0, math.radians(-28))
d = Vector((0, 0, -1)); d.rotate(cam.rotation_euler); cam.location = Vector((0, 0, 2)) - d * 200; sc.camera = cam
p = os.path.join(SHEET_DIR, "interieur_bol.png"); render_to(sc, p); renders.append(p)
print({"renders": renders})
