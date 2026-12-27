"""Viena šviesa: iš viršaus kairės, 45°. Tik plokšti sluoksniai (šešėlis, tamsi briauna, šviesi briauna)."""
import cv2, numpy as np
from v3 import *
import v3
def arr(s): s.flush(); h,w=s.get_height(),s.get_width(); return np.ndarray((h,w,4),np.uint8,s.get_data()).copy()
def shift(a,dx,dy): return cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(a.shape[1],a.shape[0]))
def dark(img,m,k): m=(m.astype(np.float32)/255*k)[...,None]; img[:]=(img*(1-m)+np.array([28,20,24],np.float32)*m)     # BGR
def lite(img,m,k): m=(m.astype(np.float32)/255*k)[...,None]; img[:]=(img*(1-m)+np.array([225,245,255],np.float32)*m)
def layer(fn): s,c=surf(); fn(c); return arr(s)
def over(img,L): a=L[...,3:].astype(np.float32)/255; img[:]=L[...,:3]+img*(1-a)
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))
def put(img,L,sh=(11,13),op=.20,rim=True,clip=None):
    a=L[...,3]
    if sh:
        m=cv2.subtract(shift(a,*sh),a)
        if clip is not None: m=cv2.bitwise_and(m,clip)
        dark(img,m,op)
    over(img,L)
    if rim:
        e=cv2.erode(a,K); dark(img,cv2.subtract(e,shift(e,-9,-9)),.26); lite(img,cv2.subtract(e,shift(e,5,5)),.34)
def poly_m(p): m=np.zeros((1920,1080),np.uint8); cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA); return m
def glass(c,f,x,y,s,rot,box):       # vienas atspindys ir tamsesnė vidinė briauna
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(math.radians(rot)); X,Y,Wd,Hh=box
    c.rectangle(X,Y,Wd,Hh); c.clip(); c.set_source_rgba(0,0,0,.28); c.rectangle(X,Y,Wd,9); c.rectangle(X,Y,9,Hh); c.fill()
    c.set_source_rgba(1,1,1,.16); c.move_to(X+Wd*.58,Y); c.line_to(X+Wd*.80,Y); c.line_to(X+Wd*.44,Y+Hh); c.line_to(X+Wd*.22,Y+Hh); c.close_path(); c.fill(); c.restore()
CODE=cv2.imread('01_studija_darbinis.png')
WM=(np.abs(CODE.astype(int)-np.array([0x9c,0xbf,0xe0])).max(2)<14).astype(np.uint8)*255           # siena pagal darbinį kadrą
def base(p):
    a=cv2.imread(p).astype(np.float32); w=cv2.erode(WM,np.ones((3,3),np.uint8)); px=a[w>0]; med=np.median(px,axis=0)
    lum=a.mean(2); crack=((lum<med.mean()-26)&(np.indices(lum.shape)[1]>300)&(np.indices(lum.shape)[1]<530)&(np.indices(lum.shape)[0]>800)).astype(np.uint8)*255
    m=cv2.bitwise_and(cv2.dilate(WM,np.ones((3,3),np.uint8)),cv2.bitwise_not(cv2.dilate(((lum<95)*255).astype(np.uint8),np.ones((2,2),np.uint8)))); keep=cv2.bitwise_and(crack,w)
    a[(m>0)&(keep==0)]=med
    return a,med
