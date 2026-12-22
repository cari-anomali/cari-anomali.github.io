from lib import *

APPLY = {'on': True}
def on(k, diff): return k in diff and APPLY['on']
def dtag(k, diff): return tag(k if k in diff else None)
WOOD = (120, 80, 52); WOOD2 = (82, 54, 36); CREAM = (236, 228, 208); INK = (14, 16, 24)
RED = (255, 30, 50); WHITE = (238, 234, 224)

def eyes(x, y, z, face='y', gap=.12, r=.045, e=9):
    for d in (-gap / 2, gap / 2):
        p = (x + d, y, z) if face == 'y' else (x, y + d, z)
        ball(p, r, RED, emit=e)

def clock_left(y, z, num='12'):
    cyl((-2.97, y, z), .55, .06, WOOD2, rot=(0, 90, 0), v=24)
    cyl((-2.93, y, z), .48, .03, CREAM, rot=(0, 90, 0), v=24)
    text((-2.905, y, z + .3), num, INK if num == '12' else RED, size=.22, rot=(90, 0, 90))
    for n, dy, dz in (('3', -.32, 0), ('6', 0, -.32), ('9', .32, 0)):
        text((-2.905, y + dy, z + dz), n, INK, size=.18, rot=(90, 0, 90))
    box((-2.9, y, z + .1), (.02, .04, .26), INK, bev=0)
    box((-2.9, y - .09, z - .04), (.02, .22, .035), INK, rot=(-30, 0, 0), bev=0)

def calendar_back(x, z, day='14'):
    box((x, 2.97, z), (.6, .03, .72), CREAM)
    box((x, 2.95, z + .27), (.6, .02, .18), RED, bev=0)
    text((x, 2.935, z + .27), 'FEB', WHITE, size=.1)
    text((x, 2.94, z - .1), day, INK if day in ('14', '7') else RED, size=.34)

def window_back(x, z, w=1.3, h=1.3, ghost=False):
    box((x, 2.98, z), (w + .16, .05, h + .16), WOOD2)
    box((x, 2.955, z), (w, .02, h), (8, 14, 36), rough=.2, emit=.4)
    ball((x + w * .25, 2.94, z + h * .25), .13, (230, 235, 250), emit=4)
    if ghost:
        with tag('window'):
            box((x - .1, 2.94, z - .15), (.42, .01, .95), (200, 200, 205), bev=.05, emit=.6)
            ball((x - .1, 2.935, z + .28), .17, (205, 205, 210), sc=(1, .1, 1.1), emit=.6)
            eyes(x - .1, 2.925, z + .3, gap=.12, r=.035)
    box((x, 2.94, z), (.05, .02, h), WOOD2, bev=0)
    box((x, 2.94, z), (w, .02, .05), WOOD2, bev=0)
    box((x, 2.82, z - h / 2 - .08), (w + .3, .3, .06), WOOD)

def table(x, y, top=WOOD, s=1):
    box((x, y, .78), (1.4 * s, .9 * s, .07), top)
    for dx in (-.6, .6):
        for dy in (-.36, .36):
            box((x + dx * s, y + dy * s, .38), (.07, .07, .76), WOOD2, bev=0)

def chair(x, y, rz=0, c=WOOD, up=False, zf=0):
    import math
    r = math.radians(rz); ca, sa = math.cos(r), math.sin(r)
    def P(dx, dy, z): return (x + dx * ca - dy * sa, y + dx * sa + dy * ca, z)
    if not up:
        box(P(0, 0, .46 + zf), (.5, .5, .06), c, rot=(0, 0, rz))
        for dx in (-.21, .21):
            for dy in (-.21, .21):
                box(P(dx, dy, .22 + zf), (.05, .05, .44), WOOD2, bev=0)
        box(P(0, .23, .8 + zf), (.5, .05, .6), c, rot=(0, 0, rz))
    else:
        box(P(0, 0, 3.6 + zf), (.5, .5, .06), c, rot=(0, 0, rz))
        for dx in (-.21, .21):
            for dy in (-.21, .21):
                box(P(dx, dy, 3.85 + zf), (.05, .05, .44), WOOD2, bev=0)
        box(P(0, .23, 3.26 + zf), (.5, .05, .6), c, rot=(0, 0, rz))

def hand(loc, rz=0, k=1.6):
    x, y, z = loc; C = (196, 190, 182)
    box((x, y + .12 * k, z), (.12 * k, .3 * k, .09 * k), C, bev=.02)
    box((x, y, z), (.24 * k, .14 * k, .06 * k), C, bev=.02)
    for d in (-.08, -.027, .027, .08):
        box((x + d * k, y - .15 * k, z), (.04 * k, .18 * k, .04 * k), C, bev=.012)
    box((x - .14 * k, y - .02 * k, z), (.04 * k, .12 * k, .04 * k), C, rot=(0, 0, 40), bev=.012)

