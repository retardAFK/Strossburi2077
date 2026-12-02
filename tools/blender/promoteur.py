# Validé par Maxime le 21/11/2026 (« parfait »), version v2.
# Boss niveau 3 (Port du Rhin 2026) : le Promoteur. Personnage 100 % inventé (caricature du TYPE « promoteur /
# agent immobilier »), d'aucune personne réelle. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\promoteur.py", encoding="utf-8").read())
# Étape VALIDATION : planche tools/blender/out/promoteur_*.png
# Choix de Maxime (21/11/2026) : exosquelette-grue (la flèche de grue lui sert de bras) ; look agent immobilier
# (sourire XXL, clés, pancarte VENDU) ; préfabriqués = les 3 satires (logement-boîte « LUXE/ÉCO », bureaux vides,
# bobo-loft) ; ton grotesque ET inquiétant. Retours : préfabriqués à l'échelle ; tête de « start-up boy business man foireux ».
# Style toon (02/12/2026) : grosse tête (~1/3,6), bedaine, jambes d'exo courtes et trapues, grosses bottes, flèche en
# treillis épais ; même identité. Pivots inchangés : root, hipN/F, kneeN/F, torso, head, shF, jib, hook, prefab_*.
import importlib, sys, os, math
import bpy, bmesh
from mathutils import Vector
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
YEL, YEL_D, DARK, STEEL, RED, GOLD, SKIN, SKIN_D = '#ffc21a', '#e09a10', '#1c1f30', '#9aa2b8', '#e8303a', '#ffc040', '#f0b48a', '#da946c'
SUIT, VEST, SHIRT, WHITE, HAIR, HAIR_L, FRAME = '#5c72aa', '#1e2c58', '#f2f0ea', '#fbfaf2', '#5a3a22', '#8e6232', '#3a2414'


def bar(b, p0, p1, w, col, parent):
    """Barre ronde (cylindre à 6 pans, léger) entre deux points 3D."""
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    o = b.part('cyl', (w, w, d.length + w * 0.5), (p0 + p1) / 2, col, parent, seg=6)
    o.rotation_euler = Vector((0, 0, 1)).rotation_difference(d).to_euler()
    return o


def lattice(b, parent, p0, p1, w=0.42, h=0.3):
    """Flèche de grue en treillis entre deux points du plan XZ : 2 membrures basses, 1 haute, diagonales en zigzag."""
    g = b.piv('treillis', (0, 0, 0), parent)
    a, c = Vector((p0[0], 0, p0[1])), Vector((p1[0], 0, p1[1]))
    d = c - a
    n = max(2, round(d.length / 0.42))
    up = Vector((-d.z, 0, d.x)).normalized() * h
    for y in (-w / 2, w / 2):
        bar(b, a + Vector((0, y, 0)), c + Vector((0, y, 0)), 0.09, YEL, g)
        for i in range(n):
            t0, t1, t2 = i / n, (i + 0.5) / n, (i + 1) / n
            bar(b, a + d * t0 + Vector((0, y, 0)), a + d * t1 + up, 0.05, YEL_D, g)
            bar(b, a + d * t1 + up, a + d * t2 + Vector((0, y, 0)), 0.05, YEL_D, g)
    bar(b, a + up, c + up, 0.08, YEL, g)
    return g


PREFAB_SCALE = 2.4  # à l'échelle : un préfabriqué ≈ un studio (≈ 1,2 de côté, l'Ultra ≈ 2,25)


