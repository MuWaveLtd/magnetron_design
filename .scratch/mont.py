import sys
from PIL import Image
out=sys.argv[1]; ids=sys.argv[2:]
ims=[Image.open(f"evidence/crops/eq-carter-15.{i}.png") for i in ids]
W=max(i.width for i in ims); H=sum(i.height+6 for i in ims)
c=Image.new("RGB",(W,H),"white"); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+6
c.save(out)
