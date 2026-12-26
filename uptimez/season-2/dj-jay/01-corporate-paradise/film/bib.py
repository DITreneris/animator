import cv2,numpy as np
U='gemini/'
F=dict(sedi='f43b0514',stovi='53d8ada2',v1='c9346f3f',v2='ca097de6',v3='daba60b5',v3b='0a3b5e06',v4='32256e07',v5='a7995bb5',T='d46280ce',Tb='261e013a',r1='451512e8',ej='3fd83949',r2='f80fa85f',stovib='2316a1ba')
I={k:cv2.imread(U+v+'-image.jpg') for k,v in F.items()}
def cells(im,r,c):
    w=(im.min(2)>246).astype(np.uint8); rows=w.mean(1); cols=w.mean(0)
    def seg(p,n):
        on=p<.80; s=[]; a=None
        for i,v in enumerate(list(on)+[False]):
            if v and a is None: a=i
            if not v and a is not None:
                if i-a>len(p)/n*.5: s.append((a,i))
                a=None
        return s
    return [im[y0+3:y1-3,x0+3:x1-3] for y0,y1 in seg(rows,r) for x0,x1 in seg(cols,c)]
B=cv2.imread('jay_israiskos.png'); REF=cells(B,2,4)
orb=cv2.ORB_create(3000); g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
hh,ww=REF[0].shape[:2]; mk=np.zeros((hh,ww),np.uint8); mk[:int(hh*.42)]=255; k0,d0=orb.detectAndCompute(g(REF[0]),mk)
def align(c,full=False):
    k,d=orb.detectAndCompute(g(c),None); m=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,True).match(d0,d),key=lambda q:q.distance)[:250]
    M,inl=(cv2.estimateAffine2D if full else cv2.estimateAffinePartial2D)(np.float32([k[q.trainIdx].pt for q in m]),np.float32([k0[q.queryIdx].pt for q in m]),ransacReprojThreshold=3)
    return M,int(inl.sum())
if __name__=='__main__':
    for a,b in (('v3','v3b'),('T','Tb'),('stovi','stovib')):
        x=cv2.resize(I[a],(600,600)).astype(int); y=cv2.resize(I[b],(600,600)).astype(int); print(a,b,'skirtumas',np.abs(x-y).mean().round(2))
    for s,(r,c) in dict(v1=(2,4),v2=(2,4),v3=(4,4),v4=(4,4),v5=(4,4)).items():
        C=cells(I[s],r,c); print(s,I[s].shape,len(C),end=' ')
        for i,x in enumerate(C):
            M,n=align(x,s=='v2'); sc=np.hypot(M[0,0],M[1,0]); w=cv2.warpAffine(x,M,(ww,hh),flags=cv2.INTER_CUBIC if sc>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); cv2.imwrite(f'bib/{s}_{i+1:02d}.png',w)
            d=np.abs(g(w)[int(hh*.18):int(hh*.62),int(ww*.17):int(ww*.32)].astype(int)-g(REF[0])[int(hh*.18):int(hh*.62),int(ww*.17):int(ww*.32)]).mean(); print(f'{sc:.2f}/{n}/{d:.0f}',end=' ')
        print()
