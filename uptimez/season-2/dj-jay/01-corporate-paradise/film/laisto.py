# Pirma scena iš naujo: ranka tikrai laiko laistytuvą, viena vandens srovė pagal Tomo viršelį; iš Runway lieka tik mygtukas
s_=open('gagai.py').read(); exec(s_.split("G1=[g1(")[0]); exec("from bib import I\n"+s_.split("from bib import I\n")[1].split("seq=[")[0])
import rankagab as rg, math, random
import cairocffi as _c
GB=rg.gabalas(); S=2.42/rg.K; ROT=18
def can(dx=0,dy=0,rot=ROT):                                     # snapelio galas (TX,TY) + poslinkis
    g=GB[:,::-1]; h,w=g.shape[:2]; px,py=w-(622-rg.X0)*rg.K,(518-rg.Y0)*rg.K; M=cv2.getRotationMatrix2D((px,py),rot,S); M[0,2]+=TX+dx-px; M[1,2]+=TY+dy-py
    p=g.astype(np.float32); p[...,:3]*=p[...,3:]/255; q=cv2.warpAffine(p,M,(1080,1920),flags=cv2.INTER_AREA if S<.6 else cv2.INTER_LINEAR); return q
TX,TY=392,800; LX,LY=196,1318
def over(o,q,sh=(14,16),op=.20):
    if sh: a=cv2.warpAffine(q[...,3],np.float32([[1,0,sh[0]],[0,1,sh[1]]]),(1080,1920))[...,None]/255*op; o=o*(1-a)
    return o*(1-q[...,3:]/255)+q[...,:3]
def cl(fn):                                                     # cairo sluoksnis → premultiplied BGRA
    s=_c.ImageSurface(_c.FORMAT_ARGB32,1080,1920); c=_c.Context(s); fn(c); return np.frombuffer(s.get_data(),np.uint8).reshape(1920,1080,4).astype(np.float32)
