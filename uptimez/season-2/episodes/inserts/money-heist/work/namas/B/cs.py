# usage: cs.py out.jpg cols cellw  path... (a:/u: prefix)
import sys,subprocess,os,cv2,numpy as np
R={'a':('/home/claude/ag/heist-wt','uptimez/season-2/'),'A':('/home/claude/ag/heist-wt','uptimez/'),'u':('/home/claude/uptimez','the-blueprint/rough_work/')}
def get(p):
    if p[0]=='/': return p
    r,pre=R[p[0]]; full=pre+p[2:]; out='src/'+full.replace('/','__')
    if not os.path.exists(out):
        d=subprocess.run(['git','-c','core.packedGitWindowSize=16m','-c','core.packedGitLimit=128m','-c','gc.auto=0','-C',r,'show','origin/main:'+full],capture_output=True,timeout=60)
        if d.returncode: print('ERR',p,d.stderr[:150]); return None
        open(out,'wb').write(d.stdout)
    return out
if __name__=='__main__':
    o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); cells=[]
    for i,p in enumerate(sys.argv[4:]):
        f=get(p)
        if not f: continue
        im=cv2.imread(f,-1)
        if im is None: print('bad',p); continue
        if im.ndim==2: im=cv2.cvtColor(im,8)
        print(i+1,p,im.shape[1],'x',im.shape[0])
        if im.shape[2]==4:
            a=im[...,3:]/255.; im=(im[...,:3]*a+np.array([150,110,90])*(1-a)).astype('uint8')
        h=int(w*1.15); s=min(w/im.shape[1],h/im.shape[0]); im=cv2.resize(im,None,fx=s,fy=s,interpolation=3)
        cells.append((i+1,im))
    rows=[]
    for j in range(0,len(cells),c):
        row=cells[j:j+c]; H=max(x.shape[0] for _,x in row)+22; R_=np.full((H,w*c,3),255,'uint8')
        for k,(n,x) in enumerate(row):
            R_[22:22+x.shape[0],k*w:k*w+x.shape[1]]=x; cv2.putText(R_,str(n),(k*w+4,17),0,.6,(0,0,255),2)
        rows.append(R_)
    cv2.imwrite(o,np.vstack(rows),[1,88])
