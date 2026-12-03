# Arc-Drapeau (variante A « Tribune », validée par Maxime le 21/11/2026 : drapeau réduit, porté sur le dos). Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\arc_drapeau.py", encoding="utf-8").read())
# Étape VALIDATION : planche tools/blender/out/arc_drapeau_*.png (repos, tir, à l'échelle de l'Ultra).
# EXPORT = True après validation : assets/models/arc_drapeau.glb
# Arc recourbé en alu noir mat, poignée en satin bleu et blanc, corde = écharpe torsadée bleu/blanc,
# drapeau du kop roulé le long de la branche haute qui se déploie au tir.
# Style toon (02/12/2026) : même arc, branches en tube lisse et plus épais (bagues gris foncé = segments alternés),
# gros embouts acier, poignée à bandes bleu / blanc, corde plus épaisse, drapeau déployé en tissu qui ondule.
# « Noir » = bleu nuit (pas de noir pur). Même taille (hauteur 1,25).
# Pivots pour le jeu : root (poignée, origine), tipTop, tipBot, nock (milieu de corde),
# flagRolled (drapeau roulé), flagOpen (drapeau déployé) : le jeu affiche l'un ou l'autre.
# L'arc est vertical (axe Z), le dos vers +X, la corde côté tireur (-X).
import importlib, sys, os, math
import bpy, bmesh
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
sys.path.insert(0, os.path.join(ROOT3, "tools"))
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

EXPORT = True
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
os.makedirs(SHEET_DIR, exist_ok=True)

ALU, ALU_L, BLUE, WHITE, STEEL, GOLD = '#23263a', '#4a5068', '#1f5fd0', '#f6f8ff', '#c8cee0', '#ffc82e'
H = 1.25          # hauteur de l'arc (l'Ultra mesure ~2,25)
N = 16            # points par branche (tube lisse)


def limb_pts(sign, n=N):
    """Profil d'une branche (sign=+1 haut, -1 bas) : part de la poignée, se courbe vers le tireur, pointe recourbée vers l'avant."""
    pts = []
    for i in range(n + 1):
        t = i / n
        x = -0.24 * t ** 1.5 + 1.9 * max(0.0, t - 0.74) ** 2
        z = sign * (0.11 + t * (H / 2 - 0.11))
        pts.append((x, z))
    return pts


def _obj(b, me, col, parent, name='p_mesh'):
    o = bpy.data.objects.new(name, me)
    b.sc.collection.objects.link(o)
    o.parent = parent
    if isinstance(col, (list, tuple)):
        for c in col:
            me.materials.append(M(c))
    else:
        me.materials.append(M(col))
    return o


def tube(b, pts, r0, r1, col, parent, dx=0.0, sides=12, band=None):
    """Tube lisse le long d'une polyligne du plan XZ (rayon r0 -> r1), légèrement aplati en Y.
    col peut être une liste de couleurs ; band(i) donne alors la couleur du tronçon i (bandes)."""
    bm = bmesh.new()
    rings, n = [], len(pts)
    for i, (x, z) in enumerate(pts):
        a, c = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]
        tx, tz = c[0] - a[0], c[1] - a[1]
        L = math.hypot(tx, tz) or 1.0
        nx, nz = -tz / L, tx / L
        r = r0 + (r1 - r0) * i / (n - 1)
        rings.append([bm.verts.new((x + dx + nx * r * math.cos(k * 2 * math.pi / sides), 0.85 * r * math.sin(k * 2 * math.pi / sides),
                                    z + nz * r * math.cos(k * 2 * math.pi / sides))) for k in range(sides)])
    for i in range(n - 1):
        for k in range(sides):
            f = bm.faces.new((rings[i][k], rings[i][(k + 1) % sides], rings[i + 1][(k + 1) % sides], rings[i + 1][k]))
            f.material_index = band(i) if band else 0
    bm.faces.new(rings[0][::-1]).material_index = band(0) if band else 0
    bm.faces.new(rings[-1]).material_index = band(n - 2) if band else 0
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('tube')
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    return _obj(b, me, col, parent, 'p_tube')


