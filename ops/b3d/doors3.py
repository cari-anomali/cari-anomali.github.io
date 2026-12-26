"""PILIH PINTU #3 (2026-12-25): lorong kos ungu, kamera tinggi, pocong tetap = tuan rumah (sprite), jawaban kedua = ibu kos.
python3 doors3.py bg|spr [samples] -> f7/"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doors as D
from doors import *
OUT = os.path.dirname(os.path.abspath(__file__)) + '/f7/'; os.makedirs(OUT, exist_ok=True)
D.RND[7] = dict(wall=(122, 78, 158), wall2=(98, 62, 132), dado=(236, 214, 150), door=[(28, 128, 132)] * 3, safe=2, lunge=0)
def ghost(kind, x, y):
    e = bpy.data.objects.new('g', None); bpy.context.collection.objects.link(e)
    if x < -1: kunti(x, y, 0, 1.75); eyes(x, y - .27, 1.62, gap=.13, r=.034, e=12)
    else:
        for dx, z, r in ((0, 1.5, .05), (-.24, 1.0, .036), (.25, .85, .036)): eyes(x + dx, y - .1, z, gap=.16 if r > .04 else .12, r=r, e=12)
    return e
D.ghost = ghost
def clue(r, k, x, safe):
    n0 = set(bpy.data.objects)
    if k == 0: strip(x, (255, 20, 24), 7)
    if k == 1:
        strip(x, (30, 20, 34), .2)
        ball((x - .02, Y - .36, .003), .42, (14, 20, 30), sc=(1.1, .7, .012), rough=.03, metal=.3)
    if k == 2: strip(x, WARM, 6); sandals(x, Y - .62, (235, 60, 130))
    keep(n0)
    if k == 0:
        for d in (-.18, -.06, .06, .18): box((x + d, Y - .05, 1.5), (.03, .014, .66), (20, 8, 10), rot=(0, 14, 0), bev=0)
D.clue = clue
def png(p, s, tr=False):
    sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = s; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4
    r.use_persistent_data = True; sc.view_settings.look = 'AgX - Medium High Contrast'; r.film_transparent = tr
    r.image_settings.file_format = 'PNG' if tr else 'JPEG'
    if tr: r.image_settings.color_mode = 'RGBA'
    else: r.image_settings.quality = 90
    r.filepath = p; bpy.ops.render.render(write_still=True)
def ibu():
    """ibu kos: tokoh sendiri, daster bunga, rol rambut, tagihan"""
    SK = (198, 132, 92); DR = (232, 50, 120); HR = (24, 18, 22)
    cone((0, 0, .62), .42, .24, .95, DR, v=14); ball((0, 0, 1.12), .27, DR, sc=(1.05, .85, .9))
    for i in range(26):
        a = -2.9 + (i * 2.399) % 2.7; z = .22 + (i % 7) * .125; R = .42 - (z - .145) * .19 + .005
        ball((math.cos(a) * R, math.sin(a) * R, z), .042, [(255, 225, 80), WHITE, (120, 230, 200)][i % 3], sc=(1, 1, 1), sub=1)
    ball((0, -.02, 1.5), .235, SK, sc=(1, .95, 1.05), sub=3)
    ball((0, .06, 1.56), .255, HR, sc=(1.03, .95, 1.02), sub=3)
    for i, x in enumerate((-.2, -.07, .07, .2)): cyl((x, -.03, 1.765 - abs(x) * .35), .065, .13, [(90, 200, 255), (255, 210, 60)][i % 2], rot=(0, 90, 0), v=12)
    for s in (-1, 1):
        cyl((s * .235, .03, 1.62), .06, .13, (255, 120, 190), rot=(0, 0, 0), v=12)
        ball((s * .085, -.225, 1.53), .055, WHITE, sc=(1, .5, 1), sub=3); ball((s * .08, -.255, 1.525), .025, (10, 8, 10), sub=2)
        box((s * .09, -.262, 1.615), (.12, .03, .032), HR, rot=(0, s * -24, 0), bev=.005)
        box((s * .13, 0, .1), (.13, .28, .05), (60, 190, 230), bev=.02); cyl((s * .12, 0, .16), .055, .16, SK, v=10)
    ball((0, -.25, 1.47), .035, SK, sub=2); ball((0, -.225, 1.385), .075, (90, 14, 24), sc=(1.05, .45, .75), sub=3); box((0, -.262, 1.412), (.1, .015, .025), WHITE, bev=0)
    # tangan kiri di pinggang, kanan angkat tagihan
    cyl((.36, 0, 1.12), .065, .36, SK, rot=(0, 118, 0)); cyl((.4, -.05, .93), .055, .34, SK, rot=(0, -118 + 0, 0)); ball((.27, -.08, .86), .075, SK)
    cyl((-.36, -.04, 1.3), .065, .36, SK, rot=(0, -52, 0)); cyl((-.5, -.08, 1.58), .055, .34, SK, rot=(0, 5, 0)); ball((-.5, -.1, 1.76), .08, SK)
    box((-.5, -.15, 2.0), (.52, .02, .46), WHITE, bev=.005, emit=.25); text((-.5, -.168, 2.1), 'SEWA', (210, 20, 40), size=.17, emit=.3); text((-.5, -.168, 1.93), 'KOS!', (210, 20, 40), size=.17, emit=.3)
def rig(cam, look, lens, res, warm=60):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs['Color'].default_value = (.35, .35, .55, 1); b.inputs['Strength'].default_value = .35
    spot((.3, 1.2, 3.0), warm * .8, (1, .8, .55), .2); spot((-1.2, -2.2, 2.6), warm, (1, .88, .75), .5); camera(cam, look, lens, res)
if __name__ == '__main__':
    mode = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 26
    if mode == 'bg':
        P, Dr, G, B = D.build(7); camera((0, -4.25, 2.95), (0, 1.2, 1.28), 29.5, (720, 1280)); B.data.energy = 95
        for o in list(bpy.data.objects):
            if o.type == 'MESH' and abs(o.location.x) < .01 and abs(o.location.y - 1) < .01 and o.location.z > 2.5: o.hide_render = True
        png(OUT + 'c.jpg', S)
        if 'test' in sys.argv: sys.exit()
        B.data.energy = 14; png(OUT + 'off.jpg', S); B.data.energy = 95
        for o in bpy.data.objects:
            if o.get('strip'): o.hide_render = True
        for i in range(1, 8):
            for e in Dr: e.rotation_euler[2] = math.radians(105 * (1 - (1 - i / 7) ** 2.2))
            png(OUT + f'o{i}.jpg', S if i == 7 else 12)
    if mode == 'spr':
        for n, fc in (('p0', 0), ('pl', -26), ('pr', 26)):
            reset(); pocong(0, 0, 0, 1.7); a = math.radians(fc); rig((-3.4 * math.sin(a), -3.4 * math.cos(a), 1.9), (0, 0, .98), 50, (480, 960)); png(OUT + n + '.png', S, True)
        reset(); ibu(); rig((0, -3.9, 1.75), (-.12, 0, 1.12), 50, (800, 1100), 75); png(OUT + 'ibu.png', S, True)
