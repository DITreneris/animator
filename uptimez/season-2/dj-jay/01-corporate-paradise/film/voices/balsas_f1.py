import os,sys,json,subprocess,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K=os.path.expanduser('~/kokoro/');k=Kokoro(K+'kokoro-v1.0.onnx',K+'voices-v1.0.bin');SR=24000
g=k.get_voice_style
V={'A':(g('am_liam')*.6+g('am_echo')*.4,0.6),'B':(g('am_eric')*.7+g('am_michael')*.3,-0.8),'C':(g('am_echo')*.55+g('am_santa')*.45,0.0)}
FAST={'A':1.27,'B':1.16,'C':1.3}
FL=g('af_heart')
# kadras, kas, frazė, greitis, pustoniai, dB, pauzė po
SONG=.45+6.55+1.75+.35
L=[(1,'J',"There you go, sweetheart.",1.0,-.5,-5,.5),
(2,'J',"@həlˈoʊːː, sˈɪɾi!|Hello, city!",.92,1.8,0,.1),(2,'J',"DJ Jay, on The Lunch Break!",1.05,1.1,1,.15),
(3,'J',"Today, we're listening to UptimeZ!",1.08,1,0,.08),(3,'J',"Corporate Paradise!",.95,1.4,0,.2),(3,'J',"World premiere!",.88,2.6,2,SONG),
(4,'J',"Nothing happened.",.92,-1.2,-2,.8),
(5,'J',"A fight, with paperwork?!",.95,2,1,.85),
(6,'J',"Too realistic.",.88,-1,-2,.45),
(7,'J',"Ninety nine point nine percent up time.",1.12,.4,-1,1.0),
(8,'J',"Well.",.9,-1.5,-3,.3),(8,'J',"There's the zero point one.",.95,-1.5,-3,.6),
(9,'J',"Anyway!",.98,1.6,0,.15),(9,'J',"Final score!",1.0,1.4,0,.2),(9,'J',"Two, out of five!",.92,2.4,2,.35),
(10,'J',"Jay out!",.9,1.6,1,2.2)]
def ps(a,st,x=1):
    if abs(st)<.05: return a
    r=2**(st/12);sf.write('/tmp/i.wav',a,SR)
    subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/i.wav','-af',f'asetrate={SR*r},aresample={SR},atempo={1/r}','/tmp/o.wav'],check=True)
    return sf.read('/tmp/o.wav',dtype='float32')[0]
def line(t,v,sp):
    if t[0]=='@': a,_=k.create(t[1:].split('|')[0],voice=v,speed=sp,is_phonemes=True)
    else: a,_=k.create(t.replace('UptimeZ','Uptime Zee'),voice=v,speed=sp,lang='en-us')
    n=np.where(np.abs(a)>.008)[0];a=a[max(0,n[0]-300):n[-1]+1400].astype('float32')
    f=300;a[-f:]*=np.linspace(1,0,f);return a
if __name__=='__main__':
    for nm,(v,b) in [('B',V['B'])]:
        out=[];t=0;T=[]
        for kd,w,x,sp,st,db,p in L:
            pass
            a=line(x,FL if w=='F' else v,sp);a=ps(a,st+b if w=='J' else st)
            a=a/np.sqrt((a[np.abs(a)>.01]**2).mean())*.13*10**(db*.75/20)
            T.append((kd,w,x.split('|')[-1],round(t,2),round(t+len(a)/SR,2)));out+=[a,np.zeros(int(p*SR),'float32')];t+=len(a)/SR+p
        y=np.concatenate(out);y=np.tanh(y*1.1)*.9
        sf.write(f'F1.wav',y,SR);json.dump(T,open(f'F1.json','w'))
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'F1.wav','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-b:a','192k',f'DJ_Jay_balsas_F1.mp3'],check=True)
        print(nm,round(t,1),[(q[0],q[3]) for i,q in enumerate(T) if i==0 or T[i-1][0]!=q[0]])
