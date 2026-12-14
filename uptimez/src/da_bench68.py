"""The 6.8 bench (14 Dec): Don, Pam and the minutes in 6.8's own camera, without the picked shots' setup passes
(da15_canon_shots.prepare: ~225 s). One process, any number of frames/variants; a frame is 0.05 s after ~60 s setup.
usage: bench68.py out.png  [key=value ...]   (HO68 overrides, e.g. low=-8 hold=66,-120)"""
import sys; sys.path.insert(0,".")
import da_split as D
D.CANON15[0]=True
import da_canon15 as C, da_anim_s6 as S6, da_hand_gate as g, da_hold_gate as HG
from da_layouts import ds
from PIL import Image, ImageDraw
dl=D.dl; D._setup(); HG.install()
out=sys.argv[1]
for a in sys.argv[2:]:
    k,v=a.split("="); S6.HO68[k]=(tuple(float(q) for q in v.split(",")) if "," in v else (None if v=="None" else float(v) if v.replace(".","").replace("-","").isdigit() else v))
S6.HANDOVER68[0]=True
FR=[int(q) for q in (S6.HO68.pop("frames",None) or (5,18,22,30,40,47,52,58,75))] if not isinstance(S6.HO68.get("frames"),tuple) else None
import os; FR=tuple(int(q) for q in os.environ.get("FR","4,12,20,22,30,36,40,44,48,56,62,66,72,80").split(","))
ims=[]
with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard():
    for i in FR:
        g.reset(); HG.reset(); C.cut("6.8",i)
        try:
            surf=D._draw_new("s6_shot:6.8",i/30.0)
        except Exception as e:
            import traceback; traceback.print_exc(); raise
        fl=[f for f in C.faults(g.check()) if "3666" not in f and "7134" not in f][:3]; del C.FUNC[:]
        print("   ", S6.DBG68[-1]); hold=HG.check(); m=[HG.measure(p,HG.REC["page"][-1]) for p in HG.REC["pinch"][-1:]] if HG.REC["page"] else []
        print("%.2fs hold %s %s | hands %s"%(i/30.0, hold or "pass", [(round(a),round(b*100)) for a,b,_ in [q for q in m if q]], fl or "pass"))
        p="/tmp/b15/b68_%03d.png"%i; surf.write_to_png(p); im=Image.open(p).convert("RGB")
        ImageDraw.Draw(im).text((8,104),"%.2f s"%(i/30.0),fill=(0,0,0)); ims.append(im)
w,h=ims[0].size
crop=[im.crop((60,250,540,760)) for im in ims]
sh=Image.new("RGB",(480*len(crop),510),"white")
for k,im in enumerate(crop): sh.paste(im,(k*480,0))
sh.save(out)
small=Image.new("RGB",(270*len(ims),480),"white")
for k,im in enumerate(ims): small.paste(im.resize((270,480),Image.LANCZOS),(k*270,0))
small.save(out.replace(".png","_270.png"))
