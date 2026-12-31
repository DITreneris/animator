import keliai3
exec(open(keliai3.O3+'zoom3.py').read().split("\nif __name__")[0]); s=2.667
R=bk3(18.6); x0,x1,y0,y1=[int(v*s) for v in (150,262,420,518)]; TP=D0[y0:y1,x0:x1]
sc,k,cx,cy=rasti(R[600:1300],TP,np.arange(.7,1.5,.01)); cy+=600; X0,Y0=(x0+x1)/2,(y0+y1)/2; print('atitikimas',round(sc,3),'mastelis',round(k,3),(cx,cy),(X0,Y0))
def z_(im,z,cx_,cy_,X,Y): return cv2.warpAffine(im,np.float32([[z,0,X-cx_*z],[0,z,Y-cy_*z]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
ZT=2.05                                                          # galva užpildo kadrą (Dad masteliu)
def reel(u):                                                     # 0 klipo kadras … 1 galva per visą kadrą; tikslas y 900
    z=(ZT/k)**u; w=(z-1)/(ZT/k-1) if u else 0; X=cx+(540-cx)*w; Y=cy+(900-cy)*w; return z_(R,z,cx,cy,X,Y)
def tikras(u,im):                                                # 1 stambiai … 0 visa kontora
    z=ZT**u; w=(z-1)/(ZT-1); return z_(im,z,X0,Y0,X0+(540-X0)*w,Y0+(900-Y0)*w)
F=[(lambda:R,'0:11,0','Būgnas sustoja ties Dad galva.'),(lambda:reel(.5),'0:11,3','Kamera artėja.'),(lambda:reel(1.),'0:11,5','Automato piešinys per visą kadrą.'),(lambda:tikras(1.,base(18.6)),'0:11,5','Tas pats kadras, jau tikras Dad.'),(lambda:tikras(0.,base(18.8)),'0:12,2','Atsitraukia: kontora, pinigai.'),(lambda:base(19.45),'0:12,8','Telike už jo dingsta milijonas.'),(lambda:base(19.6,True,'My money.'),'0:13,3','Dad nuleidžia akis į pinigus.')]
ims=[f() for f,_,_ in F]; a,b=ims[2][500:1350,150:930].astype(int),ims[3][500:1350,150:930].astype(int); print('skirtumas',np.abs(a-b).mean())
w,h,g,ch=432,768,16,92; W=Image.new('RGB',(g+7*(w+g),g+h+ch),'#f4f1ea'); d=ImageDraw.Draw(W); FN='/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'; A_=ImageFont.truetype(FN%'-Bold',24); B2=ImageFont.truetype(FN%'',20)
for i,(im,(f,t,c)) in enumerate(zip(ims,F)): cv2.imwrite(O3+f'out/v/z{i+1}.png',im); x=g+i*(w+g); W.paste(Image.fromarray(cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)[...,::-1]),(x,g)); d.text((x,g+h+8),f'{i+1}   {t}',font=A_,fill='#241a16'); d.text((x,g+h+42),c,font=B2,fill='#241a16')
W.save(O3+'out/DJ_Jay3_perejimas_v1.png')
