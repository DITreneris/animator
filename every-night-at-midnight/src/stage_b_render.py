import sys; import numpy as np, os, shutil, subprocess
from PIL import Image
from place2 import onplate
from spin import smoke_layer
from bridge import dist
import decor as build
L=open('seq11.txt').read().split()
W={l:np.asarray(Image.open(f'out11/f{i:02d}.png').crop((9,429,1071,1491))).astype(np.float32) for i,l in enumerate(L)}
sm=smoke_layer('0003_05')
W['T18']=onplate('0041',False,sm,1+0.109*17/18); W['T19']=onplate('0042',False,sm,1.109)
_nf=np.load('newframes.npz')
W['B1']=_nf['0034a'].astype(np.float32)
for lab,k in [('T20','0004a'),('T21','0004b'),('0009a','0009a'),('0009b','0009b'),('0009c','0009c')]: W[lab]=_nf[k].astype(np.float32)
from place2 import cut
from scipy import ndimage as ndi
PL=np.load('cleanplate.npy').astype(np.float32)
def devil_layer(img):
    R_,G_,B_=img[...,0],img[...,1],img[...,2]; lum=img.mean(2)
    m=(R_-B_>45)&(G_<112)&(lum<140)&(lum>50)&(np.abs(img-PL).max(2)>25)
    m[840:]=False
    m=ndi.binary_opening(m,iterations=2)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=np.isin(lab,[i+1 for i,v in enumerate(sz) if v>4000])
    f=ndi.binary_fill_holes(ndi.binary_closing(np.pad(m,60),iterations=40)[60:-60,60:-60])
    w=m.astype(np.float32)
    num=np.stack([ndi.gaussian_filter(img[...,k]*w,20) for k in range(3)],2); den=ndi.gaussian_filter(w,20)[...,None]+1e-4
    col=np.where(m[...,None],img,num/den)
    return col, ndi.gaussian_filter(f.astype(np.float32),2.0)
DOME=devil_layer(W['T20']); STUB=devil_layer(W['T21'])
def spinframe(k,smk,smul,sm_op,dev,dev_op):
    fw,aw=cut(k,False,smul); o=PL.copy()
    c,a=smoke_layer(smk); a=a*sm_op; o=o*(1-a[...,None])+c*a[...,None]
    c,a=dev; a=a*dev_op; o=o*(1-a[...,None])+c*a[...,None]
    return np.clip(o*(1-aw[...,None])+fw*aw[...,None],0,255)
