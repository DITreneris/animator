"""Pam „Okay.“ (Kokoro bf_emma, vietoje, 0 kreditų): švarus įrašas be skiemens priekyje; tikrina atpažintuvas."""
import sys; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_2/v9")
from balsas import *; O="/home/claude/ag/heist/serijos/s3/v13/balsai/"
def gryna(a,sr):
    w=sr//200; e=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,len(a)-w,w)]); q=np.nonzero(e>e.max()*.10)[0]; x=a[max(0,q[0]-1)*w:min(len(a),(q[-1]+10)*w)].copy(); n=int(.006*sr); x[:n]*=np.linspace(0,1,n); x[-4*n:]*=np.linspace(1,0,4*n); return x
if __name__=="__main__":
    o,sr=sf.read("/home/claude/ag/heist/serijos/s3/v6/balsai/okay.wav"); print("dabar",round(len(o)/sr,2),repr(hear(o,sr))); e=[round(float(np.sqrt((o[i:i+sr//50]**2).mean())),3) for i in range(0,len(o)-sr//50,sr//50)]; print(e); i=0
    for t in ("Okay.","Okay","O.K.","Oh-kay.","Okay. Okay."):
        for s in (.85,.95,1.05):
            a,r=K.create(t,voice="bf_emma",speed=s,lang="en-gb"); a=gryna(a,r); a=a/np.abs(a).max()*.85; sf.write(O+"okay_%02d.wav"%i,a,r); print("%02d"%i,t,s,round(len(a)/r,2),repr(hear(a,r)),repr(hear(np.r_[a,np.zeros(r)],r))); i+=1
