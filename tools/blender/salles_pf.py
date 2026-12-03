# Niveau 1 (Petite France, futur) : pièces propres aux salles + objet + PNJ. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\salles_pf.py", encoding="utf-8").read())
# ou en arrière-plan : blender -b --factory-startup --python tools/blender/salles_pf.py
# Produit tools/blender/out/<pièce>.png (+ <pnj>_face.png) et, si EXPORT, assets/models/<pièce>.glb.
# Style toon (02/12/2026, docs/designs/style-toon.md) : mêmes pièces, mêmes encombrements, mêmes pivots lus par le jeu
# (lid, arm, gate, wheel, target, deck, rig des PNJ), maillage 'screen' de la cible, voyant = seule sphère de la borne,
# rouge laser (#ff1a3c) réservé à ce qui s'éteint / se recolore. Les maillages d'un même pivot sont fusionnés à l'export.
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
os.makedirs(SHEET_DIR, exist_ok=True)


# ------------------------------------------------------------------ salle 3 : Ponts Couverts
def tour_peage(b):
    """Tour des Ponts Couverts (grès, chaînages d'angle, toit pyramidal) devenue péage « PASSAGE PATRIMOINE 12 € »."""
    r = b.piv('root')
    b.part('box', (3.2, 3.2, 9.0), (0, 0, 4.5), tx('gres', 2.0), r)                               # tour carrée
    b.part('box', (3.4, 3.4, 0.5), (0, 0, 0.25), GRES_D, r)                                        # soubassement
    for i in range(10):                                                                            # chaînages d'angle
        k = 0.55 if i % 2 else 0.35
        for sx in (-1, 1):
            for sy in (-1, 1):
                b.part('box', (k if i % 2 else 0.52, 0.52 if i % 2 else k, 0.4), (sx * 1.38, sy * 1.38, 0.75 + i * 0.84), GRES_L, r)
    b.part('rbox', (3.6, 3.6, 0.3), (0, 0, 9.05), GRES_L, r)                                      # corniche
    pyramid(b, 3.8, 3.4, (0, 0, 9.2), tx('tuiles', 1.2), r)                                        # toit pyramidal
    b.part('cyl', (0.14, 0.14, 0.5), (0, 0, 12.75), METAL, r)                                      # épi de faîtage
    b.part('rbox', (0.22, 0.22, 0.2), (0, 0, 12.9), GOLD, r)
    b.part('box', (0.7, 0.8, 0.8), (1.15, 0, 10.6), '#f2e4c8', r)                                  # lucarne
    b.part('prism', (0.95, 1.0, 0.5), (1.2, 0, 11.25), tx('tuiles', 1.2), r)
    b.part('box', (0.06, 0.45, 0.45), (1.52, 0, 10.55), WARM, r)
    for side in range(3):                                                                          # fenêtres éclairées
        a = math.radians(90 + side * 90)
        for z in (4.6, 7.4):
            loc = (1.62 * math.cos(a), 1.62 * math.sin(a), z)
            b.part('rbox', (0.7, 0.12, 1.0) if side % 2 == 0 else (0.12, 0.7, 1.0), loc, GRES_L, r)
            b.part('box', (0.42, 0.14, 0.7) if side % 2 == 0 else (0.14, 0.42, 0.7), loc, WARM, r)
    for z in (3.4, 6.0):                                                                           # meurtrières… devenues caméras
        b.part('box', (0.1, 0.24, 0.8), (1.62, 0.9, z), NAVY, r)
        b.part('rbox', (0.22, 0.2, 0.16), (1.7, 0.9, z + 0.46), METAL, r)
        b.part('sph', (0.16, 0.16, 0.16), (1.8, 0.9, z + 0.42), RED, r)
    b.part('rbox', (0.16, 2.5, 1.4), (1.66, 0, 7.6), NAVY, r)                                     # écran géant
    b.part('box', (0.1, 2.1, 0.3), (1.74, 0, 7.95), GOLD, r)                                       # « PASSAGE PATRIMOINE »
    b.part('box', (0.1, 1.2, 0.5), (1.74, 0, 7.35), PINK, r)                                       # « 12 € »
    b.part('box', (0.1, 1.5, 2.0), (1.62, 0, 1.0), BOIS_D, r)                                      # porte en arc
    b.part('cyl', (1.5, 1.5, 0.1), (1.62, 0, 2.0), BOIS_D, r, rot=(0, 90, 0), seg=14)
    for y in (-0.88, 0.88):
        b.part('box', (0.14, 0.26, 2.2), (1.64, y, 1.1), GRES_L, r)                                # piédroits
    for y in (-1.1, 1.1):                                                                          # tourniquets
        b.part('rbox', (0.5, 0.32, 1.0), (2.2, y, 0.5), METAL, r)
        b.part('rbox', (0.62, 0.08, 0.08), (2.2, y - 0.34 * (1 if y > 0 else -1), 0.85), CYAN, r)
        b.part('rbox', (0.06, 0.22, 0.18), (2.47, y, 0.92), GOLD, r)                               # lecteur de carte
    return r


