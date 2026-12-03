# Boss niveau 2 (Meinau 2026) : Egboehly, le multipropriétaire. Personnage 100 % inventé : caricature du TYPE
# (le financier qui collectionne les clubs comme des actifs), d'aucune personne réelle.
# Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\egboehly.py", encoding="utf-8").read())
# Étape VALIDATION : planche tools/blender/out/egboehly_<variante>_*.png
# Validé par Maxime le 21/11/2026 (variante A, « un peu plus chevelu », « cheveux noirs et c'est parfait »). Choix de Maxime : financier qui PILOTE l'hydre depuis une loge VIP, lunettes-dollar,
# ton grotesque ET inquiétant, têtes mécaniques (écussons de clubs inventés, couleurs génériques).
# Style toon (02/12/2026) : même boss en dessin animé. Pilote : grosse tête, gros nez, sourire carnassier, sourcils
# épais au-dessus des lunettes-dollar, banane gominée noire, ventre rond dans le costume vert billet. Hydre : châssis
# arrondi sur chenilles, cous en vertèbres d'acier, têtes de serpent robotiques aux gros yeux rouges et sourcils
# de métal, écussons inventés bien visibles. Même géométrie des cous (portée de la morsure inchangée).
# Pivots lus par le jeu : root, hydra, neck ×5 et head_club ×5 (créés dans le même ordre), loge, pilot, head.
import importlib, sys, os, math
import bpy
from mathutils import Vector
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
GOLD, DARK, STEEL, STEEL_D, RED = '#ffc02e', '#22263a', '#a4acc2', '#5c647c', '#ff1f45'
CHASSIS, CHASSIS_L, HEAD, JAW = '#565d7a', '#6a7392', '#4e566e', '#3a4058'
SKIN, SKIN_D, HAIR = '#f0b48c', '#dc9670', '#1f1c2c'
VARIANTS = {
    'A': dict(suit='#1d7044', suit_d='#165834', shirt='#fff6e0', tie=GOLD, pod='#2e3350', label='costume vert billet'),
    'B': dict(suit='#f2f0ea', suit_d='#d8d4cc', shirt='#22263a', tie=RED, pod='#ffffff', label='costume blanc de yacht'),
}
CRESTS = ['#d01a2a', '#2ab04a', '#ffd23f', '#8a3ad0', '#ff7a1a']  # écussons inventés : couleurs génériques
PILOT_K = 1.2  # le pilote un peu plus grand que nature : c'est le visage du boss, lisible de loin


def glyph(b, parent, ch, loc, h, col, yaw=90):
    """Un caractère en relief (ici le « $ » des lunettes), centré sur loc, tourné vers +X."""
    cu = bpy.data.curves.new('txt', 'FONT')
    cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y = ch, h * 1.25, 0.006, 'CENTER', 'CENTER'
    tmp = bpy.data.objects.new('txt', cu)
    b.sc.collection.objects.link(tmp)
    dg = b.sc.view_layers[0].depsgraph
    dg.update()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp, do_unlink=True)
    o = bpy.data.objects.new('p_txt', me)
    b.sc.collection.objects.link(o)
    me.materials.append(M(col))
    o.parent, o.location, o.rotation_euler = parent, loc, (math.radians(90), 0, math.radians(yaw))
    return o


