# Décors de nuit 2026 : Marché 2000 (Porte de l'Hôpital) et Le Kalt (salle + entrée rue la Fayette).
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\decors_nuit.py", encoding="utf-8").read())
# Planches : tools/blender/out/decor_marche2000.png, decor_kalt.png, decor_kalt_ext.png
# Export (définitions placées AVANT `def scene(`) :
#   blender -b --factory-startup -P tools/blender/decor_kit.py -- decors_nuit marche2000:decor_marche2000 kalt:decor_kalt kalt_exterieur:decor_kalt_ext
# Style toon (02/12/2026) : mêmes lieux et mêmes emplacements (le jeu place ces décors et lit le pivot `carre_vip_decor`),
# volumes plus épais aux arêtes arrondies, encadrements marqués, couleurs franches, aplats au lieu des motifs « bruit »,
# nuits bleu nuit (le Kalt reste « all black » mais en bleu nuit / anthracite, jamais en noir pur).
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
P = dict(bitume='#2e2c42', trottoir='#3e3c56', rail='#9a9ab4', enduit='#e2d8c2', acrotere='#aaa08e', cadre='#f6eedc',
         vitre='#22366a', rideau='#3c3352', rideau_l='#544a70', vio='#6a32c4', vio_glow='#b89cff', gold='#ffc63a',
         gold_d='#d99a1c', orange='#ff8a2a', off='#4a3424', bois='#a87a44', carton='#f0e6cc', navy='#30365e',
         lampe='#fff0b0', pole='#5a5e78', vert='#2f7a4a', vert_d='#246640', cyan='#46f2ff', pink='#ff4fa8',
         pink_l='#ffd0ea', red='#e0203e', white='#f6f2ea',
         beton='#2a2c3e', mur='#20223a', mur2='#24263e', ipn='#3e425e', flight='#2a2c40', steel='#9aa2bc',
         hp='#1e2032', hp_ring='#3a3e5a', crowd='#2e3250', crowd2='#383c5c', head='#40446a', blanc='#eeeae0',
         volet='#d8d2c2', bande='#e03a44', bardage='#c42c36', nervure='#94202a', skin='#d09a72', velvet='#c8183a')


def rb(b, size, loc, col, parent, bevel=0.08, rot=(0, 0, 0)):
    """Boîte arrondie à biseau fixe (en unités), pour les grands volumes de décor."""
    return b.part('rbox', size, loc, col, parent, rot=rot, r2=min(0.45, bevel / min(size)))


def rope(b, parent, a, c, sag, col, t=0.06):
    """Cordon de velours entre deux points (2 segments et un creux au milieu)."""
    m = ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2, (a[2] + c[2]) / 2 - sag)
    for p, q in ((a, m), (m, c)):
        d = [q[i] - p[i] for i in range(3)]
        L = math.sqrt(sum(v * v for v in d))
        yaw, pitch = math.degrees(math.atan2(d[1], d[0])), math.degrees(math.atan2(d[2], math.hypot(d[0], d[1])))
        b.part('cyl', (t, t, L + 0.03), tuple((p[i] + q[i]) / 2 for i in range(3)), col, parent, rot=(0, 90 - pitch, yaw), seg=8)


