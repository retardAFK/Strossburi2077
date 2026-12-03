# Le heros : l'Ultra de la Meinau (design v1 retenu : moustache, sans barbe). Executer dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\ultra.py").read())
# ou en arriere-plan : blender -b --factory-startup --python tools/blender/ultra.py
# Produit : assets/models/ultra.glb + planche de presentation tools/blender/out/ultra_*.png
# Style toon (02/12/2026) : grosse tete (~1/3 de la hauteur), membres courts et epais, grandes mains et baskets,
# formes arrondies ; meme identite (veste en jean noire, sweat gris, casquette + losange RCS, lunettes de soleil,
# moustache, echarpe en satin bleu et blanc, jean retrousse, baskets blanches). Hauteur totale ~2,25.
import importlib, sys, os, math
sys.path.insert(0, r"C:\Users\mbarbe\dev\Stras3000\tools")
import s3k_lib
importlib.reload(s3k_lib)
from s3k_lib import *

ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
SHEET_DIR = os.path.join(ROOT3, "tools", "blender", "out")
MODEL_DIR = os.path.join(ROOT3, "assets", "models")
os.makedirs(SHEET_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

# motif : echarpe en satin bleu / blanc (le reste en aplats, plus lisible en toon)
s3k_lib.PATTERNS['satin_bw'] = s3k_lib._pattern_stripes('#1f5fd0', '#f6f8ff', w=4, vertical=False)

C = dict(skin='#f2b98f', skin_d='#e09c76', denim='#262a3e', denim_l='#3c4262', stitch='#7a82a8', jeans='#3f67b8',
         hem='#5b83cf', hood='#9ca2b2', hood_d='#7c8294', cap='#1d2b5e', shoe='#fbfbf4', sole='#e2b878',
         glass='#141424', lens='#2d4486', mustache='#4e2e1c', hair='#3a2416', silver='#d0d4e0', blue='#1f5fd0')

HIP_H = 0.78  # hauteur du bassin (reprise dans TUNING.arc.back.torsoZ)


def build_ultra(b):
    J = {}
    root = b.piv('root')
    thigh, shin = 0.3, 0.28
    pel = b.piv('pelvis', (0, 0, HIP_H), root)
    tor = b.piv('torso', (0, 0, 0), pel)
    J.update(root=root, pelvis=pel, torso=tor, _hip_h=HIP_H)
    b.part('rbox', (0.36, 0.52, 0.22), (0, 0, -0.04), C['jeans'], pel)                     # bassin (jean)
    tw_x, tw_y, th = 0.46, 0.52, 0.6
    for side, far in (('N', False), ('F', True)):
        sg = 1 if far else -1
        h = b.piv('hip' + side, (0, sg * 0.13, 0), pel)
        b.part('rbox', (0.27, 0.27, thigh + 0.08), (0, 0, -thigh / 2), C['jeans'], h)
        k = b.piv('knee' + side, (0, 0, -thigh), h)
        b.part('rbox', (0.25, 0.25, shin + 0.04), (0, 0, -shin / 2), C['jeans'], k)
        b.part('rbox', (0.3, 0.3, 0.1), (0, 0, -shin + 0.07), C['hem'], k)                  # ourlet retrousse
        ft = b.piv('foot' + side, (0, 0, -shin), k)
        b.part('rbox', (0.5, 0.32, 0.19), (0.08, 0, -0.1), C['shoe'], ft, r2=0.42)          # grosse basket
        b.part('rbox', (0.53, 0.34, 0.07), (0.08, 0, -0.18), C['sole'], ft, r2=0.4)         # semelle gomme
        b.part('rbox', (0.26, 0.02, 0.07), (0.06, sg * 0.165, -0.1), C['blue'], ft, r2=0.4)  # bande bleue
        b.part('rbox', (0.16, 0.2, 0.05), (0.2, 0, -0.01), '#e8e8f0', ft, r2=0.45)          # languette
        J.update({'hip' + side: h, 'knee' + side: k, 'foot' + side: ft})
        # bras : courts et epais, grosses mains en moufle
        s = b.piv('sh' + side, (0, sg * (tw_y / 2 + 0.11), th - 0.12), tor)
        b.part('rbox', (0.23, 0.23, 0.3), (0, 0, -0.13), C['denim'], s)
        e = b.piv('el' + side, (0, 0, -0.26), s)
        b.part('rbox', (0.21, 0.21, 0.24), (0, 0, -0.1), C['denim'], e)
        b.part('rbox', (0.23, 0.23, 0.07), (0, 0, -0.22), C['hood'], e)                     # poignet du sweat
        hd = b.piv('hand' + side, (0, 0, -0.26), e)
        b.part('sph', (0.24, 0.22, 0.25), (0.02, 0, -0.07), C['skin'], hd)                  # main
        b.part('sph', (0.1, 0.09, 0.12), (0.09, -sg * 0.09, -0.02), C['skin'], hd)          # pouce
        J.update({'sh' + side: s, 'el' + side: e, 'hand' + side: hd})
    # torse : sweat gris sous la veste en jean noire ouverte, epaules larges
    b.part('rbox', (tw_x - 0.04, tw_y - 0.06, th - 0.04), (0, 0, th / 2), C['hood'], tor)
    for sg in (-1, 1):  # pans de la veste
        b.part('rbox', (tw_x, 0.22, th), (0, sg * 0.17, th / 2), C['denim'], tor)
        b.part('box', (0.02, 0.014, th - 0.16), (tw_x / 2 + 0.002, sg * 0.075, th / 2), C['stitch'], tor)  # surpiqure
        b.part('rbox', (0.05, 0.15, 0.13), (tw_x / 2 + 0.005, sg * 0.17, th - 0.22), C['denim_l'], tor)    # poche poitrine
        b.part('sph', (0.045, 0.045, 0.045), (tw_x / 2 + 0.035, sg * 0.17, th - 0.17), C['silver'], tor)
    b.part('rbox', (tw_x + 0.06, tw_y + 0.2, 0.2), (0, 0, th - 0.12), C['denim'], tor, r2=0.45)  # epaules
    b.part('rbox', (tw_x + 0.03, tw_y + 0.03, 0.1), (0, 0, 0.05), C['denim_l'], tor)            # ceinture de veste
    b.part('rbox', (0.24, 0.42, 0.22), (-0.22, 0, th - 0.02), C['hood_d'], tor)                  # capuche dans le dos
    for dy in (-0.035, 0.035):                                                                   # cordons
        b.part('rbox', (0.035, 0.035, 0.2), (tw_x / 2 - 0.005, dy, th - 0.22), '#eceef4', tor)
    # echarpe en satin bleu et blanc : tour de cou epais + deux pans qui tombent devant
    b.part('cyl', (0.56, 0.6, 0.18), (0, 0, th + 0.02), 'tex:satin_bw', tor, seg=14)
    for sg, ln in ((-1, 0.5), (1, 0.4)):
        pan = b.piv('scarf' + ('N' if sg < 0 else 'F'), (0.22, sg * 0.11, th), tor)
        pan.rotation_euler = (math.radians(sg * 6), math.radians(-14), 0)
        b.part('rbox', (0.07, 0.18, ln), (0, 0, -ln / 2), 'tex:satin_bw', pan, r2=0.3)
        for i in range(3):  # franges
            b.part('rbox', (0.03, 0.04, 0.08), (0, -0.055 + i * 0.055, -ln - 0.03), '#f6f8ff', pan, r2=0.4)
    # tete : grosse, ronde ; gros nez, moustache epaisse, lunettes de soleil, sourcils decides
    head = b.piv('head', (0, 0, th + 0.06), tor)
    J['head'] = head
    hc, hr = (0.02, 0, 0.3), (0.33, 0.31, 0.32)
    b.part('sph', (hr[0] * 2, hr[1] * 2, hr[2] * 2), hc, C['skin'], head, seg=16)
    b.part('sph', (0.58, 0.56, 0.36), (0.05, 0, 0.17), C['skin'], head, seg=16)                 # joues / machoire
    b.part('sph', (0.17, 0.14, 0.15), (0.38, 0, 0.25), C['skin_d'], head, seg=12)               # nez
    for sg in (-1, 1):
        b.part('sph', (0.1, 0.07, 0.15), (0.0, sg * 0.32, 0.29), C['skin_d'], head)               # oreilles
        mu = b.piv('fx_moustache', (0.35, sg * 0.085, 0.165), head)
        mu.rotation_euler = (math.radians(sg * 14), 0, math.radians(sg * 18))
        b.part('rbox', (0.09, 0.17, 0.08), (0, 0, 0), C['mustache'], mu, r2=0.48)                # moustache (2 lobes)
        lens = b.piv('fx_lens', (0.335, sg * 0.125, 0.37), head)
        lens.rotation_euler = (0, 0, math.radians(sg * 16))
        b.part('rbox', (0.06, 0.21, 0.15), (0, 0, 0), C['glass'], lens, r2=0.45)                 # verre (monture)
        b.part('rbox', (0.03, 0.17, 0.11), (0.02, 0, 0), C['lens'], lens, r2=0.45)
        b.part('box', (0.02, 0.07, 0.025), (0.037, -0.03, 0.03), '#ffffff', lens, rot=(-25, 0, 0))  # reflet
        b.part('box', (0.3, 0.025, 0.03), (0.17, sg * 0.31, 0.4), C['glass'], head)                # branches
        toon_brow(b, head, (0.33, sg * 0.13, 0.5), w=0.17, yaw=sg * 16, tilt=sg * 12, col=C['hair'], t=0.045)
        b.part('rbox', (0.08, 0.06, 0.16), (0.08, sg * 0.3, 0.42), C['hair'], head)               # pattes
    b.part('box', (0.06, 0.08, 0.04), (0.35, 0, 0.38), C['glass'], head)                            # pont des lunettes
    b.part('rbox', (0.03, 0.11, 0.03), (0.355, -0.02, 0.095), '#8a3a2a', head, r2=0.45)            # sourire en coin
    b.part('sph', (0.6, 0.62, 0.3), (-0.08, 0, 0.42), C['hair'], head)                              # cheveux sous la casquette
    # casquette bleu nuit, visiere vers l'avant, losange RCS
    cap = b.piv('cap', (0, 0, 0.5), head)
    b.part('sph', (0.7, 0.66, 0.44), (0, 0, 0.04), C['cap'], cap, seg=16)
    b.part('cyl', (0.69, 0.65, 0.1), (0, 0, -0.03), C['cap'], cap, seg=16)
    b.part('rbox', (0.38, 0.5, 0.05), (0.38, 0, -0.06), C['cap'], cap, rot=(0, -9, 0), r2=0.4)  # visiere
    b.part('sph', (0.08, 0.08, 0.05), (0, 0, 0.26), C['cap'], cap)                               # bouton
    rcs_badge(b, cap, loc=(0.352, 0, 0.06), k=1.25)                                              # losange RCS
    return J


LOGO = os.path.join(ROOT3, "assets", "textures", "rcs_logo.png")


def rcs_badge(b, parent, loc=(0.245, 0, 0.05), k=1.0):
    """Ecusson en losange sur le devant de la casquette, texture = logo fourni par Maxime."""
    img = bpy.data.images.get("rcs_logo.png") or bpy.data.images.load(LOGO)
    img.pack()
    m = bpy.data.materials.get("S3K_rcs_logo") or bpy.data.materials.new("S3K_rcs_logo")
    m.use_nodes = True
    nt = m.node_tree
    bsdf = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]
    tex = next((n for n in nt.nodes if n.type == 'TEX_IMAGE'), None) or nt.nodes.new('ShaderNodeTexImage')
    tex.image = img
    nt.links.new(tex.outputs[0], bsdf.inputs[0])
    nt.nodes.active = tex
    # losange : sommets du logo dans l'image (350x501 px) -> UV
    W_, H_ = 350.0, 501.0
    pts = [(175, 3), (3, 247), (175, 498), (347, 247)]  # ordre choisi pour une normale vers +X
    hgt, wid = 0.2 * k, 0.14 * k
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new()
    vs = []
    for px, py in pts:
        y = (px / W_ - 0.5) * wid * (W_ / 344.0)   # largeur du losange
        z = (0.5 - py / H_) * hgt * (H_ / 495.0)
        vs.append(bm.verts.new((0, y, z)))        # vu de face (+X), +Y est a droite de l'ecran
    f = bm.faces.new(vs)
    kw, kh = wid * (W_ / 344.0), hgt * (H_ / 495.0)
    for l in f.loops:  # UV deduits de la position (independant de l'ordre des boucles)
        l[uvl].uv = (0.5 + l.vert.co.y / kw, 0.5 + l.vert.co.z / kh)
    me = bpy.data.meshes.new("rcs_badge")
    bm.to_mesh(me)
    bm.free()
    if me.polygons[0].normal.x < 0:
        me.flip_normals()
    me.materials.append(m)
    o = bpy.data.objects.new("rcs_badge", me)
    b.sc.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    o.rotation_euler = (0, math.radians(-22), 0)
    return o


