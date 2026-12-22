cd /home/claude/cari-anomali/b3d
for r in 8 1 2 3 4 5 6 7 9; do python3 doors_game.py $r 16 2>&1 | grep -E "DONE|rror"; done
python3 run.py -- kos lemari,cermin,kalender,sandal,kursi "" $PWD/out/r-kos-l.jpg 36 960x640x52 2>&1 | grep -E "HITS|rror"
echo ALLDONE