def financier(b, parent, V):
    """Le pilote, assis : ventre rond, grosse tête, banane gominée, lunettes-dollar, oreillette, mains aux manettes."""
    p = b.piv('pilot', (0, 0, 0), parent)
    b.part('sph', (0.66, 0.74, 0.7), (0.02, 0, 0.34), V['suit'], p, seg=16)            # ventre dans le costume
    b.part('sph', (0.5, 0.3, 0.5), (0.1, 0, 0.42), V['shirt'], p, seg=14)              # plastron de chemise
    b.part('rbox', (0.05, 0.11, 0.34), (0.345, 0, 0.36), V['tie'], p, rot=(0, -14, 0), r2=0.4)  # cravate or
    b.part('rbox', (0.07, 0.14, 0.08), (0.33, 0, 0.56), V['tie'], p, r2=0.45)          # nœud
    for sg in (-1, 1):
        b.part('rbox', (0.12, 0.12, 0.42), (0.24, sg * 0.15, 0.46), V['suit_d'], p, rot=(sg * 18, -10, 0), r2=0.4)  # revers
        b.part('sph', (0.24, 0.24, 0.24), (0.0, sg * 0.36, 0.56), V['suit'], p)          # épaule
        b.part('rbox', (0.2, 0.2, 0.38), (0.14, sg * 0.4, 0.42), V['suit'], p, rot=(0, -55, 0))  # bras vers les manettes
        b.part('rbox', (0.05, 0.05, 0.22), (0.42, sg * 0.36, 0.2), DARK, p)                 # manette
        b.part('sph', (0.09, 0.09, 0.09), (0.42, sg * 0.36, 0.33), RED, p)
        b.part('sph', (0.2, 0.19, 0.2), (0.38, sg * 0.4, 0.26), SKIN, p)                    # main en moufle
        b.part('sph', (0.08, 0.07, 0.09), (0.45, sg * 0.33, 0.3), SKIN, p)                  # pouce
    h = b.piv('head', (0.04, 0, 0.7), p)
    hc, hr = (0.02, 0, 0.2), (0.23, 0.22, 0.24)
    b.part('sph', (hr[0] * 2, hr[1] * 2, hr[2] * 2), hc, SKIN, h, seg=16)
    b.part('sph', (0.44, 0.44, 0.24), (0.05, 0, 0.07), SKIN, h, seg=16)                # mâchoire carrée
    b.part('sph', (0.14, 0.13, 0.12), (0.28, 0, 0.17), SKIN_D, h)                      # gros nez
    for sg in (-1, 0, 1):                                                              # sourire carnassier (arc)
        m = b.piv('fx_grin', (0.262 - abs(sg) * 0.03, sg * 0.1, 0.05 + abs(sg) * 0.025), h)
        m.rotation_euler = (math.radians(sg * 28), 0, math.radians(sg * 30))
        b.part('rbox', (0.04, 0.12, 0.07), (0, 0, 0), '#7a2430', m, r2=0.45)
        b.part('rbox', (0.045, 0.11, 0.032), (0.004, 0, 0.014), '#fffaf0', m, r2=0.4)   # dents serrées
    for sg in (-1, 1):
        b.part('sph', (0.08, 0.06, 0.12), (0.0, sg * 0.235, 0.2), SKIN_D, h)              # oreilles
        lens = b.piv('fx_lens', (0.235, sg * 0.1, 0.27), h)
        lens.rotation_euler = (0, 0, math.radians(sg * 18))
        b.part('rbox', (0.05, 0.17, 0.15), (0, 0, 0), GOLD, lens, r2=0.45)                # monture or
        b.part('rbox', (0.03, 0.13, 0.11), (0.015, 0, 0), '#2ab04a', lens, r2=0.45)       # verre vert
        glyph(b, lens, '$', (0.034, 0, 0), 0.09, GOLD)                                    # le « $ »
        b.part('rbox', (0.22, 0.02, 0.025), (0.12, sg * 0.215, 0.29), GOLD, h)             # branches
        toon_brow(b, h, (0.24, sg * 0.1, 0.38), w=0.15, yaw=sg * 18, tilt=-sg * 16, col=HAIR, t=0.045)
    b.part('rbox', (0.04, 0.05, 0.03), (0.25, 0, 0.29), GOLD, h)                        # pont des lunettes
    b.part('sph', (0.07, 0.06, 0.07), (0.02, -0.26, 0.17), GOLD, h)                      # oreillette or
    # banane gominée noire, rabattue en arrière (coiffure inventée, validée : « un peu plus chevelu »)
    b.part('sph', (0.42, 0.45, 0.2), (-0.08, 0, 0.39), HAIR, h, seg=16)
    b.part('sph', (0.3, 0.38, 0.26), (0.1, 0, 0.5), HAIR, h, rot=(0, -30, 0), seg=14)  # la banane, dressée devant
    b.part('sph', (0.3, 0.42, 0.2), (-0.06, 0, 0.47), HAIR, h, rot=(0, 18, 0), seg=14)  # rabattue vers l'arrière
    b.part('sph', (0.3, 0.46, 0.34), (-0.14, 0, 0.25), HAIR, h, seg=14)                # nuque
    for sg in (-1, 1):
        b.part('rbox', (0.07, 0.05, 0.14), (0.1, sg * 0.21, 0.3), HAIR, h, r2=0.45)       # pattes
        b.part('rbox', (0.26, 0.03, 0.025), (0.0, sg * 0.07, 0.58), '#4e5070', h, rot=(0, 14, 0), r2=0.4)  # reflets du gel
    return p


