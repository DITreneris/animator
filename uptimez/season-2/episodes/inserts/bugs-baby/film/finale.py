import paths
import sys,os; import kaz; from kaz import *; import group as GR
kaz.MODE[0]='fin'
def cam(i): return .74,2286,1388
kaz.camv=cam
def watch(c,x,y,r,ring,t):
    c.save(); c.translate(x,y); c.rotate(.22*math.sin(t*2.6)*ring)
    for s in(-1,1): c.new_path(); c.arc(s*r*.52,-r*1.02,r*.30,0,7); c.set_source_rgb(*hx('ffd21f')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for R_,co in((r,'ffd21f'),(r*.76,'ffffff')): c.new_path(); c.arc(0,0,R_,0,7); c.set_source_rgb(*hx(co)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    for a,l in((t*.9,.55),(.5,.38)): c.move_to(0,0); c.line_to(r*l*math.sin(a),-r*l*math.cos(a)); c.set_line_width(9); c.set_line_cap(1); c.stroke()
    c.restore()
    if ring:
        for n in range(8): a=n*math.pi/4+.2; q=(t*.14)%1; c.move_to(x+(r*1.45+40*q)*math.cos(a),y+(r*1.45+40*q)*math.sin(a)); c.line_to(x+(r*1.75+40*q)*math.cos(a),y+(r*1.75+40*q)*math.sin(a)); c.set_source_rgb(*hx('fff2a8')); c.set_line_width(10); c.set_line_cap(1); c.stroke()
def fin(g):          # film pictures 576..703
    i=g-368; a,Z,cx,gy=scene(i); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); c=cairo.Context(s); j=g-576; k=1
    c.translate(540,1300); c.scale(k,k); c.translate(-540,-1300)
    sh=lambda x,y,w: (c.save(),c.translate(x,y),c.scale(w,w*.10),c.new_path(),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.04,.03,.12,.55),c.fill())
    sh(296,1535,140); GR.put(c,'MAX',g,296,1530,.84); sh(116,1590,130); GR.put(c,'KEVIN',g,116,1585,.84)
    # RUSH: on 0:24.3 (picture 608) the watch rings, looks for the door, and leaves with him
    t=g-608; rx,ry,rs=474,1610,.90
    if t<0 or t>=56: sh(rx,ry,150); GR.put(c,'RUSH',g,rx,ry,rs)
    elif t<36:
        pull=sm((t-14)/6); go=max(0,(t-20)/15); off=-60*pull-1150*go**2.1; hop_=abs(math.sin(t*.55))*26*(go>0); X=rx+off; lean=-.30*pull-.10*math.sin(t*.55)*(go>0)
        def patch(c):          # the watch has left his chest: the shirt and the edge of the jacket behind it
            c.rectangle(-60,-364,96,88); c.set_source_rgb(.985,.98,1); c.fill(); c.rectangle(36,-364,7,88); c.set_source_rgb(*hx('c4292f')); c.fill()
            for x in(-60,36): c.move_to(x,-366); c.line_to(x+(1 if x<0 else -1),-274); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        sh(X,ry,150); GR.put(c,'RUSH',g,X,ry-hop_,rs,lean,patch=patch if t>=14 else None,f=20)
        P=lambda u,v:(X+(u*math.cos(lean)-v*math.sin(lean))*rs,ry-hop_+(u*math.sin(lean)+v*math.cos(lean))*rs); nx,ny=P(-12,-370); wx=X-(5+250*pull+30*go); wy=ry-hop_-326*rs+(-70+20*math.sin(t*.9))*pull
        if pull>0:
            for dy in(-9,9): c.move_to(nx,ny+dy); c.line_to(wx,wy); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.move_to(nx,ny+dy); c.line_to(wx,wy); c.set_source_rgb(*hx('ffd21f')); c.set_line_width(9); c.set_dash([13,6]); c.stroke(); c.set_dash([])
        watch(c,wx,wy,50+28*sm(t/5),1,t)
    sh(782,1695,265); GR.put(c,'DON',g,782,1690,1.25)
    if i>306: c.identity_matrix(); swarm(c,i,540,900,1)
    s.flush(); o=np.ndarray((VH,VW,4),np.uint8,s.get_data()).astype(np.float32); a=a.astype(np.float32); 
    if k>1.002: a=cv2.warpAffine(a,np.float32([[k,0,540*(1-k)],[0,k,1300*(1-k)]]),(VW,VH),borderMode=cv2.BORDER_REPLICATE)
    a=a*(1-o[...,3:]/255)+o[...,2::-1]
    if g>=688:          # down his throat is the stage again: the last picture runs into the first
        q=(g-687)/17; z=math.exp(math.log(.03)*(1-q)); M=np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]); st=np.array(Image.open(BB+'pov/stage/000.png').convert('RGB')).astype(np.float32)
        st=cv2.warpAffine(st,M,(VW,VH),flags=cv2.INTER_AREA if z<.5 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); st=cv2.GaussianBlur(st,(0,0),.1+1.2*max(0,.5-z)); r=np.hypot((vx-540)/(540*z*(1+.62*q**3)),(vy-960)/(960*z*(1+.45*q**3))); m=np.clip((1-r)*300*z+.5,0,1)[...,None]; e=np.clip((1.045-r)*300*z+.5,0,1)[...,None]
        a=a*(1-e)+np.array([40,8,8],np.float32)*e; a=a*(1-m)+st*m
    return a.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still': w=Image.new('RGB',(2160,1280)); [w.paste(Image.fromarray(fin(g)).resize((360,640)),(q%6*360,q//6*640)) for q,g in enumerate((576,592,600,610,620,626,634,642,650,664,684,693))]; w.save('view/fin.png')
    else:
        from multiprocessing import Pool; os.makedirs('pov/fin2',exist_ok=True)
        def one(g): Image.fromarray(fin(g)).save(f'pov/fin2/{g:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(576,704)))
