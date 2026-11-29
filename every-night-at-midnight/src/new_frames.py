# Places the six frames generated on 29 Nov on the clean stage -> newframes.npz
#   0034a: the cloak slid to her hips (between 0033 and 0034)
#   0004a, 0004b: the devil forming behind her (dome, horn stubs)
#   0009a-c: her head going under the teeth (between 0009 and 0010)
import numpy as np, cv2, json
from PIL import Image
from scipy import ndimage as ndi
from segw import to_window, seg
from place2 import onplate
from spin import smoke_layer
SRC='../sources/'
plate=np.load('cleanplate.npy').astype(np.float32)
L=open('seq11.txt').read().split()
def ref(k): return np.asarray(Image.open(f'out11/f{L.index(k):02d}.png').crop((9,429,1071,1491))).astype(np.float32)
def src(k): return to_window(np.array(Image.open(SRC+f'valsas_{k}.png').convert('RGB')).astype(np.float32))
fg=lambda a: np.abs(a-plate).max(2)>25
def register(c,r,mask):
    g=lambda a: cv2.GaussianBlur(cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2GRAY),(0,0),2).astype(np.float32)
    s=0.25; small=lambda a: cv2.resize(a,None,fx=s,fy=s)
    for mode in (cv2.MOTION_AFFINE,cv2.MOTION_TRANSLATION):
        try:
            W=np.eye(2,3,dtype=np.float32)
            _,W=cv2.findTransformECC(small(g(r)),small(g(c)),W,mode,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-6),cv2.resize(mask.astype(np.uint8),None,fx=s,fy=s),5); break
        except cv2.error: W=np.eye(2,3,dtype=np.float32)
    W[:,2]/=s; return W
def place_region(k,refs,regref):
    c=src(k); r=R[regref]; W=register(c,r,ndi.binary_dilation(fg(r),iterations=10))
    cw=cv2.warpAffine(c,W,(1062,1062),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    reg=ndi.binary_dilation(np.logical_or.reduce([fg(R[q]) for q in refs]),iterations=30)
    B=(~reg).astype(np.float32)
    num=np.stack([ndi.gaussian_filter(cw[...,j]*B,40) for j in range(3)],2); den=ndi.gaussian_filter(B,40)[...,None]+1e-6
    m=(np.abs(cw-num/den).max(2)>22)&reg
    m=ndi.binary_opening(m,iterations=2); m=ndi.binary_closing(m,iterations=4); m=ndi.binary_fill_holes(m)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=np.isin(lab,[i+1 for i,v in enumerate(sz) if v>3000])
    a=ndi.gaussian_filter(m.astype(np.float32),1.5)[...,None]
    return np.clip(plate*(1-a)+cw*a,0,255)
def place_cloak(k):
    J=json.load(open('../src/scales.json')); s=J['S']['0034']; M=J['M']['0034']; w=J['Wt']['0034']; TOE=(898.0,546.0)
    c=src(k); m=seg(c); a=ndi.gaussian_filter(m.astype(np.float32),1.0)
    ys,xs=np.where(m); bot=ys.max(); top=ys.min(); toex=xs[ys>=bot-4].mean()
    ty=M['bot']+w*(TOE[0]-M['bot']); tx=M['toex']+w*(TOE[1]-M['toex']); sc=s*(M['bot']-M['top'])/(bot-top)
    A=np.array([[sc,0,tx-sc*toex],[0,sc,ty-sc*bot]],np.float32)
    cw=cv2.warpAffine(c,A,(1062,1062),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    aw=np.clip(cv2.warpAffine(a,A,(1062,1062)),0,1)[...,None]
    return np.clip(plate*(1-aw)+cw*aw,0,255)
R={'t19':onplate('0042',False,smoke_layer('0003_05'),1.109),'0004':ref('0004'),'0009':ref('0009'),'0010':ref('0010')}
out={'0034a':place_cloak('0034a')}
for k in ('0004a','0004b'): out[k]=place_region(k,['t19','0004'],'0004')
for k in ('0009a','0009b','0009c'): out[k]=place_region(k,['0009','0010'],'0010')
np.savez('newframes.npz',**{k:v.astype(np.uint8) for k,v in out.items()})
print('newframes', list(out))
