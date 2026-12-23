import cv2,numpy as np,subprocess,os
src=open('/home/claude/out/g2/halo.py').read(); os.chdir('/home/claude/out/g2'); exec(src); os.chdir('/home/claude/out/g3')
w,h=720,1280; K=w/1449.; rs=lambda i:cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA)
A,B_,Pl=rs(A1),rs(A2),rs(P); body=rs(np.maximum(m5,hand)); body[:478]=0
F=[cv2.imread('r2/%03d.png'%(i+1)) for i in range(121)]; HP=np.load('head.npy')
S=4
def head():                                             # Don's head and headset for a head box centred on (593,477)
    m=np.zeros((h*S,w*S),np.uint8); q=lambda p:np.int32(np.array(p)*S)
    cv2.ellipse(m,(int(593*S),int(477.5*S)),(int(72.5*S),int(77*S)),0,0,360,255,-1); cv2.ellipse(m,(int(521*S),int(479*S)),(int(10.5*S),int(23*S)),0,0,360,255,-1)
    cv2.fillPoly(m,[q([(650,436),(661,440),(668,450),(671,468),(676,480),(678,500),(675,515),(669,525),(661,529),(653,528),(640,520)])],255); return rs(m)
hd=head()
g=F[0].max(2); cu=np.zeros((h,w),np.uint8); cu[368:404,586:622]=np.clip((110-g[368:404,586:622].astype(int))*4,0,255)
n,l,st,_=cv2.connectedComponentsWithStats((cu>90).astype(np.uint8)); k=1+np.argmax(st[1:,4]); cu[cv2.dilate((l==k).astype(np.uint8),np.ones((3,3),np.uint8))==0]=0
last=F[120].astype(int)
def warp(i,M): return cv2.warpAffine(i,M,(w,h),flags=cv2.INTER_LINEAR)
def put(b,l,front):
    a=(l[...,3].astype(np.float32)/255*(1-front.astype(np.float32)/255))[...,None]; c=l[...,:3]; return (b*(1-a)+c*a)
def unp(l): 
    a=np.maximum(l[...,3:].astype(float)/255,1e-3); o=l.copy(); o[...,:3]=np.clip(l[...,:3]/a,0,255); return o
A,Pl=unp(A),unp(Pl)
def nob(m,f,x):                                         # window seen between the head and the ear cup is not Don
    q=f.astype(int); b=((q[...,2]-q[...,1]>42)&(q[...,2]>105)&(q[...,2]<200)&(q[...,0]>q[...,1]-4)).astype(np.uint8); b[:425]=0; b[535:]=0; b[:,:x]=0; b[:,x+45:]=0
    b=cv2.dilate(cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),np.ones((3,3),np.uint8)); o=m.copy(); o[(b>0)]=0; return o
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -c:v libx264 -crf 14 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart R2_halo_v1.mp4'.split(),stdin=subprocess.PIPE)
t=[]
for i,f in enumerate(F):
    dx,dy=(HP[i][2]-662),(HP[i][3]-550.5); dy=float(np.clip(dy,-1,3)); M=np.float32([[1,0,dx],[0,1,dy]])
    front=np.maximum(warp(hd,M),warp(cu,M))
    if i<44: front[int(546+dy):]=255                     # shoulders, arm and chair stay in front
    else: front=np.maximum(front,body); front[546:,556:]=255
    if i<46: front=nob(front,f,640)
    ang=0 if i<54 else 2.0*np.exp(-(i-54)/9.)*np.sin((i-54)*.75)
    R=cv2.getRotationMatrix2D((403,667),ang,1); b=f.astype(np.float32)
    if i>=46:
        d=np.abs(f.astype(int)-last).max(2); vis=cv2.morphologyEx((d<26).astype(np.uint8)*255,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); vis=cv2.GaussianBlur(cv2.morphologyEx(vis,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),(3,3),0)
        b=put(b,warp(Pl,R),np.maximum(np.maximum(front,body),255-vis))
    b=put(b,warp(B_ if i>=49 else A,R),front); a=(warp(cu,M).astype(np.float32)/255)[...,None]; b=b*(1-a)+np.array([14,14,18])*a
    b=b.clip(0,255).astype(np.uint8); p.stdin.write(b.tobytes())
    if i in (0,14,44,47,50,53,56,64,72,84,100,120): cv2.imwrite('h%03d.png'%i,b); t.append(cv2.resize(b[330:700,340:],(456,444)))
p.stdin.close(); p.wait(); cv2.imwrite('hg.jpg',np.vstack([np.hstack(t[k:k+4]) for k in (0,4,8)]))
