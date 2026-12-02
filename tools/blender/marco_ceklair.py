# Validé par Maxime le 21/11/2026 (« parfait » + têtes des agents habillées). Style toon (02/12/2026) : même identité.
# Boss niveau 4 (Place Kléber 2026) : Marco CeKlair, le PDG en Père Noël. Nom parodique autorisé par Maxime
# (CLAUDE.md §3) ; visage, physique et caractère 100 % inventés. Exécuter dans Blender :
#   exec(open(r"C:\Users\mbarbe\dev\Stras3000\tools\blender\marco_ceklair.py", encoding="utf-8").read())
# Étape VALIDATION : planche tools/blender/out/marco_*.png
# Choix de Maxime (21/11/2026) : Père Noël corporate cyborg EN NOIR ; traîneau tiré par des agents de sécu
# en gilet fluo (remplace les drones) ;
# cadeaux piégés = interdictions de stade + billets hors de prix ; slogan répété « de manière débile, en mode
# lavage de cerveau » (écran holo `slogan`, texte dans texts.fr.js).
# Déplacement cohérent : tout l'attelage avance vers +X AU SOL (traîneau sur patins, agents qui courent devant,
# cordes tendues) ; la hotte-réacteur ne sert qu'à des à-coups de vitesse (boost), pas à voler.
# Toon : gros ventre rond, tête ronde mi-chair mi-métal, grande barbe en boules ; agents de l'attelage = même tête que
# les agents de agents_kleber.py (agent_head, reprise de ce script).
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
_AK = {'__name__': 'agents_kleber_defs'}  # définitions seulement (pas de rendu), comme decor_kit.py
exec(open(os.path.join(ROOT3, "tools", "blender", "agents_kleber.py"), encoding="utf-8").read().split('\ndef scene(')[0], _AK)
agent_head, vest = _AK['agent_head'], _AK['vest']
RED, RED_D, WHITE, GOLD, STEEL, CYAN, SKIN = '#e0283a', '#a8182a', '#fbf8f0', '#ffc23a', '#a8b2c8', '#38f2ff', '#f0b48e'
SUIT, SUIT_L, FLUO, DARK = '#24263a', '#34374f', '#d8ff1a', '#23263a'  # Père Noël en NOIR (bleu nuit, pas de noir pur)


