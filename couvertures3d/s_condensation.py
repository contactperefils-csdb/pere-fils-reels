import sys, math, random; sys.path.insert(0, '/home/claude/c3d')
from base import *
reset(); studio(side=False)
random.seed(3)
# fenêtre de cuisine : cadre blanc, vitre embuée couverte de gouttes, appui en bois, pot d'herbes
W=1.1; H=1.0; z0=0.95
for (x,z,w,h) in [(0,z0,W+0.12,0.06),(0,z0+H,W+0.12,0.06),(-W/2,z0+H/2,0.06,H),(W/2,z0+H/2,0.06,H),(0,z0+H/2,0.05,H)]:
    box('cadre', (x,1.08-(0.004 if h<0.1 else 0),z), (w,0.08,h), mat('pvc', BLANC, 0.35), bevel=0.006)
box('vitre', (0,1.08,z0+H/2), (W,0.01,H), mat('buee', (0.88,0.90,0.92,1), 0.35, trans=0.9))
gm = mat('goutte', (1,1,1,1), 0.0, trans=1.0, ior=1.33)
for i in range(260):
    x = random.uniform(-W/2+0.04, W/2-0.04); z = random.uniform(z0+0.05, z0+H-0.05)
    if abs(x) < 0.04: continue
    r = random.choice([0.006,0.008,0.01,0.013,0.018]) * (1.4 if z < z0+0.35 else 1)
    s = sphere('g', (x, 1.072, z), r, gm, seg=12); s.scale = (1, 0.45, 1.25)
box('appui', (0,0.95,z0-0.04), (1.5,0.32,0.04), wood(), bevel=0.006)
box('mur_bas', (0,0.95,0.45), (1.5,0.3,0.9), mat('m', (0.78,0.72,0.64,1), 0.8))
cyl('pot', (0.42,0.88,z0+0.06), 0.07, 0.13, mat('terre', (0.62,0.42,0.30,1), 0.7))
for k in range(14):
    a=random.uniform(0,6.28); h=random.uniform(0.08,0.16)
    sphere('feuille', (0.42+0.05*math.cos(a), 0.88+0.05*math.sin(a), z0+0.13+h), 0.03, mat('herbe', (0.30,0.42,0.25,1), 0.6), seg=12)
# lumière froide extérieure derrière la vitre
bpy.ops.object.light_add(type='AREA', location=(0,1.6,z0+H/2)); l=bpy.context.object; l.data.energy=260; l.data.size=1.2; l.data.color=(0.78,0.86,1.0); l.rotation_euler=(math.radians(90),0,0)
lights(key=180, fill=50)
camera((0.25,-0.55,1.35), (0.0,1.07,1.38), lens=40, dof=3.5)
render(sys.argv[-1], samples=int(sys.argv[-2]))
