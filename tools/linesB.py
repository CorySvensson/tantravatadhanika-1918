#!/usr/bin/env python3
"""List ink bands (text lines) on a 288-dpi page render; coords in 288-dpi pixels.
Usage: python3 tools/linesB.py PAGE"""
import sys
from PIL import Image
im = Image.open(f"passB/pages/hi/p-{sys.argv[1]}.png").convert("L")
w, h = im.size
px = im.load()
rows = []
for y in range(h):
    c = sum(1 for x in range(0, w, 3) if px[x, y] < 128)
    rows.append(c)
bands, inb = [], False
for y, c in enumerate(rows):
    if c > 2 and not inb: s = y; inb = True
    elif c <= 2 and inb:
        inb = False
        if y - s > 8: bands.append((s, y))
for i, (a, b) in enumerate(bands): print(i, a, b, b - a)
