"""does the hair go with the face, and does the terrace stand still?  python3 e03_hair_gate.py film.mp4   (patches per shot at 1080x1920, matched to the shot's own reference drawing)"""
import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY))
def at(t,box,f,r=60):
    x,y,w,h=box;p=t[y:y+h,x:x+w];s=f[max(0,y-r):y+h+r,max(0,x-r):x+w+r];m=cv2.matchTemplate(s,p,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(m);return l[0]-min(r,x),l[1]-min(r,y),v
S=[('4 I have a friend',326,374,{'nose':(200,512,78,70),'fringe':(122,340,250,94),'lock':(2,504,50,203),'earring':(416,590,70,94),'terrace':(513,441,94,94)}),
('8 the hit',478,492,{'nose':(500,480,70,70),'fringe':(420,220,260,100),'lock':(200,420,80,260),'earring':(690,480,80,110),'terrace':(840,560,120,130)}),
('LIVE off',600,690,{'face outline':(260,770,240,50),'fringe':(300,260,320,150),'lock':(160,560,90,260),'earring':(700,640,100,150),'terrace':(850,580,120,120)}),
('12 thoughtful',690,732,{'nose':(692,517,75,81),'fringe':(654,304,250,100),'lock':(460,492,100,200),'earring':(886,579,75,100),'terrace':(986,517,75,75)})]
bad=0
for n,a,b,P in S:
    T=F[a+1];R={k:np.array([at(T,q,F[i])[:2] for i in range(a+1,b,2)]) for k,q in P.items()};k0=list(P)[0];f0=np.abs(R[k0]).max(1)
    out=[]
    for k in list(P)[1:]:
        g=np.abs(R[k]).max(1)
        if k=='terrace': out.append('terrace moves %d px'%g.max());bad+=g.max()>1
        else: q=int(((f0>2)&(g<1)).sum());out.append('%s stood while the face moved: %d'%(k,q));bad+=q>1
    print('%-18s face moves up to %d px | %s'%(n,f0.max(),' | '.join(out)))
print('HAIR GATE:','FAIL' if bad else 'PASS')
