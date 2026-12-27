import sys; sys.path.insert(0,'../../../01-corporate-paradise/film/voices'); import balsas_f1 as b, numpy as np, soundfile as sf, json
SR=24000
L=[('diva','J',"What a diva!",1.0,2.2,1),('today','J',"Today: Sofia!",1.0,1.4,0),('bug','J',"Bug in My Sobriety!",1.02,1.6,0),('eyes','J',"Those eyes!",.88,2.4,1),('eyesF','F',"I have eyes.",.92,0,-1),('not','J',"Not like these!",.98,2.2,1),
('dress','J',"That dress!",.86,2.6,1),('apron','F',"I have an apron.",.92,0,-1),('nob','J',"Nobody wears it better!",1.0,1.8,0),('than','J',"Than Sofia!",.9,2.4,1),('five','J',"Five, out of five!",.92,2.6,2),('two','J',"Two.",.85,-1.5,-3),('lunch','F',"Lunch is over.",.86,-.6,0)]
o={}
for n,w,x,sp,st,db in L:
    a=b.line(x,b.FL if w=='F' else b.V['B'][0],sp); a=b.ps(a,st+(b.V['B'][1] if w=='J' else 0)); a=a/np.sqrt((a[np.abs(a)>.01]**2).mean())*.13*10**(db*.75/20); a=np.tanh(a*1.1)*.9; o[n]=a; print(n,round(len(a)/SR,2))
np.savez('balsai.npz',**o); sf.write('v.wav',np.concatenate([np.concatenate([a,np.zeros(SR//2)]) for a in o.values()]),SR)
