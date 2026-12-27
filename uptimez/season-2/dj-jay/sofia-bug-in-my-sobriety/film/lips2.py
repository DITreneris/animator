"""mouth shapes by the words, song time. M closed, F teeth on the lip, A E I O U, N small, - rest"""
import paths as PT
import numpy as np
EV='''0.00- 1.31E 1.48N 1.58U 2.07A 2.30I 2.52F 2.62U 2.68I 2.73N 2.90A 3.16U 3.37N 3.43E 3.58N 3.95A 4.12U 4.24N 4.47E 4.62N 4.92M 4.99U 5.38F 5.48N 5.53E
5.59N 5.79E 5.93F 6.08U 6.24N 6.29A 6.46I 6.54N 6.70A 6.86I 6.95N 7.11U 7.80-
8.41U 8.69A 8.95O 9.05M 9.24A 9.67N 9.78I 9.86N 9.92M 10.00A 10.10I 10.14N 10.28O 10.36M 10.54U 10.58A 10.78I 10.87N 10.92E 11.62-
13.15A 13.23N 13.42I 13.62N 13.76U 13.94I 14.02N 14.22A 14.36I 14.42N 14.46E 14.52N 14.73A 14.94M 14.99A 15.15I 15.22M 15.50E 15.68I 15.88N 16.00-
16.82U 17.08A 17.40O 17.50M 17.62A 18.06N 18.15I 18.21N 18.27M 18.44A 18.58E 18.69N 18.94A 19.14I 19.22N 19.27E 20.40-
21.32E 21.46N 21.78U 21.83A 22.28F 22.36E 22.56N 22.61I 22.73N 22.88E 22.93M 23.12N 23.16A 23.41N 23.55A 23.66N 23.72E 24.20I 24.95-'''.split()
VOL=np.load(PT.HERE+'voice_level.npy')     # loudness of the separated voice, dB, 100 a second, film time 0...
def loud(t):return float(np.clip((VOL[min(len(VOL)-1,max(0,int(t*100)))]+33)/17,0,1))
LEAD=.045                                               # lips move a frame before the sound, as in life
SH={'M':(33,9,0,0),'-':(33,9,0,0),'F':(30,15,1,0),'N':(27,14,.6,0),'I':(35,19,1,.2),'E':(36,25,.8,.6),'A':(32,37,.5,1),'O':(24,31,0,.5),'U':(17,20,0,0)}
def track(n,fps=24,t0=0.):
    T=[(float(e[:-1])-t0,e[-1]) for e in EV];g=lambda i:max([k for k,(a,_) in enumerate(T) if a<=i/fps+LEAD],default=-1)
    return np.array([_c(i,T,fps) for i in range(n)]),np.array([g(i)<0 or T[g(i)][1] in 'M-' for i in range(n)])
def _c(i,T,fps):
    t=i/fps+LEAD;j=max([k for k,(a,_) in enumerate(T) if a<=t],default=-1)
    if j<0:return SH['-']
    cur=np.array(SH[T[j][1]],float);prv=np.array(SH[T[j-1][1]] if j else SH['-'],float);k=1 if T[j][1]=='M' else min(1,(t-T[j][0]+.03)/.075);cur=prv+(cur-prv)*k
    d=(T[j+1][0]-T[j][0]) if j+1<len(T) else 1;x=(t-T[j][0])/d
    if T[j][1] in 'AEIOU':cur=np.array(cur,float);cur[1]*=.50+.62*loud(t-LEAD+.02)
    return cur
def draw(c,X,Y,f,p,closed):                            # 1080 coordinates; f=1 is her close-up
    import props as PR
    rx,ry,te,tn=p[0]*2*f,p[1]*2*f,p[2],p[3];RED=(.84,.05,.12)
    if closed or ry<11*2*f:
        PR.rr(c,X-rx,Y-9*f*2,2*rx,18*f*2,9*f*2);c.set_source_rgb(*RED);c.fill();c.set_source_rgb(.45,.03,.08);c.set_line_width(max(2,5*f));c.move_to(X-rx*.72,Y);c.curve_to(X-rx*.3,Y+3*f,X+rx*.3,Y+3*f,X+rx*.72,Y);c.stroke();return
    w=8.5*2*f;ix,iy=rx-w*1.05,max(3.*f,ry-w)
    PR.ell(c,X,Y,rx,ry);c.set_source_rgb(*RED);c.fill()
    c.save();PR.ell(c,X,Y,ix,iy);c.clip();c.set_source_rgb(.30,.03,.07);c.paint()
    if tn>.1:PR.ell(c,X,Y+iy*1.02,ix*.72,iy*.62*tn);c.set_source_rgb(.88,.36,.38);c.fill()
    if te>.1:c.rectangle(X-ix,Y-iy,2*ix,min(iy*.95,(9+3*te)*f)*1.0+iy*.12);c.set_source_rgb(.99,.98,.95);c.fill()
    c.restore();c.set_source_rgb(1,.55,.55);c.set_line_width(3.2*f*2);c.set_line_cap(1);c.arc(X,Y,1,0,0);c.new_path();c.move_to(X-rx*.22,Y+ry-w*.48);c.line_to(X+rx*.12,Y+ry-w*.46);c.stroke()
