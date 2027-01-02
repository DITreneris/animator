"""Lūpos Going Down v14: ant sveiko piešinio uždengiama jo burna (odos spalva) ir nupiešiama tos pačios vietos, pločio ir kontūro burna pagal garsą.
Forma: (pravėrimas 0–1, plotis 0–1, dantys 0–1, liežuvis 0–1, lūpa po dantimis 0/1). Laikai – pagal įrašo garsumo kreivę (30 k./s), ne pagal raidžių skaičių."""
import numpy as np,cv2,cairo,math
F_=dict(M=(.0,.80,0,0,0),N=(.20,.82,.9,.5,0),T=(.16,.86,1,.3,0),S=(.15,.92,1,0,0),K=(.30,.80,.7,0,0),V=(.17,.74,1,0,1),B=(.0,.70,0,0,0),O=(.70,.44,.25,.1,0),U=(.28,.26,0,0,0),EI=(.58,1.,.8,.5,0),I=(.34,1.,1,.3,0),A=(1.,.84,.8,.8,0),UH=(.48,.72,.6,.4,0),L=(.40,.76,.7,1,0),R=(.38,.52,.4,.2,0),S1=(.12,.62,1,0,0),S2=(.30,1.,1,0,0),TH=(.24,.80,.9,1,0),G=(.10,.98,1,0,0))
# (pradžia, garsas); paskutinis – kada burna vėl piešinio
ZODIS={"vote":[(2.37,"B"),(2.43,"V"),(2.53,"O"),(2.67,"U"),(2.76,"T"),(2.86,"G"),(2.97,"K"),(3.05,"EI"),(3.20,"I"),(3.33,"N"),(3.50,"G"),(3.60,None)],
 "safe":[(4.73,"M"),(4.77,"S1"),(4.86,"S2"),(4.95,"S1"),(5.00,"EI"),(5.08,"A"),(5.15,"I"),(5.23,"V"),(5.31,"S1"),(5.38,"M"),(5.47,None)],
 "obv":[(5.57,"M"),(5.62,"A"),(5.73,"B"),(5.79,"V"),(5.85,"I"),(5.95,"UH"),(6.04,"S"),(6.13,"L"),(6.21,"I"),(6.44,"G"),(6.58,"M"),(6.65,None)],
 "open":[(9.34,"M"),(9.39,"O"),(9.50,"B"),(9.57,"UH"),(9.64,"N"),(9.71,"U"),(9.79,"A"),(9.90,"I"),(9.97,"T"),(10.07,"G"),(10.14,None)],
 "perf":[(15.27,"B"),(15.36,"R"),(15.50,"V"),(15.66,"EI"),(15.80,"T"),(15.94,"O"),(16.12,"U"),(16.20,"M"),(16.30,None)],
 "ruby":[(17.17,"N"),(17.24,"O"),(17.37,"TH"),(17.45,"I"),(17.53,"N"),(17.64,"EI"),(17.73,"V"),(17.80,"R"),(17.90,"A"),(18.00,"B"),(18.07,"UH"),(18.15,"N"),(18.24,"S"),(18.34,"I"),(18.48,"R"),(18.58,"M"),(18.64,None)]}
VO=np.load(__file__.replace("burnos14.py","balsas30.npy"))         # garsumas kas 1/30 s
def forma(z,t):
    """None – burna kaip piešinyje; kitaip penki skaičiai, sklandžiai tarp garsų"""
    L=ZODIS[z]
    if not L[0][0]-1e-3<=t<L[-1][0]: return None
    i=max(j for j,q in enumerate(L) if t>=q[0]-1e-3); a=F_[L[i][1]]; n=L[i+1]; p=F_[L[i-1][1]] if i else a; w=min(1,(t-L[i][0]+.034)/.067); v=[x+(y-x)*w for x,y in zip(p,a)]
    e=float(np.interp(t*30,np.arange(len(VO)),VO)); m=max(VO[int(L[0][0]*30):int(L[-1][0]*30)+1].max(),1e-3); g=.80+.38*min(1,(e/m)**.7); v[0]*=g; v[1]*=.97+.06*(int(t*30+.01)%2)*min(1,e/m*2); v[4]=a[4]; return v
