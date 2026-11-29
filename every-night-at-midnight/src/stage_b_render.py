import sys
import numpy as np, os, shutil, subprocess
from PIL import Image
from place2 import onplate
from spin import smoke_layer
from bridge import dist
import decor as build
L=open('seq11.txt').read().split()
W={l:np.asarray(Image.open(f'out11/f{i:02d}.png').crop((9,429,1071,1491))).astype(np.float32) for i,l in enumerate(L)}
sm=smoke_layer('0003_05')
W['T18']=onplate('0041',False,sm,1+0.109*17/18); W['T19']=onplate('0042',False,sm,1.109)
seq=[]
for l in L:
    if l=='T1': continue
    seq.append(l)
    if l=='T17': seq+=['T18','T19']
def spread(n,total):
    base=[total//n]*n
    r=total-sum(base)
    for k in range(r): base[(k*n)//r]+=1
    return base
segs=[]
cur=[]
def segid(l):
    if l.startswith('T'): return 0
    if '0004'<=l[:4]<='0016': return 1
    if '0017'<=l[:4]<='0019': return 2
    return 3
TT={0:45,1:45,2:30,3:60}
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
def dust(c,N=180):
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
shutil.rmtree('out',ignore_errors=True); os.makedirs('out'); c=0
for l,tk in zip(seq,T):
    im=D.copy(); im.paste(Image.fromarray(np.clip(W[l],0,255).astype('uint8')),(9,429))
    base=grade(np.asarray(im).astype(np.float32))+paper
    for _ in range(tk):
        Image.fromarray(np.clip(base+dust(c),0,255).astype('uint8')).save(f'out/f{c:03d}.png'); c+=1
subprocess.run("ffmpeg -y -loglevel error -framerate 30 -i out/f%03d.png -i macabre_loop.wav -vf noise=alls=7:allf=t+u -c:v libx264 -pix_fmt yuv420p -crf 15 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart every_night_at_midnight_1080.mp4",shell=True,check=True)
subprocess.run("ffmpeg -y -loglevel error -stream_loop 2 -framerate 30 -i out/f%03d.png -i macabre_loop_x3.wav -vf scale=540:960:flags=lanczos,noise=alls=5:allf=t+u -c:v libx264 -pix_fmt yuv420p -crf 16 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart every_night_at_midnight_540_x3.mp4",shell=True,check=True)