def pod(b, parent, V):
    """Loge VIP de pilotage : siège en cuir bordeaux, console, écran de cours de bourse vert."""
    lo = b.piv('loge', (0, 0, 0), parent)
    b.part('rbox', (1.1, 1.2, 0.35), (0, 0, 0), V['pod'], lo, r2=0.35)
    b.part('rbox', (1.12, 1.22, 0.07), (0, 0, 0.14), GOLD, lo, r2=0.4)                 # liseré or
    b.part('rbox', (0.28, 1.0, 0.95), (-0.42, 0, 0.6), '#7a1e2a', lo, r2=0.3)          # dossier cuir
    b.part('sph', (0.3, 1.0, 0.3), (-0.42, 0, 1.05), '#7a1e2a', lo)                    # haut du dossier, arrondi
    for y in (-0.25, 0.0, 0.25):
        for z in (0.5, 0.8):
            b.part('sph', (0.04, 0.05, 0.05), (-0.28, y, z), '#4e1018', lo)                # capitons
    for sg in (-1, 1):
        b.part('rbox', (0.6, 0.16, 0.22), (-0.15, sg * 0.52, 0.3), '#7a1e2a', lo, r2=0.4)  # accoudoirs
    scr = b.piv('ecran', (0.52, 0, 0.42), lo)
    scr.rotation_euler = (0, math.radians(-20), 0)
    b.part('rbox', (0.06, 0.56, 0.34), (0, 0, 0), DARK, scr, r2=0.3)                    # écran bourse
    for i, hgt in enumerate((0.06, 0.12, 0.09, 0.17, 0.24)):
        b.part('rbox', (0.02, 0.07, hgt), (0.035, -0.18 + i * 0.09, -0.13 + hgt / 2), '#3ad060', scr, r2=0.3)
    pi = financier(b, lo, V)
    pi.location, pi.scale = (-0.08, 0, 0.18), (PILOT_K, PILOT_K, PILOT_K)
    return lo


def neck_head(b, parent, base, ang, col, n=7):
    """Un cou mécanique en vertèbres qui monte en arc, puis une tête de serpent robotique avec écusson."""
    g = b.piv('neck', base, parent)
    g.rotation_euler = (0, 0, math.radians(ang))
    pts = [(0.3 * i, 0.5 * i - 0.045 * i * i) for i in range(n + 1)]
    for i in range(n):
        (x0, z0), (x1, z1) = pts[i], pts[i + 1]
        dx, dz = x1 - x0, z1 - z0
        w = 0.36 - 0.1 * i / n
        b.part('cyl', (w, w, math.hypot(dx, dz) * 0.8), ((x0 + x1) / 2, 0, (z0 + z1) / 2),
               STEEL, g, rot=(0, math.degrees(math.atan2(dx, dz)), 0), seg=14)
        b.part('sph', (w * 1.12, w * 1.12, w * 1.12), (x1, 0, z1), STEEL_D, g)            # vertèbre
    x, z = pts[-1]
    hd = b.piv('head_club', (x + 0.3, 0, z + 0.05), g)
    b.part('rbox', (0.66, 0.5, 0.34), (0, 0, 0.08), HEAD, hd, r2=0.42)                 # crâne
    b.part('rbox', (0.36, 0.4, 0.24), (0.3, 0, 0.04), HEAD, hd, r2=0.42)               # museau
    b.part('rbox', (0.58, 0.42, 0.12), (0.12, 0, -0.14), JAW, hd, rot=(0, 10, 0), r2=0.4)  # mâchoire
    b.part('rbox', (0.5, 0.36, 0.06), (0.14, 0, -0.07), '#7a2430', hd, r2=0.4)          # gueule
    for sg in (-1, 1):
        b.part('sph', (0.13, 0.15, 0.15), (0.16, sg * 0.2, 0.17), RED, hd)                # gros yeux rouges
        b.part('sph', (0.05, 0.05, 0.05), (0.21, sg * 0.21, 0.21), '#ffe0e6', hd)         # reflet
        b.part('rbox', (0.22, 0.09, 0.06), (0.16, sg * 0.2, 0.27), DARK, hd, rot=(sg * 10, 22, 0), r2=0.4)  # sourcil de métal
        for k in range(3):                                                                 # crocs
            b.part('cone', (0.07, 0.07, 0.11), (0.16 + k * 0.13, sg * 0.15, -0.06), '#fffaf0', hd, rot=(180, 0, 0), seg=8)
    # écusson de club inventé sur le front : bouclier de couleur cerclé d'or + bande blanche, penché vers l'avant
    cr = b.piv('fx_crest', (-0.06, 0, 0.27), hd)
    cr.rotation_euler = (0, math.radians(-30), 0)
    b.part('cyl', (0.34, 0.34, 0.05), (0, 0, 0), GOLD, cr, seg=6)
    b.part('cyl', (0.28, 0.28, 0.07), (0, 0, 0), col, cr, seg=6)
    b.part('rbox', (0.07, 0.24, 0.08), (0, 0, 0), '#fffaf0', cr, rot=(0, 0, 45), r2=0.3)
    return g


