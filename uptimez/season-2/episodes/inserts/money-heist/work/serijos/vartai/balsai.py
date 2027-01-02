"""G5 kalba: Whisper base.en kiekvienai replikai galutiniame miksaže.  python3 balsai.py"""
import subprocess,numpy as np,sherpa_onnx,difflib,re
H="/home/claude/models/asr/sherpa-onnx-whisper-base.en/base.en-"; R=sherpa_onnx.OfflineRecognizer.from_whisper(H+"encoder.onnx",H+"decoder.onnx",H+"tokens.txt",num_threads=1)
L={"gu":[("Guard this.",.5,1.6),("Shh!",6.0,7.0),("Vote Cain!",9.3,10.7),("Zero results.",12.3,13.4),("Perfetto.",16.9,17.8),("Perfect.",19.0,20.3)],"os":[("One sip.",0,1.0),("Perfetto.",1.2,2.2),("Basta!",9.0,9.95),("Okay.",10.7,11.7)],
"gd":[("Vote Cain!",2.4,3.9),("Safe?",4.5,5.5),("Obviously.",5.4,6.7),("Open wide!",9.0,10.3),("Perfetto.",15.1,16.2),("Nothing ever happens here.",16.9,18.9)],
"nm":[("Who stole the bag?",0,1.5),("Me.",1.5,2.3),("I'm asleep.",3.5,4.7),("Whose is this?",8.6,10.2),("Ask him.",10.2,11.1),("Not mine!",11.2,12.4),("We're open.",19.9,21.2)]}
n=lambda s:re.sub("[^a-z]","",s.lower())
for f,q in L.items():
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","/home/claude/ag/heist/serijos/vartai/%s.mp4"%f,"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True).stdout,np.float32)
    for w,s,e in q:
        b=("",-1)
        for d in (0,.15,-.15,.3):
            x=a[int(max(0,s+d)*16000):int((e+d)*16000)]; x=np.r_[np.zeros(4800,np.float32),x*.8/max(.05,np.abs(x).max()),np.zeros(9600,np.float32)]; z=R.create_stream(); z.accept_waveform(16000,x); R.decode_stream(z); t=z.result.text.strip(); c=difflib.SequenceMatcher(None,n(w),n(t)).ratio(); b=max(b,(t,c),key=lambda k:k[1])
        print(f,"%-28s %-34s %3d %%"%(w,b[0],100*b[1]))