def cloth(b, parent, x0, x1, bands, cols=10, amp=0.035, droop=0.06, th=0.014):
    """Drapeau qui ondule : bandes horizontales (z haut, z bas, couleur) d'une seule pièce, un matériau par bande."""
    bm = bmesh.new()
    for bi, (za, zb, _) in enumerate(bands):
        grid = []
        for j in range(cols + 1):
            u = j / cols
            x = x0 + (x1 - x0) * u
            y = amp * math.sin(u * 5.0) * u
            dz = -droop * u * u
            grid.append((bm.verts.new((x, y, za + dz)), bm.verts.new((x, y, zb + dz))))
        for j in range(cols):
            f = bm.faces.new((grid[j][0], grid[j][1], grid[j + 1][1], grid[j + 1][0]))
            f.material_index = bi
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=th)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('drapeau')
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    return _obj(b, me, [c for _, _, c in bands], parent, 'p_drapeau')


def seg(b, p0, p1, w, col, parent, dy=0.0):
    """Une barre ronde entre deux points du plan XZ."""
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]
    ang = math.degrees(math.atan2(dx, dz))
    return b.part('cyl', (w, w, math.hypot(dx, dz) + w * 0.4), ((p0[0] + p1[0]) / 2, dy, (p0[1] + p1[1]) / 2), col, parent,
                  rot=(0, ang, 0), seg=10)


def string(b, a, c, parent, n=6):
    """Corde façon écharpe torsadée : tronçons alternés bleu / blanc."""
    for i in range(n):
        p0 = (a[0] + (c[0] - a[0]) * i / n, a[1] + (c[1] - a[1]) * i / n)
        p1 = (a[0] + (c[0] - a[0]) * (i + 1) / n, a[1] + (c[1] - a[1]) * (i + 1) / n)
        seg(b, p0, p1, 0.03, BLUE if i % 2 else WHITE, parent)


