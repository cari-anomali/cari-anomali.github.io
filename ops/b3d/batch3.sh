cd /home/claude/cari-anomali/b3d
R(){ python3 run.py -- "$@" 2>&1 | grep -E "HITS|rror|Traceback" ; }
R kuburan pocong,kunti,treeeyes,nisan,hand "" $PWD/out/r-kubur.jpg 40
R rumahsakit kunti,clock,wheel,hand,door "" $PWD/out/r-rs.jpg 40
R gpoc:6:7:4:5:9 "" "" $PWD/out/g-pocong.jpg 32
R kuburan "" flower,candle,t1 $PWD/out/d-kubur-a.jpg 32 720x480x52 base
R kuburan "" flower,candle,t1 $PWD/out/d-kubur-b.jpg 32 720x480x52
R rumahsakit "" sign,curtain,cab $PWD/out/d-rs-a.jpg 32 720x480x52 base
R rumahsakit "" sign,curtain,cab $PWD/out/d-rs-b.jpg 32 720x480x52
