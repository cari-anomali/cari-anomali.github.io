"""SELAMATKAN! (kategori 4, 2026-12-23). Original scene: kamar kos malam, 3 tempat sembunyi.
A lemari (kiri), B kolong ranjang (tengah), C gorden (kanan). Cuma 1 aman; petunjuk kelihatan.
python3 rescue.py <round 1-3> <mode video|game> [samples]
video -> f5/<r>-c.jpg (720x1280) + r1: 1-x.jpg (ketahuan), r2: 2-s.jpg (selamat)
game  -> out/rescue/<r>-c/m/o/g<i>.jpg (720x960)"""
import sys, os, math, random, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes import *
import bpy
XS = (-1.32, 0, 1.32); Y = 3.0; W = 4.3
# per round: clue for A (lemari), B (ranjang), C (gorden); safe index
RND = {1: dict(c=['eyes', 'ok', 'short'], safe=1, wall=(70, 84, 104), wall2=(58, 70, 88)),
       2: dict(c=['ok', 'eyes', 'win'], safe=0, wall=(104, 78, 72), wall2=(88, 64, 60)),
       3: dict(c=['hair', 'full', 'ok'], safe=2, wall=(74, 96, 74), wall2=(62, 80, 62))}
SKIN = (196, 140, 100); SHIRT = (240, 170, 40); PANTS = (40, 52, 80); HAIR = (10, 9, 12)

def grp(n0, name):
    g = [o for o in bpy.data.objects if o not in n0]
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e)
    for o in g: o.parent = e
    return e, g

def orang_back(x, y, k=.66):
    """our guy crouching in the foreground, back to camera, looking at A B C"""
    n0 = set(bpy.data.objects)
    cyl((0, 0, 1.0), .24, .7, SHIRT, v=20, bev=.08)
    ball((0, 0, 1.36), .25, SHIRT, sc=(1, .85, .45))
    for s in (-1, 1): cyl((s * .29, .02, 1.12), .07, .5, SHIRT, rot=(0, s * 14, 0))
    ball((0, .02, 1.6), .2, SKIN, sc=(1, 1, 1.08)); ball((0, -.02, 1.63), .212, HAIR, sc=(1.03, 1.03, 1.02))
    for s in (-1, 1): ball((s * .2, .04, 1.58), .05, SKIN, sc=(.5, 1, 1.3))
    e, g = grp(n0, 'ob'); e.location = (x, y, -.15); e.scale = (k, k, k); return e

def orang(x, y, legs_only=False):
    """our own cartoon guy (adult), scared, facing camera"""
    n0 = set(bpy.data.objects)
    for d in (-.09, .09):
        cyl((x + d, y, .42), .075, .84, PANTS)
        box((x + d, y - .05, .04), (.13, .26, .08), (230, 230, 230), bev=.03)
    if not legs_only:
        cyl((x, y, 1.08), .2, .56, SHIRT, v=20, bev=.06)
        ball((x, y, 1.36), .2, SHIRT, sc=(1, .9, .4))
        for s in (-1, 1):  # arms up, hands at cheeks
            cyl((x + s * .24, y - .02, 1.22), .055, .42, SHIRT, rot=(0, s * 18, 0))
            ball((x + s * .2, y - .1, 1.55), .065, SKIN)
        ball((x, y, 1.58), .19, SKIN, sc=(1, 1, 1.08))
        ball((x, y + .03, 1.66), .19, HAIR, sc=(1.04, 1.02, .7))
        for d in (-.07, .07):
            ball((x + d, y - .16, 1.6), .05, (250, 250, 250), sc=(1, .5, 1.15))
            ball((x + d, y - .19, 1.6), .022, (12, 12, 16), sc=(1, .4, 1))
        ball((x, y - .18, 1.49), .035, (60, 20, 24), sc=(1, .4, 1.3))
    return grp(n0, 'orang')[0]

