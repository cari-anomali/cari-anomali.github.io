"""Playable PILIH PINTU rounds for the site (2026-12-22). python3 doors_game.py <round 1-9> [samples] [test]
Out: out/door/<r>-c.jpg closed, -m.jpg half open, -o.jpg open, -g0/g1/g2.jpg ghost of an unsafe door in your face. 720x960."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import doors as D
from doors import *
from doors import _s
D.RND.update({
 4:dict(wall=(70,92,122),wall2=(58,78,106),dado=(150,120,86),door=[(196,150,70)]*3,safe=2),
 5:dict(wall=(122,96,70),wall2=(104,82,58),dado=(76,44,36),door=[(60,112,96)]*3,safe=0),
 6:dict(wall=(92,110,80),wall2=(78,94,68),dado=(190,170,130),door=[(120,56,86)]*3,safe=1),
 7:dict(wall=(104,72,72),wall2=(88,60,60),dado=(50,44,56),door=[(92,96,110)]*3,safe=2),
 8:dict(wall=(64,100,112),wall2=(54,86,98),dado=(120,80,60),door=[(170,84,52)]*3,safe=1),
 9:dict(wall=(88,84,110),wall2=(74,70,94),dado=(160,140,120),door=[(70,60,52)]*3,safe=0)})
# clues: what the player can see on each door. The safe door is always the ordinary one.
CL={4:['fp','feet','sd'],5:['sd','hair','cloth'],6:['fl','sd','eye'],7:['wide','claw','sd'],8:['knob','','plate'],9:['sd','fl','hair']}
SC=[(200,60,60),(60,150,90),(220,170,50)];BLK=(10,9,12)
import random
def clue2(r,k,x,safe):
    if r<4:return old(r,k,x,safe)
    n0=set(bpy.data.objects);c=CL[r][k];strip(x,WARM,5,feet=1 if c=='feet' else 0)
    if c=='wide':
        n1=set(bpy.data.objects);box((x,Y-.035,.035),(.3,.03,.078),(4,4,6),bev=0);box((x,Y-.2,.006),(.28,.35,.004),(20,14,14),bev=0);_s(n1)
    if c in('sd','fl') or r==9:
        n2=set(bpy.data.objects);sandals(x,Y-.62,SC[(k+r)%3])
        if c=='fl':
            for o in bpy.data.objects:
                if o not in n2:o.location.z+=.4;o.rotation_euler[0]+=.35
    if c=='fp':
        for i in range(5):
            s=1 if i%2 else -1;y=Y-.35-i*.36
            ball((x+s*.1,y,.012),.075,(150,14,20),sc=(.75,1.5,.06));[ball((x+s*.1+d*.034,y+.14,.012),.02,(150,14,20),sc=(1,1,.2)) for d in(-1.3,0,1.3)]
    if c=='hair':
        R=random.Random(r)
        for i in range(34):
            a=R.uniform(-.3,.3);l=R.uniform(.3,.85);box((x+a+R.uniform(-.05,.05),Y-.05-l/2,.012+R.random()*.012),(.016,l,.012),BLK,rot=(0,0,a*55+R.uniform(-14,14)),bev=0,rough=.35)
    if c=='cloth':
        box((x+.12,Y-.24,.014),(.36,.6,.016),(250,248,240),rot=(0,0,9),bev=0,emit=.25);box((x+.17,Y-.5,.03),(.26,.16,.03),(226,220,206),rot=(8,0,24),bev=.01)
    keep(n0)
    if c=='claw':
        for d in(-.18,-.07,.04,.15):box((x+d,Y-.05,1.45),(.03,.014,.7),(20,9,8),rot=(0,14,0),bev=0)
    if c=='eye':
        cyl((x,Y-.05,1.62),.06,.02,(200,170,90),rot=(90,0,0),metal=.8);ball((x,Y-.062,1.62),.038,(255,20,30),sc=(1,.4,1),emit=14)
    elif r==6:
        cyl((x,Y-.05,1.62),.06,.02,(200,170,90),rot=(90,0,0),metal=.8);ball((x,Y-.062,1.62),.038,(10,10,12),sc=(1,.4,1))
    if c=='knob':
        bpy.context.view_layer.update()
        from mathutils import Vector
        for o in list(bpy.data.objects):
            if o.type!='MESH':continue
            m=sum((o.matrix_world@Vector(v) for v in o.bound_box),Vector())/8
            if abs(m.x-(x+.4))<.03 and abs(m.z-1.08)<.05 and o.dimensions.x<.2:o.location.x-=.8
old=D.clue;D.clue=clue2
r=int(sys.argv[1]);S=int(sys.argv[2]) if len(sys.argv)>2 else 20;P,L,G,B=D.build(r);sc=bpy.context.scene
d=os.path.dirname(os.path.abspath(__file__))+'/out/door/';os.makedirs(d,exist_ok=True)
sc.render.resolution_x,sc.render.resolution_y=720,960;sc.camera.data.lens=43.7
if r==8:
    for o in bpy.data.objects:
        if o.type=='FONT' and o.data.body=='C' and o.location.z>2:o.rotation_euler[1]+=math.pi;o.location.z+=0
def go(n,s):out(d+f'{r}-{n}.jpg',s)
go('c',S)
if len(sys.argv)<4:
    for o in bpy.data.objects:
        if o.get('strip'):o.hide_render=True
    for n,u,s in(('m',.42,8),('o',1,S)):
        for e in L:e.rotation_euler[2]=math.radians(105*u)
        go(n,s)
    for k in range(3):
        if G[k]:
            g=G[k];q=tuple(g.location);g.location=(XS[k]*.12,-1.95,-.02);go('g%d'%k,10);g.location=q
print('DONE',r)
