# Intérieur de la Meinau, 2026 (niveau 3) : les salles autour du bol, calées sur le layout levels/meinau (repère du jeu,
# origine (0, 0) au centre de la pelouse ; Blender x = jeu x, y = -jeu z). Les murs sont ceux du layout (béton peint) ; ici,
# le mobilier. Coursive : 4 buvettes (comptoir, bretzels, pression), 3 escaliers vers les tribunes barrés par BlingCo,
# entrées A (portiques), B (grille), C (issue de secours). Local du kop : drapeaux, grosses caisses, râtelier vide de l'Arc-Drapeau.
# Loges VIP BlingCo : bar à champagne, fauteuils, vitrines « souvenirs du club » étiquetées à vendre, pupitre de l'hydre.
# Vestiaires : casiers, bancs, douches, tableau tactique. Sous-sols : tuyaux, chaudière, armoire électrique, baies de serveurs
# BlingCo. Aucune marque réelle. Collisions : layout (blockers). Style toon.
#   planche : blender -b --factory-startup --python tools/blender/interieur_salles.py
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- interieur_salles coursive:mi_coursive ...
import importlib, sys, os, math
import bpy
from mathutils import Vector
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
BLUE, BLUE_L, WHITE, CONC_D, STEEL, DARK = '#1f58e0', '#3f86ff', '#f3f5f9', '#8e877c', '#9aa0b0', '#2a2c36'
NAVY, GOLD, CYAN, RED, WOOD, GREEN, BREZ = '#262a42', '#ffc02e', '#38f2ff', '#d03040', '#c8955a', '#2fa85a', '#b8742e'


class B(B):
    def part(self, kind, size, loc, col, parent=None, rot=(0, 0, 0), seg=8, r2=0.0, smooth=False):
        return super().part(kind, size, loc, col, parent, rot, seg, r2 or (0.08 if kind == 'rbox' else 0.0), smooth)


def g(x, z, y=0.0):
    return (x, -z, y)


def bretzel(b, p, loc, scale, col):
    """Enseigne en bretzel, légère : 18 segments droits le long de la courbe de s3k_lib (B.pretzel, 40 sphères, trop lourd)."""
    q = b.piv('bretzel', loc, p)
    pt = lambda t: (0.5 * math.sin(t) * (1 + 0.35 * math.cos(t)) * scale,
                    (0.32 * math.cos(t) * (1 - 0.6 * math.sin(t) ** 2) + 0.12 * math.cos(2 * t)) * scale)
    for i in range(18):
        (x0, z0), (x1, z1) = pt(i / 18 * 2 * math.pi), pt((i + 1) / 18 * 2 * math.pi)
        ln = math.hypot(x1 - x0, z1 - z0)
        b.part('box', (ln + 0.06, 0.12, 0.13 * scale), ((x0 + x1) / 2, 0, (z0 + z1) / 2), col, q,
               rot=(0, -math.degrees(math.atan2(z1 - z0, x1 - x0)), 0))


def buvette(b, r, x, s):
    """Buvette contre le mur de la coursive (s = 1 : mur nord, -1 : mur sud) ; le buvetier se tient derrière le comptoir."""
    p = b.piv('buvette', (x, s * 29.6, 0), r)
    b.part('rbox', (2.8, 0.7, 1.05), (0, -s * 0.6, 0.52), WHITE, p)                       # comptoir
    b.part('rbox', (2.8, 0.06, 0.4), (0, -s * 0.96, 0.62), BLUE, p)
    b.part('rbox', (3.0, 0.9, 0.08), (0, -s * 0.6, 1.08), WOOD, p)
    for dx in (-1.45, 1.45):
        b.part('rbox', (0.12, 2.2, 2.7), (dx, s * 0.25, 1.35), WHITE, p)                  # joues du kiosque
    b.part('rbox', (3.1, 1.3, 0.14), (0, -s * 0.35, 2.75), BLUE, p)                       # auvent rayé
    for k in range(4):
        b.part('rbox', (0.34, 1.32, 0.15), (-1.15 + k * 0.76, -s * 0.35, 2.76), WHITE, p)
    b.part('rbox', (2.7, 0.3, 0.12), (0, s * 1.2, 1.5), WOOD, p)                          # étagère, fûts, ardoise des prix
    for k in range(6):
        b.part('cyl', (0.1, 0.1, 0.3), (-1.0 + k * 0.4, s * 1.2, 1.71), ('#2e6b3a', '#c89a3a')[k % 2], p, seg=6)
    for dx in (-0.9, 0.9):
        b.part('cyl', (0.5, 0.5, 0.7), (dx, s * 1.15, 0.35), STEEL, p, seg=10)
    b.part('rbox', (2.4, 0.08, 0.9), (0, s * 1.36, 2.0), DARK, p)
    for k in range(3):
        b.part('box', (1.4 - k * 0.3, 0.04, 0.07), (-0.3, s * 1.31, 2.25 - k * 0.22), WHITE, p)
        b.part('box', (0.3, 0.04, 0.07), (0.8, s * 1.31, 2.25 - k * 0.22), GOLD, p)
    b.part('cyl', (0.08, 0.08, 0.4), (0.9, -s * 0.6, 1.3), STEEL, p, seg=6)                # pression
    b.part('rbox', (0.4, 0.14, 0.1), (0.9, -s * 0.66, 1.5), BLUE, p)
    for dx in (-0.9, -0.4):                                                           # gobelets
        b.part('cyl', (0.12, 0.12, 0.2), (dx, -s * 0.7, 1.22), '#f0d060', p, seg=6)
    bretzel(b, p, (0, -s * 1.02, 3.35), 1.2, BREZ)                                     # enseigne bretzel


