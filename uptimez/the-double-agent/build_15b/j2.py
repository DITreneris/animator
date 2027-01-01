import importlib,sys,json
exec(open("/tmp/b15/j1.py").read().split("A_=lambda")[0])
A_=lambda **k:(lambda: T15.armrest(D,**k))
import da_split_bubbles as B
if "15b" not in TB: TB["15b"]=table("15b")
seg={}
for lab,sid,i,dr,fn in TB["15b"]: seg.setdefault(lab,[]).append((sid,i,dr,fn))
print({k:len(v) for k,v in seg.items()})
D._closer("15a1"); D._closer("15a2"); FR.ON[0]=F5.ON[0]=True; __import__("da_beat15").tables(False); __import__("da_tag15").ON[0]=False
GL=sys.modules["da_glass15"]; GL.ON[0]=GL.LOOP[0]=GL.RIDE[0]=False
FR.REF.update(T15.REF); F5.DON.update(T15.DON)
def one(lab,j,lid=None,pin=None,out=None):
    sid,i,dr,fn=seg[lab][j]; dl.ELBOW_OUT[0]=sid[:2] in("2.","3."); cu_.LABEL[0]="PAM" if sid in D.LABELLED else None
    n=out or "%s_%03d"%(lab,j); p="/tmp/b15/s_v%s.png"%n
    try:
        with ds.no_badges(),dl.don_legs(),dl.sofia_lib_hands(),dl.face_guard(),C15.shot(D.GATE_AS.get(sid,sid)):
            g.reset(); C15.cut(sid,i); GH.frame(sid); FR.AGAIN[0]=None
            su=FR.draw(lab,j,lambda: D._draw_new(fn,i/30.0))
        su.write_to_png(p)
        if lid:
            row=[r for r in B.LINES if r[0]==lid][0]; keep=dict(B.AIM); row=B.cropped(row,[(0,lab)],j); im,r_=B.place(row,p,pin); im.write_to_png(p); B.AIM.clear(); B.AIM.update(keep); print(n,lid,r_["verdict"],[round(v) for v in r_["box"]],r_["faults"])
        print("ok",n)
    except Exception: traceback.print_exc(file=sys.stdout)
    del C15.FUNC[:]; cu_.LABEL[0]=None
exec(open("/tmp/b15/list2.py").read())
