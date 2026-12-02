import sys, cv2, numpy as np
from PIL import Image
r, tpl, out, stpl, sout = sys.argv[1:6]
old = cv2.imread(tpl)
t = Image.open(tpl).convert('RGB'); t.paste(Image.open(r).convert('RGB').resize((840, 900), Image.LANCZOS), (150, 360)); t.save(out, quality=93)
if stpl != '-':
    S = cv2.imread(stpl); T = old[360:1260, 150:990]; best = None
    for sc in np.arange(0.35, 0.85, 0.005):
        tt = cv2.resize(T, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
        res = cv2.matchTemplate(S, tt, cv2.TM_CCOEFF_NORMED); _, m, _, loc = cv2.minMaxLoc(res)
        if best is None or m > best[0]: best = (m, loc, tt.shape)
    m, (x, y), (h, w, _) = best
    print('story match', round(m, 3), x, y, w, h)
    if m < 0.85: sys.exit('match trop faible')
    C = cv2.imread(out); S[y:y+h, x:x+w] = cv2.resize(C[360:1260, 150:990], (w, h), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sout, S, [cv2.IMWRITE_JPEG_QUALITY, 93])
