import importlib,da_cross_gate as XG
import da_layouts as _L
if not hasattr(_L.dpr,"_m0"): _L.dpr._m0=_L.dpr.minutes
_L.dpr.minutes=_L.dpr._m0; importlib.reload(XG)
XG.install()
def oneX(lab,j,save=None,own="list"):
    L_=seg[lab]; sid,i,dr,fn=L_[min(j,len(L_)-1)]; i=j if j>=len(L_) else i; dl.ELBOW_OUT[0]=sid[:2] in("2.","3."); cu_.LABEL[0]="PAM" if sid in D.LABELLED else None; r=["CRASH"]
    try:
        with ds.no_badges(),dl.don_legs(),dl.sofia_lib_hands(),dl.face_guard(),C15.shot(D.GATE_AS.get(sid,sid)),AC.on(lab,i/30.0):
            g.reset(); C15.cut(sid,i); GH.frame(sid); FR.AGAIN[0]=None; del C15.FUNC[:]; AG.reset(); XG.reset()
            su=FR.draw(lab,j,lambda: D._draw_new(fn,i/30.0)); r=(XG.check(lab,own),AG.check(),GH.check())
        if save: su.write_to_png("/tmp/b15/s_%s.png"%save)
    except Exception: traceback.print_exc(file=sys.stdout)
    finally: del C15.FUNC[:]; cu_.LABEL[0]=None
    return r