def marche2000(b):
    r = b.piv('marche2000')
    b.part('box', (14, 12, 0.1), (0, 0, -0.05), P['bitume'], r)                              # rue
    for y in (-0.6, 0.6):
        rb(b, (14, 0.1, 0.06), (2.2, y, 0.03), P['rail'], r, 0.02)                           # rails du tram
    rb(b, (14, 1.8, 0.14), (4.2, 0, 0.07), P['trottoir'], r, 0.05)                           # trottoir côté tram
    # station de tram Porte de l'Hôpital : abri + quai
    rb(b, (0.12, 3, 2.2), (4.8, -4.5, 1.1), '#4a78c0', r, 0.04)
    for y in (-6.0, -3.0):
        rb(b, (0.16, 0.16, 2.3), (4.8, y, 1.15), P['navy'], r, 0.05)
    rb(b, (1.3, 3.3, 0.16), (4.5, -4.5, 2.27), '#2a3e6a', r, 0.06)
    rb(b, (0.08, 1.2, 0.5), (4.87, -4.5, 1.6), P['cyan'], r, 0.03)                           # panneau horaires
    # immeuble du Marché 2000 (rez-de-chaussée commercial, toit plat, angle)
    bld = b.piv('immeuble', (-1.5, 0, 0), r)
    rb(b, (4, 9, 4.5), (-2, 0, 2.25), P['enduit'], bld, 0.14)                                # façade enduit
    rb(b, (4.1, 9.1, 0.3), (-2, 0, 4.55), P['acrotere'], bld, 0.1)                           # acrotère toit plat
    for y in (-3, -1, 1, 3):                                                                  # fenêtres d'étage (éteintes)
        rb(b, (0.1, 1.36, 1.06), (0.03, y, 3.3), P['cadre'], bld, 0.04)
        rb(b, (0.1, 1.16, 0.88), (0.06, y, 3.32), P['vitre'], bld, 0.04)
        rb(b, (0.2, 1.46, 0.1), (0.06, y, 2.78), P['acrotere'], bld, 0.03)
    rb(b, (0.24, 8.7, 0.22), (0.06, 0, 2.06), '#4a4060', bld, 0.06)                          # caisson du rideau
    rb(b, (0.12, 8.6, 2.0), (0.05, 0, 1.0), P['rideau'], bld, 0.04)                          # rideau métallique baissé
    for z in (0.4, 0.8, 1.2, 1.6):
        rb(b, (0.14, 8.6, 0.05), (0.06, 0, z), P['rideau_l'], bld, 0.02)
    rb(b, (0.14, 2.0, 1.8), (0.07, 2.6, 0.95), '#4a2470', bld, 0.05)                         # porte entrouverte (lumière violette)
    rb(b, (0.15, 1.6, 1.4), (0.08, 2.6, 0.95), P['vio_glow'], bld, 0.05)
    # enseigne « MARCHÉ 2000 » : lettres néon dont certaines éteintes (énigme du toit)
    rb(b, (0.1, 7.6, 0.82), (0.08, -0.22, 2.45), P['navy'], bld, 0.05)
    for i in range(10):
        on = i not in (2, 5, 7)
        rb(b, (0.12, 0.55, 0.6), (0.14, -3.6 + i * 0.75, 2.45), P['orange'] if on else P['off'], bld, 0.06)
    rb(b, (0.15, 0.7, 0.75), (0.15, 4.0, 2.45), P['gold'], bld, 0.06)                        # logo BlingCo « Nuit » rajouté
    rb(b, (0.16, 0.5, 0.15), (0.16, 4.0, 2.45), P['vio'], bld, 0.04)
    # nid de Stork sur l'enseigne d'angle
    b.part('cyl', (0.8, 0.8, 0.22), (-0.2, -4.4, 4.8), '#9a7240', bld, seg=16)
    b.part('cyl', (0.9, 0.9, 0.1), (-0.2, -4.4, 4.88), '#7a5630', bld, seg=16)
    for a in (20, 110, 200, 290):
        rb(b, (0.5, 0.06, 0.06), (-0.2 + 0.38 * math.cos(math.radians(a)), -4.4 + 0.38 * math.sin(math.radians(a)), 4.92),
           '#7a5630', bld, 0.02, rot=(0, 10, a + 70))
    b.part('sph', (0.26, 0.26, 0.24), (-0.2, -4.4, 5.0), P['white'], bld)
    # trottoir : palettes de faux produits « Tradition Certifiée », vigile-robot, réverbère, poubelles
    for x, y in ((1.0, -1.5), (1.0, 0.2), (1.6, -0.7)):
        rb(b, (0.9, 0.9, 0.12), (x, y, 0.06), P['bois'], r, 0.03)
        rb(b, (0.8, 0.8, 0.6), (x, y, 0.42), P['carton'], r, 0.06)
        rb(b, (0.82, 0.3, 0.2), (x, y, 0.55), P['gold'], r, 0.04)
    b.part('cyl', (0.14, 0.14, 4), (1.6, 3.8, 2), P['pole'], r, seg=12)
    rb(b, (0.56, 0.4, 0.16), (1.6, 3.8, 4.04), P['pole'], r, 0.06)
    b.part('sph', (0.42, 0.32, 0.16), (1.6, 3.8, 3.95), P['lampe'], r)
    rb(b, (0.36, 0.42, 0.6), (1.8, 1.8, 0.3), P['navy'], r, 0.1)                            # vigile-robot
    rb(b, (0.5, 0.62, 0.62), (1.8, 1.8, 0.9), P['vio'], r, 0.14)
    b.part('cyl', (0.5, 0.5, 0.44), (1.8, 1.8, 1.42), P['navy'], r, seg=16)
    b.part('cyl', (0.32, 0.32, 0.06), (2.06, 1.8, 1.42), '#fff6c0', r, rot=(0, 90, 0), seg=14)
    b.part('sph', (0.14, 0.14, 0.12), (1.8, 1.8, 1.7), P['red'], r)
    for y in (-4.5, -4.0):
        rb(b, (0.6, 0.45, 0.8), (0.9, y, 0.4), P['vert'], r, 0.08)                         # conteneurs
        rb(b, (0.64, 0.5, 0.08), (0.9, y, 0.83), P['vert_d'], r, 0.03)
    return r


