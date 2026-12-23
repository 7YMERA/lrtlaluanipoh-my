"""Goofy pakcik profile picture. portrait.py <size> <samples> <abs out.png or out.blend>"""
import sys; A=sys.argv[:]; sys.argv=['x']; exec(open('station.py').read().split("if __name__")[0])
W,S,out=int(A[1]),int(A[2]),A[3]
view('disk')
for n in COL: COL[n].hide_render=True
CUR='Face'; PAR=None      # head at origin, radius 1, faces -y
sk=M('#d19a6c',.6); WH=M('#f3f0e8',.7); EY=M('#ffffff',.15,coat=1); HM=M('#f5bd00',.42,coat=.3); LIP=M('#7d2a22',.5); PK=M('#e8707a',.45); SH=M('#f4efe2',.8)
ball(1,sk,0,0,0,(1,.95,1.08),n=5)
for i in(-1,1): ball(.27,sk,i*1.03,.05,-.08,(.55,.6,1.05),(0,i*.25,0),n=4); ball(.15,M('#b57c52',.6),i*1.1,-.07,-.08,(.5,.5,1),n=4)
# googly eyes: different sizes, pupils wandering
for x,z,r,px,pz in((-.36,.22,.33,.09,-.05),(.37,.26,.39,-.13,.07)):
    ball(r,EY,x,-.78,z,(1,.75,1.08),n=5); ball(r*.42,BLACK,x+px,-.78-r*.63,z+pz,(1,.45,1),n=4); ball(r*.12,M('#ffffff',.3,emit=2),x+px-.05,-.78-r*.63-.06,z+pz+.06)
for x,z,t in((-.4,.68,.22),(.42,.74,-.1)): ball(.25,WH,x,-.86,z,(1.05,.32,.3),(0,t,0),n=4)
ball(.23,M('#dba273',.5),0,-1.1,-.12,(1.1,.95,.95),n=5)
# wide grin, teeth with a gap, tongue
ball(.47,M('#3a0f0e',.8),0,-.77,-.56,(.94,.55,.55),n=5)
for x,w in((-.3,.17),(-.115,.17),(.14,.2)): box(w,.1,.2,EY,x,-1.035+abs(x)*.17,-.58,(0,x*.12,0),bev=.04,segs=4)
ball(.2,PK,.1,-1.0,-.74,(1.15,.55,.62),n=4)
for i in(-1,1):        # moustache, tips curled up
    ball(.27,WH,i*.24,-1.07,-.35,(1.1,.42,.5),(0,i*.18,0),n=4); ball(.2,WH,i*.5,-.98,-.35,(1.15,.45,.5),(0,i*-.35,0),n=4); ball(.12,WH,i*.68,-.9,-.24,(.8,.6,1.05),(0,i*.5,0),n=4)
    ball(.17,M('#e79a7c',.6),i*.7,-.66,-.22,(1,.35,.8),(0,0,i*.75),n=4)
# helmet, a bit crooked, strap
g=PAR=empty(0,.06,.2); g.rotation_euler=(-.2,.13,0)
bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=72,v_segments=48,radius=1.2); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<.38 and v.co.y<.25 or v.co.z<-.45],context='VERTS'); o=obj(frombm(bm),HM,smooth=True); o.modifiers.new('s','SOLIDIFY').thickness=.08
tube([(1.2*math.cos(a),-1.2*abs(math.sin(a))*1.0-.1*math.sin(a),.37) for a in np.linspace(0,PI,17)],.075,BLACK)
box(.34,2.0,.03,M('#0f5b46',.4),0,0,1.17,bev=.01) if 0 else None
PAR=None
tube([(-1.0,-.05,-.3),(-.82,-.2,-.85),(-.35,-.35,-1.16),(0,-.4,-1.2),(.35,-.35,-1.16),(.82,-.2,-.85),(1.0,-.05,-.3)],.045,BLACK)
cyl(.42,.7,sk,0,.1,-1.6); ball(1.0,SH,0,.2,-2.35,(1.35,.8,1.0),n=5); torus(.46,.09,SH,0,.05,-1.42,(.15,0,0))
pr=empty(1.12,-.75,-1.95); PAR=pr; pr.scale=(2.7,)*3; pr.rotation_euler=(0,.25,0); pine(0,0,0); PAR=None
ball(.24,sk,1.12,-1.02,-1.72,(1.15,.7,.8),n=4); tube([(1.15,.0,-2.5),(1.5,-.3,-2.4),(1.2,-.85,-1.85)],.23,SH)
p=obj(PALMS[1],None,(0,6.2,-7.1),(0,0,.4)); p.scale=(1.08,)*3
flat_bg('#ff9a1f'); bg.inputs[1].default_value=.45; so.rotation_euler=Euler((math.radians(48),0,math.radians(-32))); sun.energy=4
f=bpy.data.lights.new('fill','AREA'); f.energy=110; f.size=5; fo=bpy.data.objects.new('fill',f); fo.location=(4,-7,1); fo.rotation_euler=(Vector((0,0,0))-fo.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(fo)
look((0,-13,.1),(0,0,-.2),18.3); cam.rotation_euler.rotate_axis('Z',-.06); render.exp=0
if out.endswith('.blend'):          # save the editable file instead of a picture
    for n in list(COL):
        if n != 'Face':
            for q in list(COL[n].objects): bpy.data.objects.remove(q)
    bpy.data.orphans_purge(do_recursive=True); sc.render.engine = 'CYCLES'; sc.cycles.samples = 72; sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = 1080; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = 0
    bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); print('SAVED')
else: render(out, W, W, S)
