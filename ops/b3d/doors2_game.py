"""Playable rounds 11-13 for the site from doors2 (lorong RS). python3 doors2_game.py <11-13> [samples] -> out/door/<r>-c/m/o/g*.jpg 720x960"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import doors2 as Q
import doors as D
from doors import *
for r in (1,2,3):D.RND[10+r]=D.RND[r];Q.CL[10+r]=Q.CL[r]
r=int(sys.argv[1]);S=int(sys.argv[2]) if len(sys.argv)>2 else 18;P,L,G,B=D.build(r);sc=bpy.context.scene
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
        g=G[k];q=tuple(g.location);g.location=(XS[k]*.12,-1.95,-.02);go('g%d'%k,10);g.location=q
print('DONE',r)
