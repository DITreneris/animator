"""Heist 1 "We're Closed" board v2 (15 s, first person; Tomas 14:17, his hands 14:43). bash fetch.sh; python3 we_closed_board_v2.py"""
import we_closed_stills_v1 as A, cv2, cairo, numpy as np, math
from we_closed_stills_v1 import W,H,K,OUT,GOLD,INK,surf,over,paste,rr,fs
HF=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/../filipe/filipe_rankos_8.png"; SKIN=np.array([119,178,244.])                  # Filipe's own skin, BGR
BOX=dict(openL=(50,26,348,502),openR=(420,26,716,502),gripL=(762,50,1110,502),gripR=(1192,50,1536,502),fistL=(790,588,1104,1012),fistR=(1198,588,1514,1012))
_im=cv2.imread(HF,-1)
def hand(n):
    x0,y0,x1,y1=BOX[n]; f=_im[y0:y1,x0:x1].astype(np.float32); al=f[...,3]; f=f[...,:3]                          # the file carries its own alpha
    n_,l,st,_=cv2.connectedComponentsWithStats((al>40).astype(np.uint8)); keep=cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((5,5))); al=al*keep
    return np.dstack([tan(f,(224,170,133)),al])
def tan(f,base):
    """any library skin to Filipe's: shade kept"""
    b=np.array(base[::-1],float); skin=(f[...,2]>f[...,0]+38)&(f[...,2]>120); return np.where(skin[...,None],np.clip(f/b*SKIN,0,255),f)
_ph=A.pickhand
def _pick():
    o=_ph(); o[...,:3]=tan(o[...,:3],(210,160,130)); return o
