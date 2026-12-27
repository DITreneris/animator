"""E03 / Ruby TV terrace: the four picked lines. Ruby af_sarah (her voice), Father = dh_voices voice B (am_onyx+bm_george .45, x.84, -3 st). Dry, tight."""
import os,sys,re,difflib,numpy as np,soundfile as sf,scipy.signal as sg,kokoro_onnx,sherpa_onnx as so
D="/home/claude/models/kokoro"; A="/home/claude/models/asr/sherpa-onnx-whisper-base.en/base.en-"; SR=24000
def hear_(): return so.OfflineRecognizer.from_whisper(encoder=A+"encoder.int8.onnx",decoder=A+"decoder.int8.onnx",tokens=A+"tokens.txt",num_threads=2)
def hear(R,a,r=SR):
    s=R.create_stream(); q=np.interp(np.arange(int(len(a)*16000/r))/16000,np.arange(len(a))/r,a).astype(np.float32); s.accept_waveform(16000,q); R.decode_stream(s); return s.result.text.strip()
def tight(a,th=.02): i=np.nonzero(np.abs(a)>th*np.abs(a).max())[0]; a=a[max(0,i[0]-240):i[-1]+900].copy(); a[-700:]*=np.linspace(1,0,700); return a
norm=lambda t:re.sub('[^a-z ]','',t.lower().replace("i am","im"))
L=dict(friend=("I have a friend.","ruby",(.98,1.03,.94)),thoughtful=("How thoughtful.","ruby",(.88,.92,.84)),forgive=("I forgive her.","ruby",(.90,.94,.86)),paying=("I'm paying her.","dad",(.84,.88,.80)))
if __name__=="__main__":
    import glob; m=glob.glob(D+"/*.onnx"); K=kokoro_onnx.Kokoro(m[0],D+"/voices-v1.0.bin"); R=hear_(); print(m)
    for n,(t,w,sp) in L.items():
        v="af_sarah" if w=="ruby" else (.55*K.get_voice_style("am_onyx")+.45*K.get_voice_style("bm_george")).astype(np.float32); best=None
        for s in sp:
            a,_=K.create(t,voice=v,speed=s,lang="en-us")
            if w=="dad": f=2**(-3/12); a=np.interp(np.arange(0,len(a),f),np.arange(len(a)),a)          # lower and slower, as so.pitch
            a=tight(a); h=[hear(R,x) for x in (np.r_[np.zeros(7000),a,np.zeros(9000)],np.r_[np.zeros(2400),a,np.zeros(2400)],np.r_[a,np.zeros(12000)])]; q=sum(difflib.SequenceMatcher(None,norm(t),norm(x)).ratio() for x in h)/3
            print(n,s,round(len(a)/SR,2),round(q,2),h,flush=True)
            if best is None or q>best[0]+.01: best=(q,a)
        a=best[1]; a=np.clip(a/np.sqrt((a**2).mean())*.1,-.95,.95); sf.write("voices/%s.wav"%n,a.astype(np.float32),SR)
