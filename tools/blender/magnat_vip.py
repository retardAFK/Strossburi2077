# Validé par Maxime le 21/11/2026 (« parfait »).
# Boss du Kalt (2026) : le Magnat du Carré VIP. Personnage inventé (caricature du TYPE « flambeur de carré VIP »).
# Idée de Maxime : le Kalt est une boîte techno industrielle ALL BLACK ; « de base il ne doit pas y avoir de carré VIP
# au Kalt, c'est ça qui doit choquer » → le carré VIP doré de BlingCo jure violemment avec le béton noir.
# Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\magnat_vip.py", encoding="utf-8").read())
# Style toon (02/12/2026) : même identité (costume satin blanc, chemise ouverte, cheveux plaqués, lunettes de soleil la
# nuit, bracelets VIP et mocassins dorés, bouteille à étincelles dans chaque main ; carré VIP volant doré : estrade sur
# 4 réacteurs, potelets + cordons de velours, canapé capitonné, seau à champagne, néon rose « VIP ») ; gros ventre,
# grosse tête ronde (~1/4), sourire suffisant, formes rondes. Béton du Kalt en bleu nuit (planche seulement).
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
C = dict(gold='#ffc63a', gold_d='#d99a1c', gold_dd='#a8700e', satin='#f8f2e6', satin_d='#ddd2c2', skin='#eab48a',
         skin_d='#d3926a', hair='#3a2418', hair_l='#6a4430', glass='#1c1f30', lens='#3c2a5e', velvet='#c8183a',
         pink='#ff4fa8', pink_l='#ffd0ea', navy='#30365e', steel='#c8d0dc', flame='#ff8a2c', flame_l='#ffe07a',
         bottle='#1e7040', spark='#fff4a0', mouth='#8a3a3a', conc='#2a2c40', wall='#20223a', ipn='#3c405c')


def bottle(b, parent):
    """Bouteille à étincelles (feu de Bengale sur le goulot)."""
    b.part('cyl', (0.14, 0.14, 0.26), (0, 0, 0.1), C['bottle'], parent, seg=14)
    b.part('cyl', (0.145, 0.145, 0.08), (0, 0, 0.08), C['gold'], parent, seg=14)             # étiquette dorée
    b.part('cone', (0.14, 0.14, 0.1), (0, 0, 0.27), C['bottle'], parent, r2=0.45, seg=14)
    b.part('cyl', (0.07, 0.07, 0.12), (0, 0, 0.35), C['gold'], parent, seg=10)              # col doré
    b.part('sph', (0.12, 0.12, 0.12), (0, 0, 0.43), C['spark'], parent)
    for k in range(5):                                                                        # étincelles
        a = k * 1.26
        b.part('rbox', (0.05, 0.05, 0.05), (0.085 * math.cos(a), 0.085 * math.sin(a), 0.46 + 0.02 * k), C['spark'], parent,
               rot=(45, 45, 0), r2=0.3)


