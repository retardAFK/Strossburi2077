# Décor Place Kléber 2026 (niveau Marco CeKlair) d'après les photos de Maxime (grand sapin, façades, chalets,
# flèche de la cathédrale au loin) — version DYSTOPIQUE CYBERPUNK du marché de Noël permanent de BlingCo :
# sapin-écran holographique, chalets à néons et prix exorbitants pour pas grand-chose, portiques-péages,
# caméras, drones publicitaires, pubs holo plaquées sur les façades.
# v2 « plus abjecte » : cours des prix en temps réel, file VIP vs peuple parqué, écrans-yeux, air pur payant,
# v3 « pubs à la noix partout, dénaturé » : façades couvertes, banderoles, sapin et sol publicitaires, mâts rotatifs,
# vidéo-mapping pub sur la cathédrale au loin (c'est BlingCo qui dénature, pas une moquerie du monument).
# WC à 12 €, bretzel en cage « Tradition Certifiée », poubelles, holo géant de Marco CeKlair.
# Les façades alsaciennes restent respectées : c'est BlingCo qui les recouvre.
# Style toon (02/12/2026, docs/designs/style-toon.md) : mêmes éléments, volumes arrondis, couleurs franches, plus de noir ;
# façades en grès rose des Vosges et à colombages, fenêtres encadrées et éclairées (retour de Maxime du 23/11 : « lisible,
# matières réelles »). Repère local (avant la rotation de -90° de la racine) : jeu x = y local, jeu z = -71 + x local.
# Recalages pour le jeu (layout kleber) : sapin au pivot (6.5, -2.5) = jeu (-2.5, -64.5) (blocker, boules, Stork et
# Dylagne y sont réglés) ; façades reculées au fond (jeu z -84) et ouvertes au milieu devant la porte de l'estrade.
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\decor_kleber.py", encoding="utf-8").read())  (planches)
#   export : blender -b --factory-startup -P tools/blender/decor_kit.py -- decor_kleber kleber:decor_kleber
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
PINK, CYAN, VIO, GOLD, RED, DARK, GREEN = '#ff3a92', '#38f2ff', '#a98bff', '#ffc23a', '#ff2a46', '#2a2c44', '#3aff8a'
GRES, GRES_D, CREAM, TIMBER, ROOF, LIT, NIGHT = '#c4706a', '#94484c', '#f2e4c4', '#4a2c1c', '#8e3a30', '#ffd27a', '#34406a'
ADS = [PINK, CYAN, VIO, GOLD, GREEN, RED, '#ff8a1a']
XS, SAP = -13.2, (6.5, -2.5)  # ligne des façades (fond de la place), pied du sapin


