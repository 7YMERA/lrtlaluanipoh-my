"""Build one KTM Selat station in Blender: import the draft, bevel, tidy, light, render, save .blend and export GLB.
Run from blender/:  pip install bpy && python3 build.py <station-slug> [samples]
Reads draft/, writes blend/, ../models/ and ../docs/renders/"""
import bpy, sys, math, os, time
from mathutils import Vector
n = sys.argv[1]; sm = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time()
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
for o in meshes:
    p = sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8; x, y, z = p.x, -p.y, p.z   # y = web z axis
    d = o.dimensions
    k = 'Plants' if o.name.startswith('plants') or max(d) < 9 and z > 1 and (y < -9 or y > 19) else 'Train' if 12.8 < y < 17.2 and z > .6 and abs(x) < 26 else 'Landscape' if y < -9 or y > 12.8 or max(d) > 40 else 'Station'
    for c in list(o.users_collection): c.objects.unlink(o)
    C[k].objects.link(o)
    if len(o.data.vertices) == 24 and min(d) > .09 and max(d) < 60:      # plain boxes get soft edges
        bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.001); bpy.ops.object.mode_set(mode='OBJECT')
        try: o.data.normals_split_custom_set([(0, 0, 0)] * len(o.data.loops))
        except Exception: pass
        b = o.modifiers.new('Soft edges', 'BEVEL'); b.width = min(.06, min(d) * .18); b.segments = 2; b.limit_method = 'ANGLE'; b.harden_normals = False
        for f in o.data.polygons: f.use_smooth = True
        o.modifiers.new('Weighted normals', 'WEIGHTED_NORMAL'); bev += 1
night = n == 'kuala-selangor'
for m in bpy.data.materials:
    if m.name.startswith('glow'):
        for nd in m.node_tree.nodes:
            if nd.type == 'BSDF_PRINCIPLED': nd.inputs['Emission Strength'].default_value = 25 if night else 1.5
# rig: sun, sky, camera
s = bpy.data.lights.new('Sun', 'SUN'); s.energy = .6 if night else 4.2; s.color = (.55, .7, 1) if night else (1, .87, .68); s.angle = .02; so = bpy.data.objects.new('Sun', s); so.rotation_euler = (math.radians(48), 0, math.radians(-52)); C['Rig'].objects.link(so)
w = bpy.data.worlds.new('Sky'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (.02, .05, .11, 1) if night else (.52, .72, .82, 1); bg.inputs[1].default_value = .8 if night else .55
cd = bpy.data.cameras.new('Camera'); cd.lens = 58; co = bpy.data.objects.new('Camera', cd); a, e, r = .5, .32, 128
co.location = (math.sin(a) * math.cos(e) * r, -math.cos(a) * math.cos(e) * r, 3 + math.sin(e) * r); co.rotation_euler = (Vector((0, 0, 2)) - co.location).to_track_quat('-Z', 'Y').to_euler(); C['Rig'].objects.link(co); sc.camera = co
for l in ((bpy.data.objects.new('Turntable', None)),): C['Rig'].objects.link(l); co.parent = l
bpy.ops.object.select_all(action='DESELECT')
for k in ('Station', 'Train', 'Landscape', 'Plants'):
    for o in C[k].objects: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'../models/{n}.glb', export_format='GLB', use_selection=True, export_apply=True, export_image_format='JPEG', export_jpeg_quality=82, export_materials='EXPORT', export_vertex_color='MATERIAL' if True else 'NONE')
sc.render.engine = 'CYCLES'; sc.cycles.samples = sm; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 1280, 800; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'blend/{n}.blend'), compress=True)
t1 = time.time(); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88; sc.render.filepath = os.path.abspath(f'../docs/renders/{n}.jpg')
if sm: bpy.ops.render.render(write_still=True)
print('DONE', n, 'objects', len(meshes), 'bevelled', bev, 'glb KB', os.path.getsize(f'../models/{n}.glb') // 1024, 'blend KB', os.path.getsize(f'blend/{n}.blend') // 1024, 'build %.0fs render %.0fs' % (t1 - t0, time.time() - t1))
