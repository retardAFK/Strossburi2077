# Compagnons invocables : Stork (cigogne, attaquante) et Dylagne (ragondin, soin + dégâts de zone).
# Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\compagnons.py", encoding="utf-8").read())
# Étape VALIDATION : planches tools/blender/out/stork_*.png, dylagne_*.png, compagnons_echelle.png
# EXPORT = True après validation : assets/models/stork.glb, dylagne.glb
# Validé par Maxime le 21/11/2026 (« parfait »). Choix de Maxime : Stork attaquante ; Dylagne « heal et dégât de zone » ;
# style « mélange supporters du kop + membres de SCN » ; ils s'expriment par cris + bulles d'icônes.
# Style toon (02/12/2026) : mêmes compagnons, version animaux de dessin animé « mignons mais stylés » : corps ronds,
# grosses têtes, grands yeux (ceux de Stork derrière ses lunettes de vol cyan), grosses pattes. Mêmes accessoires.
# Les deux regardent vers +X, pieds à l'origine. Pivots lus par le jeu : wingN/F, neck, head, beak (Stork) ;
# drum, tail, head, pack (Dylagne) ; + root, body, legN/F.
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
s3k_lib.PATTERNS['satin_bw'] = s3k_lib._pattern_stripes('#1f5fd0', '#f6f8ff', w=4, vertical=False)
BLUE, WHITE, DARK, STEEL, CYAN = '#1f5fd0', '#fbf8f0', '#23263a', '#c8cee0', '#38e8ff'
ORANGE, ORANGE_D, FEATHER = '#ff5a1f', '#d8401a', '#2a2238'
FUR, FUR_D, FUR_L, NOSE, TOOTH = '#9a6236', '#6a4024', '#e0b07a', '#4a2a20', '#ff8a1a'


def build_stork(b):
    """Cigogne d'Alsace attaquante : plumage blanc, rémiges noires, long bec et pattes rouge-orangé.
    Kop : écharpe bleu-blanc. SCN : lunettes de vol à verres cyan + oreillette."""
    root = b.piv('root')
    for side, sg in (('N', -1), ('F', 1)):
        leg = b.piv('leg' + side, (0, sg * 0.09, 0.56), root)
        b.part('cyl', (0.07, 0.07, 0.3), (0, 0, -0.14), ORANGE, leg, seg=10)
        b.part('sph', (0.1, 0.1, 0.1), (0, 0, -0.3), ORANGE, leg)                          # articulation
        b.part('cyl', (0.065, 0.065, 0.24), (0.01, 0, -0.42), ORANGE, leg, seg=10)
        for a in (-28, 0, 28):                                                               # grosses pattes à 3 doigts
            b.part('rbox', (0.2, 0.06, 0.05), (0.07 * math.cos(math.radians(a)) + 0.02, 0.07 * math.sin(math.radians(a)), -0.53),
                   ORANGE_D, leg, rot=(0, 0, a), r2=0.45)
    body = b.piv('body', (0, 0, 0.74), root)
    b.part('sph', (0.62, 0.42, 0.44), (0, 0, 0), WHITE, body, seg=16)                       # corps rond
    for k, (dz, a) in enumerate(((0.04, -14), (-0.03, -4))):                                # queue noire
        b.part('rbox', (0.26, 0.2 - k * 0.04, 0.06), (-0.34, 0, dz), FEATHER, body, rot=(0, a, 0), r2=0.45)
    for side, sg in (('N', -1), ('F', 1)):
        w = b.piv('wing' + side, (0.06, sg * 0.2, 0.1), body)
        b.part('sph', (0.46, 0.08, 0.26), (-0.12, sg * 0.01, -0.07), WHITE, w)                # aile repliée
        b.part('sph', (0.3, 0.07, 0.18), (-0.33, sg * 0.015, -0.1), FEATHER, w)               # rémiges noires
        b.part('rbox', (0.2, 0.05, 0.06), (-0.42, sg * 0.015, -0.16), FEATHER, w, rot=(0, -12, 0), r2=0.45)
    neck = b.piv('neck', (0.2, 0, 0.1), body)
    b.part('cyl', (0.15, 0.15, 0.34), (0.03, 0, 0.15), WHITE, neck, rot=(0, 10, 0), seg=14)
    b.part('cyl', (0.26, 0.26, 0.09), (0.0, 0, 0.06), 'tex:satin_bw', neck, seg=14)         # écharpe
    b.part('rbox', (0.06, 0.09, 0.2), (-0.09, -0.11, -0.02), 'tex:satin_bw', neck, rot=(-12, 24, 0), r2=0.4)
    head = b.piv('head', (0.07, 0, 0.34), neck)
    hc, hr = (0.02, 0, 0.0), (0.17, 0.15, 0.155)
    b.part('sph', (hr[0] * 2, hr[1] * 2, hr[2] * 2), hc, WHITE, head, seg=16)               # grosse tête ronde
    b.part('cone', (0.11, 0.11, 0.38), (0.35, 0, -0.04), ORANGE, head, rot=(0, 96, 0), seg=12)  # long bec
    b.part('cyl', (0.35, 0.31, 0.05), (0.01, 0, 0.045), DARK, head, rot=(0, -8, 0), seg=16)  # sangle des lunettes
    for sg in (-1, 1):                                                                       # lunettes de vol cyan + yeux
        loc = on_ellipsoid(hc, hr, sg * 36, 12)
        b.part('cyl', (0.17, 0.17, 0.05), loc, DARK, head, rot=(90, 0, 90 + sg * 36), seg=14)
        toon_eye(b, head, on_ellipsoid(hc, hr, sg * 36, 12, inset=-0.02), w=0.115, h=0.125, yaw=sg * 36,
                 look=(-sg * 0.3, 0.1), white='#bdf6ff')
    b.part('sph', (0.06, 0.05, 0.06), (-0.03, -0.155, -0.03), DARK, head)                    # oreillette
    b.part('sph', (0.025, 0.02, 0.025), (-0.03, -0.18, -0.01), CYAN, head)
    b.piv('beak', (0.54, 0, -0.06), head)
    return root


