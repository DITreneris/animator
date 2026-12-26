from lenta import *; import lenta
U='gemini/'
PZ={}
def pose(n,f,poly_keep):                 # kūnas be galvos + ranka/daiktas virš galvos
    c=cv2.imread(U+f+'-image.jpg'); k=c.shape[1]/1659; r=bgcut(c,15); h,w=c.shape[:2]
    P=lambda pts:[[(x*k,y*k) for x,y in p] for p in pts]
    top=r.copy(); top[...,3]=cv2.min(r[...,3],jay_fig.poly_mask((h,w),P([poly_keep['top']]))) if 'top' in poly_keep else 0
    bod=r.copy(); bod[...,3]=cv2.min(r[...,3],jay_fig.poly_mask((h,w),P(poly_keep['body']))); PZ[n]=(bod,top,k)
pose('moja','040920b0',dict(body=[[(0,300),(415,300),(415,880),(640,880),(700,900),(960,900),(1100,900),(1400,1100),(1400,2212),(0,2212)]]))
pose('piest','c7869f93',dict(body=[[(0,440),(400,440),(400,800),(600,880),(640,868),(1030,868),(1400,1000),(1400,2212),(0,2212)]],top=[(200,150),(490,150),(498,240),(503,284),(585,333),(588,341),(563,378),(492,337),(490,354),(460,391),(439,434),(420,500),(200,500)]))
pose('tel','a6d794f8',dict(body=[[(0,860),(520,860),(560,960),(690,880),(960,880),(1400,1000),(1400,2212),(0,2212)]],top=[(330,480),(455,515),(487,560),(522,720),(556,740),(560,890),(530,1000),(330,1000)]))
_jay=lenta.jay
def jay(f,cx=335,chin=1172,wave=False,z=1):
    if not isinstance(f,tuple): return _jay(f,cx,chin,wave,z)
    f,n=f; bod,top,k=PZ[n]; s=.557*1.04*KL/k*z if False else .6034/k*z
    KW=dict(ax=830*k/bod.shape[1],ay=905*k/bod.shape[0]); B=warp(bod,s,cx,chin,**KW)[0]
    r=headm(bgcut(face(f))); H=warp(r,150/(168*KSR/1.051)*z,cx,chin,ax=288*KSR/r.shape[1],ay=537*KSR/r.shape[0])[0]
    return merge(merge(B,H),warp(top,s,cx,chin,**KW)[0])
KL=jay_fig.KL; lenta.jay=jay
def cam(im,x0,y0,z): return cv2.warpAffine(im,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
lenta.cam=cam
KM=(-108,430,1.5); KP=(-12,400,1.6)
def flora_tel(tv=None):
    a=shop(2,None,tv); b=cv2.imread(R_+'episodes/inserts/r1-roses/set_gemini/flora_shop_r1_v2.png')
    lenta._noF=True; a=shop(2,None,tv); lenta._noF=False
    c=cv2.imread(U+'7b8fec66-image.jpg'); k=c.shape[1]/1659; r=bgcut(c,15); f=a.astype(np.float32); put(f,warp(r,.662/k,350,1205,ax=830/1659,ay=1118/2212)[0],sh=(12,14),op=.18,rim=False); return f.clip(0,255).astype(np.uint8)
