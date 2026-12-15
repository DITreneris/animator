"""Measure whether a source-identical pose stays bitwise identical in an AVC delivery file."""
import csv, subprocess, hashlib, json
from pathlib import Path as P
import numpy as np
from math import log10
root=P('baseline')
missing=[p.name for p in (root/'Dinner_for_Two_G3b.mp4',root/'Dinner_for_Two_G3b_clean.mp4') if not p.is_file()]
if missing:raise SystemExit(f'needs baseline/{missing[0]}: the G3b masters are not in git, copy them from the machine that rendered them')
def pop(mp4):
    return subprocess.Popen(['ffmpeg','-loglevel','error','-threads','2','-i',str(mp4),'-an','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
def audio(mp4):
    return hashlib.sha256(subprocess.check_output(['ffmpeg','-v','error','-i',str(mp4),'-vn','-map','0:a:0','-c:a','copy','-f','adts','-'])).hexdigest()
info={}
for version in ('','_clean'):
    a=root/('Dinner_for_Two_G3b'+version+'.mp4')
    b=P('review/Dinner_for_Two_G4_1'+version+'.mp4')
    aa,bb=pop(a),pop(b)
    rows=[]
    for i in range(504):
        n=1080*1920*3//2
        x=aa.stdout.read(n);y=bb.stdout.read(n)
        assert len(x)==len(y)==n
        eq=x==y
        if eq:err,psnr,maximum=0,None,0
        else:
            d=np.frombuffer(x,np.uint8).astype(np.int16)-np.frombuffer(y,np.uint8)
            err=float(np.abs(d).mean());maximum=int(np.abs(d).max());psnr=float(10*log10(255**2/(d.astype(np.float32)**2).mean()))
        rows.append((i,eq,round(err,6),psnr if psnr is None else round(psnr,2),maximum))
    for p in (aa,bb): assert not p.stdout.read(1) and p.wait()==0
    key=version.strip('_') or 'main'
    with open('qa/decoded-'+key+'.csv','w',newline='')as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['frame','YUV420_exact','mean_absolute_change_255','PSNR_dB','max_abs']);w.writerows(rows)
    diff=[x[0]for x in rows if not x[1]]
    info[key]={'same_frames_from_31':sum(x[1] for x in rows[31:]),'same_frames_from_48':sum(x[1] for x in rows[48:]),'last_nonidentical':max(diff),'largest_MAE_from_31':max(x[2]for x in rows[31:]),'lowest_PSNR_from_31':min((x[3]for x in rows[31:] if x[3]!=None),default=None)}
    if not version:
        assert audio(a)==audio(b)
        info['AAC_SHA256_same']=audio(b)
    print(info,flush=True)
P('qa/compare-encoded.json').write_text(json.dumps(info,indent=2))