def lemari(x, clue, hidden=False):
    D = (150, 98, 60); D2 = (110, 70, 44)
    box((x, Y - .32, 1.0), (1.0, .6, 2.0), D2)
    box((x, Y - .32, 2.03), (1.06, .64, .06), D)
    for s in (-1, 1):
        lx = x + s * .245
        if clue == 'eyes' and s == -1:   # left leaf wide open, red eyes inside
            box((lx, Y - .62, .99), (.45, .01, 1.86), (6, 5, 8), bev=0)
            box((x - .47, Y - .63 - .235, .99), (.03, .47, 1.9), D)
            eyes(lx, Y - .64, 1.45, gap=.12, r=.04, e=16)
        else:
            box((lx, Y - .63, .99), (.47, .03, 1.9), D)
            box((lx, Y - .648, 1.4), (.34, .01, .6), D2, bev=0); box((lx, Y - .648, .6), (.34, .01, .6), D2, bev=0)
        ball((x + s * .05, Y - .66, 1.0), .03, (220, 190, 100), metal=.8)
    if clue == 'hair':   # long black hair hanging out of the door gap
        R = random.Random(3)
        for i in range(26):
            z = R.uniform(.2, 1.3); l = R.uniform(.3, .7)
            box((x + R.uniform(-.06, .06), Y - .66, z), (.014, .012, l), HAIR, rot=(0, R.uniform(-12, 12), 0), bev=0, rough=.35)
        box((x, Y - .66, 1.35), (.13, .015, .22), HAIR, bev=0)

def ranjang(x, clue, hidden=False):
    F = (120, 78, 50); y0 = Y - .5
    box((x, Y - .06, .6), (1.36, .1, 1.2), F)              # headboard
    for dx in (-.62, .62):
        for dy in (-.42, .42): box((x + dx, y0 + dy, .16), (.08, .08, .32), F)
    box((x, y0, .36), (1.32, .92, .08), F)
    box((x, y0, .52), (1.28, .9, .24), (230, 228, 220), bev=.05)
    box((x, y0 - .05, .66), (1.3, .7, .06), (60, 110, 180), bev=.03)
    box((x, Y - .26, .7), (.6, .26, .14), (245, 245, 240), bev=.05)
    box((x, Y - .1, .16), (1.24, .02, .3), (8, 8, 10), bev=0)   # dark under the bed
    if clue == 'eyes':
        eyes(x + .1, y0 - .3, .15, gap=.13, r=.04, e=16)
        for i in range(12): box((x - .3 + i * .05, y0 - .47, .22), (.016, .012, .2), HAIR, bev=0)
    if clue == 'full':
        for i, (dx, w, h) in enumerate(((-.42, .4, .28), (-.02, .38, .3), (.38, .42, .27))):
            box((x + dx, y0 - .1, h / 2 + .005), (w, .5, h), (176, 132, 84) if i % 2 else (196, 150, 96), bev=.01, rough=.8)
            box((x + dx, y0 - .351, h * .62), (w * .9, .005, .03), (220, 200, 150), bev=0)
    if hidden:  # he is under the bed: only his eyes in the dark
        for d in (-.06, .06): ball((x + d, y0 - .2, .14), .03, (250, 250, 250), sc=(1, .4, 1))

def gorden(x, clue, hidden=False, legs=False):
    box((x, Y - .02, 1.55), (1.1, .04, 1.2), (30, 40, 70), bev=0, emit=.4)  # window glass
    box((x, Y - .05, 1.55), (1.2, .06, 1.3), (230, 226, 214), bev=0)
    box((x, Y - .06, 1.55), (1.1, .07, 1.2), (24, 32, 60), bev=0, emit=.3)
    cyl((x, Y - .22, 2.32), .025, 1.5, (60, 50, 40), rot=(0, 90, 0), metal=.5)
    CC = (150, 40, 52)
    if clue == 'win':   # curtains pushed aside, window open, pocong outside
        for s in (-1, 1): box((x + s * .62, Y - .2, 1.6), (.22, .06, 1.45), CC, bev=.03)
        ball((x - .1, Y - .1, 1.55), .2, (226, 222, 212), sc=(1, .4, 1.15), emit=.6)
        ball((x - .1, Y - .17, 1.55), .14, (60, 58, 70), sc=(1, .3, 1.1))
        eyes(x - .1, Y - .22, 1.58, gap=.1, r=.032, e=14)
        cyl((x - .1, Y - .1, 1.32), .2, .04, (180, 174, 160), v=12)
        return
    z0 = 1.0 if clue == 'short' else .02
    for s in (-1, 1):
        for i in range(4):
            box((x + s * (.07 + i * .13), Y - .2 - (.02 if i % 2 else 0), (2.3 + z0) / 2), (.14, .05, 2.3 - z0), CC if i % 2 else (170, 50, 62), bev=.02)
    if hidden: box((x, Y - .29, 1.15), (.5, .1, 1.6), (165, 46, 58), bev=.15)  # bulge
    if legs: orang(x, Y - .45, legs_only=True)

