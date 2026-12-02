import sys, math; sys.path.insert(0, '/home/claude/c3d')
from base import *
reset(); studio(side=False)
# coupe de sol : dalle béton, isolant, chape ; carreaux empilés ; sablier doré posé sur la chape
box('isolant', (0, 0.5, 0.06), (1.4, 0.9, 0.12), mat('iso', (0.82,0.80,0.74,1), 0.9))
box('chape', (0, 0.5, 0.17), (1.4, 0.9, 0.1), mat('beton', (0.55,0.53,0.50,1), 0.95), bevel=0.003)
box('film', (0, 0.5, 0.121), (1.42, 0.92, 0.003), mat('film', (0.45,0.55,0.60,1), 0.3))
for k in range(4):
    box(f't{k}', (0.42, 0.45, 0.235+k*0.022), (0.42, 0.42, 0.018), mat(f'tile{k}', (0.83,0.76,0.66,1), 0.25, coat=0.5), bevel=0.002)
# sablier
cyl('base', (-0.25, 0.5, 0.235), 0.13, 0.03, wood())
cyl('haut', (-0.25, 0.5, 0.705), 0.13, 0.03, wood('w2'))
for a in (0, 120, 240):
    r = math.radians(a); cyl('montant', (-0.25+0.11*math.cos(r), 0.5+0.11*math.sin(r), 0.47), 0.009, 0.44, mat('or', OR, 0.25, 1.0))
bpy.ops.mesh.primitive_cone_add(radius1=0.09, radius2=0.012, depth=0.2, location=(-0.25,0.5,0.585)); c=bpy.context.object; c.data.materials.append(mat('v', (0.95,0.95,0.95,1), 0.02, trans=1.0)); smooth(c)
bpy.ops.mesh.primitive_cone_add(radius1=0.012, radius2=0.09, depth=0.2, location=(-0.25,0.5,0.355)); c=bpy.context.object; c.data.materials.append(mat('v2', (0.95,0.95,0.95,1), 0.02, trans=1.0)); smooth(c)
bpy.ops.mesh.primitive_cone_add(radius1=0.085, radius2=0.01, depth=0.08, location=(-0.25,0.5,0.29)); c=bpy.context.object; c.data.materials.append(mat('sable', (0.80,0.62,0.35,1), 0.9))
lights(key=300, fill=70)
camera((0.9, -1.1, 1.05), (0.05, 0.5, 0.33), lens=45, dof=4)
render(sys.argv[-1], samples=int(sys.argv[-2]))
