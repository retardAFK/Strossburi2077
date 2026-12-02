# Niveau 1 (Petite France, futur) : sbires androïdes de BlingCo Restauration. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\sbires.py", encoding="utf-8").read())
# ou en arrière-plan : blender -b --factory-startup --python tools/blender/sbires.py
# Produit : assets/models/{serveur,sommelier}.glb + planches tools/blender/out/{serveur,sommelier}_*.png
# Style toon (02/12/2026) : même famille que l'ASR-67 (coque blanche, rotules, vérins, écran-visage noir avec
# capteurs rouges et sourire en pixels cyan), en plus rond et trapu : grosse tête-écran, membres courts, grosses
# mains-gants de service, gros souliers. Pivots spéciaux lus par le jeu : 'tray' (Serveur), 'bottle' (Sommelier).
import importlib, sys, os, math
import bpy, bmesh
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
os.makedirs(SHEET_DIR, exist_ok=True)

s3k_lib.PATTERNS['barcode'] = [[('#1c1f30' if x in (0, 1, 3, 6, 7, 9, 12, 13, 15) else '#f6f3ec') for x in range(16)] for y in range(16)]
SHELL, SEAM, JOINT, CHROME, DARK = '#f6f3ec', '#cfd0e6', '#3c4160', '#aab4cc', '#1c1f30'
NAVY, GLOVE, GOLD, PINK, CYAN, RED, BORDEAUX = '#262a44', '#fffdf6', '#ffc23a', '#ff2e88', '#38f2ff', '#ff2a48', '#8a1640'


def mitten(b, hd, sg, col=GLOVE):
    """Grosse main en moufle (gant de service) + pouce tourné vers le corps."""
    b.part('sph', (0.22, 0.2, 0.23), (0.02, 0, -0.08), col, hd)
    b.part('sph', (0.09, 0.08, 0.11), (0.09, -sg * 0.085, -0.03), col, hd)


def android(b, P):
    """Corps d'androïde de service trapu (famille ASR-67). Pivots standards CLAUDE.md."""
    J = {}
    root = b.piv('root')
    hip_h, thigh, shin = 0.7, 0.27, 0.27
    pel = b.piv('pelvis', (0, 0, hip_h), root)
    tor = b.piv('torso', (0, 0, 0.04), pel)
    J.update(root=root, pelvis=pel, torso=tor, _hip_h=hip_h)
    b.part('rbox', (0.34, 0.46, 0.2), (0, 0, -0.03), P['leg'], pel)                            # bassin
    tw_x, tw_y, th = P.get('tw_x', 0.44), 0.56, 0.56
    for side, far in (('N', False), ('F', True)):
        sg = 1 if far else -1
        h = b.piv('hip' + side, (0, sg * 0.13, 0), pel)
        b.part('rbox', (0.22, 0.22, thigh + 0.06), (0, 0, -thigh / 2), P['leg'], h)              # cuisse (pantalon)
        k = b.piv('knee' + side, (0, 0, -thigh), h)
        b.part('sph', (0.17, 0.17, 0.17), (0, 0, 0), JOINT, k)                                    # rotule
        b.part('cyl', (0.12, 0.12, shin), (0, 0, -shin / 2), CHROME, k, seg=10)                  # tibia-vérin
        b.part('cyl', (0.17, 0.17, 0.06), (0, 0, -shin + 0.03), JOINT, k, seg=10)
        ft = b.piv('foot' + side, (0, 0, -shin), k)
        b.part('rbox', (0.4, 0.25, 0.13), (0.07, 0, -0.085), DARK, ft, r2=0.45)                  # gros soulier
        b.part('rbox', (0.44, 0.28, 0.06), (0.07, 0, -0.13), JOINT, ft, r2=0.4)                  # semelle
        b.part('rbox', (0.06, 0.26, 0.05), (0.26, 0, -0.1), P['accent'], ft, r2=0.4)             # embout néon
        J.update({'hip' + side: h, 'knee' + side: k, 'foot' + side: ft})
        s = b.piv('sh' + side, (0, sg * (tw_y / 2 + 0.08), th - 0.1), tor)
        b.part('sph', (0.22, 0.22, 0.22), (0, 0, 0), SHELL, s)                                    # épaule ronde
        b.part('rbox', (0.18, 0.18, 0.24), (0, 0, -0.12), SHELL, s)
        e = b.piv('el' + side, (0, 0, -0.25), s)
        b.part('sph', (0.14, 0.14, 0.14), (0, 0, 0), JOINT, e)
        b.part('cyl', (0.11, 0.11, 0.2), (0, 0, -0.1), CHROME, e, seg=10)                         # avant-bras vérin
        b.part('rbox', (0.19, 0.19, 0.07), (0, 0, -0.2), P['cuff'], e)                            # manchette
        hd = b.piv('hand' + side, (0, 0, -0.24), e)
        mitten(b, hd, sg)
        J.update({'sh' + side: s, 'el' + side: e, 'hand' + side: hd})
    b.part('rbox', (tw_x, tw_y, th), (0, 0, th / 2), SHELL, tor, r2=0.42)                         # coque
    b.part('rbox', (tw_x + 0.02, tw_y + 0.02, 0.035), (0, 0, th * 0.86), SEAM, tor)               # joint de coque
    b.part('cyl', (0.32, 0.32, 0.07), (0, 0, th + 0.01), JOINT, tor, seg=12)                      # collerette
    head = b.piv('head', (0, 0, th + 0.04), tor)
    J['head'] = head
    b.part('cyl', (0.14, 0.14, 0.1), (0, 0, 0.0), CHROME, head, seg=10)                           # cou-vérin
    return J, tor, head, tw_x, th