# ---------------- KITCHEN ----------------
KITCHEN_A = ['clock', 'fridge', 'wok', 'window', 'hand', 'calendar']
def kitchen(S=(), diff=()):
    reset()
    room(wall=(44, 70, 74), wall2=(36, 58, 62), floor=(150, 140, 120), tiles=(10, (110, 100, 86)))
    box((0, 2.98, 1.35), (6, .02, .9), (190, 200, 196), bev=0)  # tile splash
    # counter along back wall
    box((.7, 2.6, .45), (4.0, .78, .9), (54, 92, 98) if 'cab' not in diff else (150, 60, 50))
    box((.7, 2.58, .93), (4.1, .84, .07), (205, 200, 190))
    for i in range(5):
        box((-1.0 + i * .82, 2.2, .45), (.74, .02, .74), (64, 104, 110), bev=.01)
        box((-1.0 + i * .82 + .26, 2.18, .62), (.04, .03, .14), (210, 190, 120), bev=0)
    # stove
    box((.2, 2.55, 1.0), (1.1, .62, .08), (30, 30, 34), metal=.4, rough=.3)
    for dx in (-.25, .25):
        cyl((.2 + dx, 2.55, 1.05), .13, .02, (60, 60, 66))
    wz = 1.15 + (1.0 if 'wok' in S else 0)
    with tag('wok' if 'wok' in S else None):
        ball((-.05, 2.55, wz), .34, (40, 40, 44), sc=(1, 1, .38), metal=.6, rough=.35)
        box((-.5, 2.55, wz + .04), (.4, .05, .05), WOOD2, bev=0)
    # LPG 3kg
    cyl((2.6, 2.1, .3), .2, .5, (60, 160, 70), rough=.4)
    ball((2.6, 2.1, .56), .2, (60, 160, 70), sc=(1, 1, .5))
    cyl((2.6, 2.1, .7), .05, .12, (200, 200, 200), metal=.6)
    # magic com
    if not on('magic', diff):
      with dtag('magic', diff):
        cyl((1.7, 2.6, 1.13), .22, .32, (245, 245, 240), rough=.3)
        ball((1.7, 2.6, 1.3), .22, (245, 245, 240), sc=(1, 1, .35))
        box((1.7, 2.38, 1.12), (.12, .02, .06), (240, 80, 120), bev=0)
    # kettle
    with dtag('kettle', diff):
        cyl((1.15, 2.6, 1.08), .13, .22, (200, 60, 50) if not on('kettle', diff) else (60, 110, 200), rough=.3)
    # fridge
    fx, fy = -2.45, 2.45
    box((fx, fy, 1.0), (.95, .85, 2.0), (225, 228, 230), rough=.35)
    if 'fridge' in S:
        with tag('fridge'):
            box((fx + .05, fy - .44, 1.32), (.85, .02, 1.2), (4, 4, 8), bev=0)
            eyes(fx + .05, fy - .46, 1.5, gap=.14, r=.05)
        box((fx + .75, fy - .62, 1.32), (.06, .85, 1.25), (215, 218, 222), rot=(0, 0, -50))
    else:
        box((fx, fy - .44, 1.32), (.9, .04, 1.25), (215, 218, 222))
    box((fx, fy - .44, .4), (.9, .04, .6), (215, 218, 222))
    box((fx + .36, fy - .48, 1.0), (.04, .04, .4), (120, 120, 126), bev=0)
    window_back(1.4, 2.35, ghost='window' in S)
    with tag('clock' if 'clock' in S else None):
        clock_left(.4, 2.9, '13' if 'clock' in S else '12')
    with tag('calendar' if 'calendar' in S else None):
        calendar_back(-1.0, 2.55, '30' if 'calendar' in S else '14')
    for i,cc in enumerate(((200,60,40),(230,180,40),(90,60,40),(60,140,60))):
        cyl((-1.55+i*.18, 2.7, 1.06), .07, .2, cc, rough=.3)
    box((2.35, 2.75, 1.25), (.6, .3, .55), (180,180,186), bev=.01, metal=.5)
    for i in range(5): cyl((2.15+i*.1, 2.72, 1.3), .18, .02, (235,235,240), rot=(90,0,0))
    # door on left wall
    box((-2.98, -1.4, 1.1), (.05, 1.1, 2.2), WOOD2)
    with dtag('door', diff):
        box((-2.95, -1.4, 1.1), (.03, .95, 2.08), (130, 86, 56) if not on('door', diff) else (60, 90, 140))
    ball((-2.92, -1.0, 1.05), .05, (230, 190, 80), metal=.7)
    # poster
    with dtag('poster', diff):
        box((-2.96, 1.75, 2.2), (.03, .7, .9), (240, 210, 70) if not on('poster', diff) else (90, 200, 220))
    ball((-2.94, 1.75, 2.3), .2, (210, 80, 60), sc=(.2, 1, 1))
    text((-2.93, 1.75, 1.9), 'MAKAN', INK, size=.13, rot=(90, 0, 90))
    # rug, bin, plant
    cyl((.9, -.4, .006), 1.25, .012, (140, 40, 54), v=40, bev=0)
    cyl((2.65, .9, .3), .2, .6, (70, 70, 80), v=12)
    cyl((-2.5, .2, .2), .22, .4, (180, 90, 50), v=12)
    for a,b in ((-.1,0),(.1,.05),(0,-.1)): ball((-2.5+a, .2+b, .75), .2, (60, 150, 80), sc=(.7,.7,1.6), sub=1)
    # table + tudung saji
    table(.9, -.4, top=(170, 110, 70))
    ball((.9, -.4, .82), .45, (196, 140, 60) if 'tudung' not in diff else (220, 60, 70), sc=(1, 1, .6), sub=2)
    cyl((.9, -.4, 1.1), .05, .1, (150, 100, 40))
    if 'hand' in S:
        with tag('hand'):
            hand((.75, -.95, .86))
    chair(.0, -.4, 90)
    with dtag('chair', diff):
        chair(1.9, -.4, -90, c=(120, 80, 52) if not on('chair', diff) else (60, 120, 70))
    # hanging lamp
    cyl((.9, -.4, 3.9), .01, .6, INK, bev=0)
    cone((.9, -.4, 3.5), .35, .08, .3, (240, 200, 80), emit=1.2)
    lights(warm_loc=(.9, -.4, 3.2), warm_e=520, moon=.6, world=.12)
    camera(loc=(6.6, -7.6, 5.7), look=(-.1, .5, 1.25), lens=46)

