"""B v2 after an outside review (26 Dec 13:53): console up into the 3:4 crop, button 38 % smaller, spout clear of the shoulder, three thick streams, a sleeve, a darker wall behind the title.
The Lunch Break with DJ Jay, 1: three covers, each its own emotion / conflict / object, from the film's own drawings on plain walls.
  A "YOU CHEW!"        clueless: the host with his mouth full at the microphone
  B "MOSTLY ON AIR."   oblivious joy against the console he is watering; the button on its spring
  C "TOO REALISTIC."   suspicious side-eye at the knocked-out boxer on his TV"""
exec(open('filmas1.py').read().split("S.append((0,s_('Hello2')")[0])
W_,H_=1080,1920
from bib import I
GOLD=(.99,.80,.25); INKC=(.15,.11,.09)
def wall(col,cy=1000,dark=.30):
    yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); g=1.12-dark*np.clip(np.hypot((xx-540)/900,(yy-cy)/1300),0,1)**1.5; return np.clip(np.float32(col)*g[...,None],0,255).astype(np.uint8)
def title(im,L):
    s=pc.ImageSurface(pc.FORMAT_ARGB32,W_,H_); c=pc.Context(s); c.select_font_face('Lilita One',0,0); c.set_line_join(1)
    for t,x,y,z in L:
        c.set_font_size(z); e=c.text_extents(t); c.move_to(x-e.width/2-e.x_bearing,y); c.text_path(t); c.set_source_rgb(*INKC); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.fill()
    s.flush(); a=np.ndarray((H_,W_,4),np.uint8,bytearray(s.get_data())).astype(np.float32); return np.clip(im*(1-a[...,3:]/255)+a[...,:3],0,255).astype(np.uint8)
def P_(im,L,sh=(16,18),op=.22): f=im.astype(np.float32); put(f,L,sh=sh,op=op,rim=False); return f.clip(0,255).astype(np.uint8)
def galva2(f,k=2):                                             # galva dvigubu dydžiu, viršeliui
    ZND[0]=f=='v3_09'; r=headm(bgcut(lenta.face(f))); ZND[0]=0
    if f!='v3_09': m_=jay_fig.poly_mask(r.shape[:2],[[(x*KSR,y*KSR) for x,y in [(169,462),(206,541),(206,600),(60,600),(60,498),(116,498),(140,492),(152,487),(160,479)]]]); r[...,3]=np.where(m_>127,0,r[...,3])            # apykaklės likutis po garbanomis
    r=cv2.resize(r,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); r[...,3]=cv2.GaussianBlur(cv2.erode(r[...,3],cv2.getStructuringElement(2,(7,7))),(0,0),.9); return r      # be šviesaus apvado
def snairuoja(i=62,k=2):                                       # akys iš Tomo Gemini klipo
    r=galva2('v1_02',k); H0,_=judesys(i); K2=np.diag([k,k,1.]); M=K2@np.linalg.inv(H0@G0); h,w=r.shape[:2]; g=cv2.warpAffine(V5[i],M[:2],(w,h),flags=cv2.INTER_CUBIC).astype(np.float32)
    b=(int(270*KSR*k),int(300*KSR*k),int(470*KSR*k),int(500*KSR*k)); g+=np.median(r[b[2]:b[3],b[0]:b[1],:3].reshape(-1,3),0)-np.median(g[b[2]:b[3],b[0]:b[1]].reshape(-1,3),0)
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32(np.array(FP)*KSR*k)],255); m=cv2.GaussianBlur(m,(0,0),2.5).astype(np.float32)[...,None]/255; r[...,:3]=(r[...,:3]*(1-m)+g*m).clip(0,255); return r
def jay_(r,z,cx,chin,rot=0,k=2):
    B=warp(jay_fig.body(),.557*1.04*z,cx,chin,ax=830*jay_fig.KL/1728,ay=905*jay_fig.KL/2304)[0]; q=r.shape[1]/k; H=warp(r,150/(168*KSR/1.051)*z/k,cx,chin,ax=288*KSR/q,ay=537*KSR/(r.shape[0]/k),rot=rot)[0]; return merge(B,H)