def build_egboehly(b, V):
    root = b.piv('root')
    body = b.piv('hydra', (0, 0, 0), root)
    b.part('rbox', (2.2, 1.9, 0.8), (0, 0, 0.7), CHASSIS, body, r2=0.3)                # corps-châssis
    b.part('rbox', (2.0, 1.7, 0.2), (0, 0, 1.08), CHASSIS_L, body, r2=0.4)             # capot
    b.part('rbox', (2.24, 1.94, 0.08), (0, 0, 0.98), GOLD, body, r2=0.4)               # liseré or
    for x in (-0.75, 0.0, 0.75):
        b.part('sph', (0.1, 0.06, 0.1), (x, -0.96, 0.7), STEEL, body)                     # rivets
        b.part('sph', (0.1, 0.06, 0.1), (x, 0.96, 0.7), STEEL, body)
    for x in (-0.7, 0.7):                                                              # pattes à chenilles
        for y in (-0.88, 0.88):
            b.part('rbox', (0.74, 0.38, 0.46), (x, y, 0.23), DARK, body, r2=0.45)
            for dx in (-0.2, 0.2):
                b.part('cyl', (0.22, 0.22, 0.4), (x + dx, y, 0.23), STEEL_D, body, rot=(90, 0, 0), seg=14)
    for i, ang in enumerate((-70, -35, 0, 35, 70)):
        r = math.radians(ang)
        neck_head(b, body, (0.6 * math.cos(r), 0.6 * math.sin(r), 0.9), ang, CRESTS[i], n=6 if i % 2 else 7)
    lo = pod(b, body, V)
    lo.location = (-0.5, 0, 1.05)
    return root


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
for key in ('A',):  # variante validée (la B reste décrite dans VARIANTS pour mémoire)
    V = VARIANTS[key]
    sc = scene("S3K_egboehly_" + key, 640, 560)
    build_egboehly(B(sc), V)
    for label, yaw, shift in (('trois_quarts', 35, 0.9), ('profil', 0, 1.2)):
        for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        cam = sprite_camera(sc, 640, 1.6, yaw=yaw, ppu=90)
        cam.location += cam.matrix_world.to_3x3() @ Vector((shift, 0, 0))                 # recadre sur les têtes
        p = os.path.join(SHEET_DIR, f"egboehly_{key}_{label}.png"); render_to(sc, p); renders.append(p)
    sc2 = scene("S3K_egboehly_pilote_" + key, 360, 360)
    financier(B(sc2), None, V)
    sprite_camera(sc2, 360, 0.6, yaw=30, ppu=260)
    p = os.path.join(SHEET_DIR, f"egboehly_{key}_pilote.png"); render_to(sc2, p); renders.append(p)
result = {"renders": renders}


if EXPORT:
    s = scene("S3K_exp_egboehly", 64, 64)
    build_egboehly(B(s), VARIANTS['A'])
    export_glb(s, os.path.join(MODEL_DIR, "egboehly.glb"))
    result["glb"] = "egboehly.glb"
