import sys
from PIL import Image
labs=sys.argv[2:]
ims=[Image.open(f"crops/eq-carter-{l}.png") for l in labs]
w=max(i.width for i in ims); h=sum(i.height+6 for i in ims)
s=Image.new("RGB",(w,h),"white"); y=0
for i in ims: s.paste(i,(0,y)); y+=i.height+6
s.save(sys.argv[1]); print(s.size)
