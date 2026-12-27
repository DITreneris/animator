"""How my_ai_limit.wav was made (take v1: speed .68). Needs kokoro_onnx, sherpa_onnx and their models in $KOK."""
import subprocess,numpy as np,soundfile as sf,sherpa_onnx,os
from kokoro_onnx import Kokoro
from scipy import signal
M=os.environ['KOK']; k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin'); D=M+'/sherpa-onnx-whisper-base.en/base.en-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='en',task='transcribe')
C='asetrate=24000*1.35,aresample=24000,aecho=0.8:0.5:20:0.22,highpass=f=90'
def asr(x):
    s=R.create_stream(); s.accept_waveform(16000,signal.resample_poly(x,1,3).astype('f4')); R.decode_stream(s); return s.result.text.strip()
n=0
for t in ("You've reached your token limit!","You've reached your token limit.","You have reached your token limit!"):
    for sp in (.62,.68,.74,.8):
        a,sr=k.create(t,speed=sp,voice='am_puck',lang='en-us'); nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-120):nz[-1]+1500]; sf.write('raw.wav',a,sr); f=f'v{n}.wav'; n+=1
        subprocess.run(['ffmpeg','-y','-v','error','-i','raw.wav','-af',C,'-ar','48000','-ac','1',f],check=True); x,_=sf.read(f); print(f,sp,t,round(len(x)/48000,2),'->',asr(np.r_[np.zeros(4800),x,np.zeros(9600)]))