def kalt(b):
    r = b.piv('kalt')
    b.part('box', (12, 12, 0.1), (0, 0, -0.05), P['beton'], r)                               # sol béton
    rb(b, (0.4, 12, 6), (-5, 0, 3), P['mur'], r, 0.06)                                       # mur du fond
    rb(b, (12, 0.4, 6), (0, 5.8, 3), P['mur2'], r, 0.06)                                     # mur latéral
    for y in (-3, 0, 3):
        rb(b, (0.3, 0.3, 6), (-4.6, y, 3), P['ipn'], r, 0.05)                               # poteaux IPN
    for x in (-3, 0, 3):
        rb(b, (0.25, 12, 0.35), (x, 0, 5.6), P['ipn'], r, 0.05)                             # poutres du plafond
    # scène DJ en caisses de transport (coins métal), platines, murs d'enceintes
    rb(b, (1.4, 3.5, 1.0), (-3.8, 0, 0.5), P['flight'], r, 0.08)
    for y in (-1.72, 1.72):
        rb(b, (0.08, 0.08, 1.0), (-3.12, y, 0.5), P['steel'], r, 0.02)
    rb(b, (0.06, 3.5, 0.08), (-3.12, 0, 0.94), P['steel'], r, 0.02)
    rb(b, (0.6, 1.6, 0.15), (-3.5, 0, 1.1), '#4a4e6a', r, 0.04)                              # platines
    for y in (-0.42, 0.42):
        b.part('cyl', (0.48, 0.48, 0.04), (-3.5, y, 1.19), P['hp'], r, seg=16)
    for y in (-2.5, 2.5):
        for z in (0.8, 2.1, 3.4):
            rb(b, (1.0, 1.2, 1.2), (-4.0, y, z), P['hp'], r, 0.08)
            b.part('cyl', (0.84, 0.84, 0.05), (-3.48, y, z), P['hp_ring'], r, rot=(0, 90, 0), seg=18)
            b.part('cyl', (0.56, 0.56, 0.06), (-3.47, y, z), P['flight'], r, rot=(0, 90, 0), seg=18)
            b.part('sph', (0.08, 0.18, 0.18), (-3.44, y, z), P['hp_ring'], r)
    # lumières : strobos blancs, lasers rouges, barre LED
    for y in (-3, 0, 3):
        rb(b, (0.3, 0.6, 0.25), (-1.0, y, 5.3), P['white'], r, 0.06)
    for a in (-35, -10, 15, 40):
        b.part('box', (9, 0.03, 0.03), (0.5, 0, 4.0), '#ff1a3c', r, rot=(0, 8, a))
    rb(b, (0.1, 11, 0.12), (-4.75, 0, 4.8), P['cyan'], r, 0.03)
    # LE CHOC : carré VIP doré posé au milieu de la piste, cordons rouges, néon rose (pivot lu par levels/kalt/piste.js)
    vip = b.piv('carre_vip_decor', (0.5, -1.0, 0), r)
    b.part('cyl', (3.2, 3.2, 0.26), (0, 0, 0.13), P['gold_d'], vip, seg=28)
    b.part('cyl', (3.3, 3.3, 0.06), (0, 0, 0.28), P['gold'], vip, seg=28)
    posts = [(1.45 * math.cos(math.radians(a)), 1.45 * math.sin(math.radians(a))) for a in range(0, 360, 45)]
    for x, y in posts:
        b.part('cyl', (0.1, 0.1, 0.9), (x, y, 0.75), P['gold'], vip, seg=10)
        b.part('sph', (0.17, 0.17, 0.17), (x, y, 1.22), P['gold'], vip)
    for (x0, y0), (x1, y1) in zip(posts, posts[1:] + posts[:1]):
        rope(b, vip, (x0, y0, 1.08), (x1, y1, 1.08), 0.16, P['velvet'], 0.07)
    rb(b, (0.8, 2.0, 0.45), (-0.45, 0, 0.53), P['gold'], vip, 0.14)                          # canapé doré
    rb(b, (0.32, 2.1, 0.8), (-0.8, 0, 0.75), P['gold'], vip, 0.12)
    for sg in (-1, 1):
        rb(b, (0.8, 0.22, 0.6), (-0.45, sg * 1.04, 0.6), P['gold'], vip, 0.1)
    for y in (-0.6, 0, 0.6):
        b.part('sph', (0.08, 0.08, 0.08), (-0.635, y, 0.8), P['gold_d'], vip)                # capitons
        if y:
            b.part('cyl', (0.06, 0.06, 2.0), (1.3, y, 1.1), P['gold'], vip, seg=8)           # mâts du néon
    rb(b, (0.08, 1.6, 0.38), (1.3, 0, 2.2), P['pink'], vip, 0.06)                            # néon « VIP »
    for a, y, w, h, z in ((22, -0.4, 0.06, 0.24, 2.2), (-22, -0.3, 0.06, 0.24, 2.2), (0, -0.02, 0.06, 0.24, 2.2),
                          (0, 0.25, 0.06, 0.24, 2.2), (0, 0.33, 0.16, 0.12, 2.26)):           # « VIP »
        rb(b, (0.03, w, h), (1.35, y, z), P['pink_l'], vip, 0.01, rot=(a, 0, 0))
    # public techno refoulé (silhouettes bleu nuit) au fond à droite
    for k in range(6):
        x, y = 3.8 + (k % 2) * 0.6, 1.5 + k * 0.6
        rb(b, (0.4, 0.42, 1.55), (x, y, 0.78), P['crowd'] if k % 2 else P['crowd2'], r, 0.15)
        b.part('sph', (0.32, 0.32, 0.34), (x, y, 1.75), P['head'], r)
    return r


