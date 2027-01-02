"""Start pictures for the hand clips (Tomas 14:57): 1 the lock, the pick and the hand on green; 2 the hands and the bag on pink (the bag is green). -> ../uzsakymas/"""
import we_closed_board_v2 as B, we_closed_stills_v1 as A, cv2, numpy as np
from we_closed_stills_v1 import W,H,K,GOLD,INK,surf,over,rr,fs,paste
O="/home/claude/ag/heist/uzsakymas/"; GR=(64,177,0); PK=(255,60,255)
def bg(c): im=np.zeros((H,W,3),np.float32); im[:]=c; return im
def lock(im):
    s,c=surf(); rr(c,416,1160,112,224,26); fs(c,GOLD,9); c.set_source_rgb(1,.88,.5); c.set_line_width(5); rr(c,428,1172,88,200,18); c.stroke()
    for y in (1186,1358): c.arc(472,y,8,0,7); fs(c,(.55,.38,.14),4)
    c.set_source_rgb(*INK); c.arc(464,1258,19,0,7); c.fill(); c.move_to(455,1262); c.line_to(446,1320); c.line_to(482,1320); c.line_to(473,1262); c.fill(); return over(im,s)
S=W/700; o=A.pickhand(); ox,oy=(464+25-380)*S,760                                                        # the hand at the final size, its outline drawn new and smooth
o[...,:3]*=1; g=cv2.resize(o,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).clip(0,255); hh,ww=g.shape[:2]; lay=np.zeros((H,W,4),np.float32); lay[int(oy+oy*0):int(oy)+hh,int(ox):int(ox)+ww]=g[:, :W-int(ox)]
m=cv2.GaussianBlur((lay[...,3]>128).astype(np.float32),(0,0),6); m=(m>.5).astype(np.uint8); co=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype(np.float32); k=15; co=np.stack([np.convolve(np.r_[co[-k:,q],co[:,q],co[:k,q]],np.ones(k)/k,'same')[k:-k] for q in (0,1)],1)
a=lock(bg(GR)); z=np.zeros((H,W,3),np.float32); z[:]=GR; z=lock2=over(z,surf()[0])
def big(im):
    s,c=surf(); c.translate(-380*S,-1262*S+oy-6); c.scale(S,S); rr(c,416,1160,112,224,26); fs(c,GOLD,9); c.set_source_rgb(1,.88,.5); c.set_line_width(5); rr(c,428,1172,88,200,18); c.stroke()
    for y in (1186,1358): c.arc(472,y,8,0,7); fs(c,(.55,.38,.14),4)
    c.set_source_rgb(*INK); c.arc(464,1258,19,0,7); c.fill(); c.move_to(455,1262); c.line_to(446,1320); c.line_to(482,1320); c.line_to(473,1262); c.fill(); return over(im,s)
a=big(bg(GR)); kx,ky=(464-380)*S+4,oy+2
full=np.zeros((H,W),np.uint8); cv2.fillPoly(full,[np.int32(co)],1); al=cv2.GaussianBlur(full.astype(np.float32),(0,0),.8)[...,None]; body=lay[...,:3]*(lay[...,3:]/255)+np.array([33,29,40.])*(1-lay[...,3:]/255)
px,py=ox+62*S,oy+62*S
s_,c=surf(); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(27); c.move_to(px+40,py+34); c.line_to(kx,ky); c.stroke(); c.set_source_rgb(.74,.76,.78); c.set_line_width(12); c.move_to(px+40,py+34); c.line_to(kx,ky); c.stroke(); a=over(a,s_)
a=a*(1-al)+body*al; cv2.polylines(a,[np.int32(np.round(co*16))],True,(33,29,40),10,cv2.LINE_AA,4)
s_,c=surf(); q0=np.array([px+6,py+24]); u=np.array([kx,ky])-q0; u/=np.hypot(*u); n=np.array([-u[1],u[0]]); P=[q0+n*24,q0+u*78+n*9,q0+u*78-n*9,q0-n*24]; c.move_to(*P[0]); [c.line_to(*v) for v in P[1:]]; c.close_path(); c.set_source_rgb(.66,.69,.73); c.fill(); c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_join(1); c.set_line_cap(1)
c.move_to(*P[0]); c.line_to(*P[1]); c.stroke(); c.move_to(*P[2]); c.line_to(*P[3]); c.stroke(); a=over(a,s_)
s_,c=surf(); xs=ox+383*S; c.rectangle(xs-4,oy+76*S,80,268*S); fs(c,(.10,.10,.12),11); c.rectangle(xs+74,oy+56*S,W,308*S); fs(c,(.95,.94,.91),12); a=over(a,s_)
cv2.imwrite(O+"zalias_1_spyna_visraktis_ranka.png",a.clip(0,255).astype(np.uint8))
b=cv2.imread(K+"bagyes.png",-1).astype(np.float32); m=b[...,3]>250; ys,xs=np.where(m); b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]; b[...,3]=np.where(b[...,3]<200,0,b[...,3]); s=820/b.shape[1]; b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
im=paste(bg(PK),b,130,600); im=B.arm(im,"gripL",-40,1330,1.35); im=B.arm(im,"gripR",660,1330,1.35); cv2.imwrite(O+"rozinis_2_krepsys_rankos.png",im.clip(0,255).astype(np.uint8))
cv2.imwrite(K+"z.png",np.hstack([cv2.resize(cv2.imread(O+f),(720,1280)) for f in ("zalias_1_spyna_visraktis_ranka.png","rozinis_2_krepsys_rankos.png")]))
