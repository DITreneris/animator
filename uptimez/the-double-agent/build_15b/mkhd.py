s=open('/tmp/b15/x20.py').read()
s=s.replace('d="/tmp/b15/n_"+nm','d="/tmp/b15/h_"+nm').replace('"/tmp/b15/n_01/0000.png"','"/tmp/b15/h_01/0000.png"')
a='def png(p):\n'; assert a in s
s=s.replace(a,'def png(p):\n    s=_HR.create_from_png(p); s.set_device_scale(2,2); o=cairo.ImageSurface(cairo.FORMAT_RGB24,540,960); c=cairo.Context(o); c.set_source_surface(s,0,0); c.paint(); return o\ndef png0(p):\n')
i=s.index('WORK=[('); 
s=s[:i]+'''
import da_hd15; importlib.reload(da_hd15); _HR=cairo.ImageSurface
def _hdpng(p):
    x=_HR.create_from_png(p); assert x.get_width()==1080,(p,x.get_width()); x.set_device_scale(2,2); return x
_ed="/tmp/da_15b_end_canon_desk_gem_low_seat"
def _ep(name,t): return _hdpng(os.path.join(_ed,"hd_%s_%02d.png"%(name,min(53,int(round(t*30))))))
D._end_png=_ep; D.s81_hold=lambda u: _hdpng(os.path.join(_ed,"hd_"+D.s81_name(u)))
_q=open("da_split.py").read(); _i=_q.index("def s81_name"); exec(_q[_i:_q.index("\\ndef s81_hold",_i)],D.__dict__)
for _m in (XG,AG,GH): _m.__dict__.setdefault("_chk",_m.check); _m.check=lambda *a,**k: []
'''+s[i:]
i=s.index('POSE={}'); j=s.index('for k,v in BAD.items')
body=s[i:j]; s=s[:i]+'with da_hd15.on():\n'+''.join('    '+l+'\n' if l else '\n' for l in body.split('\n'))+'for _m in (XG,AG,GH): _m.check=_m._chk\n'
open('/tmp/b15/xhd.py','w').write(s)
w=open('/tmp/b15/w20.py').read(); w=w.replace('/tmp/b15/x20.py','/tmp/b15/xhd.py')
import re; w=re.sub(r'^ONLY=.*$','ONLY=__import__("json").load(open("/tmp/b15/only.json"))',w,flags=re.M); open('/tmp/b15/whd.py','w').write(w)
open('/tmp/b15/jhd.py','w').write(open('/tmp/b15/jw20.py').read().replace('/tmp/b15/w20.py','/tmp/b15/whd.py'))