def stage(p,on=False):
    a,med=base(p); img=a
    wall_m=np.zeros((1920,1080),np.uint8); wall_m[:1400]=255
    trays=np.zeros((1920,1080),np.uint8)
    for x,y,r in ((650,500,0),(870,500,0),(650,788,0),(870,788,0),(650,1076,0),(874,1080,5)):
        R=cv2.boxPoints(((x,y),(214,282),r)); trays=cv2.max(trays,poly_m(R))
    shelf=cv2.max(poly_m([(27,637),(463,637),(463,671),(27,671)]),cv2.max(poly_m([(69,665),(91,665),(91,715),(69,715)]),poly_m([(399,665),(421,665),(421,715),(399,715)])))
    solid=cv2.max(trays,shelf); wall_only=cv2.bitwise_and(wall_m,cv2.bitwise_not(solid))
    # 8. šviesos zonos: dvi plokščios pakopos
    z1=np.zeros((1920,1080),np.uint8); cv2.ellipse(z1,(360,900),(470,640),0,0,360,255,-1,cv2.LINE_AA)
    z2=np.zeros((1920,1080),np.uint8); cv2.ellipse(z2,(420,860),(760,950),0,0,360,255,-1,cv2.LINE_AA)
    dark(img,cv2.bitwise_and(cv2.bitwise_not(z2),wall_only),.09); lite(img,cv2.bitwise_and(z1,wall_only),.13)
    # 6. dėklai į foną
    t=(trays.astype(np.float32)/255)[...,None]; g=np.array([150,160,166],np.float32); egg=np.zeros((1920,1080),np.uint8); cv2.ellipse(egg,(870,396),(25,31),0,0,360,255,-1); q=t*(1-(egg.astype(np.float32)/255)[...,None])
    img[:]=img*(1-.50*q)+g*.50*q
    if on:                          # 7. ON AIR aureolė, dvi pakopos
        for rx,ry,k in ((330,190,.10),(230,120,.14)):
            h=np.zeros((1920,1080),np.uint8); cv2.ellipse(h,(760,292),(rx,ry),0,0,360,255,-1,cv2.LINE_AA); m=(cv2.bitwise_and(h,wall_m).astype(np.float32)/255*k)[...,None]; img[:]=img*(1-m)+np.array([50,60,255],np.float32)*m
    dark(img,cv2.bitwise_and(cv2.subtract(shift(solid,11,13),solid),wall_m),.20)
    # 3. stalas
    top=poly_m([(24,1398),(1056,1398),(1092,1486),(-12,1486)]); edge=poly_m([(0,1489),(1080,1489),(1080,1540),(0,1540)]); under=poly_m([(0,1545),(1080,1545),(1080,1606),(0,1606)])
    lite(img,top,.17); dark(img,edge,.24); dark(img,under,.34)
    desk0=img.copy()
    dm=np.zeros((1920,1080),np.uint8); dm[1396:]=255; dm=cv2.bitwise_and(dm,cv2.max(top,cv2.max(poly_m([(0,1484),(1080,1484),(1080,1920),(0,1920)]),np.zeros_like(top))))
    return img,desk0,dm,wall_m
