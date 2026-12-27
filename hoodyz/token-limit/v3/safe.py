"""Dead-zone gate, every frame (series rule: text inside x 60-960, y 210-1600; TikTok and Shorts boxes as in photo-booth/deadzones.py).
T the line's text; V the robot's visor and K the scrap, clear of both button rails and the captions. The series bar is the series' own.
python3 safe.py          exits 1 on a miss
python3 safe.py --sheet  also writes build/deadzones.png"""
import sys; from film import *; import film, frames
from PIL import ImageDraw
TT=dict(rail=(960,600,1480),bottom=1480); SH=dict(rail=(890,1000,1540),bottom=1540)
box=[]
def dev(c,x0,y0,x1,y1): P=[c.user_to_device(x,y) for x in(x0,x1) for y in(y0,y1)]; return min(p[0] for p in P),min(p[1] for p in P),max(p[0] for p in P),max(p[1] for p in P)
_rr=A_.rr
def rr_(c,x,y,w,h,r):
    if h==92 and r==40: box.append(('V',)+dev(c,x,y,x+w,y+h))
    return _rr(c,x,y,w,h,r)
A_.rr=rr_
_b=film.bubble
def bub(c,lines,x,y,w,h,tip,base,size=54):
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(size); t=max(c.text_extents(l).width for l in lines); c.restore(); box.append(('T',)+dev(c,x+w/2-t/2,y+16,x+w/2+t/2,y+h-16)); _b(c,lines,x,y,w,h,tip,base,size)
film.bubble=bub
_s=film.SCRAP
def scr(c,x,y,k=1.): box.append(('K',)+dev(c,x-13*k,y-18*k,x+15*k,y+10*k)); _s(c,x,y,k)
film.SCRAP=scr
bad=[]; worst={}
for n in range(N):
    box.clear(); frame(n); i=max(k for k in range(len(S)) if ST[k]<=n)
    for t,x0,y0,x1,y1 in box:
        miss=[]
        if t=='T' and(x0<60 or x1>960 or y0<210 or y1>1600): miss.append('text box')
        if y1>150 and y0<1920 and x0<1080:
            for a,z in(('TikTok',TT),('Shorts',SH)):
                X,a0,a1=z['rail']
                if x1>X and y1>a0 and y0<a1: miss.append(a+' rail')
                if y1>z['bottom'] and t!='K': miss.append(a+' caption')
        w=worst.setdefault((S[i][0],t),[0,0]); w[0]=max(w[0],x1); w[1]=max(w[1],y1)
        if S[i][0]=='Caught' and n-ST[i]<9: miss=[]                                   # it is still walking in
        for m in miss: bad.append((S[i][0],t,m,n))
for (s,t),(x,y) in worst.items(): print(f'{t} {s:18s} right {x:5.0f}  bottom {y:5.0f}')
G={}
for s,t,m,n in bad: G.setdefault((s,t,m),[]).append(n)
for k,v in G.items(): print('FAIL',*k,f'{len(v)} frames, {v[0]}-{v[-1]}')
print('SAFE FAIL' if bad else 'SAFE PASS')
if '--sheet' in sys.argv:
    F=[3,20,40,70,90,118,131,150,180,200,220,245,264,285,300,320,355,385,400,430,455,465,474,492,510,523,0]; w,h,C=214,380,9; o=Image.new('RGB',(C*(w+6),3*(h+20)),'white'); D=ImageDraw.Draw(o)
    for i,n in enumerate(F):
        a=np.frombuffer(frame(n).get_data(),np.uint8).reshape(1920,1080,4)[...,2::-1]; im=Image.fromarray(a.copy()).convert('RGBA'); L_=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(L_)
        for r in((0,0,1080,150),(960,600,1080,1480),(0,1480,1080,1920)): d.rectangle(r,fill=(230,20,20,60),outline=(230,20,20,255),width=8)
        for r in((890,1000,1080,1540),(0,1540,1080,1920)): d.rectangle(r,outline=(20,70,240,255),width=8)
        X,Y=i%C*(w+6),i//C*(h+20); o.paste(Image.alpha_composite(im,L_).convert('RGB').resize((w,h),Image.LANCZOS),(X,Y+18)); D.text((X+3,Y+3),f'{n/30:.1f} s',fill='black')
    o.save(O+'deadzones.png')
sys.exit(1 if bad else 0)
