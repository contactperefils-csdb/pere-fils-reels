import sys, cv2, numpy as np
from PIL import Image
# usage: pose.py render.png template_cover.jpg out_cover.jpg template_story.jpg out_story.jpg
r, tpl, out, stpl, sout = sys.argv[1:6]
t = Image.open(tpl).convert('RGB'); im = Image.open(r).convert('RGB').resize((840, 900), Image.LANCZOS)
t.paste(im, (150, 360)); t.save(out, quality=93)
if stpl != '-':
    S = cv2.imread(stpl); C = cv2.imread(out)
    S[465:920, 343:767] = cv2.resize(C[360:1260, 150:990], (424, 455), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sout, S, [cv2.IMWRITE_JPEG_QUALITY, 93])
