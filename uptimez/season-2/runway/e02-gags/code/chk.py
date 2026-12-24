import cv2,numpy as np
U='/mnt/user-data/uploads/'
F={1:'fa02dde4',2:'ba2c17d5',3:'d3c481b0',4:'ccebe96c',5:'56c1a345',6:'41d8e82a',7:'7bfb2a62',8:'e451daaf'}
I={k:cv2.imread(U+v+'-image.jpg') for k,v in F.items()}
for k,i in I.items(): print(k,i.shape)
def ph(a,b,x,y,w,h):
    f=lambda i:np.float32(cv2.cvtColor(i[y:y+h,x:x+w],6)); (dx,dy),r=cv2.phaseCorrelate(f(a),f(b),cv2.createHanningWindow((w,h),5)); return '%.1f %.1f r%.2f'%(dx,dy,r)
for k in range(1,9): print(k,'chairs/table',ph(I[7],I[k],0,1330,1449,460),'| vs8 don',ph(I[6],I[k],680,730,640,700))
print('3==4',np.abs(I[3].astype(int)-I[4]).mean(), 'don 6 vs 3',np.abs(I[6][740:1450,680:1310].astype(int)-I[3][740:1450,680:1310]).mean(),'don 6 vs 5',np.abs(I[6][740:1450,680:1310].astype(int)-I[5][740:1450,680:1310]).mean())
print('ruby 6 vs 7',np.abs(I[6][1150:1700,20:560].astype(int)-I[7][1150:1700,20:560]).mean())
def g(i,x,y,w,h,s=1):
    c=cv2.resize(i[y:y+h,x:x+w],None,fx=s,fy=s)
    for k in range(0,w,50): cv2.putText(c,str(x+k),(int(k*s),12),0,.4,(0,0,255),1)
    for k in range(0,h,50): cv2.putText(c,str(y+k),(0,int(k*s)+5),0,.4,(255,0,0),1)
    return c
cv2.imwrite('a.jpg',np.hstack([g(I[1],820,700,620,520,1.5),g(I[7],820,700,620,520,1.5)]))
cv2.imwrite('b.jpg',np.hstack([g(I[6],640,700,800,760,1.2),g(I[3],0,720,640,760,1.2)]))
