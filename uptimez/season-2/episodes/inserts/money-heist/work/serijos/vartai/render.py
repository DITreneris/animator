"""1080 kadrai vienam filmui:  python3 render.py gu|os|gd|nm OUT.mkv a-b"""
import sys,subprocess; f,o,ab=sys.argv[1:4]; sys.argv=["x"]; S="/home/claude/ag/heist/serijos/"; import numpy as np
if f=="gu": sys.path.insert(0,S+"patikra_2/v17"); import film17 as M; fr=M.frame; N=M.N17; BU=None
if f=="gd": sys.path.insert(0,S+"patikra_4/v14"); import gd14_film as M; fr=M.frame; N=M.N14; BU=M.BU
if f=="os": sys.path.insert(0,S+"s3/v15"); import os15_film as M; fr=M.M.frame; N=515; BU=M.F9.BU
if f=="nm":
    sys.path.insert(0,S+"s5/v16"); import os; os.makedirs("/tmp/a2/w",exist_ok=True); import nm16_film as M; N=M.NF; BU=None; C_=M.R.CUTS(); NOW=M.R.NOW; last=[None,None]
    def fr(f):
        c0=max(c for c in C_ if c<=f); q=f if M.ONES(f) else c0+(f-c0)//2*2; NOW.update(q=q,f=f)
        if last[0]!=q or M.speak(f) or 0<=f-NOW["last"]<5: last[:]=q,np.asarray(M.frame(q)).copy()
        return last[1]
a,z=(int(x) for x in ab.split("-")); z=min(z,N)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-qp","6","-preset","veryfast","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv444p",o],stdin=subprocess.PIPE)
for n in range(max(0,a-4),z):
    if BU: BU.B.n=n
    q=np.ascontiguousarray(np.clip(fr(n),0,255).astype(np.uint8)); assert q.shape==(1920,1080,3),q.shape
    if n>=a: p.stdin.write(q.tobytes())
p.stdin.close(); p.wait(); print(f,a,z,N)
