"""Ta pati sukta virvė kaip Pam rankose (Pam_kerpa_2b ir Pam_kerpa_3): tekstūra iškirpta iš piešinio, todėl storis, spalva, kontūras ir vijos tokie pat kaip 10 kadre.
  sukta_virve(im,P)      im – float32 BGR 1080x1920; P – keturi kubinės kreivės taškai (kaip ROPEOUT faile gd_film.py), P[3] – nukirptas galas. Grąžina paveikslėlį su virve ir jos išsiūrusiu galu
  i_going_down(G)        faile gd_film.py: vietoj plokščios juostos 0,46-0,80 s. Dvi eilutės: import os3_virve; os3_virve.i_going_down(sys.modules[__name__])
Reikia tik cv2 ir numpy."""
import cv2,numpy as np
LAPAI="/home/claude/ag/heist/serijos/s4/lapas/"; K198=1.98; _t={}          # 1,98 – Pam mastelis stambiame kadre (gd_v4.pamshot)
def _raktas(a,bg,e,lo,hi):
    """fonas bg atimamas; e – kiek taškas panašus į foną"""
    al=1-np.clip((e-lo)/(hi-lo),0,1); al=np.where(al<.03,0,al); return np.dstack([(a-(1-al[...,None])*np.float32(bg)).clip(0,255)*(al[...,None]>0),al]).astype(np.float32)
KONT=np.float32((30,48,86))                                             # jos virvės vijų linijos spalva: tokia pati ir kontūrui, be rausvo fono apvado
def _krastas(p,w,a0,da):
    """krašto taškai, į kuriuos įsimaišęs fonas, nudažomi kontūro spalva; permatomas apvadas nupjaunamas"""
    al=np.clip((p[...,3]-a0)/da,0,1); q=p[...,:3]/np.maximum(p[...,3:],.05); q=q*(1-w[...,None])+KONT*w[...,None]; return np.dstack([q.clip(0,255)*al[...,None],al]).astype(np.float32)
def kunas():
    """viena vija iš lygios virvės prieš jos ranką, ištiesinta; kartojasi be siūlės"""
    a=cv2.imread(LAPAI+"Pam_kerpa_2b.png").astype(np.float32)[600:658,0:150]; e=np.minimum(a[...,0],a[...,2])-a[...,1]; p=_raktas(a,(255,0,255),e,14,236); return _krastas(p,np.clip((e+22)/26,0,1),.34,.50)
GALAS=[(672,715.2),(678,711.2),(684,707.8),(690,705.2),(694,702.8),(698,700.2),(702,698),(704.4,695.6),(706.4,692.6),(708.4,688.8),(710.4,686),(711.8,685.6),(713,688),(714.8,690.4),(716.4,690.6),(718.2,690.2),(719.4,691.4),(719.6,695),(719.8,698),(722,699.2),(725,700),(728.4,702),(729.4,704),(728,707.8),(726.4,711.4),(728.6,713),(730,714.6),(728,716.6),(724,718.2),(717,720.4),(711,722.6),(705,725),(700,727.4),(697,730.2),(694,733),(690,735.8),(686,738.2),(660,752),(640,752),(640,735)]
def tiesi(ilgis=560):
    """visa virvė tiesi, galas dešinėje: [vija, vija, ...][išsiūręs galas iš Pam_kerpa_3]. Grąžina RGBA (padauginta), kur vidurio eilutė ir kur baigiasi kūnas"""
    if "v" in _t: return _t["v"]
    p=kunas(); n=p.shape[0]; g=p[8:48].reshape(40,-1); best=min((float(np.abs(p[6:50,:150-d,:3]-p[6:50,d:150,:3]).mean()),d) for d in range(50,57))[1]; t=p[:,:best]                       # dvi vijos = vienas pasikartojimas
    b=cv2.imread(LAPAI+"Pam_kerpa_3.png").astype(np.float32); m=np.zeros(b.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(np.float32(GALAS)*16)],1.,cv2.LINE_AA,4); m=cv2.GaussianBlur(m,(0,0),.7); q=_krastas(np.dstack([b*m[...,None],m]),np.clip((b[...,0]-b[...,2]*.74)/18,0,1),.15,.7)
    M=cv2.getRotationMatrix2D((690.,718.6),-29.5,1.); M[0,2]+=40-690.; M[1,2]+=n/2+.4-718.6; q=cv2.warpAffine(q,M,(92,n),flags=cv2.INTER_CUBIC); q[...,3]=q[...,3].clip(0,1); q=q.clip(0,255)                                      # ašis gulsčiai, pjūvio vieta x=40
    A_,B_=30,46; ref=q[10:48,A_:B_,:3]; w=(q[10:48,A_:B_,3:]>.9); long_=np.tile(t,(1,4,1)); L=[]
    for s in range(best):
        for v in (-2,-1,0,1,2): c=np.roll(long_,v,0)[10:48,s:s+B_-A_,:3]; z=np.abs((c-np.median(c.reshape(-1,3),0))-(ref-np.median(ref.reshape(-1,3),0)))*w; L.append((float(z.sum()/w.sum()),s,v))
    _,s,v=min(L); c=np.roll(long_,v,0)[10:48,s:s+B_-A_,:3]; k=(np.median(c[w[...,0]],0)/np.maximum(np.median(ref[w[...,0]],0),1)).clip(.8,1.25); q[...,:3]=(q[...,:3]*np.float32(k)).clip(0,255*np.maximum(q[...,3:],0))
    N=ilgis//best+2; body=np.roll(np.tile(t,(1,N,1)),v,0); x1=(N-3)*best+s; out=np.zeros((n,x1+(92-A_),4),np.float32); out[:,:x1+(B_-A_)]=body[:,:x1+(B_-A_)]; u=np.zeros((1,92-A_,1),np.float32)+1; u[0,:B_-A_,0]=np.linspace(0,1,B_-A_); out[:,x1:]=out[:,x1:]*(1-u)+q[:,A_:]*u
    _t["v"]=(out,n/2+.4+0.,x1+18); return _t["v"]