def vanduo(tx,ty,y1,z=1.6):
    def g(c):
        ST=((8,14,13),(-4,-26,9),(-14,-68,11),(-24,-112,7),(18,52,8),(28,96,8))
        for q in (0,1):
            for a,b,w in ST: x0,x1=tx+a*z,tx+b*z; cv(c,[(x0,ty),(x0+6,ty+80),(x1-4,ty+(y1-ty)*.55),(x1,y1)],(w+(8 if q==0 else 0))*z*.8,INK if q==0 else '#7cc4e8')
        for dx,a_ in ((-150,-58),(-112,-30),(-66,-12),(-20,14),(26,34),(70,56)):
            c.save(); c.translate(tx+dx*z,y1+18); c.rotate(math.radians(a_)); c.scale(z,z); path(c,[(-9,0),((-7,-26),(-3,-44),(0,-62)),((5,-42),(9,-24),(9,0)),((4,5),(-4,5),(-9,0))],'#7cc4e8',4); c.restore()
    return layer(g)
def zaibas(c,x,y,rot,z):
    c.save(); c.translate(x,y); c.rotate(math.radians(rot)); c.scale(z,z); poly(c,[(-14,-60),(22,-60),(6,-14),(34,-14),(-18,66),(-4,8),(-32,8)],'#ffd23f',7); c.restore()
def A():
    im=wall((74,48,150)); z=2.40; im=P_(im,jay_(galva2('v3_09'),z,565,1742)); im=P_(im,warp(G('mic_c'),1.34,196,2230)[0]); return title(im,[('YOU',540,420,210),('CHEW!',540,606,210)])

def pultas(k=.56):                                             # pultas su mažesniu mygtuku ant spyruoklės
    r=cv2.imread('g/pop.png',-1).astype(np.float32); sp=r.copy(); m=jay_fig.poly_mask(r.shape[:2],[[(396,0),(661,0),(661,150),(584,150),(562,250),(556,330),(536,366),(424,360),(408,320),(414,250),(424,140),(396,110)]]).astype(np.float32); sp[...,3]*=m/255
    b=r.copy(); b[:229,374:]=0; deck=np.median(r[236:250,370:392,:3].reshape(-1,3),0); f=jay_fig.poly_mask(r.shape[:2],[[(372,232),(600,232),(622,330),(625,398),(360,398)]])>127; b[f]=[*deck,255]
    s_=pc.ImageSurface(pc.FORMAT_ARGB32,661,483); c=pc.Context(s_); ink=(.20,.12,.10)
    c.move_to(377,229); c.line_to(612,229); c.set_source_rgb(*ink); c.set_line_width(8); c.stroke()
    for rx,ry,col in ((113,62,(.55,.57,.60)),(92,48,(.10,.14,.24))): c.save(); c.translate(484,327); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(7); c.stroke()
    s_.flush(); o=np.ndarray((483,661,4),np.uint8,bytearray(s_.get_data())).astype(np.float32); a=o[...,3:]/255; b[...,:3]=b[...,:3]*(1-a)+o[...,:3]; b[...,3]=np.maximum(b[...,3],o[...,3])
    q=sp.copy(); q[...,:3]*=q[...,3:]/255; M=np.float32([[k,0,484-482*k],[0,k,346-350*k]]); q=cv2.warpAffine(q,M,(661,483),flags=cv2.INTER_AREA); a=q[...,3:]/255; al=b[...,3:]/255; oa=a+al*(1-a); b[...,:3]=np.where(oa>0,(q[...,:3]+b[...,:3]*al*(1-a))/np.maximum(oa,1e-3),0); b[...,3]=oa[...,0]*255
    return b.clip(0,255).astype(np.uint8)
