"""One Sip: three places, each with its clean set and its cameras: Pam's office | Vale's window (one zoom) | the street broadcast"""
from kadrai_v2 import *
import kadrai_v2 as K
DP=HERE+"planai/"; os.makedirs(DP+"dekoracijos",exist_ok=True)
def save(n,im): cv2.imwrite(DP+n,im.clip(0,255).astype(np.uint8)); return im
# ---- 1 Pam's office: the camera stands at the street window and looks in
def room(k=2.32,dy=150):
    im=office(11,0,k,dy); im[:dy+6]=np.median(im[dy+8:dy+14].reshape(-1,3),0); fl=dy+int(445*k); im[fl:]=(52,40,40)
    return draw(im,lambda c:(c.rectangle(-10,fl,1100,26),fill(c,(.20,.15,.15),7),[(c.move_to(x0,fl+26),c.line_to(x1,1930),c.set_source_rgb(.19,.14,.15),c.set_line_width(6),c.stroke()) for x0,x1 in ((120,-160),(360,240),(620,700),(860,1120),(1060,1500))]))
def p_wide(who="mug",d=0,clean=False):
    im=room()
    if not clean: im=at(im,pam(who),2.0,151,274,470+d,1210)
    im=desk(im,120+d,860+d,1210,330,38); im=draw(im,lambda c:(c.rectangle(-20,1740,1120,200),fill(c,(.44,.52,.66),12),c.rectangle(-20,1716,1120,34),fill(c,(.55,.63,.77),9)))
    return im if clean else draw(im,lambda c:(rope(c,[(836+d,1278),(905,1560),(930,1730),(940,1940)],22),knot(c,836+d,1278,22)))
def p_med(clean=False):
    if not clean: return s01()
    return desk(office(11,0,2.75,0),-60,930,1180)