def herse_laser(b):
    """Porche en grès + barreaux laser BlingCo (seul le rouge #ff1a3c s'éteint à l'ouverture)."""
    r = b.piv('root')
    for y in (-2.0, 2.0):
        b.part('box', (0.56, 0.5, 3.15), (0, y, 1.58), tx('gres', 1.6), r)                         # piliers
        b.part('rbox', (0.62, 0.56, 0.22), (0, y, 0.11), GRES_D, r)                                # bases
        b.part('rbox', (0.62, 0.56, 0.16), (0, y, 3.08), GRES_L, r)                                # chapiteaux
    b.part('box', (0.56, 4.5, 0.5), (0, 0, 3.4), tx('gres', 1.6), r)                               # linteau
    b.part('rbox', (0.4, 3.7, 0.2), (0, 0, 2.94), METAL, r)                                        # émetteur
    b.part('rbox', (0.05, 1.4, 0.3), (0.3, 0, 3.4), GOLD, r)                                       # plaque BlingCo
    b.part('box', (0.03, 1.1, 0.07), (0.33, 0, 3.4), NAVY, r)
    for i in range(7):                                                                             # barreaux laser
        y = -1.5 + i * 0.5
        b.part('rbox', (0.09, 0.09, 2.7), (0, y, 1.5), RED, r)
        b.part('rbox', (0.16, 0.16, 0.08), (0, y, 2.82), RED, r)
        b.part('rbox', (0.2, 0.2, 0.08), (0, y, 0.04), METAL_D, r)                                # socles (restent)
    b.part('sph', (0.18, 0.18, 0.18), (0.28, 0, 3.0), RED, r)                                      # voyant
    return r


def pont(b):
    """Pont bas de l'écluse : grès, tablier pavé, parapets, piles à avant-becs (la barque passe entre les piles)."""
    r = b.piv('root')
    b.part('box', (8.0, 4.0, 0.5), (0, 0, -0.25), tx('paves', 1.2), r)                             # tablier
    for y in (-2.08, 2.08):
        b.part('box', (8.0, 0.32, 0.8), (0, y, 0.4), tx('gres', 1.6), r)                           # parapets
        b.part('rbox', (8.0, 0.42, 0.14), (0, y, 0.86), GRES_L, r)                                 # couvertines
        b.part('rbox', (8.0, 0.1, 0.06), (0, y, 0.95), CYAN, r)                                    # néon BlingCo
        b.part('rbox', (8.0, 0.2, 0.24), (0, y * 0.985, -0.38), GRES_L, r)                         # bandeau du tablier
    for x in (-2.0, 2.0):                                                                          # piles
        b.part('box', (1.2, 4.0, 2.4), (x, 0, -1.7), tx('gres', 1.6), r)
        for y in (-2.0, 2.0):
            b.part('box', (0.6, 0.6, 2.0), (x, y, -1.9), GRES_D, r, rot=(0, 0, 45))                # avant-becs
    b.part('box', (8.0, 0.25, 0.02), (0, 0, 0.01), GOLD, r)                                        # bande de guidage
    return r