def pocong(x, y, z=0, h=1.7, face=(0, -1)):
    C = (226, 222, 212)
    box((x, y, z + h * .45), (.42, .38, h * .9), C, bev=.12)
    ball((x, y, z + h * .95), .23, C, sc=(1, 1, 1.15))
    cone((x, y, z + h * 1.12), .1, .0, .16, C)
    for zz in (h * .82, h * .25):
        cyl((x, y, z + zz), .23, .05, (180, 174, 160), v=12)
    fx, fy = face
    ball((x + fx * .17, y + fy * .17, z + h * .95), .15, (60, 58, 70), sc=(1 if fy else .5, .5 if fy else 1, 1.1))
    if fy: eyes(x, y + fy * .3, z + h * .97, gap=.1, r=.03, e=6)
    else: eyes(x + fx * .3, y, z + h * .97, face='x', gap=.1, r=.03, e=6)

def desk(x, y, c=(170, 120, 70)):
    box((x, y, .7), (.9, .55, .05), c)
    for dx in (-.4, .4):
        box((x + dx, y, .35), (.05, .5, .7), (70, 70, 76), bev=0, metal=.4)

# ---------------- CLASSROOM ----------------
CLASS_A = ['board', 'flag', 'chair', 'window', 'pocong']
def classroom(S=(), diff=()):
    reset()
    room(wall=(214, 196, 150), wall2=(196, 178, 134), floor=(120, 90, 66))
    box((0, 2.98, .55), (6, .03, 1.1), (110, 140, 110), bev=0)
    # blackboard
    box((-.4, 2.96, 2.2), (2.9, .06, 1.25), WOOD2)
    box((-.4, 2.93, 2.2), (2.7, .02, 1.08), (34, 66, 52), rough=.95)
    with tag('board' if 'board' in S else None):
        text((-.4, 2.91, 2.3), '2 + 2 = ' + ('5' if 'board' in S else '4'), (240, 240, 230) if 'board' not in S else (255, 120, 120), size=.36)
    with dtag('mat', diff):
        text((-.4, 2.91, 1.85), 'MATEMATIKA' if not on('mat', diff) else 'MATEMATIK', (240, 240, 230), size=.16)
    box((-.4, 2.85, 1.6), (2.5, .12, .04), WOOD)
    # flag on back wall right
    fz = 2.6
    cyl((1.1, 2.8, 1.6), .025, 3.2, (200, 200, 200), metal=.6)
    top, bot = ((240, 240, 240), (220, 30, 40)) if 'flag' in S else ((220, 30, 40), (240, 240, 240))
    with tag('flag' if 'flag' in S else None):
        box((1.5, 2.8, fz + .2), (.75, .02, .4), top, bev=0)
        box((1.5, 2.8, fz - .2), (.75, .02, .4), bot, bev=0)
    # clock on back wall
    cyl((-2.4, 2.97, 3.2), .32, .05, WOOD2, rot=(90, 0, 0), v=24)
    cyl((-2.4, 2.94, 3.2), .27, .02, CREAM, rot=(90, 0, 0), v=24)
    box((-2.4, 2.92, 3.28), (.03, .02, .17), INK, bev=0); box((-2.33, 2.92, 3.2), (.14, .02, .03), INK, bev=0)
    # window on left wall with hands
    box((-2.98, -.3, 2.2), (.05, 1.9, 1.5), WOOD2)
    box((-2.955, -.3, 2.2), (.02, 1.75, 1.35), (20, 30, 60), emit=.5, rough=.2)
    box((-2.94, -.3, 2.2), (.02, .05, 1.35), WOOD2, bev=0)
    if 'window' in S:
        with tag('window'):
            for yy, zz, r in ((-.75, 2.4, 20), (-.45, 2.1, -15), (.15, 2.5, 10)):
                for d in (-.06, -.02, .02, .06):
                    box((-2.935, yy + d, zz + .1), (.01, .03, .14), (170, 20, 30), rot=(r, 0, 0), bev=0)
                box((-2.935, yy, zz), (.01, .18, .16), (170, 20, 30), rot=(r, 0, 0), bev=0)
    # teacher desk
    box((-.4, 1.7, .45), (1.6, .7, .9), (130, 86, 56))
    box((-.4, 1.7, .92), (1.7, .8, .05), (150, 100, 66))
    with dtag('globe', diff):
        ball((.15, 1.75, 1.12), .16, (70, 130, 200) if not on('globe', diff) else (200, 90, 60))
    for i, cc in enumerate(((200, 60, 50), (60, 120, 200), (230, 190, 50))):
        box((-1.0 + i * .14, 1.75, 1.04), (.12, .5, .18), cc, rot=(0, 0, 90), bev=.005)
    # student desks 3 cols x 2 rows
    k = 0
    for j, y in enumerate((.1, -1.5)):
        for i, x in enumerate((-1.7, -.2, 1.3)):
            desk(x, y)
            if (i, j) == (2, 0) and 'pocong' in S:
                with tag('pocong'):
                    pocong(x, y - .5, 0, h=1.35, face=(0, -1))
            elif (i, j) == (1, 1) and 'chair' in S:
                with tag('chair'):
                    chair(x, y - .5, 200, up=True, zf=-.9)
            else:
                with dtag('chairc' if k == 2 else '_', diff):
                    chair(x, y - .5, 180, c=(170, 120, 70) if not (on('chairc', diff) and k == 2) else (60, 150, 90))
            k += 1
    box((2.7, 2.6, .8), (.5, .6, 1.6), (90, 110, 130))
    with dtag('bin', diff):
        cyl((2.65, -2.4, .2), .18, .4, (60, 150, 90) if not on('bin', diff) else (220, 60, 60), v=12)
    lights(warm=(1, .9, .75), warm_loc=(0, 0, 3.8), warm_e=700, moon=.5, world=.15)
    camera(loc=(6.6, -7.6, 5.7), look=(-.1, .5, 1.25), lens=46)

