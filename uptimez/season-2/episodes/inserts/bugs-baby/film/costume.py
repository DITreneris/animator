import paths
exec(open(BB+'green.py').read())
from scipy import ndimage as N
PAD=170; CURL=ung(NY[331:331+88,554+200:554+285])
def smooth(m,z=4.): return np.clip((cv2.GaussianBlur(m.astype(np.float32),(0,0),z)-.5)*2.4+.5,0,1)
def star(style='A',face=77,shades=True,legs=True):
    l=low(); a=np.array(l).astype(int); h,w=a.shape[:2]; yy,xx=np.mgrid[:h,:w]
    lav=(a[...,2]-a[...,0]>8)&(a[...,0]>165)&(a[...,2]<235)&(((xx<100)&(yy>120))|((xx>193)&(yy<115))|((xx>150)&(yy<118)&(yy>85)&(xx>172))); l2=np.array(l); l2[lav,3]=0; u_=faced(Image.fromarray(l2),face); A=np.array(u_).astype(np.float32); hh,ww=A.shape[:2]; Y_,X_=np.mgrid[:hh,:ww]
    al=smooth(A[...,3]>127,3.5); R_,G_,B_=A[...,0],A[...,1],A[...,2]
    sat=al>.5; lum=(R_+G_+B_)/3
    skin=(R_-B_>38)&(R_>150)&(Y_>560); micr=cv2.fillPoly(np.zeros((hh,ww),np.uint8),[np.int32([(330,420),(420,350),(510,420),(505,520),(400,640),(290,745),(225,705),(300,560)])],1)>0
    left=X_<452; right=X_>640; white=(lum>212)&(abs(R_-B_)<30)
    navy=(B_-R_>18)&(lum<110)&(Y_>380)
    sleeve=white&((left&(Y_>560)&(X_<390))|(right&(Y_>470)))
    coat=((navy&(Y_<1182))|sleeve)&sat&~(micr&~(navy|sleeve)); coat=cv2.morphologyEx(coat.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((29,29),np.uint8))>0
    cab=(X_<322)&(Y_>850); al[cab]=0; coat&=~cab; coat|=(X_>405)&(X_<463)&(Y_>545)&(Y_<1180)&sat; coat|=(X_>640)&(X_<700)&(Y_>560)&(Y_<1180)&sat
    if style!='A': coat=cv2.GaussianBlur(cv2.morphologyEx(coat.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((61,61),np.uint8)).astype(np.float32),(0,0),9)>.5
    shirt=(X_>440)&(X_<642)&(Y_>560)&(Y_<1140)&~((X_<462)&(Y_<1140))&~(X_>622); coat&=~shirt
    n,lab,st,_x=cv2.connectedComponentsWithStats(coat.astype(np.uint8)); coat=np.isin(lab,[i for i in range(1,n) if st[i,4]>5000])
    pad=lambda m,v=0:np.pad(m,((PAD,1900-PAD-hh),(120,120))+(((0,0),) if m.ndim==3 else ()),constant_values=v)
    Hh,Wd=1900,ww+240; ox=120; OUT=np.zeros((Hh,Wd,4),np.float32)
    def over(rgb,m): m=m[...,None]; OUT[...,:3]=OUT[...,:3]*(1-m)+np.asarray(rgb,np.float32)*m; OUT[...,3:]=OUT[...,3:]*(1-m)+255*m
    INKc=np.array(kit.INK)*255; hem=1180+PAD
    TR={'A':(38,36,46),'B':(46,52,78),'C':(244,241,232)}[style]; SH={'A':(248,248,244),'B':(38,30,30),'C':(214,168,60)}[style]
    if legs:
        q=np.array(LEGS.resize((int(LEGS.width*1.74),int(LEGS.height*1.74)),Image.LANCZOS)).astype(np.float32); t=(q[...,0]-q[...,2]>25)&(q[...,0]>150); s_=(q[...,0]>70)&(q[...,0]<140)&(q[...,0]-q[...,2]>25); q[t,:3]=TR; q[s_,:3]=SH
        x0=int(ox+555-206*1.74); y0=hem-4; reg=np.zeros((Hh,Wd),np.float32); rgb=np.zeros((Hh,Wd,3),np.float32); reg[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q[...,3]/255; rgb[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q[...,:3]; over(rgb,reg)
        al[1186:]=0
    over(pad(A[...,:3]),pad(al.astype(np.float32)))
    # ---- the coat
    C=pad(coat.astype(np.uint8))>0; rng=np.random.default_rng(5); dist=N.distance_transform_edt(~C); ns=cv2.resize(rng.random((Hh//(16 if style=='A' else 60),Wd//(16 if style=='A' else 60))).astype(np.float32),(Wd,Hh),interpolation=cv2.INTER_CUBIC)
    grow=dist<(10+44*ns if style=='A' else 9); front=pad((shirt|(Y_<470)).astype(np.uint8))>0; keepn=cv2.morphologyEx(((navy|white)&micr).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))>0; hand=pad(((skin&((X_<560)|(X_>850)))|(micr&~keepn)).astype(np.uint8))>0; hand=(cv2.dilate(hand.astype(np.uint8),np.ones((11,11),np.uint8))>0)&~pad(keepn.astype(np.uint8)).astype(bool)
    grow&=~(pad(shirt.astype(np.uint8))>0); grow[:PAD+(455 if style=='A' else 470)]=False; hand2=hand&(pad(al.astype(np.float32))>.4); face_=pad(((Y_<505)&(((X_-548)/262.)**2+((Y_-270)/238.)**2<1)).astype(np.uint8))>0; grow&=~face_
    ed=cv2.dilate(grow.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)))>0; ed&=~face_&~(pad(shirt.astype(np.uint8))>0)|grow; over(np.broadcast_to(INKc,(Hh,Wd,3)),smooth(ed,3))
    base={'A':(222,160,82),'B':(44,42,52),'C':(250,247,238)}[style]; tex=np.zeros((Hh,Wd,3),np.float32)+np.array(base,np.float32); 
    yP,xP=np.mgrid[:Hh,:Wd]
    if style=='A':
        for _i in range(330):
            x,y=rng.integers(0,Wd),rng.integers(PAD+430,hem+60); r=rng.integers(13,25); cv2.ellipse(tex,(int(x),int(y)),(int(r),int(r*.7)),int(rng.integers(0,180)),0,360,(74,42,26),-1); cv2.ellipse(tex,(int(x),int(y)),(int(r*.45),int(r*.3)),0,0,360,(176,108,48),-1)
        tex*= (1-.10*(ns>.62))[...,None]
    else:
        tex*=(1-.16*((xP-ox)%520>400)*(style=='C')*.5)[...,None]
    over(tex,smooth(grow,3))
    # fold lines: the sleeves apart from the body
    S0=cairo.ImageSurface(cairo.FORMAT_ARGB32,Wd,Hh); c=cairo.Context(S0); c.set_line_cap(1); c.set_source_rgb(*kit.INK); c.set_line_width(12)
    P=lambda x,y:(x+ox,y+PAD)
    c.move_to(*P(752,560)); c.curve_to(*P(770,640),*P(775,740),*P(790,790)); c.stroke(); c.move_to(*P(372,720)); c.curve_to(*P(345,790),*P(335,820),*P(325,850)); c.stroke()
    if style=='B':
        c.set_source_rgb(.80,.82,.86); c.set_line_width(9); c.move_to(*P(446,610)); c.line_to(*P(432,1160)); c.move_to(*P(640,610)); c.line_to(*P(654,1160)); c.stroke()
        for x,y in((400,640),(385,700),(680,640),(700,700),(715,760),(372,760)): c.arc(*P(x,y),9,0,7); c.fill()
        c.set_line_width(7); c.move_to(*P(690,900)); c.line_to(*P(760,870)); c.move_to(*P(330,880)); c.line_to(*P(400,910)); c.stroke()
    if style=='C':
        for i in range(9):
            for x0,x1 in((425-i*3,390-i*3),(662+i*3,700+i*3)):
                for j,x in enumerate((x0,x1)): c.arc(*P(x,610+i*62+j*30),9,0,7); c.set_source_rgb(.93,.70,.20); c.fill()
        c.set_source_rgb(.93,.70,.20); c.set_line_width(16); c.move_to(*P(300,1168)); c.line_to(*P(442,1172)); c.move_to(*P(645,1172)); c.line_to(*P(800,1168)); c.stroke()
    S0.flush(); q=np.ndarray((Hh,Wd,4),np.uint8,S0.get_data()).astype(np.float32); m=q[...,3]/255; rgb=q[...,[2,1,0]]/np.maximum(m,1e-3)[...,None]; gg=grow.astype(np.float32); over(rgb,m*gg)
    over(pad(A[...,:3]),smooth(hand2,3)*pad(al.astype(np.float32)))
    S1=np.ascontiguousarray(np.dstack([OUT[...,2::-1]*(OUT[...,3:]/255),OUT[...,3:]]).clip(0,255).astype(np.uint8)); S=cairo.ImageSurface.create_for_data(S1,cairo.FORMAT_ARGB32,Wd,Hh); c=cairo.Context(S); c.translate(ox,PAD)
    c.move_to(425,22); c.curve_to(490,-22,600,-26,672,14); c.line_to(672,40); c.line_to(425,44); c.close_path(); c.set_source_rgb(*(np.array(low().getpixel((150,8))[:3])/255.)); c.fill(); c.move_to(425,18); c.curve_to(490,-24,600,-28,672,12); c.set_source_rgb(*kit.INK); c.set_line_width(13); c.set_line_cap(1); c.stroke()
    k=1.74; q=CURL.resize((int(CURL.width*k),int(CURL.height*k)),Image.LANCZOS); s,_3=srf(q); c.set_source_surface(s,520,-160); c.paint()
    if legs: c.move_to(236,742); c.curve_to(250,1000,-40,1380,150,1660); c.set_source_rgb(*kit.INK); c.set_line_width(11); c.stroke()
    for i in range(2): chain(c,548,740+i*48,2.35+i*.35)
    c.arc(548,985,62,0,7); c.set_source_rgb(.96,.76,.26); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(11); c.stroke(); SC.text(c,'U',548,980,88,kit.INK)
    if shades: loc(c,549,276,2.55,BL.shades_local)
    S.flush(); return S,S1
def layS(c,S,x,feet,k,flip=False): c.save(); c.translate(x,feet); c.scale(-k if flip else k,k); c.set_source_surface(S[0],-(555+120),-(1662+PAD)); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