def escalier(b, r, x, z, dx, dz):
    """Volée de 5 marches qui monte dans le sens dx, contre le mur du fond d'une tribune (côté dz) ; en haut, l'accès barré."""
    p = b.piv('escalier', g(x, z), r)
    for k in range(5):
        b.part('box', (0.5, 1.5, 0.32 * (k + 1)), (dx * (-1.0 + k * 0.5), 0, 0.16 * (k + 1)), '#b0a99c', p)
    b.part('rbox', (0.9, 1.5, 1.6), (dx * 1.45, 0, 0.8), '#b0a99c', p)
    for k in range(3):
        b.part('rbox', (0.06, 0.06, 1.0), (dx * (-1.0 + k * 1.2), -dz * 0.72, 0.5 + 0.48 * k + 0.5), STEEL, p)
    b.part('rbox', (2.6, 0.06, 0.06), (dx * 0.15, -dz * 0.72, 1.85), STEEL, p, rot=(0, dx * -31, 0))
    b.part('rbox', (1.2, 0.1, 2.2), (dx * 1.45, dz * 0.78, 2.7), DARK, p)                     # vomitoire (porte sombre)
    for k in range(3):                                                                # rubalise BlingCo
        b.part('rbox', (1.3, 0.05, 0.12), (dx * 1.45, dz * 0.68, 2.3 + k * 0.45), (GOLD, NAVY)[k % 2], p, rot=(0, 14, 0))


def coursive(b):
    r = b.piv('mi_coursive')
    for x in (-16.8, 7.2):
        buvette(b, r, x, 1)
    for x in (-21.6, 16.8):
        buvette(b, r, x, -1)
    escalier(b, r, -26.6, -24.8, -1, -1); escalier(b, r, 26.6, -24.8, 1, -1); escalier(b, r, 26.6, 24.8, 1, 1)
    a = b.piv('entreeA', g(0, 30.9), r)                                                # entrée A : portes vitrées, portiques
    b.part('rbox', (6.4, 0.12, 3.0), (0, 0, 1.5), '#9fd4f0', a)
    b.part('rbox', (6.8, 0.3, 0.5), (0, 0, 3.25), NAVY, a); b.part('rbox', (6.0, 0.32, 0.14), (0, 0, 3.25), GOLD, a)
    for x in (-2.4, -0.8, 0.8, 2.4):
        b.part('rbox', (0.3, 0.3, 1.0), (x, 0.9, 0.5), STEEL, a)
        b.part('rbox', (0.7, 0.05, 0.05), (x + 0.4, 0.9, 0.85), STEEL, a)
    gb = b.piv('grilleB', g(35.9, -17), r)                                              # entrée B : grille côté Rhin
    b.part('rbox', (0.1, 2.8, 0.12), (0, 0, 2.6), STEEL, gb); b.part('rbox', (0.1, 2.8, 0.12), (0, 0, 0.1), STEEL, gb)
    for k in range(9):
        b.part('rbox', (0.06, 0.06, 2.6), (0, -1.3 + k * 0.325, 1.3), STEEL, gb)
    c = b.piv('issueC', g(-35.9, -4.8), r)                                             # entrée C : issue de secours
    b.part('rbox', (0.12, 1.6, 2.4), (0, 0, 1.2), GREEN, c)
    b.part('rbox', (0.16, 1.2, 0.1), (0, 0, 1.0), STEEL, c)
    b.part('rbox', (0.14, 1.0, 0.4), (0, 0, 2.8), GREEN, c)
    for loc, size in (((0.1, 0.05, 2.92), (0.04, 0.1, 0.1)), ((0.1, 0.05, 2.8), (0.04, 0.1, 0.16)),
                      ((0.1, -0.05, 2.7), (0.04, 0.16, 0.05)), ((0.1, 0.25, 2.8), (0.04, 0.3, 0.06))):
        b.part('box', size, loc, WHITE, c)                                               # pictogramme « sortie »
    for x, z in ((-35.7, 6), (35.7, 6), (10, -30.7), (-10, 30.7), (-30, -30.7)):         # extincteurs
        b.part('cyl', (0.26, 0.26, 0.7), g(x, z, 0.85), RED, r, seg=8)
    for x in range(-33, 34, 6):                                                       # néons du plafond
        for z in (-27.5, 27.5):
            b.part('box', (1.6, 0.18, 0.1), g(x, z, 5.7), '#fff4d0', r)
    for z in range(-21, 22, 6):
        for x in (-32.4, 32.4):
            b.part('box', (0.18, 1.6, 0.1), g(x, z, 5.7), '#fff4d0', r)
    return r


