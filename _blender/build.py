"""
Electric arc furnace (EAF) — hero scene for Termogradnje.
Modelled after a classic ~40 t top-charged EAF: water-cooled upper shell,
refractory hearth, sprung roof with three graphite electrodes, electrode
arms with copper busbars and water-cooled cables, roof-lift gantry,
4th-hole fume elbow, slag door with slag running out, steel-plant hall.
Units: metres. Furnace centre at the origin, slag door faces the camera.
"""
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix

random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
TAU = math.tau

# ------------------------------------------------------------------ helpers
def link(ob):
    S.collection.objects.link(ob); return ob

def finish(name, bm, mat, smooth=False, bevel=0.0, seg=2):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    ob = link(bpy.data.objects.new(name, me))
    if mat: me.materials.append(mat)
    if bevel:
        m = ob.modifiers.new('bev', 'BEVEL'); m.width = bevel; m.segments = seg; m.limit_method = 'ANGLE'
        m.harden_normals = False
    return ob

def box(name, size, loc, mat, rot=(0, 0, 0), bevel=0.012):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    ob = finish(name, bm, mat, bevel=bevel)
    ob.location = loc; ob.rotation_euler = rot; return ob

def cyl(name, p1, p2, r, mat, seg=32, smooth=True, cap=True):
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1; L = d.length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, segments=seg, radius1=r, radius2=r, depth=L)
    ob = finish(name, bm, mat, smooth=smooth)
    ob.location = (p1 + p2) / 2
    ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return ob

def ring(name, r0, r1, z0, z1, a0, a1, mat, seg=48, smooth=True, bevel=0.0):
    """Annular sector (r0..r1, z0..z1, a0..a1). Full circle when a1-a0 >= TAU."""
    full = (a1 - a0) >= TAU - 1e-6
    bm = bmesh.new(); rows = []
    n = seg if full else seg
    for i in range(n + (0 if full else 1)):
        a = a0 + (a1 - a0) * i / n
        c, s = math.cos(a), math.sin(a)
        rows.append([bm.verts.new((r * c, r * s, z)) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1))])
    m = len(rows)
    for i in range(m if full else m - 1):
        A, B = rows[i], rows[(i + 1) % m]
        for k in range(4):
            bm.faces.new((A[k], A[(k + 1) % 4], B[(k + 1) % 4], B[k]))
    if not full:
        bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1])
    return finish(name, bm, mat, smooth=smooth, bevel=bevel)

def lathe(name, prof, mat, seg=64):
    bm = bmesh.new(); vs = [bm.verts.new((r, 0, z)) for r, z in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=TAU, steps=seg, use_merge=True)
    return finish(name, bm, mat, smooth=True)

def tube(name, pts, r, mat, smooth=True, res=10):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = r; cu.bevel_resolution = 4; cu.resolution_u = res; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS' if smooth else 'POLY'); sp.points.add(len(pts) - 1)
    for p, co in zip(sp.points, pts): p.co = (co[0], co[1], co[2], 1)
    if smooth: sp.use_endpoint_u = True; sp.order_u = min(4, len(pts))
    ob = link(bpy.data.objects.new(name, cu)); cu.materials.append(mat); return ob

def arc_pts(r, z, a0, a1, n=24):
    return [(r * math.cos(a0 + (a1 - a0) * i / n), r * math.sin(a0 + (a1 - a0) * i / n), z) for i in range(n + 1)]

# ---------------------------------------------------------------- materials
def sock(node, name, typ=None):
    for s in node.inputs:
        if s.name == name and (typ is None or s.type == typ): return s
    raise KeyError(name)

