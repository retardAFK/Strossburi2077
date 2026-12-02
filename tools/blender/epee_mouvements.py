# L'épée-écharpe : planche des MOUVEMENTS (proposition, à valider par Maxime), avec la variante A par défaut
# (S3K_VAR=B ou C pour une autre). Chaque coup en 3 temps (armé, impact, fin), la traînée bleu et blanc dessine le geste :
#   combo 1 taille (de droite à gauche), 2 revers, 3 coup vertical (gros dégâts, onde au sol) ;
#   attaque chargée : maintenir {attack} = lame levée qui brille, relâcher = tourbillon (touche tout autour) ;
#   rangée dans le dos quand un autre objet est en main ; transformation (la « phase ») en 4 temps.
# Poses : mêmes angles que systems/Animator.js (avant / arrière), plus 3 rotations nouvelles à ajouter au moteur :
#   tw (buste qui pivote, axe vertical), swN (bras qui balaie à l'horizontale), yaw (tout le corps, tourbillon).
#   planche : blender -b --factory-startup --python tools/blender/epee_mouvements.py → tools/blender/out/epee_mvt_*.png
import os, sys, math
import bpy
from mathutils import Vector
ROOT3 = r"C:\Users\mbarbe\dev\Stras3000"
_src = open(os.path.join(ROOT3, 'tools', 'blender', 'epee_echarpe.py'), encoding='utf-8').read().split('\nif __name__')[0]
exec(compile(_src, 'epee_echarpe.py', 'exec'))
VAR = os.environ.get('S3K_VAR', 'A')
LIGHT, PALE = '#9cbcff', '#ffffff'