def local(b):
    """Le local du kop (x -28,8..-18, z -24..-17) : drapeaux, grosses caisses, écharpes séchant sur un fil, râtelier vide."""
    r = b.piv('mi_local')
    for x0, x1 in ((-28.6, -24.2), (-21.8, -18.8)):
        for k in range(3):
            b.part('rbox', (x1 - x0, 0.06, 0.5), g((x0 + x1) / 2, -23.35, 3.6 - k * 0.5), (BLUE, WHITE, BLUE)[k], r)
    b.part('rbox', (2.4, 1.0, 0.8), g(-19.4, -20.6, 0.4), WOOD, r)                         # table : tifo roulé, peinture
    b.part('cyl', (0.25, 0.25, 2.2), g(-19.4, -20.6, 1.05), BLUE, r, rot=(90, 0, 0), seg=10)
    for dz, col in ((-1.5, BLUE), (-1.0, WHITE)):
        b.part('cyl', (0.3, 0.3, 0.35), g(-19.3, -20.6 + dz, 0.97), col, r, seg=8)
    b.part('cone', (0.3, 0.3, 0.5), g(-19.6, -19.5, 1.0), WHITE, r, rot=(90, 0, 0), seg=8)   # mégaphone
    for z in (-22.9, -18.0):                                                           # grosses caisses
        b.part('cyl', (1.0, 1.0, 0.55), g(-19.4, z, 0.6), WHITE, r, rot=(0, 90, 0), seg=14)
        b.part('cyl', (1.04, 1.04, 0.12), g(-19.4, z, 0.6), BLUE, r, rot=(0, 90, 0), seg=14)
    b.part('rbox', (1.6, 0.12, 0.12), g(-26.6, -23.3, 2.2), WOOD, r)                       # râtelier vide de l'Arc-Drapeau
    for dx in (-0.6, 0.6):
        b.part('rbox', (0.08, 0.3, 0.3), g(-26.6 + dx, -23.2, 2.0), STEEL, r)
    for k in range(8):                                                                # écharpes sur un fil (mur sud)
        b.part('rbox', (0.35, 0.04, 0.9), g(-23.2 + k * 0.6, -17.75, 2.6), (BLUE, WHITE)[k % 2], r)
    b.part('rbox', (5.0, 0.03, 0.03), g(-21.1, -17.75, 3.05), STEEL, r)
    for z in (-21.6, -19.6):                                                           # vieilles photos encadrées
        b.part('rbox', (0.06, 0.9, 0.7), g(-18.65, z, 2.4), '#5a4030', r)
        b.part('rbox', (0.07, 0.7, 0.5), g(-18.66, z, 2.4), '#d8c8a0', r)
    return r