# ------------------------------------------------------------------ salle 2 : l'Écluse
def vanne(b):
    """Vanne d'écluse : bajoyers en grès, porte en bois (pivot 'gate'), passerelle, volant rouge (pivot 'wheel')."""
    r = b.piv('root')
    for y in (-1.6, 1.6):
        b.part('box', (1.0, 0.6, 3.6), (0, y, 0.8), tx('gres', 1.6), r)                            # bajoyers
        b.part('rbox', (1.05, 0.66, 0.16), (0, y, 2.62), GRES_L, r)
    gate = b.piv('gate', (0, 0, 0), r)                                                             # pivot animable (montée)
    b.part('box', (0.3, 2.6, 2.4), (0, 0, 0.6), BOIS, gate)
    for i in range(4):
        b.part('box', (0.32, 0.05, 2.4), (0, -0.975 + i * 0.65, 0.6), BOIS_D, gate)                # joints des planches
    for z in (-0.3, 0.6, 1.5):
        b.part('rbox', (0.38, 2.6, 0.16), (0, 0, z), METAL, gate)                                  # ferrures
    b.part('rbox', (0.6, 3.8, 0.24), (0, 0, 2.86), METAL, r)                                       # passerelle
    for y in (-1.2, 1.2):
        b.part('rbox', (0.08, 0.08, 0.7), (-0.25, y, 3.3), METAL_L, r)                             # garde-corps
    b.part('rbox', (0.08, 2.5, 0.08), (-0.25, 0, 3.64), METAL_L, r)
    b.part('rbox', (0.22, 0.24, 0.5), (-0.02, 0, 3.2), METAL_D, r)                                 # support du volant
    whl = b.piv('wheel', (0.2, 0, 3.4), r)                                                         # volant (animable)
    for i in range(12):
        a = i * 30
        b.part('rbox', (0.1, 0.24, 0.1), (0, 0.4 * math.cos(math.radians(a)), 0.4 * math.sin(math.radians(a))), RED, whl, rot=(a + 90, 0, 0))
    for a in (0, 60, 120):
        b.part('box', (0.06, 0.8, 0.07), (0, 0, 0), '#c8102e', whl, rot=(a, 0, 0))
    b.part('cyl', (0.2, 0.2, 0.16), (0, 0, 0), GOLD, whl, rot=(0, 90, 0))
    b.part('rbox', (0.3, 0.6, 0.42), (-0.2, 1.1, 3.2), METAL, r)                                   # boîtier BlingCo
    b.part('rbox', (0.04, 0.42, 0.22), (-0.04, 1.1, 3.25), PINK, r)
    for i, c in enumerate((CYAN, CYAN, RED)):                                                      # jauge 3 niveaux d'eau
        b.part('rbox', (0.06, 0.34, 0.4), (0.52, -1.6, 0.0 + i * 0.6), c, r)
    return r


def levier(b):
    r = b.piv('root')
    b.part('rbox', (0.66, 0.66, 0.14), (0, 0, 0.07), METAL_D, r)                                  # socle
    b.part('rbox', (0.56, 0.56, 0.84), (0, 0, 0.56), METAL, r)                                     # caisson
    b.part('rbox', (0.6, 0.6, 0.12), (0, 0, 0.97), METAL_L, r)
    b.part('rbox', (0.04, 0.36, 0.3), (0.29, 0, 0.62), CYAN, r)                                    # écran
    b.part('box', (0.02, 0.07, 0.18), (0.31, 0, 0.62), NAVY, r)                                    # flèche « tirer »
    b.part('box', (0.02, 0.18, 0.06), (0.31, 0, 0.56), NAVY, r)
    b.part('rbox', (0.16, 0.46, 0.08), (0, 0, 1.03), NAVY, r)                                      # fente du levier
    arm = b.piv('arm', (0, 0, 1.0), r)                                                             # pivot animable
    arm.rotation_euler = (math.radians(30), 0, 0)
    b.part('cyl', (0.2, 0.2, 0.12), (0, 0, 0.04), METAL_D, arm, rot=(0, 90, 0))
    b.part('cyl', (0.12, 0.12, 0.9), (0, 0, 0.46), METAL_L, arm)
    b.part('sph', (0.32, 0.32, 0.32), (0, 0, 0.98), RED, arm)                                      # pommeau
    return r


