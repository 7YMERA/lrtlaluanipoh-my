"""Build one station in Blender: import the draft, bevel, tidy, light, render, save .blend and export GLB.
Run from blender/:  pip install bpy && python3 build.py <station-slug> [samples] [--force]
Reads draft/, writes blend/, ../models/ and ../docs/renders/"""
import bpy, sys, math, os, time, re
from mathutils import Vector
FORCE = '--force' in sys.argv; ARGS = [a for a in sys.argv[1:] if a != '--force']
n = ARGS[0]; sm = int(ARGS[1]) if len(ARGS) > 1 else 80; t0 = time.time()
if os.path.exists(f'blend/{n}.blend') and not FORCE:
    sys.exit(f'blend/{n}.blend already exists and may have been edited by hand. Add --force only if you are sure it was not.')
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=f'draft/{n}.glb')
def col(name):
    c = bpy.data.collections.new(name); sc.collection.children.link(c); return c
C = {k: col(k) for k in ('Station', 'Train', 'Landscape', 'Plants', 'Rig')}
meshes = [o for o in sc.objects if o.type == 'MESH']
for o in meshes:                       # flatten the hierarchy, keep placement
    w = o.matrix_world.copy(); o.parent = None; o.matrix_world = w
for o in [o for o in sc.objects if o.type == 'EMPTY']: bpy.data.objects.remove(o)
bev = 0
DECK, UNDER = [bool(re.search(r"\n    '?" + re.escape(n.replace('-', ' ')) + r"'?: \{[^\n]*\b" + k + ': 1', open('stations.js').read(), re.I)) for k in ('deck', 'under')]
LOCAL = {'ipoh': ((-24, -1.5, 11), (3, 15, 4.4)), 'menglembu': ((7, -43.5, 4.4), (-4, -30, 1.4)), 'lahat': ((-15, 17.5, 3.2), (3, 10.4, 1.6)), 'pusing': ((9.6, -4.4, 2.2), (-7, -1.2, 1.5)), 'siputeh': ((9, -43, 3.2), (-1, -30, 1.8)), 'tronoh': ((27, 7.4, 4.6), (5, 23, 5)), 'utp': ((3.4, -43, 3), (-.4, -33, 1.3)), 'seri-iskandar': ((23, 25, 5.6), (-2, 10, 2.4)), 'uitm-perak': ((4.6, -44, 3), (-.6, -32, 1.5))}   # slug: ((camera x, y, z), (target x, y, z)) in Blender axes, for stations with an extra picture of local life
ROUND = {k * 4 for k in range(8, 33)}   # triangle count of a capped cylinder with 8 to 32 sides
for o in meshes:
    p = sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8; x, y, z = p.x, -p.y, p.z   # y = web z axis
    d = o.dimensions
    k = 'Plants' if o.name.startswith('plants') or max(d) < 9 and z > 1 and (y < -9 or y > 31.5) else 'Train' if (12.8 < y < 17.2 and .6 < z < 5.4 or n == 'ipoh' and 34.8 < y < 37.8 and -4.5 < z < .3) and max(d) < 32 and abs(x) < 31 else 'Station' if z < 0 and UNDER and (abs(x) < 13 or n == 'ipoh' and y > 31.3) and max(d) < 60 else 'Landscape' if y < -9 or y > 26.6 or max(d) > 71 else 'Station'
    for c in list(o.users_collection): c.objects.unlink(o)
    C[k].objects.link(o)
    if o.data.users == 1 and len(o.data.polygons) in ROUND and min(d) > .3 and max(d) < 45 and not o.data.materials[0].name.startswith('glow'):   # posts, towers and drums get a soft rim
        bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.001); bpy.ops.object.mode_set(mode='OBJECT')
        b = o.modifiers.new('Soft rim', 'BEVEL'); b.width = min(.05, min(d) * .12); b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(50)
        for f in o.data.polygons: f.use_smooth = True
        o.modifiers.new('Weighted normals', 'WEIGHTED_NORMAL'); bev += 1
    elif len(o.data.vertices) == 24 and min(d) > .09 and max(d) < 60:      # plain boxes get soft edges
        bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.001); bpy.ops.object.mode_set(mode='OBJECT')
        try: o.data.normals_split_custom_set([(0, 0, 0)] * len(o.data.loops))
        except Exception: pass
        b = o.modifiers.new('Soft edges', 'BEVEL'); b.width = min(.06, min(d) * .18); b.segments = 2; b.limit_method = 'ANGLE'; b.harden_normals = False
        for f in o.data.polygons: f.use_smooth = True
        o.modifiers.new('Weighted normals', 'WEIGHTED_NORMAL'); bev += 1
night = False
for m in bpy.data.materials:
    if m.name.startswith('glow'):
        for nd in m.node_tree.nodes:
            if nd.type == 'BSDF_PRINCIPLED': nd.inputs['Emission Strength'].default_value = 25 if night else 1.5