def santa(b, parent):
    """Le PDG Père Noël, mi-homme mi-machine, assis : gros ventre noir à fourrure blanche et logo doré, barbe,
    bonnet noir, œil-scanner, bras robot avec télécommande, bras ganté qui distribue, hotte-réacteur dans le dos."""
    p = b.piv('santa', (0, 0, 0), parent)
    for sg in (-1, 1):                                                                           # jambes assises + bottes
        b.part('rbox', (0.46, 0.24, 0.22), (0.2, sg * 0.17, 0.1), SUIT, p)
        b.part('rbox', (0.3, 0.26, 0.24), (0.48, sg * 0.18, 0.02), '#2c2f44', p, r2=0.42)
    b.part('sph', (0.8, 0.84, 0.76), (0.04, 0, 0.42), SUIT, p, seg=16)                          # ventre
    b.part('sph', (0.14, 0.18, 0.7), (0.4, 0, 0.42), WHITE, p, seg=12)                          # fourrure du milieu
    b.part('cyl', (0.84, 0.88, 0.12), (0.03, 0, 0.1), WHITE, p, seg=16)                          # bas de veste en fourrure
    b.part('cyl', (0.82, 0.86, 0.12), (0.03, 0, 0.26), '#2a2232', p, seg=16)                     # ceinture
    b.part('rbox', (0.07, 0.22, 0.17), (0.44, 0, 0.26), GOLD, p, r2=0.35)                        # boucle
    b.part('rbox', (0.03, 0.12, 0.09), (0.47, 0, 0.26), '#2a2232', p, r2=0.3)
    logo = b.piv('fx_logo', (0.33, -0.22, 0.56), p)                                              # logo corporate « BC »
    logo.rotation_euler = (0, math.radians(-20), math.radians(-34))
    b.part('rbox', (0.04, 0.17, 0.17), (0, 0, 0), GOLD, logo, r2=0.3)
    b.part('box', (0.02, 0.1, 0.04), (0.022, 0, 0.02), RED_D, logo)
    b.part('box', (0.02, 0.1, 0.03), (0.022, 0, -0.035), RED_D, logo)
    # bras humain (côté F) : manche noire, revers en fourrure, gant blanc qui distribue
    b.part('sph', (0.3, 0.3, 0.3), (-0.02, 0.4, 0.62), SUIT, p)
    b.part('rbox', (0.24, 0.24, 0.44), (0.1, 0.46, 0.44), SUIT, p, rot=(0, -40, 0))
    b.part('cyl', (0.27, 0.27, 0.1), (0.24, 0.47, 0.3), WHITE, p, rot=(0, -40, 0), seg=12)
    b.part('sph', (0.24, 0.22, 0.24), (0.34, 0.48, 0.22), WHITE, p)
    b.part('sph', (0.1, 0.09, 0.12), (0.4, 0.4, 0.27), WHITE, p)                                 # pouce
    # bras robot (côté N) : épaule acier, vérins, pince qui tient la télécommande
    b.part('sph', (0.28, 0.28, 0.28), (-0.02, -0.4, 0.62), STEEL, p)
    b.part('rbox', (0.15, 0.15, 0.46), (0.1, -0.46, 0.44), STEEL, p, rot=(0, -40, 0))
    b.part('cyl', (0.07, 0.07, 0.42), (0.1, -0.55, 0.46), '#5a6276', p, rot=(0, -40, 0), seg=8)
    b.part('sph', (0.14, 0.14, 0.14), (0.24, -0.47, 0.3), '#5a6276', p)                          # coude
    b.part('rbox', (0.2, 0.12, 0.26), (0.38, -0.45, 0.24), '#2a2232', p, r2=0.35)                # télécommande
    b.part('sph', (0.07, 0.07, 0.07), (0.45, -0.45, 0.32), RED, p)
    b.part('rbox', (0.04, 0.08, 0.06), (0.48, -0.45, 0.22), CYAN, p, r2=0.3)
    # tête : ronde, gros nez rouge, barbe en boules ; moitié chair (F, œil + sourcil) / moitié métal (N, scanner cyan)
    h = b.piv('head', (0.05, 0, 0.74), p)
    hc, hr = (0.0, 0, 0.27), (0.27, 0.27, 0.27)
    b.part('sph', (0.54, 0.54, 0.54), hc, SKIN, h, seg=16)
    b.part('sph', (0.5, 0.28, 0.38), (0.0, -0.13, 0.36), STEEL, h, seg=16)                        # moitié métal
    b.part('rbox', (0.05, 0.03, 0.2), (0.25, -0.004, 0.38), '#5a6276', h, r2=0.4)               # jointure
    b.part('cyl', (0.15, 0.15, 0.05), (0.25, -0.12, 0.33), '#2a2232', h, rot=(0, 80, 0), seg=12)
    b.part('cyl', (0.11, 0.11, 0.05), (0.27, -0.12, 0.33), CYAN, h, rot=(0, 80, 0), seg=12)      # œil-scanner cyan
    for z in (0.2, 0.44):
        b.part('sph', (0.035, 0.035, 0.035), (0.22, -0.2, z), '#e8ecf4', h)                       # rivets
    toon_eye(b, h, on_ellipsoid(hc, hr, 24, 12, 0.02), w=0.11, h=0.14, yaw=24, look=(-0.4, 0))
    toon_brow(b, h, on_ellipsoid(hc, hr, 24, 32, -0.01), w=0.13, yaw=24, tilt=-12, col=WHITE, t=0.05)
    b.part('sph', (0.44, 0.5, 0.34), (0.1, 0, 0.06), WHITE, h, seg=14)                           # barbe
    for sg in (-1, 1):
        b.part('sph', (0.22, 0.22, 0.24), (0.14, sg * 0.18, 0.0), WHITE, h)                         # boules de barbe
        mu = b.piv('fx_moustache', (0.28, sg * 0.08, 0.17), h)
        mu.rotation_euler = (math.radians(sg * 16), 0, math.radians(sg * 18))
        b.part('rbox', (0.1, 0.17, 0.09), (0, 0, 0), WHITE, mu, r2=0.48)                           # moustache
    b.part('sph', (0.24, 0.24, 0.16), (0.12, 0, -0.1), WHITE, h)                                  # pointe de barbe
    b.part('rbox', (0.04, 0.17, 0.06), (0.3, 0, 0.1), '#b8404a', h, r2=0.45)                       # sourire forcé
    b.part('rbox', (0.03, 0.13, 0.025), (0.318, 0, 0.115), WHITE, h, r2=0.3)                       # dents
    b.part('sph', (0.15, 0.14, 0.13), (0.29, 0.0, 0.24), '#e87e70', h, seg=12)                     # gros nez rouge
    b.part('rbox', (0.03, 0.03, 0.26), (-0.02, -0.27, 0.16), CYAN, h, rot=(10, 0, 0), r2=0.4)      # câble
    bon = b.piv('fx_bonnet', (-0.02, 0, 0.46), h)                                                  # bonnet NOIR, fourrure blanche
    bon.rotation_euler = (0, math.radians(-28), 0)
    b.part('cone', (0.54, 0.52, 0.48), (0, 0, 0.18), SUIT, bon, seg=14)
    b.part('cyl', (0.6, 0.58, 0.13), (0, 0, -0.02), WHITE, bon, seg=16)
    b.part('sph', (0.15, 0.15, 0.15), (0, 0, 0.43), WHITE, bon)                                    # pompon
    # hotte-réacteur : sac de cadeaux ficelé sur deux tuyères
    hotte = b.piv('hotte', (-0.42, 0, 0.5), p)
    b.part('sph', (0.42, 0.62, 0.66), (0, 0, 0.08), '#8a5a32', hotte, seg=14)
    b.part('cyl', (0.3, 0.4, 0.07), (0.02, 0, 0.36), '#6a4224', hotte, seg=12)                     # lien du sac
    b.part('sph', (0.16, 0.2, 0.12), (0.02, 0, 0.44), '#8a5a32', hotte)
    for y in (-0.17, 0.17):
        b.part('cyl', (0.16, 0.16, 0.26), (-0.12, y, -0.33), STEEL, hotte, seg=12)
        b.part('cyl', (0.19, 0.19, 0.06), (-0.12, y, -0.46), '#5a6276', hotte, seg=12)
        b.part('cone', (0.15, 0.15, 0.2), (-0.12, y, -0.58), '#ff8a1a', hotte, rot=(180, 0, 0), seg=10)
    return p


