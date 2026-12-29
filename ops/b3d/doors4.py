"""PILIH PINTU #4 (2026-12-28): lorong WC sekolah malam. Pocong (tokoh tetap) kebelet.
A = tulisan ISI + rambut keluar dari bawah pintu, B = KOSONG + lampu nyala (aman), C = KOSONG tapi ada mata merah di lubang angin.
Jawaban kedua: pintunya aman, tapi pocong tidak bisa buka (tangannya terbungkus).
python3 doors4.py bg|spr [samples] [test] -> f9/"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doors as D
import doors3 as D3
from doors import *
OUT = os.path.dirname(os.path.abspath(__file__)) + '/f9/'; os.makedirs(OUT, exist_ok=True)
D.RND[9] = dict(wall=(52, 138, 150), wall2=(40, 112, 124), dado=(232, 236, 226), door=[(226, 120, 34)] * 3, safe=1, lunge=0)
def ghost(kind, x, y):
    e = bpy.data.objects.new('g', None); bpy.context.collection.objects.link(e)
    if x < -1: kunti(x, y, 0, 1.75); eyes(x, y - .27, 1.62, gap=.13, r=.034, e=12)
    else:
        for dx, z, r in ((0, 1.72, .055), (-.22, 1.15, .036), (.24, .95, .036)): eyes(x + dx, y - .1, z, gap=.16 if r > .04 else .12, r=r, e=12)
    return e
D.ghost = ghost
def clue(r, k, x, safe):
    n0 = set(bpy.data.objects); R = random.Random(4)
    if k == 1: strip(x, WARM, 7)
    else: strip(x, (20, 24, 34), .15)
    if k == 0:
        for i in range(150):
            a = x - .34 + .68 * R.random(); y = Y - .05
            L = .3 + .75 * R.random(); b = (a - x) * 40 + R.uniform(-14, 14)
            q = math.radians(b); 
            box((a + math.sin(q) * L / 2, y - math.cos(q) * L / 2, .012 + .012 * R.random()), (.02, L, .014), (8, 7, 10), rot=(0, 0, b), bev=0, rough=.3)
    keep(n0)
    ok = k > 0; c = (24, 150, 70) if ok else (205, 24, 34)
    box((x, Y - .055, 1.32), (.8, .03, .27), WHITE, bev=.02, emit=.3)
    box((x, Y - .075, 1.32), (.74, .02, .21), c, bev=.01, emit=.9)
    text((x, Y - .092, 1.315), 'KOSONG' if ok else 'ISI', WHITE, size=.165 if ok else .2, emit=2)
    box((x, Y - .05, 1.84), (.66, .03, .3), (120, 60, 18), bev=.01); box((x, Y - .062, 1.84), (.58, .02, .22), (255, 206, 120) if k == 1 else (5, 5, 9), bev=0, emit=1.6 if k == 1 else 0)
    if k == 2: eyes(x, Y - .085, 1.84, gap=.24, r=.062, e=14)
D.clue = clue
def props():
    # ember + gayung
    cone((-1.55, .9, .24), .22, .3, .48, (40, 110, 220), v=28); cyl((-1.55, .9, .47), .27, .02, (120, 200, 230), v=28, rough=.05)
    cyl((-1.38, .8, .56), .1, .14, (240, 60, 90), v=20); box((-1.16, .72, .6), (.3, .04, .03), (240, 60, 90), rot=(0, 0, -20), bev=.01)
if __name__ == '__main__':
    mode = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 22
    if mode == 'bg':
        P, Dr, G, B = D.build(9); props(); camera((0, -4.25, 2.95), (0, 1.2, 1.28), 29.5, (720, 1280)); B.data.energy = 100
        for o in list(bpy.data.objects):
            if o.type == 'MESH' and abs(o.location.x) < .01 and abs(o.location.y - 1) < .01 and o.location.z > 2.5: o.hide_render = True
        D3.png(OUT + 'c.jpg', S)
        if 'test' in sys.argv: sys.exit()
        B.data.energy = 14; D3.png(OUT + 'off.jpg', 14); B.data.energy = 100
        for i in range(1, 8):
            for e in (Dr[0], Dr[2]): e.rotation_euler[2] = math.radians(105 * (1 - (1 - i / 7) ** 2.2))
            D3.png(OUT + f'o{i}.jpg', S if i == 7 else 9)
    if mode == 'spr':
        for n, fc in (('p0', 0), ('pl', -26)):
            reset(); pocong(0, 0, 0, 1.7); a = math.radians(fc); D3.rig((-3.4 * math.sin(a), -3.4 * math.cos(a), 1.9), (0, 0, .98), 50, (480, 960)); D3.png(OUT + n + '.png', S, True)
