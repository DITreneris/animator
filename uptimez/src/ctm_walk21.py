"""Coming to the Meeting 2.1: the Client walks in on his own legs (rules-legs row `toward (paint)`, ledger 117): the
rig body drawn by code at each point of the walk; below the jacket hem the legs of the canon cycle B (uptimez
pic_legs/client_gemini/library_v1/walk36_B), scaled so hem-to-floor matches the rig, the hand and jacket kept on top.
Run from uptimez/src: python3 ctm_walk21.py  (F=0,11 renders only those frames)"""
import copy, os, sys, math
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '.')
import rv_board4_act1, ctm_scenes as CS, bld_blocking as B, bld_rooms as R, bld_talk as T, ctm_big_hands as BH
BH.SOFIA[0]=True; BH.BAG[0]=True; T.INVITE[0]=False; BH.install()
LIB='/home/claude/uptimez/the-blueprint/rough_work/pic_legs/client_gemini/library_v1/walk36_B'
src=CS.shot_src('2.1'); cam=B.CAMS3[src['cam']][1]
GREEN=np.array([112,128,78]); TROU=np.array([69,71,82]); SKIN=np.array([232,176,136])
def near(a,c,t): return (np.abs(a-c).sum(2)<t)
def jacket(a): return (a[...,1]>a[...,0]+8)&(a[...,1]>a[...,2]+30)&(a[...,1]>90)
def rend(who):
    s=copy.deepcopy(src); s['who']=who
    T.v5_people(True)
    try: R.render(B.shot3_fn(s), B.MOOD[B.CAMS3[s['cam']][0]]).write_to_png('/tmp/_r.png')
    finally: T.v5_people(False)
    return np.asarray(Image.open('/tmp/_r.png').convert('RGB')).astype(np.int32)
plate=rend([w for w in src['who'] if w[0]!='client'])
cl=[w for w in src['who'] if w[0]=='client'][0]
# the cell: hem, floor, centre
cells=[np.asarray(Image.open('%s/f%02d.png'%(LIB,i)).convert('RGB')).astype(np.int32) for i in range(1,37)]
def cell_geo(a):
    g=jacket(a); ys,xs=np.nonzero(g); hem=ys.max()
    sh=(a[...,0]>230)&(a[...,1]>230)&(a[...,2]>220); cx=np.nonzero(sh)[1].mean()
    return hem,cx
c0=cells[0]; bgw=np.median(c0[5:40,5:40].reshape(-1,3),0); bgf=np.median(c0[-12:-4,5:40].reshape(-1,3),0)
def _line_rows(a):
    d=(a.sum(2)<330); rows=[y for y in range(a.shape[0]) if d[y,:40].mean()>0.6 and d[y,-40:].mean()>0.6]
    return rows
LINE_ROWS=sorted(set(_line_rows(cells[0])))
print("line rows", LINE_ROWS)
FLOOR_C=max(np.nonzero(near(c,np.array([110,70,40]),120))[0].max() for c in cells)  # boots' lowest row over the cycle
def cell_legs(a):
    hem,cx=cell_geo(a)
    m=(np.abs(a-bgw).sum(2)>45)&(np.abs(a-bgf).sum(2)>45)
    lum=a.mean(2); sat=a.max(2)-a.min(2)
    m&=~((lum>120)&(sat<30))            # no floor shadow
    skin=cv2.dilate(near(a,SKIN,90).astype(np.uint8),np.ones((9,9),np.uint8))>0
    m&=~skin                             # no hand, nor its outline
    core=(near(a,TROU,70)|near(a,np.array([110,70,40]),110))
    for ly in LINE_ROWS:                 # the cell's own floor line (its colour passes for trousers): on its rows keep
        cols=core[max(0,ly-7)]|core[min(a.shape[0]-1,ly+7)]   # only the columns where a leg runs through
        cols=cv2.dilate(cols.astype(np.uint8)[None],np.ones((1,5),np.uint8))[0]>0
        for yy in range(max(0,ly-3),ly+4):
            m[yy]&=cols
    m[:hem-3]=False
    legs=(near(a,TROU,70)|near(a,np.array([110,70,40]),110))&m      # the trousers and boots themselves
    for ly in LINE_ROWS: legs[max(0,ly-3):ly+4]&=m[max(0,ly-3):ly+4]
    m&=cv2.dilate(legs.astype(np.uint8),np.ones((7,7),np.uint8))>0  # nothing far from them (the floor line, the wall)
    return m,hem,cx
def planted(ci, a):
    """the planted boot's sole centre in the cell: his left boot (the picture's right half) in 1-18, his right in
    19-36; the boot pixels (not the shadow) in the lowest quarter, on that side of the body's centre"""
    boot=near(a,np.array([110,70,40]),90)&(a[...,0]>a[...,2]+40); boot[:int(a.shape[0]*0.75)]=False
    _,cx=cell_geo(a)
    ys,xs=np.nonzero(boot)
    side=xs>cx if ci<18 else xs<cx
    xs,ys=xs[side],ys[side]
    return float(np.median(xs)), float(ys.max())
PL=[planted(i, cells[i]) for i in range(36)]

