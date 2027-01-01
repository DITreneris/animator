# the changed modules into the running server
import importlib
for m_,keep in (("da_rake15",("ON",)),("da_snatch15",("ON",)),("da_beat15",()),("da_pour15",("ON",))):
    M_=importlib.import_module(m_); k_={q:M_.__dict__[q] for q in keep}
    if m_=="da_beat15" and getattr(M_,"_K",None): M_.tables(False)
    src=open(m_+".py").read().replace('__name__ == "__main__"','False'); exec(compile(src,m_+".py","exec"),M_.__dict__); M_.__dict__.update(k_)
F5=importlib.import_module("da_faces15"); F5._S.clear(); F5._M.clear()
s_=open("da_split.py").read()
def fn_(a,b,tag):
    i_=s_.index(a); j_=s_.index(b,i_+1); exec(compile(s_[i_:j_],tag,"exec"),D.__dict__)
fn_("def _s34_fn():","\ndef s02_surface","<s34f>"); fn_("def s34_cast(t):","\n# ---- 15b 5.4","<s34>"); D._S34.clear(); fn_("def ins_52e(","\n# ---- the lines: takes","<ins>"); fn_("def s01t_surface","\ndef s02_surface","<s01t>"); D.GATE_AS["0.1t"]="3.4"
fn_("def s24_cast(t):","\n# ---- 15a 3.1 (12 Dec, H2)","<s24>"); fn_("def s33_surface(t):","\n# ---- 15a 2.2:","<s33>"); fn_("def _new_audio(","\nUNDRAWN = ","<na>"); fn_("def s41_surface(t):","\ndef s51_surface","<s41>"); fn_("def _fx(word):","\ndef _new_audio","<fx>"); fn_("def _closer(ep):","\ndef build(","<cl>")
fn_("def build(ep","\ndef _db(","<bld>"); fn_("def _db(","\ndef _v21_audio","<db>")
import da_anim_s3 as S3_, linecache; linecache.clearcache()
a_=open("da_anim_s3.py").read(); i_=a_.index("def s33_parts(t):"); j_=a_.index("\n# ---- 3.4 ---",i_)
exec(compile("\n"*a_[:i_].count("\n")+a_[i_:j_],S3_.__file__,"exec"),S3_.__dict__); D._S33N.clear()
i_=a_.index("def s34_cast(t):"); j_=a_.index("\n# ---- 3.5 ---",i_); exec(compile("\n"*a_[:i_].count("\n")+a_[i_:j_],S3_.__file__,"exec"),S3_.__dict__)
P5=importlib.import_module("da_parts15"); exec(compile(open("da_parts15.py").read(),"da_parts15.py","exec"),P5.__dict__); D.EPISODES.update(P5.episodes(D.EPISODES["15a"]))
fn_("def s52_surface(t):","\n# ---- 15b 6.4","<s52>")
import da_hd15; importlib.reload(da_hd15)
def swap(M,name):
    q=dict(M.__dict__); t_=open(M.__name__+".py").read(); i_=t_.index("def "+name+"("); j_=t_.find("\ndef ",i_+1); j_=len(t_) if j_<0 else j_
    ns={}; exec(compile(t_[i_:j_].split("\n# ----")[0],"<"+name+">","exec"),M.__dict__,ns)
    if name in M.__dict__: M.__dict__[name].__code__=ns[name].__code__
    else: M.__dict__[name]=ns[name]
import da_motion
FR.PIN["L6"]=(285,350,470,398); swap(FR,"size"); swap(FR,"draw"); swap(da_motion,"shaken")

import linecache, shutil
c15s=__import__("da15_canon_shots"); K_=D._setup,c15s.prepare; D._setup=lambda:None; c15s.prepare=lambda:None
import contextlib
for e_,hd_,out_ in (("15a2",False,"/tmp/f540_15a2"),("15a2",True,"/tmp/hd_15a2"),("15a1",True,"/tmp/hd_15a1")):
    t0=time.time()
    try:
        with (da_hd15.on() if hd_ else contextlib.nullcontext()): D.build(e_,"hd" if hd_ else "p18")
        shutil.rmtree(out_,ignore_errors=True); shutil.move("/tmp/da_split_"+e_,out_)
    except SystemExit as x_: print("EXIT",x_)
    except Exception: traceback.print_exc(file=sys.stdout)
    print("took",e_,hd_,round(time.time()-t0))
D._setup,c15s.prepare=K_