hexc=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
D_,B_,L_,W_='#1f5f8f','#7ccdf0','#b9e8fb','#f2fcff'
OY=0
def mid(v): u=v; y0=TY+OY+16; return (TX-14-(TX-14-LX)*(1-max(0,1-u)**1.75), y0+(LY-y0)*(u**1.55))      # lankas: iš sietelio į šoną, tada žemyn
def wid(v): return 25+17*v
def vanduo(t,bala,L=1.):                                       # t – kadras; L – kiek srovės jau nukritę (0..1)
    ph=t/24
    def band(c,L):
        n=44; A=[];Bb=[]
        for i in range(n+1):
            v=L*i/n; x,y=mid(v); x2,y2=mid(min(1.02,v+.02)); a=math.atan2(y2-y,x2-x)+math.pi/2; w=wid(v); wb=3.2*math.sin(v*17-ph*22)*v; A.append((x+math.cos(a)*(w+wb),y+math.sin(a)*(w+wb))); Bb.append((x-math.cos(a)*(w-wb),y-math.sin(a)*(w-wb)))
        c.move_to(*A[0]); [c.line_to(*p) for p in A[1:]]
        if L<1:
            x,y=mid(L); c.curve_to(A[-1][0],y+44,Bb[-1][0],y+44,*Bb[-1])
        [c.line_to(*p) for p in Bb[::-1]]; c.close_path()
    def strand(c,off,v0,v1,w,col,L):
        v1=min(v1,L-.03); v0=max(.015,v0)
        if v1-v0<.03: return
        c.set_source_rgba(*hexc(col),1); N=14
        up=[];dn=[]
        for i in range(N+1):
            v=v0+(v1-v0)*i/N; x,y=mid(v); x2,y2=mid(min(1.02,v+.02)); a=math.atan2(y2-y,x2-x)+math.pi/2; o=off*wid(v); k=w*math.sin(math.pi*i/N)**.6; up.append((x+math.cos(a)*(o+k),y+math.sin(a)*(o+k))); dn.append((x+math.cos(a)*(o-k),y+math.sin(a)*(o-k)))
        c.move_to(*up[0]); [c.line_to(*p) for p in up[1:]+dn[::-1]]; c.close_path(); c.fill()
    def blob(c,cx,cy,rx,ry,k=0,seed=0):
        P=[]; 
        for i in range(36):
            a=i/36*2*math.pi; r=1+.07*math.sin(3*a+seed)+.05*math.sin(5*a-seed+k); P.append((cx+rx*r*math.cos(a),cy+ry*r*math.sin(a)))
        c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path()
    def fs(c,fill,w=6,st=D_):
        c.set_source_rgba(*hexc(fill),1); c.fill_preserve(); c.set_source_rgba(*hexc(st),1); c.set_line_width(w); c.set_line_join(_c.LINE_JOIN_ROUND); c.stroke()
    def lasas(c,x,y,r,a):
        c.save(); c.translate(x,y); c.rotate(a); c.move_to(0,-r*1.9); c.curve_to(r*.5,-r*.8,r,-r*.2,r,r*.3); c.arc(0,r*.3,r,0,math.pi); c.curve_to(-r,-r*.2,-r*.5,-r*.8,0,-r*1.9); c.close_path(); fs(c,L_,4.5); c.restore()
    def dr(c):
        hit=L>=1; bx=LX+14
        if bala>.02:
            rx,ry=70+92*bala,20+24*bala; blob(c,bx,LY+16,rx,ry,ph*5,1); fs(c,B_)
            blob(c,bx-4,LY+12,rx*.80,ry*.66,ph*5,1); c.set_source_rgba(*hexc(L_),1); c.fill()
            for k in range(2):                                 # ratilai bėga į šonus
                u=(ph*2.4+k/2)%1; c.save(); c.translate(bx-4,LY+14); c.scale(rx*(.28+.55*u),ry*(.28+.55*u)); c.arc(0,0,1,0,2*math.pi); c.restore(); c.set_source_rgba(*hexc(W_),.9*(1-u)); c.set_line_width(5); c.stroke()
        band(c,L); fs(c,B_)
        c.save(); band(c,L); c.clip()
        strand(c,.62,0,1.,8,'#4fb0de',L)
        for off,w,sp,le,co in ((-.42,9,1.7,.42,L_),(.12,7,2.1,.36,L_),(-.62,4,2.3,.30,W_),(-.08,4.5,1.9,.26,W_),(.40,3.5,2.6,.22,W_)):
            for k in range(3): u=(ph*sp+k/3+off)%1; strand(c,off,u*1.4-.4,u*1.4-.4+le,w,co,L)
        c.restore(); band(c,L); c.set_source_rgba(*hexc(D_),1); c.set_line_width(6); c.stroke()
        if hit:                                                # karūna: liežuviai šokinėja, lašai lekia lankais
            T=[(-92,-1.0,62),(-58,-.55,96),(-24,-.2,58),(22,.2,64),(56,.5,104),(94,.95,66)]
            c.move_to(bx-112,LY+14)
            for i,(x,a,h) in enumerate(T):
                h*=.78+.30*math.sin(ph*19+i*2.1); tx,ty=bx+x+math.sin(a)*h*.75,LY-math.cos(a)*h; c.curve_to(bx+x-12,LY+4,tx-15,ty+16,tx-7,ty+3); c.curve_to(tx-4,ty-7,tx+6,ty-6,tx+7,ty+4); c.curve_to(tx+10,ty+24,bx+x+8,LY-4,bx+x+(18 if i<5 else 20),LY+(2 if i<5 else 14))
            c.curve_to(bx+70,LY+36,bx-70,LY+36,bx-112,LY+14); c.close_path(); fs(c,L_)
            for i,x in enumerate((-60,-18,30,66)): c.save(); c.translate(bx+x,LY+10); c.scale(16,5); c.arc(0,0,1,0,2*math.pi); c.restore(); c.set_source_rgba(*hexc(W_),1); c.fill()
            for i in range(7):
                u=(ph*2.0+i*.37)%1; vx=(-150,130,-95,175,-60,85,-125)[i]; vy=(330,390,470,300,410,480,250)[i]; x=bx+vx*(.35+u*.75); y=LY-20-vy*u+430*u*u
                if y<LY+6: lasas(c,x,y,(9,8,10,7,8,9,7)[i]*(1-.35*u),math.atan2(-(vx*.75),(-vy+860*u)) if 0 else math.atan2(vx*.75,vy-860*u))
    return cl(dr)
def virsa(t,k):                                                 # k 0..1: vanduo per pulto kraštą, nutįsta ir laša
    def dr(c):
        for i,(x,l,w) in enumerate(((78,118,9),(128,176,12),(186,96,8),(250,150,11),(304,82,8))):
            u=max(0,min(1,k*1.7-i*.13)); 
            if u<=0: continue
            e=LY+40+l*u+6*math.sin(t*.45+i*2); c.move_to(x-w,LY+30); c.curve_to(x-w,LY+60,x-w*.7,e-30,x-w,e); c.arc_negative(x,e,w,math.pi,0); c.curve_to(x+w*.7,e-30,x+w,LY+60,x+w,LY+30); c.set_source_rgba(*hexc(B_),1); c.fill_preserve(); c.set_source_rgba(*hexc(D_),1); c.set_line_width(5.5); c.stroke()
            c.move_to(x-w*.3,LY+42); c.line_to(x-w*.3,e-8); c.set_source_rgba(*hexc(W_),1); c.set_line_width(3.5); c.set_line_cap(_c.LINE_CAP_ROUND); c.stroke()
            if u>=1:
                q=((t+i*7)%22)/22; y=e+16+q*q*420
                if y<1700: c.arc(x,y,w*.75,0,2*math.pi); c.set_source_rgba(*hexc(L_),1); c.fill_preserve(); c.set_source_rgba(*hexc(D_),1); c.set_line_width(4.5); c.stroke()
    return cl(dr)
