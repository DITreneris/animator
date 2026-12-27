# Tomo Gemini F1 (12-27): kirptis iš jo piešinių; bendruose planuose – sena poza (rankos nekryžiuotos) su naujais jo veidais
_s=open(J2+'flora2.py').read().split("k1=flora(")[0]; exec(_s)
U=J2+'gemini/'; GR=cv2.imread(U+'d0e7e497-image.jpg'); G3=cv2.imread(U+'eab0dd4b-image.jpg'); G4=cv2.imread(U+'67ae2f30-image.jpg')
S1=1920/PH
def veidas(L,G):                                               # akys ir antakiai, burna: tik šitos vietos
    k=1080/1449/S1; M=np.float32([[k,0,ax-400/S1],[0,k,ay-425/S1]]); g=cv2.warpAffine(G,M,(PW,PH),flags=cv2.INTER_AREA)
    m=np.zeros(G.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(296,930),(330,800),(790,800),(805,1000),(780,1100),(560,1125),(310,1118),(285,1040)])],255); cv2.ellipse(m,(545,1215),(158,100),0,0,360,255,-1)
    m=cv2.GaussianBlur(cv2.warpAffine(m,M,(PW,PH)),(0,0),5).astype(np.float32)[...,None]/255; r=L.copy(); r[...,:3]=(L[...,:3]*(1-m)+g*m).astype(np.uint8); return r
C4=bgcut(G4,16); C1=bgcut(GR,16)
def isk(L,pol,sm=1.2): m=np.zeros(L.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(pol)],255,lineType=cv2.LINE_AA); r=L.copy(); r[...,3]=cv2.min(r[...,3],m); return r
PV=(1019,1412)
P1V=(972,1132)
VIR=isk(C1,[(950,1112),(962,1090),(972,1040),(990,985),(1015,945),(1036,922),(1052,928),(1046,975),(1030,1030),(1012,1082),(1000,1110),(975,1135)])
APA=isk(C1,[(985,1110),(1004,1088),(1050,1050),(1095,1015),(1124,985),(1136,992),(1125,1035),(1090,1085),(1040,1125),(998,1156),(975,1140)])
C3=bgcut(G3,16)
ROZE=isk(C3,[(1140,1120),(1330,1120),(1330,1340),(1196,1326),(1172,1306),(1152,1303),(1134,1290),(1118,1255),(1130,1190)])
_q=cv2.morphologyEx((ROZE[...,3]>40).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))); _n,_l,_t,_=cv2.connectedComponentsWithStats(_q); ROZE[...,3]=np.where(cv2.dilate((_l==1+np.argmax(_t[1:,4])).astype(np.uint8),np.ones((3,3),np.uint8))>0,ROZE[...,3],0)
ROZE1=isk(C1,[(1190,1570),(1410,1570),(1410,1780),(1190,1780)])
def ov(o,L): a=L[...,3:]/255.; return o*(1-a)+L[...,:3]*a
def suk(L,c,r,dx=0,dy=0,s=1.): M=cv2.getRotationMatrix2D(c,-r,s); M[0,2]+=dx; M[1,2]+=dy; p=L.astype(np.float32); p[...,:3]*=p[...,3:]/255; q=cv2.warpAffine(p,M,(L.shape[1],L.shape[0]),flags=cv2.INTER_CUBIC); return q.clip(0,255)
def ovp(o,q): return o*(1-q[...,3:]/255)+q[...,:3]
be=C4.copy(); R=np.zeros(be.shape[:2],bool); R[1100:1468,1036:]=1; R[1100:1390,1000:]=1; z=C1.copy(); z[:1284]=0; be[R]=z[R]                 # be žirklių ašmenų ir be žiedo
ZIRK=isk(C4,[(800,1360),(1000,1375),(1006,1380),(1020,1382),(1032,1387),(1042,1398),(1046,1412),(1040,1428),(1030,1470),(1000,1520),(900,1500)])
wall=lenta._noF
def makro(kirpta=0.,roz=(0,0,0)):                               # 0 – atmerkta, 1 – susikirto
    bg=fonas(MOJ)[1000:1420,20:256]; bg=cv2.resize(bg,(1449,2576),interpolation=cv2.INTER_CUBIC); bg=cv2.GaussianBlur(bg,(0,0),3); o=bg.astype(np.float32)
    if not kirpta: sl=[C4.astype(np.float32)]; f=C4
    a=cv2.warpAffine((C4 if not kirpta else be)[...,3],np.float32([[1,0,14],[0,1,16]]),(1449,2576))[...,None]/255*.18; o=o*(1-a)
    if not kirpta: o=ov(o,C4)
    else:
        o=ov(o,be); o=ovp(o,suk(APA,P1V,18-12*kirpta,PV[0]-P1V[0],PV[1]-P1V[1])); o=ovp(o,suk(VIR,P1V,18+18*kirpta,PV[0]-P1V[0],PV[1]-P1V[1])); o=ov(o,ZIRK); dx,dy,r=roz; o=ovp(o,suk(ROZE,(1215,1230),r,dx,dy))
    return cv2.resize(o.clip(0,255).astype(np.uint8)[880:1947,826:1426],(1080,1920),interpolation=cv2.INTER_CUBIC)
if __name__=='__main__':
    P4,P1=veidas(P,G4),veidas(P,GR); pl=lambda L:kaukes(L,ZIED)[1]
    a=makro(); b=makro(1.,(20,-40,14))
    c=flora(fonas(MOJ),P4)
    d=flora(nukirpta(fonas(STAR),(0,1)),pl(P1)); d=zd(d,790,1200,70)
    e=nukirpta(fonas(STAR),(0,1,2,3,4))
    for x,y,r in ((560,1404,20),(655,1412,-60),(740,1404,100),(955,1410,40),(1035,1404,-20)): e=zd(e,x,y,r,S*.62)
    e=flora(e,pl(P1))
    cv2.imwrite(O+'w.png',np.hstack([b[300:1150,150:1000],P1[int(PH*.2):int(PH*.53),int(PW*.2):int(PW*.68),:3][:850]]) if 0 else np.hstack([b[300:1150,150:1000],d[850:1250,60:600].repeat(2,0).repeat(2,1)[:850] if d[850:1250].shape[0]*2>=850 else cv2.copyMakeBorder(d[850:1250,60:600].repeat(2,0).repeat(2,1),0,50,0,0,0)]))
    im=np.full((1130,2990,3),244,np.uint8)
    for i,x in enumerate((a,b,c,d,e)): im[20:1051,15+i*595:595+i*595]=cv2.resize(x,(580,1031),interpolation=cv2.INTER_AREA); cv2.imwrite(O+f'v2_{i}.png',x)
    from PIL import ImageDraw,ImageFont; import PIL.Image as PI
    im=PI.fromarray(im[...,::-1]); dr=ImageDraw.Draw(im); F_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
    for i,t in enumerate(('0:00  „What a diva!“','0:01  ČIK','0:02  pilna parduotuvė','po „Those eyes!“','0:21  plika')): dr.text((22+i*595,1068),t,fill=(40,30,25),font=F_)
    im.save(O+'DJ_Jay2_Flora_kadrai_v2.png')
