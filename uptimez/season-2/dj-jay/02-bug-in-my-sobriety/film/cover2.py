"""DJ Jay 2: trys viršeliai, kiekvienas su sava emocija, konfliktu, daiktu; antraštės – tik eilutės iš filmo
  A WHAT A DIVA!      įsimylėjęs Jay, už jo Flora su žirklėmis prie lapelio
  B I HAVE EYES.      Floros vokas trūkčioja, žirklės, nukirsta rožė
  C I HAVE AN APRON.  Flora su prijuoste prieš Sofíą su suknele"""
from keliai import J1,J2
exec(open(J2+'filmas2.py').read().split("\nif __name"+"__")[0])
import cairo as pc
W_,H_=1080,1920; GOLD=(.99,.80,.25); INKC=(.15,.11,.09); CV_=O+'virselis/'; os.makedirs(CV_,exist_ok=True)
_c=open(J1+'cover_jay_v3.py').read()
for a,b in (('def wall(','def P_('),('def checks(','if __name__')): exec(_c[_c.index(a):_c.index(b)].replace("virselis/DJ_Jay_virselis_",CV_+"DJ_Jay2_virselis_"))
def siena(): 
    im=wall((52,30,196),cy=1080,dark=.42).astype(np.float32); yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); return (im*(1-.22*np.exp(-(((xx-540)/560)**2+((yy-430)/250)**2)**1.4))[...,None]).clip(0,255).astype(np.uint8)
def put_(im,L,sh=(17,19),op=.24): f=im.astype(np.float32); put(f,L,sh=sh,op=op,rim=False); return f.clip(0,255).astype(np.uint8)
def zm(L,z,cx,cy,X,Y): return cv2.warpAffine(L,np.float32([[z,0,X-cx*z],[0,z,Y-cy*z]]),(W_,H_),flags=cv2.INTER_CUBIC)
def ast4(L,k=.35): b=cv2.GaussianBlur(L,(0,0),2.2); o=L.copy(); o[...,:3]=np.minimum(cv2.addWeighted(L[...,:3],1+k,b[...,:3],-k,0),L[...,3:]); return o
def stalas(im,y=1735):
    im=put_(im,layer(lambda c:rr_(c,y)),sh=None); return im
def rr_(c,y):
    for a,b,col in ((y,1980,(.48,.29,.18)),): c.rectangle(-30,a,1140,b-a); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INKC); c.set_line_width(10); c.stroke()
    c.move_to(-30,y+46); c.line_to(1110,y+46); c.set_line_width(6); c.stroke()
def vA(txt=(('WHAT',540,420,212),('A DIVA!',540,604,204))):
    f,r=fl5(0.,None,'M'); J,_=jy3('#v4_16:AA',False); Jl=J.astype(np.float32)*(1-LAPB[...,3:]/255.)+LAPB; Jl=Jl.clip(0,255).astype(np.uint8)
    q=lambda L:ast4(zm(L,1.13,560,440,540,665)); im=siena(); im=put_(im,q(f)); im=put_(im,q(Jl)); w_=im[1420:1540,90:200]; m_=cv2.dilate((w_.min(2)>150).astype(np.uint8),np.ones((9,9),np.uint8)); im[1420:1540,90:200]=cv2.inpaint(w_,m_,4,cv2.INPAINT_TELEA); im=stalas(im); im=put_(im,q(r)); return title(im,txt)
def vB():
    im=siena(); L=galva(flo('kair','M',False),6); im=put_(im,ast4(zm(L,1.42,395,680,540,665))); f=im.astype(np.float32); krenta(f,905,1165,52,1.42); return title(f.clip(0,255).astype(np.uint8),[('I HAVE',540,420,212),('EYES.',540,604,212)])
def vC():
    im=kam(klip(204/24+.002),1.22,612,600); b_=cv2.GaussianBlur(im,(0,0),40); k_=np.clip((560-np.arange(H_))/120.,0,1)[:,None,None]; im=(im*(1-k_)+b_*k_).astype(np.uint8); yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); im=(im*(1-.30*np.exp(-(((xx-540)/600)**2+((yy-430)/230)**2)**1.4))[...,None]).clip(0,255).astype(np.uint8)
    im=put_(im,ast4(zm(flo3(2),1.03,382,680,690,800))); return title(im,[('I HAVE',540,420,206),('AN APRON.',540,604,186)])
if __name__=='__main__':
    o=[]
    for n,g in (('A_v1',vA),('B_v1',vB),('C_v1',vC)): im=g(); cv2.imwrite(CV_+f'DJ_Jay2_virselis_{n}.png',im); checks(n,im); o.append(im)
    s=np.full((960+240,3*560,3),245,np.uint8)
    for i,im in enumerate(o): s[:960,i*560+10:i*560+550]=cv2.resize(im,(540,960),interpolation=3); s[975:1188,i*560+220:i*560+340]=cv2.resize(im,(120,213),interpolation=3)
    cv2.imwrite(CV_+'DJ_Jay2_virseliai_v1.png',s)
