# Validé par Maxime le 21/11/2026 (« top »). Style toon (02/12/2026, docs/designs/style-toon.md) : même identité.
# Sbires de la Place Kléber (2026) : agents de sécurité BlingCo en gilet fluo, à pied — même look que l'attelage de
# Marco CeKlair (casquette « SÉCURITÉ » à bande fluo, lunettes noires, oreillette, barbe de 3 jours, col montant).
# Choix de Maxime (21/11/2026) : « un peu des 3 » → 3 variantes :
#   A « Péagiste » : TPE brandi comme une matraque (« 2 BC le mètre »)
#   B « Bouclier pub » : bouclier-écran qui diffuse des pubs (à contourner)
#   C « Neigeur » : canon à neige artificielle qui gèle… sauf si on paie
# Toon : grosse tête ronde (~1/3), carrure de videur, bras courts, grosses mains en moufle, gros godillots ; hauteur ~1,9.
# `agent_head` est aussi utilisée par l'attelage de marco_ceklair.py (même tête).
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\agents_kleber.py", encoding="utf-8").read())
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
# tenue « noire » en bleu nuit (pas de noir pur), gilet fluo, bandes réfléchissantes, peau, accessoires
DARK, DARK_L, FLUO, REFL, SKIN, SKIN_D = '#23263a', '#34384f', '#d8ff1a', '#e6eaf4', '#d99a72', '#c07c5a'
STUBBLE, GLASS, PINK, CYAN, GOLD, SNOW = '#a8806c', '#1c1f30', '#ff3a92', '#38f2ff', '#ffc23a', '#eef4ff'


def agent_head(b, hd):
    """Tête d'agent de sécu (pivot hd, regard +X) : grosse et ronde, mâchoire carrée mal rasée, gros nez, lunettes
    noires enveloppantes, sourcils froncés, oreillette + fil, casquette « SÉCURITÉ » à bande fluo. ~0,62 de haut."""
    b.part('sph', (0.58, 0.56, 0.54), (0.0, 0, 0.3), SKIN, hd, seg=16)                       # crâne
    b.part('sph', (0.54, 0.56, 0.36), (0.05, 0, 0.16), STUBBLE, hd, seg=16)                  # mâchoire (barbe de 3 jours)
    b.part('sph', (0.5, 0.52, 0.3), (0.06, 0, 0.21), SKIN, hd, seg=16)                        # joues
    b.part('sph', (0.17, 0.15, 0.15), (0.31, 0, 0.24), SKIN_D, hd, seg=12)                    # gros nez
    b.part('rbox', (0.03, 0.12, 0.03), (0.3, 0, 0.115), '#7a3a30', hd, r2=0.45)               # bouche pincée
    for sg in (-1, 1):
        b.part('sph', (0.09, 0.07, 0.14), (-0.01, sg * 0.28, 0.27), SKIN_D, hd)                # oreilles
        lens = b.piv('fx_lens', (0.28, sg * 0.11, 0.33), hd)
        lens.rotation_euler = (0, 0, math.radians(sg * 20))
        b.part('rbox', (0.06, 0.2, 0.11), (0, 0, 0), GLASS, lens, r2=0.4)                      # lunettes noires
        b.part('box', (0.02, 0.06, 0.02), (0.032, -0.04, 0.025), '#8a9ad8', lens, rot=(-25, 0, 0))  # reflet
        b.part('box', (0.26, 0.03, 0.035), (0.13, sg * 0.27, 0.35), GLASS, hd)                  # branches
        toon_brow(b, hd, (0.285, sg * 0.11, 0.415), w=0.15, yaw=sg * 20, tilt=-sg * 16, col='#3a2418', t=0.045)
    b.part('box', (0.05, 0.08, 0.04), (0.3, 0, 0.34), GLASS, hd)                                # pont
    b.part('sph', (0.06, 0.06, 0.07), (0.02, -0.3, 0.26), '#e8ecf4', hd)                         # oreillette
    for k in range(3):                                                                           # fil spiralé
        b.part('sph', (0.035, 0.035, 0.035), (-0.03 - k * 0.012, -0.29 + k * 0.004, 0.18 - k * 0.07), '#e8ecf4', hd)
    cap = b.piv('cap', (0, 0, 0.48), hd)                                                         # casquette « SÉCURITÉ »
    b.part('sph', (0.62, 0.6, 0.3), (-0.02, 0, 0.03), DARK, cap, seg=16)
    b.part('cyl', (0.61, 0.59, 0.09), (-0.02, 0, -0.02), FLUO, cap, seg=16)                       # bande fluo
    b.part('rbox', (0.3, 0.46, 0.045), (0.33, 0, -0.05), DARK, cap, rot=(0, -8, 0), r2=0.4)      # visière
    b.part('rbox', (0.04, 0.24, 0.08), (0.27, 0, 0.07), REFL, cap, rot=(0, -28, 0), r2=0.35)     # écusson « SÉCURITÉ »
    b.part('box', (0.02, 0.17, 0.018), (0.29, 0, 0.073), DARK, cap, rot=(0, -28, 0))             # (le texte)
    b.part('cyl', (0.34, 0.36, 0.14), (-0.02, 0, -0.03), DARK, hd, seg=14)                       # col montant
    return hd


