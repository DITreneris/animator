"""Studija su Gemini daiktais. Kiekvienas daiktas dedamas į savo darbinio daikto vietą."""
from light import *
def G(n):
    r=cv2.imread(f'g/{n}.png',-1)
    if n=='tv_w': r[218:256,488:652]=r[218:256,140:304]      # be penkių žvaigždučių
    return r
def warp(r,s,x,y,ax=.5,ay=1.,rot=0,flip=False,size=(1080,1920)):
    if flip: r=r[:,::-1]; ax=1-ax
    h,w=r.shape[:2]; a=math.radians(rot); c_,s_=math.cos(a)*s,math.sin(a)*s; px,py=w*ax,h*ay
    M=np.float32([[c_,-s_,x-c_*px+s_*py],[s_,c_,y-s_*px-c_*py]])
    p=r.astype(np.float32); p[...,:3]*=p[...,3:]/255
    if s<.6: k=max(1,.5/s); p=cv2.GaussianBlur(p,(0,0),.42*k)
    o=cv2.warpAffine(p,M,size,flags=cv2.INTER_LINEAR); return np.clip(o,0,255).astype(np.uint8),M
def screen(r,im):                   # vaizdas į ekraną; Gemini šešėlis pakraščiu ir atspindys lieka
    b=r[...,:3].astype(int); m=((b[...,0]>150)&(b[...,1]>150)&(b[...,0]-b[...,2]>6)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
    i=1+np.argmax(st[1:,4]); x,y,w,h=st[i,:4]; m=cv2.morphologyEx((l==i).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    im=np.array(im.convert('RGB'))[...,::-1]; k=max(w/im.shape[1],h/im.shape[0]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); dx=(im.shape[1]-w)//2; im=im[-h-(im.shape[0]-h)//2 if False else im.shape[0]-h:,dx:dx+w][:h]
    lum=b.mean(2); ref=np.median(lum[l==i]); sh=np.clip(lum/ref,.6,1)[...,None]
    q=r.copy(); t=q[y:y+h,x:x+w]; mm=m[y:y+h,x:x+w]>0; v=(im*sh[y:y+h,x:x+w]); 
    g=np.zeros((h,w),np.uint8); cv2.fillPoly(g,[np.int32([(w*.58,0),(w*.78,0),(w*.42,h),(w*.22,h)])],255,cv2.LINE_AA); v=v+(255-v)*(g[...,None]/255*.13)
    t[...,:3]=np.where(mm[...,None],np.clip(v,0,255),t[...,:3]).astype(np.uint8); q[y:y+h,x:x+w]=t; return q
def fit(n,wt): return wt/G(n).shape[1]
CL=CL.crop((5,5,CL.width-5,CL.height-5))
from PIL import ImageEnhance
OFF=Image.new('RGB',BOOM.size,'#2c2f33'); CLD=ImageEnhance.Brightness(CL.convert('RGB')).enhance(.55)
def base_scene(p,on=False):
    a,med=base(p); return a
def wide(worn=True,on=False,p='studija_C.png',who=None,news=True,clip=True,micro='mic_c',mx='mix'):
    import light
    # siena, dėklai, stalas iš light.scene logikos: perimame iki daiktų
    img,desk0,dm,wall_m=light.stage(p,on)
    tv=G('tv_w' if worn else 'tv'); bg=G('big_w' if worn else 'big')
    put(img,warp(screen(tv,BOOM if news else OFF),418/tv.shape[1],250,643)[0],rim=False)
    put(img,layer(lambda c:lamp(c,on)))
    k=(.90*(700+58)*1.0)/bg.shape[0]; put(img,warp(screen(bg,CL if clip else CLD),k,768,1222,rot=2)[0],sh=(13,15),op=.26,rim=False)
    put(img,layer(who or (lambda c:ghost(c,345,1440,1.2))),sh=(14,14),op=.20,rim=False,clip=wall_m)
    m=(dm.astype(np.float32)/255)[...,None]; img[:]=img*(1-m)+desk0*m
    for x,y,rx,ry in ((172,1464,92,15),(462,1484,268,15),(795,1464,62,12),(925,1464,60,12)):
        h=np.zeros((1920,1080),np.uint8); cv2.ellipse(h,(x,y),(rx,ry),0,0,360,255,-1,cv2.LINE_AA); dark(img,cv2.bitwise_and(h,dm),.40)
    for n,w,x,y,ax,fl in ((mx,490,440,1484,.5,False),(micro,172,150,1478,.5,False),('dry',178,778,1466,.36,True),('plastic',178,898,1484,.5,False)):
        put(img,warp(G(n),w/G(n).shape[1],x,y,ax=ax,flip=fl)[0],sh=(9,8),op=.22,rim=False)
    return np.clip(img,0,255).astype(np.uint8)
def macro(p='studija_C.png',hand=None,on=False,start=False):
    a,med=base(p); img=np.zeros((1920,1080,3),np.float32); img[:]=med
    z=np.zeros((1920,1080),np.uint8); cv2.ellipse(z,(430,760),(620,640),0,0,360,255,-1,cv2.LINE_AA); lite(img,z,.13)
    tr=a[355:930,540:985].copy(); tr=cv2.resize(tr,(446,576)); g=np.array([150,160,166],np.float32); 
    T=np.zeros((1920,1080),np.uint8)
    for x in (860,1090):
        for y in (330,620): T=cv2.max(T,poly_m([(x-106,y-140),(x+106,y-140),(x+106,y+140),(x-106,y+140)]))
    dark(img,cv2.subtract(shift(T,13,15),T),.20)
    src=cv2.warpAffine(a,np.float32([[1,0,210],[0,1,-170]]),(1080,1920)); 
    src2=cv2.warpAffine(a,np.float32([[1,0,210+10],[0,1,-168]]),(1080,1920)); q=(T.astype(np.float32)/255)[...,None]
    s1=np.zeros_like(img); s1[190:470,754:966]=a[360:640,544:756]; s1[190:470,984:1080]=a[360:640,764:860]; s1[480:760,754:966]=a[648:928,544:756]; s1[480:760,984:1080]=a[648:928,764:860]
    img[:]=img*(1-q)+(s1*.50+g*.50)*q
    if on:
        for rx,ry,k in ((520,300,.10),(400,210,.14)):
            h=np.zeros((1920,1080),np.uint8); cv2.ellipse(h,(372,370),(rx,ry),0,0,360,255,-1,cv2.LINE_AA); m=(h.astype(np.float32)/255*k)[...,None]; img[:]=img*(1-m)+np.array([50,60,255],np.float32)*m
    put(img,layer(lambda c:at(c,onair,372,470,2.0,on=on)),sh=(16,18),op=.22)
    st=layer(lambda c:(poly(c,[(-10,1090),(1090,1090),(1090,1520),(-10,1520)],SURF),rr(c,-20,1520,1120,110,4,EDGE),poly(c,[(-10,1630),(1090,1630),(1090,1930),(-10,1930)],'#5e4133')))
    top=np.median(a[1410:1470,480:550].reshape(-1,3),axis=0); fr=np.median(a[1500:1535,300:800].reshape(-1,3),axis=0)
    over(img,st); ok=np.zeros((1920,1080),bool); 
    for y0,y1,col,k in ((1094,1516,top,1.12),(1525,1626,fr,.80)): 
        R=np.abs(img[y0:y1]-np.array(hx(SURF if k>1 else EDGE))[::-1]*255).max(2)<8; img[y0:y1][R]=np.clip(col*k,0,255)
    dark(img,poly_m([(0,1635),(1080,1635),(1080,1700),(0,1700)]),.34)
    for x,y,rx,ry in ((432,1466,392,30),(880,1398,96,18)): h=np.zeros((1920,1080),np.uint8); cv2.ellipse(h,(x,y),(rx,ry),0,0,360,255,-1,cv2.LINE_AA); dark(img,h,.38)
    put(img,warp(G('dry'),250/G('dry').shape[1],845,1398,ax=.36)[0],sh=(12,10),op=.22,rim=False)
    put(img,warp(G('mix' if start else 'pop'),720/G('pop').shape[1],392,1462)[0],sh=(12,10),op=.22,rim=False)
    # bala ir srovės (kodas)
    def water(c):
        c.save(); c.translate(330,1400); c.scale(1.62,1.55); w='#7cc4e8'
        for x,l,z in ((-150,70,5),(-112,104,7),(-58,58,4),(-20,88,6),(24,46,4)): ln(c,[(x,-12),(x,l)],z*2+7,INK); ln(c,[(x,-16),(x,l)],z*2,w); drop(c,x,l+26,z)
        path(c,[(-186,-40),((-176,-62),(-140,-50),(-122,-64)),((-96,-82),(-84,-54),(-62,-50)),((-40,-46),(-24,-66),(4,-54)),((30,-42),(14,-26),(36,-22)),((52,-14),(44,2),(24,-2)),((8,-6),(2,6),(-18,2)),((-40,-2),(-52,-16),(-76,-6)),((-98,4),(-116,-10),(-134,0)),((-160,8),(-196,-14),(-186,-40))],w,4)
        cv(c,[(-160,-40),(-146,-52),(-126,-46),(-116,-54)],5,'#e3f5fc'); c.restore()
    if not start: put(img,layer(water),sh=None,rim=False)
    r=G('can'); s=600/r.shape[1]; L,M=warp(r,s,752,640,ax=.30,ay=.5,rot=-38,flip=True); tip=(M@np.array([r.shape[1]*(1-.935),r.shape[0]*.13,1])); tx,ty=tip; print('rose',tx,ty)
    def stream(c):
        ST=((8,14,13),(-4,-26,9),(-14,-68,11),(-24,-112,7),(18,52,8),(-30,-150,5))
        for q_ in (0,1):
            for d0,d1,w in ST: x0,x1=tx+d0,tx+d1; cv(c,[(x0,ty),(x0-14,ty+80),(x1+4,ty+210),(x1,1312)],w+(8 if q_==0 else 0),INK if q_==0 else '#7cc4e8')
        for dx,a_ in ((-150,-58),(-112,-30),(-66,-12),(-20,14),(26,34),(58,56)):
            c.save(); c.translate(tx+dx,1336); c.rotate(math.radians(a_)); path(c,[(-9,0),((-7,-26),(-3,-44),(0,-62)),((5,-42),(9,-24),(9,0)),((4,5),(-4,5),(-9,0))],'#7cc4e8',4); c.restore()
        for dx,y,z in ((-200,1230,9),(-170,1180,7),(-116,1206,7),(80,1210,8),(108,1256,9),(-150,980,7),(40,950,6)): drop(c,tx+dx,y,z)
    put(img,layer(stream),sh=None,rim=False)
    def fx(c):
        for x,y,a_,z in ((60,1290,-52,1.7),(716,1262,36,1.6),(456,1262,-20,1.4)): spark(c,x,y,a_,z)
        puff(c,140,1120,1.2); puff(c,190,1000,1.6)
    def dreba(c):
        for a_,b_ in (((452,1110),(440,1066)),((560,1078),(560,1030)),((668,1110),(684,1066))): ln(c,[a_,b_],9)
        for sx in (-1,1): cv(c,[(560+sx*150,1170),(560+sx*166,1190),(560+sx*166,1212),(560+sx*150,1232)],8,INK)
    put(img,layer(dreba if start else fx),sh=None,rim=False)
    def arm(c): c.push_group(); poly(c,[(640,520),(690,470),(1100,500),(1100,630),(720,575),(665,575)],'#f3e8da',6); c.pop_group_to_source(); c.paint_with_alpha(.95)
    if hand is None: put(img,layer(arm),sh=(12,14),op=.18,rim=False)
    put(img,L,sh=(14,16),op=.20,rim=False)
    if hand is not None: put(img,hand,sh=(12,14),op=.18,rim=False)
    return np.clip(img,0,255).astype(np.uint8)
