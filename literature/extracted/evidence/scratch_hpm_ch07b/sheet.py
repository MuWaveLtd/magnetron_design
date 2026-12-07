import sys, pymupdf
# usage: sheet.py out.png in1.png in2.png ...
out, ins = sys.argv[1], sys.argv[2:]
pix = [pymupdf.Pixmap(f) for f in ins]
w = max(p.width for p in pix); h = sum(p.height for p in pix) + 6*len(pix)
import numpy as np
from PIL import Image
canvas = Image.new("RGB", (w, h), "white"); y = 0
for f in ins:
    im = Image.open(f).convert("RGB"); canvas.paste(im, (0, y)); y += im.height + 6
canvas.save(out)