def mat_base(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; return m, nt, nt.nodes, nt.links, nt.nodes['Principled BSDF']

def mat_steel(name, base, rust=0.22, soot=0.55, rough=(0.42, 0.85), metal=0.35, scale=1.6):
    m, nt, N, L, b = mat_base(name)
    tc = N.new('ShaderNodeTexCoord')
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = .62
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .5; mr.inputs['From Max'].default_value = .72; mr.inputs['To Max'].default_value = rust
    L.new(nz.outputs['Fac'], mr.inputs['Value'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    L.new(mr.outputs['Result'], sock(mix, 'Factor', 'VALUE'))
    sock(mix, 'A', 'RGBA').default_value = (*base, 1); sock(mix, 'B', 'RGBA').default_value = (0.19, 0.075, 0.03, 1)
    # soot / heat staining towards the top of everything near the furnace
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs['Vector'])
    nz2 = N.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 6; nz2.inputs['Detail'].default_value = 6
    L.new(tc.outputs['Object'], nz2.inputs['Vector'])
    mr2 = N.new('ShaderNodeMapRange'); mr2.inputs['From Min'].default_value = .35; mr2.inputs['From Max'].default_value = .7; mr2.inputs['To Max'].default_value = soot
    L.new(nz2.outputs['Fac'], mr2.inputs['Value'])
    mix2 = N.new('ShaderNodeMix'); mix2.data_type = 'RGBA'
    L.new(mr2.outputs['Result'], sock(mix2, 'Factor', 'VALUE'))
    L.new(mix.outputs[2], sock(mix2, 'A', 'RGBA')); sock(mix2, 'B', 'RGBA').default_value = (0.012, 0.011, 0.01, 1)
    L.new(mix2.outputs[2], b.inputs['Base Color'])
    mr3 = N.new('ShaderNodeMapRange'); mr3.inputs['To Min'].default_value = rough[0]; mr3.inputs['To Max'].default_value = rough[1]
    L.new(nz2.outputs['Fac'], mr3.inputs['Value']); L.new(mr3.outputs['Result'], b.inputs['Roughness'])
    b.inputs['Metallic'].default_value = metal
    # pitting / dents
    nz3 = N.new('ShaderNodeTexNoise'); nz3.inputs['Scale'].default_value = 38; nz3.inputs['Detail'].default_value = 8
    L.new(tc.outputs['Object'], nz3.inputs['Vector'])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .12; bump.inputs['Distance'].default_value = .02
    L.new(nz3.outputs['Fac'], bump.inputs['Height']); L.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m

def mat_simple(name, col, rough=.5, metal=0.0, bump=0.0, bscale=30):
    m, nt, N, L, b = mat_base(name)
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if bump:
        tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = bscale; nz.inputs['Detail'].default_value = 8
        L.new(tc.outputs['Object'], nz.inputs['Vector'])
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump
        L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def mat_hot(name, temp, strength, nscale=3.0, base=(0.02, 0.01, 0.005)):
    m, nt, N, L, b = mat_base(name)
    b.inputs['Base Color'].default_value = (*base, 1); b.inputs['Roughness'].default_value = .6
    bb = N.new('ShaderNodeBlackbody'); bb.inputs['Temperature'].default_value = temp
    L.new(bb.outputs['Color'], b.inputs['Emission Color'])
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = nscale; nz.inputs['Detail'].default_value = 6
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = strength * .45; mr.inputs['To Max'].default_value = strength * 1.4
    L.new(nz.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs['Result'], b.inputs['Emission Strength'])
    return m

def mat_bricks(name, scale=1.0, c1=(0.16, 0.11, 0.08), c2=(0.11, 0.085, 0.07), mortar=(0.05, 0.045, 0.04), dirt=.7):
    m, nt, N, L, b = mat_base(name)
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale, scale, scale)
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    br = N.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0
    br.inputs['Brick Width'].default_value = .23; br.inputs['Row Height'].default_value = .115; br.inputs['Mortar Size'].default_value = .008
    br.inputs['Color1'].default_value = (*c1, 1); br.inputs['Color2'].default_value = (*c2, 1); br.inputs['Mortar'].default_value = (*mortar, 1)
    br.offset = .5
    L.new(mp.outputs['Vector'], br.inputs['Vector'])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .35; nz.inputs['Detail'].default_value = 10
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .4; mr.inputs['From Max'].default_value = .65; mr.inputs['To Max'].default_value = dirt
    L.new(nz.outputs['Fac'], mr.inputs['Value'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    L.new(mr.outputs['Result'], sock(mix, 'Factor', 'VALUE'))
    L.new(br.outputs['Color'], sock(mix, 'A', 'RGBA')); sock(mix, 'B', 'RGBA').default_value = (0.03, 0.028, 0.026, 1)
    L.new(mix.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .82
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.invert = True
    L.new(br.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

M_SHELL = mat_steel('shell', (0.08, 0.078, 0.076), rust=.3)
M_PANEL = mat_steel('panel', (0.11, 0.105, 0.1), rust=.35, soot=.45)
M_STRUCT = mat_steel('struct', (0.15, 0.15, 0.155), rust=.18, soot=.35, scale=.9)
M_TOWER = mat_steel('tower', (0.3, 0.27, 0.26), rust=.15, soot=.3, scale=.7)        # light painted lattice tower
M_GRAPH = mat_simple('graphite', (0.045, 0.045, 0.05), rough=.48, metal=.25, bump=.08, bscale=60)
M_COPPER = mat_steel('copper', (0.55, 0.28, 0.16), rust=.0, soot=.4, rough=(.3, .55), metal=1.0, scale=3)
M_HOSE = mat_simple('hose', (0.02, 0.02, 0.02), rough=.72, bump=.04)
M_ROOFREF = mat_bricks('roof_refr', scale=1.0, c1=(0.12, 0.1, 0.09), c2=(0.09, 0.08, 0.075), dirt=.8)
M_FLOOR = mat_bricks('floor', scale=1.0, c1=(0.075, 0.06, 0.05), c2=(0.05, 0.045, 0.04), mortar=(0.025, 0.022, 0.02), dirt=.75)
M_LINING = mat_hot('lining', 1350, 3.0, nscale=4)
M_BATH = mat_hot('bath', 1750, 16.0, nscale=1.5)
M_SLAG = mat_hot('slag', 1500, 9.0, nscale=5)
M_CRUST = mat_hot('crust', 1000, .25, nscale=9, base=(0.03, 0.025, 0.02))
M_WALL = mat_steel('hallwall', (0.16, 0.17, 0.18), rust=.15, soot=.4, scale=.25)
M_RAIL = mat_steel('rail', (0.2, 0.19, 0.17), rust=.2, soot=.3, scale=2)
M_GLASS = mat_hot('glass', 9000, 2.2, nscale=.3, base=(0.2, 0.22, 0.25))

# ------------------------------------------------------------------ furnace
R_IN, R_SH = 2.55, 2.78        # refractory face / shell outer radius
DOOR_A, DOOR_W = math.radians(-68), math.radians(30)
d0, d1 = DOOR_A - DOOR_W / 2, DOOR_A + DOOR_W / 2
Z_DOOR0, Z_DOOR1 = 0.95, 2.0

# cradle / rocker base the vessel tilts on
box('cradle', (6.6, 6.6, .55), (0, 0, .275), M_STRUCT, bevel=.03)
for x in (-2.9, 2.9):                                  # tilt rockers seen edge-on under the cradle
    box('rocker', (.35, 5.8, .35), (x, 0, .12), M_STRUCT, bevel=.03)
# hearth bowl + lower shell, slag door cut out
ring('hearth', 0.0, R_SH, .55, .95, 0, TAU, M_SHELL, seg=96)
ring('shell_lo_a', R_IN, R_SH, .95, Z_DOOR1, d1, d0 + TAU, M_SHELL, seg=90)
ring('lining', R_IN - .25, R_IN, .95, 3.35, d1, d0 + TAU, M_LINING, seg=90)
ring('lining_door', R_IN - .25, R_IN, Z_DOOR1, 3.35, d0, d1, M_LINING, seg=12)
lathe('bath', [(0, 1.15), (R_IN - .24, 1.15)], M_BATH)
for i in range(16):                                    # vertical stiffeners on the lower shell
    a = i / 16 * TAU + .1
    if d0 - .08 < ((a + math.pi) % TAU) - math.pi < d1 + .08: continue
    box('rib', (.32, .08, Z_DOOR1 - .6), (math.cos(a) * (R_SH + .14), math.sin(a) * (R_SH + .14), (Z_DOOR1 + .6) / 2), M_SHELL, rot=(0, 0, a))
ring('belt', R_SH - .05, R_SH + .26, Z_DOOR1, Z_DOOR1 + .16, 0, TAU, M_SHELL, seg=96, bevel=.01)
# water-cooled upper shell panels with horizontal pipe banks
Z_P0, Z_P1 = Z_DOOR1 + .16, 3.2
for i in range(12):
    a0 = i / 12 * TAU + .01; a1 = (i + 1) / 12 * TAU - .01
    ring('panel', R_SH - .02, R_SH + .1, Z_P0, Z_P1, a0, a1, M_PANEL, seg=8)
    for k in range(7):
        z = Z_P0 + .09 + k * (Z_P1 - Z_P0 - .18) / 6
        tube('pipe', arc_pts(R_SH + .15, z, a0 + .03, a1 - .03, 10), .055, M_PANEL)
    for a in (a0 + .03, a1 - .03):
        cyl('hdr', (math.cos(a) * (R_SH + .2), math.sin(a) * (R_SH + .2), Z_P0 - .05), (math.cos(a) * (R_SH + .2), math.sin(a) * (R_SH + .2), Z_P1 + .05), .07, M_PANEL, seg=12)
ring('top_flange', R_IN - .2, R_SH + .3, Z_P1, Z_P1 + .14, 0, TAU, M_SHELL, seg=96, bevel=.01)

# slag door: water-cooled frame, door plate half raised, glowing opening, slag running out
dc, ds = math.cos(DOOR_A), math.sin(DOOR_A)
door_rot = (0, 0, DOOR_A + math.pi / 2)
def at(r, t, z):     # point at radius r, tangential offset t, height z around the door axis
    return (dc * r - ds * t, ds * r + dc * t, z)
half = math.sin(DOOR_W / 2) * R_SH
for t in (-half - .22, half + .22):
    box('jamb', (.42, .5, 2.2), at(R_SH + .2, t, 1.2), M_PANEL, rot=door_rot, bevel=.02)
box('lintel', (2 * half + .9, .55, .55), at(R_SH + .22, 0, Z_DOOR1 + .32), M_PANEL, rot=door_rot, bevel=.02)
box('door', (2 * half + .3, .3, .7), at(R_SH + .42, 0, 1.75), M_SHELL, rot=door_rot, bevel=.02)
for z in (1.52, 1.75, 1.98):
    tube('door_pipe', [at(R_SH + .6, -half, z), at(R_SH + .6, half, z)], .045, M_PANEL, smooth=False)
for t in (-half + .2, half - .2):
    box('door_rail', (.14, .2, 2.6), at(R_SH + .62, t, 2.6), M_STRUCT, rot=door_rot)
box('door_sill', (2 * half + .3, .9, .2), at(R_SH + .3, 0, .9), M_CRUST, rot=door_rot)
# slag: lip, falling ribbon, pool spreading on the floor
lip = [at(R_SH + .1, 0, 1.0), at(R_SH + .7, .1, .98), at(R_SH + 1.05, .2, .78), at(R_SH + 1.25, .25, .4), at(R_SH + 1.4, .3, .08)]
s = tube('slag_fall', lip, .085, M_SLAG)
pool = lathe('slag_pool', [(0, .03), (1.1, .03), (1.2, .0)], M_SLAG, seg=40)
pool.location = at(R_SH + 1.55, .35, 0); pool.scale = (.55, .38, 1); pool.rotation_euler = (0, 0, DOOR_A)
crust = lathe('slag_crust', [(0, .02), (2.2, .02), (2.35, .0)], M_CRUST, seg=40)
crust.location = at(R_SH + 1.75, .45, 0); crust.scale = (.85, .55, 1); crust.rotation_euler = (0, 0, DOOR_A)

# roof, lifted ~0.35 m so the bath glows through the gap
RZ = Z_P1 + .14 + .38
roof = lathe('roof', [(R_SH + .3, RZ), (R_SH + .3, RZ + .22), (2.35, RZ + .52), (1.55, RZ + .78), (1.35, RZ + .82), (1.35, RZ + .95), (0.0, RZ + 1.12)], M_ROOFREF, seg=96)
lathe('roof_under', [(R_SH + .3, RZ), (0.0, RZ + .05)], M_SHELL)
for k, r in enumerate((2.95, 2.72, 2.48, 2.22, 1.96, 1.72)):
    z = RZ + .22 + (R_SH + .3 - r) / (R_SH + .3 - 1.55) * .56 + .07
    tube('roof_pipe', arc_pts(r, z, 0, TAU, 72), .06, M_PANEL)
ring('delta_ring', 1.3, 1.5, RZ + .78, RZ + .98, 0, TAU, M_PANEL, seg=64, bevel=.01)
for a in (math.radians(20), math.radians(110), math.radians(200), math.radians(290)):   # lifting lugs
    box('lug', (.25, .5, .5), (math.cos(a) * 2.7, math.sin(a) * 2.7, RZ + .5), M_STRUCT, rot=(0, 0, a))

# electrodes (600 mm graphite, nipple joints), clamps, arms, busbars, cables
EL_R, PITCH = .3, .78
el_pos = []
for k, ang in enumerate((90, 210, 330)):
    a = math.radians(ang); p = (math.cos(a) * PITCH, math.sin(a) * PITCH - .05)
    el_pos.append(p)
    top = 9.2 - k * .35
    cyl('electrode', (p[0], p[1], 1.6), (p[0], p[1], top), EL_R, M_GRAPH, seg=40)
    for zj in (3.0, 5.4, 7.8):
        if zj < top - .2: ring('joint', EL_R - .002, EL_R + .006, zj, zj + .03, 0, TAU, M_GRAPH, seg=40)
    ring('port_seal', EL_R + .02, EL_R + .2, RZ + 1.05, RZ + 1.25, 0, TAU, M_PANEL, seg=40)

# masts behind-right, arms reaching to the electrodes
MAST = [(4.6, 1.4), (5.0, .1), (4.6, -1.2)]
ARM_Z = [7.35, 7.05, 6.75]
for k in range(3):
    ex, ey = el_pos[[0, 2, 1][k]]
    mx, my = MAST[k]; az = ARM_Z[k]
    box('mast', (.7, .7, az + 1.2), (mx + .6, my, (az + 1.2) / 2), M_STRUCT, bevel=.02)
    box('mast_guide', (1.1, 1.1, 1.4), (mx + .6, my, az - .2), M_STRUCT, bevel=.03)
    L = math.hypot(mx - ex, my - ey); ang = math.atan2(my - ey, mx - ex)
    box('arm', (L + .6, .55, .75), ((mx + ex) / 2, (my + ey) / 2, az), M_STRUCT, rot=(0, 0, ang), bevel=.03)
    ring('clamp', EL_R + .01, EL_R + .28, az - .55, az + .45, 0, TAU, M_COPPER, seg=40, bevel=.01)
    for j, off in enumerate((-.18, 0, .18)):
        ox, oy = -math.sin(ang) * off, math.cos(ang) * off
        tube('busbar', [(ex + math.cos(ang) * .35 + ox, ey + math.sin(ang) * .35 + oy, az + .47), (mx + ox, my + oy, az + .47)], .07, M_COPPER, smooth=False)
        # water-cooled cables: loop from the mast end down and away to the transformer wall
        tube('cable', [(mx + ox, my + oy, az + .47), (mx + 1.2 + ox, my + oy, az + .2), (mx + 2.0, my + oy * 2.5, az - 1.7 + j * .15),
                       (mx + 3.0, my + oy * 2, az - 1.1), (mx + 4.4, my + oy, az + .3)], .085, M_HOSE)
# transformer house wall the cables run into
box('trafo_house', (3.5, 9, 8), (10.6, 0, 4), M_WALL, bevel=.0)

# roof-lift gantry: the heavy box girder in front of the electrodes
GZ = RZ + 1.75; GY = -1.55
box('gantry', (9.2, .95, 1.05), (0, GY, GZ), M_STRUCT, bevel=.03)
for x in (-4.3, -2.2, 0, 2.2, 4.3):
    box('stiff', (.04, 1.0, 1.1), (x, GY, GZ), M_STRUCT, bevel=.0)
for x in (-3.6, -1.1, 1.1, 3.6):
    for z in (GZ - .3, GZ + .3):
        cyl('bolt', (x, GY - .5, z), (x, GY - .56, z), .05, M_STRUCT, seg=6)
for x in (-1.9, 1.9):
    cyl('hanger', (x, GY + .2, GZ - .5), (x * 1.1, -1.4, RZ + .55), .06, M_STRUCT, seg=12)
box('gantry_top', (9.2, 1.6, .18), (0, GY + .3, GZ + .62), M_STRUCT)
for x in range(-4, 5):
    cyl('rail_post', (x, GY - .4, GZ + .7), (x, GY - .4, GZ + 1.75), .03, M_RAIL, seg=8)
for z in (GZ + 1.25, GZ + 1.72):
    cyl('rail', (-4.4, GY - .4, z), (4.4, GY - .4, z), .03, M_RAIL, seg=8)
box('column_r', (.8, .8, GZ + 2.2), (4.9, GY, (GZ + 2.2) / 2), M_STRUCT, bevel=.02)

# 4th-hole fume elbow and duct running away to the right
h4 = (1.15, 1.05)
cyl('elbow_up', (h4[0], h4[1], RZ + 1.0), (h4[0], h4[1], RZ + 2.6), .55, M_PANEL, seg=40)
tube('elbow', [(h4[0], h4[1], RZ + 2.5), (h4[0], h4[1], RZ + 3.2), (h4[0] + .6, h4[1] + .3, RZ + 3.55), (h4[0] + 1.6, h4[1] + .6, RZ + 3.6)], .55, M_PANEL)
cyl('duct', (h4[0] + 1.5, h4[1] + .6, RZ + 3.6), (13, h4[1] + 2.5, RZ + 3.6), .75, M_PANEL, seg=48)
for x in (3.2, 5.2, 7.2):
    t = (x - h4[0] - 1.5) / (13 - h4[0] - 1.5); y = h4[1] + .6 + t * 1.9
    ring('duct_flange', .74, .86, -.08, .08, 0, TAU, M_STRUCT, seg=48).matrix_world = Matrix.Translation((x, y, RZ + 3.6)) @ Matrix.Rotation(math.pi / 2, 4, 'Y') @ Matrix.Rotation(0, 4, 'Z')

# lattice tower at the left (operator / electrode-addition tower)
TX, TY = -5.6, -1.9
legs = [(TX - .9, TY - .9), (TX + .9, TY - .9), (TX + .9, TY + .9), (TX - .9, TY + .9)]
for x, y in legs: box('leg', (.18, .18, 10.5), (x, y, 5.25), M_TOWER)
for z in (1.2, 3.2, 5.2, 7.2, 9.2):
    for i in range(4):
        (x0, y0), (x1, y1) = legs[i], legs[(i + 1) % 4]
        cyl('brace_h', (x0, y0, z), (x1, y1, z), .07, M_TOWER, seg=6)
for z0, z1 in ((1.2, 3.2), (3.2, 5.2), (5.2, 7.2), (7.2, 9.2)):
    for i in range(4):
        (x0, y0), (x1, y1) = legs[i], legs[(i + 1) % 4]
        cyl('brace_d', (x0, y0, z0), (x1, y1, z1), .055, M_TOWER, seg=6)
box('tower_deck', (2.4, 2.4, .12), (TX, TY, 5.2), M_TOWER)

# rear charging platform with railings
box('platform', (10, 3.2, .25), (0, 4.6, 5.0), M_STRUCT)
for x in range(-5, 6):
    cyl('p_post', (x, 3.1, 5.1), (x, 3.1, 6.2), .035, M_RAIL, seg=8)
for z in (5.65, 6.15): cyl('p_rail', (-5, 3.1, z), (5, 3.1, z), .035, M_RAIL, seg=8)
for x in (-4.6, 0, 4.6): box('p_col', (.35, .35, 5.0), (x, 5.9, 2.5), M_STRUCT)

# ------------------------------------------------------------------ hall
fl = bpy.data.meshes.new('floor'); bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=40); bm.to_mesh(fl); bm.free()
link(bpy.data.objects.new('floor', fl)).data.materials.append(M_FLOOR)
for x in (-14, 14):
    for y in (-8, 4, 16):
        box('hall_col', (.9, .9, 22), (x, y, 11), M_STRUCT, bevel=.0)
box('backwall', (40, .4, 24), (0, 20, 12), M_WALL, bevel=0)
for x in range(-16, 17, 4):
    box('window', (3.2, .1, 9), (x, 19.75, 14), M_GLASS, bevel=0)
for y in (-8, 4, 16):
    box('truss', (28, .5, 1.6), (0, y, 21.5), M_STRUCT, bevel=0)
box('crane_girder', (28, 1.2, 1.6), (0, 9, 16), M_STRUCT, bevel=0)
# scrap / debris and tools lying on the floor
for i in range(40):
    x, y = random.uniform(-9, 9), random.uniform(-9, -3)
    if math.hypot(x - 1.5, y + 3.5) < 2.5: continue
    box('debris', (random.uniform(.05, .4), random.uniform(.03, .2), random.uniform(.02, .08)), (x, y, .03), M_SHELL, rot=(0, 0, random.uniform(0, 3)), bevel=0)
cyl('bar', (-2.5, -6.0, .04), (1.2, -5.6, .04), .03, M_RAIL, seg=8)
box('skip', (2.6, 1.8, 1.4), (-6.3, -6.8, .7), M_SHELL, bevel=.04)

# ------------------------------------------------------------------ light
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.045, 0.06, 0.075, 1); bg.inputs['Strength'].default_value = .6

def light(name, typ, loc, energy, col=(1, 1, 1), size=1.0, rot=(0, 0, 0)):
    ld = bpy.data.lights.new(name, typ); ld.energy = energy; ld.color = col
    if typ == 'AREA': ld.size = size
    if typ in ('POINT', 'SPOT'): ld.shadow_soft_size = size
    ob = link(bpy.data.objects.new(name, ld)); ob.location = loc; ob.rotation_euler = rot; return ob

light('bath', 'POINT', (0, 0, 2.2), 26000, (1.0, .4, .1), size=1.4)      # fire inside the vessel
light('slag', 'POINT', at(R_SH + 1.7, .4, .5), 3500, (1.0, .38, .1), size=.6)
light('sky', 'AREA', (0, 14, 21), 16000, (.72, .84, 1.0), size=20, rot=(math.radians(-35), 0, 0))  # skylight behind
light('windows', 'AREA', (0, 18, 13), 9000, (.7, .82, 1.0), size=24, rot=(math.radians(-80), 0, 0))
light('fill', 'AREA', (-6, -12, 9), 900, (.85, .9, 1.0), size=8, rot=(math.radians(55), 0, math.radians(-25)))

# haze: low-density volume through the hall
vol = box('haze', (40, 40, 23), (0, 0, 11.5), None, bevel=0)
vm = bpy.data.materials.new('haze'); vm.use_nodes = True; N = vm.node_tree.nodes; N.remove(N['Principled BSDF'])
pv = N.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = .0045; pv.inputs['Anisotropy'].default_value = .45
vm.node_tree.links.new(pv.outputs[0], N['Material Output'].inputs['Volume']); vol.data.materials.append(vm)

# ------------------------------------------------------------------ camera
cd = bpy.data.cameras.new('cam'); cd.lens = 28; cd.sensor_width = 36
cam = link(bpy.data.objects.new('cam', cd)); S.camera = cam
cam.location = (2.2, -17.5, 3.1)
tgt = Vector((0.4, 0, 4.1)); cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()

# ------------------------------------------------------------------ render
S.render.engine = 'CYCLES'
cy = S.cycles; cy.device = 'CPU'; cy.samples = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 64
cy.use_denoising = True; cy.max_bounces = 6; cy.volume_bounces = 0; cy.volume_step_rate = 4
S.render.resolution_x, S.render.resolution_y = 1280, 720
S.render.film_transparent = False
try:
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Punchy'
except Exception:
    pass
S.view_settings.exposure = 0.0
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/eaf/eaf.blend')
print('built', len(bpy.data.objects))