def gift(b, parent, kind, loc, k=1.0):
    """Cadeaux piégés : interdiction de stade (paquet blanc, panneau sens interdit) / billet hors de prix (doré, $ vert)."""
    g = b.piv('gift_' + kind, loc, parent)
    g.scale = (k, k, k)
    dx, dy, dz, col = (0.27, 0.27, 0.25, WHITE) if kind == 'interdiction' else (0.31, 0.18, 0.2, GOLD)
    b.part('rbox', (dx, dy, dz), (0, 0, -0.025), col, g, r2=0.22)
    b.part('rbox', (dx + 0.012, 0.06, dz + 0.012), (0, 0, -0.025), RED, g, r2=0.3)             # ruban en croix
    b.part('rbox', (0.06, dy + 0.012, dz + 0.012), (0, 0, -0.025), RED, g, r2=0.3)
    for sg in (-1, 1):                                                                           # nœud
        b.part('sph', (0.07, 0.09, 0.07), (0, sg * 0.05, dz / 2 - 0.005), RED, g, rot=(sg * 30, 0, 0))
    b.part('sph', (0.05, 0.05, 0.05), (0, 0, dz / 2 - 0.01), RED_D, g)
    f = dx / 2 + 0.008
    if kind == 'interdiction':                                                                   # sens interdit
        b.part('cyl', (0.2, 0.2, 0.03), (f, 0, -0.025), RED, g, rot=(0, 90, 0), seg=16)
        b.part('rbox', (0.02, 0.13, 0.04), (f + 0.017, 0, -0.025), WHITE, g, r2=0.3)
    else:                                                                                        # « $ » vert
        for z in (0.045, -0.025, -0.095):
            b.part('rbox', (0.02, 0.1, 0.028), (f + 0.004, 0, z), '#1fa84a', g, r2=0.3)
        b.part('rbox', (0.02, 0.028, 0.06), (f + 0.004, -0.036, 0.01), '#1fa84a', g, r2=0.3)
        b.part('rbox', (0.02, 0.028, 0.06), (f + 0.004, 0.036, -0.06), '#1fa84a', g, r2=0.3)
        b.part('box', (0.02, 0.016, 0.2), (f + 0.002, 0, -0.025), '#1fa84a', g)
    return g