def screen_face(b, head, c, w, h, mood='angry'):
    """Écran-visage arrondi (signature des androïdes BlingCo) : capteurs rouges + sourire en pixels cyan."""
    b.part('rbox', (0.14, w, h), c, DARK, head, r2=0.45)
    fx, z = c[0] + 0.075, c[2]
    for sg in (-1, 1):  # capteurs-yeux : fâchés (Serveur) ou mi-clos, hautains (Sommelier)
        ew, eh, tilt = (w * 0.26, h * 0.17, sg * 20) if mood == 'angry' else (w * 0.26, h * 0.13, -sg * 8)
        b.part('rbox', (0.03, ew, eh), (fx, sg * w * 0.2, z + h * 0.16), RED, head, rot=(tilt, 0, 0), r2=0.3)
    p = w * 0.09
    lift = (2, 1, 0, 0, 0, 1, 2) if mood == 'angry' else (0, 0, 0, 0.4, 1, 2, 3)    # sourire / sourire en coin
    for i, dz in zip(range(-3, 4), lift):
        b.part('box', (0.03, p, p * 0.9), (fx, i * p, z - h * 0.22 + dz * p * 0.7), CYAN, head)


# ------------------------------------------------------------------ Serveur Androïde (corps à corps, lance l'assiette)
def build_serveur(b):
    J, tor, head, tw_x, th = android(b, dict(leg=NAVY, accent=CYAN, cuff=PINK))
    # tête en cloche de service (dôme inox sur son plateau) avec écran-visage
    b.part('cyl', (0.8, 0.8, 0.06), (0, 0, 0.07), CHROME, head, seg=16)                         # plateau-col
    b.part('cyl', (0.82, 0.82, 0.025), (0, 0, 0.07), PINK, head, seg=16)                        # liseré néon
    b.part('sph', (0.7, 0.7, 0.76), (0, 0, 0.27), '#e4e8f2', head, seg=16)                    # dôme
    b.part('cyl', (0.05, 0.05, 0.08), (0, 0, 0.66), CHROME, head)
    b.part('sph', (0.14, 0.14, 0.11), (0, 0, 0.71), GOLD, head)                                 # poignée
    screen_face(b, head, (0.3, 0, 0.3), 0.5, 0.36)
    # gilet bleu nuit, plastron, gros noeud papillon émetteur, boutons dorés
    b.part('rbox', (tw_x + 0.035, 0.6, th * 0.6), (0, 0, th * 0.31), NAVY, tor, r2=0.4)
    b.part('rbox', (0.05, 0.17, 0.26), (tw_x / 2 + 0.005, 0, th - 0.16), GLOVE, tor, r2=0.4)    # plastron
    for sg in (-1, 1):
        b.part('rbox', (0.07, 0.13, 0.12), (tw_x / 2 + 0.04, sg * 0.075, th - 0.06), PINK, tor, rot=(sg * 18, 0, 0), r2=0.45)
    for z in (0.12, 0.235):                                                                       # boutons dorés
        b.part('sph', (0.05, 0.05, 0.05), (tw_x / 2 + 0.025, 0, z), GOLD, tor)
    b.part('sph', (0.07, 0.07, 0.07), (tw_x / 2 + 0.075, 0, th - 0.06), CYAN, tor)
    # serviette… sur le ventre, pas sur le bras
    nap = b.piv('fx_napkin', (tw_x / 2 + 0.02, 0.1, 0.02), tor)
    nap.rotation_euler = (math.radians(-8), 0, 0)
    b.part('rbox', (0.04, 0.2, 0.3), (0, 0, -0.08), GLOVE, nap, r2=0.4)
    b.part('rbox', (0.045, 0.2, 0.03), (0, 0, 0.0), SEAM, nap)
    # dos : batterie de service, jauge, numéro de série, antenne
    b.part('rbox', (0.14, 0.36, 0.36), (-tw_x / 2 - 0.04, 0, th * 0.55), JOINT, tor, r2=0.4)
    for i in range(4):
        b.part('rbox', (0.03, 0.06, 0.2), (-tw_x / 2 - 0.115, -0.11 + i * 0.075, th * 0.56), CYAN if i < 3 else RED, tor)
    b.part('box', (0.02, 0.22, 0.08), (-tw_x / 2 - 0.004, 0, th * 0.12), 'tex:barcode', tor)
    b.part('cyl', (0.035, 0.035, 0.28), (-tw_x / 2 - 0.04, 0.12, th + 0.1), CHROME, tor, seg=6)  # antenne
    b.part('sph', (0.08, 0.08, 0.08), (-tw_x / 2 - 0.04, 0.12, th + 0.25), PINK, tor)
    # main proche : plateau + assiette, à plat quand le bras est levé (pose de jeu shN 70 / elN 85)
    tray = b.piv('tray', (0.04, -0.1, -0.15), J['handN'])
    tray.rotation_euler = (0, math.radians(-25), 0)
    b.part('cyl', (0.56, 0.56, 0.04), (0, 0, 0), '#dfe3ee', tray, seg=16)
    b.part('cyl', (0.58, 0.58, 0.02), (0, 0, 0), PINK, tray, seg=16)
    b.part('cyl', (0.28, 0.28, 0.05), (0, 0, -0.045), GLOVE, tray, seg=14)                        # assiette
    b.part('cyl', (0.17, 0.17, 0.02), (0, 0, -0.07), SEAM, tray, seg=12)
    # main éloignée : terminal de paiement portable
    tp = b.piv('tpe_hand', (0.06, 0, -0.12), J['handF'])
    b.part('rbox', (0.1, 0.18, 0.28), (0.04, 0, -0.08), JOINT, tp)
    b.part('rbox', (0.03, 0.13, 0.1), (0.09, 0, -0.03), PINK, tp, r2=0.3)
    b.part('box', (0.03, 0.12, 0.03), (0.09, 0, -0.14), CYAN, tp)
    return J


