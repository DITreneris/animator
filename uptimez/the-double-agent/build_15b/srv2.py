import sys,os,time,traceback,glob; sys.path.insert(0,"/home/claude/src/animator/uptimez/src"); sys.path.insert(0,"/tmp/aud"); os.chdir(sys.path[1])
import da_split as D, da_canon15 as C15, da_gem_hands as GH, da_hand_gate as g, da_layouts as dl, da_cups as cu_, da_canon_arms as CA
from da_layouts import ds
D.CANON15[0]=True; __import__("da15_canon_shots").ON[0]=True; D._setup(); __import__("da15_canon_shots").prepare()
import da_frame15 as FR; FR.install(dl.sbv)
import da_faces15 as F5; F5.install(); F5.ON[0]=True
from contextlib import ExitStack
def table(ep):
    out=[]
    for s in D.EPISODES[ep]:
        if s[0] in("src","pic"):
            q=s if s[0]=="src" else s[2]; lab=s[3] if s[0]=="src" else s[1]
            for sid,i,dr in D._src_frames(q[1],q[2]): out.append((lab,sid,i,dr,None))
        else:
            sid=s[1]; dur=(s[2][2]-s[2][1])/30 if s[0]=="re" else s[2]; fn=s[3]
            for i in range(int(round(dur*30))): out.append((sid,sid,i,None,fn))
    return out
TB={"15a":table("15a")}
SEG={}; cnt={}
for n,r in enumerate(TB["15a"]): k=r[0]; cnt[k]=cnt.get(k,-1)+1; SEG[n]=(k,cnt[k])
def draw(n,crop="table"):
    lab,sid,i,dr,fn=TB["15a"][n]; dl.ELBOW_OUT[0]=sid[:2] in("2.","3."); cu_.LABEL[0]="PAM" if (dr is None and sid in D.LABELLED) else None
    seg,j=SEG[n]
    with ds.no_badges(),dl.don_legs(),dl.sofia_lib_hands(),dl.face_guard(),C15.shot(sid):
        g.reset(); C15.cut(sid,i); GH.frame(sid)
        f=dr if dr else (lambda: D._draw_new(fn,i/30.0))
        su=FR.draw(seg,j,f) if crop=="table" else f()
    del C15.FUNC[:]; cu_.LABEL[0]=None
    return su,CA.check_elbows(),FR.HITS[0]
print("READY",len(TB["15a"]),flush=True)
os.makedirs("/tmp/aud/job",exist_ok=True)
while True:
    for f in sorted(glob.glob("/tmp/aud/job/*.py")):
        O_=open(f[:-3]+".out","w",buffering=1); SO_=sys.stdout; sys.stdout=O_; src=open(f).read(); os.remove(f)
        try: exec(compile(src,f,"exec"),globals())
        except BaseException: traceback.print_exc(file=O_)
        sys.stdout=SO_; O_.write("JOBDONE\n"); O_.close()
    time.sleep(.3)
