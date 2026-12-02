import sys, math; sys.path.insert(0, '/home/claude/c3d')
from base import *
reset(); studio(wall=(0.50,0.44,0.40,1), side=True)
# carrelage mural froid + thermomètre rond doré au mur, tabouret bois, serviette pliée, sol carrelé
for i in range(5):
    for j in range(4):
        box(f'c{i}{j}', (-1.0+i*0.5, 1.13, 0.25+j*0.5), (0.49, 0.02, 0.49), mat(f'ca{i}{j}', (0.80,0.80,0.80,1), 0.25), bevel=0.004)
cyl('thermo', (0.25, 1.1, 1.45), 0.2, 0.04, mat('cadran', CREME, 0.4), rot=(math.radians(90),0,0))
torus('lunette', (0.25, 1.075, 1.45), 0.2, 0.018, mat('or', OR, 0.25, 1.0), rot=(math.radians(90),0,0))
for k in range(9):
    a = math.radians(-120 + k*30)
    box(f'g{k}', (0.25+0.15*math.sin(a), 1.075, 1.45+0.15*math.cos(a)), (0.008, 0.004, 0.035), mat(f'gr{k}', CHARBON, 0.5))
nd = box('aiguille', (0.25, 1.07, 1.45), (0.012, 0.004, 0.24), mat('aig', (0.55,0.65,0.75,1), 0.4)); nd.rotation_euler = (0, math.radians(-55), 0)
sphere('axe', (0.25, 1.068, 1.45), 0.018, mat('or2', OR, 0.25, 1.0))
# tabouret
box('assise', (-0.35, 0.65, 0.45), (0.45, 0.32, 0.04), wood(), bevel=0.01)
for x in (-0.53, -0.17):
    for y in (0.53, 0.77):
        box('pied', (x, y, 0.215), (0.035, 0.035, 0.43), wood('w2'))
box('serviette', (-0.35, 0.65, 0.51), (0.34, 0.26, 0.08), mat('ser', (0.93,0.91,0.87,1), 0.95), bevel=0.03)
box('serviette2', (-0.35, 0.65, 0.585), (0.30, 0.23, 0.07), mat('ser2', (0.72,0.60,0.48,1), 0.95), bevel=0.03)
# lumière froide de fenêtre à gauche
bpy.ops.object.light_add(type='AREA', location=(-2.4, 0.2, 1.6)); l = bpy.context.object; l.data.energy = 120; l.data.size = 1.2; l.data.color = (0.75, 0.85, 1.0); l.rotation_euler = (0, math.radians(-90), 0)
lights(key=260, fill=50)
camera((0.05, -1.25, 1.15), (-0.05, 1.0, 1.0), lens=38, dof=4)
render(sys.argv[-1], samples=int(sys.argv[-2]))
