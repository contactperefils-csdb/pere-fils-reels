import sys, math; sys.path.insert(0, '/home/claude/c3d')
from base import *
reset(); studio(side=False)
# meubles bas + plan de travail
box('caisson', (0, 0.9, 0.43), (2.4, 0.58, 0.86), mat('facade', CREME, 0.5), bevel=0.01)
for x in (-0.6, 0.6):
    box('joint', (x, 0.605, 0.43), (0.006, 0.01, 0.84), mat('j', (0.5, 0.45, 0.4, 1), 0.6))
for x in (-0.95, 0.25):
    box('poignee', (x, 0.595, 0.78), (0.3, 0.02, 0.018), mat('or', OR, 0.25, 1.0))
box('plan', (0, 0.88, 0.885), (2.5, 0.64, 0.04), wood(), bevel=0.004)
# crédence verre trempé : verre teinté posé sur un fond crème laqué
box('fond', (0, 1.188, 1.22), (2.5, 0.012, 0.62), mat('laque', (0.80, 0.70, 0.58, 1), 0.15, coat=1.0))
box('verre', (0, 1.17, 1.22), (2.5, 0.012, 0.62), mat('verre', (0.85, 0.95, 0.92, 1), 0.02, trans=1.0, ior=1.52), bevel=0.002)
for x in (-1.249, 1.249):
    box('chant', (x, 1.17, 1.22), (0.004, 0.014, 0.62), mat('chantv', (0.55, 0.75, 0.68, 1), 0.05, trans=0.6))
# plaque induction + cocotte
box('plaque', (0.35, 0.86, 0.908), (0.58, 0.5, 0.008), mat('vitro', CHARBON, 0.08, coat=1.0))
cyl('cocotte', (0.35, 0.86, 0.99), 0.15, 0.16, mat('fonte', (0.10, 0.09, 0.085, 1), 0.35))
torus('anse_g', (0.18, 0.86, 1.05), 0.035, 0.01, mat('or2', OR, 0.25, 1.0), rot=(math.radians(90), 0, math.radians(90)))
torus('anse_d', (0.52, 0.86, 1.05), 0.035, 0.01, mat('or3', OR, 0.25, 1.0), rot=(math.radians(90), 0, math.radians(90)))
cyl('couvercle', (0.35, 0.86, 1.075), 0.152, 0.015, mat('fonte2', (0.10, 0.09, 0.085, 1), 0.35))
sphere('bouton', (0.35, 0.86, 1.095), 0.02, mat('or4', OR, 0.25, 1.0))
# planche + bocal
box('planche', (-0.55, 1.08, 1.06), (0.32, 0.025, 0.42), wood('b2', (0.70, 0.52, 0.34, 1)), bevel=0.01)
cyl('bocal', (-0.25, 0.95, 0.98), 0.06, 0.15, mat('verre2', (0.95, 0.95, 0.95, 1), 0.03, trans=1.0))
lights(key=300, fill=70)
camera((0.3, -0.6, 1.38), (0.1, 1.0, 1.15), lens=38, dof=4)
render(sys.argv[-1], samples=int(sys.argv[-2]) if len(sys.argv)>3 else None)
