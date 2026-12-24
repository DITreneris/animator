"""PAYDAY POV, moving draft, no sound: pov_film.py <look_seated> <faces dir> tiles t.. | part i n scale"""
import sys;A=sys.argv[3:];sys.argv=['x','film',sys.argv[1],sys.argv[2]]
from pov_board import *
import pov_board as P
import subprocess as sp
E_=lambda u:u*u*(3-2*u)
def rmp(t,a,b):return E_(min(1,max(0,(t-a)/(b-a))))
def fast(t,a,b):u=min(1,max(0,(t-a)/(b-a)));return u*u                       # a door that slams
FPS=30
# ---- the time table
DC1,DC2,DO=1.45,1.63,1.80                                                    # Dad: caught 1.05, the doors slam, black, open again
D_END=3.15;I1=3.45;N=[(3.45,'nude'),(4.03,'wine'),(4.38,'black'),(4.73,'red')];PR1=5.15;R1=5.53;O2=6.07
LITT=6.72;SEE=7.37;DEAD=7.62;BL=8.09;C_END=8.47;I2=8.75;PR2=9.09;R2=9.43;O3=9.87
STOP=11.19;DN_END=12.17;OUT_=12.44;CALL=12.82;OPEN=13.12;SBL=14.32;SAY=14.78;SBL2=15.52;SH=15.85;R3=16.17;TOT=16.70          # six bars of the song
GOLD_,LAMP_,BLUE_=(1,.80,.42),(1,.88,.62),(.52,.70,1)
sway=lambda t:math.sin(2*math.pi*t*7/TOT)
def dad(t):
    o=.34+.66*rmp(t,-.02,.26) if t<DC1 else 1-fast(t,DC1,DC2) if t<DO else rmp(t,DO,DO+.22) if t<D_END else 1-rmp(t,D_END,I1-.02)
    if t<DO-.09:
        us=t>=1.05;i=int(t*13)%16 if not us else 13;d=P.dad_counts(i,us)
    else:
        u=t-DO;d=P.dad_sips(u<.62 or u>1.0,2.55<=t<2.65,.10+.55*math.exp(-2.6*max(0,u))*math.cos(9*u),sway(t))
    return pov(0,max(0,o),275,1.31,21.,d,light=GOLD_)
CLX,DNX=P.CLX,298          # 24 Dec: lamp and wheel out from under the apps' right-hand icons
def client(t):
    o=rmp(t,O2,O2+.24) if t<C_END else 1-rmp(t,C_END,I2-.02);ft=12.25+(t-LITT);on=t>=LITT and t<DEAD and not (DEAD-.17<=t<DEAD-.10)
    if t<SEE:
        return pov(1,o,CLX,1.31,ft,over=P.lamp_on if on else (lambda k:(fill(k.c,OX,OY,OW,OH,(.05,.07,.18),.26),P.under(k))),light=LAMP_ if on else BLUE_,amt=1. if on else .38)
    if t<DEAD+.09:                                                           # his eyes come to us; the smile has not heard yet
        def d(c,_t):
            kh,F2.client_head=F2.client_head,lambda c_,f_,l_:kh(c_,'warm' ,(0,0));c2=F2.client2;F2.client2=lambda c_,ph:c2(c_,'lit' if on else 'arrive')
            try:FM.client5(c,14.)
            finally:F2.client_head,F2.client2=kh,c2
        return pov(1,o,CLX,1.31,14.,d,over=P.lamp_on if on else P.lamp_off,light=LAMP_ if on else BLUE_,amt=1. if on else .10)
    return pov(1,o,CLX,1.31,14.,P.client_stop,lambda k:P.lamp_off(k,BL<=t<BL+.10),light=BLUE_,amt=.10)
def don(t):
    o=rmp(t,O3,O3+.24) if t<DN_END else 1-rmp(t,DN_END,OUT_-.02);u=t-STOP
    if u<0:
        def push(c,_t):                                                      # the last third of a second he still pushes, but his eyes are already on us
            f0=M.face
            if u>-.36:M.face=lambda q:(117,'full')
            try:FM.basement5(c,3.98+u)
            finally:M.face=f0
        return pov(2,o,DNX,1.31,3.98+u,push,light=BLUE_,amt=.80)
    w=max(0,1-u/1.5);ang=-(16*u-16*u*u/3.0) if u<1.5 else -12.
    def d(c,_t):
        ck,by,so=FM.crank,FM.body,M.soot;FM.crank=lambda T:ck(T)+ang;M.soot=lambda*a,**k:None
        def body2(*a,**k):
            f0=M.face
            cc=a[0];cc.save();cc.translate(262,FLOOR[2]);cc.rotate(-.15*math.exp(-7.5*u)*math.cos(19*u));cc.translate(-262,-FLOOR[2])          # he rocks back off the wheel, the press does not
            try:return by(*a,**k)
            finally:M.face=f0;cc.restore()
        FM.body=body2;j=-.15*math.exp(-7.5*u)*math.cos(19*u);fl=FLOOR[2];c.save()
        try:FM.don5(c,24.6)
        finally:FM.crank,FM.body,M.soot=ck,by,so;c.restore()
    def arcs(k):
        if w<.12:return
        c=k.c;x,y=427-(DNX-276)*1.31,556
        for r_,a in((74,.3),(74,2.4),(74,4.5),(88,1.2)):
            for col,q in((INK,7*w+1),((1,1,1),4*w)):c.set_source_rgb(*col);c.set_line_width(q);c.set_line_cap(1);c.new_path();c.arc(x,y,r_,a+ang*.7,a+ang*.7+.75*w);c.stroke()
        c.set_line_cap(0)
    return pov(2,o,DNX,1.31,24.6,d,arcs,light=BLUE_,amt=.80)