def p_close(): im=office(11,20,3.4,-330); return desk(at(im,pam("mug"),4.9,151,274,560,1560),-60,1180,1560)
def p_cut(): im=office(11,20,3.4,-330); im=at(im,pam("cut"),4.3,151,274,560,1420); im=desk(im,-60,1180,1420); return draw(im,lambda c:(rope(c,[(800,1500),(900,1700),(930,1940)],38),knot(c,800,1500,36)))
# ---- 2 Vale's window: one picture at any nearness, so the camera can push in without a cut
def facade(z,cx,cy,flying=None):
    """the house z times nearer, its point cx,cy in the middle; the glass is always drawn sharp"""
    base=wall(); M=np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]); im=cv2.warpAffine(base,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if z>1.3:
        for s_,g in ((z*.9,.8),(z*.45,.6)): im=np.clip(im+(im-cv2.GaussianBlur(im,(0,0),s_))*g,0,255).astype(np.float32)
        im=cv2.bilateralFilter(im.astype(np.float32),0,24,z*.5)
    x,y,w,h=VW; X,Y=M[0,0]*x+M[0,2],M[1,1]*y+M[1,2]; s_=w*z/900; A=np.float32([[s_,0,X-90*s_],[0,w*z*820/900/820*(h/w*900/820),Y-150*(h*z/820)]]); A[1,1]=h*z/820
    src=valeroom(True); m=np.zeros((H,W,1),np.float32); m[150:970,90:990]=1; fl=cv2.INTER_AREA if s_<.8 else cv2.INTER_LINEAR
    a=cv2.warpAffine((src*m).astype(np.float32),A,(W,H),flags=fl); b=cv2.warpAffine(m,A,(W,H),flags=fl)[...,None]; im=im*(1-b)+a
    im=draw(im,lambda c:(c.rectangle(X,Y,w*z,h*z),c.set_source_rgb(*DARK),c.set_line_width(4.5*z),c.stroke(),c.rectangle(X-5*z,Y+h*z+2*z,w*z+10*z,10*z),fill(c,(.44,.52,.66),3.2*z)))
    return flying(im) if flying else im
VC=(VW[0]+VW[2]/2,VW[1]+VW[3]/2)
def zoom(t):
    """t 0..1: from the whole house to his face, one straight push"""
    z=6.9**t; u=(1-1/z)/(1-1/6.9); return facade(z,540+(VC[0]-540)*u,960+(VC[1]+24-960)*u)
def v3(): return facade(6.1,VC[0],VC[1]+62,lambda im:put(im,cell("krenta",4),1.55,560,1690,rot=-16))
# ---- 3 the street
def l_bonnet(): return hit_car(street(3.0,830,1300),1.05,470,1690,16,1.62)
def l_wide_hit():
    im=est(thief=False,pam_="cut"); return im
def top():
    """the street from above, with every camera"""
    im=np.zeros((1250,1500,3),np.float32); im[:]=(58,44,40); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1500,1250); c=cairo.Context(s); c.select_font_face("Inter"); c.set_line_join(1)
    def box_(x,y,w,h,col,t="",tc=(1,1,1),fs=26): c.rectangle(x,y,w,h); fill(c,col,5); c.set_font_size(fs); e=c.text_extents(t); c.set_source_rgb(*tc); c.move_to(x+w/2-e.width/2,y+h/2+fs*.35); c.show_text(t)
    def dot(x,y,col,t,dx=0,dy=-30): c.new_path(); c.arc(x,y,20,0,7); fill(c,col,5); c.set_font_size(25); e=c.text_extents(t); c.set_source_rgb(1,1,1); c.move_to(x-e.width/2+dx,y+dy); c.show_text(t)
    def cam(x,y,a,n,col,L=150,f=.30):
        c.new_path(); c.move_to(x,y); c.line_to(x+L*math.cos(a-f),y+L*math.sin(a-f)); c.line_to(x+L*math.cos(a+f),y+L*math.sin(a+f)); c.close_path(); c.set_source_rgba(*col,.28); c.fill(); c.new_path(); c.arc(x,y,25,0,7); fill(c,col,5); c.set_font_size(27); e=c.text_extents(n); c.set_source_rgb(.06,.05,.08); c.move_to(x-e.width/2-1,y+10); c.show_text(n)
    box_(60,40,1100,380,(.38,.46,.59)); c.set_font_size(34); c.set_source_rgb(1,1,1); c.move_to(90,90); c.show_text("UPTIMEZ namas")
    box_(560,290,150,60,(.50,.29,.18),"Pam stalas",fs=22); box_(500,150,170,70,(.25,.18,.33),"Vale, 2 a.",fs=24); box_(420,420,190,26,(.98,.74,.36),"durys",(.1,.07,.1),21)
    c.rectangle(0,455,1500,120); c.set_source_rgb(.30,.31,.38); c.fill(); c.set_source_rgb(.75,.76,.82); c.set_font_size(22); c.move_to(24,500); c.show_text("šaligatvis")
    c.set_source_rgb(.72,.72,.82); c.set_line_width(8); c.set_dash([60,50]); c.move_to(0,800); c.line_to(1500,800); c.stroke(); c.set_dash([])
    box_(560,600,440,120,(.93,.11,.16),"Dono mašina",fs=24); c.new_path(); c.arc(640,660,42,0,7); c.set_source_rgba(.1,.02,.04,.55); c.fill()
    dot(960,440,(.83,.64,.34),"virvė",62,8); c.set_source_rgb(1,1,1); c.set_line_width(6); c.set_dash([14,12]); c.move_to(955,455); c.curve_to(890,520,760,540,660,640); c.stroke(); c.set_dash([]); c.set_font_size(23); c.move_to(700,500); c.show_text("krenta lanku")
    dot(420,640,(.98,.90,.78),"Ruby",0,-32); dot(300,850,(.25,.30,.42),"operatorius",-60,62); box_(1000,1050,420,120,(.42,.20,.20),"DOWNTIME kavinė"); dot(1060,1010,(.85,.65,.30),"tyrėjas",80,8)
    Y=(.98,.80,.25); R=(1,.45,.45); B=(.55,.85,1)
    cam(600,1120,-math.pi/2,"1",Y,330,.34); cam(345,805,-1.02,"2",R,190,.26); cam(372,868,-.60,"3",R,250,.20); cam(640,880,-math.pi/2,"4",Y,150,.34); cam(1010,960,-2.45,"5",B,380,.16); cam(905,452,-math.pi/2-.2,"6",B,0.1,.1)
    s.flush(); a=np.ndarray((1250,1500,4),np.uint8,s.get_data()).astype(np.float32); return im*(1-a[...,3:]/255)+a[...,:3]
