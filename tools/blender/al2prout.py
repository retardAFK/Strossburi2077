# Validé par Maxime le 21/11/2026 (« Parfait »), version v2 mi-chair mi-robot. Style toon (02/12/2026) : même identité.
# Boss niveau 5 (Petite France 2067, après ASR-67 Premium+) : Al2 Prout, androïde chargé de la surveillance
# et de la sécurité des « consommateurs fidèles ». Personnage 100 % inventé (caricature du TYPE « chef de la
# sécurité / autorité »), d'aucune personne réelle. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\al2prout.py", encoding="utf-8").read())
# Étape VALIDATION : planche tools/blender/out/al2prout_*.png
# Choix de Maxime (21/11/2026) : « tourelle humanoïde style autorité sécuritaire » ; ridicule : bruits de pet
# (réacteurs dorsaux) + badge VIP clignotant ; inquiétant : caméras partout + scanner rouge ;
# « plus transhumain, mi-chair mi-robot » : visage et bras coupés en deux, chair / métal.
# Toon : volumes arrondis, épaulettes énormes, petite tête ronde sous la casquette, gants en moufle, caméras rondes.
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
NAVY, NAVY_D, STEEL, DARK, RED, GOLD, CYAN = '#26305a', '#1c2240', '#a8b2c8', '#22253a', '#ff2a46', '#ffc23a', '#38f2ff'
SKIN, SKIN_D, GLOVE = '#eaa98a', '#c8826a', '#f4f4fa'


def cam(b, parent, loc, rot=(0, 0, 0), s=1.0):
    """Petite caméra de surveillance : boîtier arrondi + objectif à œil rouge."""
    c = b.piv('cam', loc, parent)
    c.rotation_euler = [math.radians(a) for a in rot]
    b.part('rbox', (0.16 * s, 0.11 * s, 0.1 * s), (0, 0, 0), '#eceef6', c, r2=0.42)
    b.part('cyl', (0.08 * s, 0.08 * s, 0.05 * s), (0.09 * s, 0, 0), DARK, c, rot=(0, 90, 0), seg=10)
    b.part('sph', (0.05 * s, 0.05 * s, 0.05 * s), (0.11 * s, 0, 0), RED, c)
    return c


