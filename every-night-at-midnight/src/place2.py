import sys
import numpy as np, cv2, json
from comp2 import composite, raw, comp
plate=comp.plate; TOE=(898.0,546.0)
J=json.load(open('../src/scales.json')); S=J['S']; MM=J['M']
def cut(k,mirror=False,smul=1.0):
    fr=raw(k); c,a=composite(k); a=a.copy(); a[:10]=0; a[:,:10]=0; a[:,-10:]=0; M=MM[k]; s=S[k]*smul
    w=J.get('Wt',{}).get(k,1.0)
    ty=M['bot']+w*(TOE[0]-M['bot']); tx=M['toex']+w*(TOE[1]-M['toex'])
    A=np.array([[s,0,tx-s*M['toex']],[0,s,ty-s*M['bot']],[0,0,1]],np.float64)
    if mirror: A=np.array([[-1,0,2*TOE[1]],[0,1,0],[0,0,1]])@A
    A=A[:2].astype(np.float32)
    fw=cv2.warpAffine(fr,A,(1062,1062),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    aw=np.clip(cv2.warpAffine(a.astype(np.float32),A,(1062,1062)),0,1)
    return fw,aw
def onplate(k,mirror=False,smoke=None,smul=1.0):
    fw,aw=cut(k,mirror,smul); out=plate.copy()
    if smoke is not None: col,sa=smoke; out=out*(1-sa[...,None])+col*sa[...,None]
    return np.clip(out*(1-aw[...,None])+fw*aw[...,None],0,255)
