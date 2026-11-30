import sys
import numpy as np
from scipy import ndimage as ndi
from comp2 import composite, raw
def measure(k):
    c,a=composite(k); m=a>0.5
    m=ndi.binary_opening(m,iterations=2)
    lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1)); m=lab==(np.argmax(s)+1)
    ys,xs=np.where(m); bot=ys.max(); top=ys.min()
    w=m.sum(1); band=range(int(top+0.35*(bot-top)),int(top+0.75*(bot-top)))
    r=max(band,key=lambda y:w[y]); xr=np.where(m[r])[0]
    toex=xs[ys>=bot-4].mean()
    return dict(top=top,bot=bot,tw=xr.max()-xr.min(),trow=r,toex=toex)
if __name__=='__main__':
    for k in ['0001','0002','0003']+[f'00{i}' for i in range(33,52)]:
        print(k,measure(k))
