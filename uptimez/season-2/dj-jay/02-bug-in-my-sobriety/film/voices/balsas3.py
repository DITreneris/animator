# v2 balsai: Jay svajoja (lėčiau, aukščiau), Flora kas eilutę šaltesnė (lygiau, žemiau, lėčiau)
import sys; sys.path.insert(0,'../../../01-corporate-paradise/film/voices'); import balsas_f1 as b, numpy as np, soundfile as sf, sherpa_onnx
SR=24000; d='/home/claude/models/asr/sherpa-onnx-whisper-base.en/base.en-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
def asr(a): s=R.create_stream(); s.accept_waveform(SR,np.concatenate([np.zeros(6000),a,np.zeros(9000)]).astype('float32')); R.decode_stream(s); return s.result.text.strip()
o={k:v for k,v in np.load('balsai.npz').items()}
T={'eyes':('J',["Ohh, those eyes!","Oh... those eyes!","Ohhh! Those eyes!"],.84,2.6,1),'eyesF':('F',["I have eyes.","I have eyes!"],.9,.7,-1),'not':('J',["Not like THESE!","Not like, these!"],.88,2.6,1),
'dress':('J',["And that dress!","And that... dress!"],.82,2.8,1),'apron':('F',["I have an apron."],.88,0,-1),'nob':('J',["Nobody wears it better!","Nobody, wears it better."],.9,2.2,0),
'than':('J',["Than Sofía!","than Sofia!","Better than Sofia!","Than Soh-fee-ah!"],.82,3,2),'five':('J',["Five, out of five!","Five out of five!"],.88,3,2),'two':('J',["Two.","Two!"],.85,-1.5,-3),'lunch':('F',["Lunch is over."],.8,-1.4,-1)}
for n,(w,X,sp,st,db) in T.items():
    for j,x in enumerate(X):
        a=b.line(x,b.FL if w=='F' else b.V['B'][0],sp); a=b.ps(a,st+(b.V['B'][1] if w=='J' else 0)); a=a/np.sqrt((a[np.abs(a)>.01]**2).mean())*.13*10**(db*.75/20); a=np.tanh(a*1.1)*.9; e=np.where(np.abs(a)>.006)[0]; a=a[max(0,e[0]-300):e[-1]+1200]; o[f'{n}#{j}']=a; print(n,j,round(len(a)/SR,2),'|',x,'->',asr(a),flush=True)
np.savez('balsai3_v.npz',**o)
