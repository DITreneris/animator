import sys; S2="/home/claude/animator/uptimez/season-2"; sys.path[:0]=[S2+"/props"]; sys.argv=["x","/tmp/rw/n/bag"]
import bag_sheet_v3 as B, cairo
from kit import Ctx
_m=B.club_mark; B.club_mark=lambda k,x,y,s=1.0,micro=False: _m(k,x,y,s*1.02,False)
s=6.2; sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(sf); B.bundle(Ctx(c,0),816,1105+4*s,s,.0); sf.write_to_png("/tmp/rw/n/bundle.png")
