"""Batch equation crops for unit carter_support. Finds each equation label at the right margin within a PDF page
range and writes evidence/crops/eq-carter-<label>.png (same crop geometry as pdfcrop.py eq).

  python carter_support_crops.py            # all labels
  python carter_support_crops.py 18.17 ...  # only these labels
"""
import sys, pymupdf
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import pdfcrop as pc

RANGES = [
    (44, 46, ["1.14", "1.15", "1.16", "1.17", "1.18", "1.19", "1.20", "1.21", "1.22"]),
    (68, 71, ["1.59", "1.60", "1.61", "1.62", "1.63", "1.64", "1.65", "1.66"]),
    (730, 735, ["18.1", "18.2", "18.3", "18.4", "18.5", "18.6", "18.7", "18.8", "18.9", "18.10",
                "18.11", "18.12", "18.13", "18.14", "18.15", "18.16"]),
    (738, 741, ["18.17", "18.18", "18.19", "18.20", "18.21", "18.22", "18.23", "18.24"]),
    (748, 750, ["18.29", "18.30", "18.31", "18.32"]),
    (771, 779, ["19.1", "19.6", "19.13", "19.16", "19.17", "19.18", "19.19", "19.20", "19.21", "19.22",
                "19.23", "19.24", "19.25", "19.26", "19.27"]),
    (789, 792, ["19.37", "19.38", "19.39", "19.40", "19.41", "19.42", "19.43", "19.44", "19.45"]),
    (801, 804, ["20.1", "20.2"]),
]
want = set(sys.argv[1:])
for p0, p1, labels in RANGES:
    for lab in labels:
        if want and lab not in want:
            continue
        done = False
        for pg in range(p0, p1 + 1):
            page = pc.load("carter", pg)
            hits = [r for r in page.search_for(f"({lab})") if r.x0 > 380]
            if not hits:
                continue
            r = hits[-1]
            x0, x1 = pc.text_width_bounds(page)
            clip = pymupdf.Rect(x0, max(0, r.y0 - 34), x1, min(page.rect.height, r.y1 + 20))
            pc.save(page, clip, pc.EV / "crops" / f"eq-carter-{lab}.png", 220)
            print(lab, "-> pdf page", pg)
            done = True
            break
        if not done:
            print(lab, "NOT FOUND")
