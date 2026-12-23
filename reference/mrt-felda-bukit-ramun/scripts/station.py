"""MRT Felda Bukit Ramun (concept). Metres, z up, front faces -y. build() makes the scene; run with: station.py <view> <w> <h> <samples> <out>"""
import bpy, bmesh, math, os, random, sys, time
import numpy as np
from mathutils import Vector, Matrix, Euler
R = random.Random(11); PI = math.pi
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
COL = {}
def col(n):
    if n not in COL: COL[n] = bpy.data.collections.new(n); sc.collection.children.link(COL[n])
    return COL[n]
CUR = 'Station'; PAR = None
def link(o):
    col(CUR).objects.link(o)
    if PAR: o.parent = PAR
    return o
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)
MATS = {}
def M(c, rough=.6, metal=0, emit=0, trans=0, coat=0, noise=None, nscale=1.0):
    k = (c, rough, metal, emit, trans, coat, noise, nscale)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new('m' + str(len(MATS))); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); I = b.inputs
    I['Base Color'].default_value = lin(c); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal
    if emit: I['Emission Color'].default_value = lin(c); I['Emission Strength'].default_value = emit
    if coat: I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .08
    if trans: I['Alpha'].default_value = 1 - trans
    if noise:
        g = nt.nodes.new('ShaderNodeNewGeometry'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = nscale; n.inputs['Detail'].default_value = 7; n.inputs['Roughness'].default_value = .65
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .34; r.color_ramp.elements[1].position = .66
        r.color_ramp.elements[0].color = lin(c); r.color_ramp.elements[1].color = lin(noise)
        nt.links.new(g.outputs['Position'], n.inputs['Vector']); nt.links.new(n.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], I['Base Color'])
    MATS[k] = m; return m
def obj(me, mat, loc=(0, 0, 0), rot=(0, 0, 0), smooth=False):
    if mat and not me.materials: me.materials.append(mat)
    if smooth: me.shade_smooth()
    o = bpy.data.objects.new('o', me); o.location = loc; o.rotation_euler = rot; return link(o)
