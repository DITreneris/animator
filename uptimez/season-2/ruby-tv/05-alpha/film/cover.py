"""Ruby TV, Every Alpha Male Has a Mom: cover concepts. Tomas's own pictures (rub, lick) cut out by g48, Don's faces from the library (dface), the Ruby TV dressing taken from 03-dad/work/covers.py (rays2, title) on origin/main."""
import sys,cv2,cairo,numpy as np,subprocess,ast,math
import os; P_=os.path.dirname(os.path.abspath(__file__))+"/"; sys.path[:0]=[P_+"../../../runway/reusable/"+d for d in("mom-don","don-faces-on-paint")]
import g48,dface as DF
W,H=1080,1920
_s=open(P_+"../../03-dad/work/covers.py").read()
def lam(f):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); f(cairo.Context(s)); s.flush(); q=np.ndarray((H,W,4),np.uint8,s.get_data(),0,(s.get_stride(),4,1)).copy(); a=q[...,3:].astype(np.float32); q[...,:3]=np.where(a>0,q[...,:3]*255./np.maximum(a,1),0).clip(0,255); return q
def over_(im,q): a=q[...,3:]/255.; return (im*(1-a)+q[...,:3]*a).round().astype(np.uint8)
YR,XR=np.mgrid[0:H,0:W]
exec("\n".join(ast.get_source_segment(_s,n) for n in ast.parse(_s).body if isinstance(n,ast.FunctionDef) and n.name in("rays2","title")))
HD=dict(seed=(200,745),box=(50,420,560,885),ylim=548); DY={37:20,119:16,115:10}
def face(key,im,no): return im if no is None else DF.put(key,im,no,291,655+DY.get(no,0),432,**HD)
def place(L,k,x,y): a=L[...,3:]/255.; p=np.dstack([L[...,:3]*a,L[...,3:]]).astype(np.float32); q=cv2.warpAffine(p,np.float32([[k,0,x],[0,k,y]]),(W,H),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_LINEAR).clip(0,255); q[...,:3]=np.where(q[...,3:]>0,q[...,:3]*255/np.maximum(q[...,3:],1),0).clip(0,255); return q.astype(np.uint8)
def cry(im,no=43,z=.92,up=20):
    """face 43 a little smaller and higher; the library cut takes off the lower lip and the ends of the tears, so they are closed here, behind her arm"""
    o=DF.put("rub",im,no,291,655-up,432*z,**HD); c,ok,(x0,y0,x1,y1)=DF.prep("rub",im,**HD); S=4; q=np.zeros(((y1-y0)*S,(x1-x0)*S,4),np.uint8); s_=cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,(x1-x0)*S,(y1-y0)*S); c=cairo.Context(s_); c.scale(S,S); c.translate(-x0,-y0); c.set_line_cap(1)
    X=lambda x:291+(x-291)*z; Y=lambda y:655+(y-655)*z-up
    c.move_to(X(212),Y(828)); c.curve_to(X(222),Y(872),X(374),Y(872),X(384),Y(828)); c.set_source_rgb(.10,.06,.07); c.set_line_width(9); c.stroke()
    for p in(((98,371),(93,425),(153,427),(149,384)),((325,376),(322,425),(384,425),(384,376))):
        p=[(x+56,y+382) for x,y in p]; go=lambda:(c.move_to(*p[0]),c.curve_to(*p[1],*p[2],*p[3])); go(); c.close_path(); c.set_source_rgb(.60,.83,.98); c.fill(); go(); c.set_source_rgb(.27,.53,.78); c.set_line_width(5); c.stroke()
    s_.flush(); q=cv2.resize(q,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)*ok[...,None]; al=q[...,3:]/255.; o=o.copy(); o[y0:y1,x0:x1,:3]=(o[y0:y1,x0:x1,:3]*(1-al)+q[...,:3]).clip(0,255).astype(np.uint8); return o
