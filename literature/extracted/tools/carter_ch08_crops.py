"""Regenerate all carter_ch08 equation crops (evidence/crops/eq-carter-8.N.png) from the PDF.
Label positions are found on the right margin (x0 in [418, 430)) of PDF pages 322-351.
OVERRIDES: per-equation (above, below) band in PDF points when the default band (26, 14) is not right.
Run with ~/microwave_env/bin/python from literature/extracted/.
"""
import pymupdf, re, pathlib, importlib.util

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pc", here / "pdfcrop.py")
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
doc = pymupdf.open(pc.BOOKS["carter"])

OVERRIDES = {"25": (46, 14), "62": (30, 22), "72": (34, 22), "39": (30, 20), "41": (30, 22)}

for p in range(322, 352):
    pg = doc[p - 1]
    x0b, x1b = pc.text_width_bounds(pg)
    for w in pg.get_text("words"):
        m = re.fullmatch(r"\(8\.(\d+)\)", w[4])
        if m and 418 <= w[0] < 430:
            n = m.group(1)
            above, below = OVERRIDES.get(n, (26, 14))
            clip = pymupdf.Rect(x0b, max(0, w[1] - above), x1b, min(pg.rect.height, w[3] + below))
            pc.save(pg, clip, pc.EV / "crops" / f"eq-carter-8.{n}.png", 220)