def burna(im,cx,cy,W,H,rot,v,skin=None,kr=(1.16,1.2),sm=.18,lw=1.1,mast=1.,da=(0,0),pr=True):
    """im – piešinys arba vaizdas (BGR arba BGRA, pradaugintas), cx,cy – burnos vidurys; W,H – didžiausias plotis ir pravėrimas; sm – šypsena (kampai aukštyn)"""
    im=im.copy(); R=int(W*1.3+8); x0,y0=int(cx)-R,int(cy)-R; x0=max(x0,0); y0=max(y0,0); s=(slice(y0,y0+2*R),slice(x0,x0+2*R)); q=im[s]; h,w=q.shape[:2]; k=4
    def sluoksnis(f):
        S_=cairo.ImageSurface(cairo.FORMAT_ARGB32,w*k,h*k); c=cairo.Context(S_); c.scale(k,k); c.translate(cx-x0,cy-y0); c.rotate(math.radians(rot)); c.set_line_cap(1); c.set_line_join(1); f(c); S_.flush(); a=np.ndarray((h*k,w*k,4),np.uint8,S_.get_data()).astype(np.float32); return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    m1=1. if (im.shape[2]==4 and im[...,3].max()<=1.5) else 255.
    def deti(a):
        al=a[...,3:]/255; q[...,:3]=q[...,:3]*(1-al)+a[...,:3]
        if q.shape[2]==4: q[...,3:]=q[...,3:]*(1-al)+al*m1
    sk=tuple(np.float32(skin)[::-1]/255)
    def oda(c): c.save(); c.translate(*da); c.scale(W/2*kr[0],H/2*kr[1]); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*sk); c.fill()
    a=sluoksnis(oda); a=cv2.GaussianBlur(a,(0,0),max(.5,.028*W)); deti(a)
    o,pl,de,li,lu=v; B=W/2*(.34+.66*pl); hh=H*o; c0=-sm*W*.5*pl
    def kelias(c):
        # viršutinė lūpa beveik tiesi, apatinė lenkiasi žemyn
        c.new_path(); c.move_to(-B,c0*.6); c.curve_to(-B*.55,c0*.1-hh*.42,B*.55,c0*.1-hh*.42,B,c0*.6); c.curve_to(B*.86,hh*.62-c0*.3,B*.45,hh*.78-c0*.55,0,hh*.78-c0*.55); c.curve_to(-B*.45,hh*.78-c0*.55,-B*.86,hh*.62-c0*.3,-B,c0*.6); c.close_path()
    def lupos(c):
        if hh<.07*H:
            c.move_to(-B,c0*.6); c.curve_to(-B*.5,-c0*.35,B*.5,-c0*.35,B,c0*.6); c.set_source_rgb(.10,.06,.07); c.set_line_width(lw*1.25); c.stroke(); return
        kelias(c); c.set_source_rgb(.30,.07,.10); c.fill_preserve(); c.save(); c.clip()
        if li>.25: c.save(); c.translate(0,hh*.80-c0*.5); c.scale(B*.62,max(.1,hh*.42*li)); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.85,.40,.42); c.fill()
        if de>.1: c.rectangle(-W,-H,2*W,H+c0*.1-hh*.30+max(hh*.34*de,.11*H*de)); c.set_source_rgb(.99,.985,.96); c.fill()
        c.restore(); kelias(c); c.set_source_rgb(.10,.06,.07); c.set_line_width(lw); c.stroke()
        if lu: c.move_to(-B*.62,hh*.95-c0*.55); c.curve_to(-B*.3,hh*1.12-c0*.55,B*.3,hh*1.12-c0*.55,B*.62,hh*.95-c0*.55); c.set_source_rgba(.45,.18,.15,.8); c.set_line_width(lw*.8); c.stroke()
    deti(sluoksnis(lupos)); im[s]=q; return im
