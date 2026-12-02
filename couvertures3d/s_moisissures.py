import sys, math, random; sys.path.insert(0, '/home/claude/c3d')
from base import *
reset(); random.seed(7)
sc = bpy.context.scene
# vue en contre-plongée d'un angle de plafond de douche : plafond blanc cassé, deux murs carrelés, bouche de VMC dorée, points noirs dans l'angle
box('plafond', (0,0,2.5), (3,3,0.05), mat('pl', (0.86,0.84,0.80,1), 0.8))
box('murA', (0,1.0,1.5), (3,0.05,2.0), mat('ma', (0.74,0.68,0.60,1), 0.4))
box('murB', (1.0,0,1.5), (0.05,3,2.0), mat('mb', (0.70,0.64,0.56,1), 0.4))
for i in range(7):
    box('joint', (-0.5+i*0.25, 0.97, 1.5), (0.006, 0.01, 2.0), mat(f'j{i}', (0.6,0.56,0.5,1), 0.7))
    box('jointb', (0.97, -0.5+i*0.25, 1.5), (0.01, 0.006, 2.0), mat(f'k{i}', (0.6,0.56,0.5,1), 0.7))
cyl('vmc', (0.1,0.2,2.47), 0.11, 0.02, mat('vb', BLANC, 0.3))
torus('vmc_or', (0.1,0.2,2.465), 0.11, 0.008, mat('or', OR, 0.25, 1.0))
for k in range(4): torus('fente', (0.1,0.2,2.462), 0.03+k*0.02, 0.003, mat(f'f{k}', (0.6,0.58,0.55,1), 0.4))
blk = mat('moisi', (0.05,0.05,0.04,1), 0.9)
for i in range(650):
    d = abs(random.gauss(0, 0.18)); a = random.uniform(0, 1)
    if random.random() < 0.5: p = (0.97 - d*a*0.6, 0.97 - d, 2.474)
    else: p = (0.97 - d, 0.97 - d*a*0.6, 2.474)
    s = sphere('pt', p, random.uniform(0.005, 0.016), blk, seg=8); s.scale = (1,1,0.2)
bpy.ops.object.light_add(type='AREA', location=(-0.6,-0.8,1.2)); l=bpy.context.object; l.data.energy=700; l.data.size=2; l.data.color=(1,0.88,0.75)
l.rotation_euler = (math.radians(-40), math.radians(-25), 0)
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0.6
camera((-0.2,-0.25,1.6), (0.65,0.65,2.42), lens=30, dof=6)
render(sys.argv[-1], samples=int(sys.argv[-2]))