def srove(tx,ty,y1,Z=1.):                                           # trys storos srovės ir purslas
    X0,Y1=tx,y1; ty=(ty-y1)/Z; tx=0; y1=0
    def g(c):
        c.translate(X0,Y1); c.scale(Z,Z); BL='#58c4f2'; LT='#c9efff'
        S=[(tx-24,tx-62,34),(tx+4,tx+6,38),(tx+30,tx+74,34)]
        c.save(); c.translate(tx+4,y1+8); path(c,[(-150,4),((-120,-34),(-70,-14),(-52,-40)),((-30,-10),(-16,-52),(4,-20)),((24,-54),(40,-10),(62,-42)),((76,-12),(124,-34),(150,6)),((110,40),(-110,40),(-150,4))],BL,9); c.restore()
        for q in (0,1,2):
            for x0,x1,w in S: cv(c,[(x0,ty),(x0+(x1-x0)*.15,ty+80),(x1,ty+(y1-ty)*.55),(x1,y1)] if q<2 else [(x0-6,ty+30),(x0-6+(x1-x0)*.2,ty+90),(x1-7,ty+(y1-ty)*.5),(x1-7,y1-70)],w+16 if q==0 else w if q==1 else 7,INK if q==0 else BL if q==1 else LT)
        c.save(); c.translate(tx+4,y1+12); path(c,[(-112,2),((-70,-22),(-40,-6),(0,-16)),((40,-6),(70,-22),(112,2)),((70,22),(-70,22),(-112,2))],LT,0.01); c.restore()
        for dx,dy,a_,z in ((-176,-34,-60,1.5),(-128,-92,-34,1.3),(140,-70,34,1.3),(186,-36,60,1.5)): c.save(); c.translate(tx+dx,y1+dy); c.rotate(math.radians(a_)); c.scale(z,z); path(c,[(-13,0),((-11,-16),(-3,-26),(0,-40)),((3,-26),(11,-16),(13,0)),((10,16),(-10,16),(-13,0))],BL,5); c.restore()
    return layer(g)
def kunas(k=3):                                                # Tomo Gemini lapas „stovi“: Jay pats laiko laistytuvą už rankenos
    a=I['stovi'][300:800,270:660]; b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); lab=cv2.cvtColor(cv2.GaussianBlur(b,(0,0),1.2),cv2.COLOR_BGR2LAB).astype(int); bg=np.median(lab[:40*k,330*k:].reshape(-1,3),0); D=np.abs(lab-bg).max(2); ok=(D<40).astype(np.uint8)      # iki pat kontūro vidurio
    n,l,st,_=cv2.connectedComponentsWithStats((D<12).astype(np.uint8),connectivity=4); keep=np.zeros(ok.shape,np.uint8)
    for q in range(1,n):
        x,y,w,h,ar=st[q]
        if ar>500 and (x==0 or y==0 or x+w==ok.shape[1] or y+h==ok.shape[0] or y>296*k): keep[l==q]=1
    fon=cv2.dilate(keep,np.ones((3,3),np.uint8),iterations=7)&ok; m=np.where(fon>0,0,255).astype(np.uint8)
    p=jay_fig.poly_mask(m.shape,[[((x-270)*k,(y-300)*k) for x,y in [(270,353),(384,353),(398,350),(418,360),(436,378),(530,384),(552,392),(570,410),(605,470),(641,478),(641,560),(585,620),(585,800),(270,800)]]]); m=cv2.min(m,p)
    n,l,st,_=cv2.connectedComponentsWithStats((m>127).astype(np.uint8)); m[l!=1+int(np.argmax(st[1:,4]))]=0
    m=cv2.GaussianBlur(m,(0,0),2.2).astype(np.float32); m=np.clip((m-128)*2.2+100,0,255); return np.dstack([b,m.astype(np.uint8)])
