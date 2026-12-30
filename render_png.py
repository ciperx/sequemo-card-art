"""Render the SVG pieces to 300 dpi PNG at final size (with bleed)."""
import os, glob
import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(HERE, "svg")
PNG = os.path.join(HERE, "png")
os.makedirs(PNG, exist_ok=True)

DPI = 300
for f in sorted(glob.glob(os.path.join(SVG, "*.svg"))):
    name = os.path.splitext(os.path.basename(f))[0] + ".png"
    out = os.path.join(PNG, name)
    cairosvg.svg2png(url=f, write_to=out, dpi=DPI)
    print("rendered", name, os.path.getsize(out))
