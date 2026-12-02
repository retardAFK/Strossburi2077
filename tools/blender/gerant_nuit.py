# Validé par Maxime le 21/11/2026 (« parfait »).
# Boss Marché 2000 (Porte de l'Hôpital 2026, la nuit) : le Gérant de nuit BlingCo. Robot inventé (caricature du
# TYPE « gérant qui facture tout x10 la nuit »). Maxime : « pour le look du boss je te suis ». Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\gerant_nuit.py", encoding="utf-8").read())
# Étape VALIDATION : planche tools/blender/out/gerant_*.png
# Style toon (02/12/2026) : même identité (tête-écran au sourire de pub figé, casquette violette + gyrophare, ventre =
# caisse enregistreuse « x10 », blouse BlingCo violette + badge doré, étiqueteuse orange / scanner rouge, base à
# roulettes, comptoir-caisse) ; écran plus grand et plus rond, volumes trapus, bleu nuit au lieu du noir. Le tiroir-caisse
# (point faible) sort maintenant AU-DESSUS du comptoir (tiroir + 0,45 en x dans GerantNuit.js) : on le voit ouvert.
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
C = dict(vio='#6a32c4', vio_d='#45228e', vio_l='#9a72f0', gold='#ffc63a', navy='#30365e', navy_l='#4a5590',
         steel='#aab4cc', steel_d='#6e7896', red='#ff2448', cyan='#46f2ff', green='#3cc46a', green_d='#228a48',
         cream='#ede6d2', cream_d='#cbbf9f', screen='#16305a', orange='#ff7f1f', white='#fffaf0',
         counter='#4a3462', counter_d='#33244a')


def label(b, parent, loc, rot=(0, 0, 0), k=1.0):
    """Étiquette de prix « x10 » (même dessin que vigiles_nuit.py)."""
    e = b.piv('etiquette', loc, parent)
    e.rotation_euler = [math.radians(a) for a in rot]
    e.scale = (k, k, k)
    b.part('rbox', (0.02, 0.18, 0.1), (0, 0, 0), C['white'], e, r2=0.3)
    b.part('rbox', (0.026, 0.14, 0.042), (0.002, 0, 0.012), C['red'], e, r2=0.3)
    return e


