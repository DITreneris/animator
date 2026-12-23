exec(open('lay.py').read().split("p=subprocess.Popen")[0])
F1=[cv2.imread('r1/%03d.png'%(i+1)) for i in range(97)]
# wind lines: thin light strokes between his face and hers; take the same window from the end of the take, where there are none
ref=np.median(np.stack(F1[84:97]),0).astype(np.uint8)
def nolines(f,i):
    if i<22: return f
    d=(f.astype(int)-ref).sum(2); m=((d>14)).astype(np.uint8); z=np.zeros_like(m); z[395:600,205:350]=1; m&=z
    big=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); m[cv2.dilate(big,np.ones((9,9),np.uint8))>0]=0       # real shapes (her face, the mic) stay
    m=cv2.dilate(m,np.ones((3,3),np.uint8)); sk=((f[...,2].astype(int)-f[...,0]>70)&(f[...,2]>200)&(ref[...,2]>200)).astype(np.uint8); m[sk>0]=0
    e=cv2.getStructuringElement(2,(7,7)); lu=f.min(2); o=cv2.morphologyEx(f,cv2.MORPH_OPEN,e); th=(lu.astype(int)-cv2.morphologyEx(lu,cv2.MORPH_OPEN,e)>7)&(cv2.dilate((ref.min(2).astype(int)-cv2.morphologyEx(ref.min(2),cv2.MORPH_OPEN,e)>7).astype(np.uint8),np.ones((3,3),np.uint8))==0)
    y=np.zeros_like(m); y[375:545,0:235]=1; th=cv2.dilate(th.astype(np.uint8)&y,np.ones((2,2),np.uint8)); b=cv2.GaussianBlur(th.astype(np.float32),(3,3),0)[...,None]; f=(f*(1-b)+cv2.medianBlur(f,9)*b).astype(np.uint8)
    a=cv2.GaussianBlur(m.astype(np.float32),(3,3),0)[...,None]; return (f*(1-a)+ref*a).astype(np.uint8)
fr=np.zeros((h*S,w*S),np.uint8); q=np.float32([(989,890),(1012,900),(1028,940),(1038,985),(1038,1030),(1022,1070),(1002,1088),(960,1090),(960,900)])*K
cv2.fillPoly(fr,[np.int32(q*S)],255); fr=rs(fr); fr[546:]=255
G=[put(nolines(f,i).astype(np.float32),A,fr).clip(0,255).astype(np.uint8) for i,f in enumerate(F1)]
# the calm frame
c0=rs(cv2.imread('/home/claude/E02-gagai/kadrai/29-2_kept.png')); m=np.zeros((h*S,w*S),np.uint8)
cv2.ellipse(m,(int(581*S),int(475.5*S)),(int(72*S),int(77*S)),0,0,360,255,-1); cv2.ellipse(m,(int(508*S),int(481*S)),(int(10.5*S),int(23*S)),0,0,360,255,-1)
r2=np.float32([(638,427),(650,431),(657,441),(660,459),(665,470),(666,490),(664,505),(658,515),(650,519),(642,518),(629,510)]); cv2.fillPoly(m,[np.int32(r2*S)],255); m=rs(m); m[546:]=255
g2=c0.max(2); c2=np.zeros((h,w),np.uint8); c2[364:402,566:600]=np.clip((110-g2[364:402,566:600].astype(int))*4,0,255); n,l,st,_=cv2.connectedComponentsWithStats((c2>90).astype(np.uint8)); k=1+np.argmax(st[1:,4]); c2[cv2.dilate((l==k).astype(np.uint8),np.ones((3,3),np.uint8))==0]=0
C=put(c0.astype(np.float32),A,np.maximum(nob(m,c0,626),c2)); a=(c2/255.)[...,None]; C=(C*(1-a)+np.array([14,14,18])*a).clip(0,255).astype(np.uint8)
def enc(fs,o):
    p=subprocess.Popen(('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -c:v libx264 -crf 14 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart '+o).split(),stdin=subprocess.PIPE)
    for f in fs: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
enc(G,'R1_halo_v1.mp4')
cap=cv2.VideoCapture('R2_halo_v1.mp4'); H2=[]
while True:
    ok,f=cap.read()
    if not ok: break
    H2.append(f)
seq=G[12:60]+[C]*36+H2[:97]; enc(seq,'E02_gagai_peržiūra_v1.mp4'.replace('ž','z').replace('ū','u')); print(len(seq),len(seq)/24)
t=[cv2.resize(i[330:640,60:],(660,310)) for i in (G[12],F1[27],G[27],F1[45],G[45],G[59],C,H2[0])]
cv2.imwrite('sg.jpg',np.vstack([np.hstack(t[k:k+2]) for k in range(0,8,2)]))