def prefab(b, parent, kind, loc, k=PREFAB_SCALE):
    """Les trois satires de préfabriqués : boîte LUXE/ÉCO, bureau vide, bobo-loft."""
    p = b.piv('prefab_' + kind, loc, parent)
    p.scale = (k, k, k)
    if kind == 'boite':
        b.part('rbox', (0.5, 0.5, 0.5), (0, 0, 0), '#f6f0e2', p)
        b.part('rbox', (0.03, 0.17, 0.17), (0.25, 0, 0.06), '#2e3a66', p, r2=0.3)              # unique fenêtre minuscule
        b.part('rbox', (0.035, 0.12, 0.12), (0.255, 0, 0.06), '#4af0ff', p, r2=0.3)
        b.part('rbox', (0.03, 0.42, 0.09), (0.25, 0, -0.16), GOLD, p, r2=0.3)                 # bandeau « LUXE »
        b.part('cyl', (0.11, 0.11, 0.03), (0.255, 0.17, 0.17), '#2ab04a', p, rot=(0, 90, 0))   # pastille « ÉCO »
        b.part('rbox', (0.035, 0.03, 0.06), (0.27, 0.17, 0.17), WHITE, p, rot=(30, 0, 0))      # feuille
    elif kind == 'bureau':
        b.part('rbox', (0.45, 0.45, 0.8), (0, 0, 0), '#3e5286', p, r2=0.12)
        for z in (-0.25, 0.0, 0.22):                                                              # vitres sombres, vides
            for sg in (-1, 1):
                b.part('box', (0.02, 0.36, 0.13), (sg * 0.226, 0, z), '#1c2848', p)
                b.part('box', (0.36, 0.02, 0.13), (0, sg * 0.226, z), '#1c2848', p)
            for dy in (-0.1, 0.08):
                b.part('box', (0.02, 0.03, 0.1), (0.236, dy, z), '#8fb4e8', p, rot=(35, 0, 0))  # reflets
        b.part('rbox', (0.03, 0.34, 0.08), (0.235, 0, 0.34), RED, p, r2=0.3)                  # « À LOUER »
    else:  # bobo-loft
        b.part('rbox', (0.55, 0.5, 0.4), (0, 0, 0), '#b4583a', p)                               # brique
        for x, y, z in ((0.276, -0.17, -0.12), (0.276, 0.15, 0.15), (0.276, 0.19, -0.15), (-0.1, 0.251, -0.1)):
            b.part('box', (0.02 if abs(x) > 0.2 else 0.1, 0.1 if abs(x) > 0.2 else 0.02, 0.045), (x, y, z), '#d4784e', p)
        b.part('rbox', (0.565, 0.42, 0.22), (0, 0, 0.03), '#232c4c', p, r2=0.2)               # verrière d'atelier
        for y in (-0.1, 0.0, 0.1):
            b.part('box', (0.575, 0.018, 0.22), (0, y, 0.03), '#6a7090', p)                     # petits bois
        b.part('box', (0.575, 0.42, 0.018), (0, 0, 0.03), '#6a7090', p)
        b.part('cyl', (0.08, 0.08, 0.07), (0.2, -0.18, 0.235), '#d06a40', p)                    # plante en plastique
        b.part('rbox', (0.03, 0.03, 0.07), (0.2, -0.18, 0.29), '#2ab04a', p)
        b.part('sph', (0.1, 0.1, 0.09), (0.2, -0.18, 0.335), '#3ad05a', p)
        for y in (0.04, 0.22):                                                                    # vélo « fixie » contre le mur
            b.part('cyl', (0.13, 0.13, 0.025), (0.3, y, -0.115), DARK, p, rot=(0, 90, 0))
            b.part('cyl', (0.06, 0.06, 0.03), (0.3, y, -0.115), '#c4cad8', p, rot=(0, 90, 0))
        bar(b, (0.31, 0.04, -0.115), (0.31, 0.13, -0.04), 0.02, '#5ad8c0', p)
        bar(b, (0.31, 0.13, -0.04), (0.31, 0.22, -0.115), 0.02, '#5ad8c0', p)
    return p


def grin(b, parent, loc, r, col, bend=0.0, rot=(0, 0, 0), depth=0.05):
    """Demi-disque (bord plat en haut) dans le plan YZ, courbé (x -= bend * y²) : grand sourire."""
    bm, n = bmesh.new(), 14
    ring = [(r * math.cos(math.pi * (1 + i / n)), 0.75 * r * math.sin(math.pi * (1 + i / n))) for i in range(n + 1)]
    fr, bk = [[bm.verts.new((s * depth / 2 - bend * y * y, y, z)) for y, z in ring] for s in (1, -1)]
    for f in [fr, bk[::-1], [fr[0], fr[n], bk[n], bk[0]]] + [[fr[i + 1], fr[i], bk[i], bk[i + 1]] for i in range(n)]:
        bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('s3k_grin')
    bm.to_mesh(me); bm.free()
    me.materials.append(M(col))
    o = bpy.data.objects.new('p_grin', me)
    b.sc.collection.objects.link(o)
    o.parent, o.location, o.rotation_euler = parent, loc, [math.radians(a) for a in rot]
    return o


