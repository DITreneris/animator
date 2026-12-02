"""SWEET TOOTH frames: python3 src/stage_b.py OUT --from A --to B [--half] [--list a,b,c]"""
import os, sys, time, numpy as np, cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import look as L, timeline as T
BOWL_OCC=L.BOWL_A*(L.yy>1150)                      # the sugar bowl in front of the spoon when it dips
def frame(c):
    k=T.lick(c)
    img=L.UNDER_T.copy()
    img=L.spring(img,T.spring(c))
    img,ring=L.lever(img,T.lever(c))
    sc=T.crys_scale(c); fall=T.crys_fall(c)
    on_tongue=(sc>0.02 and fall is None) or (fall is not None and fall[0]>=1.0)
    img,cpos=L.tongue(img,k,T.CRYS_ON_TONGUE if on_tongue else None)
    img=L.bowl(img)
    img,eye=L.arm_and_crown(img,T.arm_tilt(c),T.crown_drop(c),T.swell(c),T.glow(c))
    img=L.thread_eye(img,eye,ring)
    if on_tongue and cpos is not None:
        b=fall[1] if fall is not None else 0.0
        img=L.crystal(img,cpos+[0,b],scale=max(sc,0.05),alpha=min(1.0,sc*3),glint=0.25*(1-sc))
    elif fall is not None:                          # between the spoon's lip and the tongue
        p0=L.spoon_bowl_at(T.spoon_ang(c))+[-14,-18]; p1=T.CRYS_ON_TONGUE; t=fall[0]
        p=p0+(p1-p0)*t+np.array([0,-30*t*(1-t)])
        img=L.crystal(img,p,rot=-40*t)
    img=L.spoon(img,T.spoon_ang(c),full=T.spoon_full(c),front=BOWL_OCC if T.spoon_in_bowl(c) else None)
    return L.finish(img)
if __name__=="__main__":
    a=sys.argv[1:]; OUT=a[0]; os.makedirs(OUT,exist_ok=True); half="--half" in a
    if "--list" in a: ks=[int(v) for v in a[a.index("--list")+1].split(",")]
    else:
        lo,hi=0,T.N*(2 if half else 1)
        if "--from" in a: lo=int(a[a.index("--from")+1]); hi=int(a[a.index("--to")+1])
        ks=range(lo,hi)
    t0=time.time()
    for k in ks:
        c=k/2.0 if half else k
        cv2.imwrite(f"{OUT}/f_{k:03d}.png",cv2.cvtColor(frame(c),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_PNG_COMPRESSION,1])
        print("frame",k,round(time.time()-t0,1),flush=True)
