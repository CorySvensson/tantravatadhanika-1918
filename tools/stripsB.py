#!/usr/bin/env python3
"""Cut a 288-dpi page render into overlapping horizontal strips (about 3 text lines each).
Usage: python3 tools/stripsB.py PAGE [Y0 Y1] -> passB/crops/pPAGE_sNN.png (y range in filename list)"""
import sys
from PIL import Image
p = sys.argv[1]
im = Image.open(f"passB/pages/hi/p-{p}.png").convert("L")
w, h = im.size
px = im.load()
ink = [y for y in range(0, h, 2) if sum(1 for x in range(100, w-100, 4) if px[x, y] < 110) > 3]
y0 = int(sys.argv[2]) if len(sys.argv) > 2 else max(0, ink[0]-20)
y1 = int(sys.argv[3]) if len(sys.argv) > 3 else min(h, ink[-1]+30)
xs = [x for x in range(0, w, 2) if any(px[x, y] < 110 for y in range(y0, y1, 3))]
x0, x1 = max(0, xs[0]-20), min(w, xs[-1]+20)
i, y = 0, y0
while y < y1:
    im.crop((x0, y, x1, min(h, y+470))).save(f"passB/crops/p{p}_s{i:02d}.png", optimize=True)
    print(f"p{p}_s{i:02d}", x0, y, x1, min(h, y+470))
    i += 1; y += 430