def sukta_virve(im,P,k=K198,galas=46):
    """P: kreivė paveikslėlio taškais, ties P[3] baigiasi vijos, toliau galas taškų išsiūrusių sruogų. Vijos pririštos prie galo, todėl judant virvei jos neslenka"""
    T,cy,xe=tiesi(); P=np.float64(P); t=np.linspace(0,1,241)[:,None]; C=(1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]; e=C[-1]-C[-2]; C=np.vstack([C,C[-1]+e/np.hypot(*e)*galas*1.25]); D=np.diff(C,axis=0); d=np.hypot(D[:,0],D[:,1]); S=np.r_[0,np.cumsum(d)]; N=D/d[:,None]; sE=S[-2]
    h=T.shape[0]/2*k+3; x0,y0=np.maximum(np.floor(C.min(0)-h),0).astype(int); x1,y1=np.minimum(np.ceil(C.max(0)+h),(im.shape[1],im.shape[0])).astype(int); X,Y=np.meshgrid(np.arange(x0,x1)+.0,np.arange(y0,y1)+.0); best=np.full(X.shape,1e9); s=np.zeros(X.shape); v=np.zeros(X.shape)
    for i in range(len(d)):                                       # artimiausia kreivės atkarpa: atstumas išilgai ir skersai
        a,b=X-C[i,0],Y-C[i,1]; r=a*N[i,0]+b*N[i,1]; r=np.clip(r,0 if i else -1e6,d[i] if i<len(d)-1 else 1e6); u,w=a-r*N[i,0],b-r*N[i,1]; q=u*u+w*w; m=q<best; best[m]=q[m]; s[m]=(S[i]+r)[m]; v[m]=(-a*N[i,1]+b*N[i,0])[m]
    z=cv2.remap(T,np.float32(xe+(s-sE)/k),np.float32(cy-.5+v/k),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); z[best>h*h]=0; al=z[...,3:].clip(0,1); o=im.astype(np.float32).copy(); o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-al)+np.minimum(z[...,:3].clip(0,255),255*al); return o
def i_going_down(G):
    """G – modulis gd_film: kadrai po kirpimo tie patys, tik juosta virsta šia virve (tas pats kelias ROPEOUT, tie patys blyksnio brūkšniai)"""
    senas=G.pam_shot
    def pam_shot(t):
        u=t-G.T["cut"]
        if not 0<=u<.34: return senas(t)
        im=sukta_virve(G.BG("pam2",lambda:G.pamshot(2,0).astype(np.float32)),G.at(G.ROPEOUT,u)[1])
        if u<=.10: im=G._pt(im,lambda c:([(c.move_to(530+a*40,1290+b*40),c.line_to(530+a*78,1290+b*78)) for a,b in ((0,-1),(.7,-.7),(-.7,-.7),(0,1),(.7,.7),(-.7,.7))],c.set_source_rgb(1,1,1),c.set_line_width(9),c.stroke()),1)
        return im.clip(0,255).astype(np.uint8)
    G.pam_shot=pam_shot
