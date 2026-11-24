#!/usr/bin/env python3
"""List enclosed white holes (letter counters) in crop regions: area, width, height.
Usage: python3 compare/tools/counter_holes.py CROPNAME:X0:X1 ... Reads compare/crops/. Relative paths only."""
import sys
from PIL import Image
import numpy as np
from scipy import ndimage
def holes(path,a,b,y0=20,y1=170,thr=170):
    im=np.array(Image.open(path).convert('L').crop((a,y0,b,y1)))
    white=im>thr
    lab,n=ndimage.label(white)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))
    out=[]
    for i in range(1,n+1):
        if i in border: continue
        ys,xs=np.where(lab==i)
        if len(ys)<3: continue
        out.append((len(ys), xs.max()-xs.min()+1, ys.max()-ys.min()+1))
    return sorted(out,reverse=True)
for spec in sys.argv[1:]:
    n,a,b=spec.split(':'); print(n,a,b, holes(f'compare/crops/{n}.png',int(a),int(b)))