def star(b, parent, loc, r, col):
    """Petite étoile pleine à 5 branches (prisme), face vers +X."""
    bm = bmesh.new()
    pts = [(0.5 if i % 2 == 0 else 0.22) * r for i in range(10)]
    ring = [[bm.verts.new((x, -pr * math.sin(i * math.pi / 5), pr * math.cos(i * math.pi / 5))) for i, pr in enumerate(pts)]
            for x in (-0.03, 0.03)]
    bm.faces.new(ring[1])
    bm.faces.new(list(reversed(ring[0])))
    for i in range(10):
        j = (i + 1) % 10
        bm.faces.new([ring[0][i], ring[0][j], ring[1][j], ring[1][i]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('s3k_star')
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M(col))
    o = bpy.data.objects.new('p_star', me)
    b.sc.collection.objects.link(o)
    o.parent, o.location = parent, loc
    return o


# ------------------------------------------------------------------ Sommelier Androïde (distance, bouchons)
def build_sommelier(b):
    J, tor, head, tw_x, th = android(b, dict(leg=NAVY, accent=BORDEAUX, cuff=BORDEAUX, tw_x=0.46))
    # tête haute et étroite, nez-sonde olfactive, 5 étoiles de notation
    b.part('rbox', (0.52, 0.5, 0.68), (0, 0, 0.4), SHELL, head, r2=0.44)
    screen_face(b, head, (0.21, 0, 0.44), 0.4, 0.36, mood='snob')
    b.part('cyl', (0.06, 0.06, 0.2), (0.36, 0, 0.42), CHROME, head, rot=(0, 90, 0), seg=10)    # sonde olfactive
    b.part('sph', (0.09, 0.09, 0.09), (0.46, 0, 0.42), RED, head)
    for i in range(5):
        a = math.radians((i - 2) * 24)
        star(b, head, (0.04, 0.27 * math.sin(a), 0.6 + 0.24 * math.cos(a)), 0.15, '#ffd23a').rotation_euler = (-a, 0, 0)
    # long tablier bordeaux, chaîne et tastevin connecté
    b.part('rbox', (0.05, tw_x + 0.04, th * 0.74), (tw_x / 2 + 0.005, 0, th * 0.4), BORDEAUX, tor, r2=0.4)  # bavette
    skirt = b.piv('apron', (tw_x / 2 + 0.01, 0, 0.02), J['pelvis'])                              # jupe évasée
    skirt.rotation_euler = (0, math.radians(-9), 0)
    b.part('rbox', (0.05, tw_x + 0.12, 0.52), (0.02, 0, -0.26), BORDEAUX, skirt, r2=0.4)
    b.part('rbox', (0.055, tw_x + 0.13, 0.05), (0.02, 0, -0.5), GOLD, skirt)
    b.part('rbox', (0.06, 0.3, 0.035), (tw_x / 2 + 0.03, 0, 0.04), GOLD, tor)                   # cordon
    for sg in (-1, 1):
        b.part('rbox', (0.03, 0.03, 0.26), (tw_x / 2 + 0.035, sg * 0.08, th * 0.78), GOLD, tor, rot=(sg * 22, 0, 0))
    b.part('cyl', (0.17, 0.17, 0.05), (tw_x / 2 + 0.05, 0, th * 0.56), '#e4e8f2', tor, rot=(0, 90, 0), seg=14)
    b.part('cyl', (0.08, 0.08, 0.055), (tw_x / 2 + 0.055, 0, th * 0.56), CYAN, tor, rot=(0, 90, 0), seg=10)
    b.part('box', (0.02, 0.22, 0.08), (-tw_x / 2 - 0.004, 0, th * 0.6), 'tex:barcode', tor)    # numéro de série
    # bras proche : canon-bouteille (tire des bouchons de « champagne premium »)
    can = b.piv('bottle', (0.06, 0, -0.04), J['handN'])
    b.part('cyl', (0.2, 0.2, 0.42), (0, 0, -0.24), '#1f5a3a', can, seg=14)
    b.part('cone', (0.2, 0.2, 0.12), (0, 0, -0.5), '#1f5a3a', can, rot=(180, 0, 0), r2=0.45, seg=14)
    b.part('cyl', (0.09, 0.09, 0.16), (0, 0, -0.6), '#1f5a3a', can, seg=10)
    b.part('cyl', (0.11, 0.11, 0.1), (0, 0, -0.68), GOLD, can, seg=10)                          # bouchon
    b.part('cyl', (0.21, 0.21, 0.16), (0, 0, -0.24), '#fff3d6', can, seg=14)                     # étiquette
    b.part('cyl', (0.215, 0.215, 0.035), (0, 0, -0.2), PINK, can, seg=14)
    # main éloignée : carte des vins-tablette (prix délirants)
    cw = b.piv('wine_list', (0.06, 0, -0.08), J['handF'])
    b.part('rbox', (0.05, 0.28, 0.36), (0.02, 0, -0.1), BORDEAUX, cw)
    b.part('rbox', (0.03, 0.2, 0.26), (0.045, 0, -0.1), PINK, cw, r2=0.3)
    b.part('box', (0.03, 0.14, 0.03), (0.06, 0, -0.04), GOLD, cw)
    return J


VIEWS = (('face', 90), ('trois_quarts', 45), ('profil', 0), ('dos', 200))
renders = []
for name, fn, pose in (('serveur', build_serveur, dict(shN=70, elN=85, shF=10, elF=30, hipN=8, hipF=-8, kneeN=-6)),
                       ('sommelier', build_sommelier, dict(shN=60, elN=30, shF=15, elF=50, hipN=8, hipF=-8, kneeN=-6))):
    for old in [x for x in bpy.data.scenes if x.name == "S3K_" + name]:
        bpy.data.scenes.remove(old)
    sc = setup_scene("S3K_" + name, 420, 420, style='funk')
    b = B(sc)
    J = fn(b)
    apply_pose(J, pose)
    for label, yaw in VIEWS:
        for o in [o for o in sc.collection.objects if o.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        sprite_camera(sc, 420, 1.15, yaw=yaw, ppu=140)
        p = os.path.join(SHEET_DIR, "%s_%s.png" % (name, label))
        render_to(sc, p)
        renders.append(p)
    if EXPORT:
        apply_pose(J, {})
        export_glb(sc, os.path.join(MODEL_DIR, name + ".glb"))
result = {"renders": renders}