def trail(b, p, a0, a1, r=1.5, z=1.25, w0=0.05, w1=0.34, vertical=False, cx=0.0, n=16):
    """Traînée du coup : ruban en arc, fin au départ, large à l'impact. Horizontal (autour du corps) ou vertical (devant)."""
    for i in range(n):
        k, a = (i + 0.5) / n, math.radians(a0 + (a1 - a0) * (i + 0.5) / n)
        seg = abs(math.radians(a1 - a0)) * r / n + 0.02
        w, col = w0 + (w1 - w0) * k, (LIGHT, PALE)[(i // 2) % 2]
        if vertical:
            b.part('box', (seg, 0.03, w), (cx + r * math.cos(a), -0.35, 1.45 + r * math.sin(a)), col, p, rot=(0, -math.degrees(a) - 90, 0))
        else:
            b.part('box', (seg, w, 0.03), (r * math.cos(a), r * math.sin(a), z), col, p, rot=(0, 0, math.degrees(a) + 90))


def sparkles(b, p, pts):
    for x, y, z in pts:
        b.part('sph', (0.09, 0.09, 0.09), (x, y, z), PALE, p)
        b.part('box', (0.26, 0.02, 0.03), (x, y, z), LIGHT, p); b.part('box', (0.03, 0.02, 0.26), (x, y, z), LIGHT, p)


def ring(b, p, r=1.3, n=20, cx=1.0, col=PALE):
    for i in range(n):
        a = 2 * math.pi * i / n
        b.part('box', (r * 2 * math.pi / n, 0.12, 0.03), (cx + r * math.cos(a), r * math.sin(a), 0.03), col, p, rot=(0, 0, math.degrees(a) + 90))


def set_pose(J, q, sc=None):
    apply_pose(J, q)
    J['torso'].rotation_euler.z = math.radians(q.get('tw', 0))                    # buste qui pivote
    for s in 'NF':
        J['sh' + s].rotation_euler.z = math.radians(q.get('sw' + s, 0))           # balayage horizontal du bras
        J['sh' + s].rotation_euler.x = math.radians(q.get('ab' + s, 0))           # bras écarté sur le côté (V)
    J['root'].rotation_euler.z = math.radians(q.get('yaw', 0))
    if sc:
        sc.view_layers[0].update()


G = dict(hipN=14, kneeN=-14, hipF=-14, kneeF=-8)                                  # jambes fléchies, pied avant
FRAMES = [
    # nom, pose, effet : ('h' a0 a1 [z]) traînée horizontale, ('v' a0 a1) verticale, 'spark', 'ring', 'spin', 'dos'
    ('garde', dict(G, shN=25, elN=70, swN=-15, shF=30, elF=60, torso=6), None),
    ('c1_arme', dict(G, shN=80, elN=20, swN=-75, tw=-40, shF=20, elF=70, torso=8, roll=-90), None),
    ('c1_impact', dict(G, shN=88, elN=0, swN=10, tw=10, shF=25, elF=70, torso=14, roll=-90), ('h', -110, 20)),
    ('c1_fin', dict(G, shN=88, elN=0, swN=60, tw=35, shF=10, elF=80, torso=12, roll=-90), ('h', -110, 70)),
    ('c2_impact', dict(G, shN=88, elN=0, swN=0, tw=0, shF=30, elF=60, torso=12, roll=90), ('h', 90, -30, 1.45)),
    ('c2_fin', dict(G, shN=85, elN=0, swN=-80, tw=-40, shF=40, elF=50, torso=10, roll=90), ('h', 90, -100, 1.45)),
    ('c3_arme', dict(G, shN=175, elN=30, shF=150, elF=40, torso=-10, head=-10), None),
    ('c3_impact', dict(G, hipN=40, kneeN=-50, shN=60, elN=0, shF=55, elF=10, torso=30, head=10), ('v', 110, -35)),
    ('c3_onde', dict(G, hipN=45, kneeN=-60, shN=40, elN=0, shF=40, elF=20, torso=38, head=12), ('ring',)),
    ('charge', dict(G, hipN=25, kneeN=-35, shN=35, elN=5, swN=-85, tw=-50, shF=40, elF=70, torso=10, roll=90), ('spark',)),
    ('tourbillon', dict(G, shN=90, elN=0, swN=-10, shF=60, elF=40, torso=4, yaw=140, roll=90), ('spin',)),
    ('dos', dict(shN=-10, elN=10, shF=10, elF=15, torso=4), ('dos',)),
]
TRANSFO = [  # la « phase » : l'écharpe levée à deux mains se tend, s'enroule, devient l'épée
    ('t1_levee', dict(shN=100, abN=-35, elN=0, shF=100, abF=35, elF=0, head=-6, torso=-4), 'band'),
    ('t2_tendue', dict(shN=160, abN=-25, elN=0, shF=10, elF=30, head=-18, torso=-6), 'vert'),
    ('t3_spirale', dict(shN=160, abN=-25, elN=0, shF=10, elF=30, head=-18, torso=-6), 'spiral'),
    ('t4_epee', dict(G, shN=160, abN=-25, elN=0, shF=30, elF=100, head=-12, torso=-6, roll=60), 'sword'),
]


def render(name, q, fx, frame=440, ppu=100, yaw=35):
    sc = scene('S3K_mvt_' + name, frame, frame)
    J = ultra(sc); b = B(sc)
    fxp = b.piv('fx')
    if fx in ('band', 'vert', 'spiral'):                                       # l'écharpe avant d'être une épée
        set_pose(J, q, sc)
        hn, hf = J['handN'].matrix_world.translation.copy(), J['handF'].matrix_world.translation.copy()
        if fx == 'band':                                                       # tendue devant lui, à deux mains (le geste du chant)
            n = 11
            for i in range(n):
                c = hn.lerp(hf, (i + 0.5) / n)
                b.part('rbox', (0.05, (hf - hn).length / n + 0.01, 0.2), (c.x, c.y, c.z + 0.04), (BLUE, WHITE)[i % 2], fxp, r2=0.3)
            for h in (hn, hf):                                                 # les franges pendent des poings
                franges(b, b.piv('fr', (h.x, h.y, h.z), fxp), -0.02, 4, WHITE, 0.18)
        else:                                                                  # raidie à la verticale (puis en spirale)
            for i in range(9):
                a = i * 0.8 if fx == 'spiral' else 0
                b.part('rbox', (0.15, 0.05, 0.15), (hn.x + 0.1 * math.cos(a), hn.y + 0.1 * math.sin(a), hn.z + 0.12 + i * 0.15),
                       (BLUE, WHITE)[i % 2], fxp, rot=(0, 0, math.degrees(a)), r2=0.3)
            if fx == 'spiral':                                                 # ruban de lumière qui s'enroule autour
                for i in range(22):
                    a, z = i * 0.55, hn.z + 0.05 + i * 0.07
                    b.part('box', (0.12, 0.04, 0.05), (hn.x + 0.32 * math.cos(a), hn.y + 0.32 * math.sin(a), z), (LIGHT, PALE)[i % 2], fxp,
                           rot=(0, 0, math.degrees(a) + 90))
                ring(b, fxp, r=0.9, cx=0, col=LIGHT)
            sparkles(b, fxp, [(hn.x + 0.35, hn.y, hn.z + 0.8), (hn.x - 0.3, hn.y, hn.z + 1.1), (hn.x, hn.y - 0.35, hn.z + 1.45)])
    else:
        e = en_main(b, J, VAR)
        e.rotation_euler.z = math.radians(q.get('roll', 0))                    # poignet : lame à plat
        if isinstance(fx, tuple) and fx[0] == 'dos':                                              # rangée dans le dos, en diagonale
            e.parent = J['torso']; e.location = (-0.33, 0.05, 0.75); e.rotation_euler = (math.radians(35), math.radians(180), 0)
    set_pose(J, q, sc)
    if fx == 'sword':                                                          # l'épée brandie, qui brille
        tip = next(c for c in e.children_recursive if c.name.startswith('tip')).matrix_world.translation
        sparkles(b, fxp, [(tip.x + 0.3, tip.y, tip.z + 0.1), (tip.x - 0.3, tip.y - 0.1, tip.z - 0.35), (tip.x, tip.y - 0.3, tip.z + 0.4)])
        ring(b, fxp, r=0.9, cx=0, col=PALE); ring(b, fxp, r=1.25, cx=0, col=LIGHT)
    k = fx[0] if isinstance(fx, tuple) else None
    if k == 'h':
        trail(b, fxp, fx[1], fx[2], z=fx[3] if len(fx) > 3 else 1.25)
    elif k == 'v':
        trail(b, fxp, fx[1], fx[2], r=1.35, vertical=True, cx=0.15)
    elif k == 'ring':
        ring(b, fxp)
    elif k == 'spin':
        trail(b, fxp, 0, 330, r=1.6, z=1.2, w0=0.08, w1=0.3, n=30)
    elif k == 'spark':                                                         # la lame brille pendant la charge
        tip = next(c for c in e.children_recursive if c.name.startswith('tip')).matrix_world.translation
        sparkles(b, fxp, [(tip.x + 0.2, tip.y, tip.z + 0.35), (tip.x - 0.4, tip.y - 0.2, tip.z + 0.2), (tip.x * 0.6, tip.y * 0.6, tip.z + 0.45)])
    cam_d = bpy.data.cameras.new('cam'); cam_d.type = 'ORTHO'; cam_d.ortho_scale = frame / ppu   # caméra plus haute
    cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam)
    tr = fx in ('band', 'vert', 'spiral', 'sword')                             # transformation : caméra plus basse, cadrée plus haut
    cam.rotation_euler = (math.radians(68 if tr else 52), 0, math.radians(yaw))
    d = Vector((0, 0, -1)); d.rotate(cam.rotation_euler); cam.location = Vector((0.2, 0, 1.75 if tr else 1.3)) - d * 40; sc.camera = cam
    p = os.path.join(SHEET_DIR, f'epee_mvt_{name}.png'); render_to(sc, p)
    return p


renders = [render(n, q, fx) for n, q, fx in FRAMES] + [render(n, q, fx, yaw=60) for n, q, fx in TRANSFO]
print({'renders': renders})