def head(b, hd):
    """Start-up boy business man foireux : bajoues, lunettes rondes, paupières mi-closes, sourire XXL, houppe gominée."""
    hc, hr = (0.02, 0, 0.32), (0.33, 0.32, 0.33)
    b.part('sph', (hr[0] * 2, hr[1] * 2, hr[2] * 2), hc, SKIN, hd, seg=16)
    b.part('sph', (0.64, 0.68, 0.38), (0.06, 0, 0.17), SKIN, hd, seg=16)                     # bajoues
    b.part('sph', (0.18, 0.16, 0.16), (0.38, 0, 0.29), SKIN_D, hd, seg=12)                   # gros nez rond
    for sg in (-1, 1):
        b.part('sph', (0.1, 0.08, 0.15), (0.0, sg * 0.33, 0.3), SKIN_D, hd)                    # oreilles
        loc = on_ellipsoid(hc, hr, sg * 25, 12, inset=0.015)
        fr = b.piv('fx_glasses', loc, hd)
        fr.rotation_euler = (0, math.radians(-12), math.radians(sg * 25))
        b.part('cyl', (0.23, 0.23, 0.03), (-0.004, 0, 0), FRAME, fr, rot=(0, 90, 0), seg=16)  # lunettes rondes
        b.part('cyl', (0.19, 0.19, 0.03), (0.004, 0, 0), '#bfe8ff', fr, rot=(0, 90, 0), seg=16)
        e = toon_eye(b, hd, loc, w=0.12, h=0.14, yaw=sg * 25, pitch=12, look=(-sg * 0.3, -0.1))
        b.part('sph', (0.075, 0.14, 0.09), (0.02, 0, 0.06), SKIN, e)                           # paupière mi-close
        toon_brow(b, hd, on_ellipsoid(hc, hr, sg * 23, 33, inset=-0.01), w=0.16, yaw=sg * 23, tilt=sg * 16,
                  col=HAIR, t=0.045)                                                              # sourcils de requin
        b.part('box', (0.02, 0.025, 0.02), (0.14, sg * 0.33, 0.36), FRAME, hd)                  # branches
    b.part('rbox', (0.05, 0.07, 0.03), (0.34, 0, 0.38), FRAME, hd, r2=0.45)                   # pont des lunettes
    grin(b, hd, (0.37, 0, 0.17), 0.19, '#8a2e2a', bend=1.5, rot=(0, 30, 0))                  # sourire XXL
    g = grin(b, hd, (0.382, 0, 0.165), 0.17, WHITE, bend=1.5, rot=(0, 30, 0))
    for y in (-0.12, -0.06, 0.0, 0.06, 0.12):                                                     # dents
        b.part('box', (0.012, 0.01, 0.06), (0.026 - 1.5 * y * y, y, -0.03), '#c8c4d0', g)
    for y in (-0.09, 0.0, 0.09):
        b.part('box', (0.012, 0.1, 0.012), (0.026 - 1.5 * y * y, y, -0.06), '#c8c4d0', g)
    # côtés rasés + houppe gominée
    b.part('sph', (0.68, 0.65, 0.56), (-0.03, 0, 0.4), HAIR, hd, seg=16)
    b.part('rbox', (0.34, 0.42, 0.16), (0.06, 0, 0.66), HAIR_L, hd, rot=(0, -18, 0), r2=0.45)
    b.part('sph', (0.3, 0.44, 0.3), (0.23, 0, 0.7), HAIR_L, hd, rot=(0, -38, 0))           # vague de la houppe
    b.part('sph', (0.07, 0.07, 0.08), (0.03, -0.355, 0.3), '#ffffff', hd)                    # écouteur sans fil


