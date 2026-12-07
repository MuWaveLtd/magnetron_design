import pymupdf,subprocess,sys,json
PY="/home/gabrielblackett/microwave_env/bin/python"
# eq: (pdf page, label y0, y1, above, below)
import pathlib
doc=pymupdf.open(next(pathlib.Path('/home/gabrielblackett/magnetron_design/literature/pdfs').glob("Microwave and RF Vacuum*.pdf")))
over=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
for p in range(604,616):
    pg=doc[p-1]
    for n in range(1,50):
        for r in pg.search_for(f"(15.{n})"):
            if r.x0>405:
                a,b=over.get(str(n),[34,14])
                clip=(60,max(0,r.y0-a),440+30,r.y1+b)
                subprocess.run([PY,"tools/pdfcrop.py","clip","carter",str(p),*map(str,clip),"--out",f"evidence/crops/eq-carter-15.{n}.png"],check=True,stdout=subprocess.DEVNULL)
                print(n,p)
