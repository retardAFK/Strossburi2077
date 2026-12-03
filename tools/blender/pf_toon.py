# Niveau 1 (Petite France, futur), style toon (02/12/2026) : lib commune de salles_pf.py et decor_pf.py.
# Matières (grès rose des Vosges en gros blocs, tuiles plates, pavés, eau de l'Ill), couleurs sans noir pur, maillages
# sur mesure (pyramide, tube lisse), fusion des maillages par pivot avant export, et les PNJ toon (winstubière,
# Celle / Celui du stade) sur le même rig que humanoid (root, pelvis, torso, head, hipN/F, kneeN/F, shN/F, elN/F, handN/F).
import math
import bpy, bmesh
from mathutils import Vector
import s3k_lib
from s3k_lib import *

NAVY, AUB = '#1c1f30', '#2a2238'
METAL, METAL_L, METAL_D = '#3b4166', '#5c6594', '#272b46'
BOIS, BOIS_L, BOIS_D = '#7a4226', '#b47442', '#4e2a18'
GRES_L, GRES_D = '#e8a48e', '#a8585a'
CYAN, PINK, GOLD, RED = '#38f2ff', '#ff2e88', '#ffc040', '#ff1a3c'
GLASS, GLASS_L, WARM = '#2a4a7a', '#a8ecff', '#ffd27a'


