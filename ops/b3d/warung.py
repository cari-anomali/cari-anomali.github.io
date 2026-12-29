"""CARI 3 ANOMALI (2026-12-30, kategori 1 ruang 3D): warung kelontong malam. Pemandangan dan model buatan sendiri.
Video: anomali = jam angka 13, galon melayang, tangan dari karung beras; kejutan = kulkas pelan-pelan ganti warna (merah -> biru).
Game 026: tanpa anomali tetap, 3 benda berubah pelan-pelan (kulkas, taplak meja, payung).
python3 warung.py vid [samples] [pct] | game [samples] | spr -> f11/"""
import sys,os,math,random,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes import *
import doors as D, doors3 as D3
OUT=os.path.dirname(os.path.abspath(__file__))+'/f11/';os.makedirs(OUT,exist_ok=True)
Y=1.6
PAL=[(240,80,40),(250,200,50),(60,170,90),(50,130,220),(230,70,140),(240,236,220),(140,70,190),(40,180,190)]
def shelf(x,z,w,seed,kind):
    R=random.Random(seed);box((x,Y-.22,z),(w,.42,.05),WOOD)
    q=x-w/2+.1
    while q<x+w/2-.09:
        c=PAL[R.randrange(8)]
        if kind=='k':h=R.choice((.2,.26,.32));b=.17;box((q+b/2-.03,Y-.24,z+.025+h/2),(b,.2,h),c,bev=.012);box((q+b/2-.03,Y-.345,z+.03+h*.5),(b*.7,.01,h*.4),WHITE,bev=0)
        elif kind=='b':b=.15;cyl((q+b/2-.03,Y-.24,z+.18),.055,.3,c,v=14,rough=.15);cyl((q+b/2-.03,Y-.24,z+.36),.026,.08,WHITE,v=10)
        else:b=.21;cyl((q+b/2-.03,Y-.24,z+.13),.085,.2,c,v=18,rough=.3,metal=.3);cyl((q+b/2-.03,Y-.24,z+.13),.087,.09,WHITE,v=18)
        q+=b+.012