def A(no=43,k=1.0,x=-56,y=318): return title(over_(rays2(540,980),place(cry(g48.fig("rub_01.png"),no),k,x,y)),[("NEVER TOUCH",540,402,152),("AN ALPHA",540,570,176)])
def B(no=119,k=1.0,x=-56,y=218): return title(over_(rays2(700,1100),place(face("b",g48.fig("b.jpg"),no),k,x,y)),[("HOLD STILL.",540,440,176)])
def vest(c,K,cx,cy):
    """the vest zipped to his nose, the film's own prop (Daddy's Home, clip z/23): same corners, drawn clean"""
    N,I,Z_=(.137,.208,.33),(.15,.11,.09),(.80,.82,.87); c.save(); c.translate(cx,cy); c.scale(K,K); c.translate(-367,-430); c.set_line_join(1)
    def po(p,f=N): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgb(*f); c.fill_preserve(); c.set_source_rgb(*I); c.set_line_width(12); c.stroke()
    m=lambda p:[(734-x,y) for x,y in p]
    for f in(lambda p:p,m): po(f([(600,740),(690,740),(790,1200),(640,1200)]),(.97,.97,.95))
    po([(118,730),(616,730),(640,1200),(94,1200)])
    for f in(lambda p:p,m): po(f([(517,675),(670,627),(722,797),(487,810)]))
    po([(235,647),(499,647),(530,765),(204,765)]); po([(247,497),(367,483),(487,497),(483,647),(251,647)])
    c.set_line_cap(1); c.set_source_rgb(*Z_); c.set_line_width(15); c.move_to(367,530); c.line_to(367,1200); c.stroke(); po([(349,489),(385,489),(385,539),(349,539)],Z_); c.restore()
def C(no=52,k=1.6,cx=540,cy=1205):
    d=face("don",g48.don(g48.fig("a.jpg")),no); d=d.copy(); d[900:,:,3]=0; im=over_(rays2(540,1150),place(d,k,cx-291*k,cy-655*k)); return title(over_(im,lam(lambda c:vest(c,k*222/215,cx,cy))),[("LET HIM",540,422,176),("BREATHE",540,606,176)])
def layer_(o,f,ok=None):
    S=3; h,w=o.shape[:2]; s_=cairo.ImageSurface(cairo.FORMAT_ARGB32,w*S,1000*S); c=cairo.Context(s_); c.scale(S,S); c.translate(0,-200); c.set_line_cap(1); c.set_line_join(1); f(c); s_.flush(); q=cv2.resize(np.ndarray((1000*S,w*S,4),np.uint8,s_.get_data(),0,(s_.get_stride(),4,1)),(w,1000),interpolation=cv2.INTER_AREA)
    if ok is not None: q=q*ok[200:1200,:,None]
    al=q[...,3:]/255.; o=o.copy(); o[200:1200,:,:3]=(o[200:1200,:,:3]*(1-al)+q[...,:3]).clip(0,255).astype(np.uint8); return o
