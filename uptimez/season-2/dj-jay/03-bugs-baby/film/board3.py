import keliai3
exec(open(keliai3.O3+'lenta3.py').read())
import glob,os
from PIL import ImageDraw,ImageFont
for f in glob.glob(O3+'out/v/*.png'): os.remove(f)
D=lambda r,c,k=3.3:lib('father_gemini/library_v1/father_library_B_gestures.png',r,c,k)
KT3=(-85,395,1.3); jt=lambda f,P,y=565:JM.gyvas(f,P,KT3,bs(1))[y:y+608]
B_=lambda im,k,t,c,h:burbF(im,k,t,c,h,[])
def sayS(im,txt,mouth,hd,av2=()):                                          # kanono burbulas šalia galvos (eilutė „side“)
    L=lenta; b=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(); b=np.ascontiguousarray(b); s=L.pc.ImageSurface.create_for_data(memoryview(b),L.pc.FORMAT_ARGB32,1080,1920); s.set_device_scale(2,2); k=L.kit.Ctx(L.pc.Context(s),0); h=tuple(v/2 for v in hd)
    bef=L.speech_gate.snapshot(s); av=[(0,0,540,398)]+list(av2); box,tip=L.speech.draw(k,txt,h,avoid=av); s.flush(); print(txt,box,tip,L.speech_gate.check(s,box,tip,[h],aim=tip,before=bef,avoid=av) if box else 'NERA'); return b[...,:3].copy()
def suolis():                                                     # Jay pašoka visas: kūnas aukštyn ir atgal, galva pasvyra
    im=fon3(1.); J,lp=jay2('v2_08',XX(335),YY(1172),K3[2],True); M=cv2.getRotationMatrix2D((XX(335),1300),11,.94); M[:,2]+=[95,-95]; J=cv2.warpAffine(J.astype(np.float32),M,(1080,1920)).clip(0,255).astype(np.uint8); J[CUT:]=0
    put(im,J,sh=(26,30),op=.25,rim=False,clip=WC); return priek(im)[600:1208]
F=[
(lambda:ots(jt('!',(0,0,0,1,0))),'0:00','Jay eteryje, nervingas. Dad žiūri.'),
(lambda:ots(suolis(),dy=-150,k=3.7),'0:00,7','Dad palinksta prie teliko, Jay atšoka.'),
(lambda:sayS(dad(*D(1,1),tv=suolis()),'Boo.',0,(540,1190,250)),'0:01,5','Dad akmeniniu veidu.'),
(lambda:jk('*A',(2,4,0,1,1),KC,bs(1),"Don's new hit!"),'0:03','Jay paskelbia klipą.'),
(lambda:JM.panel2(jk('v2_06',(0,0,0,1.0,0),(20,400,1.6),bs(1),'Five out of five!'),5),'0:05','Penki, dar neparodęs klipo.'),
(lambda:bk3(.95),'0:07','Klipas: mikrofono tempimas.'),
(lambda:bk3(18.6),'0:11','Klipas: automate Dad veidas.'),
(lambda:bk3(19.6),'0:12','Klipas: Don pralošia milijoną.'),
(lambda:sayS(dad(*pin(1),tv=klt(19.6)),'My money.',0,(540,1220,245)),'0:13,5','Dad nustoja skaičiuoti pinigus.'),
(lambda:sayS(dad(*D(1,0),tv=klt(19.6)),'Visit him.',0,(540,1190,250)),'0:15,5','Dad parodo pirštu.'),
(lambda:finalas('#v4_16:A','Best song EVER!'),'0:18','Jay giria, už jo jau stovi du.'),
(lambda:finalas('v2_08','Six?!',six=True,Pj=(-4,-20,10)),'0:20','Pajunta juos. Atskrenda šeštas.'),
(lambda:sayS(krato('One?!',1),'One?!',0,(540,1480,115)),'0:22','Už kojų. Dega vienas.'),
(lambda:ots(jt('!',(0,0,0,1,0))),'0:24 = 0:00','Kilpa: vėl eteryje, su pamušta akimi.')]
if __name__=='__main__':
    ims=[]
    for i,(fn,t,c) in enumerate(F,1):
        if ARG3 and str(i) not in ARG3: continue
        im=fn(); cv2.imwrite(O3+f'out/v/{i:02d}.png',im); ims.append((i,im,t,c))
    w,h,g,ch=432,768,16,92; n=7; r=(len(ims)+n-1)//n; W=Image.new('RGB',(g+n*(w+g),g+r*(h+ch+g)),'#f4f1ea'); d=ImageDraw.Draw(W); FN='/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'; a=ImageFont.truetype(FN%'-Bold',24); b=ImageFont.truetype(FN%'',20)
    for k,(i,im,t,c) in enumerate(ims):
        x=g+k%n*(w+g); y=g+k//n*(h+ch+g); W.paste(Image.fromarray(cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)[...,::-1]),(x,y)); d.text((x,y+h+8),f'{i}   {t}',font=a,fill='#241a16'); d.text((x,y+h+42),c,font=b,fill='#241a16')
    W.save(O3+'DJ_Jay3_lenta_v1.png'); print(W.size)
