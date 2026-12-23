"""Export the scene as one merged buffer for reel/index.html. Then: python3 reel/film.py "range(0,360)", then python3 reelcut.py"""
import sys, json; sys.argv=['x']; exec(open('station.py').read().split("if __name__")[0])
view('disk'); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
skip={'Estate','FrontE','Fill','Frame'}; acc={}; cache={}
for o in sc.objects:
    if o.type not in('MESH','CURVE','FONT') or not o.users_collection or o.users_collection[0].name in skip or o.hide_render: continue
    k=o.data.name if o.type=='MESH' and not o.modifiers else o.name
    if k not in cache:
        e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); n=len(me.loop_triangles)
        if not n: continue
        li=np.empty(n*3,'i4'); me.loop_triangles.foreach_get('loops',li); vi=np.empty(n*3,'i4'); me.loop_triangles.foreach_get('vertices',vi); mi=np.empty(n,'i4'); me.loop_triangles.foreach_get('material_index',mi)
        co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); no=np.empty(len(me.loops)*3,'f4'); me.corner_normals.foreach_get('vector',no)
        cache[k]=(co.reshape(-1,3)[vi],no.reshape(-1,3)[li],np.repeat(mi,3),[m.name if m else None for m in me.materials]); e.to_mesh_clear()
    P,N,I,ms=cache[k]; W=np.array(o.matrix_world,'f4'); p=P@W[:3,:3].T+W[:3,3]; q=N@np.linalg.inv(W[:3,:3]); q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9
    for i,m in enumerate(ms):
        s=I==i
        if s.any(): acc.setdefault(m,[]).append((p[s],q[s]))
inv={m.name:k for k,m in MATS.items()}; man=[]; f=open('reel/scene.bin','wb'); off=0; tot=0
for m,l in acc.items():
    p=np.concatenate([a for a,_ in l]).astype('f4'); q=np.concatenate([b for _,b in l]); q=np.concatenate([np.round(q*127).astype('i1'),np.zeros((len(q),1),'i1')],1)
    c,ro,me,em,tr,co,no,ns=inv[m]; f.write(p.tobytes()); f.write(q.tobytes()); man.append(dict(c=c,rough=ro,metal=me,emit=em,trans=tr,coat=co,noise=no,ns=ns,n=len(p),off=off)); off+=len(p)*16; tot+=len(p)//3
json.dump(man,open('reel/scene.json','w')); print('TRIS',tot,off/1e6,len(man), max(man,key=lambda a:a['n']))
