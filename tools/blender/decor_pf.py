# Niveau 1 (Petite France, futur) : kit de décor modulaire. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\decor_pf.py", encoding="utf-8").read())
# ou en arrière-plan : blender -b --factory-startup --python tools/blender/decor_pf.py
# Rend une vignette de rue (tools/blender/out/decor_pf_rue.png) ; EXPORT : une pièce = un .glb (pf_maison_a, pf_maison_b,
# pf_maison_b_licence, pf_maison_c, pf_quai, pf_lampadaire, pf_compteur), maillages fusionnés par pivot.
# Style toon (02/12/2026) : mêmes repères réels (maisons à colombages en encorbellement sur rez-de-chaussée en grès rose
# des Vosges, toits pentus en tuiles plates à lucarnes, séchoirs des tanneurs, quai de l'Ill), en plus épais et plus franc ;
# ajouts BlingCo inchangés (vitrines néon, prix holo, enseignes holo, cage « patrimoine sous licence », antennes-relais).
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
sys.path.insert(0, os.path.join(ROOT3, "tools", "blender"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *
import pf_toon
importlib.reload(pf_toon)
from pf_toon import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
FLOOR_H = 2.2
TIMBER, FRAME, SHUTTER = '#5a2e1c', '#f6efe0', '#2e8a62'


def window(b, p, y, z, w=0.8, h=1.0, glow=WARM):
    """Fenêtre à petits carreaux (cadre clair épais), volets verts, jardinière de géraniums en plastique lumineux."""
    b.part('box', (0.06, w, h), (0.02, y, z), GLASS, p)
    b.part('box', (0.065, w * 0.84, h * 0.34), (0.025, y, z - h * 0.25), glow, p)                  # lueur intérieure
    for dz in (-h / 2, h / 2):
        b.part('box', (0.1, w + 0.12, 0.1), (0.05, y, z + dz), FRAME, p)                           # cadre
    for dy in (-w / 2, w / 2):
        b.part('box', (0.1, 0.1, h), (0.05, y + dy, z), FRAME, p)
    b.part('box', (0.08, w, 0.06), (0.05, y, z + h * 0.1), FRAME, p)                               # croisillon
    b.part('box', (0.08, 0.06, h), (0.05, y, z), FRAME, p)
    for sg in (-1, 1):
        b.part('box', (0.06, w * 0.48, h + 0.08), (0.04, y + sg * (w * 0.8), z), SHUTTER, p)      # volets
        b.part('box', (0.07, w * 0.36, 0.06), (0.05, y + sg * (w * 0.8), z + h * 0.18), '#1f6448', p)
    b.part('box', (0.26, w + 0.16, 0.18), (0.14, y, z - h / 2 - 0.13), BOIS, p)                    # jardinière
    b.part('box', (0.22, w + 0.1, 0.1), (0.15, y, z - h / 2 - 0.01), '#3aa05a', p)                 # feuillage
    for i in range(3):
        b.part('cyl', (0.22, 0.22, 0.16), (0.17, y - w / 2 + 0.16 + i * (w - 0.32) / 2, z - h / 2 + 0.06), PINK if i % 2 else RED, p, seg=6)


def timbers(b, p, w, z0, h, pattern):
    """Colombages d'un étage (façade dans le plan YZ, face +X). pattern : 'croix' | 'losange' | 'k'."""
    for z in (z0 + 0.07, z0 + h - 0.07):
        b.part('box', (0.1, w + 0.04, 0.16), (0.05, 0, z), TIMBER, p)                              # sablières
    n = 4
    for i in range(n + 1):
        b.part('box', (0.09, 0.15, h), (0.045, -w / 2 + i * w / n, z0 + h / 2), TIMBER, p)         # poteaux
    zc = z0 + h / 2
    for i in (0, n - 1):
        yc = -w / 2 + (i + 0.5) * w / n
        if pattern == 'croix':                                                                     # croix de Saint-André
            for sg in (-1, 1):
                b.part('box', (0.08, 0.13, h * 1.05), (0.05, yc, zc), TIMBER, p, rot=(sg * 28, 0, 0))
        elif pattern == 'losange':
            for sg in (-1, 1):
                for dy in (-0.15, 0.15):
                    b.part('box', (0.08, 0.11, h * 0.55), (0.05, yc + dy, zc + sg * h * 0.2), TIMBER, p, rot=(sg * (30 if dy < 0 else -30), 0, 0))
        else:                                                                                      # « homme » (en K)
            b.part('box', (0.08, 0.13, h * 0.6), (0.05, yc, zc + h * 0.15), TIMBER, p, rot=(35, 0, 0))
            b.part('box', (0.08, 0.13, h * 0.6), (0.05, yc, zc - h * 0.15), TIMBER, p, rot=(-35, 0, 0))


def holo_sign(b, p, loc, w, h, col, col2=GOLD):
    """Enseigne holographique (remplace le fer forgé) : potence + panneau lumineux à lignes de « texte »."""
    b.part('box', (0.66, 0.07, 0.07), (loc[0] - 0.33, loc[1], loc[2] + h / 2 + 0.06), METAL, p)
    b.part('box', (0.07, 0.07, 0.4), (loc[0] - 0.62, loc[1], loc[2] + h / 2 - 0.12), METAL, p)
    b.part('rbox', (0.08, w + 0.1, h + 0.1), loc, METAL_D, p)
    b.part('box', (0.1, w, h), loc, col, p)
    for i in range(2):
        b.part('box', (0.12, w * (0.75 - i * 0.2), 0.07), (loc[0], loc[1], loc[2] + 0.12 - i * 0.22), col2, p)


def roof(b, root, d, w, zt, off, enduit, gallery):
    """Toit pentu pignon sur rue : comble (pignon en enduit), deux pans de tuiles débordants, lucarnes ou séchoirs."""
    H, hw = 3.6, w / 2 + 0.22
    a = math.atan2(H, w / 2)
    xc, L = off - d / 2 + 0.15, hw / math.cos(a) + 0.08
    b.part('prism', (d + 0.1, w, H), (off - d / 2 + 0.05, 0, zt + H / 2), enduit, root)           # comble + pignon
    for sg in (-1, 1):
        b.part('box', (d + 0.7, L, 0.2), (xc, sg * (hw / 2 + 0.1 * math.sin(a)), zt + H - hw * math.tan(a) / 2 + 0.1 * math.cos(a)),
               tx('tuiles', 1.2), root, rot=(-sg * math.degrees(a), 0, 0))
        for k in range(2):                                                                         # lucarnes / séchoir
            x = off - d * (0.3 + 0.4 * k) if not gallery else off - d / 2
            y = sg * w * 0.3
            if gallery and k:
                continue
            ln = 0.7 if not gallery else d * 0.75
            b.part('box', (ln, 0.5, 0.7), (x, y, zt + H * 0.42), enduit, root)
            b.part('box', (ln * 0.8, 0.06, 0.42), (x, y + sg * 0.23, zt + H * 0.42), NAVY if gallery else GLASS, root)
            for j in range(4 if gallery else 1):
                xx = x - ln * 0.4 + (j + 0.5) * ln * 0.8 / (4 if gallery else 1)
                b.part('box', (0.08 if gallery else ln * 0.6, 0.08, 0.42 if gallery else 0.14), (xx, y + sg * 0.25, zt + H * 0.42 - (0 if gallery else 0.12)),
                       TIMBER if gallery else WARM, root)
            b.part('box', (ln + 0.2, 0.75, 0.12), (x, y + sg * 0.05, zt + H * 0.42 + 0.42), tx('tuiles', 1.2), root, rot=(-sg * 18, 0, 0))
    b.part('rbox', (d + 0.7, 0.24, 0.18), (xc, 0, zt + H + 0.1), '#8a3226', root)                 # faîtage
    gx = off + 0.11                                                                                # colombages du pignon
    b.part('box', (0.1, w, 0.16), (gx, 0, zt + 0.08), TIMBER, root)
    b.part('box', (0.1, w * 0.58, 0.14), (gx, 0, zt + H * 0.42), TIMBER, root)
    b.part('box', (0.1, 0.14, H * 0.85), (gx, 0, zt + H * 0.42), TIMBER, root)
    for sg in ((-1, 1) if not gallery else ()):
        b.part('box', (0.09, 0.12, H * 0.5), (gx, sg * w * 0.2, zt + H * 0.22), TIMBER, root, rot=(-sg * 35, 0, 0))
    if gallery:                                                                                    # séchoir des tanneurs ouvert
        b.part('box', (0.06, w * 0.42, 0.7), (gx - 0.01, 0, zt + H * 0.2), NAVY, root)
        for j in range(5):
            b.part('box', (0.1, 0.08, 0.7), (gx + 0.01, -w * 0.18 + j * w * 0.09, zt + H * 0.2), TIMBER, root)
    else:
        b.part('box', (0.08, 0.5, 0.62), (gx + 0.02, 0, zt + H * 0.62), GLASS, root)               # fenêtre du comble
        b.part('box', (0.09, 0.4, 0.2), (gx + 0.03, 0, zt + H * 0.58), CYAN, root)
    xc_ch, ych, zc = off - d * 0.5, w * 0.14, zt + 0.72 * H                                      # cheminée + antenne-relais
    b.part('box', (0.5, 0.5, 1.2), (xc_ch, ych, zc + 0.25), tx('gres', 1.6), root)
    b.part('rbox', (0.6, 0.6, 0.12), (xc_ch, ych, zc + 0.86), GRES_L, root)
    b.part('rbox', (0.24, 0.24, 0.5), (xc_ch, ych, zc + 1.16), METAL, root)
    b.part('sph', (0.14, 0.14, 0.14), (xc_ch, ych, zc + 1.46), RED, root)


def build_maison(b, origin, w, floors, enduit, pattern, sign=None, cage=False, name='maison', gallery=False):
    """Maison à colombages : RDC en grès + étages en encorbellement + toit pentu. Façade vers +X."""
    root = b.piv(name, origin)
    d = 4.0
    # rez-de-chaussée en grès rose : vitrine BlingCo
    b.part('box', (d, w, FLOOR_H), (-d / 2, 0, FLOOR_H / 2), tx('gres', 1.6), root)
    b.part('box', (0.08, w + 0.02, 0.34), (0.03, 0, 0.17), GRES_D, root)                         # soubassement
    b.part('box', (0.06, w * 0.55, 1.3), (0.03, -w * 0.15, 1.0), GLASS, root)                      # vitrine
    b.part('box', (0.07, w * 0.5, 0.06), (0.04, -w * 0.15, 0.55), '#4a6aa0', root)
    for dy in (-w * 0.275, w * 0.275):
        b.part('box', (0.14, 0.18, 1.5), (0.06, -w * 0.15 + dy, 0.95), GRES_L, root)               # encadrement
    b.part('box', (0.14, w * 0.55 + 0.36, 0.2), (0.06, -w * 0.15, 1.72), GRES_L, root)
    b.part('box', (0.1, w * 0.5, 0.12), (0.14, -w * 0.15, 1.74), PINK, root)                       # bandeau néon
    b.part('box', (0.07, 0.86, 1.8), (0.03, w * 0.3, 0.9), BOIS_D, root)                           # porte
    for dy in (-0.52, 0.52):
        b.part('box', (0.14, 0.18, 2.0), (0.06, w * 0.3 + dy, 1.0), GRES_L, root)
    b.part('box', (0.14, 1.22, 0.2), (0.06, w * 0.3, 1.9), GRES_L, root)
    b.part('rbox', (0.08, 0.5, 0.24), (0.1, w * 0.3, 2.1), GOLD, root)                             # prix holo au-dessus
    # étages en encorbellement
    for f in range(floors):
        z0 = FLOOR_H + f * FLOOR_H
        fl = b.piv('%s_etage%d' % (name, f), (0.18 * (f + 1), 0, 0), root)
        b.part('box', (d, w, FLOOR_H), (-d / 2, 0, z0 + FLOOR_H / 2), enduit, fl)
        timbers(b, fl, w, z0, FLOOR_H, pattern)
        for sg in (-1, 1):                                                                         # colombages des murs latéraux
            y = sg * (w / 2 + 0.03)
            for z in (z0 + 0.07, z0 + FLOOR_H - 0.07):
                b.part('box', (d, 0.08, 0.16), (-d / 2, y, z), TIMBER, fl)
            for x in (-0.08, -d / 2, -d + 0.08):
                b.part('box', (0.15, 0.08, FLOOR_H), (x, y, z0 + FLOOR_H / 2), TIMBER, fl)
            for s2 in (-1, 1):
                b.part('box', (0.12, 0.07, FLOOR_H * 1.1), (-d * 0.75, y, z0 + FLOOR_H / 2), TIMBER, fl, rot=(0, s2 * 40, 0))
        for i, y in enumerate((-w * 0.27, w * 0.27)):
            window(b, fl, y, z0 + FLOOR_H * 0.55, glow=WARM if (i + f) % 3 else CYAN)
    roof(b, root, d, w, FLOOR_H * (floors + 1), 0.18 * floors, enduit, gallery)
    if sign:
        holo_sign(b, root, (0.9, -w / 2 + 0.3, FLOOR_H + 0.9), 0.9, 0.7, sign)
    if cage:  # « Patrimoine sous licence » : cage de protection néon autour de la façade
        off, hz = 0.18 * floors, FLOOR_H * (floors + 1) + 3.8
        for y in (-w / 2 - 0.3, w / 2 + 0.3):
            b.part('box', (0.1, 0.1, hz), (off + 0.6, y, hz / 2), CYAN, root)
        b.part('box', (0.1, w + 0.7, 0.1), (off + 0.6, 0, hz), CYAN, root)
        for z in (FLOOR_H, hz * 0.6):
            b.part('box', (0.06, w + 0.6, 0.06), (off + 0.6, 0, z), CYAN, root)
        b.part('rbox', (0.08, 1.5, 0.42), (off + 0.62, 0, hz - 0.4), NAVY, root)                   # plaque de licence
        b.part('box', (0.09, 1.2, 0.09), (off + 0.66, 0, hz - 0.4), GOLD, root)
    return root


def build_quai(b, origin, length):
    """Quai pavé avec bande de guidage lumineuse, rambarde, mur de quai en grès et eau de l'Ill."""
    root = b.piv('quai', origin)
    b.part('box', (4.0, length, 0.3), (2.0, 0, -0.15), tx('paves', 1.2), root)
    b.part('box', (0.3, length, 0.03), (1.2, 0, 0.01), CYAN, root)                                 # bande de guidage
    for i in range(int(length // 2)):                                                              # flèches touristes
        for sg in (-1, 1):
            b.part('box', (0.3, 0.1, 0.03), (2.4 + sg * 0.08, -length / 2 + 1 + i * 2, 0.01), GOLD, root, rot=(0, 0, sg * 40))
    b.part('box', (0.7, length, 0.16), (4.0, 0, 0.0), GRES_L, root)                                # margelle
    for i in range(int(length // 1.5) + 1):                                                        # rambarde
        b.part('rbox', (0.12, 0.12, 0.9), (3.9, -length / 2 + i * 1.5, 0.5), METAL, root)
    b.part('box', (0.06, length, 0.06), (3.9, 0, 0.55), METAL_L, root)
    b.part('rbox', (0.1, length, 0.08), (3.9, 0, 0.99), PINK, root)                                # main courante néon
    b.part('box', (0.6, length, 1.4), (4.3, 0, -0.7), tx('gres', 1.6), root)                       # mur de quai
    for i in range(int(length // 4)):
        b.part('cyl', (0.06, 0.2, 0.2), (4.62, -length / 2 + 2 + i * 4, -0.5), METAL_L, root, rot=(0, 90, 0))  # anneaux
    b.part('box', (8.0, length, 0.1), (8.6, 0, -1.3), tx('eau', 2.0), root)                        # l'Ill
    return root


def build_lampadaire(b, origin):
    root = b.piv('lampadaire', origin)
    b.part('rbox', (0.3, 0.3, 0.36), (0, 0, 0.18), METAL_D, root)                                 # socle
    b.part('cyl', (0.13, 0.13, 2.9), (0, 0, 1.6), METAL, root)
    b.part('cyl', (0.2, 0.2, 0.08), (0, 0, 2.95), METAL_D, root)
    b.part('rbox', (0.7, 0.07, 0.07), (0.3, 0, 3.08), METAL, root)                                 # potence
    b.part('rbox', (0.07, 0.07, 0.34), (0.08, 0, 2.94), METAL, root, rot=(0, 40, 0))
    pyramid(b, 0.34, 0.18, (0.6, 0, 3.0), METAL_D, root)                                          # chapeau de lanterne
    b.part('box', (0.26, 0.26, 0.32), (0.6, 0, 2.84), CYAN, root)                                  # lanterne à lumière holo
    for sx in (-1, 1):
        b.part('box', (0.03, 0.29, 0.32), (0.6 + sx * 0.13, 0, 2.84), METAL_D, root)
    b.part('rbox', (0.16, 0.16, 0.08), (0.6, 0, 2.64), METAL_D, root)
    b.part('rbox', (0.5, 0.07, 0.36), (0, 0.1, 2.1), NAVY, root)                                   # écran pub
    b.part('box', (0.42, 0.08, 0.27), (0, 0.11, 2.1), PINK, root)
    b.part('sph', (0.1, 0.1, 0.1), (0, 0, 3.15), GOLD, root)
    return root


def build_compteur(b, origin):
    """Compteur de stationnement… pour regarder l'Ill (« Vue sur l'eau : 2 € / min »)."""
    root = b.piv('compteur', origin)
    b.part('cyl', (0.22, 0.22, 0.08), (0, 0, 0.04), METAL_D, root)
    b.part('cyl', (0.11, 0.11, 1.0), (0, 0, 0.5), METAL_L, root)
    b.part('rbox', (0.27, 0.34, 0.44), (0, 0, 1.2), METAL, root)
    b.part('rbox', (0.04, 0.24, 0.16), (0.13, 0, 1.28), GOLD, root)                                # « 2 € / min »
    b.part('rbox', (0.03, 0.12, 0.03), (0.13, 0, 1.1), NAVY, root)                                 # fente à pièces
    b.part('sph', (0.1, 0.1, 0.1), (0, 0, 1.47), RED, root)
    return root


MAISONS = {  # nom : (largeur, étages, enduit, colombages, enseigne, séchoir)
    'a': (5.2, 2, '#f6d98a', 'croix', PINK, False), 'b': (4.6, 3, '#f4ab98', 'losange', None, True),
    'c': (5.0, 2, '#fbf3e0', 'k', CYAN, False)}


def maison(b, key, origin=(0, 0, 0), cage=False, name=None):
    w, fl, enduit, pat, sign, gal = MAISONS[key]
    return build_maison(b, origin, w, fl, enduit, pat, sign=sign, cage=cage, name=name or 'maison_' + key, gallery=gal)


for old in [x for x in bpy.data.scenes if x.name.startswith("S3K_decor_pf")]:
    bpy.data.scenes.remove(old)
sc = setup_scene("S3K_decor_pf", 1100, 700, style='funk')
b = B(sc)
build_quai(b, (0, 0, 0), 22)
maison(b, 'a', (0, -7, 0))
maison(b, 'b', (0, -1.5, 0), cage=True)
maison(b, 'c', (0, 4, 0))
build_lampadaire(b, (2.0, -4.3, 0))
build_lampadaire(b, (2.0, 7.5, 0))
build_compteur(b, (3.3, 1.4, 0))
build_compteur(b, (3.3, 2.4, 0))
sprite_camera(sc, 1100, 6.5, yaw=35, ppu=40)
p = os.path.join(SHEET_DIR, "decor_pf_rue.png")
render_to(sc, p)
result = {"renders": [p]}


def export_piece(name, fn):
    """Une pièce du kit = une scène isolée à l'origine = un .glb (maillages fusionnés par pivot)."""
    for old in [x for x in bpy.data.scenes if x.name == "S3K_" + name]:
        bpy.data.scenes.remove(old)
    s = setup_scene("S3K_" + name, 64, 64, style='funk')
    fn(B(s))
    join_static(s)
    export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
    return name


if EXPORT:
    result["glb"] = [
        export_piece('pf_maison_a', lambda b: maison(b, 'a')),
        export_piece('pf_maison_b', lambda b: maison(b, 'b')),
        export_piece('pf_maison_b_licence', lambda b: maison(b, 'b', cage=True, name='maison_bl')),
        export_piece('pf_maison_c', lambda b: maison(b, 'c')),
        export_piece('pf_quai', lambda b: build_quai(b, (0, 0, 0), 12)),
        export_piece('pf_lampadaire', lambda b: build_lampadaire(b, (0, 0, 0))),
        export_piece('pf_compteur', lambda b: build_compteur(b, (0, 0, 0))),
    ]
