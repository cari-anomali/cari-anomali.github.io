# en.html = index.html dengan lapisan bahasa Inggris (js/en.js). Jalankan ulang setiap index.html berubah: python3 ops/en.py
import re
s=open('index.html',encoding='utf-8').read()
# Pintu ke versi Inggris di index.html (bendera + EN). Dipasang sekali; kalau index.html diganti, dipasang lagi. Bagian lain index.html tidak disentuh.
FLAG_EN='<svg viewBox="0 0 60 40" width="27" height="18" style="border-radius:3px;flex:none" aria-hidden="true"><path fill="#1c3f94" d="M0 0h60v40H0z"/><path stroke="#fff" stroke-width="8" d="M0 0l60 40M60 0L0 40"/><path stroke="#d3202f" stroke-width="3" d="M0 0l60 40M60 0L0 40"/><path stroke="#fff" stroke-width="13" d="M30 0v40M0 20h60"/><path stroke="#d3202f" stroke-width="8" d="M30 0v40M0 20h60"/></svg>'
FLAG_ID='<svg viewBox="0 0 60 40" width="27" height="18" style="border-radius:3px;flex:none" aria-hidden="true"><path fill="#fff" d="M0 0h60v40H0z"/><path fill="#d3202f" d="M0 0h60v20H0z"/></svg>'
PINTU='<style>#ln{color:#fff;text-decoration:none}@media (max-width:430px){#home .bar{gap:4px;padding:8px 9px}#home .pill{padding:0 8px;min-width:36px;gap:4px}#home .logo{font-size:19px}}</style><a class="pill" id="ln" href="en.html" hreflang="en" lang="en" aria-label="Play in English" title="English">'+FLAG_EN+'EN</a>'
BAR='<span class="sp"></span><button class="pill" data-a="info"'
if 'id="ln"' not in s:
    assert s.count(BAR)==1,'home bar not found'; s=s.replace(BAR,'<span class="sp"></span>'+PINTU+'<button class="pill" data-a="info"')
    open('index.html','w',encoding='utf-8').write(s)
# Tombol „Lapor masalah" (js/lapor.js) di index.html dan klasik.html. Dipasang sekali; kalau file diganti, dipasang lagi.
LAPOR='<script src="js/lapor.js?v=1" data-game="cari-anomali" data-bg="#10142a" data-ink="#fff" data-line="#38427a" data-field="#0b0f20" data-on="#ffd23f" data-onink="#111" data-go="#ffd23f" data-goink="#111" data-ring="#fff"></script>'
def lapor(t,f):
    if 'js/lapor.js' in t: return t
    i=t.rfind("<script>(function(){try{var S='siapasalah'"); assert i>0,f+': visit counter not found'
    t=t[:i]+LAPOR+t[i:]; open(f,'w',encoding='utf-8').write(t); return t
s=lapor(s,'index.html'); lapor(open('klasik.html',encoding='utf-8').read(),'klasik.html')
def r(a,b,n=1):
    global s
    assert a in s,a; s=s.replace(a,b)
def rx(p,b,fl=0):
    global s
    s,n=re.subn(p,lambda m:b,s,count=1,flags=fl); assert n==1,p