def magnat(b, parent):
    """Le flambeur, affalé : costume satin blanc, chemise ouverte, lunettes de soleil la nuit, bracelets VIP dorés,
    une bouteille à étincelles dans chaque main."""
    p = b.piv('magnat', (0, 0, 0), parent)
    bc, br = (0, 0, 0.34), (0.32, 0.34, 0.33)
    b.part('sph', [r * 2 for r in br], bc, C['satin'], p)                                     # gros ventre en satin
    lp = b.piv('fx_col', on_ellipsoid(bc, br, 0, 30, inset=0.01), p)                         # chemise ouverte (V)
    lp.rotation_euler = (0, math.radians(-30), 0)
    b.part('prism', (0.03, 0.26, 0.3), (0, 0, 0), C['satin_d'], lp, rot=(180, 0, 0))
    b.part('prism', (0.03, 0.2, 0.24), (0.008, 0, 0.02), C['skin'], lp, rot=(180, 0, 0))
    for sg in (-1, 1):
        b.part('rbox', (0.6, 0.23, 0.22), (0.3, sg * 0.14, 0.06), C['satin'], p, r2=0.4)    # jambes allongées
        b.part('rbox', (0.26, 0.18, 0.15), (0.66, sg * 0.14, 0.07), C['gold'], p, r2=0.45)   # mocassins dorés
        b.part('rbox', (0.27, 0.19, 0.04), (0.665, sg * 0.14, 0.0), C['gold_d'], p, r2=0.4)
    b.part('sph', (0.06, 0.06, 0.06), (0.325, 0, 0.2), C['gold'], p)                         # bouton doré
    h = b.piv('head', (0.02, 0, 0.62), p)
    b.part('sph', (0.44, 0.42, 0.46), (0.02, 0, 0.23), C['skin'], h, seg=16)
    b.part('sph', (0.46, 0.46, 0.26), (0.04, 0, 0.12), C['skin'], h, seg=16)                 # bajoues
    b.part('sph', (0.14, 0.12, 0.12), (0.25, 0, 0.2), C['skin_d'], h)                        # nez
    b.part('sph', (0.48, 0.46, 0.26), (-0.04, 0, 0.36), C['hair'], h, seg=16)                # cheveux plaqués
    b.part('sph', (0.26, 0.1, 0.05), (0.0, -0.09, 0.465), C['hair_l'], h)                   # brillant du gel
    for sg in (-1, 1):
        b.part('sph', (0.07, 0.06, 0.12), (0.0, sg * 0.21, 0.22), C['skin_d'], h)            # oreilles
        lens = b.piv('fx_lens', (0.215, sg * 0.09, 0.29), h)
        lens.rotation_euler = (0, 0, math.radians(sg * 20))
        b.part('rbox', (0.05, 0.16, 0.1), (0, 0, 0), C['glass'], lens, r2=0.45)              # lunettes de soleil (la nuit)
        b.part('rbox', (0.03, 0.13, 0.07), (0.015, 0, 0), C['lens'], lens, r2=0.45)
        b.part('box', (0.02, 0.05, 0.02), (0.032, -0.03, 0.015), '#ffffff', lens, rot=(-25, 0, 0))
        b.part('box', (0.22, 0.02, 0.03), (0.1, sg * 0.2, 0.3), C['glass'], h)
    b.part('box', (0.04, 0.05, 0.035), (0.235, 0, 0.3), C['glass'], h)
    toon_brow(b, h, (0.21, -0.09, 0.4), w=0.13, yaw=-20, tilt=8, col=C['hair'], t=0.04)       # un sourcil levé
    toon_brow(b, h, (0.2, 0.09, 0.37), w=0.13, yaw=20, tilt=-6, col=C['hair'], t=0.04)
    b.part('rbox', (0.03, 0.17, 0.045), (0.245, 0.01, 0.08), C['mouth'], h, rot=(-12, 0, 0), r2=0.45)  # sourire suffisant
    b.part('rbox', (0.035, 0.12, 0.022), (0.25, 0.01, 0.088), C['satin'], h, rot=(-12, 0, 0), r2=0.4)
    for side, y, s in (('N', -0.336, -1), ('F', 0.336, 1)):
        sh = b.piv('sh' + side, (0, y, 0.5), p)
        sh.rotation_euler = (math.radians(-60 * s), 0, 0)                                    # bras levés, bouteilles en l'air
        b.part('sph', (0.22, 0.22, 0.22), (0, 0, 0), C['satin'], sh)
        b.part('rbox', (0.19, 0.19, 0.36), (0, 0, 0.17), C['satin'], sh, r2=0.45)
        b.part('cyl', (0.21, 0.21, 0.07), (0, 0, 0.33), C['gold'], sh, seg=14)                # bracelet VIP doré
        b.part('sph', (0.21, 0.2, 0.21), (0, 0, 0.42), C['skin'], sh)                         # main
        bt = b.piv('bouteille' + side, (0, 0, 0.44), sh)
        bottle(b, bt)
    return p