def loges(b):
    """Loges VIP BlingCo (x -44..-36, z 4..22) : bar à champagne, salons, vitrines « souvenirs du club » mises en vente,
    pupitre de pilotage de l'hydre (le Multipropriétaire la dirige d'ici avant de descendre sur la pelouse)."""
    r = b.piv('mi_loges')
    b.part('rbox', (0.8, 5.0, 1.1), g(-43.4, 7.5, 0.55), NAVY, r)                          # bar
    b.part('rbox', (1.0, 5.2, 0.08), g(-43.4, 7.5, 1.12), GOLD, r)
    for k in range(5):
        b.part('cyl', (0.12, 0.12, 0.4), g(-43.4, 5.6 + k * 0.9, 1.36), '#2e6b3a', r, seg=6)
        b.part('cyl', (0.07, 0.07, 0.12), g(-43.4, 5.6 + k * 0.9, 1.6), GOLD, r, seg=6)
    for x, z in ((-40, 7.2), (-39.5, 17.5)):                                          # salons : table basse, fauteuils
        b.part('cyl', (1.0, 1.0, 0.45), g(x, z, 0.22), GOLD, r, seg=12)
        for a in (0, 120, 240):
            dx, dz = 1.2 * math.cos(math.radians(a)), 1.2 * math.sin(math.radians(a))
            b.part('rbox', (0.8, 0.8, 0.5), g(x + dx, z + dz, 0.25), NAVY, r, rot=(0, 0, -a))
            b.part('rbox', (0.2, 0.8, 0.6), g(x + dx * 1.3, z + dz * 1.3, 0.75), NAVY, r, rot=(0, 0, -a))
    for k, x in enumerate((-42, -40, -38)):                                            # vitrines, étiquettes « À VENDRE »
        b.part('rbox', (1.4, 0.6, 0.5), g(x, 21.4, 0.25), NAVY, r)
        b.part('box', (1.3, 0.5, 1.4), g(x, 21.4, 1.2), '#cfe8f4', r)
        b.part('rbox', (0.7, 0.08, 0.9), g(x, 21.5, 1.25), (BLUE, WHITE, BLUE)[k], r)       # maillot, écharpe, fanion
        b.part('rbox', (0.35, 0.04, 0.2), g(x + 0.4, 21.05, 0.75), GOLD, r)
    b.part('rbox', (1.0, 2.4, 0.9), g(-43.2, 15.2, 0.45), NAVY, r)                         # pupitre de l'hydre
    for dz in (-0.7, 0.7):
        b.part('rbox', (0.08, 1.1, 0.7), g(-43.6, 15.2 + dz, 1.45), CYAN, r)
    b.part('cyl', (0.05, 0.05, 0.4), g(-42.9, 15.2, 1.1), STEEL, r, seg=6)
    b.part('sph', (0.16, 0.16, 0.16), g(-42.9, 15.2, 1.32), RED, r)
    b.part('rbox', (0.8, 0.8, 0.5), g(-41.9, 15.2, 0.25), GOLD, r); b.part('rbox', (0.2, 0.8, 1.0), g(-41.5, 15.2, 0.8), GOLD, r)
    return r


def vestiaires(b):
    """Vestiaires (x 36..44, z -25..-4) : casiers dos à dos au milieu (l'écharpe est derrière), bancs, douches, tableau."""
    r = b.piv('mi_vestiaires')
    for k in range(10):                                                               # casiers, face à l'entrée
        z = -20.4 + k * 1.2
        b.part('rbox', (1.0, 1.15, 2.2), g(42, z, 1.1), (BLUE, BLUE_L)[k % 2], r)
        b.part('rbox', (0.04, 0.3, 0.2), g(41.48, z, 1.7), WHITE, r)
        b.part('rbox', (0.04, 0.5, 0.6), g(41.48, z, 0.8), WHITE if k % 3 == 0 else (BLUE, BLUE_L)[k % 2], r)
    for z in (-8, -20):                                                                # bancs
        b.part('rbox', (0.8, 3.0, 0.12), g(38.5, z, 0.48), WOOD, r)
        for dz in (-1.2, 1.2):
            b.part('rbox', (0.6, 0.1, 0.45), g(38.5, z + dz, 0.22), STEEL, r)
    for k in range(4):                                                                # douches (mur sud)
        x = 37.6 + k * 1.8
        b.part('rbox', (1.4, 0.05, 2.4), g(x, -24.94, 1.2), '#e8f0f8', r)
        b.part('cyl', (0.05, 0.05, 0.6), g(x, -24.7, 2.1), STEEL, r, rot=(90, 0, 0), seg=6)
        b.part('cyl', (0.18, 0.18, 0.08), g(x, -24.45, 2.08), STEEL, r, seg=8)
    b.part('rbox', (2.0, 0.06, 1.2), g(40, -4.06, 2.0), WHITE, r)                          # tableau tactique
    for dx, dy in ((-0.5, 0.2), (0.1, -0.1), (0.6, 0.3), (0.2, 0.35)):
        b.part('cyl', (0.1, 0.1, 0.03), g(40 + dx, -4.1, 2.0 + dy), BLUE, r, rot=(90, 0, 0), seg=8)
    return r


