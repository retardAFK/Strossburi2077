# Écharpe à collectionner (3 par niveau, décision du 23/11/2026) : l'écharpe en satin bleu et blanc d'un supporter,
# drapée en « ∩ » comme posée sur une rambarde, avec ses franges blanches. Même bleu et blanc que l'écharpe de l'Ultra.
# Style toon (02/12/2026). En jeu, elle flotte et tourne sur elle-même (entities/props/EcharpeMarqueur.js).
# Pivot : root (bas de l'objet). Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\echarpe.py", encoding="utf-8").read())
# Planche : tools/blender/out/echarpe.png (seule + à côté de l'Ultra) ; modèle : assets/models/echarpe.glb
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
BLUE, WHITE = '#1f5fd0', '#f6f8ff'
R, W, T = 0.19, 0.2, 0.06     # rayon de l'arc, largeur, épaisseur de l'écharpe
TOP = 0.6                      # hauteur du centre de l'arc
PAN, NP = 0.44, 5              # longueur et nombre de bandes de chaque pan


def build(b):
    root = b.piv('root')
    n = 7
    for i in range(n):  # arc du haut : bandes alternées bleu / blanc
        a = math.pi * (i + 0.5) / n
        b.part('rbox', (math.pi * R / n * 1.12, W, T), (-R * math.cos(a), 0, TOP + R * math.sin(a)),
               BLUE if i % 2 == 0 else WHITE, root, rot=(0, math.degrees(a) - 90, 0), r2=0.3)
    for sg, sway in ((-1, 4), (1, -7)):  # deux pans qui tombent, un peu de travers
        pan = b.piv('pan' + ('N' if sg < 0 else 'F'), (sg * R, 0, TOP), root)
        pan.rotation_euler = (0, math.radians(sway), 0)
        h = PAN / NP
        for i in range(NP):
            b.part('rbox', (T, W, h * 1.06), (0, 0, -h * (i + 0.5)), WHITE if i % 2 == 0 else BLUE, pan, r2=0.3)
        for k in range(5):  # franges
            b.part('cyl', (0.014, 0.014, 0.09), (0, -W / 2 + 0.02 + k * (W - 0.04) / 4, -PAN - 0.045), WHITE, pan, seg=6)
    return root


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_echarpe", 640, 400)
win = bpy.context.window; prev = win.scene; win.scene = sc
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
e1 = build(B(sc)); e1.location = (0.4, -1.3, 0.9)                 # flotte à la hauteur du jeu, à côté de l'Ultra
e2 = build(B(sc)); e2.location = (0.0, 2.7, 0.1); e2.scale = (2.0, 2.0, 2.0)  # en grand, pour le détail
sprite_camera(sc, 640, 1.15, yaw=30, ppu=150)
p = os.path.join(SHEET_DIR, "echarpe.png"); render_to(sc, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    s = scene("S3K_exp_echarpe", 64, 64)
    build(B(s))
    export_glb(s, os.path.join(MODEL_DIR, "echarpe.glb"))
    result["glb"] = ["echarpe"]
print(result)
