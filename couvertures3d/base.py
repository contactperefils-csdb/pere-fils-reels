"""Socle commun des couvertures 3D Père & Fils : studio taupe/crème, lumière douce chaude, rendu Cycles."""
import bpy, math, sys
from mathutils import Vector

TAUPE = (0.42, 0.34, 0.27, 1)
CREME = (0.86, 0.81, 0.73, 1)
BOIS = (0.62, 0.44, 0.28, 1)
OR = (0.83, 0.62, 0.30, 1)
INOX = (0.75, 0.75, 0.76, 1)
BLANC = (0.92, 0.91, 0.88, 1)
CHARBON = (0.08, 0.075, 0.07, 1)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 64
    sc.cycles.use_denoising = True
    sc.render.resolution_x = 840
    sc.render.resolution_y = 900
    sc.render.film_transparent = False
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Base Contrast'
    w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.55, 0.47, 0.40, 1); bg.inputs[1].default_value = 0.12
    return sc


def mat(name, color, rough=0.5, metal=0.0, trans=0.0, ior=1.45, coat=0.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = color
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    p.inputs['Transmission Weight'].default_value = trans
    p.inputs['IOR'].default_value = ior
    p.inputs['Coat Weight'].default_value = coat
    p.inputs['Alpha'].default_value = alpha
    return m


def wood(name='bois', color=BOIS, scale=(0.5, 25, 0.5)):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale
    wv = nt.nodes.new('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value = 3; wv.inputs['Detail'].default_value = 6; wv.inputs['Roughness'].default_value = 0.55
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = tuple(c * 0.68 for c in color[:3]) + (1,)
    ramp.color_ramp.elements[1].color = color
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], wv.inputs['Vector'])
    nt.links.new(wv.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.45
    return m


def box(name, loc, size, m, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.name = name; o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3
    o.data.materials.append(m)
    if bevel: smooth(o)
    return o


def cyl(name, loc, r, depth, m, rot=(0, 0, 0), verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); smooth(o)
    return o


def sphere(name, loc, r, m, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); smooth(o)
    return o


def torus(name, loc, R, r, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=64, minor_segments=16)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); smooth(o)
    return o


def smooth(o):
    for p in o.data.polygons:
        p.use_smooth = True


def tube(name, pts, r, m):
    """Tube le long d'une polyligne (coudes arrondis)."""
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (p[0], p[1], p[2], 1)
    o = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(o); o.data.materials.append(m)
    return o


def studio(wall=TAUPE, floor=CREME, wall_y=1.2, floor_z=0.0, side=True):
    """Coin de pièce : mur du fond, sol, mur latéral gauche."""
    box('mur', (0, wall_y + 0.05, 1.5), (8, 0.1, 6), mat('mur', wall, 0.85))
    box('sol', (0, -1, floor_z - 0.05), (8, 6, 0.1), mat('sol', floor, 0.6))
    if side:
        box('mur_g', (-2.6, -0.5, 1.5), (0.1, 4, 6), mat('murg', tuple(c * 1.05 for c in wall[:3]) + (1,), 0.85))


def lights(key=900, fill=250, warm=(1.0, 0.86, 0.72)):
    bpy.ops.object.light_add(type='AREA', location=(0.8, -3.2, 3.2))
    k = bpy.context.object; k.data.energy = key; k.data.size = 3; k.data.color = warm
    k.rotation_euler = (math.radians(55), 0, math.radians(12))
    bpy.ops.object.light_add(type='AREA', location=(-2.2, -1.8, 1.6))
    f = bpy.context.object; f.data.energy = fill; f.data.size = 2; f.data.color = (1, 0.93, 0.85)
    f.rotation_euler = (math.radians(70), 0, math.radians(-50))


def camera(loc, target, lens=50, dof=None):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object; c.data.lens = lens
    d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if dof:
        c.data.dof.use_dof = True; c.data.dof.focus_distance = d.length; c.data.dof.aperture_fstop = dof
    bpy.context.scene.camera = c
    return c


def render(path, samples=None):
    if samples:
        bpy.context.scene.cycles.samples = samples
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
