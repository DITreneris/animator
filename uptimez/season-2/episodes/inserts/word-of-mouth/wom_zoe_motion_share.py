"""per shot: share of frames that are still / only breathing / acting. Flow of 270x480 frames against 1/6 s earlier; bubbles count as nothing."""
import cv2,numpy as np
N=1019; I=[cv2.resize(cv2.imread('/tmp/zf/%05d.jpg'%i,0),(270,480),interpolation=cv2.INTER_AREA) for i in range(N)]
S=[('Ruby: skandalas',0,47),('Ruby: politikas',47,105),('nuotrauka, uzraktas',105,128),('Zoe prie kiosko',128,182),('0 VIEWS',182,230),('TAVO: atnesa',230,277),('TAVO: nuotrauka/pinigai',277,334),('TAVO: atiduoda',334,389),('Ruby: ssss',389,407),('Ruby: witness',407,462),('Zoe ???',462,515),('Ruby: who is he',515,549),('Zoe tyli',549,593),('Zoe: dont know',593,639),('Ruby: thank you',639,679),('Zoe: demaskuota',679,739),('Cain klausia',739,808),('seima tyli',808,866),('ivaziavimas i TV',866,875),('Ruby: I know',875,915),('Cain po stalu',915,952),('Ruby: next show',952,1019)]
fl=cv2.DISOpticalFlow_create(1); tot=np.zeros(3)
print('%-26s %5s  stovi kveps veiksm'%('kadras','s'))
for n,a,b in S:
    k=[]
    for i in range(a+5,b):
        f=fl.calc(I[i-5],I[i],None); m=np.hypot(f[...,0],f[...,1]); d=cv2.absdiff(I[i],I[i-5]); m[d<8]=0; ar=(m>2.2).mean()*100; sm=((m>.35)).mean()*100      # % of the picture that moved more than 9 px of 1080 in 1/6 s
        k.append(2 if ar>1.0 else 1 if sm>.25 else 0)
    k=np.array(k); c=np.array([(k==j).mean() for j in range(3)])*100; tot+=c*(b-a); r=0; best=0
    for v in k: r=r+1 if v<2 else 0; best=max(best,r)
    print('%-26s %5.1f  %4.0f%% %4.0f%% %4.0f%%   ilgiausiai be veiksmo %.1f s'%(n,(b-a)/30,*c,best/30))
print('VISAS',np.round(tot/N))
