#!/usr/bin/env python3
"""Crop a region of a 288-dpi page render (coords in 288-dpi pixels).
Usage: python3 tools/cropB.py PAGE X0 Y0 X1 Y1 OUTNAME
Reads passB/pages/hi/p-PAGE.png, writes passB/crops/OUTNAME.png. Relative paths only."""
import sys
from PIL import Image
p, x0, y0, x1, y1, name = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
im = Image.open(f"passB/pages/hi/p-{p}.png")
im.crop((x0, y0, x1, y1)).save(f"passB/crops/{name}.png", optimize=True)
