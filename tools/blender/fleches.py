# Flèches de l'Arc-Drapeau (un look par type) + la banane qui les range. Exécuter dans Blender :
# Validé par Maxime le 21/11/2026 (« top ») : torche de stade, fumigène bleu, banane portée devant à la taille, tag bleu et blanc.
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\fleches.py", encoding="utf-8").read())
# Étape VALIDATION : planche tools/blender/out/fleches.png et banane.png.
# EXPORT = True après validation : assets/models/fleche_<type>.glb et banane.glb
# Notes de Maxime : enflammée « en mode torche de stade », fumigène « couleur bleu ».
# Pivots : root (encoche, arrière de la flèche), tip (pointe). La flèche pointe vers +X.
# Style toon (02/12/2026) : fût rond plus épais, empennage et têtes arrondis, couleurs franches (lisibles en vol).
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
BLUE, WHITE, STEEL, SHAFT, DARK = '#1f5fd0', '#f6f4ee', '#d4dae8', '#e2d2b0', '#2a2238'
L = 0.72  # longueur du fût
AX = (0, 90, 0)  # cylindres et cônes couchés le long de X


def shaft(b, root, fletch=(BLUE, WHITE), big=False):
    b.part('cyl', (0.03, 0.03, L), (L / 2, 0, 0), SHAFT, root, rot=AX, seg=10)
    h = 0.075 if big else 0.05
    b.part('rbox', (0.15, 0.012, h), (0.09, 0, h / 2 + 0.01), fletch[0], root, r2=0.45)      # empennage
    b.part('rbox', (0.15, 0.012, h), (0.09, 0, -h / 2 - 0.01), fletch[1], root, r2=0.45)
    b.part('rbox', (0.15, h * 0.8, 0.012), (0.09, h * 0.4 + 0.01, 0), fletch[0], root, r2=0.45)
    b.part('rbox', (0.04, 0.042, 0.042), (0.0, 0, 0), DARK, root, r2=0.4)                     # encoche
    b.piv('tip', (L + 0.1, 0, 0), root)


def point(b, root, col=STEEL):
    b.part('cyl', (0.045, 0.045, 0.03), (L, 0, 0), '#8a92a8', root, rot=AX, seg=10)
    b.part('cone', (0.075, 0.075, 0.12), (L + 0.07, 0, 0), col, root, rot=AX, seg=10)


def banniere(b, o):
    r = b.piv('fleche_banniere', o)
    shaft(b, r, big=True)
    # mini drapeau bleu-blanc-bleu à l'arrière, qui ondule un peu
    for z, c in ((0.07, BLUE), (0.0, WHITE), (-0.07, BLUE)):
        b.part('rbox', (0.2, 0.014, 0.07), (0.25, 0.022, z), c, r, rot=(0, 0, 6), r2=0.3)
    point(b, r)
    return r


def fumigene(b, o):
    r = b.piv('fleche_fumigene', o)
    shaft(b, r)
    b.part('cyl', (0.07, 0.07, 0.17), (L, 0, 0), '#6e7486', r, rot=AX, seg=12)
    b.part('cyl', (0.076, 0.076, 0.045), (L, 0, 0), BLUE, r, rot=AX, seg=12)
    b.part('cyl', (0.05, 0.05, 0.02), (L + 0.09, 0, 0), '#3a3e50', r, rot=AX, seg=10)
    for i, (dx, dz, s) in enumerate(((0.12, 0.025, 0.055), (0.18, 0.06, 0.07), (0.25, 0.09, 0.085))):
        b.part('sph', (s, s, s), (L + dx, 0, dz), '#5a9cff' if i % 2 else '#9cc8ff', r)          # bouffées bleues
    b.piv('smoke', (L + 0.1, 0, 0), r)
    return r


def torche(b, o):
    """Flèche enflammée façon torche de stade : bâton rouge + flamme rouge vif à cœur blanc."""
    r = b.piv('fleche_enflammee', o)
    shaft(b, r)
    b.part('cyl', (0.06, 0.06, 0.2), (L - 0.02, 0, 0), '#e0283a', r, rot=AX, seg=12)
    b.part('cyl', (0.064, 0.064, 0.03), (L - 0.1, 0, 0), WHITE, r, rot=AX, seg=12)
    # flamme de torche : boule rouge vif, cœur orange puis blanc, côté caméra (y négatif) pour rester lisible
    for dx, dz, sz, c, dy in ((0.1, 0.03, 0.15, '#ff2a2a', 0.0), (0.2, 0.06, 0.1, '#ff2a2a', 0.0),
                              (0.08, 0.02, 0.1, '#ff8a1a', -0.05), (0.15, 0.05, 0.06, '#ff8a1a', -0.05),
                              (0.06, 0.015, 0.05, '#fff4d8', -0.09)):
        b.part('sph', (sz, sz, sz), (L + dx, dy, dz), c, r)
    b.part('cone', (0.08, 0.08, 0.16), (L + 0.28, 0, 0.08), '#ff2a2a', r, rot=(0, 70, 0), seg=10)  # langue de flamme
    for dx, dz in ((0.3, 0.07), (0.36, -0.03), (0.26, 0.1)):
        b.part('sph', (0.022, 0.022, 0.022), (L + dx, 0, dz), '#ffd23f', r)                   # étincelles
    b.piv('flame', (L + 0.12, 0, 0), r)
    return r


