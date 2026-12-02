# Abords de la Meinau, 2026 (niveau 2) : petits objets posés un par un par le layout (props) : voitures du parking
# (4 couleurs), arbre du parc (feuillu rond), peuplier de la berge du Rhin tortu, banc, lampadaire. 2026 = réaliste :
# modèles génériques, aucune marque. Style toon (docs/designs/style-toon.md). Repère : origine au sol, au centre ;
# la voiture a l'avant vers +y Blender (= vers le nord en jeu, -z), le banc a le dossier vers +y.
#   planche : blender -b --factory-startup --python tools/blender/abords_objets.py  -> tools/blender/out/abords_objets.png
#   export  : blender -b --factory-startup -P tools/blender/decor_kit.py -- abords_objets voiture_rouge:ma_voiture_r ...
import importlib, sys, os, math
import bpy
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
GLASS, TYRE, STEEL, WOOD, BARK = '#3c5a80', '#2a2c38', '#5d6272', '#b07a48', '#7a5236'
LEAF = ('#4fae45', '#66c457', '#3f9a3e')


def voiture(b, col):
    r = b.piv('voiture')
    b.part('rbox', (1.9, 4.3, 0.72), (0, 0, 0.62), col, r, r2=0.35)                    # caisse
    b.part('rbox', (1.7, 2.3, 0.62), (0, -0.2, 1.22), col, r, r2=0.4)                  # habitacle
    b.part('rbox', (1.75, 2.38, 0.42), (0, -0.2, 1.2), GLASS, r, r2=0.3)              # vitres tout autour
    for x in (-0.84, 0.84):
        for y in (-1.35, 1.35):
            b.part('cyl', (0.64, 0.64, 0.3), (x, y, 0.32), TYRE, r, rot=(0, 90, 0), seg=10)
    for x in (-0.6, 0.6):
        b.part('rbox', (0.36, 0.1, 0.18), (x, 2.15, 0.72), '#fff4c8', r, r2=0.4)       # phares
        b.part('rbox', (0.36, 0.1, 0.16), (x, -2.15, 0.74), '#e0303a', r, r2=0.4)      # feux arrière
    for y in (2.16, -2.16):
        b.part('rbox', (0.52, 0.05, 0.13), (0, y, 0.46), '#f6f6f6', r, r2=0.3)          # plaques
    return r


def voiture_rouge(b): return voiture(b, '#d24a3a')
def voiture_bleue(b): return voiture(b, '#3f6fd0')
def voiture_blanche(b): return voiture(b, '#eef0f4')
def voiture_jaune(b): return voiture(b, '#f0c040')


def arbre(b):
    r = b.piv('arbre')
    b.part('cyl', (0.5, 0.5, 2.6), (0, 0, 1.3), BARK, r, seg=8)
    b.part('sph', (3.6, 3.6, 3.0), (0, 0, 3.9), LEAF[0], r, seg=10)
    b.part('sph', (2.5, 2.5, 2.2), (0.9, 0.6, 4.7), LEAF[1], r, seg=10)
    b.part('sph', (2.3, 2.3, 2.0), (-0.8, -0.7, 4.4), LEAF[2], r, seg=10)
    return r


def peuplier(b):
    r = b.piv('peuplier')
    b.part('cyl', (0.4, 0.4, 2.2), (0, 0, 1.1), BARK, r, seg=8)
    b.part('sph', (2.2, 2.2, 7.0), (0, 0, 5.2), LEAF[2], r, seg=10)
    b.part('sph', (1.6, 1.6, 4.2), (0.3, 0.2, 7.0), LEAF[0], r, seg=10)
    return r


def banc(b):
    r = b.piv('banc')
    b.part('rbox', (1.8, 0.5, 0.09), (0, 0, 0.46), WOOD, r, r2=0.3)
    b.part('rbox', (1.8, 0.09, 0.42), (0, 0.24, 0.78), WOOD, r, r2=0.3)
    for x in (-0.75, 0.75):
        b.part('rbox', (0.09, 0.5, 0.46), (x, 0, 0.23), STEEL, r, r2=0.3)
        b.part('rbox', (0.09, 0.09, 0.8), (x, 0.24, 0.6), STEEL, r, r2=0.3)
    return r


def lampadaire(b):
    r = b.piv('lampadaire')
    b.part('cyl', (0.3, 0.3, 0.4), (0, 0, 0.2), STEEL, r, seg=8)
    b.part('cyl', (0.15, 0.15, 4.6), (0, 0, 2.5), STEEL, r, seg=8)
    b.part('rbox', (1.0, 0.12, 0.12), (0.45, 0, 4.75), STEEL, r, r2=0.3)
    b.part('rbox', (0.55, 0.32, 0.2), (0.85, 0, 4.62), '#fff4c8', r, r2=0.3)
    return r


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


if __name__ == "__main__":
    sc = scene("S3K_abords_objets", 1200, 600)
    win = bpy.context.window; prev = win.scene; win.scene = sc
    try:
        bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
    finally:
        win.scene = prev
    for o in sc.collection.all_objects:
        if o.parent is None and o.type == 'EMPTY':
            o.location = (-1.5, -3.0, 0)
    b = B(sc)
    for i, fn in enumerate((voiture_rouge, voiture_bleue, voiture_blanche, voiture_jaune)):
        fn(b).location = (-9 + i * 2.6, 2.0, 0)
    arbre(b).location = (2.0, 2.5, 0)
    peuplier(b).location = (6.0, 3.0, 0)
    banc(b).location = (1.0, -2.5, 0)
    lampadaire(b).location = (4.0, -2.0, 0)
    sprite_camera(sc, 1200, 2.6, yaw=-25, ppu=60)
    p = os.path.join(SHEET_DIR, "abords_objets.png"); render_to(sc, p)
    print({"renders": [p]})