def near(t,a,b,p,q):u=rmp(t,a,b);return tuple(m+(n-m)*u for m,n in zip(p,q))
OFF,HOV,PRS=(-90,190,-.08),(0,0,0),(-7,-42,0)
def ins1(t):
    n=[v for a,v in N if t>=a][-1];red=t>=N[3][0]
    if t<PR1-.09:
        at=near(t,I1-.04,I1+.22,OFF,HOV)
        for a,_ in N[1:]:
            v=t-a
            if 0<=v<.14:at=(0,5*math.sin(math.pi*v/.14),0)                   # a small tap of the finger with every change
    elif t<PR1+.16:at=near(t,PR1-.09,PR1,HOV,PRS)
    else:at=near(t,PR1+.16,PR1+.42,PRS,OFF)
    return P.insert(1,'press' if t>=PR1 else 'hover',0,n,at,PR1<=t<PR1+.16,0)
def ins2(t):
    at=near(t,I2-.06,PR2,OFF,PRS) if t<PR2+.14 else near(t,PR2+.14,PR2+.40,PRS,OFF);return P.insert(2,'press' if t>=PR2 else 'hover',1,'red',at,PR2<=t<PR2+.14,1)
def ride(t,a,b,p,q,up=False):
    u=(t-a)/(b-a);j=.8*math.sin(t*70)*math.sin(math.pi*u);s=pov(1,0,276,1.31,14.,lit=q if u>.55 else p,glow=(1-1.5*u+.25) if not up else (1.5*u-.25),light=BLUE_,amt=.1);return s
def outs(t):
    d=False
    if t<OPEN+.02:d=352*(1-rmp(t,OUT_-.02,CALL-.10)) if t<CALL else 412*fast(t,CALL+.16,OPEN);d=d if d else .01
    o=0 if t<OPEN else .13*rmp(t,OPEN,OPEN+.20)+.87*rmp(t,OPEN+.52,OPEN+.98) if t<SH else 1-rmp(t,SH,R3-.02)
    f=315
    if SBL<=t<SBL+.14:f=319
    v=t-SAY
    if 0<=v<.60:f=316 if v<.12 or .22<=v<.35 else 317 if v<.48 else 316 if v<.53 else 315          # go-ing up, then the p shuts it
    if SBL2<=t<SBL2+.13:f=319
    s=P.outside(max(0,o),f,d,call=t>=CALL,gold=1.)
    if -.03<=v<.86:
        c=cairo.Context(s);c.scale(P.SCL[0],P.SCL[0]);FM.ew_bubble(Ctx(c,0),305,772,196,58,(305,697)) if 0 else bub(c,rmp(v,-.03,.08))
    return s
def bub(c,q):
    c.save();c.translate(-P.SHIFT,0);c.translate(305,690);c.scale(q,q);c.translate(-305,-690);x0,y0,w,h,r_=204,661,202,57,20          # above the feed's caption (y 1440)
    c.new_path();c.arc(x0+r_,y0+r_,r_,math.pi,1.5*math.pi);c.line_to(292,y0);c.line_to(304,y0-17);c.line_to(318,y0);c.arc(x0+w-r_,y0+r_,r_,-.5*math.pi,0);c.arc(x0+w-r_,y0+h-r_,r_,0,.5*math.pi);c.arc(x0+r_,y0+h-r_,r_,.5*math.pi,math.pi);c.close_path()
    c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(3);c.stroke();txt(c,'Going up.',305,700,31);c.restore()
def shot(t):
    if t<I1:return dad(t)
    if t<R1:return ins1(t)
    if t<O2:return ride(t,R1,O2,0,1)
    if t<I2:return client(t)
    if t<R2:return ins2(t)
    if t<O3:return ride(t,R2,O3,1,2)
    if t<OUT_:return don(t)
    if t<R3:return outs(t)
    if t<TOT-.10:return ride(t,R3,TOT-.10,2,0,True)
    return pov(0,.34*rmp(t,TOT-.10,TOT)*.8,275,1.31,21.,P.dad_counts(0),light=GOLD_)
if __name__=='__main__':
    if A[0]=='part':
        i,n,sc=int(A[1]),int(A[2]),int(A[3]);P.SCL[0]=sc;F_=round(TOT*FPS);a,b=F_*i//n,F_*(i+1)//n
        p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{540*sc}x{960*sc}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',PTH.OUT+f'/povf{i}.mp4'],stdin=sp.PIPE)
        for f in range(a,b):s=shot(f/FPS);s.flush();p.stdin.write(bytes(s.get_data()))
        p.stdin.close();p.wait()
    else:
        P.SCL[0]=1;ts=[float(x) for x in A[1:]];I=Image.new('RGB',(10*244,((len(ts)+9)//10)*436))
        for i,t in enumerate(ts):s=shot(t);s.flush();a=np.ndarray((960,540,4),np.uint8,s.get_data())[...,2::-1].copy();I.paste(Image.fromarray(a).resize((240,427),Image.LANCZOS),(i%10*244,i//10*436))
        I.save(PTH.OUT+'/povt.png')