# ---------------- BATHROOM (kamar mandi) ----------------
BATH_A = ['water', 'gayung', 'mirror', 'steps', 'hair']
def bathroom(S=(), diff=()):
    reset()
    room(wall=(120, 170, 186), wall2=(104, 152, 168), floor=(90, 110, 120), tiles=(12, (70, 90, 100)), W=5, D=5)
    for i in range(11):
        box((-2.5 + i * .5, 2.497, 1.6), (.012, .01, 3.2), (160, 200, 210), bev=0)
        box((-2.497, -2.5 + i * .5, 1.6), (.01, .012, 3.2), (150, 190, 200), bev=0)
    for z in (.5, 1.0, 1.5, 2.0, 2.5, 3.0):
        box((0, 2.497, z), (5, .01, .012), (160, 200, 210), bev=0); box((-2.497, 0, z), (.01, 5, .012), (150, 190, 200), bev=0)
    # bak mandi in back-left corner
    bx, by = -1.4, 1.75
    box((bx, by, .45), (2.1, 1.4, .9), (40, 110, 140), bev=.03)
    box((bx, by, .905), (1.85, 1.15, .01), (150, 20, 26) if 'water' in S else (90, 170, 200), bev=0, rough=.05, metal=0)
    if 'water' in S:
        with tag('water'): box((bx, by, .91), (1.6, 1.0, .006), (170, 10, 20), bev=0, rough=.05)
    gz = .98 + (1.1 if 'gayung' in S else 0)
    with tag('gayung' if 'gayung' in S else ('gcol' if 'gcol' in diff else None)):
        gc = (240, 120, 40) if not on('gcol', diff) else (60, 160, 90)
        cyl((bx + .55, by - .62, gz), .17, .2, gc)
        box((bx + .55, by - .9, gz + .05), (.06, .4, .05), gc, bev=0)
    # squat toilet
    tx, ty = .9, .4
    box((tx, ty, .06), (.9, 1.2, .12), (235, 238, 240), rough=.2)
    ball((tx, ty + .1, .1), .3, (200, 205, 210), sc=(1, 1.4, .2))
    box((tx + .38, ty - .3, .15), (.12, .3, .06), (225, 228, 230), bev=0); box((tx - .38, ty - .3, .15), (.12, .3, .06), (225, 228, 230), bev=0)
    if 'hair' in S:
        with tag('hair'):
            for i in range(9):
                box((tx - .16 + i * .04, ty + .05 + (i % 3) * .05, .16 + (i % 4) * .03), (.025, .5, .02), (12, 10, 12), rot=(0, (i - 4) * 6, (i - 4) * 5), bev=0)
    # bucket
    with dtag('bucket', diff):
        cyl((2.0, .9, .3), .3, .6, (60, 110, 210) if not on('bucket', diff) else (220, 60, 160))
    # mirror on left wall
    box((-2.48, -.6, 2.1), (.04, .8, 1.0), (220, 220, 225), metal=.3)
    box((-2.46, -.6, 2.1), (.02, .7, .9), (180, 205, 220), rough=.05, metal=.6)
    if 'mirror' in S:
        with tag('mirror'):
            ball((-2.44, -.6, 2.15), .24, (225, 225, 230), sc=(.15, 1, 1.25), emit=.4)
            for d in (-.09, .09): ball((-2.42, -.6 + d, 2.2), .05, INK, sc=(.4, 1, 1))
            ball((-2.42, -.6, 2.02), .05, INK, sc=(.4, 1, 1.4))
    box((-2.42, -.6, 1.5), (.18, .7, .04), (230, 230, 235))
    for i, cc in enumerate(((240, 80, 80), (80, 180, 240))):
        cyl((-2.38, -.75 + i * .12, 1.6), .03, .22, cc)
    # towel + hook, door, sandals
    box((-2.45, -2.0 + 0, 2.2), (.05, .05, .05), (200, 200, 200), bev=0)
    with dtag('towel', diff):
        box((-2.44, -1.9, 1.75), (.03, .5, .85), (240, 200, 60) if not on('towel', diff) else (240, 120, 170), bev=.02)
    box((1.95, 2.48, 1.1), (.9, .05, 2.2), WOOD2)
    with dtag('bdoor', diff): box((1.95, 2.455, 1.1), (.8, .02, 2.1), (130, 86, 56) if not on('bdoor', diff) else (60, 150, 110))
    ball((1.65, 2.43, 1.05), .04, (230, 190, 80), metal=.7)
    for d in (-.18, .18):
        box((1.95 + d, 1.95, .02), (.24, .55, .03), (40, 90, 200), bev=.01)
    if 'steps' in S:
        with tag('steps'):
            for i, (x, z) in enumerate(((-.4, .9), (-.1, 1.5), (-.45, 2.1), (-.15, 2.7))):
                box((x, 2.49, z), (.16, .01, .3), (40, 34, 30), bev=0)
                for d in (-.05, 0, .05): ball((x + d, 2.49, z + .2), .03, (40, 34, 30), sc=(1, .2, 1))
    cyl((bx, 2.42, 1.35), .04, .3, (200, 200, 200), rot=(90, 0, 0), metal=.6)
    cyl((bx, 2.27, 1.3), .03, .1, (200, 200, 200), metal=.6)
    for i, cc in enumerate(((230, 70, 120), (250, 210, 60), (90, 200, 120))):
        cyl((-.15 + i * .16, 2.4, .1 + .2), .06, .26 + i * .04, cc, rough=.3)
    box((.55, 2.45, 2.7), (.8, .05, .5), WOOD2); box((.55, 2.43, 2.7), (.7, .02, .4), (20, 30, 60), emit=.5)
    box((1.6, -1.8, .6), (.04, .04, 1.2), WOOD, bev=0, rot=(0, 15, 0)); box((1.75, -1.8, .06), (.4, .14, .1), (220, 220, 220), bev=0)
    box((-.6, 2.46, 2.0), (.3, .05, .04), (200, 200, 200), bev=0); 
    with dtag('shirt', diff): box((-.6, 2.43, 1.75), (.28, .03, .45), (120, 200, 160) if not on('shirt', diff) else (240, 90, 90), bev=.02)
    lights(warm=(.95, .95, 1), warm_loc=(0, 0, 3.6), warm_e=520, moon=.4, world=.12)
    camera(loc=(5.6, -6.4, 5.0), look=(-.2, .4, 1.1), lens=46)