def facade(b, parent, x, y, w, h, col, timber=False, clock=False):
    """Maison de la place : grès ou colombages, soubassement en grès, fenêtres encadrées (2 sur 3 éclairées), toit de tuiles
    (pignon sur la place pour les maisons à colombages), vitrine BlingCo au rez-de-chaussée."""
    f = b.piv('facade', (x, y, 0), parent)
    frame = GRES_D if timber else '#f6ead6'
    b.part('rbox', (1.2, w, h), (0, 0, h / 2), col, f, r2=0.06)
    b.part('rbox', (1.28, w + 0.06, 1.3), (0, 0, 0.65), GRES_D, f, r2=0.1)                    # soubassement en grès
    b.part('rbox', (0.1, w * 0.6, 0.8), (0.65, 0, 0.62), PINK, f, r2=0.3)                       # vitrine BlingCo
    b.part('rbox', (1.36, w + 0.14, 0.18), (0.02, 0, h), '#f6ead6' if timber else GRES_D, f, r2=0.4)  # corniche
    if timber:                                                                                 # pignon sur la place
        b.part('prism', (1.22, w, 2.0), (0, 0, h + 1.0), col, f)
        b.part('prism', (1.3, w + 0.36, 2.3), (-0.08, 0, h + 1.1), ROOF, f)
        b.part('rbox', (0.08, 0.12, 1.7), (0.62, 0, h + 0.85), TIMBER, f, r2=0.3)
    else:
        b.part('prism', (w + 0.12, 1.7, 1.6), (0, 0, h + 0.8), ROOF, f, rot=(0, 0, 90))
        b.part('rbox', (0.5, 0.6, 0.7), (0.45, 0, h + 0.5), col, f, r2=0.2)                     # lucarne
        b.part('rbox', (0.06, 0.34, 0.4), (0.71, 0, h + 0.46), LIT, f, r2=0.3)
    rows, cols = max(2, int((h - 1.6) // 1.45)), max(1, int(w // 0.95))
    for i in range(rows):
        for j in range(cols):
            yy, zz = -w / 2 + (j + 0.5) * w / cols, 1.95 + i * 1.45
            b.part('rbox', (0.1, 0.56, 0.78), (0.62, yy, zz), frame, f, r2=0.3)
            b.part('rbox', (0.1, 0.42, 0.62), (0.64, yy, zz), LIT if (i + j) % 3 else NIGHT, f, r2=0.3)
    if timber:                                                                                 # colombages
        for j in range(cols + 1):
            b.part('rbox', (0.08, 0.12, h - 1.3), (0.63, -w / 2 + j * w / cols, (h + 1.3) / 2), TIMBER, f, r2=0.3)
        for i in range(rows + 1):
            b.part('rbox', (0.08, w, 0.12), (0.63, 0, 1.3 + i * 1.45 - 0.07), TIMBER, f, r2=0.3)
    if clock:
        b.part('cyl', (1.0, 1.0, 0.08), (0.64, 0, h - 0.8), '#fbf4e4', f, rot=(0, 90, 0), seg=20)
        b.part('cyl', (1.12, 1.12, 0.06), (0.62, 0, h - 0.8), GOLD, f, rot=(0, 90, 0), seg=20)
        b.part('box', (0.04, 0.06, 0.36), (0.69, 0, h - 0.66), DARK, f)
        b.part('box', (0.04, 0.26, 0.06), (0.69, 0.1, h - 0.8), DARK, f)
    return f


def ad(b, parent, loc, w, h, c1, c2=GOLD):
    """Pub holo BlingCo (vers +X) : cadre sombre, écran, bandeau, ligne blanche."""
    a = b.piv('holo', loc, parent)
    b.part('rbox', (0.08, w + 0.14, h + 0.14), (0, 0, 0), DARK, a, r2=0.3)
    b.part('rbox', (0.06, w, h), (0.02, 0, 0), c1, a, r2=0.2)
    b.part('rbox', (0.05, w * 0.8, h * 0.26), (0.05, 0, h * 0.15), c2, a, r2=0.35)
    b.part('rbox', (0.05, w * 0.55, h * 0.12), (0.05, 0, -h * 0.22), '#fff8ee', a, r2=0.4)
    return a


def chalet(b, parent, x, y, rot, price_col):
    c = b.piv('chalet', (x, y, 0), parent)
    c.rotation_euler = (0, 0, math.radians(rot))
    b.part('rbox', (1.4, 2.0, 1.8), (0, 0, 0.9), '#8a5a3a', c, r2=0.12)                      # planches de bois
    b.part('prism', (2.3, 1.8, 0.9), (0, 0, 2.25), '#5a2e2a', c, rot=(0, 0, 90))              # toit
    b.part('rbox', (0.06, 2.2, 0.1), (-0.86, 0, 1.82), PINK, c, r2=0.4)                         # liseré néon
    b.part('rbox', (0.08, 1.6, 0.5), (-0.73, 0, 1.45), DARK, c, r2=0.3)                         # écran de prix
    b.part('rbox', (0.06, 1.2, 0.24), (-0.78, 0, 1.47), price_col, c, r2=0.35)                  # « 49 € » géant
    b.part('rbox', (0.34, 1.8, 0.12), (-0.8, 0, 1.0), '#c8a070', c, r2=0.35)                    # comptoir
    b.part('cyl', (0.09, 0.09, 0.14), (-0.86, 0.3, 1.13), '#fbf8f0', c, seg=10)                # minuscule gobelet
    b.part('rbox', (0.08, 0.22, 0.14), (-0.82, -0.7, 1.14), CYAN, c, r2=0.35)                   # terminal de paiement
    return c


def person(b, r, x, y, col, s=1.0, head='#e8b48c'):
    b.part('rbox', (0.44 * s, 0.48 * s, 1.1 * s), (x, y, 0.55 * s), col, r, r2=0.45)
    b.part('sph', (0.38 * s, 0.38 * s, 0.4 * s), (x, y, 1.3 * s), head, r)


def sapin(b, r):
    """LE SAPIN : sapin-écran géant (étages ronds), socle-borne payante, cimier logo BlingCo, mini-écrans pub."""
    t = b.piv('sapin', (SAP[0], SAP[1], 0), r)
    b.part('cyl', (3.2, 3.2, 0.8), (0, 0, 0.4), DARK, t, seg=24)                                # socle-borne payante
    b.part('cyl', (3.34, 3.34, 0.14), (0, 0, 0.8), GOLD, t, seg=24)
    b.part('rbox', (0.1, 0.8, 0.42), (1.6, 0, 0.45), CYAN, t, r2=0.3)                           # écran « PAYEZ »
    b.part('cyl', (0.7, 0.7, 0.8), (0, 0, 1.1), '#6a4228', t, seg=12)                           # tronc
    for k, (rad, z) in enumerate(((3.2, 2.0), (2.6, 4.2), (2.0, 6.2), (1.4, 8.0), (0.8, 9.6))):
        g = '#1f7a45' if k % 2 else '#26904f'
        b.part('cone', (rad * 2, rad * 2, 2.6), (0, 0, z), g, t, seg=20)
        b.part('sph', (rad * 2.04, rad * 2.04, 0.5), (0, 0, z - 1.2), g, t, seg=20)              # bord arrondi de l'étage
        for a in range(4):
            aa = math.radians(a * 90 + k * 40)
            b.part('sph', (0.22, 0.22, 0.22), (rad * 0.85 * math.cos(aa), rad * 0.85 * math.sin(aa), z - 0.9), [PINK, CYAN][a % 2], t)
    b.part('rbox', (0.16, 1.6, 1.0), (0, 0, 11.4), GOLD, t, r2=0.3)                             # cimier logo BlingCo
    b.part('rbox', (0.18, 1.2, 0.36), (0.01, 0, 11.4), '#6a34b8', t, r2=0.35)
    b.part('sph', (0.3, 0.3, 0.3), (0, 0, 12.05), GOLD, t)
    for k in range(18):                                                                          # sapin couvert de mini-écrans pub
        a, z = math.radians(k * 40), 2.0 + (k % 6) * 1.4
        rad = 2.75 - (k % 6) * 0.42
        e = b.piv('ecran_sapin', (rad * math.cos(a), rad * math.sin(a), z), t)
        e.rotation_euler = (0, 0, a)
        b.part('rbox', (0.06, 0.52, 0.38), (0, 0, 0), ADS[k % len(ADS)], e, r2=0.3)
    hm = b.piv('holo_marco', (SAP[0], SAP[1], 14.5), r)                                           # hologramme géant de Marco
    b.part('sph', (0.3, 2.4, 2.4), (0, 0, 0), CYAN, hm, seg=16)
    for dy in (-0.5, 0.5):
        b.part('rbox', (0.08, 0.32, 0.42), (0.14, dy, 0.32), '#0a6a80', hm, r2=0.45)               # yeux du holo
    b.part('cone', (2.2, 2.2, 1.6), (0, 0, 1.75), '#2a2c44', hm, seg=16)                         # bonnet noir
    b.part('sph', (0.34, 2.2, 1.3), (0.05, 0, -0.8), '#f4f6ff', hm, seg=16)                      # barbe
    b.part('rbox', (0.26, 3.6, 0.6), (0.1, 0, -1.9), PINK, hm, r2=0.35)                          # bulle du slogan


def kleber(b):
    r = b.piv('kleber')
    b.part('box', (30, 26, 0.1), (0, 0, -0.05), '#6e6880', r)                                  # dalles (sous le sol du jeu)
    # façades du fond (grès rose, colombages, grand immeuble ocre, bâtiment à horloge), ouvertes au milieu (porte de l'estrade)
    specs = [(3.0, 8, CREAM, True), (2.6, 9, GRES, False), (3.4, 13, '#e8a458', False),
             (2.2, 9, CREAM, True), (3.0, 10, GRES, False), (4.0, 11, '#e6d2b0', False)]
    y = -12.8
    for i, (w, h, col, tb) in enumerate(specs):
        y = 3.4 if i == 3 else y
        facade(b, r, XS, y + w / 2, w, h, col, timber=tb, clock=(i == 5))
        for k in range(int(h // 2.2)):                                                         # pubs plaquées (un étage sur deux)
            if (k + i) % 2 == 0:
                ad(b, r, (XS + 0.72, y + w / 2, 2.4 + k * 2.1), w * 0.8, 1.5, ADS[(i + k) % 7], ADS[(i + k + 3) % 7])
        y += w + 0.1
    for yy in (-8.1, 8.1):                                                                       # bandeaux défilants
        b.part('rbox', (0.1, 9.2, 0.5), (XS + 0.76, yy, 4.2), GOLD, r, r2=0.3)
        b.part('rbox', (0.1, 8.8, 0.2), (XS + 0.8, yy, 4.25), RED, r, r2=0.3)
    # flèche de la cathédrale au loin (grès rose, respectée), prise dans un vidéo-mapping publicitaire de BlingCo
    b.part('rbox', (2.0, 2.0, 22), (-16, 7, 11), '#a85a56', r, r2=0.08)
    for dy in (-1, 1):
        b.part('cyl', (0.4, 0.4, 24), (-15.1, 7 + dy, 12), '#b8645e', r, seg=10)                   # tourelles d'angle
    b.part('cone', (1.8, 1.8, 7), (-16, 7, 25.5), '#b8645e', r, seg=8)
    b.part('sph', (0.4, 0.4, 0.4), (-16, 7, 29.15), GOLD, r)
    for z in (6, 10, 14, 18):
        b.part('rbox', (0.06, 1.7, 2.2), (-14.97, 7, z), ADS[z % 7], r, r2=0.2)
    sapin(b, r)
    # chalets à prix exorbitants
    for i, (x, y, rr) in enumerate(((2, -9, 180), (2, -6.5, 180), (2, -4, 180), (2, -1.5, 180), (5, 3, 90), (2.5, 3, 90), (0, 3, 90))):
        chalet(b, r, x, y, rr, [RED, GOLD, PINK, GREEN][i % 4])
    # portiques-péages d'entrée, caméras sur mâts, drones pub, « neige » artificielle payante
    for y in (-11.5, 6.5):
        g = b.piv('peage', (6, y, 0), r)
        for dy in (-1.2, 1.2):
            b.part('rbox', (0.44, 0.44, 3.0), (0, dy, 1.5), '#3e4260', g, r2=0.3)
        b.part('rbox', (0.56, 3.1, 0.56), (0, 0, 3.0), DARK, g, r2=0.3)
        b.part('rbox', (0.6, 2.4, 0.3), (0, 0, 3.0), RED, g, r2=0.35)                            # « ENTRÉE 15 € »
        b.part('rbox', (0.12, 2.0, 0.1), (0, 0, 1.0), GOLD, g, r2=0.4)                            # tourniquet
    for (x, y) in ((4, -11), (4, 5), (-6, 1)):
        b.part('cyl', (0.14, 0.14, 5), (x, y, 2.5), '#5a5e78', r, seg=10)
        b.part('rbox', (0.46, 0.3, 0.3), (x + 0.2, y, 5.0), '#eceef6', r, r2=0.4)
        b.part('sph', (0.12, 0.12, 0.12), (x + 0.45, y, 5.0), RED, r)
    for (x, y, z) in ((0, -2, 7), (3, -8, 8.5), (-4, 2, 9)):
        d = b.piv('drone_pub', (x, y, z), r)
        b.part('rbox', (0.44, 0.44, 0.18), (0, 0, 0), DARK, d, r2=0.4)
        for dx, dy in ((0.26, 0.26), (0.26, -0.26), (-0.26, 0.26), (-0.26, -0.26)):
            b.part('cyl', (0.3, 0.3, 0.03), (dx, dy, 0.1), '#b0b8cc', d, seg=12)
        b.part('rbox', (0.05, 1.2, 0.6), (0, 0, -0.5), PINK, d, r2=0.25)                          # écran pub suspendu
    for k in range(30):                                                                          # « neige » de synthèse
        b.part('sph', (0.1, 0.1, 0.1), (((k * 37) % 20) - 8, ((k * 53) % 22) - 11, 3 + (k * 7) % 9), '#f4f8ff', r)
    for k in range(8):                                                                           # la file qui paie au péage
        person(b, r, 7.5 + (k % 2) * 0.4, -11.5 + k * 0.5, ['#3a4470', '#6a3048', '#3e5a48'][k % 3])
    tk = b.piv('ticker', (XS + 0.9, -7.5, 13.5), r)                                               # PLUS ABJECT : cours des prix en direct
    b.part('rbox', (0.12, 8, 2.4), (0, 0, 0), DARK, tk, r2=0.2)
    for i, (hh, c) in enumerate(((0.4, GREEN), (0.6, GREEN), (0.9, RED), (1.3, RED), (1.8, RED), (2.1, RED))):
        b.part('rbox', (0.12, 0.9, hh), (0.03, -3.2 + i * 1.1, -1.1 + hh / 2), c, tk, r2=0.25)
    b.part('rbox', (0.13, 2.4, 0.5), (0.04, 2.6, 0.7), GOLD, tk, r2=0.3)                          # « VIN CHAUD 79 € ▲ »
    b.part('rbox', (8, 1.2, 0.04), (2, 9.0, 0.03), GOLD, r, r2=0.3)                               # file VIP sur tapis doré
    for x in range(-2, 7, 2):
        for y in (8.3, 9.7):
            b.part('cyl', (0.1, 0.1, 0.9), (x, y, 0.45), GOLD, r, seg=10)
    for k in range(3):
        person(b, r, k * 2.2, 9.0, '#fbf8f0', 1.05)                                               # VIP en blanc, peu nombreux
    for x in range(-3, 9):
        b.part('rbox', (0.9, 0.1, 1.1), (x, 10.6, 0.55), '#9a9cac', r, r2=0.3)                     # barrières Vauban
    for k in range(16):                                                                          # le peuple parqué
        person(b, r, -3 + (k % 8) * 1.4, 11.2 + (k // 8) * 0.6, ['#3a4470', '#6a3048', '#3e5a48', '#5a4a3a'][k % 4])
    for (x, y, z) in ((-2, 4.5, 4.5), (3, -10, 5.5), (6, 2, 5)):                                 # écrans-yeux qui suivent les passants
        e = b.piv('ecran_oeil', (x, y, z), r)
        b.part('rbox', (0.12, 1.2, 0.8), (0, 0, 0), DARK, e, r2=0.3)
        b.part('cyl', (0.56, 0.56, 0.05), (0.07, 0, 0), '#fbf8f0', e, rot=(0, 90, 0), seg=16)
        b.part('cyl', (0.26, 0.26, 0.06), (0.09, 0.08, 0), RED, e, rot=(0, 90, 0), seg=12)
        b.part('cyl', (0.08, 0.08, 2.5), (0, 0, -1.6), '#5a5e78', e, seg=8)
    for (x, y) in ((0.5, -11), (0.5, 0.5), (4.0, -7.2)):                                         # bornes « AIR PUR 2 €/min »
        b.part('rbox', (0.44, 0.44, 1.4), (x, y, 0.7), '#3a3e58', r, r2=0.35)
        b.part('rbox', (0.06, 0.32, 0.3), (x + 0.23, y, 1.1), CYAN, r, r2=0.3)
        b.part('cyl', (0.08, 0.08, 0.5), (x, y + 0.25, 1.3), '#b0b8cc', r, rot=(30, 0, 0), seg=8)    # masque à air
    wc = b.piv('wc', (9.5, -8.5, 0), r)                                                          # toilettes à 12 €
    b.part('rbox', (1.2, 1.2, 2.3), (0, 0, 1.15), '#4a4e6a', wc, r2=0.15)
    b.part('rbox', (0.08, 0.9, 0.36), (-0.62, 0, 2.0), RED, wc, r2=0.35)                            # « WC 12 € »
    cg = b.piv('cage', (5, -9.5, 0), r)                                                          # bretzel en cage « Tradition Certifiée »
    b.part('rbox', (1.2, 1.2, 0.2), (0, 0, 0.1), GOLD, cg, r2=0.3)
    b.part('rbox', (1.2, 1.2, 0.12), (0, 0, 1.6), GOLD, cg, r2=0.3)
    for dx in (-0.5, -0.17, 0.17, 0.5):
        for dy in (-0.5, 0.5):
            b.part('cyl', (0.05, 0.05, 1.4), (dx, dy, 0.9), GOLD, cg, seg=8)
    b.pretzel((0, 0, 0.75), 0.9, '#c8843a', cg, rot=(0, 0, 90), bead=0.12)
    b.part('rbox', (0.06, 1.0, 0.26), (-0.62, 0, 1.85), GOLD, cg, r2=0.35)
    for (x, y) in ((1.0, -7.8), (6.5, 4.5)):                                                     # poubelles de gobelets à 49 €
        b.part('cyl', (0.6, 0.6, 0.9), (x, y, 0.45), '#2e7a4a', r, seg=14)
        for k in range(6):
            b.part('cyl', (0.13, 0.13, 0.17), (x + 0.15 * math.cos(k), y + 0.15 * math.sin(k), 0.95 + 0.05 * k), '#fbf8f0', r, seg=10)
    # ---- PUBS À LA NOIX PARTOUT : banderoles, pubs au sol, mâts publicitaires rotatifs ----
    for k, (y, z) in enumerate(((-9, 6.0), (-4, 7.0), (1, 6.5), (5, 7.5))):
        b.part('rbox', (14, 0.06, 0.8), (0, y, z), ADS[k], r, r2=0.2)
        b.part('rbox', (13, 0.08, 0.3), (0, y, z + 0.1), '#fff8ee', r, r2=0.3)
    for k in range(10):
        b.part('box', (1.6, 1.0, 0.02), (((k * 29) % 14) - 4, ((k * 41) % 20) - 10, 0.02), ADS[k % 7], r)
    for k, (x, y) in enumerate(((-5, -3), (-5, 4), (7, -8), (7, 8), (3, 6))):
        b.part('cyl', (0.16, 0.16, 6), (x, y, 3), '#5a5e78', r, seg=10)
        for j in range(3):
            b.part('rbox', (0.9, 0.9, 0.9), (x, y, 4.6 + j * 0.95), ADS[(k + j) % 7], r, rot=(0, 0, 45), r2=0.2)
    r.rotation_euler = (0, 0, math.radians(-90))  # façades tournées vers la caméra
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


sc = scene("S3K_decor_kleber", 1100, 900)
kleber(B(sc))
sprite_camera(sc, 1100, 8.0, yaw=-20, ppu=30)
sc.view_layers[0].update()  # caméra à jour avant le rendu (lumière toon)
p = os.path.join(SHEET_DIR, "decor_kleber.png"); render_to(sc, p)
cam = sc.camera  # vue du joueur à l'entrée de la salle du sapin (jeu 0, -57), vers l'Aubette
cam.data.type, cam.data.lens = 'PERSP', 22
cam.location, cam.rotation_euler = (0, -14.5, 4.0), (math.radians(84), 0, 0)
sc.view_layers[0].update()
p2 = os.path.join(SHEET_DIR, "decor_kleber_jeu.png"); render_to(sc, p2)
result = {"renders": [p, p2]}
