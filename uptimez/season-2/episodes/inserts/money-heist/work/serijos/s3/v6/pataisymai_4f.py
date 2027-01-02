"""Going Down, šeštas pataisymas, ant patikra_4/pataisymai_4e.py (senesni failai neliesti). Tos pačios komandos.  OFFF=1,2,3 išjungia blokus.
Šiuos kadrus ima ir „One Sip“ v3 (s3/v6/os6_film.py), todėl abiejų serijų kirpimas toks pat taškas į tašką."""
import sys,os,math; A4="/home/claude/ag/heist/serijos/"; sys.path[:0]=[A4+"patikra_4",A4+"s3/v6"]
import pataisymai_4e as P4e,zirkles_sluoksniai as Z6,cv2,numpy as np; G,K4,b=P4e.G,P4e.K4,P4e.b; P4b,P4=P4e.P4b,P4e.P4; R=P4e.R; T=G.T; OFFF={int(x) for x in os.environ.get("OFFF","").split(",") if x}
# 1. virvė tarp geležčių; 0,30-0,46 s geležtės susiveria ant virvės
KAMP=[None]
if 1 not in OFFF:
    pam2_=K4.pam2; K4.pam2=lambda n:Z6.sluoksniai(pam2_(n),KAMP[0]) if n==1 else pam2_(n); ps_=G.pam_shot
    def pam_shot(t):
        a=None if not .30<=t<T["cut"] else 19 if t<.35 else 10 if t<.40 else 3
        if a is None: return ps_(t)
        def f():
            KAMP[0]=a
            try: im=G.pamshot(1).astype(np.float32)
            finally: KAMP[0]=None
            return im
        im=G.BG(("kirpti",a),f); return im.clip(0,255).astype(np.uint8)
    G.pam_shot=pam_shot
# 2. virvės galas po juo tokio ilgio kaip „One Sip“ serijoje (LIKO), ir kabant, ir krintant          1,06-3,0 s
LIKO=392.
def uodega(im,x,y,ilg,lag=0):
    """nuo taško x,y žemyn: laisva virvė su išsiūrusiu galu"""
    P=[]; 
    for s in np.linspace(0,1,40): P.append((x+lag*s+5*math.sin(s*5.2)*(1-.3*s),y+ilg*s))
    return K4._pt(im,lambda c:(R["kutas"](c,*P[-1],0,8),R["virve"](c,P)))
if 2 not in OFFF:
    hang_=G.hang
    def hang(im,sheet,n,y0,x,y,k=.43):
        r=470; a=b.cell(sheet,n)[r,:,3]; e=np.diff(np.r_[0,(a>.5).astype(int),0]); L=[(p+q)/2 for p,q in zip(np.where(e==1)[0],np.where(e==-1)[0]) if 9<=q-p<=15]; p=K4.cutcell(sheet,n,y0); c=np.where(p[y0+2:y0+14,:,3].mean(0)>.4)[0].mean(); X=x+((min(L,key=lambda q:abs(q-c)) if L else c)-c)*k
        return hang_(uodega(im,X,y+(r-y0)*k,LIKO-(r-y0)*k),sheet,n,y0,x,y,k)
    G.hang=hang; body_=P4b.body
    def body(im,n,x,y,k,rot=0):
        if n==501: cx,cy=P4b.cen(501); u,v,q=(276-cx)*k,(112-cy)*k,math.radians(rot); im=uodega(im,x+u*math.cos(q)+v*math.sin(q),y-u*math.sin(q)+v*math.cos(q),LIKO-75,-8)
        return body_(im,n,x,y,k,rot)
    P4b.body=body; thin_=P4.thin; P4.thin=lambda c,P:thin_(c,[(x,P[0][1]+(y-P[0][1])*LIKO/224) for x,y in P])
if __name__=="__main__": import textwrap; exec(textwrap.dedent(open(P4._src).read().split('if __name__=="__main__":')[1]),G.__dict__)