def build_magnat(b):
    root = b.piv('root')
    # CARRÉ VIP volant : estrade dorée sur réacteurs, cordons de velours rouge, canapé doré capitonné
    sofa = b.piv('carre_vip', (0, 0, 0.9), root)
    b.part('cyl', (1.8, 1.8, 0.22), (0, 0, 0), C['gold_d'], sofa, seg=24)
    b.part('cyl', (1.88, 1.88, 0.06), (0, 0, 0.12), C['gold'], sofa, seg=24)
    b.part('cyl', (1.5, 1.5, 0.06), (0, 0, -0.13), C['gold_dd'], sofa, seg=24)
    posts = []
    for a in range(0, 360, 60):                                                              # potelets + cordons rouges
        r = math.radians(a)
        x, y = 0.82 * math.cos(r), 0.82 * math.sin(r)
        posts.append((x, y))
        b.part('cyl', (0.08, 0.08, 0.44), (x, y, 0.36), C['gold'], sofa, seg=10)
        b.part('sph', (0.13, 0.13, 0.13), (x, y, 0.6), C['gold'], sofa)
    for (x0, y0), (x1, y1) in zip(posts, posts[1:] + posts[:1]):
        mx, my, mz = (x0 + x1) / 2, (y0 + y1) / 2, 0.44
        for (ax, ay, az), (bx, by, bz) in (((x0, y0, 0.54), (mx, my, mz)), ((mx, my, mz), (x1, y1, 0.54))):
            dx, dy, dz = bx - ax, by - ay, bz - az
            L = math.sqrt(dx * dx + dy * dy + dz * dz)
            yaw, pitch = math.degrees(math.atan2(dy, dx)), math.degrees(math.atan2(dz, math.hypot(dx, dy)))
            b.part('cyl', (0.055, 0.055, L + 0.03), ((ax + bx) / 2, (ay + by) / 2, (az + bz) / 2), C['velvet'], sofa,
                   rot=(0, 90 - pitch, yaw), seg=8)
        b.part('sph', (0.065, 0.065, 0.065), (mx, my, mz), C['velvet'], sofa)
    b.part('rbox', (0.55, 1.25, 0.3), (-0.35, 0, 0.3), C['gold'], sofa)                      # assise
    b.part('rbox', (0.3, 1.36, 0.66), (-0.63, 0, 0.5), C['gold'], sofa, r2=0.4)              # dossier capitonné
    b.part('cyl', (0.32, 0.32, 1.42), (-0.63, 0, 0.84), C['gold'], sofa, rot=(90, 0, 0), seg=16)
    for sg in (-1, 1):
        b.part('rbox', (0.6, 0.2, 0.42), (-0.36, sg * 0.68, 0.38), C['gold'], sofa, r2=0.45)  # accoudoirs
    for z, ys in ((0.42, (-0.42, 0, 0.42)), (0.64, (-0.21, 0.21))):                         # capitons
        for yy in ys:
            b.part('sph', (0.07, 0.07, 0.07), (-0.475, yy, z), C['gold_dd'], sofa)
    # néon rose « VIP » posé sur le potelet avant (il jure)
    b.part('rbox', (0.07, 0.9, 0.26), (0.82, 0, 0.8), C['pink'], sofa, r2=0.45)
    lt = C['pink_l']
    for a, yy in ((22, -0.27), (-22, -0.2)):                                                 # V
        b.part('rbox', (0.02, 0.035, 0.15), (0.86, yy, 0.8), lt, sofa, rot=(a, 0, 0), r2=0.4)
    b.part('rbox', (0.02, 0.035, 0.15), (0.86, -0.02, 0.8), lt, sofa, r2=0.4)                # I
    b.part('rbox', (0.02, 0.035, 0.15), (0.86, 0.15, 0.8), lt, sofa, r2=0.4)                 # P
    b.part('rbox', (0.02, 0.1, 0.08), (0.86, 0.2, 0.835), lt, sofa, r2=0.4)
    b.part('rbox', (0.022, 0.035, 0.03), (0.866, 0.205, 0.835), C['pink'], sofa, r2=0.4)
    # seau à champagne
    b.part('cyl', (0.3, 0.3, 0.32), (0.42, 0.55, 0.31), C['steel'], sofa, seg=14)
    b.part('cyl', (0.34, 0.34, 0.05), (0.42, 0.55, 0.47), C['steel'], sofa, seg=14)
    b.part('cyl', (0.09, 0.09, 0.3), (0.42, 0.55, 0.55), C['bottle'], sofa, rot=(-18, 0, 0), seg=10)
    b.part('cyl', (0.06, 0.06, 0.08), (0.42, 0.51, 0.7), C['gold'], sofa, rot=(-18, 0, 0), seg=10)
    for x, y in ((0.6, 0.6), (0.6, -0.6), (-0.6, 0.6), (-0.6, -0.6)):                        # réacteurs dessous
        b.part('cyl', (0.28, 0.28, 0.3), (x, y, -0.25), C['navy'], sofa, seg=14)
        b.part('cyl', (0.32, 0.32, 0.06), (x, y, -0.16), C['gold'], sofa, seg=14)
        b.part('cone', (0.24, 0.24, 0.36), (x, y, -0.56), C['flame'], sofa, rot=(180, 0, 0), seg=12)
        b.part('cone', (0.14, 0.14, 0.24), (x, y, -0.48), C['flame_l'], sofa, rot=(180, 0, 0), seg=10)
    magnat(b, sofa).location = (-0.3, 0, 0.5)
    return root