GUARD = dict(shN=25, elN=70, shF=30, elF=60, hipN=8, kneeN=-8, hipF=-8, kneeF=-4, torso=4)


def render_views(sc, J, name, views, frame=420, ppu=160, pose=None):
    paths = []
    apply_pose(J, pose if pose is not None else {}, GUARD if pose is None else None)
    for label, yaw in views:
        for o in [o for o in sc.collection.objects if o.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        sprite_camera(sc, frame, 1.12, yaw=yaw, ppu=ppu)
        p = os.path.join(SHEET_DIR, "%s_%s.png" % (name, label))
        render_to(sc, p)
        paths.append(p)
    return paths


sc = setup_scene("S3K_Ultra", 420, 420, style='funk')
b = B(sc)
J = build_ultra(b)
out = render_views(sc, J, 'ultra', [('face', 90), ('trois_quarts', 45), ('profil', 0), ('dos', 270)])
out += render_views(sc, J, 'ultra_coup', [('pose', 35)], pose=dict(GUARD, shN=95, elN=5, torso=14, hipN=20, hipF=-22, shF=40, elF=90))
out += render_views(sc, J, 'ultra_chant', [('pose', 55)], pose=dict(shN=170, elN=10, shF=150, elF=30, head=-14, torso=-6))
# export du modele pour le jeu (pose neutre)
apply_pose(J, {})
export_glb(sc, os.path.join(MODEL_DIR, "ultra.glb"))
result = {"renders": out}