def build_dylagne(b):
    """Ragondin trapu : soin + dégâts de zone. Kop : bob bleu-blanc + grosse caisse de tribune sur le ventre
    (coup de grosse caisse = onde de choc de zone). SCN : sacoche à croix cyan (soin), antenne bricolée."""
    root = b.piv('root')
    for side, sg in (('N', -1), ('F', 1)):
        leg = b.piv('leg' + side, (0.04, sg * 0.14, 0.12), root)
        b.part('rbox', (0.14, 0.13, 0.12), (0, 0, -0.03), FUR_D, leg, r2=0.45)
        b.part('rbox', (0.22, 0.14, 0.07), (0.05, 0, -0.085), FUR_D, leg, r2=0.45)            # grosse patte
    body = b.piv('body', (0, 0, 0.33), root)
    b.part('sph', (0.58, 0.5, 0.5), (0, 0, 0), FUR, body, seg=16)                           # corps rond
    b.part('sph', (0.34, 0.36, 0.38), (0.14, 0, -0.03), FUR_L, body)                        # ventre clair
    tail = b.piv('tail', (-0.26, 0, -0.15), body)
    b.part('sph', (0.44, 0.14, 0.07), (-0.2, 0, -0.03), FUR_D, tail, rot=(0, 8, 0))          # queue plate
    head = b.piv('head', (0.2, 0, 0.21), body)
    hc, hr = (0.02, 0, 0.02), (0.2, 0.21, 0.18)
    b.part('sph', (hr[0] * 2, hr[1] * 2, hr[2] * 2), hc, FUR, head, seg=16)                 # grosse tête
    b.part('sph', (0.2, 0.26, 0.15), (0.17, 0, -0.06), FUR_L, head)                         # museau
    b.part('sph', (0.08, 0.1, 0.07), (0.27, 0, -0.03), NOSE, head)                          # truffe
    for sg in (-1, 1):
        b.part('rbox', (0.04, 0.05, 0.08), (0.24, sg * 0.028, -0.15), TOOTH, head, r2=0.4)   # incisives orange
        toon_eye(b, head, on_ellipsoid(hc, hr, sg * 30, 16), w=0.09, h=0.11, yaw=sg * 30, look=(-sg * 0.2, 0))
        b.part('sph', (0.07, 0.08, 0.08), (-0.02, sg * 0.18, 0.13), FUR_D, head)              # oreilles rondes
        for k in (-1, 1):                                                                     # moustaches
            b.part('box', (0.008, 0.1, 0.008), (0.22, sg * 0.16, -0.06 + k * 0.025), '#fffaf0', head,
                   rot=(sg * k * 10, 0, sg * 10))
    b.part('cone', (0.46, 0.46, 0.07), (0, 0, 0.15), 'tex:satin_bw', head, r2=0.66, seg=16)  # bob : bord rayé tombant
    b.part('cyl', (0.3, 0.3, 0.08), (-0.01, 0, 0.21), BLUE, head, seg=16)                   # bob : calotte
    b.part('sph', (0.3, 0.3, 0.12), (-0.01, 0, 0.25), BLUE, head, seg=16)
    b.part('cyl', (0.31, 0.31, 0.035), (-0.01, 0, 0.19), WHITE, head, seg=16)
    # grosse caisse de tribune sur le ventre (onde de choc) + mailloche
    drum = b.piv('drum', (0.25, 0, -0.08), body)
    b.part('cyl', (0.34, 0.34, 0.16), (0, 0, 0), BLUE, drum, rot=(0, 90, 0), seg=16)
    b.part('cyl', (0.29, 0.29, 0.17), (0, 0, 0), WHITE, drum, rot=(0, 90, 0), seg=16)
    b.part('cyl', (0.35, 0.35, 0.03), (0.07, 0, 0), STEEL, drum, rot=(0, 90, 0), seg=16)    # cercle
    b.part('cyl', (0.17, 0.17, 0.175), (0, 0, 0), BLUE, drum, rot=(0, 90, 0), seg=16)       # rond bleu peint
    b.part('cyl', (0.12, 0.12, 0.18), (0, 0, 0), WHITE, drum, rot=(0, 90, 0), seg=16)
    for k in range(6):                                                                       # tirants
        a = math.radians(k * 60 + 30)
        b.part('rbox', (0.1, 0.03, 0.03), (0, 0.175 * math.cos(a), 0.175 * math.sin(a)), STEEL, drum, r2=0.4)
    for sg in (-1, 1):
        b.part('sph', (0.11, 0.1, 0.1), (0.02, sg * 0.18, 0.04), FUR_D, drum)                 # pattes avant
    b.part('cyl', (0.03, 0.03, 0.26), (0.06, -0.2, 0.12), '#c98b52', drum, rot=(28, 0, 0), seg=8)
    b.part('sph', (0.08, 0.08, 0.08), (0.06, -0.26, 0.23), WHITE, drum)                     # mailloche
    # sacoche de soin SCN sur le dos + antenne bricolée
    pack = b.piv('pack', (-0.18, 0, 0.16), body)
    b.part('rbox', (0.18, 0.3, 0.22), (0, 0, 0), DARK, pack, r2=0.4)
    b.part('rbox', (0.03, 0.12, 0.04), (-0.095, 0, 0.0), CYAN, pack, r2=0.3)
    b.part('rbox', (0.03, 0.04, 0.12), (-0.095, 0, 0.0), CYAN, pack, r2=0.3)
    b.part('cyl', (0.02, 0.02, 0.24), (-0.03, 0.11, 0.2), STEEL, pack, seg=8)
    b.part('sph', (0.06, 0.06, 0.06), (-0.03, 0.11, 0.33), CYAN, pack)
    return root


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


