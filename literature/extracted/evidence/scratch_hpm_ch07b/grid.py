import sys
from PIL import Image
out, ncol, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ims=[]
for f in sys.argv[4:]:
    im=Image.open(f).convert("RGB"); r=w/im.width; ims.append(im.resize((w,int(im.height*r))))
rows=[ims[i:i+ncol] for i in range(0,len(ims),ncol)]
H=sum(max(i.height for i in r)+8 for r in rows); W=w*ncol+8*(ncol-1)
c=Image.new("RGB",(W,H),"white"); y=0
for r in rows:
    x=0
    for i in r: c.paste(i,(x,y)); x+=w+8
    y+=max(i.height for i in r)+8
c.save(out)
