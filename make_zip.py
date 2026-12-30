"""Export each piece to PDF at final size (with bleed) and build the ZIP."""
import os
import glob
import zipfile
import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(HERE, "svg")
PDF = os.path.join(HERE, "pdf")
os.makedirs(PDF, exist_ok=True)

for f in sorted(glob.glob(os.path.join(SVG, "*.svg"))):
    name = os.path.splitext(os.path.basename(f))[0] + ".pdf"
    out = os.path.join(PDF, name)
    cairosvg.svg2pdf(url=f, write_to=out)
    print("pdf", name, os.path.getsize(out))

# plain-text copies required by the task
import json
notes = json.load(open(os.path.join(HERE, "notes.json")))
import re
import html as H


def plain(s):
    s = re.sub(r"</p>", "\n\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return H.unescape(s).strip() + "\n"


with open(os.path.join(HERE, "design_statement.txt"), "w") as f:
    f.write(plain(notes["statement"]))
with open(os.path.join(HERE, "notes.txt"), "w") as f:
    f.write(plain(notes["notes"]))

zpath = os.path.join(HERE, "SEQUEMO_art_K8MHRNFT.zip")
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(glob.glob(os.path.join(SVG, "*.svg"))):
        z.write(f, "svg/" + os.path.basename(f))
    for f in sorted(glob.glob(os.path.join(PDF, "*.pdf"))):
        z.write(f, "pdf/" + os.path.basename(f))
    for f in sorted(glob.glob(os.path.join(HERE, "png", "*.png"))):
        z.write(f, "png/" + os.path.basename(f))
    for f in ("design_statement.txt", "notes.txt"):
        z.write(os.path.join(HERE, f), f)
print("zip", zpath, os.path.getsize(zpath))