def frombm(bm, name='g'):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return me
def box(w, d, h, mat, x, y, z, rot=(0, 0, 0), bev=.04, taper=None, segs=2):
    """w along x, d along y, h up; z is the bottom. taper=(sx,sy,shiftx) scales the top."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        t = v.co.z > 0; v.co = Vector((v.co.x * w, v.co.y * d, v.co.z * h))
        if t and taper: v.co.x = v.co.x * taper[0] + taper[2]; v.co.y *= taper[1]
    b = min(bev, min(w, d, h) * .45)
    if b > .002: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=segs, profile=.5, affect='EDGES')
    return obj(frombm(bm), mat, (x, y, z + h / 2), rot, smooth=segs > 3)
def cyl(r, h, mat, x, y, z, rot=(0, 0, 0), r2=None, n=24, center=False):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=h)
    me = frombm(bm); o = obj(me, mat, (x, y, z if center else z + h / 2), rot)
    for f in me.polygons: f.use_smooth = len(f.vertices) == 4
    return o
def ball(r, mat, x, y, z, s=(1, 1, 1), rot=(0, 0, 0), n=3):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=n, radius=r); o = obj(frombm(bm), mat, (x, y, z), rot, True); o.scale = s; return o
def tube(pts, r, mat, res=6, cyc=False):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 3; c.resolution_u = res; c.use_fill_caps = True
    s = c.splines.new('NURBS' if len(pts) > 2 else 'POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    if len(pts) > 2: s.order_u = 3; s.use_endpoint_u = True
    s.use_cyclic_u = cyc; c.materials.append(mat); return link(bpy.data.objects.new('tube', c))
def torus(R1, r, mat, x, y, z, rot):
    a = np.linspace(0, 2 * PI, 36, endpoint=False); b = np.linspace(0, 2 * PI, 12, endpoint=False)
    v = [((R1 + r * math.cos(j)) * math.cos(i), (R1 + r * math.cos(j)) * math.sin(i), r * math.sin(j)) for i in a for j in b]
    f = [(i * 12 + j, ((i + 1) % 36) * 12 + j, ((i + 1) % 36) * 12 + (j + 1) % 12, i * 12 + (j + 1) % 12) for i in range(36) for j in range(12)]
    me = bpy.data.meshes.new('torus'); me.from_pydata(v, [], f); return obj(me, mat, (x, y, z), rot, True)
FD = '/usr/share/fonts'
import subprocess
def fontfile(q): return subprocess.run(['fc-match', '-f', '%{file}', q], capture_output=True, text=True).stdout
FONTS = {}
def text(s, size, mat, x, y, z, rot=(PI / 2, 0, 0), font='Archivo Black', align='CENTER', depth=.02):
    if font not in FONTS: FONTS[font] = bpy.data.fonts.load(fontfile(font))
    c = bpy.data.curves.new('txt', 'FONT'); c.body = s; c.size = size; c.font = FONTS[font]; c.align_x = align; c.align_y = 'CENTER'; c.extrude = depth; c.materials.append(mat)
    o = bpy.data.objects.new('txt', c); o.location = (x, y, z); o.rotation_euler = rot; return link(o)
def empty(x, y, z, rz=0, s=1):
    o = bpy.data.objects.new('grp', None); o.location = (x, y, z); o.rotation_euler = (0, 0, rz); o.scale = (s,) * 3; col(CUR).objects.link(o); return o

# ---- palette (own colours, nobody's livery)
CONC = M('#c9c4b8', .85, noise='#b5b0a3', nscale=.8); WHITE = M('#f3f0e8', .4); GREEN = M('#0f5b46', .45); DGREEN = M('#0b3f33', .5); ORANGE = M('#ee7a22', .4, coat=.4)
GLASS = M('#9fc9c4', .06, 0, 0, .72); DARK = M('#15201f', .12, coat=.6); STEEL = M('#9aa3a3', .35, .8); BLACK = M('#17181a', .7); RUB = M('#1b1b1c', .85); CHROME = M('#d5d8d8', .18, 1)
LIGHT = M('#ffe3b0', .5, 0, 5); WARM = M('#fff0d2', .5, 0, 2.2); YEL = M('#f2b92c', .6); RED = M('#c8321f', .45, coat=.3); WOOD = M('#b07a45', .6)

# ---- plants
def meshpy(v, f, mats, mi=None, name='plant'):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f)
    for m in mats: me.materials.append(m)
    if mi: me.polygons.foreach_set('material_index', mi)
    me.update(); return me
LEAF = [M('#3f7d2c', .5), M('#2f6a27', .5), M('#5a9637', .5)]; RACH = M('#7d8f3c', .6); BARK = M('#5d4a36', .95); BOOT = M('#7a6446', .95)
def sawit(seed, trunk=6.0, crown=5.2):
    r = random.Random(seed); V = []; F = []; MI = []
    def quad(a, b, c, d, m): n = len(V); V.extend([tuple(a), tuple(b), tuple(c), tuple(d)]); F.append((n, n + 1, n + 2, n + 3)); MI.append(m)
    def cone(c, r1, r2, h, n, m):
        for i in range(n):
            a, b = 2 * PI * i / n, 2 * PI * (i + 1) / n
            quad(c + Vector((r1 * math.cos(a), r1 * math.sin(a), 0)), c + Vector((r1 * math.cos(b), r1 * math.sin(b), 0)), c + Vector((r2 * math.cos(b), r2 * math.sin(b), h)), c + Vector((r2 * math.cos(a), r2 * math.sin(a), h)), m)
    cone(Vector((0, 0, 0)), .5, .42, trunk, 10, 4)
    k = 0; z = .3
    while z < trunk:                       # old frond bases spiral up the trunk
        a = k * 2.399; d = Vector((math.cos(a), math.sin(a), 0)); s = Vector((-d.y, d.x, 0)) * .17; p = d * .4 + Vector((0, 0, z)); q = d * .72 + Vector((0, 0, z + .42)); up = Vector((0, 0, .16))
        quad(p - s, p + s, q + s * .6, q - s * .6, 5); quad(p - s + up, q - s * .6 + up, q + s * .6 + up, p + s + up, 5); quad(p - s, q - s * .6, q - s * .6 + up, p - s + up, 5); quad(p + s, p + s + up, q + s * .6 + up, q + s * .6, 5); k += 1; z += .1
    top = Vector((0, 0, trunk))
    N = 34
    for i in range(N):
        t = i / N; a = i * 2.399 + r.uniform(-.1, .1); el = math.radians(78 - 92 * t ** .85 + r.uniform(-5, 5)); L = crown * r.uniform(.9, 1.08) * (.72 + .28 * min(1, t * 3))
        d = Vector((math.cos(a), math.sin(a), 0)); side = Vector((-d.y, d.x, 0)); pts = []; p = top + d * .25 + Vector((0, 0, .1)); e = el; n = 24
        for j in range(n + 1):
            pts.append((p.copy(), e)); p = p + (d * math.cos(e) + Vector((0, 0, math.sin(e)))) * (L / n); e -= (.056 if t < .7 else .042) * (1 + j / n)
        m = 1 if t > .75 else (2 if t < .2 else r.choice([0, 0, 1]))
        for j in range(n):
            (A, ea), (B, _) = pts[j], pts[j + 1]; w = .075 * (1 - j / n) + .012
            quad(A - side * w, A + side * w, B + side * w * .9, B - side * w * .9, 3)
            if j < 4: continue
            u = (j - 4) / (n - 4); ll = 1.25 * math.sin(PI * (.16 + .8 * u)) ** .7; fw = d * math.cos(ea) + Vector((0, 0, math.sin(ea))); nm = d * -math.sin(ea) + Vector((0, 0, math.cos(ea)))
            for s in (1, -1):
                for h in (0, .5):
                    o = A.lerp(B, h); dr = (side * s * 1.0 + fw * (.5 + .5 * u) + nm * r.uniform(-.05, .4)).normalized(); mid = o + dr * ll * .55; tip = o + dr * ll + Vector((0, 0, -.38 * ll)); ww = fw * .045
                    quad(o - ww * .6, o + ww * .6, mid + ww, mid - ww, m); quad(mid - ww, mid + ww, tip + ww * .15, tip - ww * .15, m)
    for i in range(5):                     # fruit bunches under the crown
        a = i * 1.257 + .4; c = top + Vector((math.cos(a) * .62, math.sin(a) * .62, -.15))
        for j in range(26):
            u = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(); q = c + u * .27; e1 = u.orthogonal().normalized() * .085; e2 = u.cross(e1)
            tip = q + u * .12; n = len(V); V.extend([tuple(q + e1), tuple(q + e2), tuple(q - e1), tuple(q - e2), tuple(tip)])
            for a1, b1 in ((0, 1), (1, 2), (2, 3), (3, 0)): F.append((n + a1, n + b1, n + 4)); MI.append(6)
    return meshpy(V, F, LEAF + [RACH, BARK, BOOT, M('#c2461c', .5)], MI, 'sawit')
PALMS = [sawit(s, tr, cr) for s, tr, cr in ((1, 5.6, 5.0), (2, 6.6, 5.3), (3, 7.4, 5.2), (4, 6.1, 5.5))]
FFBm = [M('#3a1410', .45), M('#b8321a', .4, coat=.3), M('#ea7a1f', .4, coat=.3)]
def ffb(seed):                             # one fresh fruit bunch
    r = random.Random(seed); V = []; F = []; MI = []; ico = bmesh.new(); bmesh.ops.create_icosphere(ico, subdivisions=1, radius=1); iv = [v.co.copy() for v in ico.verts]; jf = [tuple(v.index for v in f.verts) for f in ico.faces]; ico.free()
    def add(c, R, m):
        n = len(V); V.extend([tuple(c + R @ v) for v in iv]); F.extend([tuple(n + i for i in f) for f in jf]); MI.extend([m] * len(jf))
    add(Vector(), Matrix.Diagonal((.27, .27, .33)), 0); N = 95
    for i in range(N):
        z = 1 - 2 * (i + .5) / N; a = i * 2.39996; q = math.sqrt(1 - z * z); u = Vector((q * math.cos(a), q * math.sin(a), z)); rot = u.to_track_quat('Z', 'Y').to_matrix()
        add(Vector((u.x * .28, u.y * .28, u.z * .35)), rot @ Matrix.Diagonal((.045, .045, .075)), 0 if r.random() < .1 else (1 if r.random() < .5 else 2))
    me = meshpy(V, F, FFBm, MI, 'ffb'); me.shade_smooth(); return me
FFB = [ffb(i) for i in range(3)]
def bunch(x, y, z, s=1): o = obj(R.choice(FFB), None, (x, y, z), (R.uniform(0, 6), R.uniform(0, 6), R.uniform(0, 6))); o.scale = (s,) * 3; return o
def tuft(seed):
    r = random.Random(seed); V = []; F = []
    for i in range(16):
        a = r.uniform(0, 6.28); d = Vector((math.cos(a), math.sin(a), 0)); s = Vector((-d.y, d.x, 0)) * .025; b = d * r.uniform(0, .12); h = r.uniform(.18, .42); m = b + d * h * .35 + Vector((0, 0, h * .7)); t = b + d * h * .9 + Vector((0, 0, h * .8)); n = len(V)
        V += [tuple(b - s), tuple(b + s), tuple(m + s), tuple(m - s), tuple(t)]; F += [(n, n + 1, n + 2, n + 3), (n + 3, n + 2, n + 4)]
    return meshpy(V, F, [M('#6b9a3a', .7) if seed % 2 else M('#4f8432', .7)], None, 'tuft')
TUFT = [tuft(i) for i in range(5)]
def pine(x, y, z, s=1):                    # pineapple
    p = empty(x, y, z, 0, s); global PAR; old = PAR; p.parent = old; PAR = p
    ball(.12, M('#e0962a', .55, noise='#a8641a', nscale=22), 0, 0, .15, (1, 1, 1.35))
    for i in range(14): a = i * 2.4; t = i / 14; cyl(.022, .2, M('#4d8a3a', .6), math.cos(a) * .035, math.sin(a) * .035, .28 + t * .05, (-.7 * (1 - t) * math.sin(a), .7 * (1 - t) * math.cos(a), 0), r2=.002, n=5)
    PAR = old

# ---- people
SK = ['#8d5a3b', '#a8714c', '#7a4a30', '#c08a62']
def person(x, y, rz=0, shirt='#c8321f', pants='#2b3a46', head='hair', s=1.0, bag=None, z=0, long=False):
    global PAR; PAR = empty(x, y, z, rz, s); sk = M(R.choice(SK), .6); S = M(shirt, .75); P = M(pants, .8)     # faces -y
    if long: cyl(.27, .85, S, 0, 0, .08, r2=.2)
    else:
        for i in (-1, 1): cyl(.085, .78, P, i * .1, 0, .06, r2=.105)
    for i in (-1, 1): box(.12, .27, .09, BLACK, i * .1, -.05, 0, bev=.04)
    ball(.2, S, 0, 0, 1.1, (1, .72, 1.6))
    for i in (-1, 1): tube([(i * .19, 0, 1.33), (i * .27, .02, 1.08), (i * .25, -.08, .84)], .055, S); ball(.06, sk, i * .25, -.09, .8)
    if head == 'tudung': ball(.185, M(R.choice(['#e9b7a8', '#e8d7a5', '#8fb5c4']), .8), 0, .02, 1.6, (1, 1.05, 1.1)); cyl(.26, .3, MATS_last(), 0, 0, 1.27, r2=.13); ball(.135, sk, 0, -.075, 1.6, (.95, 1, 1.12))
    else: ball(.155, sk, 0, 0, 1.6, (.95, 1, 1.12)); cyl(.06, .15, sk, 0, 0, 1.38)
    if head == 'hair': ball(.163, M('#1d1714', .8), 0, .03, 1.65, (1, 1, 1.0))
    if head == 'songkok': cyl(.158, .13, BLACK, 0, .01, 1.68, r2=.148)
    for i in (-1, 1): ball(.018, BLACK, i * .055, -.152 if head != 'tudung' else -.208, 1.62)
    if bag: box(.3, .16, .34, M(bag, .7), .33, -.1, .42)
    PAR = None
def MATS_last(): return list(MATS.values())[-1]

# ---- kapcai with pakcik, faces +x
def wheel(x, z, r=.28):
    torus(r, .05, RUB, x, 0, z, (PI / 2, 0, 0)); torus(r - .05, .016, CHROME, x, 0, z, (PI / 2, 0, 0)); cyl(.065, .12, STEEL, x, 0, z, (PI / 2, 0, 0), center=True)
    for i in range(10): a = i * PI / 5; tube([(x, 0, z), (x + math.cos(a) * (r - .05), 0, z + math.sin(a) * (r - .05))], .005, CHROME)
def kapcai(x, y, rz=0, s=1.25, rider=True, colr='#1c5fae'):
    global PAR; g = PAR = empty(x, y, 0, rz, s); B = M(colr, .3, coat=1); SEAT = M('#1c1c1e', .6)
    wheel(.63, .33); wheel(-.6, .33)
    for i in (-1, 1): tube([(.63, i * .085, .33), (.53, i * .085, .72)], .025, CHROME); tube([(-.6, i * .1, .33), (-.42, i * .11, .68)], .028, CHROME); tube([(-.6, i * .09, .33), (-.1, i * .07, .36)], .024, BLACK)
    tube([(.51, 0, .7), (.44, 0, .98)], .035, BLACK)
    # mudguards
    for cx, a0, a1, mm in ((.63, .25, 2.5, B), (-.6, .9, 3.3, B)):
        pts = [(cx + .355 * math.cos(a), 0, .33 + .355 * math.sin(a)) for a in np.linspace(a0, a1, 9)]
        V = [(p[0], w, p[2] - abs(w) * .25) for p in pts for w in (-.075, 0, .075)]; F = [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3) for i in range(8) for j in (0, 1)]
        me = bpy.data.meshes.new('mg'); me.from_pydata(V, [], F); o = obj(me, mm, smooth=True); o.modifiers.new('s', 'SOLIDIFY').thickness = .02
    # leg shield, body, tail
    V = []; prof = [(.5, .9), (.44, .7), (.34, .48), (.24, .34)]; ws = [(-.2, -.1), (-.12, .0), (0, .03), (.12, .0), (.2, -.1)]
    for px, pz in prof:
        for w, b in ws: V.append((px + b, w * (1.0 if pz > .6 else .92), pz))
    F = [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(3) for j in range(4)]; me = bpy.data.meshes.new('sh'); me.from_pydata(V, [], F); o = obj(me, B, smooth=True); o.modifiers.new('s', 'SOLIDIFY').thickness = .025; q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = 2
    tube([(.44, 0, .85), (.25, 0, .52), (0, 0, .5), (-.25, 0, .6)], .075, B); box(.62, .2, .2, B, -.42, 0, .55, (0, -.12, 0), bev=.08, segs=4); box(.68, .25, .1, SEAT, -.3, 0, .73, (0, -.04, 0), bev=.05, segs=4)
    box(.1, .17, .07, RED, -.77, 0, .66, bev=.03); box(.02, .2, .13, WHITE, -.84, 0, .48, (0, .25, 0), bev=.005)
    box(.3, .17, .19, STEEL, .02, 0, .26, bev=.05); cyl(.075, .2, STEEL, .2, 0, .36, (0, PI / 2, 0), center=True); tube([(.18, -.1, .3), (0, -.14, .2), (-.35, -.15, .24)], .022, CHROME); cyl(.048, .42, CHROME, -.5, -.15, .28, (0, PI / 2 - .1, 0), center=True)
    # rack, handlebar, lamp, mirrors, basket
    for i in (-1, 1): tube([(-.55, i * .09, .8), (-.88, i * .09, .84)], .012, CHROME)
    box(.16, .22, .16, B, .47, 0, .92, bev=.07, segs=4); ball(.085, WARM, .56, 0, 1.0, (.5, 1, 1)); tube([(.36, -.36, 1.03), (.44, -.18, 1.05), (.46, 0, 1.0), (.44, .18, 1.05), (.36, .36, 1.03)], .014, CHROME)
    for i in (-1, 1): cyl(.024, .13, SEAT, .37, i * .33, 1.03, (PI / 2, 0, i * .25), center=True); tube([(.42, i * .24, 1.05), (.44, i * .3, 1.24)], .008, CHROME); ball(.065, BLACK, .44, i * .31, 1.28, (.3, 1, .75))
    bw = CHROME
    for h, e in ((.86, .0), (.95, .012), (1.04, .025)):
        a, b = .63 - e, .92 + e; w = .15 + e; tube([(a, -w, h), (b, -w, h)], .007, bw); tube([(a, w, h), (b, w, h)], .007, bw); tube([(a, -w, h), (a, w, h)], .007, bw); tube([(b, -w, h), (b, w, h)], .007, bw)
    for t in np.linspace(-1, 1, 6): tube([(.92, t * .15, .86), (.945, t * .175, 1.04)], .005, bw)
    for t in np.linspace(0, 1, 6): X = .63 + .29 * t; tube([(X, -.15, .86), (X, -.175, 1.04)], .005, bw); tube([(X, .15, .86), (X, .175, 1.04)], .005, bw)
    box(.29, .3, .01, STEEL, .775, 0, .855, bev=0); pine(.72, -.05, .88, .95); pine(.83, .07, .86, .85); PAR = g
    if rider:
        sk = M('#8d5a3b', .6); SH = M('#f4efe2', .8); PT = M('#5b4a3a', .85); hx = -.2
        ball(.19, PT, hx, 0, .86, (1.05, 1, .75)); ball(.2, SH, hx + .03, 0, 1.12, (.82, 1.05, 1.5), (0, .12, 0)); cyl(.085, .16, sk, hx + .07, 0, 1.36)
        for i in (-1, 1):
            tube([(hx, i * .1, .85), (hx + .2, i * .15, .88), (hx + .38, i * .19, .8), (hx + .38, i * .19, .58), (hx + .32, i * .18, .38)], .075, PT)
            box(.27, .1, .07, M('#5e8c6a', .7), hx + .38, i * .18, .29, bev=.03)
            tube([(hx + .05, i * .2, 1.32), (hx + .13, i * .3, 1.12), (hx + .36, i * .33, 1.06)], .055, SH); tube([(hx + .3, i * .325, 1.075), (.37, i * .33, 1.06)], .04, sk); ball(.05, sk, .37, i * .33, 1.055)
        HX = hx + .1; ball(.15, sk, HX, 0, 1.58, (1, .95, 1.12))
        ball(.185, M('#e8c21f', .25, coat=1), HX - .02, 0, 1.63, (1.05, 1, 1.0)); ball(.142, sk, HX + .07, 0, 1.56, (1, .92, 1.05)); tube([(HX + .15, -.14, 1.66), (HX + .235, 0, 1.68), (HX + .15, .14, 1.66)], .016, BLACK)
        for i in (-1, 1): ball(.02, BLACK, HX + .205, i * .055, 1.59); ball(.033, sk, HX + .05, i * .14, 1.55)
        ball(.03, sk, HX + .22, 0, 1.55); tube([(HX + .195, -.07, 1.495), (HX + .222, 0, 1.515), (HX + .195, .07, 1.495)], .019, M('#e9e6df', .9))
        tube([(HX - .02, -.17, 1.56), (HX + .04, -.12, 1.42), (HX + .08, 0, 1.4), (HX + .04, .12, 1.42), (HX - .02, .17, 1.56)], .009, BLACK)
        ball(.012, sk, 0, 0, 0)
    PAR = None

# ---- lori sawit, faces +x
def lorry(x, y, rz=0, s=1.0):
    global PAR; PAR = empty(x, y, 0, rz, s); C = M('#2e6fb7', .35, coat=.8); T_ = M('#d9572a', .55, noise='#b8481f', nscale=3); F_ = M('#33373a', .7)
    box(7.6, .9, .28, F_, -.3, 0, .72)
    def wh(X, Y, w=.32):
        cyl(.5, w, RUB, X, Y, .5, (PI / 2, 0, 0), n=32, center=True); cyl(.27, w + .03, M('#d8d3c6', .5), X, Y, .5, (PI / 2, 0, 0), center=True); cyl(.1, w + .1, F_, X, Y, .5, (PI / 2, 0, 0), center=True)
    for i in (-1, 1): wh(2.75, i * 1.0); wh(-1.9, i * .95, .55); wh(-3.05, i * .95, .55); box(2.5, .6, .06, F_, -2.45, i * .95, 1.12); box(1.1, .1, .35, F_, .7, i * 1.0, .5)
    # cab
    box(2.0, 2.3, 1.05, C, 2.85, 0, .75, bev=.12, segs=4); box(1.95, 2.26, 1.15, C, 2.83, 0, 1.72, bev=.14, taper=(.86, .92, -.1), segs=4)
    box(.05, 1.95, .8, DARK, 3.735, 0, 1.92, (0, -.115, 0), bev=.02)
    for i in (-1, 1):
        box(1.05, .05, .68, DARK, 2.95, i * 1.09, 1.98, (i * .07, 0, 0), bev=.02); box(.1, .4, .24, WARM, 3.84, i * .8, 1.02, bev=.05); box(.1, .14, .16, ORANGE, 3.84, i * 1.04, 1.02, bev=.03); tube([(3.6, i * 1.12, 2.3), (3.95, i * 1.34, 2.3), (3.95, i * 1.34, 1.95)], .02, BLACK); box(.07, .2, .42, BLACK, 3.95, i * 1.34, 1.75, bev=.03); box(.2, .03, .05, CHROME, 2.45, i * 1.17, 1.5, bev=.01)
        box(1.6, .02, .16, WHITE, 2.85, i * 1.155, 1.22, bev=0)
    box(.08, 1.2, .3, BLACK, 3.84, 0, 1.0, bev=.02); [box(.1, 1.16, .03, CHROME, 3.85, 0, 1.05 + k * .08, bev=.005) for k in range(3)]; box(.25, 2.3, .28, WHITE, 3.85, 0, .5, bev=.06); box(.03, .6, .15, BLACK, 3.99, 0, .56, bev=.01); text('SAWIT 1', .12, WHITE, 4.01, 0, .635, (PI / 2, 0, PI / 2), depth=.002)
    box(.4, 1.8, .22, WHITE, 2.9, 0, 2.86, bev=.05); text('LORI SAWIT', .19, RED, 3.105, 0, 2.97, (PI / 2, 0, PI / 2), depth=.004)
    # tray with posts and mesh
    L0, L1 = -4.1, 1.65; Lc, Lw = (L0 + L1) / 2, L1 - L0; box(Lw, 2.45, .14, T_, Lc, 0, 1.18)
    for i in (-1, 1):
        box(Lw, .06, .75, T_, Lc, i * 1.2, 1.3, bev=.02); box(Lw, .09, .09, T_, Lc, i * 1.2, 2.72, bev=.02)
        for k in range(9): box(.08, .1, 1.45, T_, L0 + .05 + k * (Lw - .1) / 8, i * 1.21, 1.3, bev=.015)
        for k in range(5): box(Lw, .025, .025, T_, Lc, i * 1.2, 2.17 + k * .11, bev=0)
    for X in (L0, L1): box(.07, 2.4, 1.5, T_, X, 0, 1.28, bev=.02)
    box(3.3, .06, .5, T_, Lc, -1.27, 1.42, bev=.02); text('MUATAN: HARAPAN', .3, WHITE, Lc, -1.305, 1.67, depth=.004)
    for k in range(230):
        X, Y = R.uniform(L0 + .35, L1 - .35), R.uniform(-.92, .92); top = 2.55 + .75 * (1 - ((X - Lc) / (Lw / 2)) ** 2) * (1 - (Y / 1.25) ** 2); bunch(X, Y, top - R.uniform(0, .55), R.uniform(.85, 1.1))
    PAR = None

def cow(x, y, rz, c='#b98a5e', s=1.0):
    global PAR; PAR = empty(x, y, 0, rz, s); m = M(c, .85); d = M('#6b4a31', .85)
    ball(.42, m, 0, 0, .98, (1.75, .82, .95)); ball(.2, m, .55, 0, 1.38, (.9, .8, 1.0)); tube([(.6, 0, 1.1), (.85, 0, 1.25), (1.02, 0, 1.35)], .17, m); ball(.17, m, 1.12, 0, 1.36, (1.45, .85, .95), (0, .5, 0)); ball(.1, M('#e4cdb4', .8), 1.3, 0, 1.24, (.9, 1, .8))
    for i in (-1, 1):
        ball(.09, m, .98, i * .2, 1.44, (.5, 1.3, .6)); tube([(1.0, i * .07, 1.5), (1.0, i * .13, 1.62), (1.05, i * .11, 1.7)], .018, M('#e8e0cd', .5)); ball(.02, BLACK, 1.2, i * .125, 1.42)
        for X in (.48, -.5): tube([(X, i * .2, .95), (X, i * .2, .5), (X, i * .2, .06)], .075, m); cyl(.07, .09, d, X, i * .2, 0)
    tube([(-.72, 0, 1.15), (-.85, 0, .9), (-.82, 0, .55)], .022, m); ball(.06, d, -.82, 0, .5, (1, 1, 1.6)); PAR = None

# ======== the site ========
DISK = 38
CUR = 'Disk'
GRASS = M('#5f8f35', .95, noise='#3f7429', nscale=.55); EARTH = M('#a2552c', .95, noise='#8a4422', nscale=.5); TAR = M('#4b4d4f', .9, noise='#3f4143', nscale=1.5); PAVE = M('#d3cbbb', .85, noise='#c4bbaa', nscale=.6)
cyl(DISK, 1.4, GRASS, 0, 0, -1.4, n=160); cyl(DISK - 1.4, 1.8, M('#7a4327', .95, noise='#5c301b', nscale=.7), 0, 0, -3.1, r2=DISK - .05, n=160)
CUR = 'Site'
def half(y): return math.sqrt(DISK ** 2 - y * y)
def strip(y0, y1, mat, z, h=.05):          # a band across the disk, following its edge
    ys = np.linspace(y0, y1, 12); V = [(s * (half(y) - .02), y, zz) for y in ys for s in (-1, 1) for zz in (z, z + h)]; F = []
    for i in range(11): a, b = i * 4, i * 4 + 4; F += [(a + 1, a + 3, b + 3, b + 1), (a, a + 1, b + 1, b), (a + 3, a + 2, b + 2, b + 3)]
    me = bpy.data.meshes.new('strip'); me.from_pydata(V, [], F); obj(me, mat)
strip(-22.4, -11.2, EARTH, 0, .04); strip(-20.6, -13.4, TAR, 0, .09)
for k in range(-18, 19): 
    if abs(k * 2 - 4.5) > 1.2 and abs(k * 2) < half(17) - 1: box(1.1, .12, .02, WHITE, k * 2, -17, .085, bev=0)
box(44, 11.5, .22, PAVE, 0, -5.4, 0, bev=.05)
for k in range(-21, 22): box(.03, 11.4, .012, M('#a9a08f', .9), k, -5.4, .215, bev=0)
for k in range(11): box(43.9, .03, .012, M('#a9a08f', .9), 0, -10.6 + k, .215, bev=0)
box(43, .4, .03, YEL, 0, -10.6, .215, bev=.01); box(.5, 9, .03, YEL, 5, -6, .216, bev=.01)
# planters with small pineapples
for x in (-17, -9.5, 13.5):
    box(4.2, 1.3, .55, CONC, x, -8.4, .2, bev=.06); box(3.9, 1.0, .06, M('#4a2e1d', .95), x, -8.4, .72, bev=0)
    for k in range(6):
        px = x - 1.6 + k * .64; pine(px, -8.4, .95, 1.15)
        for a in range(9): t = a * .7; cyl(.035, .6, M('#5b8f4a', .6), px + math.cos(t) * .16, -8.4 + math.sin(t) * .16, .74, (-.75 * math.sin(t), .75 * math.cos(t), 0), r2=.003, n=5)
# station: ground hall
CUR = 'Station'
box(38, 13, .3, PAVE, 0, 7, .0); DECK = 7.2
for x in range(-18, 19, 6):
    for y in (1.3, 12.7): cyl(.42, DECK - .3, CONC, x, y, .3)
for y in (1.9, 12.4):
    for x0, x1 in (((-15, 2), (8, 18.4)) if y < 2 else ((-15, 18.4),)):
        box(x1 - x0, .06, 5.9, GLASS, (x0 + x1) / 2, y, .5, bev=0)
        n = int((x1 - x0) / 1.7)
        for k in range(n + 1): box(.09, .16, 6.2, DGREEN, x0 + k * (x1 - x0) / n, y, .4, bev=.01)
        for z in (.45, 2.9, 6.3): box(x1 - x0, .18, .12, DGREEN, (x0 + x1) / 2, y, z, bev=.01)
box(.06, 10.5, 5.9, GLASS, 18.4, 7.1, .5, bev=0); [box(.16, .09, 6.2, DGREEN, 18.4, 1.9 + k * 1.75, .4, bev=.01) for k in range(7)]
box(3.6, 11.2, 15.2, WHITE, -17.2, 7.0, .2, bev=.1)                      # lift and stair tower
for k in range(24): box(3.75, .1, .16, WOOD, -17.2, 1.36, 1.3 + k * .55, bev=.02); box(.1, 11.0, .16, WOOD, -19.03, 7.0, 1.3 + k * .55, bev=.02)
box(33, .1, 5.2, M('#efe3c8', .8), 1.5, 11.9, .6, bev=0)                  # mural wall
for i, (c, h0) in enumerate((('#a9c46c', 3.6), ('#6fa04a', 2.8), ('#3c7a3f', 1.9))):
    V = []; n = 60
    for k in range(n + 1): X = -14.5 + 32 * k / n; V += [(X, 11.83 - i * .02, .6), (X, 11.83 - i * .02, .6 + h0 + .5 * math.sin(X * .45 + i * 2) + .25 * math.sin(X * 1.1 + i))]
    me = bpy.data.meshes.new('mural'); me.from_pydata(V, [], [(k * 2, k * 2 + 2, k * 2 + 3, k * 2 + 1) for k in range(n)]); obj(me, M(c, .8))
cyl(1.0, .04, ORANGE, 9, 11.84, 4.9, (PI / 2, 0, 0), center=True)
for k in range(8): x = -1.5 + k * 1.5; box(.32, 1.7, 1.05, STEEL, x, 6, .3, bev=.06); box(.34, .3, .05, LIGHT, x, 5.3, 1.35, bev=.01); box(.5, .05, .7, M('#ef8b3a', .2, 0, 0, .4), x + .45, 6, .55, bev=.02) if k < 7 else 0
for x in range(-12, 18, 4):
    for y in (4, 8.5): box(2.6, .25, .06, LIGHT, x, y, 6.75, bev=.01)
for x in (-11, -8.6): box(1.0, .7, 1.9, GREEN, x, 10.9, .3, bev=.06); box(.7, .05, .5, M('#bfe8ff', .3, 0, 2), x, 10.53, 1.3, bev=.02)
# entrance canopy
box(7.4, 6.4, .22, WHITE, 5, -.9, 3.9, bev=.08); box(7.0, 6.0, .06, WOOD, 5, -.9, 3.85, bev=.01); box(7.5, .12, .75, ORANGE, 5, -4.1, 3.75, bev=.03); text('MASUK  •  JEMPUT NAIK', .36, WHITE, 5, -4.18, 4.13)
for x in (1.8, 8.2): cyl(.11, 3.7, DGREEN, x, -3.6, .2)
for x in (3.4, 6.6): box(.9, .2, .04, LIGHT, x, -2, 3.8, bev=.01)
# platform deck
box(38.6, 14.2, .9, CONC, 0, 7, DECK - .2, bev=.08)
box(38.6, .3, 2.2, WHITE, 0, -.25, DECK - .2, bev=.06); box(38.6, .3, 2.2, WHITE, 0, 14.25, DECK - .2, bev=.06)
box(26, .12, 1.7, GREEN, 0, -.46, DECK + .05, bev=.03); box(26, .13, .12, ORANGE, 0, -.47, DECK + .05, bev=.01)
text('MRT FELDA BUKIT RAMUN', 1.22, WHITE, 0, -.55, DECK + 1.0, depth=.05)
box(5.4, .12, .8, ORANGE, 16.2, -.46, DECK + .5, bev=.03); text('STESEN KONSEP', .46, WHITE, 16.2, -.54, DECK + .9, depth=.02)
box(38, 5.2, .95, CONC, 0, 7, DECK + .7, bev=.03)
for y in (4.55, 9.45):
    box(38, .3, .03, YEL, 0, y, DECK + 1.64, bev=0); box(37.6, .05, 1.35, GLASS, 0, y - .12 if y < 7 else y + .12, DECK + 1.65, bev=0); box(37.6, .09, .1, DGREEN, 0, y - .12 if y < 7 else y + .12, DECK + 2.95, bev=.02)
for x in (-9, -2, 5, 12): box(2.4, .5, .1, WOOD, x, 7.6, DECK + 2.05, bev=.03); [box(.1, .4, .4, DGREEN, x + i, 7.6, DECK + 1.65, bev=.02) for i in (-.9, .9)]
B1 = box(3.2, .14, .8, DGREEN, 1.5, 6.4, DECK + 4.3, bev=.03); B1t = text('KL  999 min', .4, M('#ffb347', .5, 0, 4), 1.5, 6.31, DECK + 4.7, depth=.01)
box(.14, 3.0, .95, DGREEN, 4.4, 6.7, DECK + 4.15, bev=.03); text('KUALA LUMPUR', .2, WHITE, 4.48, 6.7, DECK + 4.87, (PI / 2, 0, PI / 2), depth=.005); text('999 min', .46, M('#ffb347', .5, 0, 4), 4.48, 6.7, DECK + 4.45, (PI / 2, 0, PI / 2), depth=.005); [box(.05, .05, 1.9, DGREEN, 4.4, 6.7 + i, DECK + 5.05, bev=0) for i in (-1.2, 1.2)]
[box(.05, .05, 1.6, DGREEN, 1.5 + i, 6.4, DECK + 5.1, bev=0) for i in (-1.3, 1.3)]
# leaf roof: a frond-shaped shell with ribs and skylights
nu, nv, HL = 44, 14, 23.5
def roofp(u, v, dz=0):
    w = 9.6 * (1 - .62 * abs(u) ** 2.6); return Vector((u * HL, 7 + v * w - 0.6 * (1 - u * u), 14.9 + 2.7 * (1 - abs(v) ** 1.7) + 1.7 * u * u - .9 * abs(v) ** 3 + dz))
V = [tuple(roofp(-1 + 2 * i / nu, -1 + 2 * j / nv)) for i in range(nu + 1) for j in range(nv + 1)]; F = []; MI = []
for i in range(nu):
    for j in range(nv): a = i * (nv + 1) + j; F.append((a, a + nv + 1, a + nv + 2, a + 1)); MI.append(1 if i % 4 == 1 and 2 <= j < nv - 2 and j not in (6, 7) else 0)
me = meshpy(V, F, [M('#f1eee4', .35, coat=.3), M('#8fd0b2', .1, 0, 0, .55)], MI, 'roof'); me.shade_smooth(); o = obj(me, None); o.modifiers.new('s', 'SOLIDIFY').thickness = .16
for i in range(0, nu + 1, 4): u = -1 + 2 * i / nu; tube([tuple(roofp(u, v, -.22)) for v in np.linspace(-.99, .99, 15)], .11, WOOD, 3)
tube([tuple(roofp(u, 0, .08)) for u in np.linspace(-1.02, 1.02, 25)], .3, GREEN, 3)
for s in (-1, 1): tube([tuple(roofp(u, s, 0)) for u in np.linspace(-1, 1, 31)], .17, GREEN, 3)
for x in range(-15, 16, 6):
    b = Vector((x, 7, DECK + 1.6)); m_ = b + Vector((0, 0, 2.9)); tube([tuple(b), tuple(m_)], .2, WHITE)
    for s in (-1, 1): tube([tuple(m_), tuple(roofp(x / HL, s * .55, -.2))], .13, WHITE)
# guideways, piers, rails
CUR = 'Line'
def guideway(x0, x1, y):
    L = x1 - x0; X = (x0 + x1) / 2; box(L, 4.3, .5, CONC, X, y, DECK, bev=.05); box(L, 2.2, .9, CONC, X, y, DECK - .85, bev=.2)
    for s in (-1, 1): box(L, .22, 1.35, CONC, X, y + s * 2.1, DECK, bev=.04)
def rails(x0, x1, y):
    for s in (-.72, .72): box(x1 - x0, .09, .16, STEEL, (x0 + x1) / 2, y + s, DECK + .72, bev=0)
def pier(x, y): cyl(.75, DECK - 1.6, CONC, x, y, 0); box(1.7, 1.6, 1.0, CONC, x, y, DECK - 1.75, bev=.1, taper=(1.05, 1.9, 0))
for y in (2.1, 11.9):
    e = half(y) - .3
    guideway(-e, -19.3, y); guideway(19.3, e, y); rails(-e, e, y)
    for x in (-32, 32): pier(x, y)
# train at the front track, nose to +x
CUR = 'Train'; TZ = DECK + .95; TY = 2.1
def car(x0, x1, nose=False):
    L = x1 - x0; X = (x0 + x1) / 2; W = M('#f5f3ec', .25, coat=.8)
    box(L, 2.75, 3.3, W, X, TY, TZ, bev=.38, segs=5)
    for s in (-1, 1):
        box(L - .9, .05, 1.05, DARK, X, TY + s * 1.375, TZ + 1.45, bev=.02); box(L - .8, .05, .34, GREEN, X, TY + s * 1.378, TZ + .62, bev=.01); box(L - .8, .05, .1, ORANGE, X, TY + s * 1.38, TZ + 1.02, bev=.01)
        for k in range(4): dx = x0 + L * (k + .5) / 4; box(1.4, .06, 2.15, M('#dfe3df', .3, coat=.5), dx, TY + s * 1.385, TZ + .45, bev=.02); [box(.5, .07, 1.0, DARK, dx + i, TY + s * 1.39, TZ + 1.45, bev=.05) for i in (-.33, .33)]
    box(L * .5, 1.7, .3, M('#c9ccc8', .5), X, TY, TZ + 3.25, bev=.08); box(L - 1, 2.1, .45, BLACK, X, TY, TZ - .25)
    if nose:
        box(1.9, 2.7, 3.25, W, x1 + .35, TY, TZ + .02, bev=.55, taper=(.5, .9, -.45), segs=6); box(.12, 1.9, 1.35, DARK, x1 + .98, TY, TZ + 1.5, (0, -.29, 0), bev=.05)
        for s in (-1, 1): box(.1, .5, .14, WARM, x1 + 1.27, TY + s * .85, TZ + .95, bev=.03)
        box(.1, 1.6, .16, ORANGE, x1 + 1.3, TY, TZ + .55, bev=.03)
for i in range(3): car(-29 + i * 17.6, -29 + i * 17.6 + 17.3, i == 2)
# barrier, ticket machine
CUR = 'Site'
BX = 5.0
box(.45, .45, 1.15, YEL, BX, -13.0, .05, bev=.05); box(.5, .5, .1, BLACK, BX, -13.0, 1.15, bev=.03)
for k in range(9): box(.09, .72, .16, RED if k % 2 == 0 else WHITE, BX, -13.35 - k * .72, 1.0, bev=.01)
box(.5, .5, 1.35, GREEN, BX - 1.9, -12.9, .05, bev=.06); box(.36, .04, .3, M('#ffcf7a', .4, 0, 2.5), BX - 1.9, -13.16, .95, bev=.01)
box(.1, .1, 2.6, DGREEN, BX + 6.8, -12.0, 0, bev=.02); box(1.9, .1, 1.0, WHITE, BX + 6.8, -12.08, 2.3, bev=.04); text('PARK & RIDE', .2, GREEN, BX + 6.8, -12.145, 3.02, depth=.005); text('Motor • Lori • Lembu', .15, DGREEN, BX + 6.8, -12.145, 2.66, font='Inter:bold', depth=.005)
CUR = 'Cast'
kapcai(BX - 2.05, -15.4, 0, 1.3)
lorry(-10.5, -12.4, 0, 1.05)
cow(13.6, -14.6, -2.75); cow(17.5, -23.5, .6, '#8a5c3b', .95)
person(7.4, -9.2, -.5, '#e58aa0', head='tudung', long=True, bag='#d9452b', s=1.12, z=.22); person(-.8, -6.6, .4, '#2f7d6b', head='songkok', s=1.12, z=.22); person(3.8, -8.2, .2, '#f0f0ea', '#234a86', s=.85, bag='#234a86', z=.22); person(5.0, -8.0, -.3, '#f0f0ea', '#234a86', s=.8, z=.22)
for i, x in enumerate((-13, -7, -4, 3, 8.5, 14)): person(x, 6.2 + (i % 2) * .5, R.uniform(-.6, .6), R.choice(['#c8321f', '#e9b23a', '#3b6fb0', '#7b4a8c']), head=('hair', 'tudung')[i % 2], z=DECK + 1.65)
# collecting point with bunches
for k in range(26): bunch(-1.5 + R.gauss(0, 1.1) - 20, -21.6 + R.gauss(0, .5), .28 + (.3 if k > 17 else 0))
for k in range(9): bunch(10.2 + R.gauss(0, .55), -21.4 + R.gauss(0, .25), .27 + (.32 if k > 6 else 0))
# palms on an estate triangle, ground cover
def blocked(x, y, m=0): return (-23.5 - m < y < 17 + m and abs(x) < 25 + m) or (-23.5 - m < y < -9.5) or (-2.5 - m < y < 16.5 + m)
def palm(x, y, s=1):
    global CUR; old = CUR; CUR = 'Front' if CUR == 'Palms' and y < -22 and x > -9 else CUR; o = obj(R.choice(PALMS), None, (x, y, 0), (0, 0, R.uniform(0, 6.28))); o.scale = (s,) * 3; CUR = old
SP = 8.6
def grid(xm, y0, y1):
    j = math.floor(y0 / (SP * .866))
    while j * SP * .866 < y1:
        for i in range(-int(xm / SP) - 1, int(xm / SP) + 2): yield i * SP + (j % 2) * SP / 2 + R.uniform(-.4, .4), j * SP * .866 + R.uniform(-.4, .4)
        j += 1
CUR = 'Palms'
for x, y in grid(40, -38, 38):
    if math.hypot(x, y) < DISK - 2.2 and not blocked(x, y, 1.2) and not 17 < y < 25: palm(x, y, R.uniform(.92, 1.08))
for x, y, q in ((-33, -6, 1.1), (-26.3, -5.6, 1.0), (30.5, -5.8, 1.0), (-19, 21, 1.45), (-10.5, 20.5, 1.5), (-2, 21.5, 1.45), (6.5, 20.5, 1.5), (15, 21, 1.4), (-27, 20, 1.4), (24, 20, 1.35)): palm(x, y, q)
CUR = 'Cover'
for k in range(2600):
    a = R.uniform(0, 6.28); d = DISK * math.sqrt(R.random()) - .3; x, y = d * math.cos(a), d * math.sin(a)
    if (-22.6 < y < -11) or (abs(x) < 22.3 and -11.5 < y < 13.8): continue
    o = obj(R.choice(TUFT), None, (x, y, 0), (0, 0, R.uniform(0, 6))); o.scale = (R.uniform(.8, 1.7),) * 3
CUR = 'Estate'                              # the endless plantation, for street-level views only
me = bpy.data.meshes.new('gnd'); S_ = 700; me.from_pydata([(-S_, -S_, -.03), (S_, -S_, -.03), (S_, S_, -.03), (-S_, S_, -.03)], [], [(0, 1, 2, 3)]); obj(me, M('#35702a', 1, noise='#2a5c25', nscale=.12)); GND = me
for s in (-1, 1): box(260, 11.2, .04, EARTH, s * (half(17) + 128), -16.8, -.012, bev=0); box(260, 7.2, .078, TAR, s * (half(17) + 128), -17, 0, bev=0)
for y in (2.1, 11.9):
    e = half(y) - .3
    for s in (-1, 1): a, b = sorted((s * e, s * 220)); guideway(a, b, y); rails(a, b, y); [pier(s * x, y) for x in range(48, 220, 16)]
for x, y in grid(330, -75, 330):
    if math.hypot(x, y) > DISK - 1 and not (-23.5 < y < 17) and (y > -30 or x < -30) and abs(x) < 62 + abs(y) * .9 and not (y < -22 and x > -9): palm(x, y, R.uniform(.92, 1.12))
for k in range(26): ball(1, M(('#5c8f78', '#78a598', '#94b9ae')[k % 3], 1), -620 + k * 47, 440 + (k % 3) * 70, -8, (95 + 13 * (k * 5 % 4), 50, 20 + 5 * (k * 7 % 5) + 7 * (k % 3)), n=4)

CUR = 'Frame'; HP = obj(PALMS[3], None, (6.8, -30, -1), (0, 0, 1)); HP.scale = (1.25,) * 3
CUR = 'FrontE'
for x, y in grid(200, -120, -26):
    if x > -9 and math.hypot(x, y) > DISK - 1: palm(x, y, R.uniform(.92, 1.12))
CUR = 'Fill'
for x, y in grid(48, -9, 24):
    if y > -9.5: palm(x, y, R.uniform(.95, 1.15))
# ---- sky, sun, cameras
sun = bpy.data.lights.new('Sun', 'SUN'); sun.energy = 5.4; sun.color = (1, .86, .68); sun.angle = .015; so = bpy.data.objects.new('Sun', sun); so.rotation_euler = Euler((math.radians(52), 0, math.radians(38))); sc.collection.objects.link(so)
w = bpy.data.worlds.new('Sky'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
out = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground'); bg2 = nt.nodes.new('ShaderNodeBackground'); mx = nt.nodes.new('ShaderNodeMixShader'); lp = nt.nodes.new('ShaderNodeLightPath')
g = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(g.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs[2], rp.inputs[0]); nt.links.new(rp.outputs[0], bg2.inputs[0])
e = rp.color_ramp.elements; e[0].position = 0; e[0].color = lin('#ffe9bd'); e[1].position = .42; e[1].color = lin('#1f8fc9'); q = e.new(.16); q.color = lin('#8fd0e0')
bg.inputs[0].default_value = lin('#a9cfe6'); bg.inputs[1].default_value = .75; bg2.inputs[1].default_value = 1.25
nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(bg.outputs[0], mx.inputs[1]); nt.links.new(bg2.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
cd = bpy.data.cameras.new('Cam'); cam = bpy.data.objects.new('Cam', cd); sc.collection.objects.link(cam); sc.camera = cam; cd.clip_end = 2000; cd.sensor_fit = 'VERTICAL'
def look(p, t, fovv, sx=0, sy=0): cam.location = p; cam.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cd.angle = math.radians(fovv); cd.shift_x = sx; cd.shift_y = sy
def flat_bg(c):
    for l in list(bg2.inputs[0].links): nt.links.remove(l)
    bg2.inputs[0].default_value = lin(c)
def view(v):
    COL['Estate'].hide_render = v == 'disk'; COL['Front'].hide_render = v != 'disk'
    HP.hide_render = v == 'disk'
    if v == 'hero': look((29, -39.5, 17.5), (-2.4, -1.5, 7.6), 52)
    if v == 'heroB': look((27, -36, 15), (-2.5, -3, 6.9), 50)
    if v == 'heroC': look((21, -30, 8), (-4, -5, 6.6), 57)
    air = v == 's4'; COL['FrontE'].hide_render = not air; COL['Fill'].hide_render = v != 's2'
    if air: GND.materials[0] = GRASS; COL['Front'].hide_render = False; HP.hide_render = True
    if v[0] == 's' and v != 's4': HP.hide_render = True
    if v == 's2':
        for n in ('Station', 'Line', 'Train'): COL[n].hide_render = True
        bpy.context.view_layer.update()
        for o in [q for q in sc.objects if q.data]:
            c = o.users_collection[0].name; bb = [o.matrix_world @ Vector(q) for q in o.bound_box]; ym = max(q.y for q in bb); zm = max(q.z for q in bb); p = o.matrix_world.translation
            if c == 'Site' and (ym > -11.1 or zm > .3) and not o.data.name.startswith('ffb'): o.hide_render = True
            if c == 'Estate' and (abs(p.y - 2.1) < 3 or abs(p.y - 11.9) < 3) and not o.data.name.startswith(('sawit', 'gnd')): o.hide_render = True
            if c == 'Cast':
                t = o
                while t.parent: t = t.parent
                if not (abs(t.location.x - 2.95) < .1 and t.location.y < -15): o.hide_render = True
        look((9.5, -20.5, 2.1), (1.2, -14.2, 2.3), 50)
    if v == 's4': look((52, -74, 58), (-3, 2, 3), 36)
    if v == 's5': look((19.5, -20.5, 3.0), (6, -13.2, 1.9), 42)
    if v == 's6': look((8.6, -19.6, 2.2), (3.1, -14.8, 1.55), 36)
    B1.hide_render = B1t.hide_render = v == 's7'; sc.view_settings.exposure = EXP = {'s7': 1.25, 's2': .5}.get(v, .25); render.exp = EXP
    if v == 's8': look((2.2, -25.5, 3.6), (-10.2, -12.2, 2.3), 30)
    if v == 's7': look((11.3, 5.35, 10.75), (3.6, 6.5, 11.35), 46)
    if v == 'disk': flat_bg('#f2c879'); a, el, r = .5, .42, 150; look((math.sin(a) * math.cos(el) * r, -math.cos(a) * math.cos(el) * r, 3 + math.sin(el) * r), (0, 0, 4), 40)
    if v == 'hero2': look((14, -36, 7.5), (-1, -2, 8.2), 47)
    if v == 'hero3': look((8.5, -25.5, 3.0), (-.8, -6, 7.2), 66)
    if v == 'pakcik': look((9.5, -21.5, 2.5), (2.4, -14.6, 1.6), 34)
    if v == 'lorry': look((3, -26, 4), (-10.5, -12, 2), 34)
def render(path, W, H, spp):
    sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = spp; c.use_denoising = True; c.max_bounces = 6; c.transparent_max_bounces = 12; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False
    sc.render.resolution_x, sc.render.resolution_y = W, H; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = getattr(render, 'exp', .25); sc.render.use_persistent_data = True
    sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True); print('rendered', path, '%.0fs' % (time.time() - t), flush=True)
if __name__ == '__main__':
    os.makedirs('out', exist_ok=True); W, H, S = map(int, sys.argv[2:5])
    for v in sys.argv[1].split(','): view(v); render(f'{os.path.abspath("out")}/{v}{sys.argv[5] if len(sys.argv) > 5 else ""}.png', W, H, S)