def soussols(b):
    """Sous-sols techniques (x 36..44, z 9..26) : tuyaux, armoire électrique, chaudière, baies de serveurs BlingCo
    autour du terminal (contre le mur est), bandes jaunes et noires au sol."""
    r = b.piv('mi_soussols')
    for dx, dz, col in ((-0.3, -0.3, STEEL), (0.35, -0.2, RED), (0, 0.35, BLUE)):          # tuyaux verticaux + plafond
        b.part('cyl', (0.4, 0.4, 5.8), g(39 + dx, 12 + dz, 2.9), col, r, seg=10)
    for z, col in ((11.5, STEEL), (12.5, RED)):
        b.part('cyl', (0.3, 0.3, 7.6), g(40, z, 5.0), col, r, rot=(0, 90, 0), seg=8)
    for k in range(3):                                                                # armoire électrique
        b.part('rbox', (0.9, 0.9, 2.0), g(41.1 + k * 0.95, 15, 1.0), '#a8b0bc', r)
        b.part('prism', (0.3, 0.04, 0.26), g(41.1 + k * 0.95, 14.53, 1.6), GOLD, r, rot=(90, 0, 0))
    b.part('cyl', (1.8, 1.8, 1.6), g(39, 23, 0.8), '#b0583a', r, seg=14)                    # chaudière
    b.part('cyl', (0.25, 0.25, 0.08), g(39, 22.05, 1.1), WHITE, r, rot=(90, 0, 0), seg=10)
    b.part('cyl', (0.25, 0.25, 2.6), g(39, 23, 2.9), STEEL, r, seg=8)
    for z in (9.8, 13.4):                                                              # baies de serveurs BlingCo
        b.part('rbox', (0.9, 1.0, 2.3), g(43.4, z, 1.15), NAVY, r)
        for k in range(5):
            b.part('box', (0.04, 0.6, 0.05), g(42.93, z, 0.5 + k * 0.38), (CYAN, GOLD)[k % 2], r)
    for k in range(6):                                                                # bande de sécurité au sol
        b.part('box', (0.5, 0.25, 0.02), g(40.8 + k * 0.5, 14.1, 0.02), (GOLD, DARK)[k % 2], r)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


def shot(sc, center, yaw, scale, path):
    cam_d = bpy.data.cameras.new("cam"); cam_d.type = 'ORTHO'; cam_d.ortho_scale = scale; cam_d.clip_end = 600
    cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam)
    cam.rotation_euler = (math.radians(50), 0, math.radians(yaw))
    d = Vector((0, 0, -1)); d.rotate(cam.rotation_euler); cam.location = Vector(center) - d * 200; sc.camera = cam
    render_to(sc, path)
    return path


sc = scene("S3K_interieur_salles", 1600, 1000)
b = B(sc)
_ = [fn(b) for fn in (coursive, local, loges, vestiaires, soussols)]
fl = b.piv('sol')                                                                     # sol et murets de la planche
b.part('box', (90, 66, 0.04), (0, 0, -0.03), '#c4bdb0', fl)
b.part('box', (8, 18, 0.05), (-40, -13, -0.01), '#5a1840', fl)
b.part('box', (8, 21, 0.05), (40, 14.5, -0.01), '#e2e9f0', fl)
for x0, x1, z0, z1 in ((-37, 37, -31, -32), (-37, 37, 32, 31), (-45, -44, 23, 3), (44, 45, 27, -26), (-28.8, -18, -23.4, -24),
                       (-29.4, -28.8, -17, -24), (-18.6, -18, -17, -24), (36, 45, -3, -4), (36, 45, 9, 8), (-45, -36, 23, 22)):
    b.part('box', (abs(x1 - x0), abs(z1 - z0), 1.2), ((x0 + x1) / 2, -(z0 + z1) / 2, 0.6), '#d6d0c4', fl)
# vue d'ensemble ; loges VIP ; local du kop ; est : vestiaires, sous-sols ; nord : buvettes, escalier (centres en Blender : y = -z)
print({"renders": [shot(sc, c, yaw, k, os.path.join(SHEET_DIR, f"interieur_salles{n}.png")) for c, yaw, k, n in (
    ((0, 0, 0), -24, 96, ''), ((-40, -13, 0), 30, 24, '_ouest'), ((-23.4, 20.5, 0), -20, 15, '_local'),
    ((40, -1.5, 0), -30, 44, '_est'), ((-6, 28, 0), -10, 30, '_nord'))]})