def A2(k=1.0,x=-52,y=354,z=242):
    """v2 after the outside review (27 Dec): ALPHA MAN (Tomas); no stain, a bigger bump under the same painted hand, fuller tears, the rays start at the bump, one line of title so the two stand higher"""
    im=g48.fig("rub_01.png"); sub=im[1200:1335,242:366]; red=(sub[...,2].astype(int)-sub[...,1]>40)&(sub[...,2]>120); red=cv2.dilate(red.astype(np.uint8),np.ones((7,7),np.uint8))>0; yy=np.arange(135)[:,None]; xx=np.arange(124)[None]; red&=(xx>5)&(xx<np.interp(yy,[0,134],[112.5,116.5])); w=np.median(im[1345:1400,270:340,:3].reshape(-1,3),0); sub[red,:3]=w; left=(sub[...,2].astype(int)-sub[...,1]>22)&~red; sub[left,:3]=(18,14,22)
    ink=(im[...,:3].max(2)<105).astype(np.uint8); n,l,_,_=cv2.connectedComponentsWithStats(1-ink,connectivity=4); hd=(l==l[520,372]).astype(np.uint8); hand=hd|(cv2.dilate(hd,cv2.getStructuringElement(2,(19,19)))&ink)
    for a,b_,c0,d in((94,104,1310,1362),(571,580,1318,1360)): t=im[c0:d,a:b_]; v=np.clip((t[...,:3].max(2).astype(float)-25)/190,0,1); t[...,3]=(t[...,3]*(1-v)).astype(np.uint8); t[v>.05,:3]=(16,14,24)      # the studio wall between his arms and his vest
    hold=im.copy()
    im=cry(im); c_,ok_,(x0,y0,x1,y1)=DF.prep("rub",hold,**HD); ok=np.zeros(im.shape[:2],np.uint8); ok[y0:y1,x0:x1]=ok_
    def tears(c):
        c.translate(56,382)
        def one(p,closed):
            def go():
                c.move_to(*p[0]); [c.curve_to(*q) for q in p[1:]]
            go(); c.close_path(); c.set_source_rgb(.60,.83,.98); c.fill(); go(); c.set_source_rgb(.27,.53,.78); c.set_line_width(5); c.stroke()
        one([(100,302),(80,330,96,352,86,384),(80,438,158,438,150,384),(158,352,144,330,157,302)],0)
        one([(312,302),(326,330,312,352,324,384),(320,438,398,438,392,384),(398,352,392,330,392,302)],0)
        c.set_source_rgba(1,1,1,.75); c.set_line_width(7); c.move_to(105,340); c.curve_to(110,365,100,380,104,398); c.stroke()
    pre=im; im=layer_(im,tears,ok); e=cv2.GaussianBlur(((pre[...,:3].max(2)<120)&(np.arange(im.shape[0])[:,None]<700)).astype(np.float32),(0,0),.8)[...,None]; e[:560]=0; im=im.copy(); im[...,:3]=(im[...,:3]*(1-e)+pre[...,:3]*e).astype(np.uint8)      # his eyes stay over the tears
    def bump(c):
        c.save(); c.translate(335,507); c.scale(63,53); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.68,.43,.82); c.fill_preserve(); c.set_source_rgb(.10,.07,.08); c.set_line_width(8.5); c.stroke(); c.save(); c.translate(304,512); c.scale(17,20); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.44,.27,.56); c.fill()
    b=layer_(im,bump); m=cv2.GaussianBlur(hand.astype(np.float32),(0,0),.7)[...,None]; im=im.copy(); im[430:620,...,:3]=(b[430:620,...,:3]*(1-m[430:620])+hold[430:620,...,:3]*m[430:620]).astype(np.uint8)
    return title(over_(rays2(int(335*k+x),int(507*k+y)),place(im,k,x,y)),[("ALPHA",540,432,z),("MAN",540,628,z)])
PICK=dict(v2=A2)                                        # v1 A, B, C stay as functions
def sheet(R,path):
    f=lambda i,z:cv2.resize(i,z,interpolation=cv2.INTER_AREA); c=[]
    for n,i in R:
        g=f(i,(540,960)); d=i.copy(); o=d.copy(); o[:240]=(200,60,200); o[H-250:]=(60,60,200); o[760:1720,940:]=(60,160,255); d=cv2.addWeighted(d,.6,o,.4,0)
        s=np.full((1440,560,3),245,np.uint8); cv2.putText(s,'A '+n,(12,56),0,1.8,(30,30,30),5,cv2.LINE_AA); s[80:1040,10:550]=g; s[1060:1273,10:130]=f(i,(120,213)); s[1060:1416,150:350]=f(d,(200,356)); s[1060:1300,370:550]=f(i[240:1680],(180,240)); c.append(s)
    cv2.imwrite(path,np.hstack(c))
if __name__=="__main__":
    R=[(n,np.ascontiguousarray(g()[...,:3])) for n,g in PICK.items()]
    for n,i in R: cv2.imwrite(P_+"../covers/cover_alpha_%s.png"%n,i)
    sheet(R,P_+"../covers/cover_alpha_v2_checks.png")
