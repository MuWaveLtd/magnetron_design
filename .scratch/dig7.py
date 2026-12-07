import numpy as np, sys
sys.path.insert(0,'../../.scratch')
from dig9 import digitise
xp=lambda r: 162+(r-1)*(1110-162)
yv=lambda py: (880-py)/(880-186)*0.8
rows=[8.5,186,360,533.5,706.5,880]
xs=np.arange(1.05,1.96,0.1)
for x,r in digitise(608,xp,None,xs,exclude_rows=rows,ymask=(12,876)):
    R=x; 
    pred=[ (R**n-R**-n)/R/((2**n-2**-n)/2) for n in (3,4,5)]
    print(round(x,2),[(round(yv(c),3),t) for c,t in r],[round(p,3) for p in pred])
