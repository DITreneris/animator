import paths
import sys; from gags import *; from bugs import flyc; import group as GR
from scipy import ndimage as N
MIC={'117':(64,331),'121':(58,331),'125':(58,331),'150':(64,331),'163':(54,331),'171':(58,331),'180':(396,331),'188':(399,331),'200':(405,331),'250':(422,331),'300':(432,331),'309':(433,331),'317':(438,331)}
import lips as LS
STAND={'034','051','017','100','325','350'}
def load(k,mo=None):
    a=np.array(Image.open(f'tug/{k}.jpg').convert('RGB')).astype(np.float32); a=LS.relip(a,LS.lenses(a,(500,60,780,280),33),mo) if mo is not None else a; a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); a=cv2.bilateralFilter(a,7,24,4); a=(a+.7*(a-cv2.GaussianBlur(a,(0,0),2.4))).clip(0,255)
    r,g,b=a[...,0],a[...,1],a[...,2]; al=1-np.clip((g-np.maximum(r,b)-30)/130,0,1); al[al<.06]=0
    if k in MIC: m=MIC[k][0]*2; al[:,:max(0,m-1)]=0; al[765:,:750]=0          # his cable goes; ours leads to the bug
    s=al>.6; ix=N.distance_transform_edt(~s,return_indices=True)[1]; a[...,1]=np.minimum(g,np.maximum(r,b)+4); a=np.where(s[...,None],a,a[ix[0],ix[1]]); l,n=N.label(al>.3)
    if k in MIC and n>1: z=N.sum(al>.3,l,range(1,n+1)); al*=N.binary_dilation(l==1+int(np.argmax(z)),iterations=2)
    return surf(np.dstack([a,al*255]).astype(np.float32))
SEQ='034 051 051 017 100 034 051 100 117 121 125 150 150 163 171 171 180 188 200 200 250 250 300 309 325 325 350 034 051 051 034 017'.split()
T={}
def pic(k,g):
    q=(k,LS.idx(g) if k in STAND else None)
    if q not in T: T[q]=load(*q)
    return T[q][0]
def lerp(P,x):
    for (a,u),(b,v) in zip(P,P[1:]):
        if x<=b: return u+(v-u)*sm((x-a)/(b-a))
    return P[-1][1]
def shot(g):          # three fixed cameras, cut on the beat: close, the tug of war, close
    d=g//2; k=SEQ[d]; b=g/16; S=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); c=cairo.Context(S); tug=16<=g<48
    if tug: Z=1.22; FY=1440; B=lerp([(16,52),(31,52)],g) if d<16 else {16:-150,17:-240}.get(d,-300); fx=lambda X:X*Z+B; fl=905; bs=.76; BX=(190,540,890)
    else: Z=1.85; FY=1665; fx=lambda X:(X-640)*Z+530; fl=845; bs=.88; BX=(165,540,915)
    fy=lambda Y:FY+(Y-690)*Z; box(c,0,0,VW,VH,'1b2560')
    for q in range(12): t=q*math.pi/6+g*.012; c.move_to(540,fl-260); c.line_to(540+2400*math.cos(t),fl-260+2400*math.sin(t)); c.line_to(540+2400*math.cos(t+.26),fl-260+2400*math.sin(t+.26)); c.close_path(); c.set_source_rgb(*hx('2c3a86' if q%2 else '4a2f86')); c.fill()
    for q in range(9): x=-20+q*140; c.new_path(); c.rectangle(x-26,-60,52,110); fs(c,'2b2d38',8); ell(c,x,62,44,30,['ff4f8b','ffd35c','5fd3e8'][(q+int(b))%3],8)
    box(c,0,fl,VW,1100,'2a1230'); c.rectangle(-20,fl,VW+40,26); fs(c,'8a2f7e',8)
    for q in range(16): ell(c,-30+q*76,fl+85,15,15,'ffd35c' if (q+int(b*2))%2 else '7a4a2c',5)
    box(c,0,fl+165,VW,1100,'3a1a44'); box(c,0,fl+165,VW,14,'5b2a66')
    for w_,x in zip(('MAX','RUSH','KEVIN'),BX): ell(c,x,fl+2,120,12,'1a0a20'); GR.put(c,w_,g,x,fl+4,bs,dim=.24)
    for rx,co in((520,'4a2456'),(400,'5a2d66')): ell(c,fx(640) if not tug else 540,fy(694),rx,rx*.12,co)          # his spot of light on the floor
    ell(c,fx(640),fy(692),235*Z,16*Z,'1e0d26'); c.save(); c.translate(fx(0),fy(0)); c.scale(Z/2,Z/2); c.set_source_surface(pic(k,g),0,0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    if tug and 32<=g<44:          # his heels slide
        q=(g-32)/12
        for n in range(5): ell(c,fx(500+(n%2)*220)+90+q*(60+n*34),fy(684)-q*(20+n*9),(30-n*2)*(1-q)+2,(24-n*2)*(1-q)+2,'d9c7e6',5)
    wa=-.62+(.42 if g%2 else -.12)
    if g<16: q=sm(g/12); x=fx(480+(512-480)*q)-420*(1-q); y=fy(120+(215-120)*q)-70*math.sin(math.pi*q); flyc(c,x,y,300,lid=.1,wing_a=wa,rot=.12*math.sin(g*.5),look=(.8,.3),mouth=3+3*q)
    elif tug:
        m=MIC[k]; X=fx(m[0])-(98 if d<16 else 128); Y=fy(m[1])-14+7*math.sin(g*1.1); c.move_to(fx(m[0]+6),fy(m[1])); c.line_to(X+40,Y+24); c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_cap(1); c.stroke()
        flyc(c,X,Y,262,lid=.32,wing_a=wa*1.4,rot=-.32+.06*math.sin(g*1.7),look=(.9,0),mouth=9)
        if g<21:
            for n in range(9): a=n*.7; r=70+(g-16)*28; c.move_to(fx(m[0])+r*math.cos(a),fy(m[1])+r*math.sin(a)); c.line_to(fx(m[0])+(r+44)*math.cos(a),fy(m[1])+(r+44)*math.sin(a)); c.set_source_rgb(*hx('fff2a8')); c.set_line_width(11); c.stroke()
    else:
        q=(g-48)/11
        if q<1: flyc(c,190-120*q,fy(250)-1100*q+500*q*q,300*(1+.9*q),lid=.0,wing_a=wa,rot=-q*7.5,look=(0,-.6),mouth=16)
    return np.ndarray((VH,VW,4),np.uint8,S.get_data())[...,2::-1].copy()
if __name__=='__main__':
    os.makedirs('pov/stage',exist_ok=True)
    if sys.argv[1]=='still': w=Image.new('RGB',(2160,1280)); [w.paste(Image.fromarray(shot(g)).resize((360,640)),(q%6*360,q//6*640)) for q,g in enumerate((0,10,14,16,20,26,30,33,40,48,52,60))]; w.save('view/st.png')
    else:
        from multiprocessing import Pool
        def one(g): Image.fromarray(shot(g)).save(f'pov/stage/{g:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(64)))
