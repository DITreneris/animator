"""E10 step 5: seven lines from the season's voices. Don am_onyx, Dad voice B, the guard am_michael -4 (Coming to the Meeting)"""
import os,sys,difflib,re
os.environ['KOKORO_DIR']='/home/claude/e10ref/kdir'; S='/home/claude/animator/uptimez/src'; sys.path.insert(0,S); os.chdir(S)
import numpy as np,soundfile as sf,dh_voices as dv,sherpa_onnx
O='/home/claude/e10ref/voices/'; SR=48000; d='/home/claude/models/sherpa-onnx-whisper-base.en/'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'base.en-encoder.int8.onnx',decoder=d+'base.en-decoder.int8.onnx',tokens=d+'base.en-tokens.txt')
def hear(a):
    a=np.r_[np.zeros(14000),a,np.zeros(20000)]; x=np.interp(np.arange(0,len(a),3),np.arange(len(a)),a).astype(np.float32); s=R.create_stream(); s.accept_waveform(16000,x); R.decode_stream(s); return s.result.text.strip()
N=lambda t:re.sub(r'[^a-z ]','',t.lower())
def tight(a,th=.02):
    a=np.asarray(a,float); i=np.where(np.abs(a)>th*np.abs(a).max())[0]; return a[max(i[0]-900,0):i[-1]+2400]
def lev(a): a=a/np.sqrt((a**2).mean())*.1; return np.clip(a,-.95,.95)
DON=lambda sp,sm=0:('am_onyx',sp,sm,''); GUARD=lambda sp:('am_michael',sp,-4.,''); DAD=lambda sp:(dv.FATHER['B'][0],sp,-3.,'')
L=dict(like=("You know what I like about you?",[DAD(s) for s in (.88,.94,.84)]),finish=("You let me finish a",[DAD(s) for s in (.88,.94,.84)]),dad=("Dad!",[DON(s,z) for z in (2.,1.,3.) for s in (.80,.70,.90)]),sentence=("Sentence.",[DAD(s) for s in (.84,.78,.90)]),earned=("I earned this.",[DON(s) for s in (.88,.82,.94)]),rules=("Then you know the rules.",[DON(s) for s in (.94,.88,1.)]),im_don=("I'm Don.",[DON(s) for s in (.90,.96,.84)]),inside=("Don's already inside.",[GUARD(s) for s in (.90,.96,.86)]),fan=("A fan!",[DON(s,1.) for s in (.86,.92,.80)]),interrupt=("You never interrupt.",[DAD(s) for s in (.84,.90,.80)]),
 owner=("I'm the owner.",[DAD(s) for s in (.90,.80,.86,.94,.78)]),owner_in=("Owner's already inside.",[DON(s) for s in (.90,.96,.86)]),
 fin_a=("Finally.",[DON(s) for s in (.80,.86,.74)]),tal_a=("Talent.",[DON(s) for s in (.80,.86,.74)]),fin_b=("Finally!",[DON(s,1.5) for s in (.90,.84,.96)]),tal_b=("Talent!",[DON(s,z) for z in (1.5,1.,.5) for s in (.90,.78,1.,.70)]),fin_c=("Finally...",[DON(s,-1.) for s in (.70,.76,.82)]),tal_c=("Talent.",[DON(s,z) for z in (-1.,-.5,0) for s in (.66,.74,.80,.86,.92)]))
L['ruleis']=('Rules are rules.',[GUARD(s) for s in (.90,.96,.86,1.0)])
for n,(t,sp) in L.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    best=None
    for s in sp:
        a=tight(dv.one(s,t)); h=hear(a); q=difflib.SequenceMatcher(None,N(t),N(h)).ratio()
        if best is None or q>best[0]+.01: best=(q,a,s,h)
    q,a,s,h=best; sf.write(O+n+'.wav',lev(a).astype(np.float32),SR); print('%-9s %.2fs speed %.2f  %.2f  %s'%(n,len(a)/SR,s[1],q,h),flush=True)
