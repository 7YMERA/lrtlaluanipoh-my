"""Save the editable .blend (one camera per picture) and a GLB of the station disk.  Run from scripts/: python3 save_blend.py"""
import sys; sys.argv = ['x']; exec(open('station.py').read().split("if __name__")[0])
names = {'hero': 'Cam 01 hero', 's4': 'Cam 03 aerial', 's5': 'Cam 04 park and ride', 's6': 'Cam 05 pakcik', 's7': 'Cam 06 platform', 's8': 'Cam 07 lori', 'disk': 'Cam 09 disk'}
shots = {}
for v in names:
    if v == 'disk': continue
    view(v); shots[v] = (cam.location.copy(), cam.rotation_euler.copy(), cd.angle)
r, a, el = 150, .5, .42; look((math.sin(a) * math.cos(el) * r, -math.cos(a) * math.cos(el) * r, 3 + math.sin(el) * r), (0, 0, 4), 40); shots['disk'] = (cam.location.copy(), cam.rotation_euler.copy(), cd.angle)
for v, (l, e_, an) in shots.items():
    d = cd.copy(); d.name = names[v]; d.angle = an; o = bpy.data.objects.new(names[v], d); o.location = l; o.rotation_euler = e_; sc.collection.objects.link(o)
    if v == 'hero': hero = o
view('hero'); sc.camera = hero; bpy.data.objects.remove(cam)
for m, k in [(m, k) for k, m in MATS.items()]: m.name = 'mat ' + k[0] + (' glow' if k[3] else '') + (' glass' if k[4] else '')
sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = 80; c.use_denoising = True; c.max_bounces = 6; c.transparent_max_bounces = 12; c.adaptive_threshold = .03
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .25
for f in bpy.data.fonts:
    if f.filepath != '<builtin>': f.pack()
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('../blend/mrt-felda-bukit-ramun.blend'), compress=True)
# GLB: noise colours are flattened to their average, everything outside the disk is left out
for k, m in MATS.items():
    if k[6]:
        b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); i = b.inputs['Base Color']; m.node_tree.links.remove(i.links[0]); i.default_value = [(p + q) / 2 for p, q in zip(lin(k[0]), lin(k[6]))]
for n in COL: COL[n].hide_viewport = False
for o in sc.objects: o.select_set(o.type in ('MESH', 'CURVE', 'FONT', 'EMPTY') and o.users_collection[0].name in ('Disk', 'Site', 'Station', 'Line', 'Train', 'Cast', 'Palms', 'Front', 'Cover'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('../models/mrt-felda-bukit-ramun.glb'), export_format='GLB', use_selection=True, export_apply=True)
print('SAVED', [(p, os.path.getsize(p) // 1024) for p in ('../blend/mrt-felda-bukit-ramun.blend', '../models/mrt-felda-bukit-ramun.glb')])