def build_gerant(b):
    root = b.piv('root')
    # base à roulettes (il glisse derrière son comptoir) + colonne
    b.part('cyl', (0.88, 0.88, 0.07), (0, 0, 0.05), C['navy_l'], root, seg=20)
    b.part('cyl', (0.82, 0.82, 0.2), (0, 0, 0.14), C['navy'], root, seg=20)
    for a in range(45, 360, 90):
        r = math.radians(a)
        b.part('sph', (0.15, 0.15, 0.15), (0.36 * math.cos(r), 0.36 * math.sin(r), 0.06), C['steel'], root)
    b.part('cyl', (0.22, 0.22, 0.44), (0, 0, 0.44), C['steel'], root, seg=14)
    b.part('cyl', (0.3, 0.3, 0.07), (0, 0, 0.27), C['steel_d'], root, seg=14)
    body = b.piv('body', (0, 0, 0.62), root)
    # ventre = CAISSE ENREGISTREUSE : afficheur « x10 », touches, tiroir à billets (pivot `tiroir`)
    b.part('rbox', (0.8, 0.92, 0.84), (0, 0, 0.42), C['cream'], body, r2=0.3)
    b.part('rbox', (0.16, 0.6, 0.22), (0.37, 0, 0.64), C['navy'], body, r2=0.35)            # afficheur
    b.part('rbox', (0.04, 0.48, 0.13), (0.45, 0, 0.64), C['red'], body, r2=0.35)            # « x10 » rouge
    lt = '#ffd8de'                                                                           # « x10 » en chiffres
    for a in (40, -40):
        b.part('rbox', (0.02, 0.022, 0.085), (0.47, -0.12, 0.64), lt, body, rot=(a, 0, 0), r2=0.4)
    b.part('rbox', (0.02, 0.026, 0.09), (0.47, -0.01, 0.64), lt, body, r2=0.4)
    b.part('cyl', (0.085, 0.07, 0.02), (0.468, 0.1, 0.64), lt, body, rot=(0, 90, 0), seg=12)
    b.part('cyl', (0.04, 0.03, 0.02), (0.475, 0.1, 0.64), C['red'], body, rot=(0, 90, 0), seg=10)
    for i in range(3):
        for j in range(4):
            b.part('rbox', (0.05, 0.085, 0.05), (0.415, -0.15 + j * 0.1, 0.48 - i * 0.065),
                   C['steel'] if (i + j) % 2 else C['gold'], body, r2=0.4)
    tir = b.piv('tiroir', (0.38, 0, 0.255), body)
    b.part('rbox', (0.26, 0.64, 0.13), (0.06, 0, 0), C['cream_d'], tir, r2=0.3)
    b.part('rbox', (0.04, 0.2, 0.05), (0.2, 0, 0.0), C['navy'], tir, r2=0.45)               # poignée
    for k in range(4):                                                                       # billets
        b.part('rbox', (0.18, 0.12, 0.03), (0.06, -0.21 + k * 0.14, 0.075), C['green'] if k % 2 else C['green_d'], tir, r2=0.3)
    for y in (-0.08, 0.08):                                                                  # pièces
        b.part('cyl', (0.07, 0.07, 0.025), (-0.02, y, 0.08), C['gold'], tir, seg=10)
    # blouse d'épicier BlingCo violette (épaules + col) avec badge doré « GÉRANT »
    b.part('rbox', (0.86, 1.04, 0.32), (0, 0, 0.9), C['vio'], body, r2=0.42)
    for z in (0.94, 0.84):
        b.part('sph', (0.04, 0.06, 0.06), (0.43, 0.1, z), C['gold'], body)                    # boutons
    b.part('rbox', (0.05, 0.18, 0.12), (0.43, -0.3, 0.86), C['gold'], body, r2=0.4)          # badge « GÉRANT »
    b.part('rbox', (0.02, 0.12, 0.035), (0.456, -0.3, 0.86), C['vio_d'], body, r2=0.4)
    # tête = grand ÉCRAN arrondi au sourire de pub figé + casquette de gérant + gyrophare « fermeture »
    head = b.piv('head', (0, 0, 1.0), body)
    b.part('cyl', (0.26, 0.26, 0.1), (0, 0, 0.03), C['steel_d'], head, seg=12)
    b.part('rbox', (0.44, 0.8, 0.52), (0, 0, 0.3), C['navy'], head, r2=0.4)
    b.part('rbox', (0.04, 0.66, 0.4), (0.21, 0, 0.29), C['screen'], head, r2=0.45)
    for y in (-0.15, 0.15):                                                                  # yeux-pixels
        b.part('rbox', (0.03, 0.11, 0.14), (0.232, y, 0.35), C['cyan'], head, r2=0.35)
        b.part('rbox', (0.02, 0.035, 0.04), (0.248, y - 0.025, 0.39), '#e8ffff', head, r2=0.4)
    b.part('rbox', (0.03, 0.34, 0.055), (0.232, 0, 0.2), C['cyan'], head, r2=0.4)            # sourire figé
    for y in (-0.185, 0.185):
        b.part('rbox', (0.03, 0.055, 0.1), (0.232, y, 0.23), C['cyan'], head, r2=0.4)
    for y in (-0.27, 0.27):                                                                  # joues-pixels
        b.part('rbox', (0.025, 0.06, 0.04), (0.23, y, 0.24), '#ff7ab8', head, r2=0.4)
    b.part('cyl', (0.46, 0.64, 0.12), (-0.02, 0, 0.6), C['vio'], head, seg=20)              # casquette de gérant
    b.part('sph', (0.5, 0.68, 0.14), (-0.03, 0, 0.66), C['vio'], head, seg=18)
    b.part('cyl', (0.47, 0.65, 0.04), (-0.02, 0, 0.555), C['vio_d'], head, seg=20)          # bandeau
    b.part('rbox', (0.24, 0.52, 0.05), (0.25, 0, 0.56), C['vio_d'], head, rot=(0, -12, 0), r2=0.4)  # visière
    b.part('cyl', (0.12, 0.12, 0.04), (-0.03, 0, 0.73), C['steel'], head, seg=12)
    b.part('sph', (0.15, 0.15, 0.13), (-0.03, 0, 0.78), C['red'], head)                    # gyrophare
    b.part('sph', (0.05, 0.05, 0.04), (0.0, -0.04, 0.82), '#ffd0d8', head)
    # bras gauche : ÉTIQUETEUSE géante ; bras droit : SCANNER laser rouge
    for side, sg in (('N', -1), ('F', 1)):
        sh = b.piv('sh' + side, (0, sg * 0.58, 0.88), body)
        b.part('sph', (0.22, 0.22, 0.22), (0, 0, 0), C['steel_d'], sh)
        b.part('rbox', (0.16, 0.16, 0.42), (0.06, 0, -0.2), C['steel'], sh, rot=(0, -40, 0), r2=0.45)
        b.part('cyl', (0.07, 0.07, 0.34), (0.09, sg * 0.09, -0.18), C['steel_d'], sh, rot=(0, -40, 0), seg=10)  # vérin
    lab = b.piv('etiqueteuse', (0.4, -0.6, 0.55), body)
    b.part('rbox', (0.42, 0.22, 0.26), (0, 0, 0), C['orange'], lab, r2=0.4)
    b.part('cyl', (0.2, 0.2, 0.1), (-0.06, 0, 0.16), C['white'], lab, rot=(90, 0, 0), seg=14)  # rouleau d'étiquettes
    b.part('cyl', (0.21, 0.21, 0.03), (-0.06, 0, 0.16), C['red'], lab, rot=(90, 0, 0), seg=14)
    b.part('rbox', (0.12, 0.1, 0.26), (-0.1, 0, -0.2), C['navy'], lab, r2=0.4)            # poignée
    label(b, lab, (0.23, 0, -0.01), k=0.85)                                                  # étiquette qui sort
    scan = b.piv('scanner', (0.4, 0.6, 0.6), body)
    b.part('rbox', (0.26, 0.17, 0.19), (0, 0, 0), C['navy'], scan, r2=0.4)
    b.part('rbox', (0.035, 0.13, 0.09), (0.13, 0, 0), C['red'], scan, r2=0.4)
    b.part('rbox', (0.6, 0.015, 0.015), (0.45, 0, 0), C['red'], scan)                        # rayon
    # comptoir-caisse devant lui (l'arène)
    c = b.piv('comptoir', (0.8, 0, 0), root)
    b.part('rbox', (0.42, 1.66, 0.74), (0, 0, 0.37), C['counter'], c, r2=0.2)
    b.part('rbox', (0.44, 1.68, 0.08), (0, 0, 0.04), C['counter_d'], c, r2=0.3)
    b.part('rbox', (0.48, 1.72, 0.07), (0, 0, 0.765), C['gold'], c, r2=0.4)
    b.part('rbox', (0.04, 0.92, 0.16), (0.21, 0, 0.48), C['vio'], c, r2=0.4)               # bandeau « BlingCo Nuit »
    b.part('rbox', (0.02, 0.7, 0.05), (0.232, 0, 0.48), C['vio_l'], c, r2=0.4)
    label(b, c, (0.215, -0.62, 0.3), rot=(0, 0, 0), k=1.1)                                   # étiquettes collées
    label(b, c, (0.215, 0.6, 0.58), rot=(18, 0, 0), k=1.1)
    return root


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


def shoot(sc, label_, yaw, size=560, cz=1.2, ppu=185):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    sprite_camera(sc, size, cz, yaw=yaw, ppu=ppu)
    sc.view_layers[0].update()  # sinon la lumière toon lit une matrice de caméra périmée
    p = os.path.join(SHEET_DIR, f"gerant_{label_}.png"); render_to(sc, p)
    return p


renders = []
sc = scene("S3K_gerant", 560, 560)
g = build_gerant(B(sc))
for label_, yaw in (('trois_quarts', 35), ('face', 90), ('profil', 0)):
    renders.append(shoot(sc, label_, yaw))
tir = next(o for o in sc.collection.all_objects if o.name.startswith('tiroir'))
tir.location.x += 0.45                                                                       # point faible : il « encaisse »
renders.append(shoot(sc, 'ouvert', 55))
tir.location.x -= 0.45
result = {"renders": renders}

if EXPORT:
    s = scene("S3K_exp_gerant", 64, 64)
    build_gerant(B(s))
    export_glb(s, os.path.join(MODEL_DIR, "gerant_nuit.glb"))
    result["glb"] = "gerant_nuit.glb"
