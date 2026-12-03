# Mesure les boîtes englobantes de modèles .glb (repère Blender : X devant, Y côté, Z haut), pour vérifier qu'un
# redesign garde la taille en jeu. Lancement :
#   blender -b --factory-startup --python tools/blender/measure_glb.py -- assets/models/ultra.glb [autres.glb ...]
# Sortie : une ligne JSON par modèle : {"name", "dx", "dy", "dz", "zmin", "zmax", "xmin", "xmax", "ymin", "ymax"}
# (pose neutre exportée). En jeu (Three.js) : x = X Blender, y = Z Blender, z = -Y Blender (avant rotY).
import bpy, sys, os, json
from mathutils import Vector

for path in sys.argv[sys.argv.index('--') + 1:]:
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.ops.import_scene.gltf(filepath=path)
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in bpy.data.objects if o.type == 'MESH' for c in o.bound_box]
    if not pts:
        continue
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    print('S3K_MEASURE ' + json.dumps({'name': os.path.basename(path)[:-4], 'dx': round(hi[0] - lo[0], 3),
          'dy': round(hi[1] - lo[1], 3), 'dz': round(hi[2] - lo[2], 3), 'zmin': round(lo[2], 3), 'zmax': round(hi[2], 3),
          'xmin': round(lo[0], 3), 'xmax': round(hi[0], 3), 'ymin': round(lo[1], 3), 'ymax': round(hi[1], 3)}))
