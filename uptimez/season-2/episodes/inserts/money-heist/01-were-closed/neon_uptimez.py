"""Tomas's blinking UPTIMEZ letters (bloopers/letters, neon of PAYDAY) on our UptimeZ facade, frames 16 and 17 of We're Closed. Stills."""
import sys,types,re,os; D=os.path.dirname(os.path.abspath(__file__))+"/neon_uptimez/uz/uptimez"
p=types.ModuleType("paths"); p.UZ=D; sys.modules["paths"]=p; sys.path.append(D+"/bloopers/s2-teasers/src")
import neon as N, scene_v2 as X, board_v5 as Y, numpy as np, cv2
u=lambda a:np.ascontiguousarray(np.clip(a,0,255).astype(np.uint8)[...,:3])
if __name__=="__main__":
    a=u(Y.S[12]); b=u(X.V.S["13_0"]); cv2.imwrite("/dev/shm/f16.png",a); cv2.imwrite("/dev/shm/f17.png",b)
    cy=int(sys.argv[1]); s=float(sys.argv[2]); T=[]
    for n,(im,i) in enumerate(((a,5),(a,9),(a,30))): T.append(N.draw(im,i,s,cy))
    T.append(b); [cv2.imwrite("/dev/shm/n%d.png"%i,t) for i,t in enumerate(T)]
    cv2.imwrite("/dev/shm/n.png",np.hstack([cv2.resize(t,(480,853),interpolation=cv2.INTER_AREA) for t in T]))
    # the sheet: dark -> letter by letter -> all lit -> the Z blinks out for a moment
    def z_out(im):
        k=N.R.level; N.R.level=lambda i,t,B,bl: .10 if i==6 else k(i,t,B,bl)
        try: return N.draw(im,60,s,cy)
        finally: N.R.level=k
    G=[]
    for t,n in ((N.draw(a,0,s,cy),"1 tamsu"),(N.draw(a,9,s,cy),"2 uzsidega po viena"),(N.draw(a,60,s,cy),"3 dega visos"),(z_out(a),"4 Z mirkteli")):
        g=np.full((900,488,3),255,np.uint8); g[43:896,4:484]=cv2.resize(t,(480,853),interpolation=cv2.INTER_AREA); cv2.putText(g,n,(8,31),0,.8,(30,30,30),2,cv2.LINE_AA); G.append(g)
    cv2.imwrite(os.path.dirname(os.path.abspath(__file__))+"/UptimeZ_raides_ant_pastato.png",np.hstack(G))