# ---------------- 3D GRIDS (one odd item) ----------------
import random
LAND = {'on': False}  # True = 960x640 landscape grids
def _grid_cam(cols, rows, sx, sy, tilt=50):
    sc = bpy.context.scene
    W, H = cols * sx, rows * sy
    bpy.ops.object.camera_add(); c = bpy.context.object
    c.data.type = 'ORTHO'
    t = math.radians(tilt)
    c.location = (0, -10 * math.sin(t), 10 * math.cos(t)); c.rotation_euler = (t, 0, 0)
    c.data.ortho_scale = max(W / .75, H * math.cos(t) + 1.2) * 1.02
    sc.camera = c; sc.render.resolution_x, sc.render.resolution_y = 720, 960
    if LAND['on']:
        c.data.ortho_scale = max(W, (H * math.cos(t) + 1.2) * 1.5) * 1.02; sc.render.resolution_x, sc.render.resolution_y = 960, 640

def duck(x, y, flip=False, rz=0):
    k = -1 if flip else 1
    Y = (250, 206, 50)
    ball((x, y, .3), .34, Y, sc=(1.25, .9, .8))
    ball((x + k * .32, y, .62), .2, Y)
    cone((x + k * .55, y, .6), .08, .0, .2, (240, 120, 30), rot=(0, 90 * k, 0), v=8)
    for d in (-.09, .09): ball((x + k * .44, y + d, .7), .035, INK)
    cone((x - k * .42, y, .42), .1, .0, .2, Y, rot=(0, -60 * k, 0), v=8)

def sandal(x, y, left=True, c=(40, 90, 200)):
    k = 1 if left else -1
    o = cyl((x, y, .03), .17, .05, (240, 236, 226), v=20); o.scale = (1, 2.1, 1); o.rotation_euler = (0, 0, math.radians(8 * k))
    ball((x - k * .07, y + .3, .06), .07, (240, 236, 226), sc=(1, 1, .3))
    box((x - k * .05, y + .2, .09), (.03, .05, .05), c, bev=0)
    box((x - k * .02 + .07, y + .02, .09), (.04, .34, .04), c, rot=(0, 0, -35), bev=0)
    box((x - k * .02 - .09, y + .02, .09), (.04, .34, .04), c, rot=(0, 0, 35), bev=0)

def grid3d(kind, cols, rows, odd, seed=1, S=(), diff=()):
    reset(); random.seed(seed)
    sx, sy = (1.25, 1.1) if kind == 'duck' else (1.1, 1.05)
    floor = (34, 46, 64) if kind == 'duck' else (150, 120, 90)
    box((0, 0, -.05), (60, 60, .1), floor, bev=0)
    for j in range(rows):
        for i in range(cols):
            x = (i - (cols - 1) / 2) * sx + random.uniform(-.1, .1)
            y = ((rows - 1) / 2 - j) * sy + random.uniform(-.08, .08)
            isO = (i, j) == tuple(odd)
            with tag('odd' if isO else None):
                if kind == 'duck': duck(x, y, flip=isO)
                else:
                    sandal(x - .2, y, True); sandal(x + .2, y, not isO)
    lights(warm=(1, .9, .8), warm_loc=(0, -2, 6), warm_e=1800, moon=1.2, world=.3)
    _grid_cam(cols, rows, sx, sy)

# ---------------- HORROR PACK ----------------
def kunti(x, y, z=0, h=1.8, rz=0, face=(0, -1)):
    D = (232, 230, 224); HAIR = (10, 9, 12); SK = (214, 208, 200)
    cone((x, y, z + h * .33), .42, .2, h * .66, D, v=12)
    ball((x, y, z + h * .78), .2, D, sc=(1.3, 1, 1))
    ball((x, y, z + h * .9), .16, SK)
    fx, fy = face
    box((x + fx * .1, y + fy * .1, z + h * .76), (.36 if fy else .14, .14 if fy else .36, .5), HAIR, bev=.03)
    box((x - fx * .05, y - fy * .05, z + h * .74), (.34, .3, .7), HAIR, bev=.04)
    for d in (-.28, .28):
        box((x + (d if fy else fx * .2), y + (fy * .2 if fy else d), z + h * .62), (.08, .08, .55), D, rot=(0, (12 if d > 0 else -12) if fy else 0, 0), bev=.02)

def tomb(x, y, c=(120, 120, 118), tilt=0, zf=0):
    box((x, y, .06), (.7, 1.3, .12), (70, 66, 60), bev=.02)
    box((x, y + .5, .45 + zf), (.5, .1, .7), c, rot=(tilt, 0, 0), bev=.04)
    box((x, y + .5, .62 + zf), (.3, .11, .06), (60, 58, 56), bev=0)

def tree(x, y, s=1, hole_eyes=False):
    T = (54, 40, 32); L = (20, 44, 30)
    cyl((x, y, 1.3 * s), .32 * s, 2.6 * s, T, v=10)
    for a, b, c in ((0, 0, 3.0), (.6, .3, 2.7), (-.6, -.2, 2.8), (.2, -.6, 3.1), (-.3, .5, 3.3)):
        ball((x + a * s, y + b * s, c * s), .8 * s, L, sub=1)
    box((x + .7 * s, y, 2.2 * s), (1.2 * s, .14, .14), T, rot=(0, -20, 0), bev=0)
    if hole_eyes:
        with tag('treeeyes'):
            ball((x - .02, y - .31 * s, 1.2 * s), .16, (4, 4, 6), sc=(1, .3, 1.4))
            eyes(x - .02, y - .36 * s, 1.25 * s, gap=.1, r=.035)

