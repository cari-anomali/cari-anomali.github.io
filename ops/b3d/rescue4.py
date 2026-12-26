"""SELAMATKAN #2 (2026-12-26, 5 hal): pocong (tokoh tetap) yang minta tolong sembunyi.
A lemari (mata merah = ada hantu lain), B kolong ranjang (aman), C gorden pendek (kaki kelihatan).
Jawaban kedua: mas kos lari masuk, dia juga mau sembunyi di kolong yang sama (takut pocong).
python3 rescue4.py bg|spr [samples] -> f8/"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rescue as R
from rescue import *
import doors3 as D3
OUT = os.path.dirname(os.path.abspath(__file__)) + '/f8/'; os.makedirs(OUT, exist_ok=True)
if __name__ == '__main__':
    mode = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    if mode == 'bg':
        R.build(1, 'video', 'n'); D3.png(OUT + 'c.jpg', S)
    if mode == 'spr':
        for n, fc in (('p0', 0), ('pl', -26)):
            reset(); pocong(0, 0, 0, 1.7); a = math.radians(fc); D3.rig((-3.4 * math.sin(a), -3.4 * math.cos(a), 1.9), (0, 0, .98), 50, (480, 960)); D3.png(OUT + n + '.png', S, True)
        reset(); R.orang(0, 0); D3.rig((0, -3.6, 1.2), (0, 0, .95), 50, (480, 960)); D3.png(OUT + 'mas.png', S, True)
