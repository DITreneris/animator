import da_arm_gate as AG; importlib.reload(AG)
s_=open("da_canon_arms.py").read()
for a_,b_ in (("def chand(","\ndef gem()"),("def _pam(","\nAIM_PAM")):
    i_=s_.index(a_); 
    if a_=="def chand(": exec(compile(s_[s_.index("BEND = [None]"):s_.index("\nCLIENT = {}")] if False else "BEND=[None]\nDESK=[False]\nPHI=[None]\nNOFING=set()","<o>","exec"),CA.__dict__)
    exec(compile(s_[i_:s_.index(b_,i_)],"<ca>","exec"),CA.__dict__)
import cairo as _c
if not hasattr(CA,"_S0"): CA._S0=CA.sleeve
CA.sleeve=CA._S0; AG.ON[0]=False; AG.install()
AC.takes(); WORK=[]; S7=__import__("da_anim_s7")
def one3(lab,j,due=(),save=None):
    L_=seg[lab]; sid,i,dr,fn=L_[min(j,len(L_)-1)]; i=j if j>=len(L_) else i; dl.ELBOW_OUT[0]=sid[:2] in("2.","3."); cu_.LABEL[0]="PAM" if sid in D.LABELLED else None; r=["CRASH"]
    try:
        with ds.no_badges(),dl.don_legs(),dl.sofia_lib_hands(),dl.face_guard(),C15.shot(D.GATE_AS.get(sid,sid)),AC.on(lab,i/30.0):
            g.reset(); C15.cut(sid,i); GH.frame(sid); FR.AGAIN[0]=None; del C15.FUNC[:]; AG.reset()
            su=FR.draw(lab,j,lambda: D._draw_new(fn,i/30.0)); r=AG.check(due)
        if save: su.write_to_png("/tmp/b15/s_%s.png"%save)
    except Exception: traceback.print_exc(file=sys.stdout)
    finally: del C15.FUNC[:]; cu_.LABEL[0]=None
    return r
import traceback
ONLY=__import__("json").load(open("/tmp/b15/only.json"))
import shutil
exec(open("/tmp/b15/xhd.py").read())
