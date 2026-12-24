"""TAHAN NAPAS! (kategori 5, 2026-12-24). Original scene by us: warung malam, kita sembunyi di balik etalase.
Lampu nyala = aman (bernapas). Lampu mati = pocong datang (tahan napas).
python3 breath.py <state L|D0|D1|D2|D3> [samples]  -> f7/<state>.jpg 720x1280
L  = lampu nyala, lorong kosong
D0 = lampu mati, lorong kosong
D1 = mati, pocong jauh di pintu | D2 = mati, pocong tengah | D3 = mati, pocong dekat (melongok)"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes import *
import bpy

def shelf(x, side, R):
    """rak warung: 4 tingkat, penuh barang warna-warni (kotak & botol, tanpa merek)"""
    F = (96, 70, 48)
    for z in (.05, .55, 1.05, 1.55, 2.05):
        box((x, 0, z), (.5, 5.0, .04), F, bev=0)
    box((x + side * .25, 0, 1.05), (.03, 5.0, 2.1), (70, 52, 36), bev=0)
    cols = [(220, 60, 50), (240, 190, 40), (60, 140, 220), (60, 170, 90), (230, 120, 40), (200, 200, 210), (170, 70, 160)]
    for z in (.07, .57, 1.07, 1.57):
        y = -2.4
        while y < 2.4:
            w = R.uniform(.12, .22); h = R.uniform(.18, .38); c = R.choice(cols)
            if R.random() < .35: cyl((x, y + w / 2, z + h / 2), w / 2.4, h, c, v=10)
            else: box((x, y + w / 2, z + h / 2), (.3, w * .9, h), c, bev=.01)
            y += w + .02

def build(st):
    reset(); R = random.Random(24)
    # lantai keramik + dinding
    for i in range(6):
        for j in range(14):
            box((-1.5 + (i + .5) * .5, -3.5 + (j + .5) * .5, -.03), (.49, .49, .06), (200, 196, 186) if (i + j) % 2 else (168, 164, 154), bev=0, rough=.35)
    box((0, 3.3, 1.5), (3.2, .1, 3.0), (110, 140, 120), bev=0, rough=.9)            # back wall (hijau)
    for s in (-1, 1): box((s * 1.6, 0, 1.5), (.1, 7.0, 3.0), (98, 126, 108), bev=0, rough=.9)
    box((0, 0, 3.02), (3.3, 7.0, .06), (60, 58, 54), bev=0)
    # pintu belakang terbuka: malam di luar
    box((0, 3.24, 1.05), (.95, .04, 2.1), (8, 10, 22), bev=0, emit=.15)
    for s in (-1, 1): box((s * .5, 3.2, 1.05), (.07, .1, 2.16), (80, 60, 40))
    box((0, 3.2, 2.16), (1.07, .1, .07), (80, 60, 40))
    shelf(-1.25, -1, R); shelf(1.25, 1, R)
    # sachet gantung (renceng) di depan rak
    for k in range(5):
        for s in (-1, 1):
            x = s * .92; y = -1.6 + k * .9
            cyl((x, y, 2.6), .006, .7, (40, 40, 40), bev=0)
            for q in range(6): box((x, y, 2.5 - q * .1), (.12, .01, .09), [(240, 200, 40), (220, 70, 60), (70, 150, 230)][(q + k) % 3], bev=0)
    # etalase (kaca) di depan kamera: kita sembunyi di belakangnya
    box((0, -2.55, .45), (2.6, .5, .9), (120, 86, 56))
    box((0, -2.55, .93), (2.7, .56, .06), (150, 110, 70))
    for x in (-1.1, 1.1): cyl((x, -2.45, 1.03), .06, .14, (255, 230, 150), v=12, rough=.2)   # toples kerupuk
    # pocong
    if st in ('D1', 'D2', 'D3'):
        y = {'D1': 2.7, 'D2': .9, 'D3': -1.6}[st]; h = {'D1': 1.6, 'D2': 1.65, 'D3': 1.7}[st]
        pocong({'D1': 0, 'D2': .15, 'D3': -.2}[st], y, 0, h)
    # lampu
    on = st == 'L'
    cyl((0, .2, 2.95), .01, .3, (20, 20, 20), bev=0)
    ball((0, .2, 2.75), .08, (255, 230, 170) if on else (60, 60, 60), emit=10 if on else 0, sub=3)
    def pt(loc, e, col, r=.2):
        bpy.ops.object.light_add(type='POINT', location=loc); L = bpy.context.object; L.data.energy = e; L.data.color = col; L.data.shadow_soft_size = r
    if on:
        pt((0, .2, 2.6), 260, (1, .82, .6), .15); pt((0, -1.8, 2.2), 60, (1, .85, .7), .6)
    else:
        pt((0, 3.9, 2.4), 260, (.45, .55, 1), .8)       # cahaya bulan dari pintu
        pt((0, -1.0, 2.6), 35, (.45, .5, .9), .8)
        if st == 'D3': pt((-.2, -2.3, 1.2), 14, (.6, .65, 1), .3)
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (.03, .04, .09, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = .15 if on else .05
    camera((0, -3.35, 1.02), (0, 3, 1.28), 23, (720, 1280))

if __name__ == '__main__':
    st = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    d = os.path.dirname(os.path.abspath(__file__)) + '/f7/'; os.makedirs(d, exist_ok=True)
    build(st); render(d + st + '.jpg', S); print('DONE', st)
