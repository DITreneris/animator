"""E10, the whole film at 1080x1920: the same drawings, the bubbles at twice the size"""
import sys; sys.argv=['x','none']
exec(open('film.py').read().split("if __name__=='__main__':")[0])
def bubbles(im):
    if not B: return im
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(); s=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(s); c.scale(2,2); k=kit.Ctx(c,0)
    for text,cx,foot,tip,mw,sh in B:
        speech.SHOUT[0]=sh; rows,size,font,bw,bh=speech._metrics(k,text,False,mw); x0=min(max(cx-bw/2,18),522-bw); speech._paint(k,(x0,foot-bh,x0+bw,foot),tip,rows,size,font); speech.SHOUT[0]=False
    s.flush(); return a[...,:3].copy()
def one(f,t):
    people10.PH[0]=NOW[0]+t; B.clear(); FR0[:]=queue(t); im=f(t); [polish.flash(im,x,y,.8*np.exp(-15*(NOW[0]+t-T)),170) for T,x,y in FL1B if 0<=NOW[0]+t-T<.26]; return bubbles(im.clip(0,255).astype(np.uint8))
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709 -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 film_1080.mp4'.split(),stdin=subprocess.PIPE); n=0
for name,f,k,st in PLAN:
    NOW[0]=AT[name]; print(name,flush=True)
    for i in range(k):
        if i%st==0 or talk(AT[name]+i/30): q=one(f,i/30)
        p.stdin.write(q.tobytes()); n+=1
p.stdin.close(); p.wait(); print('frames',n)
