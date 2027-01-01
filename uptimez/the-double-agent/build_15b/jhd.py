WF='/tmp/b15/whd.py'
import importlib,sys
s_=open("da_split.py").read(); i_=s_.index("LOW81 = ["); exec(s_[i_:s_.index("\n\ndef _gem",i_)].replace("LOW81 = [False]","LOW81 = [False]"),D.__dict__)
i_=s_.index("def _end15b"); exec(compile(s_[i_:s_.index("\ndef s81_pull",i_)],"<end>","exec"),D.__dict__)
exec(open("/tmp/b15/j2.py").read().split("def one(lab")[0])
A_=lambda **k:(lambda: T15.armrest(D,**k)); C_=lambda *a,**k:(lambda: T15.clip74(D,*a,**k)); M_=lambda *a,**k:(lambda: T15.mask(D,*a,**k)[1])
import da_throne15 as T15; importlib.reload(T15)
import da_acts15b as AC; importlib.reload(AC)
D.LOW81[0]=False
def one(lab,j,out=None,u=None):
    sid,i,dr,fn=seg[lab][min(j,len(seg[lab])-1)]; i=i if u is None else u; dl.ELBOW_OUT[0]=sid[:2] in("2.","3."); cu_.LABEL[0]="PAM" if sid in D.LABELLED else None
    n=out or "%s_%03d"%(lab,j); p="/tmp/b15/s_v%s.png"%n
    try:
        with ds.no_badges(),dl.don_legs(),dl.sofia_lib_hands(),dl.face_guard(),C15.shot(D.GATE_AS.get(sid,sid)),AC.on(lab,i/30.0):
            g.reset(); C15.cut(sid,i); GH.frame(sid); FR.AGAIN[0]=None; del C15.FUNC[:]
            su=FR.draw(lab,j,lambda: D._draw_new(fn,i/30.0)); F=GH.check()
        su.write_to_png(p); print("H",n,F or "ok")
    except Exception: traceback.print_exc(file=sys.stdout)
    del C15.FUNC[:]; cu_.LABEL[0]=None
exec(open("/tmp/b15/list3.py").read())
