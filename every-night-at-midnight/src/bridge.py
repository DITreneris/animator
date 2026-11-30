import numpy as np, cv2
from PIL import Image
g=lambda a: cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY)
def flows(A,Bb):
    d=cv2.DISOpticalFlow_create(2); d.setFinestScale(0); d.setPatchSize(12); d.setPatchStride(4)
    d.setGradientDescentIterations(25); d.setVariationalRefinementIterations(10)
    return cv2.GaussianBlur(d.calc(g(A),g(Bb),None),(0,0),3), cv2.GaussianBlur(d.calc(g(Bb),g(A),None),(0,0),3)
H=1062; gx,gy=np.meshgrid(np.arange(H),np.arange(H))
def warp(img,flow,t): return cv2.remap(img,(gx-t*flow[...,0]).astype(np.float32),(gy-t*flow[...,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def morph(A,Bb,ts):
    fab,fba=flows(A,Bb); out=[]
    for t in ts:
        # backward warps: sample A at x - t*flowAB approx, B at x - (1-t)*flowBA
        a=warp(A,fab,t); b=warp(Bb,fba,1-t); w=t*t*(3-2*t)
        out.append(np.clip((1-w)*a+w*b,0,255))
    return out
def dist(a,b): return float(np.abs(cv2.resize(a,(266,266),interpolation=cv2.INTER_AREA)-cv2.resize(b,(266,266),interpolation=cv2.INTER_AREA)).mean())
if __name__=='__main__':
    import sys
    k=sys.argv[1] if len(sys.argv)>1 else '90818b6c'
    M=R[k].astype(np.float32)
    seq=[P9]+morph(P9,M,[1/3,2/3])+[M]+morph(M,F0,[0.5])+[F0]
    print(k,'steps',[round(dist(seq[i],seq[i+1]),1) for i in range(len(seq)-1)], 'direct P9->0001 %.1f'%dist(P9,F0))
    np.save(f'bridge_{k}.npy',np.stack(seq).astype(np.uint8))
    t=Image.new('RGB',(len(seq)*300,386))
    for j,o in enumerate(seq): t.paste(Image.fromarray(o.astype('uint8')[20:900,186:876]).resize((300,386)),(j*300,0))
    t.save(f'bridge_{k}.png')
