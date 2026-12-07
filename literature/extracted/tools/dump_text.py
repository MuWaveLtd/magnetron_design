"""Dump raw PDF text layer, one file per PDF page, into evidence/raw_text/<book>/.
Usage: python dump_text.py <book_key> <first_pdf_page> <last_pdf_page>   (1-based, inclusive)
"""
import sys, pathlib, pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[2]
BOOKS = {
    "carter": next((ROOT / "pdfs").glob("Microwave and RF Vacuum*.pdf")),
    "hpm": next((ROOT / "pdfs").glob("High Power Microwaves*.pdf")),
}

book, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
doc = pymupdf.open(BOOKS[book])
out = ROOT / "extracted" / "evidence" / "raw_text" / book
out.mkdir(parents=True, exist_ok=True)
for p in range(first, last + 1):
    (out / f"p{p:04d}.txt").write_text(doc[p - 1].get_text())
print(f"wrote {last-first+1} pages to {out}")
