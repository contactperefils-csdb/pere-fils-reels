import sys, math; sys.path.insert(0, '/home/claude/c3d')
from base import *
reset(); studio(side=False)
# gros plan carrelage mural : joints gris ciment à gauche, joints époxy dorés à droite, taloche caoutchouc posée
tm = mat('carreau', (0.50,0.40,0.31,1), 0.35, coat=0.2)
for i in range(10):
    for j in range(8):
        box(f't{i}{j}', (-0.9+i*0.2, 1.1, 0.25+j*0.2), (0.178, 0.03, 0.178), tm, bevel=0.008)
box('fond_joint_g', (-0.3, 1.122, 0.95), (0.9, 0.01, 1.5), mat('ciment', (0.36,0.35,0.34,1), 0.95))
box('fond_joint_d', (0.6, 1.122, 0.95), (0.9, 0.01, 1.5), mat('epoxy', OR, 0.3, 0.6, coat=1.0))
lights(key=170, fill=40)
camera((-0.45,-0.05,1.1), (0.15,1.1,0.95), lens=42, dof=2.5)
render(sys.argv[-1], samples=int(sys.argv[-2]))
