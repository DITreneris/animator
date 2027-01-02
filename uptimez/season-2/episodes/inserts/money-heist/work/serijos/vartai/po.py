"""Šviesos ir burbulai ne per vieną kadrą.  python3 po.py IVYKIAI.json OUT.mkv A.mkv [B.mkv]
įvykis: {"i": pirmas naujas kadras, "n": per kiek kadrų, "box": [x0,y0,x1,y1] (1080x1920) arba null}; senas vaizdas F[i-1] dėžutėje tirpsta per n kadrų (lygiomis dalimis).
Tik burbulams ir šviesoms: figūrų taip nemaišyti (dvigubas vaizdas)."""
import sys,json,subprocess,cv2,numpy as np
ev=json.load(open(sys.argv[1])); out=sys.argv[2]; V=sys.argv[3:]
def skaito():
    for v in V:
        p=subprocess.Popen(["ffmpeg","-v","error","-i",v,"-vf","scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
        while 1:
            b=p.stdout.read(1080*1920*3)
            if len(b)<1080*1920*3: break
            yield np.frombuffer(b,np.uint8).reshape(1920,1080,3)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-qp","6","-preset","veryfast","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv444p",out],stdin=subprocess.PIPE)
def kauke(b):
    if not b: return 1.
    m=np.zeros((1920,1080),np.float32); x0,y0,x1,y1=b; m[y0:y1,x0:x1]=1; return cv2.GaussianBlur(m,(0,0),5)[...,None]
last=None; act=[]
for n,f in enumerate(skaito()):
    for e in ev:
        if e["i"]==n: act.append((n,e.get("n",3),last.astype(np.float32),kauke(e.get("box"))))
    g=f
    for i,k,A,m in act:
        if n-i<k-1: w=(1-(n-i+1)/k)*m; g=g*(1-w)+A*w
    act=[a for a in act if n-a[0]<a[1]-1]; last=f; p.stdin.write(np.clip(g,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print(n+1,"kadrai,",len(ev),"įvykiai")
