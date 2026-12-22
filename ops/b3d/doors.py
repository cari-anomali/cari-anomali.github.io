"""PILIH PINTU: lorong kos, 3 pintu, petunjuk di celah pintu. Original scene."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes import *
import bpy,math
XS=(-1.32,0,1.32);DW=1.0;DH=2.15;Y=3.0
RND={
 1:dict(wall=(58,104,98),wall2=(48,88,84),dado=(196,176,120),door=[(150,62,48)]*3,safe=2,lunge=0),
 2:dict(wall=(120,84,110),wall2=(100,68,94),dado=(70,48,72),door=[(52,84,120)]*3,safe=0,lunge=2),
 3:dict(wall=(98,100,62),wall2=(82,84,52),dado=(60,54,40),door=[(86,58,40)]*3,safe=1,lunge=0)}
def ghost(kind,x,y):
    n0=set(bpy.data.objects)
    (pocong if kind=='p' else kunti)(x,y,0,1.75)
    if kind=='k': eyes(x,y-.27,1.62,gap=.13,r=.034,e=12)
    g=[o for o in bpy.data.objects if o not in n0]
    e=bpy.data.objects.new('g',None);bpy.context.collection.objects.link(e);e.location=(x,y,0)
    bpy.context.view_layer.update()
    for o in g:o.parent=e;o.matrix_parent_inverse=e.matrix_world.inverted()
    return e
def spot(loc,e,c,r=.15):
    bpy.ops.object.light_add(type='POINT',location=loc);L=bpy.context.object;L.data.energy=e;L.data.color=c;L.data.shadow_soft_size=r;return L
def build(r):
    P=RND[r];reset();W=4.3
    # corridor
    n=10
    for i in range(n):
        for j in range(16):
            box((-W/2+(i+.5)*W/n,Y-(j+.5)*W/n,-.03),(W/n-.012,W/n-.012,.06),(176,160,136) if (i+j)%2 else (112,66,52),bev=0,rough=.28)
    for s in(-1,1):
        box((s*(W/2+.05),-.5,1.6),(.1,7.2,3.2),P['wall2'],bev=0,rough=.9)
        box((s*(W/2-.01),-.5,.5),(.04,7.2,1.0),P['dado'],bev=0,rough=.6)
    box((0,-.5,3.25),(W+.2,7.2,.1),(70,66,60),bev=0,rough=.95)
    for y in(2,.4,-1.2):box((0,y,3.17),(W,.14,.12),(52,40,32),bev=0)
    # back wall pieces
    ed=[-W/2]+[v for x in XS for v in(x-DW/2,x+DW/2)]+[W/2]
    for a,b in((ed[0],ed[1]),(ed[2],ed[3]),(ed[4],ed[5]),(ed[6],ed[7])):
        if b-a>.01:
            box(((a+b)/2,Y+.08,DH/2),(b-a,.16,DH),P['wall'],bev=0,rough=.9);box(((a+b)/2,Y-.01,.5),(b-a,.03,1.0),P['dado'],bev=0,rough=.6)
    box((0,Y+.08,(3.2+DH)/2),(W,.16,3.2-DH),P['wall'],bev=0,rough=.9)
    doors=[];gh=[None]*3
    for k,x in enumerate(XS):
        safe=k==P['safe']
        for s in(-1,1):box((x+s*(DW/2+.035),Y-.02,DH/2),(.09,.24,DH),WOOD2)
        box((x,Y-.02,DH+.045),(DW+.16,.24,.09),WOOD2)
        # inside
        c=(250,214,140) if safe else (44,14,18)
        box((x,Y+2.4,1.3),(1.3,.05,2.6),c,bev=0,emit=.9 if safe else 0)
        for s in(-1,1):box((x+s*.64,Y+1.25,1.3),(.04,2.3,2.6),(206,170,110) if safe else (36,16,20),bev=0)
        box((x,Y+1.25,-.02),(1.3,2.3,.05),(170,130,90) if safe else (30,16,18),bev=0)
        box((x,Y+1.25,2.62),(1.3,2.3,.05),(120,100,80) if safe else (20,10,12),bev=0)
        if safe:
            spot((x,Y+1.3,2.2),70,(1,.8,.45),.3)
            ball((x,Y+2.36,1.35),.34,(255,190,70),sc=(1,.1,1),emit=7,sub=3)
            box((x,Y+2.34,.55),(1.2,.02,.9),(70,130,84),bev=0);box((x,Y+2.32,.4),(.5,.02,.8),(226,206,160),bev=0)
            box((x,Y+1.6,2.2),(.74,.04,.24),(20,150,80),emit=1.6);text((x,Y+1.57,2.2),'KELUAR',WHITE,size=.15,emit=3)
        else:
            spot((x-.35,Y+.9,2.0),16,(1,.12,.1),.2);spot((x+.3,Y+.35,1.4),5,(.7,.8,1),.2)
            gh[k]=ghost('p' if (k+r)%2 else 'k',x,Y+1.15)
        # door leaf
        n0=set(bpy.data.objects);C=P['door'][k]
        box((x,Y+.02,DH/2+.05),(DW-.02,.06,DH-.1),C,rough=.45)
        for z,h in((1.55,.8),(.62,.72)):
            box((x,Y-.018,z),(DW-.3,.02,h),[int(v*.78) for v in C],bev=.02,rough=.5);box((x,Y-.03,z),(DW-.42,.02,h-.12),C,bev=.02,rough=.5)
        ball((x+.4,Y-.07,1.08),.055,(222,186,90),metal=.9,rough=.25);cyl((x+.4,Y-.02,1.08),.07,.02,(222,186,90),rot=(90,0,0),metal=.9)
        clue(r,k,x,safe)
        leaf=[o for o in bpy.data.objects if o not in n0 and not o.get('stay')]
        e=bpy.data.objects.new('h%d'%k,None);bpy.context.collection.objects.link(e);e.location=(x-DW/2,Y+.02,0);bpy.context.view_layer.update()
        for o in leaf:o.parent=e;o.matrix_parent_inverse=e.matrix_world.inverted()
        doors.append(e)
        # plate
        cyl((x,Y-.08,DH+.42),.25,.05,(255,210,63),rot=(90,0,0),v=32,emit=.7);text((x,Y-.115,DH+.41),'ABC'[k],(14,14,20),size=.36,ext=.015)
    # bulb
    cyl((0,1.0,2.98),.012,.45,(20,20,20),bev=0);ball((0,1.0,2.7),.085,(255,226,160),emit=9,sub=3);cone((0,1.0,2.83),.2,.05,.13,(40,90,80))
    B=spot((0,.95,2.5),62,(1,.78,.5),.12);F=spot((0,-2.6,1.6),13,(.55,.66,1),.8)
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs['Color'].default_value=(.03,.04,.09,1);w.node_tree.nodes['Background'].inputs['Strength'].default_value=.12
    camera((0,-3.35,1.62),(0,3,1.42),32.8,(720,1280))
    return P,doors,gh,B
def keep(n0):
    for o in bpy.data.objects:
        if o not in n0:o['stay']=1
def strip(x,c,e,feet=0):
    n1=set(bpy.data.objects)
    box((x,Y-.012,.035),(DW-.04,.03,.075),c,bev=0,emit=e);box((x,Y-.2,.003),(DW-.1,.34,.004),c,bev=0,emit=e*.16)
    if feet:
        for d in(-.13,.13):box((x+d,Y-.035,.035),(.15,.03,.078),(4,4,6),bev=0);box((x+d,Y-.2,.006),(.13,.35,.004),(20,14,14),bev=0)
    _s(n1)
def _s(n1):
    for o in bpy.data.objects:
        if o not in n1:o['strip']=1
def print_hand(x,z,rz=0,c=(150,12,20)):
    y=Y-.045;k=1.5
    ball((x,y,z),.075*k,c,sc=(1,.08,1.1))
    for i,a in enumerate((-32,-11,9,28)):
        q=math.radians(a+rz);box((x+math.sin(q)*.145*k,y,z+math.cos(q)*.145*k),(.032*k,.012,.12*k),c,rot=(0,a+rz,0),bev=.004)
    q=math.radians(-78+rz);box((x+math.sin(q)*.105*k,y,z+math.cos(q)*.105*k),(.034*k,.012,.09*k),c,rot=(0,-78+rz,0),bev=.004)
def sandals(x,y,c):
    for d,l in((-.11,1),(.11,0)):
        box((x+d,y,.03),(.13,.32,.035),c,bev=.03);box((x+d,y+.06,.06),(.11,.03,.03),WHITE,bev=.01)
WARM=(255,190,90)
def clue(r,k,x,safe):
    n0=set(bpy.data.objects)
    if r==1:
        if k==0:strip(x,(255,20,24),7)
        if k==1:strip(x,(60,20,24),.3)
        if k==2:strip(x,WARM,6);sandals(x,Y-.62,(40,120,210))
        keep(n0)
        if k==1:
            for d in(-.16,-.05,.06,.17):box((x+d,Y-.05,1.5),(.028,.014,.62),(24,10,8),rot=(0,14,0),bev=0)
    if r==2:
        if k==0:strip(x,WARM,6)
        if k==1:strip(x,WARM,6)
        if k==2:strip(x,WARM,6,feet=1)
        keep(n0)
        if k==1:print_hand(x-.05,1.5,-10)
    if r==3:
        strip(x,WARM,5,feet=1 if k==2 else 0)
        sandals(x,Y-.62,[(200,60,60),(60,150,90),(220,170,50)][k])
        keep(n0)
        for kk in(1,):
            cyl((x,Y-.05,1.62),.05,.02,(200,170,90),rot=(90,0,0),metal=.8);ball((x,Y-.062,1.62),.03,(255,20,30) if k==0 else (10,10,12),sc=(1,.4,1),emit=14 if k==0 else 0)
def out(p,s=26):
    sc=bpy.context.scene;sc.render.use_persistent_data=True;render(p,s)
if __name__=='__main__':
    r=int(sys.argv[1]);mode=sys.argv[2];S=int(sys.argv[3]) if len(sys.argv)>3 else 26
    P,D,G,B=build(r);d=os.path.dirname(os.path.abspath(__file__))+'/f3/';os.makedirs(d,exist_ok=True)
    if mode=='test':
        bpy.context.scene.render.resolution_percentage=100;out(d+f't{r}a.jpg',S)
        for e in D:e.rotation_euler[2]=math.radians(105)
        out(d+f't{r}b.jpg',S)
    else:
        out(d+f'{r}-on.jpg',S);B.data.energy=12;out(d+f'{r}-off.jpg',S);B.data.energy=62
        if r<3:
            sc=bpy.context.scene;sc.render.resolution_percentage=75
            N=9
            for o in bpy.data.objects:
                if o.get('strip'):o.hide_render=True
            for i in range(1,N+1):
                u=1-(1-i/N)**2.2
                for e in D:e.rotation_euler[2]=math.radians(105*u)
                out(d+f'{r}-o{i}.jpg',S if i==N else 9)
            g=G[P['lunge']];x0,y0=g.location.x,g.location.y
            for i in range(1,8):
                u=(i/7)**1.6;g.location=(x0*(1-u)**1.0,y0+(-2.35-y0)*u,.0-.02*u+.12*abs(math.sin(u*9)));out(d+f'{r}-j{i}.jpg',9)