KUBUR_A = ['pocong', 'kunti', 'treeeyes', 'nisan', 'hand']
def kuburan(S=(), diff=()):
    reset()
    box((0, 0, -.1), (6, 6, .2), (36, 50, 34), bev=0, rough=.95)
    for i in range(14):
        box((-3 + i * .46, 2.95, .6), (.05, .05, 1.2), (60, 50, 44), bev=0); box((-2.95, -3 + i * .46, .6), (.05, .05, 1.2), (60, 50, 44), bev=0)
    box((0, 2.95, 1.05), (6, .05, .06), (60, 50, 44), bev=0); box((-2.95, 0, 1.05), (.05, 6, .06), (60, 50, 44), bev=0)
    box((0, 2.95, .4), (6, .05, .06), (60, 50, 44), bev=0); box((-2.95, 0, .4), (.05, 6, .06), (60, 50, 44), bev=0)
    # path
    box((1.6, 0, .005), (.8, 6, .01), (90, 80, 66), bev=0)
    pos = [(-2.0, 1.4), (-.9, 1.4), (-.6, -2.2), (-2.0, -.4), (-.9, -.4), (.2, -.4), (-2.0, -2.2), (-.9, -2.2)]
    for i, (x, y) in enumerate(pos):
        if i == 4 and 'nisan' in S:
            with tag('nisan'): tomb(x, y, zf=1.2, tilt=-25)
        else:
            with dtag('t%d' % i, diff):
                tomb(x, y, c=(120, 120, 118) if not on('t%d' % i, diff) else (150, 110, 80), tilt=8 if i == 6 else 0)
    if 'hand' in S:
        with tag('hand'):
            hand((-.9, -1.75, .1), k=2.0)
    tree(.7, 2.3, 1, hole_eyes='treeeyes' in S)
    if 'kunti' in S:
        with tag('kunti'):
            kunti(1.35, 2.2, 2.05, h=1.3, face=(0, -1))
    if 'pocong' in S:
        with tag('pocong'):
            pocong(-1.45, 1.75, 0, h=1.5)
    # lamp post + flowers
    cyl((2.5, -2.3, 1.2), .05, 2.4, (40, 40, 44), metal=.5)
    ball((2.5, -2.3, 2.45), .16, (255, 220, 150), emit=6)
    with dtag('flower', diff):
        for d in (-.12, 0, .12): ball((.2 + d, -.95, .2), .07, (230, 60, 90) if not on('flower', diff) else (240, 220, 60))
    with dtag('candle', diff):
        cyl((-2.0, -.95, .2), .05, .2, CREAM); ball((-2.0, -.95, .34), .04, (255, 170, 60) if not on('candle', diff) else (80, 160, 255), emit=8)
    lights(warm=(1, .75, .5), warm_loc=(2.5, -2.3, 2.3), warm_e=320, moon=1.6, world=.1)
    bpy.context.scene.world.node_tree.nodes['Background'].inputs['Color'].default_value = (.02, .05, .06, 1)
    camera(loc=(6.4, -7.4, 6.0), look=(-.2, .1, .9), lens=43)

