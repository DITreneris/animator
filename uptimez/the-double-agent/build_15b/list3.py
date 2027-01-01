import shutil, os
def seq(name,n,fn):
    d="/tmp/b15/m_"+name; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); last=None
    for j in range(n):
        if j%2==0: last=fn(j)
        last.write_to_png(d+"/%04d.png"%j)
def shotf(lab,off=0,nohold=False):
    def f(j):
        L_=seg[lab]; j2=j+off; sid,i,dr,fn=L_[min(j2,len(L_)-1)]; i=j2 if j2>=len(L_) else i; dl.ELBOW_OUT[0]=sid[:2] in("2.","3."); cu_.LABEL[0]="PAM" if sid in D.LABELLED else None
        try:
            with ds.no_badges(),dl.don_legs(),dl.sofia_lib_hands(),dl.face_guard(),C15.shot(D.GATE_AS.get(sid,sid)),AC.on(lab,i/30.0):
                if j==0: g.reset(); C15.cut(sid,i)
                GH.frame(sid); FR.AGAIN[0]=None; del C15.FUNC[:]
                su=FR.draw(lab,j2,lambda: D._draw_new(fn,i/30.0)); F=GH.check()
                if F: print("H",lab,j2,F)
        finally: del C15.FUNC[:]; cu_.LABEL[0]=None
        return su
    return f
import traceback,time
exec(open(WF).read())
for nm,n,fn in WORK:
    t_=time.time()
    try: seq(nm,n,fn); print("seq",nm,n,round(time.time()-t_))
    except Exception: traceback.print_exc(file=sys.stdout)
