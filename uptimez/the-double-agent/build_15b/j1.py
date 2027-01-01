import importlib,sys
for m in ("da_drop15","da_throne15"):
    M=importlib.import_module(m); importlib.reload(M)
T15=sys.modules["da_throne15"]
def guard(sid,fn):
    dl.ELBOW_OUT[0]=False
    with ds.no_badges(),dl.don_legs(),dl.sofia_lib_hands(),dl.face_guard(),C15.shot(sid),g.paused():
        g.reset(); C15.cut(sid,0); GH.frame(sid)
        try: return fn()
        finally: del C15.FUNC[:]
FR.ON[0]=True; F5.ON[0]=True
def sv(n,su): su.write_to_png("/tmp/b15/s_%s.png"%n)
def tr(n,sid,fn):
    try:
        r=guard(sid,fn); sv(n,r[0] if isinstance(r,tuple) else r); print("ok",n,[ {k:tuple(round(v,1) for v in q) for k,q in x.items()} if isinstance(x,dict) else x for x in (r[1:] if isinstance(r,tuple) and n[0]=="c" else ())])
    except Exception: traceback.print_exc(file=sys.stdout)
A_=lambda **k:(lambda: T15.armrest(D,**k)); C_=lambda *a,**k:(lambda: T15.clip74(D,*a,**k)); M_=lambda *a,**k:(lambda: T15.mask(D,*a,**k)[1])
exec(open("/tmp/b15/list.py").read())
