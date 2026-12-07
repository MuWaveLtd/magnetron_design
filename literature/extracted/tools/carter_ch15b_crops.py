"""Equation crops for unit carter_ch15b: like `pdfcrop.py eq` but picks the label hit that sits at the right margin
(the equation number itself) instead of the last hit on the page (which may be an in-text reference).

  python carter_ch15b_crops.py <pdf_page> <label e.g. 15.53> [above] [below]
"""
import sys, pymupdf
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import pdfcrop as pc

pg, lab = int(sys.argv[1]), sys.argv[2]
above = float(sys.argv[3]) if len(sys.argv) > 3 else 40
below = float(sys.argv[4]) if len(sys.argv) > 4 else 22
page = pc.load("carter", pg)
hits = [r for r in page.search_for(f"({lab})") if r.x0 > 380]
if not hits:
    sys.exit(f"label ({lab}) not found at right margin of page {pg}")
r = hits[-1]
x0, x1 = pc.text_width_bounds(page)
clip = pymupdf.Rect(x0, max(0, r.y0 - above), x1, min(page.rect.height, r.y1 + below))
pc.save(page, clip, pc.EV / "crops" / f"eq-carter-{lab}.png", 220)
