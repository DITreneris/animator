"""Going Down, the fourth patch (2 Jan 2027), on top of s3/v3/pataisymai_4c.py (which stands on 4b and 4): no older file is touched. The same commands:
   . /tmp/cv/env.sh; OW=540 python3 pataisymai_4d.py OUT.mkv a-b | python3 pataisymai_4d.py SHEET.png t,t,t        OFFD=1,2 leaves blocks out
4c itself: the short rope end is tied to the desk, Pam's cup is empty from the start."""
import sys,os,math; A4="/home/claude/ag/heist/serijos/"; sys.path[:0]=[A4+"s3/v3",A4+"bendri/v2"]
import pataisymai_4c as P4c,daiktai_v2 as D2,cv2,numpy as np; G,K4,b=P4c.G,P4c.K4,P4c.b; T=G.T; OFFD={int(x) for x in os.environ.get("OFFD","").split(",") if x}
# 1. Cain's YES. poster hangs on his wall (the drawing of s5/v3/nm_v3.py yes_things, without the pile of stickers); it is part of the painted room, so people, light and curtain treat it as the wall
PX,PY=120,13                                                 # its place in the window: to the right of him, clear of his face and of every bubble
if 1 not in OFFD:
    x,y=G.CX[0]+PX,G.RY[1]+PY
    def poster(c):
        c.rectangle(x,y,43,57); G.fill(c,(.97,.96,.92),2.4); c.rectangle(x+2.5,y+46,19,8); c.set_source_rgb(.13,.27,.66); c.fill(); c.rectangle(x+21.5,y+46,19,8); c.set_source_rgb(.84,.15,.17); c.fill()
    _p=K4._pt(b.PL.astype(np.float32).copy(),poster); _k=36/250.; _s=D2.sticker(_k*G.Z); _p=K4._st(_p,_s,1/G.Z,_s.shape[1]/2,_s.shape[0]/2,x+21.5,y+24); _w=K4.win(b.PL,0,1); b.PL[_w]=_p[_w]
# 2. at the end her cup is full again and steams: she has poured a second one          from 19.92 s (she is in the picture from 20.3 s); before that it stays empty
if 2 not in OFFD:
    empty=b.cup; FULL=[False]; b.cup=lambda im,x,y:(P4c.cup_ if FULL[0] else empty)(im,x,y); Q_old=G.Q; full4_=G.full4
    def full4(*a,**k):
        FULL[0]=NOWQ[0]
        try: return full4_(*a,**k)
        finally: FULL[0]=False
    NOWQ=[False]; G.full4=full4
    def steam(c,t):
        """two thin curls over the cup, three drawings, a new one every eight frames: they rise and bend the other way"""
        k=int(t*G.FPS+.01)//8%3; X,Y=G.CX[0]+146,G.b_(0)-52-30
        for dx,h,q in ((-5,21,0),(5,26,1)):
            s=(1,.25,-1)[(k+q)%3]*4.2; up=(0,1.5,3)[(k+q)%3]; c.new_path(); c.move_to(X+dx,Y-up); c.curve_to(X+dx-s*1.6,Y-up-h*.36,X+dx+s*1.6,Y-up-h*.64,X+dx,Y-up-h); c.set_source_rgba(.80,.84,.92,.85); c.set_line_width(2.6); c.stroke()
    def Q(t):
        NOWQ[0]=True; im=Q_old(t); NOWQ[0]=False; return K4._pt(im,lambda c:steam(c,t))
    G.Q=Q
# 3. the short rope end hangs from her fist in the dim window too (4c drew it only while her window was lit)          2.5-6.3, 16.8-17.9, 20.3-23.1 s
if 3 not in OFFD:
    pw=K4.pamwin
    def pamwin(im,act=True):
        r=pw(im,True)
        if not act: s=K4.win(r,0,0); r[s]=r[s]*.50+K4.SHADE*.16
        return r
    K4.pamwin=G.pamwin=pamwin
if __name__=="__main__": import textwrap; exec(textwrap.dedent(open(P4c.P4._src).read().split('if __name__=="__main__":')[1]),G.__dict__)
