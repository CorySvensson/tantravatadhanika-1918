#!/usr/bin/env python3
"""Print a thresholded ASCII map of a crop region (used to see whether a letter counter is split by the inner diagonal of ba).
Usage: python3 compare/tools/counter_ascii.py CROPNAME X0 X1 Y0 Y1 THRESHOLD. Reads compare/crops/CROPNAME.png. Relative paths only."""
import sys
from PIL import Image
import numpy as np
n,a,b,y0,y1,thr=sys.argv[1:7]
im=np.array(Image.open(f'compare/crops/{n}.png').convert('L').crop((int(a),int(y0),int(b),int(y1))))
for r in im[::1]:
    print(''.join('#' if v<int(thr) else ('+' if v<220 else '.') for v in r[::1]))
