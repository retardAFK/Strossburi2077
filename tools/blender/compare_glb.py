# Vignette « avant / après » de modèles .glb : vue 3/4 cadrée automatiquement, dans le style courant de la lib
# (S3K_STYLE=classic : ancien rendu Workbench ; par défaut : toon). Ne touche à aucun modèle. Lancement :
#   blender -b --factory-startup --python tools/blender/compare_glb.py -- <dossier_sortie> a.glb [b.glb ...]
# Résultat : <dossier_sortie>/<nom>.png (360 x 360).
import bpy, sys, os, math
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from s3k_lib import setup_scene, render_to, TILT

args = sys.argv[sys.argv.index('--') + 1:]
out_dir, paths = os.path.abspath(args[0]), [os.path.abspath(p) for p in args[1:]]
os.makedirs(out_dir, exist_ok=True)
SIZE, YAW = 360, 35

for path in paths:
    name = os.path.basename(path)[:-4]
    sc = setup_scene('S3K_compare', SIZE, SIZE, style='funk')
    win = bpy.context.window
    prev = win.scene
    win.scene = sc
    try:
        bpy.ops.import_scene.gltf(filepath=path)
    finally:
        win.scene = prev
    sc.view_layers[0].update()
    pts = [o.matrix_world @ Vector(c) for o in sc.collection.all_objects if o.type == 'MESH' for c in o.bound_box]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    center, ext = (lo + hi) / 2, hi - lo
    cam_d = bpy.data.cameras.new('cmp_cam')
    cam_d.type = 'ORTHO'
    cam_d.ortho_scale = max(ext.z * 1.12, math.hypot(ext.x, ext.y) * 1.05, 0.3)
    cam_d.clip_end = 500
    cam = bpy.data.objects.new('cmp_cam', cam_d)
    sc.collection.objects.link(cam)
    cam.rotation_euler = (math.radians(90 - TILT), 0, math.radians(YAW))
    d = Vector((0, 0, -1))
    d.rotate(cam.rotation_euler)
    cam.location = center - d * 200
    sc.camera = cam
    render_to(sc, os.path.join(out_dir, name + '.png'))
    print('S3K_COMPARE', name)
