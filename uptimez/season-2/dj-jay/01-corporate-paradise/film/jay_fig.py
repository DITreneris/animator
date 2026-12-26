"""Jay iš Gemini: kūnas iš jay_look, galva iš veidų lapo (plokštesnė, be blizgesio akyse)."""
from gscene import *
KS=2496/2361; KL=1728/1659
def poly_mask(sh,P): m=np.zeros(sh,np.uint8); [cv2.fillPoly(m,[np.int32(np.array(p)*8)],255,cv2.LINE_AA,3) for p in P]; return m
def head(i):
    r=cv2.imread(f'g/jay_f{i}.png',-1); X,Y=30,75
    P=[[(0,0),(2000,0),(2000,546),(0,546)],[(0,540),(188,540),(188,580),(0,580)],[(440,540),(2000,540),(2000,548),(440,548)],[(176,470),(234,613),(402,613),(459,470)]]
    P=[[((x-X)*KS,(y-Y)*KS) for x,y in p] for p in P]; m=poly_mask(r.shape[:2],P); r=r.copy(); r[...,3]=cv2.min(r[...,3],m); return r
def body():
    r=cv2.imread('g/jay_look.png',-1); P=[[(x*KL,y*KL) for x,y in ((640,800),(1022,800),(1088,868),(1160,1500),(1090,2150),(570,2150),(500,1500),(570,868))]]
    r=r.copy(); r[...,3]=cv2.min(r[...,3],poly_mask(r.shape[:2],P)); return r
def jay(i,cx=335,chin=1172,s=1.04,size=(1080,1920)):
    b,h=body(),head(i); sb=.557*s; sh=.858*s
    B,_=warp(b,sb,cx,chin,ax=830*KL/b.shape[1],ay=905*KL/b.shape[0],size=size); H,_=warp(h,sh,cx,chin,ax=(318-30)*KS/h.shape[1],ay=(609-75)*KS/h.shape[0],size=size)
    a=H[...,3:].astype(np.float32)/255; return np.clip(B*(1-a)+H,0,255).astype(np.uint8)
if __name__=='__main__':
    import gscene; O=gscene.layer
    def W(i,**k):
        J=jay(i); gscene.layer=lambda f:J if f=='JAY' else O(f); im=wide(who='JAY',**k); gscene.layer=O; return im
    P=[('Kalba',W(2,news=False,clip=False)),('„Oh. UptimeZ exploded.“',W(5,clip=False)),('„There is a ficus in there!“',W(6,clip=False))]
    o=Image.new('RGB',(1660,820),'#f4efe4'); d=ImageDraw.Draw(o)
    for i,(n,im) in enumerate(P):
        cv2.imwrite(f'jay3_{i}.png',im); d.text((20+i*545,18),n,font=F(29),fill='#222'); o.paste(Image.fromarray(im[...,::-1]).crop((0,150,1080,1650)).resize((525,729),Image.LANCZOS),(20+i*545,66))
    o.save('jay_studijoje_gemini.png')
    fl=cv2.imread('05_stilius_flora_vale.png'); bg=np.full((620,1500,3),fl[5,5],np.uint8); bg[:,:525]=fl[:,:525]; bg[:,975:]=fl[:,525:]; bg[600:]=fl[5,5]
    J=jay(1,cx=745,chin=374,s=.70,size=(1500,620)); a=J[...,3:]/255.; cv2.imwrite('jay_salia.png',(bg*(1-a)+J[...,:3]).clip(0,255).astype(np.uint8))
