import paths
src=open(BB+'receipt.py').read(); exec(src.split("K=[(k1")[0])
os.chdir(BB); GW,GH=1920,1080; GREEN=(0,1,0)
NY=np.array(Image.open('dn/don_round_gemini_Don_01.png').convert('RGBA'))
def ung(a):
    a=a.copy(); R,G_,B=[a[...,i].astype(int) for i in range(3)]; g=(G_>150)&(R<110)&(B<110); g=cv2.dilate(g.astype(np.uint8),np.ones((3,3),np.uint8))>0; a[g,3]=0; m=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2]).astype(int)+18); a[...,1]=m; return Image.fromarray(a)
P0=(554,331)                               # the crop's corner used on the measuring sheet
CURL=ung(NY[331:331+97,554+190:554+290]); LEGS=ung(NY[331+823:331+1100,554:554+413])
def low():      # Tomas's Gemini Don with the microphone; season 2: no badge
    im=cell('don_gemini/library_v1/don_library_F_leisure.png',2,2,inset=3); d=ImageDraw.Draw(im); V=(33,46,82,255)
    d.polygon([(158,142),(182,142),(188,192),(157,192)],fill=V); d.line([(181.5,140),(184.5,160),(188.5,193)],fill=(26,16,14,255),width=3); d.line([(156,143),(156.5,194)],fill=(170,176,190,255),width=2); d.line([(171,150),(172,193)],fill=(22,34,66,255),width=1); return im
def donhi(face=77,shades=True,legs=True,chains=2,cable=True):
    u_=faced(low(),face); Wd,Hd=u_.width,1720; S=cairo.ImageSurface(cairo.FORMAT_ARGB32,Wd,Hd); c=cairo.Context(S)
    hem=1180; cx=555
    if legs: l=LEGS.resize((int(LEGS.width*1.74),int(LEGS.height*1.74)),Image.LANCZOS); s,_1=srf(l); c.set_source_surface(s,cx-206*1.74,hem-2); c.paint(); u_=u_.copy(); a=np.array(u_); a[hem+8:,215:]=0; u_=Image.fromarray(a)
    s,_2=srf(u_); c.set_source_surface(s,0,0); c.paint()
    q=CURL.resize((int(CURL.width*1.74),int(CURL.height*1.74)),Image.LANCZOS); s,_3=srf(q); c.set_source_surface(s,CURLX,CURLY); c.paint()
    if cable and legs: c.move_to(141,1222); c.curve_to(90,1420,-30,1560,150,1690); c.set_source_rgb(*kit.INK); c.set_line_width(11); c.set_line_cap(1); c.stroke()
    for i in range(chains): chain(c,548,770+i*44,2.35+i*.35)
    if shades: loc(c,549,262,2.42,BL.shades_local)
    S.flush(); return S
CURLX,CURLY=455,-118
def fr(f,name):
    S=cairo.ImageSurface(cairo.FORMAT_ARGB32,GW,GH); c=cairo.Context(S); c.set_source_rgb(*GREEN); c.paint(); f(c); S.write_to_png(name)
def lay(c,S,x,feet,k,flip=False): c.save(); c.translate(x,feet); c.scale(-k if flip else k,k); c.set_source_surface(S,-555,-1660); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
