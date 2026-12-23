"""PILIH PINTU #2 (2026-12-23): lorong rumah sakit malam, petunjuk baru (kabut, genangan air, ikatan kain kafan).
Pintu aman = pintu biasa (ada sandal di depan, cahaya hangat). python3 doors2.py <round 1-3> [samples] -> f6/"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doors as D
from doors import *
from doors import _s
D.RND.update({
 1: dict(wall=(150, 176, 160), wall2=(128, 152, 138), dado=(226, 228, 218), door=[(206, 212, 204)] * 3, safe=1, lunge=0),
 2: dict(wall=(140, 162, 182), wall2=(120, 140, 160), dado=(220, 224, 226), door=[(92, 126, 160)] * 3, safe=0, lunge=2),
 3: dict(wall=(168, 168, 146), wall2=(146, 146, 126), dado=(214, 210, 192), door=[(150, 170, 150)] * 3, safe=2)})
CL = {1: ['mist', 'sd', 'puddle'], 2: ['sd', 'puddle', 'knot'], 3: ['knot', 'mist', 'sd']}
SC = [(60, 120, 210), (220, 80, 70), (240, 190, 60)]
def clue(r, k, x, safe):
    n0 = set(bpy.data.objects); c = CL[r][k]
    strip(x, (190, 220, 255) if c == 'mist' else WARM, 5 if c != 'puddle' else 2)
    if c == 'sd': sandals(x, Y - .62, SC[(k + r) % 3])
    if c == 'mist':  # cold white fog creeping out under the door
        R = random.Random(r * 7 + k)
        for i in range(16):
            ball((x + R.uniform(-.45, .45), Y - .08 - R.uniform(0, .5), .03), R.uniform(.08, .16), (236, 244, 255), sc=(1.6, 1, .35), emit=.8)
    if c == 'puddle':  # dark water seeping out
        ball((x - .05, Y - .3, .003), .42, (12, 22, 34), sc=(1.1, .75, .012), rough=.02, metal=.3)
        for d in (-.3, .25): ball((x + d, Y - .62, .003), .1, (12, 22, 34), sc=(1, .7, .02), rough=.02, metal=.3)
    if c == 'knot':  # tied white shroud knot poking out under the door
        ball((x + .12, Y - .1, .06), .07, (236, 232, 220), sc=(1.2, 1, .8))
        for a in (-30, 25): box((x + .12 + a / 300, Y - .2, .03), (.05, .2, .02), (236, 232, 220), rot=(0, 0, a), bev=.01)
    keep(n0)
D.clue = clue
if __name__ == '__main__':
    r = int(sys.argv[1]); S = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    P, Dr, G, B = D.build(r); d = os.path.dirname(os.path.abspath(__file__)) + '/f6/'; os.makedirs(d, exist_ok=True)
    out(d + f'{r}-on.jpg', S); B.data.energy = 12; out(d + f'{r}-off.jpg', S); B.data.energy = 62
    if r < 3:
        sc = bpy.context.scene; sc.render.resolution_percentage = 75; N = 9
        for o in bpy.data.objects:
            if o.get('strip'): o.hide_render = True
        for i in range(1, N + 1):
            u = 1 - (1 - i / N) ** 2.2
            for e in Dr: e.rotation_euler[2] = math.radians(105 * u)
            out(d + f'{r}-o{i}.jpg', S if i == N else 9)
        g = G[P['lunge']]; x0, y0 = g.location.x, g.location.y
        for i in range(1, 8):
            u = (i / 7) ** 1.6; g.location = (x0 * (1 - u), y0 + (-2.35 - y0) * u, -.02 * u + .12 * abs(math.sin(u * 9))); out(d + f'{r}-j{i}.jpg', 9)
    print('DONE', r)
