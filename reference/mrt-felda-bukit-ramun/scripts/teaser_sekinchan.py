"""teaser_sekinchan.py <w> <h> <samples> <abs out.png> <abs sekinchan.blend from ktmselat-my/blender/blend>"""
import bpy,sys,math
from mathutils import Vector
W,H,S,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.open_mainfile(filepath=sys.argv[5],load_ui=False)
sc=bpy.context.scene; c=sc.camera; c.parent=None; c.data.sensor_fit='VERTICAL'; c.data.angle=math.radians(40)
p=Vector((34,-50,17)); c.location=p; c.rotation_euler=(Vector((1,-3,6))-p).to_track_quat('-Z','Y').to_euler()
bg=[n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND'][0]; bg.inputs[0].default_value=(.75,.52,.28,1); bg.inputs[1].default_value=.7
sc.cycles.samples=S; sc.cycles.use_adaptive_sampling=True; sc.view_settings.exposure=.3; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.image_settings.file_format='PNG'; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
