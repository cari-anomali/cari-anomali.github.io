import sys,json
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import scenes
from lib import hits,render
import bpy
a=sys.argv[sys.argv.index('--')+1:]
name,S,diff,out,smp=a[0],[x for x in a[1].split(',') if x],[x for x in a[2].split(',') if x],a[3],int(a[4])
res=a[5] if len(a)>5 else ''
if res=='land': scenes.LAND['on']=True;res=''
if name.startswith('glil'):
    _,c,rr,ox,oy,seed=name.split(':');scenes.grid_lilin(int(c),int(rr),(int(ox),int(oy)),int(seed))
elif name.startswith('gpn'):
    _,c,rr,seed,od=name.split(':');scenes.grid_pocong_n(int(c),int(rr),[tuple(map(int,p.split('.'))) for p in od.split('_')],int(seed))
elif name.startswith('gpoc'):
    _,c,rr,ox,oy,seed=name.split(':');scenes.grid_pocong(int(c),int(rr),(int(ox),int(oy)),int(seed))
elif name.startswith('grid'):
    _,kind,c,r,ox,oy,seed=name.split(':');scenes.grid3d(kind,int(c),int(r),(int(ox),int(oy)),int(seed))
else:
    scenes.APPLY['on']=not (len(a)>6 and a[6]=='base')
    getattr(scenes,name)(S,diff)
if res:
    w,h,lens=res.split('x');sc=bpy.context.scene;sc.render.resolution_x=int(w);sc.render.resolution_y=int(h);sc.camera.data.lens=float(lens)
h=hits(maxr=72 if name.startswith(('grid','gpoc','glil','gpn')) else 120);render(out,smp)
json.dump(h,open(out.rsplit('.',1)[0]+'.json','w'))
print('HITS',h)