def kalt_exterieur(b):
    """Entrée du Kalt rue la Fayette, d'après la photo de Maxime : bâtiment blanc à 2 niveaux et bandes de bardage
    rouge, allée vers la cour, hangar en bardage rouge au fond ; BlingCo y a ajouté tapis doré + cordon VIP."""
    r = b.piv('kalt_ext')
    b.part('box', (16, 14, 0.1), (0, 0, -0.05), P['bitume'], r)
    rb(b, (16, 1.6, 0.12), (3.6, 0, 0.06), P['trottoir'], r, 0.05)                          # trottoir
    bl = b.piv('bat_blanc', (0, -3, 0), r)
    rb(b, (5, 7, 5.4), (-0.5, 0, 2.7), P['blanc'], bl, 0.14)                                 # bâtiment blanc
    rb(b, (5.2, 7.2, 0.24), (-0.5, 0, 5.5), P['acrotere'], bl, 0.08)                        # corniche
    rb(b, (0.12, 7.05, 0.5), (2.0, 0, 0.25), '#948c7e', bl, 0.04)                            # soubassement
    for z in (1.6, 3.9):
        for i, y in enumerate((-2.6, -1.3, 0, 1.3, 2.6)):
            rb(b, (0.1, 0.84, 1.14), (2.02, y, z), P['cadre'], bl, 0.04)                    # encadrement
            rb(b, (0.1, 0.76, 0.6), (2.04, y, z + 0.22), P['volet'], bl, 0.03)              # volet roulant
            rb(b, (0.1, 0.76, 0.46), (2.05, y, z - 0.3), P['vitre'], bl, 0.03)              # vitre
            if i < 4:
                rb(b, (0.1, 0.45, 1.3), (2.03, y + 0.65, z), P['bande'], bl, 0.04)          # bandes rouges
    rb(b, (0.6, 1.0, 0.1), (2.3, 3.0, 3.4), P['ipn'], bl, 0.03)                             # petit balcon
    rb(b, (0.07, 1.0, 0.5), (2.6, 3.0, 3.65), P['bande'], bl, 0.03)
    # allée + portail grillagé + vélos + poubelle jaune
    rb(b, (6, 2.6, 0.06), (-1, 1.8, 0.03), '#40404e', r, 0.02)
    rb(b, (0.07, 1.4, 1.3), (2.6, 1.2, 0.65), '#a0a0b4', r, 0.03)                            # portail ouvert
    for k in range(4):
        rb(b, (0.08, 0.04, 1.2), (2.6, 0.6 + k * 0.4, 0.65), '#7a7a90', r, 0.015)
    rb(b, (0.5, 0.5, 0.9), (2.6, 0.2, 0.45), '#3a404e', r, 0.08)
    rb(b, (0.54, 0.54, 0.08), (2.6, 0.2, 0.92), '#ffd23f', r, 0.03)                         # couvercle jaune
    for k in range(3):
        b.part('cyl', (0.5, 0.5, 0.04), (0.6, 2.2 + k * 0.3, 0.3), '#2e3044', r, rot=(90, 0, 0), seg=16)
        b.part('cyl', (0.16, 0.16, 0.05), (0.6, 2.2 + k * 0.3, 0.3), P['steel'], r, rot=(90, 0, 0), seg=10)
    # hangar en bardage rouge au fond (la salle)
    hg = b.piv('hangar', (-5, 2, 0), r)
    rb(b, (6, 6, 3.6), (0, 0, 1.8), P['bardage'], hg, 0.1)
    for y in range(-2, 3):
        rb(b, (6.06, 0.07, 3.6), (0, y * 1.2, 1.8), P['nervure'], hg, 0.02)                  # nervures du bardage
    rb(b, (6.1, 6.1, 0.14), (0, 0, 3.62), P['nervure'], hg, 0.05)
    rb(b, (0.12, 2.2, 2.6), (3.05, -0.5, 1.3), '#22243a', hg, 0.05)                          # porte de la salle
    rb(b, (0.14, 2.0, 0.12), (3.08, -0.5, 2.72), P['cyan'], hg, 0.03)                       # néon cyan discret
    rb(b, (4, 0.4, 6), (-0.5, 3.4, 3), '#eae6dc', r, 0.1)                                    # mur pignon de droite
    # BlingCo : tapis doré + potelets + cordon rouge + néon rose « VIP » qui jurent avec le lieu
    rb(b, (4.5, 1.2, 0.04), (0.6, 1.8, 0.07), P['gold'], r, 0.015)
    xs = (-1.2, 0.2, 1.6, 3.0)
    for y in (1.1, 2.5):
        for x in xs:
            b.part('cyl', (0.1, 0.1, 0.8), (x, y, 0.45), P['gold'], r, seg=10)
            b.part('sph', (0.15, 0.15, 0.15), (x, y, 0.88), P['gold'], r)
        for x0, x1 in zip(xs, xs[1:]):
            rope(b, r, (x0, y, 0.74), (x1, y, 0.74), 0.1, P['velvet'], 0.06)
    rb(b, (0.08, 1.6, 0.42), (2.7, 1.8, 2.6), P['pink'], r, 0.06)                            # néon « VIP »
    # la file : peuple techno refoulé sur le trottoir, physio BlingCo
    for k in range(7):
        x, y = 3.4 + (k % 2) * 0.3, -1.0 - k * 0.65
        rb(b, (0.36, 0.38, 1.5), (x, y, 0.82), P['crowd'] if k % 2 else P['crowd2'], r, 0.14)
        b.part('sph', (0.32, 0.32, 0.34), (x, y, 1.8), ['#d09a72', '#a86c48', '#e8b48c', '#7a4c30'][k % 4], r)
    rb(b, (0.6, 0.76, 1.62), (2.9, 0.6, 0.81), '#2c3150', r, 0.16)                            # physio
    rb(b, (0.64, 0.8, 0.16), (2.9, 0.6, 1.3), P['gold'], r, 0.05)                            # brassard doré BlingCo
    b.part('sph', (0.36, 0.36, 0.4), (2.9, 0.6, 1.8), P['skin'], r)
    # parking en face (quelques voitures) + lampadaire
    for k, col in enumerate(('#4a6aa8', '#8a8aa0', '#3e4466', '#b03a3a')):
        x, y = 7.2, -5 + k * 2.4
        rb(b, (1.8, 0.9, 0.42), (x, y, 0.33), col, r, 0.14)
        rb(b, (1.0, 0.82, 0.34), (x - 0.1, y, 0.68), col, r, 0.12)
        rb(b, (0.92, 0.84, 0.22), (x - 0.1, y, 0.7), '#2a3a64', r, 0.06)                     # vitres
        for dx in (-0.55, 0.55):
            b.part('cyl', (0.3, 0.3, 0.92), (x + dx, y, 0.15), '#262838', r, rot=(90, 0, 0), seg=14)
    b.part('cyl', (0.14, 0.14, 4.2), (4.6, 4.5, 2.1), P['pole'], r, seg=12)
    rb(b, (0.56, 0.4, 0.16), (4.6, 4.5, 4.24), P['pole'], r, 0.06)
    b.part('sph', (0.42, 0.32, 0.16), (4.6, 4.5, 4.15), P['lampe'], r)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


def shoot(sc, name, cz, yaw, ppu):
    sprite_camera(sc, 1100, cz, yaw=yaw, ppu=ppu)
    sc.view_layers[0].update()  # sinon la lumière toon lit une matrice de caméra périmée
    p = os.path.join(SHEET_DIR, name); render_to(sc, p)
    return p


renders = []
for fn, name, cz, yaw, ppu in ((marche2000, 'decor_marche2000', 2.0, 74, 80), (kalt, 'decor_kalt', 2.3, 30, 85),
                               (kalt_exterieur, 'decor_kalt_ext', 2.2, 70, 62)):
    sc = scene("S3K_" + name, 1100, 700)
    fn(B(sc))
    renders.append(shoot(sc, name + ".png", cz, yaw, ppu))
result = {"renders": renders}