def agent(b, parent, loc, stride=0.0):
    """Agent de sécurité en gilet fluo qui TIRE le traîneau en courant vers +X (sens de déplacement).
    Penché dans l'effort, jambes sur pivots (hipN/hipF) pour l'animation de course, bras tendus en arrière
    sur la corde ; `stride` décale la pose (−1..1) pour que les 4 agents ne courent pas tous en même temps."""
    d = b.piv('agent', loc, parent)
    d.scale = (0.95, 0.95, 0.95)
    body = b.piv('lean', (0, 0, 0.64), d)
    body.rotation_euler = (0, math.radians(10), 0)                                           # penché dans l'effort
    for side, y, sg in (('N', -0.12, 1), ('F', 0.12, -1)):
        hp = b.piv('hip' + side, (0, y, 0.64), d)
        hp.rotation_euler = (0, math.radians(25 * sg * (1 if stride >= 0 else -1)), 0)      # foulée alternée
        b.part('rbox', (0.22, 0.22, 0.5), (0, 0, -0.24), DARK, hp)
        b.part('rbox', (0.4, 0.26, 0.16), (0.07, 0, -0.56), '#2c2f44', hp, r2=0.42)          # godillot vers l'avant
    b.part('rbox', (0.34, 0.46, 0.2), (0, 0, -0.03), DARK, body)                              # bassin
    vest(b, body, w=0.52, d=0.4)
    hd = b.piv('head', (0.02, 0, 0.6), body)
    hd.rotation_euler = (0, math.radians(-10), 0)                                             # regard droit devant
    agent_head(b, hd)                                                                         # même tête que agents_kleber.py
    for side, y in (('N', -0.29), ('F', 0.29)):
        sh = b.piv('sh' + side, (0, y, 0.48), body)
        sh.rotation_euler = (0, math.radians(60), 0)                                          # bras tendus en arrière, mains sur la corde
        b.part('rbox', (0.19, 0.19, 0.44), (0, 0, -0.2), DARK, sh)
        b.part('sph', (0.22, 0.2, 0.22), (0, 0, -0.48), '#d99a72', sh)                        # main en moufle
    b.piv('rope', (-0.38, 0, 0.98), d)                                                          # point d'attache de la corde
    return d


