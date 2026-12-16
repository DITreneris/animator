"""One fixed camera. Concept test only. Uses the existing UptimeZ rigs.
python club_study.py /path/to/animator/uptimez/src --out tests --film
Without --film only key frames are written. Requires the project's Python
environment and ffmpeg on PATH for video. This script uses no generated artwork.
"""
from pathlib import Path
import math,sys,subprocess,argparse
import cairo
arg=argparse.ArgumentParser(description=__doc__)
arg.add_argument('src',type=Path)
arg.add_argument('--out',type=Path,default=Path('output'))
arg.add_argument('--film',action='store_true')
arg.add_argument('--scale',type=int,choices=[1,2],default=2)
a=arg.parse_args()
sys.path.insert(0,str(a.src.resolve()))
a.out.mkdir(parents=True,exist_ok=True)
import kit, acts_ob, canon_enforce, don_ps, pm_ps, pam_mf, client_ps, da_cups
canon_enforce.setup()
pam_mf.HAND_SCALE[0]=15/17
pi=math.pi
ink='#291b18'
cream='#ffedbf'
def rgb(h):
    return [int(h[i:i+2],16)/255 for i in [1,3,5]]
def shape(c,col,stroke=None,line=2):
    if col:
        c.set_source_rgb(*rgb(col))
        c.fill_preserve()
    if stroke:
        c.set_source_rgb(*rgb(stroke))
        c.set_line_width(line)
        c.stroke()
    else:
        c.new_path()
def oval(c,x,y,rx,ry,col,stroke=None,line=2):
    c.save()
    c.translate(x,y)
    c.scale(rx,ry)
    c.new_path()
    c.arc(0,0,1,0,2*pi)
    c.restore()
    shape(c,col,stroke,line)
def block(c,x,y,w,h,r,col,stroke=None,lw=2):
    c.new_path()
    for xx,yy,n in [(x+w-r,y+r,-1),(x+w-r,y+h-r,0),(x+r,y+h-r,1),(x+r,y+r,2)]:
        c.arc(xx,yy,r,n*pi/2,(n+1)*pi/2)
    c.close_path()
    shape(c,col,stroke,lw)
def chip(c,x,y,r,col,turn=0):
    oval(c,x+3,y+11,r+3,r*.58,'#113829')
    oval(c,x,y+7,r,r*.57,col,ink,2.4)
    for i in (-.72,0,.72):
        xx=x+r*i
        c.rectangle(xx-3,y+4,6,r*.57*(1-i*i)**.5)
        shape(c,cream)
    oval(c,x,y,r,r*.57,col,ink,2.3)
    c.save()
    c.translate(x,y)
    c.scale(1,.57)
    for i in range(8):
        t=i*pi/4+turn
        c.new_path()
        c.arc(0,0,r-4,t-.165,t+.165)
        c.set_line_width(5)
        c.set_source_rgb(*rgb(cream))
        c.stroke()
    c.restore()
    oval(c,x,y,r*.66,r*.37,None,cream,1.8)
def pot(c):
    c.save()
    c.translate(264,441)
    oval(c,0,7,56,31,'#1c3522')
    oval(c,0,2,56,31,'#b67027',ink,2)
    oval(c,0,0,55,29,'#e5af53',ink,2)
    oval(c,0,0,48,24,'#935820','#f8db95')
    c.translate(0,-6)
    c.rotate(-.27)
    c.move_to(-45,-3)
    for p in [(-40,-8),(-34,-8),(-31,-5),(-28,-8),(-24,-8),(-19,-4),(-16,-8),(4,-8),(4,6),(-39,6)]:
        c.line_to(*p)
    c.close_path()
    shape(c,'#e6e2d4',ink,2.5)
    block(c,-2,-21,46,40,9,'#861d23',ink,2.5)
    block(c,-3,-23,46,39,9,'#c93234',ink,2)
    block(c,7,-6,26,8,2,cream)
    c.move_to(11,-6)
    for p in [(15,-12),(25,-12),(30,-6)]:
        c.line_to(*p)
    shape(c,cream)
    for xx in (12,28):
        oval(c,xx,2,3,3,ink)
    c.restore()
def table(c):
    c.set_source_rgb(*rgb('#29191a'))
    c.rectangle(0,620,540,350)
    c.fill()
    for y,rx,ry,col in [(674,431,216,'#30191b'),(657,441,213,'#ae7135'),(647,444,215,'#46201c'),(619,443,219,'#743b26'),(619,418,207,'#e9b64d'),(619,412,200,'#1e644b')]:
        oval(c,268,y,rx,ry,col,ink,3)
    oval(c,260,609,121,75,None,cream,9)
    oval(c,260,609,17,10,'#f8bc49')
    pot(c)
