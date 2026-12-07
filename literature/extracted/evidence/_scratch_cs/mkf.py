import sys
from PIL import Image
ims=[Image.open(f"crops/fig-carter-{l}.png") for l in sys.argv[2:]]
w=max(i.width for i in ims); h=sum(i.height+8 for i in ims)
s=Image.new("RGB",(w,h),(200,200,255)); y=0
for i in ims: s.paste(i,(0,y)); y+=i.height+8
s.save(sys.argv[1]); print(s.size)