def build_al2prout(b):
    root = b.piv('root')
    # base-tourelle blindée (pas de jambes : il pivote sur place), roulement doré
    b.part('cyl', (1.3, 1.3, 0.36), (0, 0, 0.18), NAVY_D, root, seg=24)
    b.part('cyl', (1.36, 1.36, 0.08), (0, 0, 0.33), '#323c6a', root, seg=24)
    b.part('cyl', (1.06, 1.06, 0.12), (0, 0, 0.42), GOLD, root, seg=24)
    turret = b.piv('turret', (0, 0, 0.47), root)
    # torse d'uniforme de vigile, épaules énormes, petite tête : l'autorité par la masse
    b.part('rbox', (0.76, 1.02, 1.08), (0, 0, 0.6), NAVY, turret, r2=0.3)
    b.part('rbox', (0.05, 0.16, 0.6), (0.38, 0.12, 0.75), '#3a4680', turret, r2=0.4)          # patte de boutonnage
    for z in (0.55, 0.75, 0.95):
        b.part('sph', (0.05, 0.05, 0.05), (0.405, 0.12, z), GOLD, turret)
    for y in (-0.62, 0.62):
        b.part('rbox', (0.54, 0.52, 0.26), (0, y, 1.06), NAVY, turret, r2=0.45)               # épaulettes énormes
        b.part('rbox', (0.56, 0.54, 0.06), (0, y, 1.18), GOLD, turret, r2=0.45)               # galons or
    b.part('rbox', (0.8, 1.06, 0.1), (0, 0, 0.2), DARK, turret, r2=0.4)                        # ceinturon
    b.part('rbox', (0.07, 0.2, 0.12), (0.4, 0, 0.2), GOLD, turret, r2=0.35)
    # BADGE VIP clignotant (ridicule) : énorme, sur la poitrine
    badge = b.piv('badge', (0.39, -0.2, 0.8), turret)
    b.part('rbox', (0.06, 0.36, 0.26), (0, 0, 0), GOLD, badge, r2=0.35)
    b.part('rbox', (0.03, 0.28, 0.07), (0.025, 0, 0.04), RED, badge, r2=0.35)                  # bandeau « SÉCURITÉ PREMIUM+ »
    b.part('sph', (0.08, 0.08, 0.08), (0.04, 0.14, 0.11), RED, badge)                          # gyrophare du badge
    # bras : matraque et gants blancs ; avant-bras de chair (F) / avant-bras robot à vérins (N)
    for side, y in (('N', -0.62), ('F', 0.62)):
        sh = b.piv('sh' + side, (0, y, 0.95), turret)
        b.part('rbox', (0.3, 0.3, 0.7), (0.05, 0, -0.35), NAVY, sh, r2=0.4)
        el = b.piv('el' + side, (0.05, 0, -0.7), sh)
        if side == 'F':
            b.part('rbox', (0.24, 0.24, 0.5), (0.15, 0, -0.1), SKIN, el, rot=(0, -60, 0), r2=0.45)
        else:
            b.part('rbox', (0.15, 0.15, 0.5), (0.15, 0, -0.1), STEEL, el, rot=(0, -60, 0), r2=0.4)
            for dy in (-0.1, 0.1):                                                              # vérins
                b.part('cyl', (0.07, 0.07, 0.45), (0.15, dy, -0.06), '#5a6276', el, rot=(0, -60, 0), seg=10)
        b.part('sph', (0.3, 0.3, 0.3), (0.38, 0, 0.05), GLOVE, el)                              # gant en moufle
        b.part('sph', (0.12, 0.11, 0.14), (0.44, -0.12 if side == 'N' else 0.12, 0.13), GLOVE, el)  # pouce
    b.part('cyl', (0.1, 0.1, 0.72), (0.6, -0.62, 0.0), DARK, turret, rot=(0, 70, 0), seg=10)   # matraque
    # tête : petite, ronde, casquette d'officier ; visage TRANSHUMAIN : moitié chair (F) / moitié métal (N)
    head = b.piv('head', (0, 0, 1.3), turret)
    hc, hr = (0.02, 0, 0.18), (0.2, 0.2, 0.2)
    b.part('sph', (0.4, 0.4, 0.4), hc, SKIN, head, seg=16)
    b.part('sph', (0.42, 0.22, 0.42), (0.02, -0.1, 0.18), STEEL, head, seg=16)                 # moitié métal
    b.part('rbox', (0.04, 0.025, 0.36), (0.2, -0.002, 0.17), '#a83a4a', head, r2=0.4)          # suture
    for z in (0.08, 0.17, 0.26):
        b.part('rbox', (0.02, 0.05, 0.018), (0.215, 0.0, z), '#e0e4ee', head, r2=0.3)          # agrafes
    toon_eye(b, head, on_ellipsoid(hc, hr, 30, 8, 0.01), w=0.1, h=0.12, yaw=30, look=(-0.3, 0))  # œil humain
    toon_brow(b, head, on_ellipsoid(hc, hr, 30, 34, -0.01), w=0.11, yaw=30, tilt=-22, col='#3a2418', t=0.04)  # froncé
    b.part('sph', (0.1, 0.09, 0.09), (0.22, 0.05, 0.13), SKIN_D, head)                         # nez
    b.part('rbox', (0.03, 0.09, 0.025), (0.205, 0.07, 0.05), '#8a3a3a', head, rot=(14, 0, 0), r2=0.4)  # rictus
    b.part('cyl', (0.16, 0.16, 0.04), (0.2, -0.09, 0.2), DARK, head, rot=(0, 90, 0), seg=14)   # œil-scanner rouge
    b.part('cyl', (0.11, 0.11, 0.04), (0.215, -0.09, 0.2), RED, head, rot=(0, 90, 0), seg=14)
    b.part('rbox', (0.04, 0.12, 0.05), (0.2, -0.08, 0.06), DARK, head, r2=0.35)               # grille-bouche
    b.part('rbox', (0.025, 0.025, 0.2), (0.0, -0.21, 0.12), '#ff8a1a', head, r2=0.4)          # câbles qui sortent
    b.part('rbox', (0.025, 0.025, 0.16), (-0.06, -0.2, 0.08), CYAN, head, r2=0.4)
    b.part('cyl', (0.5, 0.5, 0.12), (0.02, 0, 0.4), NAVY, head, seg=18)                        # casquette
    b.part('cyl', (0.44, 0.44, 0.06), (0.02, 0, 0.33), DARK, head, seg=18)                     # bandeau
    b.part('rbox', (0.22, 0.42, 0.04), (0.2, 0, 0.31), DARK, head, rot=(0, -10, 0), r2=0.4)    # visière
    b.part('rbox', (0.035, 0.13, 0.08), (0.25, 0, 0.41), GOLD, head, r2=0.35)                  # insigne
    b.piv('scanner', (0.22, -0.08, 0.2), head)                                                  # origine du rayon rouge
    # CAMÉRAS PARTOUT (inquiétant)
    for loc, rot in (((0.32, -0.35, 1.0), (0, 0, -20)), ((0.32, 0.35, 0.55), (0, 0, 20)), ((0.1, -0.7, 1.25), (0, -20, -40)),
                     ((0.1, 0.7, 1.25), (0, -20, 40)), ((-0.38, 0, 0.9), (0, 0, 180)), ((0.0, 0, 1.78), (0, -30, 0)),
                     ((0.25, 0, 0.05), (0, 20, 0))):
        cam(b, turret, loc, rot)
    for a in range(0, 360, 60):  # couronne de caméras autour de la base
        r = math.radians(a)
        cam(b, root, (0.68 * math.cos(r), 0.68 * math.sin(r), 0.3), (0, 0, a), s=0.9)
    # RÉACTEURS DORSAUX « prout » (ridicule) : deux tuyères avec petits nuages verdâtres
    for y in (-0.22, 0.22):
        b.part('cyl', (0.2, 0.2, 0.3), (-0.42, y, 0.25), STEEL, turret, rot=(0, 90, 0), seg=14)
        b.part('cyl', (0.15, 0.15, 0.05), (-0.58, y, 0.25), DARK, turret, rot=(0, 90, 0), seg=14)
        for k, sz in enumerate((0.16, 0.12, 0.09)):
            b.part('sph', (sz, sz, sz), (-0.7 - k * 0.14, y, 0.22 - k * 0.04), '#c4d890', turret)
    b.piv('prout', (-0.6, 0, 0.25), turret)                                              # origine du nuage
    return root


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


def shoot(sc, path):
    """Rendu de planche : caméra à jour d'abord (sinon la lumière toon part d'une caméra périmée)."""
    sc.view_layers[0].update()
    render_to(sc, path)


renders = []
sc = scene("S3K_al2prout", 560, 600)
build_al2prout(B(sc))
for label, yaw in (('trois_quarts', 35), ('face', 90), ('dos', 215)):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 560, 1.15, yaw=yaw, ppu=210)
    p = os.path.join(SHEET_DIR, f"al2prout_{label}.png"); shoot(sc, p); renders.append(p)

sc3 = scene("S3K_al2prout_echelle", 560, 600)
win = bpy.context.window; prev = win.scene; win.scene = sc3
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
a = build_al2prout(B(sc3)); a.location = (0.3, 1.5, 0); a.rotation_euler = (0, 0, math.radians(-20))
sprite_camera(sc3, 560, 1.3, yaw=60, ppu=95)
p = os.path.join(SHEET_DIR, "al2prout_echelle.png"); shoot(sc3, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    s = scene("S3K_exp_al2prout", 64, 64)
    build_al2prout(B(s))
    export_glb(s, os.path.join(MODEL_DIR, "al2prout.glb"))
    result["glb"] = "al2prout.glb"