def build_marco(b):
    root = b.piv('root')
    sled = b.piv('traineau', (0, 0, 0.6), root)
    # traîneau-loge VIP : coque noire laquée, liseré et patins dorés, fauteuil cuir, rambarde, écran holo du slogan
    b.part('rbox', (1.6, 1.04, 0.5), (0, 0, 0), SUIT, sled, r2=0.3)
    b.part('rbox', (1.63, 1.07, 0.07), (0, 0, 0.12), GOLD, sled, r2=0.4)
    b.part('rbox', (0.34, 1.04, 0.42), (-0.66, 0, 0.36), SUIT, sled, r2=0.4)                   # dossier relevé
    for y in (-0.42, 0.42):
        b.part('rbox', (1.7, 0.08, 0.08), (0.0, y, -0.38), GOLD, sled, r2=0.45)                # patins
        for a, x, z in ((30, 0.9, -0.33), (65, 0.99, -0.22), (100, 1.0, -0.09)):              # pointe recourbée
            b.part('rbox', (0.08, 0.08, 0.16), (x, y, z), GOLD, sled, rot=(0, a, 0), r2=0.45)
        for x in (-0.5, 0.0, 0.5):
            b.part('rbox', (0.06, 0.06, 0.18), (x, y, -0.28), GOLD, sled, r2=0.4)
    for y in (-0.46, 0.0, 0.46):                                                                # rambarde VIP
        b.part('cyl', (0.06, 0.06, 0.3), (0.74, y, 0.38), GOLD, sled, seg=10)
    b.part('rbox', (0.07, 1.0, 0.07), (0.74, 0, 0.53), GOLD, sled, r2=0.45)
    b.part('rbox', (0.25, 0.9, 0.85), (-0.58, 0, 0.62), '#7a2a26', sled, r2=0.35)              # fauteuil cuir
    for y in (-0.47, 0.47):
        b.part('rbox', (0.6, 0.13, 0.16), (-0.25, y, 0.5), '#7a2a26', sled, r2=0.45)            # accoudoirs
    for y, z in ((-0.22, 0.75), (0.22, 0.75), (0, 0.9), (-0.22, 1.0), (0.22, 1.0)):
        b.part('sph', (0.05, 0.05, 0.05), (-0.45, y, z), '#4a1414', sled)                       # capitons
    scr = b.piv('slogan', (0.85, 0, 0.9), sled)
    b.part('rbox', (0.07, 0.96, 0.42), (0, 0, 0), GOLD, scr, r2=0.3)
    b.part('rbox', (0.05, 0.86, 0.32), (0.015, 0, 0), '#123a5c', scr, r2=0.3)
    b.part('rbox', (0.03, 0.72, 0.06), (0.04, 0, 0.07), CYAN, scr, r2=0.4)                    # lignes de texte holo
    b.part('rbox', (0.03, 0.5, 0.05), (0.04, -0.1, -0.05), CYAN, scr, r2=0.4)
    b.part('cyl', (0.05, 0.05, 0.36), (0, 0, -0.36), STEEL, scr, seg=10)
    santa(b, sled).location = (-0.2, 0, 0.25)
    # cadeaux piégés empilés à l'arrière
    for kind, loc in (('interdiction', (-0.75, -0.32, 0.36)), ('billet', (-0.78, 0.3, 0.33)), ('interdiction', (-0.72, 0.0, 0.63))):
        gift(b, sled, kind, loc)
    # attelage : 4 agents de sécurité en gilet fluo qui tirent le traîneau
    for i, (x, y) in enumerate(((1.4, -0.35), (1.4, 0.35), (2.1, -0.35), (2.1, 0.35))):
        agent(b, root, (x, y, 0), stride=1 if i in (0, 3) else -1)
        ln = x - 0.36 - 0.76
        b.part('cyl', (0.035, 0.035, ln), (0.76 + ln / 2, y, 0.97), '#d8b070', root, rot=(0, 90, 0), seg=8)  # cordes tendues
    return root


def shoot(sc, path):
    """Rendu de planche : caméra à jour d'abord (sinon la lumière toon part d'une caméra périmée)."""
    sc.view_layers[0].update()
    render_to(sc, path)


def scene(name, w, h):
    for old in [x for x in bpy.data.scenes if x.name == name]:
        bpy.data.scenes.remove(old)
    return setup_scene(name, w, h, style='funk')


renders = []
sc = scene("S3K_marco", 900, 560)
build_marco(B(sc))
for label, yaw in (('trois_quarts', 30), ('profil', 0)):
    for o in [o for o in sc.collection.all_objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    cam = sprite_camera(sc, 900, 1.2, yaw=yaw, ppu=150)
    cam.location.x += 0.6
    p = os.path.join(SHEET_DIR, f"marco_{label}.png"); shoot(sc, p); renders.append(p)
sc2 = scene("S3K_marco_perso", 420, 420)
santa(B(sc2), None)
sprite_camera(sc2, 420, 0.8, yaw=55, ppu=220)
p = os.path.join(SHEET_DIR, "marco_perso.png"); shoot(sc2, p); renders.append(p)
sc3 = scene("S3K_marco_cadeaux", 420, 260)
bb = B(sc3)
gift(bb, None, 'interdiction', (0, -0.35, 0)); gift(bb, None, 'billet', (0, 0.35, 0))
sprite_camera(sc3, 420, 0.0, yaw=70, ppu=330)
p = os.path.join(SHEET_DIR, "marco_cadeaux.png"); shoot(sc3, p); renders.append(p)
result = {"renders": renders}

if EXPORT:
    out = []
    for name, fn in (("marco_ceklair", build_marco),
                     ("cadeau_interdiction", lambda b: gift(b, None, 'interdiction', (0, 0, 0))),
                     ("cadeau_billet", lambda b: gift(b, None, 'billet', (0, 0, 0)))):
        s = scene("S3K_exp_" + name, 64, 64)
        fn(B(s))
        export_glb(s, os.path.join(MODEL_DIR, name + ".glb"))
        out.append(name)
    result["glb"] = out
