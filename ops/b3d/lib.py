"""Cari Anomali 3D scene kit (Blender bpy, Cycles CPU).
Scenes are dioramas: floor + back wall + left wall, camera 3/4 view.
Each scene builder registers objects; anomaly objects get tag 'anom' = key."""
import bpy, math, json, sys, time
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

M = {}
def mat(c, rough=.6, emit=0, metal=0):
    k = (tuple(c), rough, emit, metal)
    if k in M: return M[k]
    m = bpy.data.materials.new('m%d' % len(M)); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    rgb = [x / 255 if max(c) > 1 else x for x in c]
    b.inputs['Base Color'].default_value = (*rgb[:3], 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*rgb[:3], 1)
        b.inputs['Emission Strength'].default_value = emit
    M[k] = m; return m

CUR = {'tag': None}
def _fin(o, c, bev=0.0, **kw):
    o.data.materials.append(mat(c, **kw))
    if bev:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bev; md.segments = 2
    if CUR['tag']: o['anom'] = CUR['tag']
    for p in o.data.polygons: p.use_smooth = False
    return o

def box(loc, size, c, rot=(0, 0, 0), bev=.015, **kw):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=[math.radians(r) for r in rot])
    o = bpy.context.object; o.scale = [s / 2 for s in size]
    bpy.ops.object.transform_apply(scale=True)
    return _fin(o, c, bev, **kw)

def cyl(loc, r, h, c, rot=(0, 0, 0), v=16, bev=.01, **kw):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=[math.radians(x) for x in rot])
    return _fin(bpy.context.object, c, bev, **kw)

def cone(loc, r1, r2, h, c, rot=(0, 0, 0), v=16, **kw):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=h, location=loc, rotation=[math.radians(x) for x in rot])
    return _fin(bpy.context.object, c, 0, **kw)

def ball(loc, r, c, sc=(1, 1, 1), sub=2, **kw):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.scale = sc
    bpy.ops.object.transform_apply(scale=True)
    return _fin(o, c, 0, **kw)

def text(loc, s, c, size=.3, rot=(90, 0, 0), ext=.01, **kw):
    bpy.ops.object.text_add(location=loc, rotation=[math.radians(x) for x in rot])
    o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = ext
    o.data.align_x = 'CENTER'; o.data.align_y = 'CENTER'
    o.data.materials.append(mat(c, **kw))
    if CUR['tag']: o['anom'] = CUR['tag']
    return o

class tag:
    def __init__(s, k): s.k = k
    def __enter__(s): CUR['tag'] = s.k
    def __exit__(s, *a): CUR['tag'] = None

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear()

def room(wall=(40, 48, 78), wall2=(34, 40, 66), floor=(92, 64, 48), W=6, D=6, H=4.2, tiles=None):
    """floor x[-W/2,W/2] y[-D/2,D/2]; back wall y=D/2; left wall x=-W/2"""
    box((0, 0, -.05), (W, D, .1), floor, bev=0, rough=.7)
    if tiles:
        n = tiles[0]
        for i in range(n):
            for j in range(n):
                if (i + j) % 2: box((-W/2 + (i + .5) * W/n, -D/2 + (j + .5) * D/n, .002), (W/n, D/n, .004), tiles[1], bev=0)
    box((0, D/2 + .05, H/2), (W, .1, H), wall, bev=0, rough=.9)
    box((-W/2 - .05, 0, H/2), (.1, D, H), wall2, bev=0, rough=.9)
    box((0, D/2 - .02, .12), (W, .05, .24), (50, 32, 24), bev=0)
    box((-W/2 + .02, 0, .12), (.05, D, .24), (50, 32, 24), bev=0)

def lights(warm=(1, .72, .45), warm_e=900, warm_loc=(0, 0, 3.6), moon=.9, world=.25):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (.03, .05, .12, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = world
    bpy.ops.object.light_add(type='POINT', location=warm_loc); L = bpy.context.object
    L.data.energy = warm_e; L.data.color = warm; L.data.shadow_soft_size = .4
    bpy.ops.object.light_add(type='SUN', location=(0, 0, 8), rotation=(math.radians(55), 0, math.radians(200)))
    S = bpy.context.object; S.data.energy = moon; S.data.color = (.55, .7, 1); S.data.angle = .1
    bpy.ops.object.light_add(type='AREA', location=(6, -7, 5)); F = bpy.context.object
    F.data.energy = 120; F.data.size = 6; F.data.color = (.7, .8, 1)
    F.rotation_euler = (Vector((0, 0, 1)) - F.location).to_track_quat('-Z', 'Y').to_euler()

def camera(loc=(7.2, -8, 6.2), look=(0, .4, 1.5), lens=40, res=(720, 960)):
    sc = bpy.context.scene
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object
    c.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = lens; sc.camera = c
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    return c

def hits(pad=1.15, minr=34, maxr=120):
    """screen circles [x,y,r] in viewBox 720 x (720*h/w) per anomaly key"""
    sc = bpy.context.scene; cam = sc.camera; dg = bpy.context.evaluated_depsgraph_get()
    W = 720; Hh = 720 * sc.render.resolution_y / sc.render.resolution_x
    g = {}
    for o in sc.objects:
        k = o.get('anom')
        if not k: continue
        for b in o.bound_box:
            p = world_to_camera_view(sc, cam, o.matrix_world @ Vector(b))
            g.setdefault(k, []).append((p.x * W, (1 - p.y) * Hh))
    out = {}
    for k, pts in g.items():
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        cx = (min(xs) + max(xs)) / 2; cy = (min(ys) + max(ys)) / 2
        r = max(minr, pad * max(max(xs) - min(xs), max(ys) - min(ys)) / 2)
        out[k] = [round(cx), round(cy), round(min(r, maxr))]
    return out

def render(path, samples=48):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'; sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4
    sc.view_settings.look = 'AgX - Medium High Contrast' if 'AgX - Medium High Contrast' in [i.identifier for i in sc.view_settings.bl_rna.properties['look'].enum_items] else 'None'
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 86
    sc.render.filepath = path; t = time.time()
    bpy.ops.render.render(write_still=True)
    print('RENDER', path, round(time.time() - t, 1), 's')