A.pickhand=_pick
def arm(im,n,x,y,s,rot=0):
    """the hand with its sleeve; below the drawing the sleeve runs on to the frame's edge on its own two lines"""
    p=hand(n); p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC).clip(0,255); h,w=p.shape[:2]; r=np.where(p[h-int(12*s),:,3]>128)[0]; r2=np.where(p[h-int(70*s),:,3]>128)[0]; d=58*s
    yb=y+h-6*s; L=x+r[0]; R=x+r[-1]; kl=(r[0]-r2[0])/d; kr=(r[-1]-r2[-1])/d
    if yb<H:
        q,c=surf(); lw=10*s; e=H+20-yb+14*s; t=yb-14*s; c.move_to(L+lw/2,t); c.line_to(L+lw/2+kl*e,t+e); c.line_to(R-lw/2+kr*e,t+e); c.line_to(R-lw/2,t); c.close_path(); v=p[h-int(30*s),(r[0]+r[-1])//2]; c.set_source_rgb(v[2]/255,v[1]/255,v[0]/255); c.fill()
        c.set_source_rgb(36/255,26/255,20/255); c.set_line_width(lw)
        for X,k in ((L+lw/2,kl),(R-lw/2,kr)): c.move_to(X,t); c.line_to(X+k*e,t+e); c.stroke()
        im=over(im,q)
    return paste(im,p,int(x),int(y))
def tool(im,x,y,ang,L=230):
    s,c=surf(); c.translate(x,y); c.rotate(ang); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(17); c.move_to(-L*.5,0); c.line_to(0,0); c.stroke(); c.set_source_rgb(.74,.76,.78); c.set_line_width(8); c.move_to(-L*.5,0); c.line_to(0,0); c.stroke(); rr(c,0,-17,L*.55,34,12); fs(c,(.66,.69,.72),8); return over(im,s)
def closed_sign(im,x,y,k,word="CLOSED",a=0):
    s,c=surf(); c.translate(x,y); c.rotate(a); c.scale(k,k); c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(-80,-40); c.line_to(0,-100); c.line_to(80,-40); c.stroke(); rr(c,-140,-44,280,92,12); fs(c,(.96,.93,.86),7)
    c.select_font_face("Lilita One"); c.set_font_size(68); e=c.text_extents(word); c.move_to(-e.width/2-e.x_bearing,25); c.set_source_rgb(.72,.08,.12); c.show_text(word); return over(im,s)
def club_far():
    im=cv2.resize(cv2.imread(K+"r2.png"),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); s,c=surf()
    c.arc(540,640,82,0,7); fs(c,(.13,.05,.06),8); c.save(); c.translate(540,640); c.scale(2.75,2.75); A.lion(c); c.restore(); return closed_sign(over(im,s),540,1060,1.15,a=.05)
def near(im,cx=505,y0=430,w=700):
    x0=cx-w//2; return cv2.resize(np.clip(im,0,255).astype(np.uint8)[y0:y0+int(w*H/W),x0:x0+w],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
def opened(im):
    x0,x1,y0,y1=230,778,712,1420; L=im[y0:y1,x0:505].copy(); R=im[y0:y1,505:x1].copy(); lob=cv2.imread(K+"lob.png"); f=lob.shape[1]/540; t=lob[int(243*f):int(693*f),int(112*f):int(462*f)]
    g=np.clip(cv2.resize(t,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)*np.array([.72,1.10,1.38])+np.array([6,16,24.]),0,255); im=im.copy(); im[y0:y1,x0:x1]=g; k=84
    im[y0:y1,x0:x0+k]=cv2.resize(L,(k,y1-y0),interpolation=cv2.INTER_AREA)*.82; im[y0:y1,x1-k:x1]=cv2.resize(R,(k,y1-y0),interpolation=cv2.INTER_AREA)*.82
    for x in (x0+k,x1-k): im[y0:y1,x-3:x+4]=(24,22,28)
    return im
def fpv(t1,t2):
    im=np.zeros((H,W,3),np.float32); im[:]=(74,46,34); im=arm(im,"fistL",-10,1120,1.25); im=arm(im,"fistR",690,1330,1.25); s,c=surf(); c.select_font_face("Lilita One"); c.set_source_rgb(1,.93,.75)
    for y,t,z in ((520,"FPV",150),(660,t1,76),(760,t2,50)):
        c.select_font_face("Lilita One" if z>50 else "Inter"); c.set_font_size(z); e=c.text_extents(t); c.move_to(540-e.width/2-e.x_bearing,y); c.show_text(t)
    return over(im,s)
if __name__=="__main__":
    S={}; S[1]=A.pick(A.door()); S[2]=A.leaves(A.room(115,.80,540,1290),500); S[3]=a=A.room(172,1.25,540,1290)
    S[4]=tool(arm(arm(a,"openR",700,1300,1.3),"gripL",-60,1420,1.3),520,1180,.9)
    up=arm(arm(a,"openL",-24,1340,1.3),"openR",716,1300,1.3); lay=tool(up,470,1700,.12)
    S[5]=A.bub(up,"...Are you open?",(196,628),(270,748)); S[6]=A.bub(up,"No.",(24,318),(174,346))
    S[7]=fpv("POSUKIS","susiliejęs vaizdas"); S[8]=fpv("A KLIPAS","bėgam tamsia gatve"); S[9]=club_far(); S[10]=A.street("r7.png")
    op=near(A.street("r5.png",(385,1010,.95))); f=W/700; S[11]=A.pick(op,int((516-155)*f),int((1128-430)*f)); S[12]=arm(near(opened(A.street("r5.png"))),"gripR",560,1240,1.3)
    LAB=["0-1","1-2","2-3","3-3.6","3.6-4.8","4.8-6.1","6.1-6.8","6.8-9","9-10","10-12.3","12.3-13.3","13.3-15"]; T=[]
    for i,v in S.items():
        cv2.imwrite(OUT+"b%02d.png"%i,np.clip(v,0,255).astype(np.uint8)); t=cv2.resize(cv2.imread(OUT+"b%02d.png"%i),(400,711),interpolation=cv2.INTER_AREA); g=np.full((770,416,3),255,np.uint8); g[48:759,8:408]=t; cv2.putText(g,"%d   %s s"%(i,LAB[i-1]),(10,34),0,.85,(30,30,30),2,cv2.LINE_AA); T.append(g)
    cv2.imwrite(OUT+"Were_Closed_kadrai_v2.png",np.vstack([np.hstack(T[:6]),np.hstack(T[6:])]))
