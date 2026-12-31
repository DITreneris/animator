import keliai3
import sys; F2=keliai3.F2; sys.path.insert(0,F2); ARG3=sys.argv[1:]; sys.argv=['x',keliai3.UZ]
exec(open(F2+'filmas2.py').read().split("\nif __name__")[0]); O3=keliai3.O3; exec(open(O3+'veidas3.py').read())
S2=keliai3.S2; sys.path.insert(0,S2+'episodes/inserts/word-of-mouth'); import wom_puppets_still_v1 as P_; FF=P_.F; PH=keliai3.UZ+'/the-blueprint/rough_work/pic_hands/'
BV=cv2.VideoCapture(keliai3.L3+'Bugs_Baby_FINAL.mp4')
def bk3(t): BV.set(0,t*1000); return BV.read()[1]
bs=lambda t:Image.fromarray(bk3(t)[...,::-1])
ROOM=P_.room()
def tele(im,tv): x0,y0,x1,y1=152,262,930,700; r=ROOM.copy(); h=y1-y0; w=x1-x0; r[y0:y1,x0:x1]=cv2.resize(tv,(w,h),interpolation=cv2.INTER_AREA); return r
def jtv(f,P=(0,0,0,1,0),K=(-60,455,1.45),n=None,cl=None):          # Jay eteryje, 16:9 iškarpa Dad televizoriui
    a=JM.gyvas(f,P,K,cl or bs(1)); 
    return a
