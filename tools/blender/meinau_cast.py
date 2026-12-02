# Ancien prototype (Meinau, tribune ouest, futur) : ennemis en costard + objets. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\meinau_cast.py", encoding="utf-8").read())
# ou en arrière-plan : blender -b --factory-startup --python tools/blender/meinau_cast.py
# Produit : assets/models/{consultant,juriste,directeur,drone,terminal,portique}.glb + planches tools/blender/out/
# Style toon (02/12/2026) : tête ~1/3 (consultant, juriste), adulte caricaturé pour le boss (gros ventre, petites
# jambes), grandes mains en moufle, gros souliers vernis ; mêmes costumes, couleurs et accessoires qu'avant.
# Pivots spéciaux : 'tablet', 'briefcase', 'body' (drone) ; maillage 'screen' (terminal, couleur changée par le jeu).
import importlib, sys, os, math
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
os.makedirs(SHEET_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

# motif gardé (il a un sens) : costume à rayures tennis du consultant, rayures plus espacées
s3k_lib.PATTERNS['pinstripe'] = [[('#b8a8ff' if x % 4 == 0 else '#2c3058') for x in range(16)] for y in range(16)]
PINK, CYAN, RED, GOLD, SHOE, SHIRT = '#ff2e88', '#38f2ff', '#ff2a48', '#ffcf3a', '#232640', '#fbf8f2'
SLATE, JOINT, CHROME, NAVY = '#2c3050', '#3c4160', '#aab4cc', '#1c1f30'


def suit_man(b, P):
    """Humanoïde en costard, style toon. P : couleurs / proportions. Pivots standards (CLAUDE.md)."""
    J = {}
    root = b.piv('root')
    thigh, shin = P.get('thigh', 0.33), P.get('shin', 0.31)
    hip_h = thigh + shin + 0.2
    pel = b.piv('pelvis', (0, 0, hip_h), root)
    tor = b.piv('torso', (0, 0, 0), pel)
    J.update(root=root, pelvis=pel, torso=tor, _hip_h=hip_h)
    tw_x, tw_y, th = P.get('tw_x', 0.44), P.get('tw_y', 0.52), P.get('th', 0.64)
    suit, trim, skin = P['suit'], P.get('trim', CYAN), P['skin']
    b.part('rbox', (tw_x - 0.06, tw_y - 0.02, 0.24), (0, 0, -0.04), suit, pel)
    b.part('rbox', (tw_x - 0.04, tw_y, 0.06), (0, 0, -0.03), trim, pel)                            # ceinture néon
    for side, far in (('N', False), ('F', True)):
        sg = 1 if far else -1
        h = b.piv('hip' + side, (0, sg * 0.13, 0), pel)
        b.part('rbox', (0.25, 0.25, thigh + 0.08), (0, 0, -thigh / 2), suit, h)
        k = b.piv('knee' + side, (0, 0, -thigh), h)
        b.part('rbox', (0.23, 0.23, shin + 0.04), (0, 0, -shin / 2), suit, k)
        b.part('rbox', (0.035, 0.03, shin * 0.9), (0, sg * 0.115, -shin / 2), trim, k, r2=0.3)   # liseré néon
        ft = b.piv('foot' + side, (0, 0, -shin), k)
        b.part('rbox', (0.46, 0.28, 0.17), (0.08, 0, -0.1), SHOE, ft, r2=0.45)                    # souliers vernis
        b.part('sph', (0.1, 0.07, 0.04), (0.2, -0.05, -0.02), '#8a90c0', ft)                       # reflet du vernis
        b.part('rbox', (0.14, 0.03, 0.04), (0.14, sg * 0.14, -0.1), trim, ft)
        J.update({'hip' + side: h, 'knee' + side: k, 'foot' + side: ft})
        s = b.piv('sh' + side, (0, sg * (tw_y / 2 + 0.1), th - 0.12), tor)
        b.part('rbox', (0.22, 0.22, 0.32), (0, 0, -0.13), suit, s)
        e = b.piv('el' + side, (0, 0, -0.26), s)
        b.part('rbox', (0.2, 0.2, 0.24), (0, 0, -0.1), P.get('fore', suit), e)
        b.part('rbox', (0.21, 0.21, 0.07), (0, 0, -0.22), SHIRT, e)                                # manchette
        hd = b.piv('hand' + side, (0, 0, -0.26), e)
        b.part('sph', (0.23, 0.21, 0.24), (0.02, 0, -0.07), skin, hd)                              # main
        b.part('sph', (0.09, 0.08, 0.11), (0.09, -sg * 0.085, -0.02), skin, hd)                    # pouce
        J.update({'sh' + side: s, 'el' + side: e, 'hand' + side: hd})
    b.part('rbox', (tw_x, tw_y, th), (0, 0, th / 2), suit, tor, r2=0.4)
    b.part('rbox', (tw_x + 0.04, tw_y + 0.18, 0.2), (0, 0, th - 0.12), suit, tor, r2=0.45)        # épaulettes
    b.part('rbox', (0.05, 0.2, 0.32), (tw_x / 2 - 0.005, 0, th - 0.16), SHIRT, tor, r2=0.3)       # chemise (V)
    b.part('rbox', (0.05, 0.09, 0.32), (tw_x / 2 + 0.02, 0, th - 0.24), P['tie'], tor, r2=0.4)    # cravate
    b.part('rbox', (0.06, 0.11, 0.08), (tw_x / 2 + 0.025, 0, th - 0.06), P['tie'], tor, r2=0.4)
    for sg in (-1, 1):                                                                              # revers
        b.part('rbox', (0.04, 0.07, th * 0.6), (tw_x / 2 + 0.005, sg * 0.12, th * 0.66), P.get('lapel', NAVY), tor, rot=(sg * 14, 0, 0))
    b.part('rbox', (0.04, 0.08, 0.08), (tw_x / 2 + 0.01, -0.17, th - 0.26), PINK, tor, r2=0.4)    # pin's BlingCo
    head = b.piv('head', (0, 0, th + 0.05), tor)
    J['head'] = head
    hc, hr = (0.02, 0, 0.3), (0.32, 0.3, 0.31)
    b.part('cyl', (0.2, 0.2, 0.12), (0, 0, 0.02), skin, head)                                     # cou
    b.part('sph', [r * 2 for r in hr], hc, skin, head, seg=16)
    b.part('sph', (0.56, 0.54, 0.34), (0.05, 0, 0.17), skin, head, seg=16)                        # joues / mâchoire
    b.part('sph', (0.16, 0.14, 0.14), (0.37, 0, 0.24), P.get('skin_d', '#d99a78'), head)          # gros nez
    for sg in (-1, 1):
        b.part('sph', (0.1, 0.07, 0.14), (0.0, sg * 0.31, 0.29), P.get('skin_d', '#d99a78'), head)  # oreilles
    b.part('rbox', (0.03, 0.12, 0.03), (0.34, 0, 0.1), '#8a3a3a', head, r2=0.45)                 # bouche pincée
    return J, hc, hr


def brows(b, h, hc, hr, col, tilt, pitch=30, w=0.16):
    for sg in (-1, 1):
        toon_brow(b, h, on_ellipsoid(hc, hr, sg * 20, pitch, -0.03), w=w, yaw=sg * 20, tilt=sg * tilt, col=col, t=0.045)


# ------------------------------------------------------------------ le Consultant (ennemi de base)
def build_consultant(b):
    J, hc, hr = suit_man(b, dict(suit='tex:pinstripe', tie=PINK, skin='#efc3a0'))
    h = J['head']
    b.part('rbox', (0.2, 0.58, 0.13), (0.26, 0, 0.36), NAVY, h, r2=0.45)                         # visière de réalité augmentée
    b.part('rbox', (0.03, 0.46, 0.07), (0.36, 0, 0.36), CYAN, h, r2=0.4)
    b.part('cyl', (0.1, 0.1, 0.06), (0, -0.31, 0.32), CYAN, h, rot=(90, 0, 0))                   # oreillette
    brows(b, h, hc, hr, '#2a1a12', 18, pitch=36)
    b.part('sph', (0.64, 0.62, 0.36), (-0.04, 0, 0.47), '#2a1a12', h)                            # cheveux gominés
    b.part('rbox', (0.22, 0.5, 0.12), (0.16, 0, 0.56), '#2a1a12', h, rot=(0, -20, 0), r2=0.45)   # mèche
    tab = b.piv('tablet', (0.06, 0, -0.12), J['handN'])                                          # holo-tablette
    tab.rotation_euler = (0, math.radians(-70), 0)
    b.part('rbox', (0.04, 0.38, 0.28), (0, 0, 0), NAVY, tab, r2=0.3)
    b.part('rbox', (0.03, 0.32, 0.22), (0.012, 0, 0), CYAN, tab, r2=0.3)
    return J


# ------------------------------------------------------------------ le Juriste (lance des contrats)
def build_juriste(b):
    J, hc, hr = suit_man(b, dict(suit='#2e2e44', tie='#e0303a', skin='#f3caae', trim=PINK, tw_x=0.48, tw_y=0.56))
    h = J['head']
    for sg in (-1, 1):  # lunettes rondes holographiques : yeux visibles derrière les verres roses
        p = on_ellipsoid(hc, hr, sg * 22, 10, 0.0)
        rim = b.piv('fx_rim', p, h)
        rim.rotation_euler = (0, math.radians(-10), math.radians(sg * 22))
        b.part('cyl', (0.22, 0.22, 0.03), (0.0, 0, 0), PINK, rim, rot=(0, 90, 0))
        toon_eye(b, h, on_ellipsoid(hc, hr, sg * 22, 10, -0.02), w=0.1, h=0.12, yaw=sg * 22, white='#ffe6f2', pitch=10)
        b.part('sph', (0.2, 0.1, 0.18), (-0.06, sg * 0.27, 0.4), '#7a6a5a', h)                   # tempes
    b.part('rbox', (0.04, 0.1, 0.03), (0.33, 0, 0.32), PINK, h)                                   # pont
    brows(b, h, hc, hr, '#7a6a5a', -10, pitch=32, w=0.13)                                         # sourcils navrés
    for dx, dz in ((-0.12, 0.57), (-0.02, 0.598), (0.08, 0.595)):                                 # mèches rabattues
        b.part('sph', (0.08, 0.36, 0.05), (dx, 0.03, dz), '#7a6a5a', h)
    bag = b.piv('briefcase', (0.0, 0, -0.16), J['handF'])                                        # attaché-case
    b.part('rbox', (0.46, 0.15, 0.36), (0, 0, -0.16), '#d8a838', bag)
    b.part('rbox', (0.48, 0.16, 0.04), (0, 0, -0.06), '#6a4a14', bag)
    b.part('rbox', (0.14, 0.05, 0.08), (0, 0, 0.04), '#6a4a14', bag, r2=0.4)
    for i in range(3):  # liasse de contrats sous le bras
        b.part('box', (0.3, 0.02, 0.38), (0.04, -0.12 - i * 0.02, 0.1), '#fff3d6', J['handN'], rot=(0, -60 + i * 8, 0))
    b.part('box', (0.12, 0.025, 0.04), (0.06, -0.16, 0.12), RED, J['handN'], rot=(0, -52, 0))   # tampon rouge
    return J


# ------------------------------------------------------------------ le boss : le Directeur de la Valorisation
def build_directeur(b):
    J, hc, hr = suit_man(b, dict(suit='#f4c63a', tie=NAVY, skin='#ecb490', skin_d='#d88a6a', trim=PINK, lapel=NAVY,
                                 tw_x=0.62, tw_y=0.74, th=0.82, thigh=0.28, shin=0.28))
    h, t = J['head'], J['torso']
    b.part('sph', (0.84, 0.9, 0.66), (0.08, 0, 0.34), '#f4c63a', t)                              # gros ventre
    b.part('rbox', (0.2, 0.6, 0.14), (0.27, 0, 0.35), NAVY, h, r2=0.45)                        # lunettes noires
    for sg in (-1, 1):
        b.part('rbox', (0.03, 0.22, 0.09), (0.37, sg * 0.14, 0.35), '#ffd84a', h, r2=0.4)       # verres dorés
    brows(b, h, hc, hr, '#e4e6f0', 22, pitch=40, w=0.18)
    b.part('sph', (0.66, 0.64, 0.3), (-0.04, 0, 0.5), '#e4e6f0', h)                              # cheveux argent
    for sg in (-1, 1):
        mu = b.piv('fx_moustache', (0.33, sg * 0.08, 0.16), h)
        mu.rotation_euler = (math.radians(sg * 14), 0, math.radians(sg * 18))
        b.part('rbox', (0.09, 0.17, 0.08), (0, 0, 0), '#e4e6f0', mu, r2=0.48)                    # moustache argent
    b.part('cyl', (0.07, 0.07, 0.26), (0.42, 0.1, 0.1), '#8a5430', h, rot=(0, 80, 10))           # cigare
    b.part('sph', (0.07, 0.07, 0.07), (0.55, 0.12, 0.12), '#ff6a20', h)
    b.part('rbox', (0.21, 0.21, 0.24), (0, 0, -0.1), CHROME, J['elN'])                           # bras cybernétique
    b.part('cyl', (0.14, 0.14, 0.24), (0, 0, 0), CYAN, J['elN'], rot=(90, 0, 0))
    bag = b.piv('briefcase', (0.05, 0, -0.2), J['handF'])                                        # mallette géante dorée
    b.part('rbox', (0.84, 0.24, 0.62), (0.1, 0, -0.3), '#ffd23f', bag, r2=0.25)
    b.part('rbox', (0.86, 0.25, 0.05), (0.1, 0, -0.12), '#8a6414', bag)
    b.part('rbox', (0.3, 0.27, 0.3), (0.1, 0, -0.3), PINK, bag, r2=0.35)                       # logo BlingCo
    b.part('rbox', (0.2, 0.08, 0.1), (0.1, 0, 0.02), '#8a6414', bag, r2=0.4)                     # poignée
    return J


# ------------------------------------------------------------------ objets du niveau
def build_drone(b):
    r = b.piv('root')
    body = b.piv('body', (0, 0, 0), r)
    b.part('sph', (0.56, 0.56, 0.22), (0, 0, 0), SLATE, body)
    b.part('cyl', (0.6, 0.6, 0.06), (0, 0, 0), PINK, body)                                        # bandeau néon
    b.part('sph', (0.3, 0.3, 0.26), (0, 0, -0.07), NAVY, body)
    b.part('sph', (0.16, 0.16, 0.15), (0.12, 0, -0.12), RED, body)                                # oeil-caméra
    b.part('sph', (0.05, 0.05, 0.05), (0.19, -0.03, -0.09), '#ffffff', body)
    for i in range(4):
        a = i * math.pi / 2 + math.pi / 4
        c, s = math.cos(a), math.sin(a)
        b.part('rbox', (0.26, 0.08, 0.06), (c * 0.34, s * 0.34, 0.03), CHROME, body, rot=(0, 0, math.degrees(a)))
        b.part('cyl', (0.08, 0.08, 0.08), (c * 0.47, s * 0.47, 0.05), JOINT, body)
        b.part('cyl', (0.3, 0.3, 0.025), (c * 0.47, s * 0.47, 0.085), CYAN, body)                 # rotors


def build_terminal(b):
    r = b.piv('root')
    b.part('rbox', (0.72, 0.7, 0.12), (0, 0, 0.06), JOINT, r)                                    # socle
    b.part('rbox', (0.58, 0.58, 1.24), (0, 0, 0.66), SLATE, r, r2=0.3)
    b.part('rbox', (0.6, 0.6, 0.07), (0, 0, 0.98), CYAN, r)                                      # bandeau néon
    b.part('rbox', (0.04, 0.16, 0.16), (0.29, 0, 0.62), GOLD, r, rot=(45, 0, 0), r2=0.3)        # losange BlingCo
    hd = b.piv('fx_head', (0.04, 0, 1.42), r)
    hd.rotation_euler = (0, math.radians(-20), 0)
    b.part('rbox', (0.42, 0.68, 0.52), (0, 0, 0), NAVY, hd, r2=0.3)
    scr = b.part('rbox', (0.04, 0.56, 0.4), (0.21, 0, 0), PINK, hd, r2=0.3)
    scr.name = 'screen'


def build_portique(b):
    r = b.piv('root')
    for y in (-1.5, 1.5):  # deux bornes, le laser est dessiné par le jeu
        sg = 1 if y > 0 else -1
        b.part('rbox', (0.46, 0.4, 0.12), (0, y, 0.06), JOINT, r)
        b.part('rbox', (0.4, 0.32, 1.44), (0, y, 0.78), SLATE, r, r2=0.35)
        b.part('rbox', (0.2, 0.06, 1.1), (0, y - sg * 0.16, 0.8), RED, r, r2=0.3)                 # émetteur (vers l'intérieur)
        b.part('rbox', (0.42, 0.34, 0.07), (0, y, 1.38), PINK, r)
        b.part('cyl', (0.3, 0.3, 0.07), (0, y, 1.52), CHROME, r)
        b.part('sph', (0.28, 0.28, 0.28), (0, y, 1.64), RED, r)                                   # gyrophare


GUARD = dict(shN=25, elN=60, shF=20, elF=40, hipN=8, hipF=-8, kneeN=-6, torso=3)
renders = []
for name, fn, cz, ppu, pose in [
        ('consultant', build_consultant, 1.15, 140, dict(GUARD, shN=50, elN=70)),
        ('juriste', build_juriste, 1.15, 140, dict(GUARD, shN=40, elN=90)),
        ('directeur', build_directeur, 1.25, 125, dict(GUARD, shF=10, elF=30))]:
    sc = setup_scene("S3K_" + name, 420, 420, style='funk')
    b = B(sc)
    J = fn(b)
    apply_pose(J, pose)
    for label, yaw in (('face', 90), ('trois_quarts', 45), ('profil', 0)):
        for o in [o for o in sc.collection.objects if o.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        sprite_camera(sc, 420, cz, yaw=yaw, ppu=ppu)
        p = os.path.join(SHEET_DIR, "%s_%s.png" % (name, label))
        render_to(sc, p)
        renders.append(p)
    apply_pose(J, {})
    export_glb(sc, os.path.join(MODEL_DIR, name + ".glb"))
for name, fn, cz, ppu in (('drone', build_drone, 0.0, 220), ('terminal', build_terminal, 0.9, 140), ('portique', build_portique, 0.9, 80)):
    sc = setup_scene("S3K_" + name, 300, 300, style='funk')
    b = B(sc)
    fn(b)
    sprite_camera(sc, 300, cz, yaw=45, ppu=ppu)
    p = os.path.join(SHEET_DIR, "%s.png" % name)
    render_to(sc, p)
    renders.append(p)
    export_glb(sc, os.path.join(MODEL_DIR, name + ".glb"))
result = {"renders": renders}