def build_promoteur(b):
    root = b.piv('root')
    # jambes d'exosquelette trapues à vérins + grosses bottes de chantier
    for side, y in (('N', -0.32), ('F', 0.32)):
        hp = b.piv('hip' + side, (0, y, 0.95), root)
        b.part('rbox', (0.3, 0.3, 0.5), (0, 0, -0.23), YEL, hp)
        b.part('cyl', (0.2, 0.2, 0.34), (0, 0, 0), DARK, hp, rot=(90, 0, 0))                    # rotule de hanche
        b.part('cyl', (0.08, 0.08, 0.44), (0.18, 0, -0.24), STEEL, hp)                           # vérin
        kn = b.piv('knee' + side, (0, 0, -0.45), hp)
        b.part('cyl', (0.22, 0.22, 0.34), (0, 0, 0), DARK, kn, rot=(90, 0, 0))                  # rotule de genou
        b.part('rbox', (0.28, 0.28, 0.34), (0, 0, -0.16), YEL_D, kn)
        b.part('cyl', (0.07, 0.07, 0.28), (0.17, 0, -0.16), STEEL, kn)
        b.part('rbox', (0.62, 0.4, 0.24), (0.1, 0, -0.38), DARK, kn, r2=0.42)                    # botte
        b.part('rbox', (0.22, 0.36, 0.14), (0.33, 0, -0.42), STEEL, kn, r2=0.42)               # coque acier
        b.part('rbox', (0.64, 0.42, 0.06), (0.1, 0, -0.48), '#4a4658', kn, r2=0.4)              # semelle
    # bassin-châssis + contrepoids de grue dans le dos (bloc de béton « RENTABILITÉ »), gyrophare sur mât
    b.part('rbox', (0.66, 0.96, 0.32), (0, 0, 0.98), YEL_D, root)
    b.part('rbox', (0.52, 0.84, 0.66), (-0.62, 0, 1.3), '#a8a6a0', root)
    b.part('rbox', (0.03, 0.66, 0.14), (-0.885, 0, 1.32), RED, root, r2=0.3)
    b.part('cyl', (0.06, 0.06, 0.5), (-0.62, 0.3, 1.85), STEEL, root)
    b.part('cyl', (0.16, 0.16, 0.06), (-0.62, 0.3, 2.1), DARK, root)
    b.part('sph', (0.15, 0.15, 0.17), (-0.62, 0.3, 2.2), '#ff8a1a', root)                      # gyrophare de chantier
    torso = b.piv('torso', (0, 0, 1.1), root)
    # l'agent immobilier : bedaine, costume bleu brillant, doudoune ouverte, chemise, cravate rouge, badge doré
    b.part('rbox', (0.56, 0.72, 0.72), (-0.02, 0, 0.36), SUIT, torso)
    b.part('sph', (0.64, 0.4, 0.7), (0.0, 0, 0.36), SHIRT, torso)                              # bedaine en chemise
    b.part('rbox', (0.05, 0.1, 0.24), (0.3, 0, 0.56), RED, torso, rot=(0, 14, 0), r2=0.35)    # cravate
    b.part('rbox', (0.05, 0.11, 0.24), (0.33, 0, 0.36), RED, torso, r2=0.35)
    b.part('rbox', (0.06, 0.13, 0.07), (0.27, 0, 0.68), RED, torso, r2=0.4)                    # noeud
    for z, dep in ((0.14, 0.58), (0.36, 0.64), (0.58, 0.58)):
        b.part('rbox', (0.42, 0.8, 0.25), (-0.08, 0, z), VEST, torso, r2=0.3)
        for sg in (-1, 1):
            b.part('rbox', (dep, 0.27, 0.25), (0.0, sg * 0.25, z), VEST, torso, r2=0.3)
    b.part('cyl', (0.15, 0.15, 0.04), (0.3, -0.25, 0.56), GOLD, torso, rot=(0, 90, 0))        # badge « VENDEUR DU MOIS »
    b.part('rbox', (0.03, 0.05, 0.1), (0.31, -0.27, 0.46), RED, torso, r2=0.3)
    b.part('rbox', (0.03, 0.05, 0.1), (0.31, -0.23, 0.46), RED, torso, r2=0.3)
    b.part('rbox', (0.03, 0.12, 0.07), (0.3, 0.25, 0.58), WHITE, torso, r2=0.35)             # logo « disruptif »
    b.part('rbox', (0.3, 1.0, 0.2), (-0.2, 0, 0.76), YEL, torso)                               # harnais d'exo
    for sg in (-1, 1):
        b.part('rbox', (0.52, 0.28, 0.2), (-0.04, sg * 0.4, 0.76), YEL, torso)
    b.part('rbox', (0.36, 0.4, 0.08), (0.02, 0, 0.74), SHIRT, torso, r2=0.45)                 # col de chemise
    hd = b.piv('head', (0.03, 0, 0.84), torso)
    hs = b.piv('fx_head', (0, 0, 0), hd); hs.scale = (1.06, 1.06, 1.06)                     # grosse tête de caricature
    head(b, hs)
    # bras gauche humain : pancarte VENDU + trousseau de clés
    shF = b.piv('shF', (0, 0.44, 0.58), torso)
    bar(b, (0, 0, 0), (0.12, 0, -0.3), 0.22, SUIT, shF)
    bar(b, (0.12, 0, -0.3), (0.34, 0, -0.18), 0.2, SUIT, shF)
    b.part('sph', (0.24, 0.22, 0.24), (0.4, 0, -0.16), SKIN, shF)                               # main en moufle
    b.part('rbox', (0.04, 0.04, 0.72), (0.42, 0, -0.06), '#c98b52', shF, r2=0.3)
    b.part('rbox', (0.05, 0.5, 0.32), (0.43, 0.06, 0.32), WHITE, shF, r2=0.18)                    # pancarte
    b.part('rbox', (0.06, 0.42, 0.11), (0.43, 0.06, 0.32), RED, shF, r2=0.25)                     # « VENDU »
    b.part('cyl', (0.1, 0.1, 0.02), (0.4, -0.1, -0.3), GOLD, shF, rot=(90, 0, 0))              # anneau
    for k in range(4):
        b.part('rbox', (0.03, 0.05, 0.11), (0.36 + k * 0.03, -0.12, -0.38 - (k % 2) * 0.03), GOLD, shF,
               rot=(0, (k - 1.5) * 18, 0), r2=0.3)                                                # clés
    # bras droit = FLÈCHE DE GRUE en treillis, avec câble, crochet et préfabriqué suspendu
    jib = b.piv('jib', (0, -0.44, 0.62), torso)
    lattice(b, jib, (0, 0), (2.2, 1.52), w=0.42, h=0.28)
    lattice(b, jib, (2.2, 1.52), (3.4, 1.7), w=0.34, h=0.22)
    b.part('cyl', (0.035, 0.035, 1.05), (3.3, 0, 1.15), DARK, jib)                              # câble
    b.part('cyl', (0.16, 0.16, 0.1), (3.3, 0, 1.69), DARK, jib, rot=(90, 0, 0))                # poulie
    hook = b.piv('hook', (3.3, 0, 0.58), jib)
    b.part('rbox', (0.18, 0.18, 0.16), (0, 0, 0.06), RED, hook, r2=0.4)
    prefab(b, hook, 'boite', (0, 0, -0.7))
    b.part('rbox', (0.34, 0.34, 0.34), (-0.04, 0, 0.1), YEL, jib, r2=0.4)                    # moteur d'épaule
    b.part('cyl', (0.2, 0.2, 0.38), (-0.04, 0, 0.1), DARK, jib, rot=(90, 0, 0))
    # pile de préfabriqués « en stock » sur le dos, les trois satires
    prefab(b, root, 'bureau', (-1.05, -0.3, 1.75), k=1.2)
    prefab(b, root, 'loft', (-1.05, 0.35, 1.6), k=1.2)
    return root


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_promoteur", 900, 600)
build_promoteur(B(sc))
for label, yaw, cz, ppu in (('trois_quarts', 35, 1.7, 110), ('profil', 0, 1.7, 110), ('face', 90, 1.7, 110),
                            ('tete', 100, 2.3, 420)):                                  # tete : gros plan du visage
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, 900, cz, yaw=yaw, ppu=ppu)
    p = os.path.join(SHEET_DIR, f"promoteur_{label}.png"); render_to(sc, p); renders.append(p)
sc2 = scene("S3K_promoteur_prefabs", 600, 300)
bb = B(sc2)
for i, k in enumerate(('boite', 'bureau', 'loft')):
    prefab(bb, None, k, (0, -2.0 + i * 2.0, 0.4))
sprite_camera(sc2, 600, 0.4, yaw=80, ppu=95)
p = os.path.join(SHEET_DIR, "promoteur_prefabs.png"); render_to(sc2, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    out = []
    for name, fn in (("promoteur", build_promoteur),
                     ("prefab_boite", lambda b: prefab(b, None, 'boite', (0, 0, 0))),
                     ("prefab_bureau", lambda b: prefab(b, None, 'bureau', (0, 0, 0))),
                     ("prefab_loft", lambda b: prefab(b, None, 'loft', (0, 0, 0)))):
        s = scene("S3K_exp_" + name, 64, 64)
        fn(B(s))
        export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
        out.append(name)
    result["glb"] = out