def scene(p,on=False,pumpkin=True):
    a,med=base(p); img=a
    wall_m=np.zeros((1920,1080),np.uint8); wall_m[:1400]=255
    trays=np.zeros((1920,1080),np.uint8)
    for x,y,r in ((650,500,0),(870,500,0),(650,788,0),(870,788,0),(650,1076,0),(874,1080,5)):
        R=cv2.boxPoints(((x,y),(214,282),r)); trays=cv2.max(trays,poly_m(R))
    shelf=cv2.max(poly_m([(27,637),(463,637),(463,671),(27,671)]),cv2.max(poly_m([(69,665),(91,665),(91,715),(69,715)]),poly_m([(399,665),(421,665),(421,715),(399,715)])))
    solid=cv2.max(trays,shelf); wall_only=cv2.bitwise_and(wall_m,cv2.bitwise_not(solid))
    # 8. šviesos zonos: dvi plokščios pakopos
    z1=np.zeros((1920,1080),np.uint8); cv2.ellipse(z1,(360,900),(470,640),0,0,360,255,-1,cv2.LINE_AA)
    z2=np.zeros((1920,1080),np.uint8); cv2.ellipse(z2,(420,860),(760,950),0,0,360,255,-1,cv2.LINE_AA)
    dark(img,cv2.bitwise_and(cv2.bitwise_not(z2),wall_only),.09); lite(img,cv2.bitwise_and(z1,wall_only),.13)
    # 6. dėklai į foną
    t=(trays.astype(np.float32)/255)[...,None]; g=np.array([150,160,166],np.float32); egg=np.zeros((1920,1080),np.uint8); cv2.ellipse(egg,(870,396),(25,31),0,0,360,255,-1); q=t*(1-(egg.astype(np.float32)/255)[...,None])
    img[:]=img*(1-.50*q)+g*.50*q
    if on:                          # 7. ON AIR aureolė, dvi pakopos
        for rx,ry,k in ((330,190,.10),(230,120,.14)):
            h=np.zeros((1920,1080),np.uint8); cv2.ellipse(h,(760,292),(rx,ry),0,0,360,255,-1,cv2.LINE_AA); m=(cv2.bitwise_and(h,wall_m).astype(np.float32)/255*k)[...,None]; img[:]=img*(1-m)+np.array([50,60,255],np.float32)*m
    dark(img,cv2.bitwise_and(cv2.subtract(shift(solid,11,13),solid),wall_m),.20)
    # 3. stalas
    top=poly_m([(24,1398),(1056,1398),(1092,1486),(-12,1486)]); edge=poly_m([(0,1489),(1080,1489),(1080,1540),(0,1540)]); under=poly_m([(0,1545),(1080,1545),(1080,1606),(0,1606)])
    lite(img,top,.17); dark(img,edge,.24); dark(img,under,.34)
    desk0=img.copy()
    L=layer(lambda c:(at(c,oldtv,245,642,1.0,img=BOOM),glass(c,None,245,642,1,0,(-172,-268,312,228)))); put(img,L)
    put(img,layer(lambda c:lamp(c,on)))
    put(img,layer(lambda c:(at(c,big,752,1214,.90,rot=2,img=CL),glass(c,None,752,1214,.9,2,(-165,-668,330,564)))),sh=(13,15),op=.26)
    put(img,layer(lambda c:ghost(c,345,1440,1.2)),sh=(14,14),op=.20,rim=False,clip=wall_m)
    dm=np.zeros((1920,1080),np.uint8); dm[1396:]=255; dm=cv2.bitwise_and(dm,cv2.max(top,cv2.max(poly_m([(0,1484),(1080,1484),(1080,1920),(0,1920)]),np.zeros_like(top)))); m=(dm.astype(np.float32)/255)[...,None]; img[:]=img*(1-m)+desk0*m
    # 4. kontaktiniai šešėliai: plokščia elipsė, pastumta dešinėn
    for x,y,rx,ry in ((172,1464,92,15),(470,1486,262,15),(792,1464,58,12),(930,1464,56,12)):
        h=np.zeros((1920,1080),np.uint8); cv2.ellipse(h,(x,y),(rx,ry),0,0,360,255,-1,cv2.LINE_AA); dark(img,cv2.bitwise_and(h,dm),.40)
    for fn in (lambda c:at(c,mixer,440,1436,1.08),lambda c:at(c,mic,150,1466,1.0),lambda c:at(c,pot,775,1464,.66,thirsty=True,flip=True),lambda c:at(c,plastic,905,1464,.62)):
        put(img,layer(fn),sh=(9,8),op=.22)
    # mygtuko tūris
    def btn(c):
        at(c,lambda c:(c.save(),path(c,[(48,-54),((50,-128),(174,-128),(176,-54)),((160,-22),(64,-22),(48,-54))],'#000000',0),c.restore()),440,1436,1.08)
    e=cv2.erode(layer(btn)[...,3],K); dark(img,cv2.subtract(e,shift(e,-12,-17)),.30)
    return np.clip(img,0,255).astype(np.uint8)
if __name__=='__main__':
    R=[('Buvo (3)',cv2.imread('platus_C.png')),('3 su šviesa',scene('studija_C.png')),('1 su šviesa',scene('studija_A.png')),('3, kai ON AIR dega',scene('studija_C.png',on=True))]
    o=Image.new('RGB',(1720,1140),'#f4efe4'); d=ImageDraw.Draw(o)
    for i,(n,im) in enumerate(R):
        cv2.imwrite(f'sviesa_{i}.png',im); im=Image.fromarray(im[...,::-1]); x=20+i*425; o.paste(im.resize((400,711),Image.LANCZOS),(x,60)); d.text((x,20),n,font=F(27),fill='#222'); o.paste(im.resize((152,270),Image.LANCZOS),(x+124,840))
    d.text((20,805),'Telefono dydžiu:',font=F(22),fill='#777'); o.save('studijos_sviesa.png')