DANCERS=[('0047',False)]+[(f'00{i}',True) for i in range(45,35,-1)]+[('0035',False)]+[(f'00{i}',False) for i in range(36,41)]+[('0041',False)]
AX,AY=546.0,835.0
def grow(dev,p):
    col,a=dev; sx=0.55+0.45*p; sy=0.25+0.75*p
    A=np.array([[sx,0,AX-sx*AX],[0,sy,AY-sy*AY]],np.float32)
    c2=cv2.warpAffine(col,A,(1062,1062),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a2=cv2.warpAffine(a,A,(1062,1062),flags=cv2.INTER_LINEAR)
    return c2,a2
import cv2
def spin2(i,dev,dev_op):
    k,mir=DANCERS[i-1]; fw,aw=cut(k,mir,1+0.109*(i-1)/18); o=PL.copy()
    c,a=dev; a=a*dev_op; o=o*(1-a[...,None])+c*a[...,None]
    return np.clip(o*(1-aw[...,None])+fw*aw[...,None],0,255)
for i in range(2,19):
    p=(i-1)/17.0
    W[f'T{i}']=spin2(i,grow(DOME,p),0.9*p**0.9 if i<18 else 1.0)
W['T19']=spin2(18,STUB,1.0) if False else spinframe('0042','0003_05',1.109,0.0,STUB,1.0)
from bridge import morph
W['M1']=morph(W['T21'],W['0004'],[0.5])[0]
W['M2']=morph(W['B1'],W['0034'],[0.5])[0]
seq=[]
for l in L:
    if l=='T1': continue
    seq.append(l)
    if l=='T17': seq+=['T18','T19','T21','M1']
    if l=='0009': seq+=['0009a','0009b','0009c']
    if l=='0033': seq+=['B1']+([] if os.environ.get('NOM2') else ['M2'])
def spread(n,total):
    base=[total//n]*n
    r=total-sum(base)
    for k in range(r): base[(k*n)//r]+=1
    return base
segs=[]
cur=[]
def segid(l):
    if l.startswith('T') or l=='M1': return 0
    if '0004'<=l[:4]<='0016': return 1
    if '0017'<=l[:4]<='0019': return 2
    return 3
TT={0:75,1:60,2:30,3:60}
T=[0]*len(seq)
for sid in range(4):
    ids=[k for k,l in enumerate(seq) if segid(l)==sid]
    for k,v in zip(ids,spread(len(ids),TT[sid])): T[k]=v
print(len(seq),'frames',sum(T)/30,'s')
acc=0
for l,tk in zip(seq,T):
    if l in ('T2','0004','0017','0020','0034'): print(l,'at %.2f s'%(acc/30))
    acc+=tk
n=len(seq); d=[dist(W[seq[i]],W[seq[(i+1)%n]]) for i in range(n)]
print(' '.join(f'{l}:{x:.1f}' for l,x in zip(seq,d) if l in ('T2','T19','0045')))
import frame as frm
def decor2():
    o=Image.fromarray(np.clip(frm.out,0,255).astype('uint8'))
    frm.title(o,'Cinzel.ttf',36,86,9,9,186,276)
    # small credit line under the title: inside the platforms' safe zone, same font, dimmer gold
    from PIL import ImageDraw, ImageFont
    d=ImageDraw.Draw(o); f=ImageFont.truetype(frm.F+'Cinzel.ttf',28); t='PROMPTANATOMY.APP'; tr=7
    ws=[d.textlength(c,font=f) for c in t]; x=540-(sum(ws)+tr*(len(t)-1))/2; asc=f.getbbox('M')[1]
    for c,w in zip(t,ws): d.text((x,372-asc),c,font=f,fill=(168,128,76)); x+=w+tr
    a=np.asarray(o).astype(float); frm.age_gold(a,0,429); frm.age_gold(a,429+1062,1920)
    return Image.fromarray(a.astype('uint8'))
D=decor2()
import cv2
rng=np.random.default_rng(7)
yy,xx=np.mgrid[:1920,:1080].astype(np.float32)
win=np.zeros((1920,1080),np.float32); win[429:1491,9:1071]=1
d1=np.sqrt(((xx-546)/380)**2+((yy-(429+560))/560)**2)
d2=np.sqrt(((xx-546)/340)**2+((yy-(429+895))/130)**2)
light=np.clip(1.2-0.6*np.clip(d1,0,1.6),0.5,1.12)
light=np.maximum(light,np.clip(1.08-0.5*np.clip(d2,0,1.6),0.5,1.05))
light=cv2.GaussianBlur(light,(0,0),25)
LM=(win*light+(1-win)*0.9)[...,None]
prng=np.random.default_rng(11); NP=70
P=dict(x0=prng.uniform(546-330,546+330,NP),y0=prng.uniform(470,1400,NP),ax=prng.uniform(6,22,NP),
       kx=prng.integers(1,3,NP),ky=prng.integers(1,3,NP),ph=prng.uniform(0,1,NP),ph2=prng.uniform(0,1,NP),
       r=prng.uniform(1.2,3.2,NP),br=prng.uniform(0.25,0.8,NP),kt=prng.integers(1,4,NP))
def dust(c,N=225):
    p=c/N; L=np.zeros((1920,1080),np.float32)
    for i in range(NP):
        fy=(p*P['ky'][i]+P['ph'][i])%1.0
        y=P['y0'][i]-fy*420
        x=P['x0'][i]+P['ax'][i]*np.sin(2*np.pi*(p*P['kx'][i]+P['ph2'][i]))
        b=P['br'][i]*np.sin(np.pi*fy)*(0.6+0.4*np.sin(2*np.pi*(p*P['kt'][i]+P['ph'][i])))
        cv2.circle(L,(int(x),int(y)),max(1,int(P['r'][i])),float(b),-1,lineType=cv2.LINE_AA)
    L=cv2.GaussianBlur(L,(0,0),1.6)*np.clip((LM[...,0]-0.6)/0.5,0,1)*win
    return L[...,None]*np.array([255,236,205],np.float32)*0.55
def grade(a):
    a=a*LM*np.array([1.03,0.97,1.0],np.float32)
    top=a[150:390]; gold=(top[...,0]>110)&(top[...,0]>top[...,2]+45)
    top[gold]=np.minimum(top[gold]*1.18,255)
    return a
import cv2
g=rng.normal(0,1,(1920,1080)).astype(np.float32)
paper=(cv2.GaussianBlur(g,(0,0),1.2)*9+cv2.GaussianBlur(rng.normal(0,1,(1920,1080)).astype(np.float32),(0,0),12)*30)[...,None]
LN=np.clip((LM[...,0]-0.6)/0.5,0,1)[...,None]
def light(img,c):
    ph=c%45; amp=0.05*(0.5+0.5*np.cos(2*np.pi*ph/45))**2
    img=img*(1+amp*LN)
    if 135<=c<=146:
        e=np.exp(-(c-135)/3.5)*0.9
        img=img*(1+np.array([0.16,-0.10,-0.12],np.float32)*e*win[...,None])
    return img
shutil.rmtree('out',ignore_errors=True); os.makedirs('out'); c=0
for l,tk in zip(seq,T):
    w=W[l]
    if l[:4] in ('0017','0018','0019'):   # the grin comes from smaller sources: unsharp mask to match the rest
        w=w+0.9*(w-cv2.GaussianBlur(w,(0,0),1.6))
    im=D.copy(); im.paste(Image.fromarray(np.clip(w,0,255).astype('uint8')),(9,429))
    base=grade(np.asarray(im).astype(np.float32))+paper
    for _ in range(tk):
        Image.fromarray(np.clip(light(base,c)+dust(c),0,255).astype('uint8')).save(f'out/f{c:03d}.png'); c+=1
subprocess.run("ffmpeg -y -loglevel error -framerate 30 -i out/f%03d.png -i macabre_loop.wav -vf noise=alls=4:allf=t+u,scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -pix_fmt yuv420p -crf 16 -maxrate 14M -bufsize 28M -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -shortest -movflags +faststart every_night_at_midnight_1080.mp4",shell=True,check=True)
subprocess.run("ffmpeg -y -loglevel error -stream_loop 2 -framerate 30 -i out/f%03d.png -i macabre_loop_x3.wav -vf scale=540:960:flags=lanczos:out_color_matrix=bt709:out_range=tv,noise=alls=3:allf=t+u -c:v libx264 -pix_fmt yuv420p -crf 20 -maxrate 6M -bufsize 12M -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -shortest -movflags +faststart every_night_at_midnight_540_x3.mp4",shell=True,check=True)