def B(X=412,CH=1192,s=1.88,z=1.24):
    im=wall((66,150,236),dark=.24).astype(np.float32); yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); im*=(1-.24*np.exp(-(((xx-540)/560)**2+((yy-430)/250)**2)**1.4))[...,None]; im=im.clip(0,255).astype(np.uint8)
    b=kunas(); KB=warp(b,s/3,X,CH,ax=(450-270)*3/b.shape[1],ay=(373-300)*3/b.shape[0])[0]; r=galva2('3+AA'); q=r.shape[1]/2; H=warp(r,150/(168*KSR/1.051)*z/2,X+4,CH+4,ax=288*KSR/q,ay=537*KSR/(r.shape[0]/2),rot=2)[0]; sm=layer(lambda c:ln(c,[(X-99*z/1.3,CH+5),(X+106*z/1.3,CH+11)],10)); im=P_(im,merge(merge(KB,sm),H))
    im=P_(im,layer(lambda c:poly(c,[(-30,1730),(1110,1730),(1110,1960),(-30,1960)],'#7a4a2e',10)),sh=None); im=P_(im,layer(lambda c:ln(c,[(-30,1776),(1110,1776)],6)),sh=None); im=P_(im,warp(pultas(),.97,806,1812)[0])
    tx,ty=X+(631-450)*s,CH+(520-373)*s; f=im.astype(np.float32); put(f,srove(tx+6,ty+6,1660,.86),sh=None,rim=False); im=f.clip(0,255).astype(np.uint8)
    rm=np.zeros((H_,W_),np.uint8); cv2.ellipse(rm,(int(X+(614-450)*s),int(CH+(516-373)*s)),(int(24*s),int(32*s)),0,0,360,255,-1); K2=KB.copy(); K2[...,3]=cv2.min(K2[...,3],rm); K2[...,:3][rm==0]=0; im=P_(im,K2,sh=None)
    f=im.astype(np.float32); put(f,layer(lambda c:(zaibas(c,1000,1322,26,1.7),zaibas(c,872,1330,-24,1.3))),sh=None,rim=False); return title(f.clip(0,255).astype(np.uint8),[('MOSTLY',540,420,200),('ON AIR.',540,604,200)])
def checks(n,im):                                             # pilnas dydis, zonos, 120x213, tinklelio kirpimas
    o=np.full((960,1770,3),245,np.uint8); o[:,:540]=cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA); v=im.copy(); cv2.rectangle(v,(0,0),(1080,240),(255,0,255),-1); cv2.rectangle(v,(0,1670),(1080,1920),(0,0,255),-1); cv2.rectangle(v,(940,760),(1080,1670),(0,140,255),-1); o[:,560:1100]=cv2.resize(cv2.addWeighted(v,.3,im,.7,0),(540,960),interpolation=cv2.INTER_AREA)
    f=cv2.resize(im,(120,213),interpolation=cv2.INTER_AREA); o[20:233,1120:1240]=f; o[20:20+426,1260:1500]=cv2.resize(f,(240,426),interpolation=cv2.INTER_NEAREST); o[460:940,1120:1480]=cv2.resize(im[240:1680],(360,480),interpolation=cv2.INTER_AREA); cv2.imwrite(f'virselis/DJ_Jay_virselis_{n}_patikra.png',o[:,:1520])
if __name__=='__main__':
    im=B(); cv2.imwrite('virselis/DJ_Jay_virselis_B_v3.png',im); checks('B_v3',im); a=cv2.imread('virselis/DJ_Jay_virselis_B_v3.png'); g=lambda x:cv2.resize(x[240:1680],(360,480),interpolation=cv2.INTER_AREA); t=lambda x:cv2.resize(x,(120,213),interpolation=cv2.INTER_AREA)
    o=np.full((480,1010,3),245,np.uint8); o[:,:360]=g(a); o[:,500:860]=g(im); o[:213,370:490]=t(a); o[:213,870:990]=t(im); cv2.imwrite('virselis/DJ_Jay_virselis_B_v2_v3.png',o)