def build_arc(b, state='repos'):
    root = b.piv('root')
    up, dn = limb_pts(1), limb_pts(-1)
    for pts in (up, dn):
        tube(b, [(0.0, 0.0)] + pts, 0.05, 0.03, ALU, root)
        for i in (4, 8, 12):                                                              # bagues (segments alternés)
            p0, p1 = pts[i], pts[i + 1]
            seg(b, p0, p1, 2.3 * (0.05 - 0.02 * (i + 1) / (N + 1)), ALU_L, root)
        b.part('sph', (0.08, 0.08, 0.08), (pts[-1][0], 0, pts[-1][1]), STEEL, root)       # embouts acier
    # poignée en satin (bandes bleu / blanc) + repose-flèche
    for k in range(5):
        b.part('rbox', (0.12, 0.1, 0.068), (0.0, 0, -0.136 + k * 0.068), BLUE if k % 2 == 0 else WHITE, root, r2=0.35)
    b.part('rbox', (0.07, 0.04, 0.035), (-0.05, -0.05, 0.15), STEEL, root, r2=0.4)
    tipT, tipB = up[-1], dn[-1]
    b.piv('tipTop', (tipT[0], 0, tipT[1]), root)
    b.piv('tipBot', (tipB[0], 0, tipB[1]), root)
    nock_x = (tipT[0] + tipB[0]) / 2 if state == 'repos' else -0.62
    b.piv('nock', (nock_x, 0, 0), root)
    if state == 'repos':
        string(b, tipT, tipB, root, n=10)
    else:
        string(b, tipT, (nock_x, 0), root)
        string(b, (nock_x, 0), tipB, root)
        b.part('cyl', (0.025, 0.025, 0.76), (nock_x + 0.38, -0.05, 0), STEEL, root, rot=(0, 90, 0), seg=8)  # flèche simple
        b.part('cone', (0.07, 0.07, 0.11), (nock_x + 0.8, -0.05, 0), GOLD, root, rot=(0, 90, 0), seg=10)
        b.part('rbox', (0.12, 0.012, 0.06), (nock_x + 0.07, -0.05, 0.03), BLUE, root, r2=0.4)            # empennage
        b.part('rbox', (0.12, 0.012, 0.06), (nock_x + 0.07, -0.05, -0.03), WHITE, root, r2=0.4)
    # drapeau roulé le long du dos de la branche haute (affiché au repos) : bleu / blanc / bleu, liens blancs
    rolled = b.piv('flagRolled', (0, 0, 0), root)
    tube(b, limb_pts(1, 40)[8:33], 0.05, 0.045, [BLUE, WHITE], rolled, dx=0.075, band=lambda i: (i // 5) % 2)
    for i in (4, 11):                                                                     # liens
        seg(b, (up[i][0] + 0.075, up[i][1] - 0.012), (up[i][0] + 0.075, up[i][1] + 0.012), 0.11, STEEL, rolled)
    # drapeau déployé, accroché à la branche haute, qui claque vers l'arrière (affiché au tir)
    a = up[11]
    opn = b.piv('flagOpen', (a[0], 0, a[1]), root)
    cloth(b, opn, -0.02, -0.42, [(0.1, 0.035, BLUE), (0.035, -0.035, WHITE), (-0.035, -0.1, BLUE)])
    rolled.hide_render = state != 'repos'
    for o in rolled.children_recursive:
        o.hide_render = state != 'repos'
    for o in opn.children_recursive:
        o.hide_render = state == 'repos'
    return root


def render_views(state, views, frame=520, ppu=330):
    name = "S3K_arc_" + state
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    sc = setup_scene(name, frame, frame, style='funk')
    build_arc(B(sc), state)
    out = []
    for label, yaw in views:
        for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        sprite_camera(sc, frame, 0.0, yaw=yaw, ppu=ppu)
        p = os.path.join(SHEET_DIR, f"arc_drapeau_{state}_{label}.png")
        render_to(sc, p)
        out.append(p)
    return out


def render_scale():
    """L'arc porté sur le dos de l'Ultra, en diagonale (import de assets/models/ultra.glb), pour juger la taille.
    Dans le jeu : accroché au pivot 'torso', position/rotation = TUNING.arc.back (BACK_POS, BACK_ROT ci-dessous)."""
    name = "S3K_arc_echelle"
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    sc = setup_scene(name, 520, 520, style='funk')
    win = bpy.context.window
    prev = win.scene
    win.scene = sc
    try:
        bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL_DIR, "ultra.glb"))
    finally:
        win.scene = prev
    arc = build_arc(B(sc), 'repos')
    arc.location = BACK_POS
    arc.rotation_mode = 'ZXY'  # d'abord parallèle au dos (Z), puis inclinaison en diagonale (X)
    arc.rotation_euler = [math.radians(v) for v in BACK_ROT]
    out = []
    for label, yaw in (('dos', 215), ('profil', 0)):
        for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        sprite_camera(sc, 520, 1.15, yaw=yaw, ppu=190)
        p = os.path.join(SHEET_DIR, f"arc_drapeau_echelle_{label}.png")
        render_to(sc, p)
        out.append(p)
    return out


BACK_POS = (-0.42, 0.12, 1.28)  # = TUNING.arc.back.pos : dans le dos, à hauteur des omoplates (bassin à 0,78)
BACK_ROT = (32, 0, 90)          # = TUNING.arc.back.rot, ordre ZXY : plan de l'arc parallèle au dos, incliné en diagonale


renders = render_views('repos', [('profil', 0), ('trois_quarts', 40)])
renders += render_views('tir', [('profil', 0), ('trois_quarts', 40)])
renders += render_scale()
result = {"renders": renders}

if EXPORT:
    name = "S3K_arc_export"
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    s = setup_scene(name, 64, 64, style='funk')
    build_arc(B(s), 'repos')
    for o in s.collection.all_objects:
        o.hide_render = False  # le jeu choisit flagRolled / flagOpen
    export_glb(s, os.path.join(MODEL_DIR, "arc_drapeau.glb"))
    result["glb"] = "arc_drapeau.glb"