def barque(b):
    """Barque à fond plat (bois), pont à hauteur TUNING.boat.deck (0,3), moteur autonome et borne « 2 €/min »."""
    r = b.piv('root')
    b.part('rbox', (2.4, 1.8, 0.5), (0, 0, 0.0), BOIS, r)                                          # coque
    for sg in (-1, 1):
        b.part('cyl', (1.2, 1.8, 0.5), (sg * 1.2, 0, 0.0), BOIS, r, seg=16)                        # bouts arrondis
        b.part('cyl', (1.3, 1.9, 0.12), (sg * 1.2, 0, 0.34), BOIS_L, r, seg=16)                    # plat-bord
        b.part('rbox', (2.4, 0.05, 0.06), (0, sg * 0.91, 0.12), CYAN, r)                           # liseré néon
    b.part('rbox', (2.4, 1.9, 0.12), (0, 0, 0.34), BOIS_L, r)
    b.part('box', (3.0, 1.5, 0.06), (0, 0, 0.27), '#c99058', r)                                    # plancher (dessus à 0,3)
    for y in (-0.5, 0.0, 0.5):
        b.part('box', (3.0, 0.03, 0.065), (0, y, 0.27), BOIS, r)
    b.part('rbox', (0.6, 0.7, 0.55), (-1.45, 0, 0.6), METAL, r)                                    # moteur autonome
    b.part('rbox', (0.05, 0.44, 0.22), (-1.14, 0, 0.66), PINK, r)
    b.part('rbox', (0.14, 0.12, 0.42), (1.74, 0, 0.42), BOIS_L, r, rot=(0, -28, 0))               # étrave
    b.part('cyl', (0.36, 0.36, 0.1), (-0.9, 0.5, 0.37), '#e8d8a8', r)                             # rouleau de corde
    b.part('cyl', (0.12, 0.12, 0.25), (1.45, 0, 0.42), METAL, r)                                   # borne « 2 €/min »
    b.part('rbox', (0.24, 0.4, 0.28), (1.45, 0, 0.66), GOLD, r)
    b.part('box', (0.04, 0.26, 0.12), (1.58, 0, 0.7), NAVY, r)
    return r


# ------------------------------------------------------------------ salle 4 : Barrage Vauban
def arche_barrage(b):
    """Arche du Barrage Vauban en grès (claveaux), terrasse devenue « Rooftop Premium » en porte-à-faux vitré."""
    r = b.piv('root')
    b.part('box', (3.0, 5.6, 6.0), (0, 0, 3.0), tx('gres', 2.0), r)                                # maçonnerie
    b.part('box', (0.04, 2.6, 3.0), (1.51, 0, 1.5), NAVY, r)                                       # arche (ombre)
    b.part('cyl', (2.6, 2.6, 0.04), (1.51, 0, 3.0), NAVY, r, rot=(0, 90, 0), seg=20)
    b.part('box', (0.05, 2.3, 0.08), (1.53, 0, 0.35), '#5fb8e8', r)                                # reflets de l'Ill
    b.part('box', (0.05, 1.4, 0.06), (1.53, 0.3, 0.6), '#5fb8e8', r)
    for i in range(9):                                                                             # claveaux
        a = math.radians(i * 22.5)
        b.part('box', (0.14, 0.42 if i % 2 else 0.36, 0.5), (1.55, 1.55 * math.cos(a), 3.0 + 1.55 * math.sin(a)), GRES_L, r, rot=(i * 22.5 + 90, 0, 0))
    for y in (-1.45, 1.45):
        b.part('box', (0.12, 0.5, 0.6), (1.54, y, 0.3), GRES_D, r)                                 # socles des piédroits
    for y in (-2.0, 2.0):
        b.part('box', (0.08, 0.5, 0.8), (1.52, y, 5.1), NAVY, r)                                   # jours de la galerie
    b.part('rbox', (3.3, 5.6, 0.22), (0, 0, 6.08), GRES_L, r)                                      # corniche
    b.part('box', (0.06, 5.6, 0.06), (1.66, 0, 5.96), PINK, r)                                     # néon « Premium »
    b.part('box', (3.2, 5.6, 0.2), (0, 0, 6.28), tx('paves', 1.2), r)                              # terrasse
    b.part('box', (1.6, 5.6, 0.2), (2.4, 0, 6.28), METAL_D, r)                                     # porte-à-faux BlingCo
    b.part('box', (0.08, 5.6, 0.08), (3.2, 0, 6.14), PINK, r)
    for y in (-1.9, 1.9):
        b.part('box', (1.9, 0.14, 0.14), (2.3, y, 5.65), METAL, r, rot=(0, -38, 0))                # jambes de force
    b.part('box', (0.06, 5.6, 0.78), (3.16, 0, 6.77), GLASS_L, r)                                  # garde-corps vitré
    for y in (-1.6, 1.2):
        b.part('box', (0.07, 0.1, 0.6), (3.17, y, 6.8), '#ffffff', r, rot=(30, 0, 0))              # reflets
    b.part('rbox', (0.12, 5.6, 0.07), (3.16, 0, 7.19), GOLD, r)
    return r


