"""Render / crop evidence from the source PDFs (PyMuPDF).

  python pdfcrop.py page   <book> <pdf_page> [--dpi 110] [--out PATH]
  python pdfcrop.py clip   <book> <pdf_page> x0 y0 x1 y1 --out PATH [--dpi 220]      (PDF points, origin top-left)
  python pdfcrop.py eq     <book> <pdf_page> "<label>" --id eq-carter-15.22 [--above 30] [--below 16] [--dpi 220]
  python pdfcrop.py fig    <book> <pdf_page> "<caption start>" --id fig-carter-15.8 [--dpi 220]
  python pdfcrop.py search <book> <pdf_page> "<text>"                                  (print bounding boxes)

Outputs default to evidence/pages (page), evidence/crops (clip/eq/fig). Crops are heuristic:
ALWAYS open the PNG and confirm it contains the whole equation / all panels, axes, legend and caption.
Equation crops are full text-width bands around the equation-number label; widen with --above/--below if needed.
Figure crops cover the union of vector drawings and images above the caption plus the caption itself.
"""
import argparse, pathlib, sys, pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[2]
EV = ROOT / "extracted" / "evidence"
BOOKS = {
    "carter": next((ROOT / "pdfs").glob("Microwave and RF Vacuum*.pdf")),
    "hpm": next((ROOT / "pdfs").glob("High Power Microwaves*.pdf")),
}


def load(book, pg):
    doc = pymupdf.open(BOOKS[book])
    return doc[pg - 1]


def save(page, clip, path, dpi):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    page.get_pixmap(dpi=dpi, clip=clip).save(path)
    print(path, f"clip=({clip.x0:.0f},{clip.y0:.0f},{clip.x1:.0f},{clip.y1:.0f})")


def text_width_bounds(page):
    xs0, xs1 = [], []
    for b in page.get_text("blocks"):
        if b[1] > 45 and b[3] < page.rect.height - 30:  # skip running heads/feet
            xs0.append(b[0]); xs1.append(b[2])
    return (min(xs0) - 4, max(xs1) + 4) if xs0 else (20, page.rect.width - 20)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["page", "clip", "eq", "fig", "search"])
    ap.add_argument("book", choices=list(BOOKS))
    ap.add_argument("pdf_page", type=int)
    ap.add_argument("args", nargs="*")
    ap.add_argument("--id"); ap.add_argument("--out")
    ap.add_argument("--dpi", type=int)
    ap.add_argument("--above", type=float, default=30)
    ap.add_argument("--below", type=float, default=16)
    a = ap.parse_args()
    page = load(a.book, a.pdf_page)

    if a.cmd == "page":
        out = a.out or EV / "pages" / a.book / f"p{a.pdf_page:04d}.png"
        save(page, page.rect, out, a.dpi or 110)
    elif a.cmd == "clip":
        x0, y0, x1, y1 = map(float, a.args)
        save(page, pymupdf.Rect(x0, y0, x1, y1), a.out, a.dpi or 220)
    elif a.cmd == "search":
        for r in page.search_for(a.args[0]):
            print(f"({r.x0:.0f},{r.y0:.0f},{r.x1:.0f},{r.y1:.0f})")
    elif a.cmd == "eq":
        hits = page.search_for(a.args[0])
        if not hits:
            sys.exit(f"label {a.args[0]!r} not found on page {a.pdf_page}")
        r = hits[-1]  # equation labels sit at the right margin; take the last hit
        x0, x1 = text_width_bounds(page)
        clip = pymupdf.Rect(x0, max(0, r.y0 - a.above), x1, min(page.rect.height, r.y1 + a.below))
        save(page, clip, a.out or EV / "crops" / f"{a.id}.png", a.dpi or 220)
    elif a.cmd == "fig":
        hits = page.search_for(a.args[0])
        if not hits:
            sys.exit(f"caption {a.args[0]!r} not found on page {a.pdf_page}")
        cap = hits[0]
        rects = [pymupdf.Rect(d["rect"]) for d in page.get_drawings()]
        for im in page.get_image_info():
            rects.append(pymupdf.Rect(im["bbox"]))
        rects = [r for r in rects if r.y1 <= cap.y0 + 4 and r.width > 2 and r.height > 2 or (r.y1 <= cap.y0 + 4 and (r.width > 2 or r.height > 2))]
        if not rects:
            sys.exit("no drawings/images above caption; use 'clip' manually")
        # grow a cluster upward from the caption so unrelated drawings (e.g. header rule) are excluded
        rects.sort(key=lambda r: -r.y1)
        box = rects[0]
        for r in rects[1:]:
            if r.y1 >= box.y0 - 25 and r.y0 > 50:
                box |= r
        box |= cap
        # include the full caption block
        for b in page.get_text("blocks"):
            br = pymupdf.Rect(b[:4])
            if br.y0 <= cap.y1 + 2 and br.y1 >= cap.y0 - 2 and abs(br.y0 - cap.y0) < 40:
                box |= br
        for b in page.get_text("blocks"):  # text labels inside the figure area
            br = pymupdf.Rect(b[:4])
            if box.contains(br) or (br.intersects(box) and br.y1 < cap.y0):
                box |= br
        clip = pymupdf.Rect(box.x0 - 6, box.y0 - 6, box.x1 + 6, box.y1 + 6) & page.rect
        save(page, clip, a.out or EV / "crops" / f"{a.id}.png", a.dpi or 220)


if __name__ == "__main__":
    main()
