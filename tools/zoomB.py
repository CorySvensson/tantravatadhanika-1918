#!/usr/bin/env python3
"""Crop (288-dpi coords) and enlarge by factor Z with Lanczos for close comparison.
Usage: python3 tools/zoomB.py PAGE X0 Y0 X1 Y1 Z OUTNAME  -> passB/crops/OUTNAME.png"""
import sys
from PIL import Image
p, x0, y0, x1, y1, z, name = sys.argv[1], *map(int, sys.argv[2:7]), sys.argv[7]
im = Image.open(f"passB/pages/hi/p-{p}.png").crop((x0, y0, x1, y1))
im.resize((im.width*z, im.height*z), Image.LANCZOS).save(f"passB/crops/{name}.png", optimize=True)
