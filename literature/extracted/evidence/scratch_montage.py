import sys, pymupdf
from PIL import Image, ImageDraw
labs=sys.argv[2:]; out=sys.argv[1]
ims=[Image.open(f"evidence/crops/{l if l.startswith('fig') else 'eq-carter-'+l}.png").convert("RGB") for l in labs]
W=max(i.width for i in ims); H=sum(i.height+4 for i in ims)
c=Image.new("RGB",(W,H),"white"); y=0
for i in ims:
    c.paste(i,(0,y)); y+=i.height
    ImageDraw.Draw(c).line([(0,y+1),(W,y+1)],fill="red",width=2); y+=4
c.save(out); print(c.size)
