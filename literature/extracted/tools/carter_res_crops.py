"""Equation crops for unit carter_res (Carter Ch. 3). Finds every right-margin equation label '(3.nn)' on the given PDF
pages and crops the band between the neighbouring text paragraphs (or the neighbouring equation label midpoint).

  python carter_res_crops.py <first_pdf_page> <last_pdf_page> [--only 3.5,3.6]

Writes evidence/crops/eq-carter-<n>.png at 220 dpi. Always open the PNG and check it is complete.
"""
import re, sys, pymupdf
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import pdfcrop as pc

first, last = int(sys.argv[1]), int(sys.argv[2])
only = set(sys.argv[4].split(",")) if len(sys.argv) > 4 and sys.argv[3] == "--only" else None
for pg in range(first, last + 1):
    page = pc.load("carter", pg)
    labels = []
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            t = "".join(sp["text"] for sp in ln["spans"]).strip()
            m = re.fullmatch(r"\((3\.\d+)\)", t)
            if m and ln["bbox"][0] > 380:
                labels.append((ln["bbox"][1], ln["bbox"][3], m.group(1), ln["bbox"][0]))
    labels.sort()
    paras = [pymupdf.Rect(b[:4]) for b in page.get_text("blocks")
             if len(b[4].strip()) >= 12 and (b[2] - b[0]) > 90 and b[1] > 45]
    x0, x1 = pc.text_width_bounds(page)
    for i, (y0, y1, lab, lx) in enumerate(labels):
        if only and lab not in only:
            continue
        up = [p.y1 for p in paras if p.y1 <= y1 - 4 and p.y1 < y0 + 8]
        dn = [p.y0 for p in paras if p.y0 >= y0 + 4 and p.y0 > y1 - 8]
        top = max(up) if up else 50
        bot = min(dn) if dn else page.rect.height - 40
        if i > 0:
            top = max(top, (labels[i - 1][1] + y0) / 2)
        if i + 1 < len(labels):
            bot = min(bot, (y1 + labels[i + 1][0]) / 2)
        clip = pymupdf.Rect(x0, max(0, top - 2), x1, min(page.rect.height, bot + 2))
        pc.save(page, clip, pc.EV / "crops" / f"eq-carter-{lab}.png", 220)