# rig: sun, sky, camera
s = bpy.data.lights.new('Sun', 'SUN'); s.energy = .6 if night else 4.6; s.color = (.55, .7, 1) if night else (1, .77, .5); s.angle = .03; so = bpy.data.objects.new('Sun', s); so.rotation_euler = (math.radians(48 if night else 62), 0, math.radians(-58)); C['Rig'].objects.link(so)
w = bpy.data.worlds.new('Sky'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (.02, .05, .11, 1); bg.inputs[1].default_value = .8
if not night:                          # soft blue sky, warm near the horizon
    nt = w.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB'); e_ = rp.color_ramp.elements
    e_[0].position = .47; e_[0].color = (.46, .71, .86, 1); e_[1].position = .95; e_[1].color = (.3, .55, .78, 1)
    for q_, c_ in ((.51, (.98, .84, .66, 1)), (.6, (.5, .73, .86, 1))): e_.new(q_).color = c_
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -1; nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], mr.inputs['Value']); nt.links.new(mr.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .6
if UNDER:                              # ceiling light in the underground hall
    for x_ in (-6, 6):
        al = bpy.data.lights.new('Hall light', 'AREA'); al.energy = 900; al.color = (1, .9, .74); al.shape = 'RECTANGLE'; al.size = 11; al.size_y = 20; ao = bpy.data.objects.new('Hall light', al); ao.location = (x_, -20, -1.5); C['Rig'].objects.link(ao)
cd = bpy.data.cameras.new('Camera'); cd.lens = 58; co = bpy.data.objects.new('Camera', cd); a, e, r = .5, .32, 128
co.location = (math.sin(a) * math.cos(e) * r, -math.cos(a) * math.cos(e) * r, 3 + math.sin(e) * r); co.rotation_euler = (Vector((0, 0, 2)) - co.location).to_track_quat('-Z', 'Y').to_euler(); C['Rig'].objects.link(co); sc.camera = co
for l in ((bpy.data.objects.new('Turntable', None)),): C['Rig'].objects.link(l); co.parent = l
bpy.ops.object.select_all(action='DESELECT')
for k in ('Station', 'Train', 'Landscape', 'Plants'):
    for o in C[k].objects: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'../models/{n}.glb', export_format='GLB', use_selection=True, export_apply=True, export_image_format='JPEG', export_jpeg_quality=82, export_materials='EXPORT', export_vertex_color='MATERIAL' if True else 'NONE')
sc.render.engine = 'CYCLES'; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('THREADS', os.cpu_count())); sc.cycles.samples = sm; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 1280, 800; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .35
# eye-level camera, from platform 2 towards the ticket hall and the main building
def eye(name, at, to):
    ed = bpy.data.cameras.new(name); ed.lens = 28; eo = bpy.data.objects.new(name, ed); eo.location = at; eo.rotation_euler = (Vector(to) - eo.location).to_track_quat('-Z', 'Y').to_euler(); C['Rig'].objects.link(eo); return eo
GATES = ((6, -29, 10.4), (-1, -12, 7.9)) if DECK else ((6, -46, 3), (-1, -26, -3)) if UNDER else ((3, -12.4, 3), (0, 0, 2))
ARRIVE = ((-17, 13.5, 8.5), (1, -4, 4.4)) if DECK else ((-12.5, -30, 5.4), (-22, -15, 1))   # town side of the decks, or the level crossing
if n == 'ipoh': GATES = ((14, -62, 7), (-9, -36, -4))   # across the LRT court to the gates
VIEWS = [('-close', eye('Gates', *GATES)), ('-arrive', eye('Arrival', *ARRIVE))] + ([('-local', eye('Local life', *LOCAL[n]))] if n in LOCAL else [])
if n == 'ipoh':
    VIEWS.append(('-interchange', eye('Interchange', (7.6, -40, -2.6), (-10, -33.5, -3.4))))
    co.location = (62, -128, 58); co.rotation_euler = (Vector((-3, -9, -1)) - co.location).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'blend/{n}.blend'), compress=True)
t1 = time.time(); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88; sc.render.filepath = os.path.abspath(f'../docs/renders/{n}.jpg')
if sm:
    bpy.ops.render.render(write_still=True)
    for suffix, cam in VIEWS:
        sc.camera = cam; sc.view_settings.exposure = 1.1 if (n, suffix) == ('pusing', '-local') else .35; sc.cycles.samples = max(16, sm * 7 // 10); sc.render.filepath = os.path.abspath(f'../docs/renders/{n}{suffix}.jpg'); bpy.ops.render.render(write_still=True)
print('DONE', n, 'objects', len(meshes), 'bevelled', bev, 'glb KB', os.path.getsize(f'../models/{n}.glb') // 1024, 'blend KB', os.path.getsize(f'blend/{n}.blend') // 1024, 'build %.0fs render %.0fs' % (t1 - t0, time.time() - t1))
