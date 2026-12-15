"""Validate the cast and make technical references. No shots, story or VO are created."""
import hashlib
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
(HERE/"vo").mkdir(exist_ok=True)
(HERE/"shots").mkdir(exist_ok=True)
lock = json.loads((HERE / "source-lock.json").read_text())
ROOT = next((p.resolve() for p in ([Path(os.environ["ANIMATOR_ROOT"])] if "ANIMATOR_ROOT" in os.environ else
            [HERE.parent/"animator", HERE.parent, HERE.parent.parent])
            if (p/"hoodyz/just-one-line/kp.py").is_file()),None)
if not ROOT:
    sys.exit("Set ANIMATOR_ROOT to a local DITreneris/animator checkout.")
for filename, sha in lock["files"].items():
    b=(ROOT / filename).read_bytes()
    if hashlib.sha1(b"blob "+str(len(b)).encode()+b"\x00"+b).hexdigest()!=sha:
        sys.exit(f"Changed dependency {filename}. Use the reference revision {lock['ref']} to match the audit.")
print("PASS  Seven source files match",lock["ref"][:10],flush=True)
fc = OUT/"fontconfig.xml"
fc.write_text('<fontconfig><include>/etc/fonts/fonts.conf</include><dir>'+escape(str(ROOT/"fonts"))+'</dir></fontconfig>')
os.environ["FONTCONFIG_FILE"] = str(fc)
name = sp.check_output(["fc-match","-f","%{family}","Lilita One"],text=True)
if "Lilita One" not in name:
    sys.exit("Lilita One missing")
import cairo
from PIL import Image
import rig as R
from export import encoder
assert "fight" not in sys.modules
def surface(w=R.W,h=R.H):
    return cairo.ImageSurface(cairo.FORMAT_ARGB32, w,h)
def bitmap(s):
    s.flush()
    return Image.frombuffer("RGBA",(s.get_width(),s.get_height()),s.get_data(),"raw","BGRa",s.get_stride(),1).copy()
def figure(num):
    s = surface()
    c = cairo.Context(s)
    if num==0:
        l,r,_=R.hoody(c,290,1520,"calm")
        for q,sh in ((-1,l),(1,r)):
            R.arm(c,sh,(sh[0]+q*52,sh[1]+271),pref=R.P.LEFT if q<0 else R.P.RIGHT)
    else:
        R.A.myai(c,789,1520,R.AS,eye="happy")
    return bitmap(s)
def lineup():
    ims=[figure(i) for i in [0,1]]
    boxes=[im.getbbox() for im in ims]
    heights=[b[3]-b[1] for b in boxes]
    assert .57 < heights[1]/heights[0] < .64, heights
    assert boxes[0][2] < boxes[1][0]
    sheet=Image.new("RGBA",(R.W,R.H),(0,0,0,0))
    for im,box,label in zip(ims,boxes,["hoody","my-ai"]):
        im.crop(box).save(OUT/(label+".png"))
        sheet.alpha_composite(im,(0,1560-box[3]))
    sheet.save(OUT/"lineup.png")
    print("PASS  Silhouette heights at source scale",heights,"px, including antenna and outlines")
    bg=Image.new("RGB",sheet.size,(235,239,247))
    bg.paste(sheet,(0,0),sheet)
    return bg
def faces():
    for expr in R.EXPRESSIONS:
        s=surface(390,400)
        R.K.hoodyz_head(cairo.Context(s),195,238,1.15,era="young",expr=expr,
                        gaze=-16 if expr=="beaten" else 12,blink=False)
        im=bitmap(s)
        a,b,d,e=im.getbbox()
        assert a>0 and b>0 and d<im.width and e<im.height
        im.save(OUT/(expr+".png"))
    print("PASS  Six face presets rendered")
def smoke(rgb):
    with tempfile.TemporaryDirectory() as td:
        mp4=Path(td)/"test.mp4"
        proc=sp.Popen(encoder(mp4), stdin=sp.PIPE)
        proc.communicate(rgb.tobytes("raw","BGRX")*3)
        if proc.returncode:
            raise RuntimeError("Encoder failed")
        info=json.loads(sp.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_streams","-of","json",str(mp4)]))["streams"][0]
        assert [info[k] for k in ("width","height","r_frame_rate","pix_fmt","nb_frames","color_range")] == [1080,1920,"30/1","yuv420p","3","tv"]
        assert all(info[k]=="bt709" for k in ("color_space","color_primaries","color_transfer")),info
    print("PASS  FFmpeg 1080 x 1920, 30 fps, yuv420p, limited range, BT.709")
if __name__=="__main__":
    faces()
    smoke(lineup())
    sp.run([sys.executable,"-m","unittest","discover","-s","tests","-v"],cwd=HERE,check=True)
    print("PASS  Cast, motion and encoder checks.")
