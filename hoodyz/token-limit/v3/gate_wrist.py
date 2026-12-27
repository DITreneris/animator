"""Every frame: the angle between the forearm and the hand (Hoody). Fails above 35 degrees."""
import sys,importlib; from math import *
sys.dont_write_bytecode=True; F=importlib.import_module(sys.argv[1] if len(sys.argv)>1 else 'film'); import stage
rec=[]; last=[0.,(0,0)]
sl,hd=stage.sleeve,stage.hand
def sleeve(c,sh,wr,side,cuff=True,k=1.): w,a=sl(c,sh,wr,side,cuff,k); last[:]=[a,w]; return w,a
def hand(c,k,at,ang,mir=False,z=1.):
    if hypot(at[0]-last[1][0],at[1]-last[1][1])<12 and k not in('pinchF',): rec.append((k,abs(degrees(atan2(sin(ang-last[0]),cos(ang-last[0]))))))
    hd(c,k,at,ang,mir,z)
import frames
for m in(stage,frames,F): m.sleeve=sleeve; m.hand=hand
W={}
for n in range(0,F.N,3):
    rec.clear(); F.frame(n); i=max(k for k in range(len(F.S)) if F.ST[k]<=n)
    for k,b in rec:
        q=(F.S[i][0],k); W[q]=max(W.get(q,0),b)
bad=0
for (s,k),b in W.items():
    if b>35: bad+=1
    print(('FAIL ' if b>35 else 'ok   ')+f'{s:18s}{k:8s}{b:5.0f}')
print('GATE','FAIL' if bad else 'PASS',bad)