def vest(b, tor, w=0.62, d=0.44, z0=0.08, h=0.44):
    """Torse de videur : haut bleu nuit, gilet fluo à deux bandes réfléchissantes, épaules larges."""
    b.part('rbox', (d - 0.02, w - 0.04, 0.58), (0, 0, 0.29), DARK, tor)
    b.part('rbox', (d + 0.02, w, h), (0, 0, z0 + h / 2), FLUO, tor)
    for z in (z0 + 0.1, z0 + 0.27):
        b.part('rbox', (d + 0.035, w + 0.015, 0.06), (0, 0, z), REFL, tor, r2=0.4)
    b.part('rbox', (d - 0.04, w + 0.14, 0.18), (0, 0, 0.5), DARK, tor, r2=0.45)                 # épaules
    for sg in (-1, 1):
        b.part('rbox', (d + 0.03, 0.12, 0.08), (0, sg * 0.19, 0.55), FLUO, tor, r2=0.4)          # bretelles du gilet


def agent(b, variant='A', pose=None):
    pose = pose or {}
    root = b.piv('root')
    pel = b.piv('pelvis', (0, 0, 0.64), root)
    b.part('rbox', (0.36, 0.5, 0.2), (0, 0, -0.03), DARK, pel)                                   # bassin
    for side, sg in (('N', -1), ('F', 1)):
        h = b.piv('hip' + side, (0, sg * 0.13, 0), pel)
        b.part('rbox', (0.23, 0.23, 0.32), (0, 0, -0.13), DARK, h)
        k = b.piv('knee' + side, (0, 0, -0.25), h)
        b.part('rbox', (0.21, 0.21, 0.26), (0, 0, -0.12), DARK, k)
        ft = b.piv('foot' + side, (0, 0, -0.23), k)
        b.part('rbox', (0.44, 0.28, 0.16), (0.07, 0, -0.08), '#2c2f44', ft, r2=0.42)            # gros godillot
        b.part('rbox', (0.46, 0.3, 0.06), (0.07, 0, -0.14), '#4a4e68', ft, r2=0.4)              # semelle
    tor = b.piv('torso', (0, 0, 0.02), pel)
    vest(b, tor)
    agent_head(b, b.piv('head', (0.02, 0, 0.6), tor))
    for side, sg in (('N', -1), ('F', 1)):
        sh = b.piv('sh' + side, (0, sg * 0.37, 0.5), tor)
        sh.rotation_euler = (0, math.radians(pose.get('sh' + side, 0)), 0)
        b.part('rbox', (0.21, 0.21, 0.3), (0, 0, -0.12), DARK, sh)
        el = b.piv('el' + side, (0, 0, -0.25), sh)
        el.rotation_euler = (0, math.radians(pose.get('el' + side, 0)), 0)
        b.part('rbox', (0.2, 0.2, 0.24), (0, 0, -0.1), DARK, el)
        b.part('rbox', (0.22, 0.22, 0.06), (0, 0, -0.21), DARK_L, el)                           # poignet
        hn = b.piv('hand' + side, (0, 0, -0.25), el)
        b.part('sph', (0.23, 0.21, 0.24), (0.02, 0, -0.07), SKIN, hn)                            # main en moufle
        b.part('sph', (0.1, 0.09, 0.12), (0.09, -sg * 0.09, -0.02), SKIN, hn)                    # pouce
        if side == 'N' and variant == 'A':                                                       # TPE-matraque
            t = b.piv('tpe', (0.05, 0, -0.05), hn)
            b.part('cyl', (0.08, 0.08, 0.36), (0, 0, -0.18), DARK_L, t, seg=10)
            b.part('rbox', (0.17, 0.15, 0.26), (0, 0, -0.44), '#3e4258', t, r2=0.35)
            b.part('rbox', (0.03, 0.12, 0.1), (0.085, 0, -0.39), CYAN, t, r2=0.3)                  # écran « 2 BC/m »
            b.part('box', (0.02, 0.08, 0.018), (0.1, 0, -0.37), '#0c4a5a', t)
            b.part('box', (0.02, 0.05, 0.018), (0.1, 0, -0.41), '#0c4a5a', t)
            b.part('rbox', (0.03, 0.12, 0.07), (0.085, 0, -0.5), '#e8ecf4', t, r2=0.35)             # clavier
        elif side == 'N' and variant == 'C':                                                     # canon à neige
            c = b.piv('canon_neige', (0.1, 0, 0), hn)
            b.part('cyl', (0.17, 0.17, 0.5), (0.2, 0, 0), '#dfe8f6', c, rot=(0, 90, 0), seg=12)
            b.part('cyl', (0.21, 0.21, 0.1), (0.07, 0, 0), '#7aa8e8', c, rot=(0, 90, 0), seg=12)    # bague
            b.part('cyl', (0.22, 0.22, 0.1), (0.46, 0, 0), CYAN, c, rot=(0, 90, 0), seg=12)         # buse
            b.part('rbox', (0.12, 0.12, 0.08), (0.2, 0, 0.11), GOLD, c, r2=0.35)                     # monnayeur « payez pour arrêter »
            b.part('box', (0.07, 0.02, 0.02), (0.2, 0, 0.152), '#5a3a10', c)                        # fente
            for k in range(6):                                                                     # flocons
                s = 0.06 + 0.012 * k
                b.part('sph', (s, s, s), (0.56 + k * 0.08, ((k * 7) % 5 - 2) * 0.035, ((k * 3) % 5 - 2) * 0.035), SNOW, c)
        elif side == 'F' and variant == 'B':                                                     # bouclier-écran pub
            s = b.piv('bouclier', (0.12, 0.04, 0.1), hn)
            b.part('rbox', (0.08, 0.62, 0.86), (0.04, 0, 0.1), '#2c2f44', s, r2=0.2)
            b.part('rbox', (0.04, 0.52, 0.74), (0.075, 0, 0.1), PINK, s, r2=0.2)
            b.part('rbox', (0.03, 0.4, 0.18), (0.095, 0, 0.27), GOLD, s, r2=0.3)                  # pub « -0 % »
            b.part('rbox', (0.03, 0.3, 0.08), (0.095, 0, 0.02), '#fff4f8', s, r2=0.35)
            b.part('rbox', (0.03, 0.2, 0.06), (0.095, 0, -0.12), '#fff4f8', s, r2=0.35)
            b.part('sph', (0.05, 0.05, 0.05), (0.1, 0.19, 0.42), '#ff1a3c', s)                      # voyant « LIVE »
    if variant == 'C':                                                                           # réservoir à neige
        b.part('rbox', (0.24, 0.4, 0.48), (-0.3, 0, 0.32), '#dfe8f6', tor, r2=0.4)
        b.part('rbox', (0.25, 0.41, 0.08), (-0.3, 0, 0.4), '#7aa8e8', tor, r2=0.4)
        b.part('sph', (0.16, 0.16, 0.1), (-0.3, 0, 0.59), CYAN, tor)
    return root


def shoot(sc, path):
    """Rendu de planche : caméra à jour d'abord (sinon la lumière toon part d'une caméra périmée)."""
    sc.view_layers[0].update()
    render_to(sc, path)


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_agents_kleber", 1000, 480)
bb = B(sc)
a = agent(bb, 'A', dict(shN=-70, elN=-30)); a.location = (0, -1.4, 0)
b2 = agent(bb, 'B', dict(shF=-60)); b2.location = (0, 0, 0)
c = agent(bb, 'C', dict(shN=-85)); c.location = (0, 1.4, 0)
for label, yaw in (('trois_quarts', 35), ('face', 90)):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 1000, 0.95, yaw=yaw, ppu=185)
    p = os.path.join(SHEET_DIR, f"agents_kleber_{label}.png"); shoot(sc, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    out = []
    for name, v in (("agent_kleber_peagiste", 'A'), ("agent_kleber_bouclier", 'B'), ("agent_kleber_neigeur", 'C')):
        s = scene("S3K_exp_" + name, 64, 64)
        agent(B(s), v)
        export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
        out.append(name)
    result["glb"] = out
