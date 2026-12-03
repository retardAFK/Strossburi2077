# Validé par Maxime le 21/11/2026 (« top »).
# Objet du niveau 3 (Port du Rhin 2026) : le Gaffe-grappin. Choix de Maxime (21/11/2026) : « les deux » = perche de
# marinier en bois + treuil SCN bricolé ; couleurs bois + acier + corde bleu-blanc. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\gaffe_grappin.py", encoding="utf-8").read())
# Pivots : root (prise main), hook (crochet, se détache au tir), rope_start (sortie de corde), crank (manivelle).
# Orientation : perche le long de +X (crochet vers l'avant).
# Style toon (02/12/2026) : perche plus épaisse, bagues et treuil plus gros et arrondis, crochet trapu ; même
# identité (bois, bagues d'acier, prise en satin bleu-blanc, treuil à manivelle rouge, colliers, scotch). Longueur ~2,1
# (l'Ultra toon ≈ 2,25).
import importlib, sys, os, math, re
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
WOOD, WOOD_D, STEEL, STEEL_D, BLUE, WHITE, DARK = '#b8783a', '#8a5426', '#c4cad8', '#6a7288', '#1f5fd0', '#f6f8ff', '#2a2238'


def rod(b, parent, length, d, x, col, seg=14):
    """Cylindre le long de X (centre x)."""
    return b.part('cyl', (d, d, length), (x, 0, 0), col, parent, rot=(0, 90, 0), seg=seg)


def build_gaffe(b, fired=False):
    root = b.piv('root')
    # perche de marinier en bois (bagues d'acier), prise en ruban satin bleu-blanc, embout acier
    rod(b, root, 1.72, 0.095, 0.55, WOOD)
    for x in (0.42, 1.05, 1.33):
        rod(b, root, 0.06, 0.125, x, STEEL_D)
    rod(b, root, 0.38, 0.11, -0.06, 'tex:satin_bw')
    rod(b, root, 0.05, 0.12, -0.26, STEEL_D)
    b.part('sph', (0.13, 0.12, 0.12), (-0.32, 0, 0), STEEL, root)                                # embout
    # treuil SCN bricolé : tambour, corde bleu-blanc enroulée, joues d'acier, manivelle à poignée rouge
    w = b.piv('treuil', (0.25, 0.11, 0.0), root)
    b.part('rbox', (0.1, 0.1, 0.1), (0, -0.06, 0), STEEL_D, w, r2=0.4)                         # support
    for dy in (-0.035, 0.115):
        b.part('cyl', (0.24, 0.24, 0.03), (0, dy, 0.03), STEEL, w, rot=(90, 0, 0), seg=16)     # joues
    b.part('cyl', (0.19, 0.19, 0.13), (0, 0.04, 0.03), BLUE, w, rot=(90, 0, 0), seg=16)        # corde bleue
    b.part('cyl', (0.195, 0.195, 0.04), (0, 0.04, 0.03), WHITE, w, rot=(90, 0, 0), seg=16)     # spire blanche
    b.part('rbox', (0.04, 0.035, 0.15), (0, 0.15, 0.08), DARK, w, r2=0.4)                      # bras de manivelle
    b.piv('crank', (0, 0.15, 0.15), w)
    b.part('cyl', (0.055, 0.055, 0.09), (0, 0.19, 0.15), '#e0303a', w, rot=(90, 0, 0), seg=10)  # poignée rouge
    for x in (0.12, 0.38):
        rod(b, root, 0.04, 0.115, x, DARK)                                                       # colliers de serrage
    b.part('rbox', (0.14, 0.13, 0.04), (0.25, 0.03, -0.06), '#e6d24a', root, r2=0.3)           # scotch
    # crochet de marinier en acier : pointe droite + croc recourbé (gaffe), détachable
    hook_x = 1.42 if not fired else 2.7
    hk = b.piv('hook', (hook_x, 0, 0), root)
    rod(b, hk, 0.12, 0.115, -0.04, STEEL_D)                                                       # douille
    b.part('cone', (0.11, 0.11, 0.26), (0.15, 0, 0), STEEL, hk, rot=(0, 90, 0), seg=10)        # pointe
    b.part('rbox', (0.07, 0.065, 0.2), (0.03, 0, 0.1), STEEL, hk, r2=0.4)                      # croc
    b.part('rbox', (0.15, 0.065, 0.07), (-0.02, 0, 0.19), STEEL, hk, r2=0.4)
    b.part('cone', (0.065, 0.065, 0.1), (-0.11, 0, 0.15), STEEL, hk, rot=(0, -150, 0), seg=8)  # pointe du croc
    b.piv('rope_start', (0.25, 0.15, 0.03), root)
    if fired:                                                                                    # corde tendue jusqu'au crochet
        n = 10
        for i in range(n):
            x0 = 0.25 + (hook_x - 0.25) * i / n
            b.part('cyl', (0.035, 0.035, (hook_x - 0.25) / n), (x0 + (hook_x - 0.25) / n / 2, 0.08, 0.04),
                   BLUE if i % 2 else WHITE, root, rot=(0, 90, 0), seg=8)
    return root


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
for label, fired, yaw in (('repos', False, 30), ('tir', True, 20), ('detail', False, 70)):
    sc = scene("S3K_gaffe_" + label, 640, 360)
    build_gaffe(B(sc), fired)
    ppu = 300 if label == 'detail' else (200 if not fired else 160)
    cam = sprite_camera(sc, 640, 0.0, yaw=yaw, ppu=ppu)
    cam.location.x += 0.25 if label == 'detail' else (1.15 if fired else 0.6)   # centre l'objet
    p = os.path.join(SHEET_DIR, f"gaffe_{label}.png"); render_to(sc, p); renders.append(p)
# à l'échelle, tenu par l'Ultra en garde (Ultra.js) : prise au centre de la main proche
# (en jeu : TUNING.gaffe.hand.pos = [x, z, -y] de ce point, repère three.js)
sc = scene("S3K_gaffe_echelle", 640, 460)
before = set(sc.objects)
win = bpy.context.window; prev = win.scene; win.scene = sc
try:
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
finally:
    win.scene = prev
GUARD = dict(shN=25, elN=70, shF=30, elF=60, torso=4)  # Ultra.js
for o in sc.objects:
    k = re.sub(r'\.\d+$', '', o.name)
    if o not in before and k in GUARD:
        o.rotation_mode = 'XYZ'
        o.rotation_euler = (0, -math.radians(GUARD[k]), 0)
sc.view_layers[0].update()
hand = next(o for o in sc.objects if o not in before and re.sub(r'\.\d+$', '', o.name) == 'handN')
grip = max((c for c in hand.children if c.type == 'MESH'), key=lambda c: c.dimensions.length)
g = build_gaffe(B(sc))
g.location = grip.matrix_world.translation
print('S3K_GRIP', [round(c, 3) for c in g.location])
sprite_camera(sc, 640, 1.0, yaw=60, ppu=170)
p = os.path.join(SHEET_DIR, "gaffe_echelle.png"); render_to(sc, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    s = scene("S3K_exp_gaffe", 64, 64)
    build_gaffe(B(s))
    export_glb(s, os.path.join(MODEL_DIR, "gaffe_grappin.glb"))
    result["glb"] = "gaffe_grappin.glb"