def sat(x):
    return min(max(x,0),1)
def smooth(f,a,b):
    v=sat((f-a)/(b-a))
    return v*v*(3-2*v)
def slide(f,a,b,acc=4):
    # Constant acceleration to release, then constant friction to rest.
    t=sat((f-a)/(b-a))
    r=acc/(b-a)
    return t*t/r if t<r else 1-(1-t)**2/(1-r)
def blend(p,q,t):
    return tuple(i+(j-i)*t for i,j in zip(p,q))
def ik(x,y,s,tx,ty,side):
    return pam_mf.ik(side,(tx-x)/s,(ty-y)/s+pam_mf.HY)
def render(f,scale):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,540*scale,960*scale)
    s.set_device_scale(scale,scale)
    c=cairo.Context(s)
    k=kit.Ctx(c,0)
    client_ps.booth_room(k,540,960,598,425)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    d=slide(f,7,30,4)
    p=slide(f,75,105,5)
    dx,dy=blend((151,459),(187,609),d)
    px,py=blend((369,456),(260,609),p)
    lift=smooth(f,34,48)
    drop=smooth(f,125,140)
    preen=lift*(1-drop)
    dlook=blend((.75,1.4),(0,0),smooth(f,30,36))
    dlook=blend(dlook,(.95,1.5),smooth(f,101,107))
    dface='smug' if 39<=f<102 else 'neutral'
    plook=blend((-.3,1.3),(-1.1,1.1),smooth(f,76,99))
    plook=blend(plook,(-1.45,-.35),smooth(f,112,118))
    ydon=239-11*preen+4*smooth(f,8,11)*(1-smooth(f,11,19))
    ypam=250+4*smooth(f,74,79)*(1-smooth(f,80,87))
    ds,ps=1.54,1.41
    dfx=153
    pfx=384
    dpose=blend((-9,0)+ik(dfx,ydon,ds,187+5*smooth(f,7,11),420+24*smooth(f,7,11),1),
                (-9,0)+ik(dfx,ydon,ds,184,378,1),smooth(f,12,21))
    dpose=blend(dpose,(-53,145,53,-145),preen)
    pp=( -8,0 )+ik(pfx,ypam,ps,439-25*smooth(f,61,75)-18*smooth(f,75,80),391+26*smooth(f,61,75)+24*smooth(f,75,80),1)
    pp=blend(pp,(-8,0)+ik(pfx,ypam,ps,443,368,1),smooth(f,81,96))
    # Keep whole near arms in the foreground on the two releases.
    # Record one Cairo group per arm, once. This leaves torsos behind the rail.
    near=[]
    def capture(fn):
        def draw(kk,sx,*params,**kw):
            if sx<=0:
                return fn(kk,sx,*params,**kw)
            c.push_group()
            result=fn(kk,sx,*params,**kw)
            near.append((c.get_matrix(),c.pop_group()))
            return result
        return draw
    old_arm=acts_ob.arm
    acts_ob.arm=capture(old_arm)
    try:
        don_ps.don(k,dfx,ydon+ds*302,ds,dpose,face=dface,look=dlook,hands=('fist','fist') if preen>.48 else ('quiet','quiet'))
    finally:
        acts_ob.arm=old_arm
    old_arm=kit.arm
    kit.arm=capture(old_arm)
    try:
        pm_ps.pam(k,pfx,ypam+ps*272,ps,pose=pp,face='neutral',look=plook,mug=False)
    finally:
        kit.arm=old_arm
    table(c)
    assert len(near)==2
    for m,pattern in near:
        c.save()
        c.set_matrix(m)
        c.set_source(pattern)
        c.paint()
        c.restore()
    chip(c,dx,dy,32,'#2757ac',d*.63)
    chip(c,px,py,32,'#92449b')
    da_cups.mug(k,px,py+1,1.83,handle=1,kind='mustard')
    s.flush()
    return s
if __name__=='__main__':
    keys=(0,11,25,48,72,80,90,105,115,142)
    if a.film:
        wh=f'{540*a.scale}x{960*a.scale}'
        args=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',wh,'-r','30','-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-movflags','+faststart',str(a.out/'UptimeZ_S02_The_Coaster.mp4')]
        proc=subprocess.Popen(args,stdin=subprocess.PIPE)
    for f in (range(150) if a.film else keys):
        frame=render(f,a.scale)
        if f in keys:
            frame.write_to_png(str(a.out/f'coaster_{f:03d}.png'))
        if a.film:
            proc.stdin.write(frame.get_data())
    if a.film:
        proc.stdin.close()
        if proc.wait()!=0:
            raise RuntimeError('ffmpeg encode failed')
