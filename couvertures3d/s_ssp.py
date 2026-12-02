import sys, math; sys.path.insert(0, '/home/claude/c3d')
from base import *
reset(); studio(side=True)
# sèche-serviettes électrique blanc (échelle), boîtier de commande doré, serviette pliée dessus
m = mat('laque', BLANC, 0.25, coat=0.8)
for x in (-0.25, 0.25): cyl('montant', (x,1.04,1.05), 0.025, 1.3, m)
for k in range(11):
    z = 0.48 + k*0.11 + (0.06 if k > 5 else 0)
    cyl('barre', (0,1.04,z), 0.012, 0.5, m, rot=(0, math.radians(90), 0))
box('boitier', (0.25,1.02,0.32), (0.11,0.06,0.16), mat('boit', BLANC, 0.3), bevel=0.01)
cyl('molette', (0.25,0.985,0.35), 0.03, 0.015, mat('or', OR, 0.25, 1.0), rot=(math.radians(90),0,0))
sphere('led', (0.25,0.99,0.29), 0.007, mat('led', (1,0.6,0.2,1), 0.2))
# serviette drapée : deux pans
box('ser1', (0,1.0,1.34), (0.42,0.04,0.32), mat('ser', (0.72,0.60,0.48,1), 0.95), bevel=0.015)
box('ser2', (0,1.07,1.36), (0.42,0.03,0.26), mat('ser2', (0.72,0.60,0.48,1), 0.95), bevel=0.012)
for z in (1.62, 1.66): pass
lights(key=300, fill=70)
camera((0.62,0.45,0.62), (0.22,1.0,0.36), lens=55, dof=1.8)
render(sys.argv[-1], samples=int(sys.argv[-2]))