def warung(S=(),kul=(214,30,40),tap=(250,196,40),pay=(40,150,90),pc=False):
    reset();W=5.2
    for i in range(12):
        for j in range(16):box((-W/2+(i+.5)*W/12,Y-(j+.5)*W/12,-.03),(W/12-.01,W/12-.01,.06),(150,140,126) if (i+j)%2 else (122,72,56),bev=0,rough=.35)
    box((0,Y+.05,2.6),(W,.1,5.2),(44,128,130),bev=0,rough=.9);box((0,Y-.01,.45),(W,.04,.9),(232,220,186),bev=0,rough=.7)
    for s in(-1,1):box((s*(W/2+.05),-1.4,2.6),(.1,6.4,5.2),(36,106,110),bev=0,rough=.9);box((s*(W/2-.01),-1.4,.45),(.04,6.4,.9),(210,198,166),bev=0)
    for q in range(6):box((-W/2+q*W/5,Y-.03,2.6),(.05,.05,5.2),(30,90,94),bev=0)
    # rak kiri
    for x in(-2.42,-.5):box((x,Y-.22,1.55),(.06,.42,2.5),WOOD2)
    shelf(-1.46,1.25,1.86,3,'c');shelf(-1.46,1.82,1.86,8,'b');shelf(-1.46,2.42,1.86,5,'k');box((-1.46,Y-.22,2.84),(1.98,.44,.06),WOOD2)
    # renceng sachet
    for k,x in enumerate((-2.1,-1.72,-1.34,-.96)):
        for i in range(5):box((x,Y-.5,3.62-i*.17),(.15,.012,.15),PAL[(k*3+1)%8],bev=.004,rot=(0,(-1)**i*4,0),rough=.25);box((x,Y-.508,3.62-i*.17),(.09,.008,.06),WHITE,bev=0)
    box((-1.53,Y-.5,3.74),(1.5,.03,.03),(200,200,205),metal=.6)
    # jam
    CX,CZ=.3,2.95
    with tag('jam' if 'jam' in S else None):
        cyl((CX,Y-.05,CZ),.46,.08,(40,30,40),rot=(90,0,0),v=40);cyl((CX,Y-.1,CZ),.4,.04,CREAM,rot=(90,0,0),v=40,emit=.25)
    for n in range(1,13):
        a=math.radians(n*30);s=str(n) if not('jam' in S and n==12) else '13'
        text((CX+math.sin(a)*.31,Y-.125,CZ+math.cos(a)*.31),s,INK if s!='13' else (200,10,20),size=.135 if s!='13' else .2)
    box((CX+.06,Y-.13,CZ+.07),(.035,.01,.2),INK,rot=(0,40,0),bev=0);box((CX-.09,Y-.135,CZ-.03),(.026,.01,.25),INK,rot=(0,70,0),bev=0)
    # papan
    box((.3,Y-.04,2.05),(.92,.04,.5),(250,220,70),bev=.01,emit=.12);text((.3,Y-.07,2.16),'HUTANG?',(190,20,30),size=.17);text((.3,Y-.07,1.94),'BESOK YA',(20,24,40),size=.15)
    # kulkas
    KX=1.5;k2=[int(v*.7) for v in kul]
    with tag('kulkas'):
        box((KX,Y-.42,1.25),(1.2,.8,2.4),kul,bev=.05,rough=.25)
    box((KX,Y-.83,1.12),(1.0,.03,1.72),(18,26,34),bev=.01,rough=.1);box((KX,Y-.845,1.12),(.94,.012,1.66),(150,210,235),bev=0,emit=.5)
    box((KX,Y-.84,2.2),(1.08,.04,.32),WHITE,bev=.01,emit=.3);text((KX,Y-.87,2.2),'ES DINGIN',kul,size=.17)
    R=random.Random(2)
    for z in(.36,.78,1.2,1.62):
        box((KX,Y-.87,z),(.94,.05,.025),(220,225,230),bev=0)
        for i in range(7):
            c=PAL[(i*3+int(z*10))%8];cyl((KX-.39+i*.13,Y-.9,z+.13),.045,.2,c,v=12,rough=.15);cyl((KX-.39+i*.13,Y-.9,z+.26),.02,.07,WHITE,v=8)
    box((KX-.47,Y-.9,1.12),(.05,.07,.5),(225,225,230),metal=.6)
    # meja etalase + taplak + toples
    MX,MY=-1.35,.25
    with tag('taplak'):
        box((MX,MY,.93),(1.75,.62,.05),tap,bev=.01);box((MX,MY-.32,.72),(1.75,.02,.44),tap,bev=.005)
    for i in range(9):ball((MX-.8+i*.2,MY-.33,.5),.1,tap,sc=(1,.12,.6))
    for i in range(6):
        for j in range(2):box((MX-.73+i*.29+(j*.14),MY-.334,.84-j*.17),(.09,.006,.09),WHITE,bev=0)
    box((MX,MY,.44),(1.66,.52,.88),WOOD2)
    for i,(c,h) in enumerate((((230,120,40),.3),((250,220,120),.36),((200,60,80),.3),((130,80,50),.34))):
        x=MX-.63+i*.42;cyl((x,MY,.955+h/2),.15,h,c,v=22,rough=.2);cyl((x,MY,.955+h+.03),.155,.07,[(210,30,40),(40,120,210),(40,150,90),(240,200,60)][i],v=22)
    # payung bersandar
    with tag('payung'):
        cone((.72,Y-.28,.72),.03,.15,.95,pay,rot=(0,9,0),v=14)
    cyl((.8,Y-.28,1.28),.022,.3,WOOD,rot=(0,9,0));ball((.82,Y-.28,1.45),.05,WOOD)
    # karung beras
    def sack(x,y,c,t):
        box((x,y,.36),(.6,.46,.7),c,bev=.12,rough=.95);text((x,y-.24,.36),t,(190,30,40),size=.15)
        cyl((x,y,.71),.24,.06,(180,160,120),v=16);ball((x,y,.7),.23,(246,244,236),sc=(1,.85,.35),sub=3)
    sack(.42,-.35,(226,214,186),'BERAS')
    if 'tangan' in S:
        with tag('tangan'):
            C=(150,196,140);x,y=.42,-.38
            cyl((x,y,.95),.075,.42,C,v=12)
            ball((x,y,1.22),.125,C,sc=(1.05,.55,1.1),sub=3)
            for i,a in enumerate((-30,-10,10,30)):
                q=math.radians(a);cyl((x+math.sin(q)*.2,y,1.22+math.cos(q)*.2),.03,.2,C,rot=(0,a,0),v=10);ball((x+math.sin(q)*.31,y,1.22+math.cos(q)*.31),.032,C)
            q=math.radians(-78);cyl((x+math.sin(q)*.16,y,1.2+math.cos(q)*.16),.03,.15,C,rot=(0,-78,0),v=10)
    # galon
    gx,gy,gz=(1.12,-.35,2.8) if 'galon' in S else (.98,-.35,0)
    with tag('galon' if 'galon' in S else None):
        cyl((gx,gy,gz+.27),.2,.5,(90,180,240),v=26,rough=.08,rot=(0,14 if gz else 0,0));cyl((gx+(.08 if gz else 0),gy,gz+.6),.065,.14,(30,90,190),v=16,rot=(0,14 if gz else 0,0))
        for z in(.14,.27,.4):cyl((gx,gy,gz+z),.207,.025,(60,150,220),v=26,rot=(0,14 if gz else 0,0))
    if pc:
        pocong(-1.35,1.0,0,1.75)
    # lampu
    cyl((-.35,-.2,4.4),.012,1.6,(20,20,20),bev=0);ball((-.35,-.2,3.52),.1,(255,226,160),emit=10,sub=3);cone((-.35,-.2,3.68),.27,.06,.17,(200,60,40))
    D.spot((-.35,-.35,3.3),150,(1,.82,.58),.2);D.spot((1.6,-1.6,1.6),26,(.65,.82,1),.5);D.spot((-1.5,-3,2.4),60,(1,.86,.72),.8)
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs['Color'].default_value=(.1,.12,.25,1);b.inputs['Strength'].default_value=.35
if __name__=='__main__':
    m=sys.argv[1];S=int(sys.argv[2]) if len(sys.argv)>2 else 24;pct=int(sys.argv[3]) if len(sys.argv)>3 else 100
    RED2,BLU=(214,30,40),(24,96,214)
    if m=='vid':
        for n,k in(('a',RED2),('b',BLU)):
            if len(sys.argv)>4 and n not in sys.argv[4]:continue
            warung(('jam','galon','tangan'),k);camera((.12,-6.1,2.5),(.12,1.2,1.62),34,(720,1280));bpy.context.scene.render.resolution_percentage=pct
            h=hits();json.dump(h,open(OUT+'vid.json','w'));print(h);D3.png(OUT+n+'.jpg',S)
    if m=='game':
        for n,a in(('a',{}),('b',dict(kul=BLU,tap=(120,60,190),pay=(230,60,130)))):
            warung((),pc=True,**a)
            for f,cam in(('',((0,-6.3,2.3),(0,1.2,1.5),38,(720,960))),('-l',((0,-6.4,2.2),(0,1.2,1.48),50,(960,640)))):
                c=camera(*cam);bpy.context.scene.render.resolution_percentage=pct;json.dump(hits(),open(OUT+f'g{f}.json','w'));D3.png(OUT+f'g{n}{f}.jpg',S)
    if m=='spr':
        for n,fc in(('p0',0),('pl',-26),('pr',26)):
            reset();pocong(0,0,0,1.7);a=math.radians(fc);D3.rig((-3.4*math.sin(a),-3.4*math.cos(a),1.9),(0,0,.98),50,(480,960));D3.png(OUT+n+'.png',S,True)