RS_A = ['kunti', 'clock', 'wheel', 'hand', 'door']
def rumahsakit(S=(), diff=()):
    reset()
    room(wall=(170, 196, 186), wall2=(150, 178, 168), floor=(176, 180, 176), tiles=(8, (150, 156, 152)))
    box((0, 2.98, .5), (6, .02, 1.0), (110, 150, 140), bev=0); box((-2.98, 0, .5), (.02, 6, 1.0), (100, 140, 130), bev=0)
    # two beds
    for i, x in enumerate((-1.7, .6)):
        box((x, 1.6, .55), (1.0, 2.0, .2), (230, 232, 236))
        box((x, 1.6, .7), (.95, 1.9, .12), (240, 244, 248))
        box((x, 2.45, .82), (.7, .3, .14), (250, 250, 252), bev=.05)
        for dx in (-.45, .45):
            for dy in (.7, 2.5):
                box((x + dx, dy, .25), (.05, .05, .5), (160, 164, 170), bev=0, metal=.5)
        box((x, 2.62, .9), (1.0, .06, .7), (160, 164, 170), metal=.5)
    # body under sheet on bed 2
    with dtag('sheet', diff):
        ball((.6, 1.4, .85), .4, (180, 200, 220) if not on('sheet', diff) else (230, 190, 120), sc=(1, 2.2, .4))
    # IV pole
    cyl((1.4, 2.2, 1.0), .02, 2.0, (180, 180, 186), metal=.6); box((1.4, 2.2, 1.9), (.18, .05, .3), (200, 230, 240))
    # curtain between beds (rail + cloth) with kunti feet
    box((-.55, 1.6, 3.0), (.04, 2.4, .04), (180, 180, 186), bev=0)
    with dtag('curtain', diff): box((-.55, 1.6, 1.62), (.03, 2.2, 2.7), (120, 170, 190) if not on('curtain', diff) else (200, 140, 170), bev=0)
    if 'kunti' in S:
        with tag('kunti'):
            for dy in (-.12, .12):
                box((-.36, .7 + dy, .07), (.34, .14, .1), (214, 208, 200), bev=.03)
            box((-.47, .7, .3), (.3, .7, .5), (232, 230, 224), bev=.03)
    # wheelchair
    wz = 1.3 if 'wheel' in S else 0
    with tag('wheel' if 'wheel' in S else None):
        for dy in (-.3, .3):
            cyl((2.2, -.9 + dy, .35 + wz), .33, .04, (50, 50, 56), rot=(90, 0, 0), v=20)
        box((2.2, -.9, .55 + wz), (.55, .55, .06), (40, 90, 160)); box((2.45, -.9, .85 + wz), (.06, .55, .6), (40, 90, 160))
    # hand under bed 1
    if 'hand' in S:
        with tag('hand'): hand((-1.7, .42, .05), k=2.0)
    # clock + door on left wall
    with tag('clock' if 'clock' in S else None):
        clock_left(1.5, 3.0, '13' if 'clock' in S else '12')
    box((-2.98, -.5, 1.1), (.05, 1.1, 2.2), (90, 100, 110))
    if 'door' in S:
        with tag('door'):
            box((-2.955, -.5, 1.1), (.02, .95, 2.08), (3, 3, 6), bev=0)
            eyes(-2.93, -.5, 1.6, face='x', gap=.14, r=.05)
    else:
        box((-2.955, -.5, 1.1), (.03, .95, 2.08), (130, 140, 150))
    box((-2.9, -.5, 2.4), (.05, .5, .15), (40, 200, 90), emit=3)
    box((1.2, 2.97, 2.4), (1.1, .04, .9), (60, 70, 80)); box((1.2, 2.94, 2.4), (.95, .02, .75), (14, 22, 44), emit=.5)
    ball((1.45, 2.92, 2.6), .1, (230, 235, 250), emit=4)
    with dtag('sign', diff):
        box((-1.0, 2.96, 3.1), (.9, .03, .32), (200, 40, 40) if not on('sign', diff) else (40, 120, 200)); text((-1.0, 2.94, 3.1), 'ICU', WHITE, size=.2)
    with dtag('chair2', diff):
        cc = (150, 110, 80) if not on('chair2', diff) else (200, 60, 60)
        box((1.2, -1.6, .45), (.5, .5, .05), cc); box((1.2, -1.38, .75), (.5, .05, .6), cc)
    for dx in (-.2, .2):
        for dy in (-.2, .2): box((1.2 + dx, -1.6 + dy, .22), (.04, .04, .44), (70, 70, 76), bev=0)
    with dtag('cab', diff):
        box((-1.7, 2.7, .4), (.5, .4, .8), (220, 222, 226) if not on('cab', diff) else (240, 200, 90))
    lights(warm=(.8, 1, .9), warm_loc=(0, 0, 3.6), warm_e=380, moon=.4, world=.06)
    camera(loc=(6.6, -7.6, 5.7), look=(-.1, .5, 1.25), lens=46)

def grid_pocong(cols, rows, odd, seed=1):
    reset(); random.seed(seed)
    box((0, 0, -.05), (60, 60, .1), (28, 34, 30), bev=0)
    sx, sy = 1.0, 1.15
    for j in range(rows):
        for i in range(cols):
            x = (i - (cols - 1) / 2) * sx + random.uniform(-.08, .08); y = ((rows - 1) / 2 - j) * sy + random.uniform(-.06, .06)
            isO = (i, j) == tuple(odd); C = (226, 222, 212)
            with tag('odd' if isO else None):
                box((x, y, .45), (.42, .38, .9), C, bev=.12)
                ball((x, y, .98), .22, C, sc=(1, 1, 1.1)); cone((x, y, 1.18), .09, 0, .14, C)
                cyl((x, y, .78), .23, .05, (180, 174, 160), v=12)
                ball((x, y - .16, .98), .14, (60, 58, 70), sc=(1, .45, 1.1))
                if isO: eyes(x, y - .25, 1.0, gap=.1, r=.035, e=8)
                else:
                    for d in (-.05, .05): box((x + d, y - .235, 1.0), (.06, .01, .012), (20, 20, 24), bev=0)
    lights(warm=(.8, 1, .85), warm_loc=(0, -2, 6), warm_e=900, moon=1.0, world=.15)
    _grid_cam(cols, rows, sx, sy)

def grid_lilin(cols, rows, odd, seed=1):
    """candles on a dark table; the odd one has an upside-down flame (added 2026-12-21)"""
    reset(); random.seed(seed)
    box((0, 0, -.05), (60, 60, .1), (40, 26, 22), bev=0, rough=.8)
    sx, sy = 1.0, 1.3
    for j in range(rows):
        for i in range(cols):
            x = (i - (cols - 1) / 2) * sx + random.uniform(-.1, .1); y = ((rows - 1) / 2 - j) * sy + random.uniform(-.06, .06)
            h = random.uniform(.55, .75); isO = (i, j) == tuple(odd)
            with tag('odd' if isO else None):
                cyl((x, y, .03), .3, .06, (90, 80, 70), v=20)
                cyl((x, y, .06 + h / 2), .14, h, (236, 228, 205), v=16)
                ball((x + .1, y - .1, .06 + h * .8), .045, (236, 228, 205), sc=(1, 1, 2.2))
                cyl((x, y, .06 + h + .04), .012, .08, (20, 20, 20), v=6, bev=0)
                top = .06 + h + .08
                if isO: cone((x, y, top + .16), .0, .085, .3, (255, 140, 40), emit=2.2, v=12)
                else: cone((x, y, top + .14), .085, .0, .3, (255, 140, 40), emit=2.2, v=12)
    lights(warm=(1, .75, .5), warm_loc=(0, -2, 6), warm_e=900, moon=.8, world=.12)
    _grid_cam(cols, rows, sx, sy)