def views(name, fn, cz, frame, ppu, vs=(('trois_quarts', 40), ('profil', 0), ('face', 90))):
    sc = scene("S3K_" + name, frame, frame)
    fn(B(sc))
    out = []
    for label, yaw in vs:
        for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        sprite_camera(sc, frame, cz, yaw=yaw, ppu=ppu)
        p = os.path.join(SHEET_DIR, f"{name}_{label}.png")
        render_to(sc, p)
        out.append(p)
    return out


renders = views('stork', build_stork, 0.68, 480, 270)
renders += views('dylagne', build_dylagne, 0.4, 480, 440)

sc = scene("S3K_compagnons_echelle", 720, 520)
win = bpy.context.window; prev = win.scene; win.scene = sc
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
s = build_stork(B(sc)); s.location = (0.2, -1.1, 0)
d = build_dylagne(B(sc)); d.location = (0.3, 1.0, 0)
sprite_camera(sc, 720, 1.05, yaw=50, ppu=165)
p = os.path.join(SHEET_DIR, "compagnons_echelle.png"); render_to(sc, p); renders.append(p)
result = {"renders": renders}


def export(name, fn):
    s = scene("S3K_exp_" + name, 64, 64)
    fn(B(s))
    export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
    return name


if EXPORT:
    result["glb"] = [export('stork', build_stork), export('dylagne', build_dylagne)]
