import pymupdf,pathlib,sys,numpy as np
from PIL import Image
doc=pymupdf.open(next(pathlib.Path('/home/gabrielblackett/magnetron_design/literature/pdfs').glob("Microwave and RF Vacuum*.pdf")))
def get(p,idx=0):
    pg=doc[p-1]
    xr=pg.get_images(full=True)[idx][0]
    pix=pymupdf.Pixmap(doc,xr)
    if pix.n!=3 or pix.alpha: pix=pymupdf.Pixmap(pymupdf.csRGB,pix)
    img=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
    infos=pg.get_image_info()
    return img,infos
if __name__=="__main__":
    p=int(sys.argv[1]); idx=int(sys.argv[2])
    img,infos=get(p,idx)
    print(img.size,infos)
    img.save(sys.argv[3])
    a=np.array(img.convert("L"))<128
    H,W=a.shape
    rows=[(y,a[y].sum()) for y in range(H) if a[y].sum()>0.3*W]
    cols=[(x,a[:,x].sum()) for x in range(W) if a[:,x].sum()>0.3*H]
    print("rows",rows); print("cols",cols)
