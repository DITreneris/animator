import cv2,numpy as np,glob
from cs import get
def g(p): return cv2.imread(get(p),-1)
def grid(p,r,c,n,pad=8):  # 1-based cell
    im=g(p); h,w=im.shape[:2]; i,j=(n-1)//c,(n-1)%c
    return im[i*h//r+pad:(i+1)*h//r-pad, j*w//c+pad:(j+1)*w//c-pad]
def cut(im,thr=20,hole=10**9):
    """background removed by flood from the border"""
    if im.shape[2]==4: return im
    b=im[:6].reshape(-1,3); bg=np.median(b,0); d=np.abs(im.astype(int)-bg).max(2); n,l=cv2.connectedComponents((d<thr).astype('uint8'),connectivity=4)
    e=np.unique(np.r_[l[0],l[:,0],l[:,-1],l[-1]]); m=(~np.isin(l,[t for t in e if t])).astype('uint8')
    k,ll,s,_=cv2.connectedComponentsWithStats(m); m=(ll==1+s[1:,4].argmax()).astype(np.float32); m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),.8)
    return np.dstack([im,(m*255).astype('uint8')])
def frac(p,x0,y0,x1,y1):
    im=g(p); h,w=im.shape[:2]; return im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
C='a:characters/'; P='u:pic_hands/'; V=C+'new_faces_library/'
S=C+'politician/gemini/suzan_sheet_picked.jpg'; K=C+'politician/gemini/40a_sheet_62_picked.jpg'; M=C+'npc_walkers/mustard_man/sheet_32c_picked.jpg'
W=C+'politician/SOT_politician_v2.png'
A={
'cain_prie_palanges':g(C+'politician/bow/04.png'),'cain_zemyn':g(C+'politician/bow/12.png'),
'cain_begte':g(C+'politician/smile_R_01.png'),'cain_sukandes':g(C+'politician/turn_04.png'),'cain_nugara':frac(W,.775,.0,.875,.53),
'suzan_ziuri':frac(S,.67,.64,.83,.99),'suzan_isgastis':frac(S,.34,.64,.5,.99),'suzan_chalatas':frac(S,.885,.06,.985,.6),
'sunus_zaidzia':g(P+'cain_gemini/family_table_v1/boy_alone_1.png'),'sunus_visas':frac(C+'politician/gemini/family_front_picked.jpg',.41,.28,.61,.98),
'tyrejas_priekis':frac(M,.12,.03,.29,.68),'tyrejas_nugara':frac(M,.71,.03,.88,.68),'tyrejas_nustebes':frac(M,.71,.7,.88,.99),
'vale_moja':grid(V+'bodies_v2/vale_09-16_A.jpg',2,4,2,14),'vale_nugara':grid(V+'bodies/vale_W_walk.jpg',4,4,15),'vale_puodelis':grid(V+'bodies_v2/vale_09-16_A.jpg',2,4,7,14),'vale_zemyn_telefonas':g('a:location-pack/vale/gemini/people/phone_down/08.png'),
'otto_graztas':g(P+'otto_gemini/drill_v1/cut/3_drill_up.png'),'otto_mirkteli':g(P+'otto_gemini/drill_v1/cut/2_peeps.png'),'otto_moja':grid(V+'bodies_v2/otto_01-08.jpg',2,4,4,14),
'robotas_lange':frac('a:gemini-orders/robot-cu/r2_face_take1.jpg',0,.18,1,1),'robotas_lupa':grid(P+'robot_gemini/library_v1/robot_library_E_repair.png',4,4,15),
'pam_puodelis':grid(P+'pam_gemini/library_v1/pam_library_D_basic.png',4,4,14),'pam_atsiremusi':grid(P+'pam_gemini/library_v1/pam_library_D_basic.png',4,4,16),'pam_zirkles':grid(P+'pam_gemini/library_v1/pam_library_E_office.png',4,4,5),'pam_ziuronai':grid(P+'pam_gemini/library_v1/pam_library_F_hobbies.png',4,4,16),
}
if __name__=='__main__':
    cols=7; w,h=130,152; k=2; T=[]
    nocut={'sunus_zaidzia','robotas_lange'}
    for n,im in A.items():
        cv2.imwrite(f'picks/{n}.png',im)
        q=im if n in nocut else cut(im)
        room=np.full((h*k,w*k,3),(96,190,250),'uint8')
        if q.shape[2]==4:
            ys,xs=np.where(q[...,3]>120); q=q[ys.min():ys.max()+1,xs.min():xs.max()+1]
            if q.shape[0]>1.9*q.shape[1]*.8 and q.shape[0]>1.35*q.shape[1]: q=q[:int(q.shape[0]*.58)]   # waist up
            s=min(h*k*.9/q.shape[0],w*k*.98/q.shape[1]); q=cv2.resize(q,None,fx=s,fy=s,interpolation=3); H,Wq=q.shape[:2]; x=(w*k-Wq)//2; a=q[...,3:]/255.
            room[h*k-H:,x:x+Wq]=(room[h*k-H:,x:x+Wq]*(1-a)+q[...,:3]*a)
        else:
            s=max(h*k/q.shape[0],w*k/q.shape[1]); q=cv2.resize(q,None,fx=s,fy=s,interpolation=3); x=(q.shape[1]-w*k); x=x if n=='sunus_zaidzia' else x//2; room[:]=q[:h*k,x:x+w*k]
        cv2.rectangle(room,(0,0),(w*k-1,h*k-1),(20,15,18),7)
        t=np.full((h*k+24,w*k+6,3),(150,105,85),'uint8'); t[24:,:w*k]=room; cv2.putText(t,n,(4,17),0,.5,(255,255,255),1,16); T.append(t)
        print(n,im.shape[1],'x',im.shape[0])
    while len(T)%cols: T.append(np.full_like(T[0],120))
    big=np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]); cv2.imwrite('langu_bandymas.png',big)
    print(big.shape)