def build(r, mode, state):
    """state: 'c' choose (guy visible), 's' hidden in safe spot + pocong searching, 'x' caught (r1, behind short curtain), 'g' pocong in face"""
    P = RND[r]; reset()
    for i in range(10):
        for j in range(16):
            box((-W/2 + (i + .5) * W/10, Y - (j + .5) * W/10, -.03), (W/10 - .012, W/10 - .012, .06), (190, 176, 150) if (i + j) % 2 else (150, 136, 112), bev=0, rough=.4)
    box((0, Y + .08, 1.6), (W, .16, 3.2), P['wall'], bev=0, rough=.9)
    for s in (-1, 1): box((s * (W/2 + .05), -.5, 1.6), (.1, 7.2, 3.2), P['wall2'], bev=0, rough=.9)
    box((0, -.5, 3.25), (W + .2, 7.2, .1), (70, 66, 60), bev=0, rough=.95)
    c = P['c']; hid = state == 's'
    lemari(XS[0], c[0], hid and P['safe'] == 0)
    ranjang(XS[1], c[1], hid and P['safe'] == 1)
    gorden(XS[2], c[2], hid and P['safe'] == 2, legs=state == 'x')
    # plates A B C
    for k, x in enumerate(XS):
        z = 2.62
        cyl((x, Y - .02, z), .2, .04, (255, 210, 63), rot=(90, 0, 0), v=32, emit=.7); text((x, Y - .05, z - .01), 'ABC'[k], (14, 14, 20), size=.29, ext=.015)
    if state == 'c': orang_back(0, -1.55, .66) if mode == 'video' else orang_back(0, -1.75, .56)
    if state == 's': pocong(-.55 if P['safe'] == 2 else .55, .7, 0, 1.65, face=(-1, 0) if P['safe'] == 2 else (1, 0))
    if state == 'x': pocong(.62, 1.6, 0, 1.65, face=(1, 0))
    if state == 'g': pocong(0, -1.95, -.02, 1.75)
    # lights: ceiling bulb + cold fill + window glow
    cyl((0, 1.0, 2.98), .012, .45, (20, 20, 20), bev=0); ball((0, 1.0, 2.7), .085, (255, 226, 160), emit=9, sub=3)
    def spot(loc, e, col, rr=.15):
        bpy.ops.object.light_add(type='POINT', location=loc); L = bpy.context.object; L.data.energy = e; L.data.color = col; L.data.shadow_soft_size = rr; return L
    spot((0, .95, 2.5), 70, (1, .8, .55), .12); spot((0, -2.6, 1.6), 16, (.55, .66, 1), .8); spot((1.3, 2.2, 1.6), 6, (.5, .6, 1), .3)
    spot((0, 1.6, .5), 4, (.8, .8, 1), .3)  # so the under-bed gap reads
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (.03, .04, .09, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = .12
    if mode == 'video': camera((0, -3.35, 1.55), (0, 3, 1.25), 29.5, (720, 1280))
    else: camera((0, -3.35, 1.55), (0, 3, 1.2), 39.5, (720, 960))

if __name__ == '__main__':
    r = int(sys.argv[1]); mode = sys.argv[2]; S = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    here = os.path.dirname(os.path.abspath(__file__))
    if mode == 'video':
        d = here + '/f5/'; os.makedirs(d, exist_ok=True)
        sts = ['c'] + (['x'] if r == 1 else ['s'] if r == 2 else [])
        for st in sts:
            build(r, mode, st); render(d + f'{r}-{st}.jpg', S)
    else:
        d = here + '/out/rescue/'; os.makedirs(d, exist_ok=True)
        for st, n in (('c', 'c'), ('s', 'o'), ('g', 'g')):
            build(r, mode, st); render(d + f'{r}-{n}.jpg', S)
        shutil.copy(d + f'{r}-c.jpg', d + f'{r}-m.jpg')
        for i in range(3):
            if i != RND[r]['safe']: shutil.copy(d + f'{r}-g.jpg', d + f'{r}-g{i}.jpg')
    print('DONE', r, mode)