def sheet(name,title,rows,extra=None):
    """rows: (still, number and name, what it is for)"""
    w,h=450,800; n=len(rows); ew=int(extra.shape[1]*h/extra.shape[0])+24 if extra is not None else 0; o=np.zeros((h+230,n*(w+16)+16+ew,3),np.float32); o[:]=(30,24,28)
    for i,(im,_a,_b) in enumerate(rows): o[90:90+h,16+i*(w+16):16+i*(w+16)+w]=cv2.resize(im.clip(0,255).astype(np.uint8),(w,h),interpolation=cv2.INTER_AREA)
    if extra is not None: o[90:90+h,-ew+4:-20]=cv2.resize(extra.clip(0,255).astype(np.uint8),(ew-24,h),interpolation=cv2.INTER_AREA)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,o.shape[1],o.shape[0]); c=cairo.Context(s); c.select_font_face("Inter",0,1); c.set_font_size(42); c.set_source_rgb(.98,.80,.25); c.move_to(20,62); c.show_text(title); c.select_font_face("Inter")
    for i,(_i,a,b) in enumerate(rows):
        x=18+i*(w+16); c.set_font_size(27); c.set_source_rgb(1,1,1); c.move_to(x,h+130); c.show_text(a); c.set_font_size(22); c.set_source_rgb(.75,.75,.80)
        for j,t in enumerate(b.split("|")): c.move_to(x,h+165+j*29); c.show_text(t)
    s.flush(); a=np.ndarray((o.shape[0],o.shape[1],4),np.uint8,s.get_data()).astype(np.float32); cv2.imwrite(HERE+"siusti/"+name,(o*(1-a[...,3:]/255)+a[...,:3]).clip(0,255).astype(np.uint8))
if __name__=="__main__":
    w=sys.argv[1:] or ["pam","vale","laukas"]
    if "pam" in w:
        save("dekoracijos/pam_bendras.png",p_wide(clean=True)); save("dekoracijos/pam_vidutinis.png",p_med(True))
        sheet("One_Sip_planas_Pam.png","PAM KABINETAS: kamera stovi prie lango ir žiūri į vidų",[(save("p1.png",p_wide()),"P1 bendras","stalas, virvė, palangė|svirtis iš vidaus"),(save("p2.png",p_med()),"P2 vidutinis","pirmas kadras, kilpa"),(save("p3.png",p_close()),"P3 stambus","gurkšnis, kuris nepavyksta"),(save("p4.png",p_cut()),"P4 žirklės","„My coffee.“"),(save("p5.png",s03m()),"P5 Pam akimis","puodelis nuvažiuoja")])
    if "vale" in w:
        save("dekoracijos/vale_langas_tuscias.png",frame(near(valeroom(False)[150:970,90:990],90,150,900,820),90,150,900,820))
        sheet("One_Sip_planas_Vale.png","VALE LANGAS: vienas pritraukimas be kirpimo",[(save("v%d.png"%(i+1),zoom(t)),a,b) for i,(t,a,b) in enumerate(((0,"V1 visas namas","langas šviečia nuo pradžių"),(.40,"V2 artėjam","kamera važiuoja tiesiai"),(.72,"V3 langas","Filipe dar už kadro")))]+[(save("v4.png",v3()),"V4 praskrieja","Vale pamojuoja|„Obviously.“"),(save("v5.png",zoom(1)),"V5 stambus","veidas, ranka, mikrofonas")])
    if "laukas" in w:
        sheet("One_Sip_planas_laukas.png","LAUKAS: transliacija ir kameros",[(save("l1.png",est()),"1 bendras","visas namas, Ruby, mašina"),(save("l2.png",s07()),"2 LIVE: Ruby","operatoriaus akimis"),(save("l3.png",s08()),"3 LIVE: Filipe","ta pati kamera nusisuka"),(save("l4.png",l_bonnet()),"4 kapotas","ne eteris, arti"),(save("l5.png",s09()),"5 tyrėjo akimis","laikraštis žemyn"),(save("l6.png",s04()),"6 Filipe akimis","žvilgsnis į viršų")],top())
