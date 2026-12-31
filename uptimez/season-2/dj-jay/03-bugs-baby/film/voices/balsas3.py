"""balsai: Jay (B, am_eric+am_michael) ir Dad (am_onyx+bm_george), po kelis dublius; atpažinimas renkasi, kas girdisi"""
import os; H=os.path.dirname(os.path.abspath(__file__))+'/'
import sys,subprocess,numpy as np,soundfile as sf; sys.path.insert(0,H+'../../../01-corporate-paradise/film/voices')
import balsas_f1 as B, sherpa_onnx; k,g,SR=B.k,B.g,24000; VJ=B.V['B'][0]; VD=g('am_onyx')*.55+g('bm_george')*.45
d=os.environ.get('MODELS','/home/claude/models')+'/asr/sherpa-onnx-whisper-base.en/base.en-'; r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
def asr(a): s=r.create_stream(); s.accept_waveform(SR,np.concatenate([np.zeros(12000,'float32'),a.astype('float32')*.9,np.zeros(16000,'float32')])); r.decode_stream(s); return s.result.text.strip()
def dad(t,sp):
    a,_=k.create(t,voice=VD,speed=sp,lang='en-us'); e=np.convolve(np.abs(a),np.ones(240)/240,'same'); q=np.nonzero(e>e.max()*.03)[0]; a=a[max(0,q[0]-240):q[-1]+1000]; sf.write('/tmp/_g.wav',a,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_g.wav','-af','aresample=24000,rubberband=pitch=%f:formant=preserved'%2**(-3/12),'/tmp/_h.wav'],check=True); return sf.read('/tmp/_h.wav',dtype='float32')[0]
J={'today':(["Today we are watching...","Today, we are watching"],(1.05,1.0),.6),'hit':(["Don's new hit!","Don's, new hit!"],(.95,.88),1.8),'five':(["Five out of five!","Five, out of five!"],(1.0,.92),2.4),'best':(["Best song ever!","Best, song, ever!"],(.95,.88),2.0),'six':(["Six?","Six?!","Six!"],(.9,.8),3.0),'one':(["One?","One!","One?!"],(.9,.8),3.0)}
D={'boo':(["Boo.","Boo!","Boo..."],(.84,.75)),'money':(["My money.","My, money."],(.84,.92)),'visit':(["Visit him."],(.92,1.0))}
o={}
for n,(T,S,st) in J.items():
    for i,(t,s) in enumerate([(t,s) for t in T for s in S]): a=B.ps(B.line(t,VJ,s*1.05),st-.8); a=a/np.sqrt((a**2).mean())*.12; o[f'{n}#{i}']=a; print(n,i,round(len(a)/SR,2),asr(a))
for n,(T,S) in D.items():
    for i,(t,s) in enumerate([(t,s) for t in T for s in S]): a=dad(t,s); a=a/np.sqrt((a**2).mean())*.12; o[f'{n}#{i}']=a; print(n,i,round(len(a)/SR,2),asr(a))
np.savez(H+'balsai3.npz',**o)
