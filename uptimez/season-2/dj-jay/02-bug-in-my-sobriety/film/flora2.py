exec(open(J2+'flora1.py').read().split("if __name__")[0])
P=poza(); P[:14]=0; P[-14:]=0; P[:,:14]=0; P[:,-14:]=0; PH,PW=P.shape[:2]; k0=PH/1920*1/.6                                    # w.png koordinatės (x-648,y) → pozos px
q=lambda x,y:((x-648)*k0,y*k0)
def dek(im,L,x,y,s,ax,ay,rot=0,sh=(12,14)): f=im.astype(np.float32); put(f,warp(L,s,x,y,ax=ax/L.shape[1],ay=ay/L.shape[0],rot=rot)[0],sh=sh,op=.18,rim=False); return f.clip(0,255).astype(np.uint8)
def kaukes(L,pol): m=np.zeros(L.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([q(*p) for p in pol])],255); r=L.copy(); r[...,3]=cv2.min(r[...,3],m); z=L.copy(); z[...,3]=cv2.min(z[...,3],255-m); return r,z
ZIED=[(1355,480),(1460,480),(1460,590),(1398,583),(1388,574),(1376,572),(1355,560)]
zied,pliku=kaukes(P,ZIED); zc=q(1403,535)
def nukirpta(a,which):                                          # žiedai nuo stiebų: siena vietoj žiedo, žalia lieka
    a=a.copy(); B={0:(486,592,560,618),1:(660,756,560,612),2:(822,926,560,618),3:(990,1080,566,628),4:(780,908,1218,1272)}
    for i in which:
        x0,x1,y0,y1=B[i]; r=a[y0:y1,x0:x1]; h=cv2.cvtColor(r,cv2.COLOR_BGR2HSV); w=a[y0:y1,x0-4:x0-1].mean(1,keepdims=True); g=((h[...,0]>36)&(h[...,0]<80)&(h[...,1]>95)).astype(np.uint8); g[:18]=0; g=cv2.GaussianBlur(cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)[...,None]; a[y0:y1,x0:x1]=(np.broadcast_to(w,r.shape)*(1-g)+r*g).astype(np.uint8)
    return a
S=.80*1920/PH; FX,FY=290,735; ax,ay=q(1098,240)
def flora(im,L): return dek(im,L,FX,FY,S,ax,ay)
def zd(im,x,y,rot,s=S): return dek(im,zied,x,y,s,*zc,rot=rot,sh=(8,9))
STAR=cv2.imread(J2+"jay_tv_110.png")[620:1275]; MOJ=cv2.imread(J2+"jay_tv_50.png")[420:1075]
_f=fonas
def fonas(tv):
    a=_f(tv); r=a[1200:1462,556:728].copy(); a[1200:1462,556:728]=a[1200:1462,728:900]; a[1200:1462,756:928]=r; return a   # vazonas nuo rožės dešinėn
k1=flora(fonas(MOJ),P)
k2=flora(nukirpta(fonas(STAR),(0,1)),pliku); k2=zd(k2,790,1200,70)
k3=nukirpta(fonas(STAR),(0,1,2,3,4))
for x,y,r in ((560,1404,20),(655,1412,-60),(740,1404,100),(955,1410,40),(1035,1404,-20)): k3=zd(k3,x,y,r,S*.62)
k3=flora(k3,pliku)
# 0:00 stambiai: tas pats piešinys, rožė ir ranka su žirklėmis
RANK=[(1030,735),(1100,728),(1110,712),(1150,712),(1170,690),(1222,664),(1228,690),(1190,732),(1255,704),(1258,722),(1180,756),(1165,830),(1100,825),(1030,785),(925,790),(925,725)]
rk,_=kaukes(P,RANK); ROZ=[(1300,480),(1460,480),(1460,640),(1366,636),(1352,700),(1340,820),(1300,820)]; rz,_=kaukes(P,ROZ)
def uzsakymas():
    a=np.full((1920,1080,3),(214,190,196),np.uint8); return dek(a,P,400,425,1.0*1920/PH,ax,ay,sh=None)
if __name__=='__main__':
    for n,x in (('1',k1),('2',k2),('3',k3)): cv2.imwrite(O+f'k{n}.png',x)
    u=uzsakymas(); cv2.imwrite(O+'DJ_Jay2_F1_flora_kerpa.png',u)
    cv2.imwrite(O+'w.png',cv2.resize(np.hstack([k1,k2,k3,u]),None,fx=.5,fy=.5,interpolation=3))

    sh_=np.full((1130,1800,3),244,np.uint8)
    for i,x in enumerate((k1,k2,k3)): sh_[20:20+1031,15+i*595:15+i*595+580]=cv2.resize(x,(580,1031),interpolation=cv2.INTER_AREA)
    from PIL import ImageDraw,ImageFont; import PIL.Image as PI
    im=PI.fromarray(sh_[...,::-1]); d=ImageDraw.Draw(im); F_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
    for i,t in enumerate(('0:02  pilna parduotuvė','po „Those eyes!“','0:21  plika')): d.text((22+i*595,1068),t,fill=(40,30,25),font=F_)
    im.save(O+'DJ_Jay2_Flora_kadrai_v1.png')