def kalt_decor(b):
    """Bout de décor du Kalt pour juger le contraste : béton sombre, poutres d'acier, grille, stroboscope."""
    d = b.piv('kalt', (0, 0, 0))
    b.part('box', (6, 6, 0.1), (0, 0, -0.05), C['conc'], d)
    b.part('box', (0.3, 6, 3.5), (-2.6, 0, 1.75), C['wall'], d)
    for y in (-2, 0, 2):
        b.part('rbox', (0.22, 0.22, 3.5), (-2.3, y, 1.75), C['ipn'], d)
    b.part('rbox', (0.12, 5, 0.16), (-2.3, 0, 3.3), C['ipn'], d)
    b.part('rbox', (0.16, 0.6, 0.16), (-2.2, -1, 3.0), '#f4f0e8', d)                         # strobo
    b.part('box', (4, 0.025, 0.025), (0, 0.5, 2.5), '#ff1a3c', d, rot=(0, 0, 30))            # laser
    return d


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


def shoot(sc, name, size, cz, yaw, ppu):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, size, cz, yaw=yaw, ppu=ppu)
    sc.view_layers[0].update()  # sinon la lumière toon lit une matrice de caméra périmée
    p = os.path.join(SHEET_DIR, name); render_to(sc, p)
    return p


renders = []
sc = scene("S3K_magnat", 640, 600)
kalt_decor(B(sc))
build_magnat(B(sc))
for label, yaw in (('trois_quarts', 35), ('face', 90)):
    renders.append(shoot(sc, f"magnat_{label}.png", 640, 1.5, yaw, 135))
sc2 = scene("S3K_magnat_perso", 420, 420)
magnat(B(sc2), None)
renders.append(shoot(sc2, "magnat_perso.png", 420, 0.55, 40, 220))
result = {"renders": renders}

if EXPORT:
    s = scene("S3K_exp_magnat", 64, 64)
    build_magnat(B(s))
    export_glb(s, os.path.join(MODEL_DIR, "magnat_vip.glb"))
    result["glb"] = "magnat_vip.glb"
