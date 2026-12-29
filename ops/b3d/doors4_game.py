"""Playable rounds 14-15 for the site from doors4 (WC sekolah). python3 doors4_game.py <14|15> [samples] -> out/door/<r>-c/m/o/g*.jpg 720x960
14: A ISI+rambut, B aman, C mata merah. 15: A aman, B mata merah, C ISI+rambut."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import doors4 as Q
import doors as D
from doors import *
r=int(sys.argv[1]);S=int(sys.argv[2]) if len(sys.argv)>2 else 14
ROLE={14:[0,1,2],15:[1,2,0]}[r];D.RND[r]=dict(D.RND[9],safe=ROLE.index(1),wall=[(52,138,150),(150,96,120)][r-14],wall2=[(40,112,124),(124,76,98)][r-14])
base=Q.clue
D.clue=lambda q,k,x,safe:base(q,ROLE[k],x,safe)
P,L,G,B=D.build(r);sc=bpy.context.scene
for k in range(3):   # full ghost models so the scare frame works
    if G[k]:
        for o in [o for o in bpy.data.objects if o.name.startswith('zz')]:pass
def gh(k):
    n0=set(bpy.data.objects)
    e=bpy.data.objects.new('gg',None);bpy.context.collection.objects.link(e)
    if ROLE[k]==0:kunti(0,0,0,1.75);eyes(0,-.27,1.62,gap=.13,r=.034,e=12)
    else:pocong(0,0,0,1.75)
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o not in n0 and o is not e:o.parent=e
    return e
d=os.path.dirname(os.path.abspath(__file__))+'/out/door/';os.makedirs(d,exist_ok=True)
sc.render.resolution_x,sc.render.resolution_y=720,960;sc.camera.data.lens=43.7
def go(n,s):out(d+f'{r}-{n}.jpg',s)
go('c',S)
for o in bpy.data.objects:
    if o.get('strip'):o.hide_render=True
for n,u,s in(('m',.42,8),('o',1,S)):
    for e in L:e.rotation_euler[2]=math.radians(105*u)
    go(n,s)
for k in range(3):
    if G[k]:
        e=gh(k);e.location=(XS[k]*.12,-1.95,-.02);go('g%d'%k,10);e.location=(50,50,0)
print('DONE',r)
