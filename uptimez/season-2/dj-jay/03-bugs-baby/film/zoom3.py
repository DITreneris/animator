import keliai3
exec(open(keliai3.O3+'board3.py').read().split("if __name__=='__main__':")[0])
A10=lambda k=3.3:lib('father_gemini/library_v1/father_library_A_business.png',1,0,k)
def base(tvt,down=False,txt=None):
    im=dad(*(pin(1) if down else A10()),tv=klt(tvt)); return sayS(im,txt,0,(540,1220,245)) if txt else im
def rasti(im,tpl,ks):                                            # kur kadre ta pati galva: mastelis ir vieta
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); tpl=cv2.cvtColor(tpl,cv2.COLOR_BGR2GRAY); b=(-1,)
    for k in ks:
        t=cv2.resize(tpl,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
        if t.shape[0]>=g.shape[0] or t.shape[1]>=g.shape[1]: continue
        r=cv2.matchTemplate(g,t,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r)
        if v>b[0]: b=(v,k,p[0]+t.shape[1]/2,p[1]+t.shape[0]/2)
    return b
D0=base(18.6)
if __name__=='__main__':
    cv2.imwrite('/tmp/d0.png',D0); fr=[bk3(18.0+.1*i) for i in range(16)]
    cv2.imwrite('/tmp/v.png',np.hstack([cv2.resize(D0,(405,720),interpolation=3)]+[np.vstack([cv2.resize(fr[i+j*8],(202,360),interpolation=3) for j in (0,1)]) for i in range(8)]))