def cible_tpe(b):
    """Cible-TPE : terminal de paiement dans un anneau (rouge = recoloré selon la clé), écran nommé 'screen'."""
    r = b.piv('root')
    b.part('cyl', (0.3, 0.3, 0.08), (0, 0, 0.04), METAL_D, r)
    b.part('cyl', (0.12, 0.12, 1.12), (0, 0, 0.6), METAL, r)
    head = b.piv('target', (0, 0, 1.5), r)                                                         # pivot animable (touchée)
    b.part('rbox', (0.2, 0.4, 0.62), (0, 0, -0.02), METAL_L, head)
    scr = b.part('rbox', (0.04, 0.32, 0.2), (0.1, 0, 0.13), PINK, head)
    scr.name = 'screen'
    for i in range(6):                                                                             # clavier
        b.part('rbox', (0.03, 0.08, 0.06), (0.1, -0.09 + (i % 3) * 0.09, -0.07 - (i // 3) * 0.09), CYAN if i else GOLD, head)
    b.part('rbox', (0.12, 0.26, 0.04), (0, 0, 0.3), NAVY, head)                                    # fente carte
    for i in range(14):                                                                            # anneau-cible
        a = i * 360 / 14
        b.part('rbox', (0.08, 0.2, 0.1), (0.04, 0.4 * math.cos(math.radians(a)), 0.4 * math.sin(math.radians(a))), RED, head, rot=(a + 90, 0, 0))
    for y in (-0.3, 0.3):
        b.part('rbox', (0.06, 0.16, 0.06), (0.02, y, 0), METAL, head)
    return r


def vitre(b):
    r = b.piv('root')
    for y in (-1.0, 1.0):
        b.part('rbox', (0.12, 0.12, 2.4), (0, y, 1.2), METAL, r)
    b.part('rbox', (0.12, 2.12, 0.12), (0, 0, 2.4), METAL, r)
    b.part('rbox', (0.12, 2.12, 0.1), (0, 0, 0.05), METAL_D, r)
    b.part('box', (0.04, 1.9, 2.25), (0, 0, 1.2), GLASS_L, r)                                      # vitre anti-écharpe
    for y, w, l in ((-0.45, 0.14, 1.0), (-0.15, 0.07, 0.7)):
        b.part('box', (0.05, w, l), (0.01, y, 1.55), '#ffffff', r, rot=(32, 0, 0))                 # reflets
    b.part('rbox', (0.05, 1.2, 0.1), (0.02, 0, 1.95), CYAN, r)
    b.part('rbox', (0.05, 0.7, 0.14), (0.02, 0, 0.5), GOLD, r)                                     # étiquette « ANTI-ÉCHARPE »
    return r


# ------------------------------------------------------------------ salles 1-3 : petits props
def borne(b):
    r = b.piv('root')
    b.part('rbox', (0.53, 0.53, 0.14), (0, 0, 0.07), METAL_D, r)
    b.part('rbox', (0.44, 0.44, 1.08), (0, 0, 0.66), METAL, r)
    b.part('rbox', (0.5, 0.5, 0.12), (0, 0, 1.22), METAL_L, r)
    b.part('rbox', (0.05, 0.34, 0.42), (0.22, 0, 0.9), CYAN, r)                                    # logo sans contact
    for i in range(3):
        b.part('box', (0.03, 0.08 + i * 0.07, 0.04), (0.25, 0, 0.82 + i * 0.08), NAVY, r)
    b.part('rbox', (0.04, 0.22, 0.06), (0.23, 0, 0.58), GOLD, r)                                   # fente carte
    b.part('cyl', (0.14, 0.14, 0.08), (0, 0, 1.3), METAL_D, r)
    b.part('sph', (0.22, 0.22, 0.2), (0, 0, 1.36), GOLD, r)                                        # voyant (seule sphère)
    return r


def cage(b):
    """Cage dorée « TRADITION CERTIFIÉE® » (même encombrement 2 × 2 × 2,7), où BlingCo expose la winstubière."""
    r = b.piv('root')
    b.part('cyl', (2.0, 2.0, 0.2), (0, 0, 0.1), METAL, r, seg=16)
    b.part('cyl', (2.0, 2.0, 0.08), (0, 0, 0.24), GOLD, r, seg=16)
    for i in range(16):                                                                            # barreaux
        a = math.radians(i * 22.5)
        b.part('cyl', (0.07, 0.07, 2.1), (0.93 * math.cos(a), 0.93 * math.sin(a), 1.3), GOLD, r, seg=6)
    b.part('cyl', (2.0, 2.0, 0.12), (0, 0, 2.36), GOLD, r, seg=16)
    b.part('cone', (2.0, 2.0, 0.22), (0, 0, 2.53), METAL, r, seg=16, r2=0.18)                      # dôme
    b.part('rbox', (0.16, 0.16, 0.08), (0, 0, 2.66), GOLD, r)
    b.part('rbox', (0.07, 1.3, 0.4), (0.97, 0, 2.02), NAVY, r)                                     # « TRADITION CERTIFIÉE »
    b.part('box', (0.04, 1.1, 0.09), (1.0, 0, 2.08), PINK, r)
    b.part('box', (0.04, 0.8, 0.05), (1.0, 0, 1.94), GOLD, r)
    b.part('rbox', (0.08, 0.2, 0.22), (0.99, 0, 1.0), GOLD, r)                                     # cadenas
    b.part('cyl', (0.04, 0.16, 0.16), (0.99, 0, 1.13), METAL_L, r, rot=(0, 90, 0))
    return r


def coffre(b):
    r = b.piv('root')
    b.part('rbox', (1.0, 1.4, 0.68), (0, 0, 0.34), BOIS, r, r2=0.14)
    for z in (0.24, 0.46):
        b.part('box', (0.03, 1.2, 0.03), (0.5, 0, z), BOIS_D, r)                                   # planches
    lid = b.piv('lid', (-0.5, 0, 0.68), r)                                                         # pivot animable
    half_cyl(b, 1.42, 0.51, 0.32, (0.5, 0, 0), BOIS, lid)                                          # couvercle bombé
    for y in (-0.46, 0.46):
        b.part('box', (1.04, 0.13, 0.66), (0, y, 0.34), GOLD, r)                                   # ferrures dorées
        half_cyl(b, 0.14, 0.53, 0.34, (0.5, y, 0), GOLD, lid)
    for y in (-0.72, 0.72):
        b.part('rbox', (0.3, 0.06, 0.1), (0, y, 0.5), GOLD, r)                                     # poignées
    b.part('rbox', (0.08, 0.3, 0.3), (0.53, 0, 0.56), GOLD, r)                                     # serrure biométrique
    b.part('rbox', (0.04, 0.2, 0.2), (0.57, 0, 0.56), CYAN, r)
    b.part('rbox', (0.08, 0.16, 0.2), (1.03, 0, 0.02), GOLD, lid)                                  # moraillon
    return r


def boomerang(b):
    """Bretzel-boomerang : vrai nœud de bretzel (tube lisse), ruban bleu et blanc enroulé, puce néon SCN."""
    r = b.piv('root')
    p = b.piv('bretzel', (0, 0, 0.69), r)
    pts = spline([(x * 0.95, y * 1.2, z * 0.86) for x, y, z in PRETZEL], per=5)
    rad = [0.085 + 0.035 * min(1, max(0, (-z / 0.86 - 0.1) / 0.3)) for x, y, z in pts]
    tube(b, pts, rad, '#d4883a', p)
    belly = [i for i, (x, y, z) in enumerate(pts) if z < -0.27 and abs(x) < 0.45]
    for k in range(0, len(belly) - 2, 2):                                                          # ruban bleu et blanc
        seg = belly[k:k + 3]
        tube(b, [pts[i] for i in seg], [rad[i] + 0.022 for i in seg], '#1f5fd0' if (k // 2) % 2 else '#f6f8ff', p)
    for sg in (-1, 1):                                                                             # nœud du ruban
        b.part('rbox', (0.05, 0.12, 0.2), (sg * 0.07, -0.14, -0.45), '#1f5fd0', p, rot=(0, sg * 35, 0))
    b.part('sph', (0.1, 0.06, 0.1), (0, -0.15, -0.37), '#f6f8ff', p)
    b.part('rbox', (0.12, 0.04, 0.08), (0, -0.19, 0.07), CYAN, p)                                   # puce néon SCN
    for x, z in ((-0.45, 0.22), (0.5, 0.08), (-0.55, -0.08), (0.2, 0.26), (0.35, -0.26), (-0.3, 0.28)):
        b.part('rbox', (0.05, 0.04, 0.04), (x, -0.1, z), '#ffffff', p)                             # gros sel
    return r


PIECES = [  # (nom, constructeur, centre_z, ppu, perso)
    ('pf_tour_peage', tour_peage, 6.3, 24, False), ('pf_herse_laser', herse_laser, 1.8, 62, False),
    ('pf_pont', pont, -0.8, 40, False), ('pf_vanne', vanne, 1.5, 64, False),
    ('pf_levier', levier, 1.0, 140, False), ('pf_barque', barque, 0.3, 80, False),
    ('pf_arche_barrage', arche_barrage, 3.4, 36, False), ('pf_cible_tpe', cible_tpe, 1.0, 150, False),
    ('pf_vitre', vitre, 1.2, 110, False), ('pf_borne', borne, 0.75, 190, False),
    ('pf_cage', cage, 1.35, 100, False), ('pf_coffre', coffre, 0.5, 190, False),
    ('bretzel_boomerang', boomerang, 0.65, 200, False),
    ('pnj_winstubiere', winstubiere, 1.1, 145, True),
    ('pnj_celui_du_stade', lambda b: stade(b, False), 1.15, 145, True),
    ('pnj_celle_du_stade', lambda b: stade(b, True), 1.15, 145, True),
]
KEEP = {'pf_borne': ('p_sph',), 'pf_cible_tpe': ('screen',)}  # maillages lus par leur nom en jeu : jamais fusionnés


renders, exported = [], []
for name, fn, cz, ppu, perso in PIECES:
    for old in [x for x in bpy.data.scenes if x.name == "S3K_" + name]:
        bpy.data.scenes.remove(old)
    sc = setup_scene("S3K_" + name, 360, 360, style='funk')
    out = fn(B(sc))
    if perso:
        apply_pose(out, dict(shN=15, elN=25, shF=10, elF=20))
    for suffix, yaw in ([('', 40), ('_face', 90)] if perso else [('', 40)]):
        for o in [o for o in sc.collection.objects if o.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        sprite_camera(sc, 360, cz, yaw=yaw, ppu=ppu)
        p = os.path.join(SHEET_DIR, name + suffix + ".png")
        render_to(sc, p)
        renders.append(p)
    if EXPORT:
        if perso:
            apply_pose(out, {})
        join_static(sc, KEEP.get(name, ()))
        export_glb(sc, os.path.join(MODEL_DIR, name + ".glb"))
        exported.append(name)
result = {"renders": renders, "glb": exported}
