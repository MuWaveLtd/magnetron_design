import pymupdf,sys,re
doc=pymupdf.open(next(__import__('pathlib').Path('/home/gabrielblackett/magnetron_design/literature/pdfs').glob("Microwave and RF Vacuum*.pdf")))
for p in range(604,616):
    pg=doc[p-1]
    for n in range(1,50):
        for r in pg.search_for(f"(15.{n})"):
            print(p,n,round(r.x0),round(r.y0),round(r.x1),round(r.y1))