r('<html lang="id">','<html lang="en">')
rx(r'<title>.*?</title>','<title>Cari Anomali – Find What Is Wrong. 3D Horror Puzzles in Your Browser</title>',re.S)
rx(r'<meta name="description" content="[^"]*">','<meta name="description" content="Something is wrong in this room. You have 30 seconds. 728 3D horror levels across 26 real places in Indonesia, 7 ways to play, solo or 2–8 players. Free, in the browser.">')
r('<link rel="canonical" href="https://cari-anomali.github.io/">','<link rel="canonical" href="https://cari-anomali.github.io/en.html"><link rel="alternate" hreflang="id" href="https://cari-anomali.github.io/"><link rel="alternate" hreflang="en" href="https://cari-anomali.github.io/en.html">')
r('<meta property="og:url" content="https://cari-anomali.github.io/">','<meta property="og:url" content="https://cari-anomali.github.io/en.html">')
rx(r'<meta property="og:title" content="[^"]*"><meta property="og:description" content="[^"]*">','<meta property="og:title" content="Cari Anomali: something in this room is wrong"><meta property="og:description" content="728 3D horror levels. 30 seconds each. Play solo or race your friends.">')
rx(r'<script type="application/ld\+json">.*?</script>','',re.S)
rx(r"<script>\(function\(\)\{var h=location\.hash.*?</script>",'',re.S)
r(PINTU[PINTU.index('<a '):],'<a class="pill" id="ln" href="./" hreflang="id" lang="id" aria-label="Main dalam bahasa Indonesia" title="Bahasa Indonesia">'+FLAG_ID+'ID</a>')
ab='''<div id="ab"><section class="bx"><h1>Cari Anomali: find what is wrong</h1><details name="q" open><summary>What is it?</summary><p>“Cari anomali” is Indonesian for “find the anomaly”. Every level is a small 3D scene set in one of 26 real places in Indonesia. Something in it is wrong. You have 30 seconds.</p></details><details name="q"><summary>What is the Night Shift?</summary><p>Seven hours, seven places, all seven ways to play, and three candles. Get caught and one goes out. Reach 6 AM and the next night opens. There are five, each harder: faster, darker, fewer candles. Everyone gets the same nights today. Tomorrow they change.</p></details><details name="q"><summary>How many levels?</summary><p>728: 26 places × 7 ways to play × 4 styles (Still, Moving, Scale, Screen).</p></details><details name="q"><summary>What are the 7 ways to play?</summary><p>Find what is wrong (put the sound on: whispers come from its side), scan for the odd one, track the red-eyed one, pick the safe path, hide, hold your breath, and recall what changed.</p></details><details name="q"><summary>How do I race my friends?</summary><p>Press PARTY, create a room and share the link. 2 to 8 players start the same level together. The fastest one wins. No account needed.</p></details><details name="q"><summary>Are these places really haunted?</summary><p>No. All stories and ghosts are fiction. The places are here for their atmosphere.</p></details><nav><a href="./">Bahasa Indonesia</a><a href="https://www.youtube.com/@carianomaliid">YouTube</a><a href="privacy-en.html">Privacy</a></nav><button class="big s" data-a="x" style="flex:none">Close</button></section></div>
'''
s,n=re.subn(r'<div id="ab">.*?</section></div>\n',lambda m:ab,s,count=1,flags=re.S); assert n==1,'part of index.html not found'
r('<script src="js/three.min.js','<script src="js/en.js?v=3"></script><script src="js/three.min.js')
# hanya untuk en.html: suara baru (snd.js), Night Shift dan pesan hasil (plus.js, plus.css), gambar kecil dengan papan bahasa Inggris (t/en/)
s,n=re.subn(r'(<script src="js/app\.js[^>]*></script>)',r'\1<script src="js/snd.js?v=2"></script><script src="js/plus.js?v=3"></script>',s,count=1); assert n==1,'part of index.html not found'
r('</head>','<link rel="stylesheet" href="js/plus.css?v=4"></head>')
r('https://cari-anomali.github.io/og.png','https://cari-anomali.github.io/og-en.jpg')
r('<span>Kerja sama, sponsor, dan promosi merek: <a href="mailto:b2blinktw@gmail.com">b2blinktw@gmail.com</a></span> <span>Ceritakan siapa Anda, apa yang ingin dipromosikan, dan kapan.</span>','<span>Partnerships, sponsorships, brand deals: <a href="mailto:b2blinktw@gmail.com">b2blinktw@gmail.com</a></span> <span>Tell us who you are, what you’d like to promote, and when.</span>')
open('en.html','w',encoding='utf-8').write(s)
