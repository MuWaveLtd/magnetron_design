import numpy as np, sys
sys.path.insert(0,'../../.scratch')
from imgx import get
img,_=get(614,0); a=np.array(img.convert("L"))<110
xp=lambda b:112+b*(1111.5-112)/4
res=[]
for b in (1.5,2.0,2.5,3.0,3.5):
    c=int(round(xp(b)))
    win=a[60:828,c-13:c+14]
    cnt=win.sum(axis=1)
    rows=np.where(cnt>=21)[0]+60
    print(b,rows)