_n,_l,_s,_=cv2.connectedComponentsWithStats((hole[...,0]>.5).astype(np.uint8)); hole2=(_l==1+np.argmax(_s[1:,4]))[...,None].astype(np.float32)
def kadras(t,i,lit,bala,dr=0,sp=None,pf=None,L=1.,rk=(0,0,ROT)): # t laikas, i mygtuko kadras klipe (None – nuspaustas)
    global OY; OY=rk[1] if L>0 else 0
    if i is None: o=CA.astype(np.float32); m=None
    else: m=msk(i,True).copy(); hs=cv2.cvtColor(F[i],cv2.COLOR_BGR2HSV); bl=((hs[...,0]>88)&(hs[...,0]<112)&(hs[...,1]>75)&(hs[...,2]>150)).astype(np.uint8); bl[:1230]=0; bl[:,480:]=0; m*=1-cv2.dilate(bl,np.ones((13,13),np.uint8))[...,None]; m[1270:,:462]=0; n_,l_,st_,_=cv2.connectedComponentsWithStats((m[...,0]>.15).astype(np.uint8)); q_=cv2.morphologyEx((l_==1+np.argmax(st_[1:,4])).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(33,33))); q_=cv2.dilate(q_,np.ones((15,15),np.uint8))*(l_==1+np.argmax(st_[1:,4])).astype(np.uint8); m*=cv2.GaussianBlur(q_.astype(np.float32),(0,0),1)[...,None]; o=np.where(hole2>.5,CB,CA).astype(np.float32)
    if lit: o=np.where(dl,CON,o).astype(np.float32)
    if dr>0: o=over(o,virsa(t,dr),None)
    if L>0: o=over(o,vanduo(t,bala,L),None)
    o=over(o,can(*rk))
    if m is not None: o=o*(1-m)+cor(F[i]).astype(np.float32)*m
    if sp is not None or pf is not None or i is None and L>0:
        def fx(c):
            if sp is not None:
                for x,y,a_,z in ((52,1236,-52,1.6),(724,1262,36,1.6),(430,1200,-20,1.4)): spark(c,x,y,a_,z*sp)
            if pf is not None:
                for x,y,z,d in ((330,1120,1.15,0),(392,1010,1.5,6)): pf>d and puff(c,x,y-min(60,(pf-d)*2.5),z*min(1,(pf-d)/5))
        v=layer(fx); f32=o.astype(np.float32); put(f32,v,sh=None,rim=False); o=f32
    return np.clip(o,0,255).astype(np.uint8)
if __name__=='__main__':
    # ---- pradžia: 46 kadrai; mygtukas iššoka 14-ame kaip anksčiau
    G1=[]
    for t in range(46):
        pop=t-14; lit=pop<0 or pop in(2,3); b=.18+.82*min(1,(t+2)/16)
        G1.append(kadras(t,None if pop<0 else 40+pop,lit,b,max(0,min(1,(t-12)/22)),1. if pop>=1 and (pop//3)%2==0 else None,pop-4 if pop>=5 else None,rk=(0,0,ROT) if pop<0 else (0,{0:0,1:-7,2:-20,3:-26,4:-16,5:-6,6:2}.get(pop,0),ROT+{1:1,2:4,3:5,4:3,5:1}.get(pop,0))))
    d=dict(np.load('rw/gagai.npz')); half0=G1; d['G1']=np.array(G1); np.savez('rw/gagai.npz.tmp.npz',**d); 
    old=np.load('rw/slam.npy'); n=len(old); G=list(old)        # pabaiga: tik laistytuvo grįžimas (21+3 kadrai lieka)
    i0=[k for k in range(n) if k>=21][0]+3; tail=n-i0; print(n,i0,tail)
    new=[]
    for k,dx in enumerate((620,470,330,210,115,50,12,0)): u=dx/620; new.append(kadras(0,None,1,0,L=0,rk=(dx,-dx*.12,(ROT-6)*(1-u))))
    for r_ in (ROT-3,ROT): new.append(kadras(0,None,1,0,L=0,rk=(0,0,r_)))
    m_=tail-len(new)
    for k in range(m_): j=k-(m_-1); L=min(1.,.25+.75*k/3); new.append(kadras(j,None,1,.18*max(0,min(1,(k-2)/3)) if L>=1 else 0,L=L))
    G[i0:]=new; assert len(G)==n; np.save('rw/slam_n.npy',np.array(G))
    cv2.imwrite('an/w.png',np.vstack([np.hstack([cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA) for x in q]) for q in ([G1[t] for t in (0,6,13,15,16,17,20,28)],[G[i0+k] for k in (0,2,4,6,9,10,11,tail-1)])]))
    cv2.imwrite('an/st.png',np.hstack([*[G1[t][700:1400,240:860] for t in (14,16,18,19,20,22,26,40)]])); print('siūlė',cv2.absdiff(G[-1],G1[0]).mean())
