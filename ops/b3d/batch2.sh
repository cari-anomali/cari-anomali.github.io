cd /home/claude/cari-anomali/b3d
R(){ python3 run.py -- "$@" 2>&1 | grep -E "RENDER|HITS|rror|Traceback" ; }
R kitchen "" door,poster,chair $PWD/out/d-dapur-a.jpg 32 720x480x52 base
R kitchen "" door,poster,chair $PWD/out/d-dapur-b.jpg 32 720x480x52
R classroom "" globe,bin,chairc $PWD/out/d-kelas-a.jpg 32 720x480x52 base
R classroom "" globe,bin,chairc $PWD/out/d-kelas-b.jpg 32 720x480x52
R bathroom "" bdoor,towel,bucket $PWD/out/d-mandi-a.jpg 32 720x480x52 base
R bathroom "" bdoor,towel,bucket $PWD/out/d-mandi-b.jpg 32 720x480x52
echo ALLDONE
