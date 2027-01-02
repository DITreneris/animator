"""Tomas's UPTIMEZ letters as the neon of PAYDAY (animator uptimez/payday/src/raides.py: its LIT/DARK/HALO and its flicker), laid flat over SEASON 2."""
import sys,types,numpy as np,cairo
from paths import UZ; sys.dont_write_bytecode=True
m=types.ModuleType('payday_paths'); m.UZ=UZ; sys.modules['payday_paths']=m; sys.path.append(UZ+'/payday/src'); import raides as R
B=[(3+1.8*i)/30 for i in range(7)]; SC=.53; X=[(R.s[i][0]+R.s[i][2]/2-R.W.shape[1]/2)*SC for i in R.ids]; Y=[(R.s[i][1]+R.s[i][3]/2-R.W.shape[0]/2)*SC for i in R.ids]
def draw(im,i,s=1.,cy=690,op=1.,glow=1.,ink=0):
    """im BGR uint8, i the title's own frame"""
    y0,y1=max(0,int(cy-330*s)),int(cy+330*s); q=np.dstack([im[y0:y1],np.full((y1-y0,1080),255,np.uint8)]).copy(); S=cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,1080,y1-y0); c=cairo.Context(S)
    for k in range(7 if ink else 0):       # the comic ink edge the other words have
        P=R.DARK[k]; W_,H_=P.get_width(),P.get_height()
        for q_ in range(24):
            c.save(); c.translate(540+X[k]*s+ink*np.cos(q_*np.pi/12),cy-y0+Y[k]*s+ink*np.sin(q_*np.pi/12)); c.scale(SC*s,SC*s); c.set_source_rgb(.15,.095,.08); c.mask_surface(P,-W_/2,-H_/2); c.restore()
    for k in range(7):
        L=R.level(k,i/30,B,-10.); W_,H_=R.DARK[k].get_width(),R.DARK[k].get_height(); c.save(); c.translate(540+X[k]*s,cy-y0+Y[k]*s); c.scale(SC*s,SC*s)
        def lay(P,p,al,o=None):
            if al*op<=.004: return
            c.save(); c.set_source_surface(P,-W_/2-p,-H_/2-p); c.get_source().set_filter(cairo.FILTER_BEST)
            if o is not None: c.set_operator(o)
            c.paint_with_alpha(min(1,al*op)); c.restore()
        lay(R.HALO[k],R.PAD,.62*L*glow,cairo.OPERATOR_SCREEN); lay(R.DARK[k],0,1); lay(R.LIT[k],0,L); lay(R.HALO[k],R.PAD,.16*L*glow,cairo.OPERATOR_SCREEN); c.restore()
    S.flush(); im=im.copy(); im[y0:y1]=q[...,:3]; return im
def sound(F,t,SR,lp):
    """each tube's tick and a short hum, the Z a little brighter"""
    for k,b in enumerate(B):
        n=int(.12*SR); u=np.arange(n)/SR; z=lp(2500,9000,n)*np.exp(-u*170)*.10+.030*np.sign(np.sin(2*np.pi*(240 if k<6 else 480)*u))*np.exp(-u*30); p=int((t+b)*SR); F[p:p+n]+=z[:,None]