# ---------------- KAMAR KOS (2026-12-22) ----------------
KOS_A = ['lemari', 'cermin', 'kalender', 'sandal', 'kursi']
def kos(S=(), diff=()):
    reset()
    room(wall=(150, 130, 100), wall2=(132, 114, 88), floor=(170, 150, 120), tiles=(8, (150, 130, 104)))
    # bed (kasur) along back wall, left
    box((-1.4, 1.9, .2), (2.2, 1.6, .4), WOOD2)
    with dtag('sprei', diff):
        box((-1.4, 1.9, .5), (2.1, 1.5, .22), (90, 120, 190) if not on('sprei', diff) else (200, 90, 90), bev=.05)
    box((-2.1, 1.9, .7), (.5, 1.0, .18), (240, 236, 226), bev=.06)
    # wardrobe on left wall (front side)
    wx, wy = -2.6, -1.0
    box((wx, wy, 1.1), (.7, 1.4, 2.2), WOOD)
    if 'lemari' in S:
        with tag('lemari'):
            box((wx + .36, wy + .2, 1.1), (.02, .5, 2.0), (4, 4, 6), bev=0)
            eyes(wx + .38, wy + .2, 1.55, face='x', gap=.12, r=.04)
    else:
        box((wx + .36, wy, 1.1), (.02, .02, 2.0), WOOD2, bev=0)
    box((wx + .37, wy - .15, 1.1), (.04, .05, .2), (200, 190, 140), metal=.6, bev=0)
    box((wx + .37, wy + .15, 1.1), (.04, .05, .2), (200, 190, 140), metal=.6, bev=0)
    # mirror on back wall
    mx = -.1
    box((mx, 2.97, 1.6), (.7, .04, 1.3), WOOD2)
    box((mx, 2.945, 1.6), (.58, .02, 1.18), (170, 190, 200), rough=.05, metal=.6)
    if 'cermin' in S:
        with tag('cermin'):
            box((mx, 2.93, 1.45), (.22, .01, .75), (240, 238, 230), bev=.04, emit=1.2)
            ball((mx, 2.93, 1.92), .13, (240, 238, 230), sc=(1, .1, 1.15), emit=1.2)
            eyes(mx, 2.915, 1.93, gap=.08, r=.025)
    # calendar + window
    with tag('kalender' if 'kalender' in S else None):
        calendar_back(1.1, 2.2, '32' if 'kalender' in S else '14')
    window_back(-1.2, 2.5, w=1.1, h=.9)
    # desk + chair (right)
    with dtag('meja', diff):
        table(1.7, 1.6, top=WOOD if not on('meja', diff) else (60, 120, 90), s=.8)
    with dtag('laptop', diff):
        box((1.7, 1.6, .84), (.5, .35, .03), (40, 44, 52))
        box((1.7, 1.78, 1.0), (.5, .03, .32), (40, 44, 52)); box((1.7, 1.76, 1.0), (.44, .01, .26), (60, 140, 230) if not on('laptop', diff) else (230, 80, 60), emit=1.5)
    if 'kursi' in S:
        with tag("kursi"): chair(1.4, -2.3, rz=170, up=True, zf=-1.7)
    else:
        chair(1.6, .9, rz=170)
    # standing fan
    cyl((.6, -.2, .03), .25, .06, (60, 60, 66), v=20)
    cyl((.6, -.2, .6), .03, 1.1, (200, 200, 206), metal=.4)
    cyl((.6, -.24, 1.2), .3, .08, (90, 170, 220), rot=(90, 0, 0), v=20)
    # sandals: on floor (normal) or stuck high on left wall (anomaly)
    SC = (30, 150, 90)
    if 'sandal' in S:
        with tag('sandal'):
            for dy in (-.15, .15):
                box((-2.96, .6 + dy, 2.9), (.04, .22, .5), SC, bev=.03)
    else:
        for dx in (-.15, .15):
            box((1.0 + dx, -2.2, .03), (.22, .5, .04), SC, bev=.03)
    # rug + gallon
    box((-.6, .2, .006), (1.6, 1.1, .012), (150, 60, 60), bev=0)
    cyl((2.5, -.6, .3), .17, .6, (120, 190, 230), rough=.1)
    lights(warm=(1, .8, .55), warm_loc=(.2, .2, 3.6), warm_e=500, moon=.5, world=.08)
    camera(loc=(6.6, -7.6, 5.8), look=(-.2, .4, 1.3), lens=45)

def grid_pocong_n(cols, rows, odds, seed=1):
    """COUNT mechanic (2026-12-22): several pocong have open red eyes; each tagged o0,o1,..."""
    reset(); random.seed(seed)
    box((0, 0, -.05), (60, 60, .1), (28, 34, 30), bev=0)
    sx, sy = 1.0, 1.15; odds = [tuple(o) for o in odds]
    for j in range(rows):
        for i in range(cols):
            x = (i - (cols - 1) / 2) * sx + random.uniform(-.08, .08); y = ((rows - 1) / 2 - j) * sy + random.uniform(-.06, .06)
            isO = (i, j) in odds; C = (226, 222, 212)
            with tag('o%d' % odds.index((i, j)) if isO else None):
                box((x, y, .45), (.42, .38, .9), C, bev=.12)
                ball((x, y, .98), .22, C, sc=(1, 1, 1.1)); cone((x, y, 1.18), .09, 0, .14, C)
                cyl((x, y, .78), .23, .05, (180, 174, 160), v=12)
                ball((x, y - .16, .98), .14, (60, 58, 70), sc=(1, .45, 1.1))
                if isO: eyes(x, y - .25, 1.0, gap=.1, r=.035, e=8)
                else:
                    for d in (-.05, .05): box((x + d, y - .235, 1.0), (.06, .01, .012), (20, 20, 24), bev=0)
    lights(warm=(.8, 1, .85), warm_loc=(0, -2, 6), warm_e=900, moon=1.0, world=.15)
    _grid_cam(cols, rows, sx, sy)