P0,P1=(3.5,1.0),(3.5,1.9)
SEG={}
HALF=8.0                                      # px at 540: half a step's sideways travel (~0.7 px a frame x 22 frames / 2)
HOLD=[os.environ.get('HOLD','1')=='1']       # the planted-boot hold, per leg (third try, ledger 118); HOLD=0 turns it off
N=int(round(1.5*30)); out='/tmp/ctm_motion_2_1_walk'; os.makedirs(out,exist_ok=True)
only=[int(x) for x in os.environ.get('F','').split(',') if x]
for f in range(N):
    if only and f not in only: continue
    u=f/(N-1); p=(P0[0]+(P1[0]-P0[0])*u, P0[1]+(P1[1]-P0[1])*u)
    full=rend([w if w[0]!='client' else ('client',p,cl[2])+tuple(cl[3:]) for w in src['who']])
    dm=(np.abs(full-plate).sum(2)>25)
    X,Y=cam.scr((p[0],p[1],0.0))
    g=jacket(full)&dm; g[int(Y):]=False; g[:, :max(0,int(X)-70)]=False; g[:, int(X)+70:]=False; ys,xs=np.nonzero(g); hem=ys.max()
    sk=(cv2.dilate(near(full,SKIN,90).astype(np.uint8),np.ones((5,5),np.uint8))>0)&dm
    frame=full.copy()
    er=dm.copy()
    faint=(np.abs(full-plate).sum(2)>6); box=np.zeros_like(faint); box[hem:int(Y)+20, max(0,int(X)-140):int(X)+140]=True
    er|=faint&box                        # the rig's faint floor shadow under its own feet goes too
    er[:hem+1]=False; er&=~sk
    er=cv2.dilate(er.astype(np.uint8),np.ones((3,3),np.uint8))>0
    frame[er]=plate[er]
    ci=int(f*36/N)
    a=cells[ci]; m,hc,cx=cell_legs(a)
    k=(Y-hem)/(FLOOR_C-hc)
    h,w=a.shape[:2]
    a2=cv2.resize(a.astype(np.uint8),(int(w*k),int(h*k)),interpolation=cv2.INTER_AREA).astype(np.int32)
    m2=cv2.resize(m.astype(np.uint8)*255,(int(w*k),int(h*k)),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    ox=int(round(X-cx*k)); oy=int(round(hem-hc*k))
    H,W=frame.shape[:2]
    y0,x0=max(0,oy),max(0,ox); y1,x1=min(H,oy+a2.shape[0]),min(W,ox+a2.shape[1])
    # the legs on a full-frame layer, then one affine about the hem that holds the planted boot where it landed
    # (the cycle walks on the spot; the body moves on: without this the planted boot slides ~0.7 px a frame)
    L=np.zeros((H,W,3),np.float32); M=np.zeros((H,W),np.float32)
    L[y0:y1,x0:x1]=a2[y0-oy:y1-oy,x0-ox:x1-ox]; M[y0:y1,x0:x1]=m2[y0-oy:y1-oy,x0-ox:x1-ox]
    # each leg leans on its own about the hem (third try, Tomas "C"): the planted one holds its boot where it landed;
    # the other swings from where it lifted to half a step ahead, where it lands (the steps alternate ahead/behind)
    seg=0 if ci<18 else 1
    P='R' if seg==0 else 'L'; S='L' if P=='R' else 'R'           # R: the picture's right leg (his left)
    bx,by=PL[ci]; pcx=ox+bx*k
    hh=max(1.0,Y-hem); sy=1.0
    if SEG.get('seg')!=seg:
        first=('seg' not in SEG)
        SEG['seg']=seg; SEG['f0']=f
        land=SEG.get('o',{}).get(P,0.0) if not first else 0.0
        SEG['pt']=(pcx+land, Y)
        SEG['lift']=SEG.get('o',{}).get(S,0.0)
    o={}
    o[P]=SEG['pt'][0]-pcx
    n_seg=N*18/36.0; u=min(1.0,(f-SEG['f0'])/max(1.0,n_seg))
    o[S]=SEG['lift']*(1-u)+HALF*u
    SEG['o']=o
    sy=(SEG['pt'][1]-hem)/hh
    xmid=ox+cx*k
    xx=np.arange(W)[None,:]
    LL=np.zeros_like(L); MM=np.zeros_like(M)
    for side in ('L','R'):
        part=(xx<xmid) if side=='L' else (xx>=xmid)
        sx=o[side]/hh
        A=np.float32([[1,sx,-sx*hem],[0,sy,hem-sy*hem]])
        Ms=cv2.warpAffine(M*part,A,(W,H),flags=cv2.INTER_LINEAR)
        Ls=cv2.warpAffine(L,A,(W,H),flags=cv2.INTER_LINEAR)
        LL=LL*(1-Ms[...,None])+Ls*Ms[...,None]; MM=np.maximum(MM,Ms)
    if HOLD[0]:
        # a few pixels of one leg can sit past the split and lean with the other: drop the specks that come loose
        b=(MM>0.25).astype(np.uint8); n_,lab,st,_=cv2.connectedComponentsWithStats(b)
        keep_=np.zeros(n_,bool); keep_[1:]=st[1:,4]>=40
        MM=MM*keep_[lab]
        L,M=LL,MM
    y0,y1,x0,x1=0,H,0,W
    sub=frame.astype(np.float32); mm=M[...,None]
    leg=L
    keep=(sk|(jacket(full)&dm))[y0:y1,x0:x1,None]     # the hand and the jacket stay on top
    mm=mm*(~keep)
    frame[y0:y1,x0:x1]=(sub*(1-mm)+leg*mm).astype(np.int32)
    Image.fromarray(frame.astype(np.uint8)).save('%s/f%04d.png'%(out,f))
print('ok')
if not only:
    import subprocess
    mp4 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'coming-to-the-meeting', 'animatic', 'ctm_motion_2_1_walk.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', out + '/f%04d.png', '-vf', 'format=yuv420p',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', mp4], check=True)
    print(mp4)