def kad(a,y=560): h=int(1080*438/778); return a[y:y+h]
def lib(p,r,c,k,n=4,m=4,**q): i=FF.cell(PH+p,r,c,n,m); d,a=FF.cut(i,k,**q); d=cv2.addWeighted(d,1.6,cv2.GaussianBlur(d,(0,0),2.4),-.6,0); return d,cv2.GaussianBlur(a,(0,0),1.)
def zr(r,z,cx,cy,Y): return cv2.warpAffine(r,np.float32([[z,0,540-cx*z],[0,z,Y-cy*z]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def ots(tv,dy=0,k=3.3,rot=0):                                     # per Dad petį: jo pakaušis ir televizorius vienam kadre
    o=zr(tele(None,tv),1.33,541,481,560); d,a=lib('father_gemini/library_v2/father_library_T_turn.png',3,3,k,n=4,m=5); y=1920-d.shape[0]+dy+20; FF.put(o,d,a,540-d.shape[1]//2,y); e=y+d.shape[0]-10; n=1920-e
    if n>0: FF.put(o,np.repeat(d[-14:-13],n,0),np.repeat(a[-14:-13],n,0),540-d.shape[1]//2,e)
    return o
def klt(t):                                                        # klipas Dad televizoriuje: 9:16 per vidurį, šonai išlieti
    c=bk3(t); y=430; h=780; c=c[y:y+h]; w=int(h*778/438); q=cv2.GaussianBlur(cv2.resize(c,(w,h)),(0,0),50); x=(w-1080)//2; q[:,x:x+1080]=c; return q
def dad(d,a,z=1.12,Y=250,dy=0,tv=None):
    o=zr(tele(None,tv),z,541,262,Y); FF.put(o,d,a,540-d.shape[1]//2,1920-d.shape[0]+dy); return o
def pin(i): g=cv2.imread(PH+'father_gemini/money_count_v1/cells/count_%02d.png'%i,-1); k=1040/g.shape[0]; g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); return g[...,:3],np.float32(g[...,3])/255
def nx(im,i,t):
    q=im.copy(); return q
def dbur(im,txt,ch,hd,key): return JM.say(im,txt,ch,hd,[],key) if hasattr(JM,'say') else say(im,txt,ch,hd,[],key)
def jk(f,P,K,cl,txt=None): a=JM.gyvas(f,P,K,cl); return JM.sayK(a,txt,K,txt) if txt else a
KC=JM.K6
def fon3(t): b=studio(None,on=True,cl=bs(t),bright=True); b[1400:1484,0:30]=b[1400:1484,31:32]; r=cam(b,*K3).astype(np.float32); g=r[820:1120,440:612]; md=np.median(g.reshape(-1,3),0); mk=(np.abs(g-md).max(2)>5).astype(np.uint8); g[cv2.dilate(mk,np.ones((5,5),np.uint8))>0]=md; return r
def ltr(L): im=np.zeros((1920,1080,4),np.float32); return im
def priek(im):
    for g_n,w,x,y in (('mix',490,440,1484),('mic_c',172,150,1478)): put(im,warp(G_(g_n),w/G_(g_n).shape[1]*K3[2],XX(x),YY(y))[0],sh=(10,9),op=.2,rim=False)
    return im.clip(0,255).astype(np.uint8)
def finalas(f,txt=None,n=5,Pj=(0,0,0),six=False,t=21.):
    im=fon3(t); cl=lambda L:(L.__setitem__(slice(CUT,None),0),L)[1]
    for x,fl in ((168,False),(925,True)):
        d,a=lib('big_men_gemini/library_v1/guard_library_D_basic.png',0,1,3.1); d=d[:,::-1] if fl else d; a=a[:,::-1] if fl else a; d=np.ascontiguousarray(d); a=np.ascontiguousarray(a)
        T=np.zeros((1920,1080,3),np.uint8); A_=T.copy(); y=560; FF.put(T,d,a,x-d.shape[1]//2,y); FF.put(A_,np.full_like(d,255),a,x-d.shape[1]//2,y); e=y+d.shape[0]-12; T[e:]=T[e-1:e]; A_[e:]=A_[e-1:e]
        L=np.dstack([T,A_[...,0]]); put(im,cl(L),sh=(17,17),op=.2,rim=False,clip=WC)
    J,lp=jay2(f,XX(335),YY(1172),K3[2],True); J=cl(J.copy()); M=cv2.getRotationMatrix2D((XX(335),CUT),-Pj[0],1); M[:,2]+=[Pj[1]+195,Pj[2]]; J=cl(cv2.warpAffine(J.astype(np.float32),M,(1080,1920)).clip(0,255).astype(np.uint8)); put(im,J,sh=(17,17),op=.2,rim=False,clip=WC)
    im=JM.panel2(priek(im),n)
    if six: f_i=im.astype(np.float32); r=G_('can'); put(f_i,warp(r,190/r.shape[1],935,520,rot=-16)[0],sh=(8,9),op=.25,rim=False); im=f_i.clip(0,255).astype(np.uint8)
    return burbF(im,'fin'+txt,txt,(XX(335)+195+Pj[1],YY(1172)+Pj[2]),(XX(335)+195,YY(1172)-260,230),[]) if txt else im
import wom_puppets_tv_shake as SHK
def _ora2(a):
    h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); m=((h[...,0]>4)&(h[...,0]<17)&(h[...,1]>215)&(h[...,2]>215)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m); i=1+np.argsort(-s[1:,4])[:2]; b=s[i]; b=b[np.argsort(b[:,0])]; print('ausines',b); return np.float32([[b[0,0],b[0,1]],[b[0,0],b[0,1]+b[0,3]],[b[1,0]+b[1,2],b[1,1]],[b[1,0]+b[1,2],b[1,1]+b[1,3]]])
def krato(txt,n):                                               # apsauginiai laiko už kojų („Good Investment“ 56b), veidas pamuštas
    g=cv2.imread(S2+'gemini-orders/s2-puppets/56b_clip_start.png'); g=cv2.resize(g,(1280,720),interpolation=cv2.INTER_AREA) if g.shape[1]!=1280 else g
    k=g.shape[1]/1280; v=np.ascontiguousarray(g[::-1,::-1]); M=cv2.estimateAffinePartial2D(_ora(N3),_ora2(v))[0]; hh,ww=v.shape[:2]; w=cv2.warpAffine(N3P,M,(ww,hh),flags=cv2.INTER_AREA); m=cv2.warpAffine(np.maximum(_me,_mp),M,(ww,hh),flags=cv2.INTER_AREA)[...,None]/255.; g=(v*(1-m)+w*m).astype(np.uint8)[::-1,::-1].copy()
    im=fon3(21.).clip(0,255).astype(np.uint8); z=1.5; i,a=SHK.key(g,z); FF.put(im,i,a,int(540-640*z*1.0),1700-i.shape[0]); return JM.panel2(im,n)