def _blocks(bw, bh, joint, tones):
    """Motif 16 × 16 de blocs à joints décalés (pierres, tuiles, pavés) : gros aplats lisibles en toon."""
    rows = []
    for y in range(16):
        r = y // bh
        row = []
        for x in range(16):
            xs = (x + (r % 2) * (bw // 2)) % 16
            row.append(joint if (y % bh == bh - 1 or xs % bw == bw - 1) else tones[(r * 5 + (xs // bw) * 3) % len(tones)])
        rows.append(row)
    return rows


s3k_lib.PATTERNS['gres'] = _blocks(8, 4, '#9a5058', ['#d08070', '#dc917e', '#c87668', '#d08070'])
s3k_lib.PATTERNS['tuiles'] = _blocks(4, 4, '#7a2a24', ['#c4553c', '#b44a36', '#cc6046'])
s3k_lib.PATTERNS['paves'] = _blocks(4, 4, '#4e4458', ['#8c7e8e', '#98899a', '#827486'])
s3k_lib.PATTERNS['eau'] = [[('#8fe4ff' if y % 8 == 2 and (x + y) % 16 < 5 else ('#2c6fb0' if y % 8 == 3 and (x + y) % 16 < 6
                                                                               else '#1d4f8c')) for x in range(16)] for y in range(16)]
s3k_lib.PATTERNS['satin_bw'] = s3k_lib._pattern_stripes('#1f5fd0', '#f6f8ff', w=4, vertical=False)


def tx(name, rep):
    """Matière à motif, à l'échelle voulue (une répétition du motif = rep unités)."""
    s3k_lib.TEX_REPEAT = rep
    return 'tex:' + name


def mesh_obj(b, verts, faces, col, parent, smooth=False, name='p_mesh', recalc=True):
    """Maillage sur mesure (normales recalculées si fermé, UV en projection boîte comme la lib)."""
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    if recalc:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    uv = bm.loops.layers.uv.new()
    for f in bm.faces:
        nx, ny, nz = [abs(c) for c in f.normal]
        for l in f.loops:
            co = l.vert.co
            u, v = (co.y, co.z) if nx >= ny and nx >= nz else ((co.x, co.z) if ny >= nz else (co.x, co.y))
            l[uv].uv = (u / s3k_lib.TEX_REPEAT, v / s3k_lib.TEX_REPEAT)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.shade_smooth()
    o = bpy.data.objects.new(name, me)
    b.sc.collection.objects.link(o)
    o.parent = parent
    me.materials.append(M(col))
    return o


def pyramid(b, base, h, loc, col, parent):
    """Toit pyramidal à base carrée alignée sur les axes."""
    s, (x, y, z) = base / 2, loc
    v = [(x - s, y - s, z), (x + s, y - s, z), (x + s, y + s, z), (x - s, y + s, z), (x, y, z + h)]
    return mesh_obj(b, v, [(0, 1, 2, 3), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], col, parent)


def half_cyl(b, ly, rx, rz, loc, col, parent, seg=10):
    """Demi-cylindre couché le long de Y (couvercle bombé) : profil demi-ellipse rx × rz posé sur z = loc.z.
    Bouts et dessous à sommets séparés : arrondi lisse, faces planes bien plates."""
    x0, y0, z0 = loc
    arc = [(x0 + rx * math.cos(math.pi * k / seg), z0 + rz * math.sin(math.pi * k / seg)) for k in range(seg + 1)]
    n = seg + 1
    verts = [(x, y0 + y, z) for y in (-ly / 2, ly / 2) for x, z in arc]
    faces = [(k, n + k, n + k + 1, k + 1) for k in range(seg)]
    verts += [(x, y0 - ly / 2, z) for x, z in arc]
    faces.append(tuple(range(2 * n, 3 * n)))
    verts += [(x, y0 + ly / 2, z) for x, z in arc]
    faces.append(tuple(range(4 * n - 1, 3 * n - 1, -1)))
    verts += [(x0 + rx, y0 - ly / 2, z0), (x0 - rx, y0 - ly / 2, z0), (x0 - rx, y0 + ly / 2, z0), (x0 + rx, y0 + ly / 2, z0)]
    faces.append(tuple(range(4 * n, 4 * n + 4)))
    return mesh_obj(b, verts, faces, col, parent, smooth=True, recalc=False)


def arc_pts(c, r, a0, a1, n=12):
    """Points d'un arc dans le plan YZ (centre c, angles en degrés depuis le haut, + vers +Y)."""
    return [(c[0], c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), c[2] + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


def spline(ctrl, per=5):
    """Catmull-Rom ouverte passant par les points de contrôle."""
    P = [Vector(c) for c in ctrl]
    out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(per):
            t = k / per
            out.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1])
    return [tuple(v) for v in out]


def tube(b, pts, rad, col, parent, sides=10, up=(0, 1, 0)):
    """Tube lisse à bouts fermés le long d'une courbe plane (up = normale du plan) ; rad = un rayon par point ou un seul."""
    P, n, up = [Vector(p) for p in pts], len(pts), Vector(up)
    rad = rad if isinstance(rad, (list, tuple)) else [rad] * n
    verts, faces = [], []
    for i, p in enumerate(P):
        t = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized()
        a = t.cross(up).normalized()
        c = t.cross(a)
        verts += [tuple(p + rad[i] * (math.cos(2 * math.pi * k / sides) * a + math.sin(2 * math.pi * k / sides) * c)) for k in range(sides)]
    for i in range(n - 1):
        faces += [(i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k) for k in range(sides)]
    faces += [tuple(range(sides)), tuple((n - 1) * sides + k for k in range(sides))]
    return mesh_obj(b, verts, faces, col, parent, smooth=True)


# bretzel : brin qui part du ventre (gauche), croise au centre, fait le grand tour, recroise et revient sur le ventre (droite)
PRETZEL = [(-0.27, 0.03, -0.3), (-0.12, 0.08, -0.08), (0.0, 0.1, 0.08), (0.16, 0.05, 0.26), (0.38, 0, 0.38), (0.58, 0, 0.24),
           (0.64, 0, -0.04), (0.5, 0, -0.3), (0.24, 0, -0.42), (0.0, 0, -0.45), (-0.24, 0, -0.42), (-0.5, 0, -0.3),
           (-0.64, 0, -0.04), (-0.58, 0, 0.24), (-0.38, 0, 0.38), (-0.16, -0.05, 0.26), (0.0, -0.1, 0.08), (0.12, -0.08, -0.08),
           (0.27, -0.03, -0.3)]


def join_static(sc, keep=()):
    """Fusionne les maillages enfants directs de chaque pivot (en jeu : un appel de dessin par matière au lieu d'un
    par pièce). Pivots, hiérarchie et matières inchangés ; les maillages dont le nom commence par keep restent seuls."""
    win, vl = bpy.context.window, sc.view_layers[0]
    prev = win.scene
    win.scene = sc
    try:
        for pv in [o for o in sc.objects if o.type == 'EMPTY']:
            kids = [o for o in pv.children if o.type == 'MESH' and not o.name.startswith(tuple(keep))]
            if len(kids) < 2:
                continue
            for o in sc.objects:
                o.select_set(o in kids, view_layer=vl)
            with bpy.context.temp_override(window=win, scene=sc, view_layer=vl, active_object=kids[0], object=kids[0],
                                           selected_objects=kids, selected_editable_objects=kids):
                bpy.ops.object.join()
            kids[0].name = 'm_' + pv.name
    finally:
        win.scene = prev


# ------------------------------------------------------------------ PNJ toon (des gens de Strasbourg, pas des androïdes)
def body(b, P):
    """Jambes courtes, bras épais, mains en moufle, grosses chaussures. Bassin à thigh + shin + 0,2 (semelle au sol)."""
    hip = P['thigh'] + P['shin'] + 0.2
    root = b.piv('root')
    pel = b.piv('pelvis', (0, 0, hip), root)
    tor = b.piv('torso', (0, 0, 0), pel)
    J = dict(root=root, pelvis=pel, torso=tor, _hip_h=hip)
    lg, th, tw_y = P['leg'], P['th'], P['tw_y']
    b.part('rbox', (P['tw_x'] - 0.06, tw_y - 0.06, 0.26), (0, 0, -0.05), P['pants'], pel)
    for side, sg in (('N', -1), ('F', 1)):
        h = b.piv('hip' + side, (0, sg * P['hip_w'], 0), pel)
        b.part('rbox', (lg, lg, P['thigh'] + 0.08), (0, 0, -P['thigh'] / 2), P['pants'], h)
        k = b.piv('knee' + side, (0, 0, -P['thigh']), h)
        b.part('rbox', (lg - 0.02, lg - 0.02, P['shin'] + 0.06), (0, 0, -P['shin'] / 2), P.get('sock', P['pants']), k)
        ft = b.piv('foot' + side, (0, 0, -P['shin']), k)
        b.part('rbox', (P['foot'], lg + 0.07, 0.2), (0.08, 0, -0.1), P['shoe'], ft, r2=0.42)
        b.part('rbox', (P['foot'] + 0.03, lg + 0.09, 0.07), (0.08, 0, -0.18), P['sole'], ft, r2=0.4)
        s = b.piv('sh' + side, (0, sg * (tw_y / 2 + 0.1), th - 0.12), tor)
        b.part('rbox', (P['arm'], P['arm'], P['upper'] + 0.06), (0, 0, -P['upper'] / 2 + 0.02), P['sleeve'], s)
        e = b.piv('el' + side, (0, 0, -P['upper']), s)
        b.part('rbox', (P['arm'] - 0.02, P['arm'] - 0.02, P['fore'] + 0.02), (0, 0, -P['fore'] / 2 + 0.02), P.get('fore_col', P['sleeve']), e)
        b.part('rbox', (P['arm'] + 0.01, P['arm'] + 0.01, 0.07), (0, 0, -P['fore'] + 0.03), P.get('cuff', P['sleeve']), e)
        hd = b.piv('hand' + side, (0, 0, -P['fore']), e)
        b.part('sph', (0.24, 0.22, 0.25), (0.02, 0, -0.08), P['skin'], hd)                         # main en moufle
        b.part('sph', (0.1, 0.09, 0.12), (0.09, -sg * 0.09, -0.03), P['skin'], hd)                 # pouce
        J.update({'hip' + side: h, 'knee' + side: k, 'foot' + side: ft, 'sh' + side: s, 'el' + side: e, 'hand' + side: hd})
    J['head'] = b.piv('head', (0, 0, th + 0.05), tor)
    return J


def head(b, J, hc, hr, C, eyes=True, eye=(0.12, 0.16), iris='#3a2418', tilt=0, nose=0.14, brow=(0.15, 0.045), jaw=(0.58, 0.56, 0.32)):
    """Tête ronde : crâne + joues, grands yeux (toon_eye), sourcils, oreilles, nez rond."""
    h = J['head']
    b.part('sph', [2 * x for x in hr], hc, C['skin'], h, seg=16)
    b.part('sph', jaw, (0.05, 0, hc[2] - 0.13), C['skin'], h, seg=16)
    for sg in (-1, 1):
        if eyes:
            toon_eye(b, h, on_ellipsoid(hc, hr, sg * 24, 6, inset=0.025), w=eye[0], h=eye[1], yaw=sg * 24, iris=iris)
        toon_brow(b, h, on_ellipsoid(hc, hr, sg * 24, 30, inset=-0.01), w=brow[0], yaw=sg * 24, tilt=sg * tilt, col=C['brow'], t=brow[1])
        b.part('sph', (0.1, 0.07, 0.15), (hc[0] - 0.02, sg * (hr[1] + 0.01), hc[2]), C['skin_d'], h)       # oreilles
    b.part('sph', (nose, nose * 0.85, nose * 0.85), on_ellipsoid(hc, hr, 0, -8, inset=0.03), C['skin_d'], h)  # nez
    return h


def smile(b, h, loc, w, col='#8a3a2a'):
    """Sourire en arc (3 segments)."""
    x, y, z = loc
    for sg in (-1, 0, 1):
        b.part('rbox', (0.03, w / 2.4, 0.03), (x - abs(sg) * 0.012, y + sg * w / 3, z + abs(sg) * 0.016), col, h, rot=(sg * 28, 0, 0), r2=0.45)


def scarf(b, t, tw_x, tw_y, th, ln=0.44):
    """Écharpe en satin bleu et blanc : tour de cou épais + un pan qui tombe devant (signe de ralliement)."""
    b.part('cyl', (tw_x + 0.12, tw_y + 0.06, 0.18), (0.02, 0, th + 0.02), tx('satin_bw', 0.7), t, seg=14)
    pan = b.piv('scarfN', (tw_x / 2 + 0.03, -0.11, th), t)
    pan.rotation_euler = (math.radians(-6), math.radians(-12), 0)
    b.part('rbox', (0.07, 0.18, ln), (0, 0, -ln / 2), tx('satin_bw', 0.7), pan, r2=0.3)
    for i in range(3):
        b.part('rbox', (0.03, 0.04, 0.08), (0, -0.055 + i * 0.055, -ln - 0.03), '#f6f8ff', pan, r2=0.4)


def winstubiere(b):
    """La winstubière : trente ans de baeckeoffe au bord de l'Ill. Chignon gris et petit nœud alsacien stylisé, corselet,
    chemisier blanc, jupe rouge, tablier en kelsch ; ronde et chaleureuse, montrée avec respect (CLAUDE.md §3)."""
    C = dict(skin='#f6c6a2', skin_d='#eaa688', brow='#a8a2b8', hair='#e2deea', skirt='#cc2238', blouse='#fff8ee')
    J = body(b, dict(thigh=0.26, shin=0.24, leg=0.22, hip_w=0.12, tw_x=0.5, tw_y=0.6, th=0.56, pants=C['skirt'], sock='#f6eedc',
                     foot=0.42, shoe=AUB, sole='#4a3048', arm=0.24, upper=0.26, fore=0.24, sleeve=C['blouse'],
                     fore_col=C['skin'], cuff=C['blouse'], skin=C['skin']))
    t, pel = J['torso'], J['pelvis']
    b.part('cone', (0.98, 1.0, 0.56), (0, 0, -0.2), C['skirt'], pel, r2=0.72)                      # jupe
    b.part('cyl', (1.0, 1.02, 0.07), (0, 0, -0.42), '#8a1428', pel)                                # galon de la jupe
    b.part('rbox', (0.03, 0.4, 0.46), (0.42, 0, -0.21), tx('kelsch_red', 0.6), pel, rot=(0, -14, 0), r2=0.3)  # tablier en kelsch
    b.part('cyl', (0.74, 0.76, 0.07), (0, 0, 0.04), C['blouse'], pel)                              # ceinture du tablier
    b.part('rbox', (0.5, 0.6, 0.56), (0, 0, 0.28), C['blouse'], t, r2=0.42)                        # chemisier
    b.part('rbox', (0.53, 0.63, 0.36), (0, 0, 0.18), AUB, t, r2=0.4)                               # corselet
    for i in range(3):
        b.part('rbox', (0.03, 0.12, 0.03), (0.27, 0, 0.08 + i * 0.1), GOLD, t)                     # laçage
    for sg in (-1, 1):
        b.part('sph', (0.05, 0.08, 0.08), (0.26, sg * 0.17, 0.26), '#e8344a', t)                   # fleurs brodées
        b.part('sph', (0.04, 0.06, 0.05), (0.26, sg * 0.2, 0.2), '#3aa05a', t)
        b.part('sph', (0.3, 0.3, 0.26), (0, 0, -0.03), C['blouse'], J['sh' + ('N' if sg < 0 else 'F')])  # manches bouffantes
    b.part('cyl', (0.2, 0.2, 0.14), (0.02, 0, 0.6), C['skin'], t)                                  # cou
    b.part('cyl', (0.5, 0.58, 0.05), (0.02, 0, 0.55), C['blouse'], t)                              # col plat
    hc, hr = (0.02, 0, 0.3), (0.33, 0.31, 0.31)
    h = head(b, J, hc, hr, C, eye=(0.12, 0.15), iris='#5a3220', tilt=-6, nose=0.15, jaw=(0.6, 0.6, 0.34))
    for sg in (-1, 1):
        b.part('sph', (0.05, 0.11, 0.07), on_ellipsoid(hc, hr, sg * 40, -14, 0.0), '#f49a9a', h, rot=(0, 0, sg * 40))  # pommettes
    smile(b, h, on_ellipsoid((0.05, 0, 0.17), (0.3, 0.3, 0.17), 0, -6, -0.005), 0.13)
    b.part('sph', (0.7, 0.68, 0.46), (-0.06, 0, 0.43), C['hair'], h, seg=16)                       # cheveux gris
    b.part('sph', (0.3, 0.3, 0.26), (-0.14, 0, 0.66), C['hair'], h)                                # chignon
    for sg in (-1, 1):                                                                             # petit nœud alsacien stylisé
        b.part('rbox', (0.07, 0.2, 0.15), (-0.03, sg * 0.12, 0.73), AUB, h, rot=(sg * 22, 0, 0), r2=0.45)
    b.part('rbox', (0.08, 0.08, 0.09), (-0.03, 0, 0.72), AUB, h)
    return J


def stade(b, celle):
    """Celle / Celui du stade (SCN, « Stras c'est nous », des tribunes) : écharpe bleu et blanc, sweat / blouson bleu nuit,
    baskets blanches. Celle : capuche, casque audio cyan, deck de piratage à écran vert (pivot 'deck').
    Celui : ancien du kop, bob bleu, bedaine, moustache, lunettes à affichage vert."""
    C = dict(skin='#eebc9a' if celle else '#dca07a', skin_d='#dca080' if celle else '#c8866a',
             brow='#3a2218' if celle else '#7a5a44', top='#2c3050', top_l='#3e4572')
    P = dict(thigh=0.31, shin=0.29, leg=0.24, hip_w=0.12, tw_x=0.42, tw_y=0.5, th=0.6, arm=0.21, upper=0.28, fore=0.26) if celle else \
        dict(thigh=0.27, shin=0.27, leg=0.26, hip_w=0.13, tw_x=0.5, tw_y=0.6, th=0.66, arm=0.24, upper=0.3, fore=0.28)
    P.update(pants='#23263a', foot=0.48, shoe='#f4f4f8', sole='#cfd6ea', sleeve=C['top'], cuff=C['top_l'], skin=C['skin'])
    J = body(b, P)
    t, th, tw_x, tw_y = J['torso'], P['th'], P['tw_x'], P['tw_y']
    b.part('rbox', (tw_x, tw_y, th), (0, 0, th / 2), C['top'], t)                                  # sweat / blouson
    b.part('cyl', (tw_x + 0.04, tw_y + 0.04, 0.1), (0, 0, 0.05), C['top_l'], t)                    # bord-côte
    b.part('rbox', (tw_x + 0.04, tw_y + 0.16, 0.2), (0, 0, th - 0.12), C['top'], t, r2=0.45)       # épaules
    scarf(b, t, tw_x, tw_y, th, 0.44 if celle else 0.36)
    if celle:
        b.part('rbox', (0.06, 0.3, 0.18), (tw_x / 2, 0.02, 0.2), C['top_l'], t)                    # poche ventrale
        b.part('rbox', (0.04, 0.07, 0.78), (tw_x / 2 + 0.02, 0.0, th / 2), NAVY, t, rot=(42, 0, 0))  # bandoulière
        deck = b.piv('deck', (tw_x / 2 + 0.06, 0.09, 0.2), t)                                      # deck de piratage
        b.part('rbox', (0.1, 0.38, 0.26), (0, 0, 0), NAVY, deck)
        b.part('rbox', (0.02, 0.3, 0.17), (0.05, 0, 0.02), '#3aff7a', deck)                        # écran vert terminal
        b.part('rbox', (0.02, 0.05, 0.03), (0.05, 0.12, -0.1), CYAN, deck)
        hc, hr = (0.02, 0, 0.3), (0.32, 0.3, 0.31)
        h = head(b, J, hc, hr, C, eye=(0.12, 0.16), iris='#3a2a5a', tilt=8, nose=0.11)
        smile(b, h, on_ellipsoid((0.05, 0, 0.17), (0.29, 0.28, 0.16), 6, -6, -0.005), 0.1)
        b.part('sph', (0.74, 0.76, 0.76), (-0.12, 0, 0.36), C['top'], h, seg=16)                    # capuche
        tube(b, arc_pts((0.17, 0, 0.3), 0.37, -105, 105, 16), 0.065, C['top_l'], h, up=(1, 0, 0))   # bord de la capuche
        b.part('sph', (0.24, 0.5, 0.18), (0.2, 0.02, 0.52), '#3a2218', h)                          # mèche
        for sg in (-1, 1):                                                                         # casque audio cyan
            b.part('cyl', (0.24, 0.24, 0.1), (-0.04, sg * 0.42, 0.32), CYAN, h, rot=(90, 0, 0))
            b.part('cyl', (0.16, 0.16, 0.06), (-0.04, sg * 0.47, 0.32), NAVY, h, rot=(90, 0, 0))
        tube(b, arc_pts((-0.04, 0, 0.32), 0.44, -72, 72, 12), 0.04, NAVY, h, up=(1, 0, 0))         # arceau
        return J
    b.part('sph', (0.5, 0.58, 0.48), (0.1, 0, 0.24), C['top'], t)                                  # bedaine d'ancien du kop
    hc, hr = (0.02, 0, 0.28), (0.34, 0.32, 0.3)
    h = head(b, J, hc, hr, C, eyes=False, tilt=-6, nose=0.18, brow=(0.18, 0.065), jaw=(0.66, 0.62, 0.36))
    b.part('sph', (0.5, 0.64, 0.3), (-0.12, 0, 0.36), '#8a7a6a', h)                                 # cheveux grisonnants
    for sg in (-1, 1):
        lens = on_ellipsoid(hc, hr, sg * 24, 6, inset=-0.015)
        b.part('cyl', (0.2, 0.2, 0.03), lens, NAVY, h, rot=(0, 90, sg * 24))                       # monture
        b.part('cyl', (0.16, 0.16, 0.03), (lens[0] + 0.012, lens[1] + sg * 0.005, lens[2]), '#3aff7a', h, rot=(0, 90, sg * 24))  # affichage vert
        b.part('box', (0.3, 0.025, 0.03), (0.15, sg * 0.32, hc[2] + 0.04), NAVY, h)                # branches
        mu = b.piv('fx_moustache', on_ellipsoid(hc, hr, sg * 14, -22, inset=-0.01), h)
        mu.rotation_euler = (math.radians(sg * 24), 0, math.radians(sg * 16))
        b.part('rbox', (0.11, 0.22, 0.12), (0, 0, 0), '#5a3a24', mu, r2=0.48)                     # moustache en morse
    b.part('rbox', (0.04, 0.08, 0.03), on_ellipsoid(hc, hr, 0, 10, inset=-0.03), NAVY, h)          # pont des lunettes
    bob = '#1f5fd0'
    b.part('cone', (0.98, 0.94, 0.12), (0, 0, 0.5), bob, h, r2=0.7)                                # bob : bord évasé
    b.part('cyl', (0.68, 0.66, 0.24), (0, 0, 0.64), bob, h)
    b.part('sph', (0.68, 0.66, 0.2), (0, 0, 0.76), bob, h)
    b.part('cyl', (0.7, 0.68, 0.07), (0, 0, 0.56), '#f4f6ff', h)                                   # galon blanc
    return J
