import sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))
from sheet_money import *
def mic(f):
    a=cv2.imread(G_+f); n=a.shape[0]; q=a.astype(int); m=(q[...,0]>140)&(q[...,2]>140)&(q[...,1]<110)&(np.minimum(q[...,0],q[...,2])-q[...,1]>70)
    y=int(1722/1932*n); t=np.median(q[-60:,100:400].reshape(-1,3),0); br=(np.abs(q-t).max(2)<15); br[:y]=0; print(n,t)
    br=cv2.morphologyEx(br.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); k=((~m)&(br==0)).astype(np.uint8)
    line=np.zeros_like(k); line[y:int(1745/1932*n)]=1; c0,c1=int((430 if 'wipe' in f else 1100)/1932*n),int(1790/1932*n); line[:,c0:c1]=0; k[line>0]=0; nn,l,st,_=cv2.connectedComponentsWithStats(k); k=(l==1+st[1:,4].argmax()).astype(np.uint8)
    al=cv2.GaussianBlur(cv2.erode(k*255,np.ones((5,5),np.uint8)),(3,3),0); s=DS*2600/n
    return cv2.warpAffine(np.dstack([a,al]),np.float32([[s,0,775-1572*DS],[0,s,TY-20-2352*DS]]),(W,H),flags=cv2.INTER_AREA)
R=[]
for f in ('dad_mic_take_big.jpg','dad_mic_take_out.jpg'):
    im=over_(over_(np.zeros((H,W,3),np.uint8),cairo_layer(booth)),cairo_layer(table)); im=over_(im,cairo_layer(lambda c:MT.tower(c,478,TOP,22)))
    rb=RIG.draw(math.radians(100),math.radians(100),0,1.) ; b=RIG.body.copy(); b=cv2.warpAffine(b,np.float32([[RK,0,-545],[0,RK,TY+120-1080*RK]]),(W,H),flags=cv2.INTER_AREA); b[TY-28:]=0
    im=over_(im,b); im=over_(im,mic(f)); R.append(live_(im)[230:1530])
cv2.imwrite(sys.argv[3] + '/m.png',np.hstack(R))
