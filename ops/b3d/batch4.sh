cd /home/claude/cari-anomali/b3d
R(){ python3 run.py -- "$@" 2>&1 | grep -E "HITS|rror|Traceback" ; }
O=$PWD/out
R kuburan pocong,kunti,treeeyes,nisan,hand "" $O/r-kubur-l.jpg 40 960x640x52
R rumahsakit kunti,clock,wheel,hand,door "" $O/r-rs-l.jpg 40 960x640x52
R kitchen clock,fridge,wok,window,hand "" $O/r-dapur-l.jpg 40 960x640x52
R classroom board,flag,chair,window,pocong "" $O/r-kelas-l.jpg 40 960x640x52
R bathroom water,gayung,mirror,steps,hair "" $O/r-mandi-l.jpg 40 960x640x52
R grid:duck:7:5:4:3:3 "" "" $O/g-bebek-l.jpg 32 land
R grid:sandal:6:4:2:1:5 "" "" $O/g-sandal-l.jpg 32 land
R gpoc:8:5:5:3:9 "" "" $O/g-pocong-l.jpg 32 land
R glil:8:4:5:1:24 "" "" $O/g-lilin-l.jpg 32 land
echo ALLDONE