def tag(b, o):
    r = b.piv('fleche_tag', o)
    shaft(b, r, fletch=(BLUE, WHITE))
    b.part('cyl', (0.075, 0.075, 0.16), (L + 0.02, 0, 0), BLUE, r, rot=AX, seg=12)           # mini bombe bleue
    b.part('cyl', (0.078, 0.078, 0.03), (L - 0.03, 0, 0), WHITE, r, rot=AX, seg=12)
    b.part('sph', (0.06, 0.07, 0.07), (L + 0.11, 0, 0), WHITE, r)                             # capuchon blanc
    b.part('rbox', (0.03, 0.022, 0.022), (L + 0.145, 0, 0.018), DARK, r, r2=0.4)             # buse
    return r


def court_circuit(b, o):
    r = b.piv('fleche_court_circuit', o)
    shaft(b, r, fletch=('#ffd23f', DARK))
    b.part('rbox', (0.1, 0.085, 0.085), (L + 0.02, 0, 0), '#ffd23f', r, r2=0.4)              # prise jaune
    for z in (0.022, -0.022):
        b.part('cyl', (0.018, 0.018, 0.07), (L + 0.1, 0, z), STEEL, r, rot=AX, seg=8)        # broches
    pts = [(0.15, 0.05), (0.19, 0.0), (0.17, 0.0), (0.22, -0.06)]                                # éclair cyan
    for i in range(3):
        (x0, z0), (x1, z1) = pts[i], pts[i + 1]
        dx, dz = x1 - x0, z1 - z0
        b.part('rbox', (0.022, 0.022, math.hypot(dx, dz) + 0.016), (L + (x0 + x1) / 2, 0, (z0 + z1) / 2), '#38f2ff', r,
               rot=(0, math.degrees(math.atan2(dx, dz)), 0), r2=0.4)
    return r


TYPES = [('banniere', banniere), ('fumigene', fumigene), ('enflammee', torche), ('tag', tag), ('court_circuit', court_circuit)]


def banane(b, o, with_arrows=True):
    """Banane de supporter noire, fermeture bleue, flèches qui dépassent. Se porte à la taille (pivot 'pelvis')."""
    r = b.piv('banane', o)
    b.part('rbox', (0.16, 0.42, 0.17), (0, 0, 0), '#2c2e42', r, r2=0.45)
    b.part('rbox', (0.03, 0.36, 0.03), (0.075, 0, 0.04), BLUE, r, r2=0.4)                     # fermeture bleue
    b.part('rbox', (0.035, 0.03, 0.05), (0.09, 0.12, 0.03), STEEL, r, r2=0.4)                  # tirette
    b.part('rbox', (0.03, 0.3, 0.06), (0.078, 0, -0.03), '#3a3e58', r, r2=0.4)                 # poche avant
    b.part('rbox', (0.05, 0.9, 0.04), (-0.03, 0, 0.0), '#3a3e58', r, r2=0.4)                   # sangle
    if with_arrows:
        cols = [BLUE, '#5a9cff', '#e0283a', WHITE, '#ffd23f']
        for i, c in enumerate(cols):
            y = -0.14 + i * 0.07
            b.part('cyl', (0.022, 0.022, 0.14), (-0.02, y, 0.13), SHAFT, r, rot=(0, -15, 0), seg=8)
            b.part('rbox', (0.012, 0.045, 0.055), (-0.04, y, 0.205), c, r, rot=(0, -15, 0), r2=0.4)
    return r


def shoot(sc, path):
    """Rendu de planche : caméra à jour d'abord (sinon la lumière toon part d'une caméra périmée)."""
    sc.view_layers[0].update()
    render_to(sc, path)


def new_scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = new_scene("S3K_fleches", 1100, 1000)
b = B(sc)
for i, (n, fn) in enumerate(TYPES):
    fn(b, (-0.52, 0, 0.4 - i * 0.2))
sprite_camera(sc, 1100, 0.0, yaw=0, ppu=1000)
p = os.path.join(SHEET_DIR, "fleches.png"); shoot(sc, p); renders.append(p)

sc2 = new_scene("S3K_banane", 600, 600)
banane(B(sc2), (0, 0, 0))
sprite_camera(sc2, 600, 0.05, yaw=55, ppu=900)
p = os.path.join(SHEET_DIR, "banane.png"); shoot(sc2, p); renders.append(p)

sc3 = new_scene("S3K_banane_ultra", 520, 520)
win = bpy.context.window; prev = win.scene; win.scene = sc3
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
bn = banane(B(sc3), (0.3, 0.0, 0.8))  # devant, à la taille (bassin de l'Ultra toon : 0,78)
sprite_camera(sc3, 520, 1.1, yaw=40, ppu=200)
p = os.path.join(SHEET_DIR, "banane_ultra.png"); shoot(sc3, p); renders.append(p)
result = {"renders": renders}


def export(name, fn):
    s = new_scene("S3K_exp_" + name, 64, 64)
    fn(B(s), (0, 0, 0))
    export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
    return name


if EXPORT:
    result["glb"] = [export('fleche_' + n, fn) for n, fn in TYPES] + [export('banane', banane)]
