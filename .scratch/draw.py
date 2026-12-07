import pymupdf,pathlib,sys
doc=pymupdf.open(next(pathlib.Path('/home/gabrielblackett/magnetron_design/literature/pdfs').glob("Microwave and RF Vacuum*.pdf")))
p=int(sys.argv[1]); y0,y1=float(sys.argv[2]),float(sys.argv[3])
pg=doc[p-1]
ds=[d for d in pg.get_drawings() if d['rect'].y0>=y0-2 and d['rect'].y1<=y1+2]
print(len(ds))
for i,d in enumerate(ds):
    r=d['rect']
    items=[it[0] for it in d['items']]
    from collections import Counter
    print(i,[round(v) for v in (r.x0,r.y0,r.x1,r.y1)],dict(Counter(items)),d.get('color'),d.get('fill'),d.get('width'))
