"""Dad: his voice B (dh_voices). The thief: bm_daniel (PROPOSED, Tomas has not picked). KOKORO_DIR=... python3 voices.py"""
import os,sys; D=os.path.dirname(os.path.abspath(__file__))+"/"; S="/home/claude/ag/e04/uptimez/src"; sys.path.insert(0,S); os.chdir(S)
import numpy as np, soundfile as sf, sound_on as so, dh_voices as dv; SR=so.SR
def trim(a): i=np.where(np.abs(a)>.01)[0]; return a[max(0,i[0]-600):i[-1]+2600]
def rs(a): return np.interp(np.linspace(0,len(a)-1,int(len(a)*SR/24000)),np.arange(len(a)),a)
for sp in (.95,.88): a=trim(rs(np.asarray(so.si.K.create("Are you open?",voice="bm_daniel",speed=sp,lang="en-gb")[0],float))); a=a/np.sqrt((a**2).mean())*.11; sf.write(D+"voices/thief_open_%d.wav"%(sp*100),a,SR); print("thief",sp,len(a)/SR)
a=dv.father_line("No."); a=a/np.sqrt((a**2).mean())*.13; sf.write(D+"voices/dad_no.wav",a,SR); print("dad",len(a)/SR,SR)
