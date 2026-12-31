"""Measure the coded picture, the insect abdomen near the visor and the recording guide."""
from pathlib import Path
import subprocess as sp
import sys
import re
import numpy as np
from scipy import ndimage
import film as g
import Mosquito_Timing as T

root=Path(__file__).resolve().parents[1]
folder=Path(sys.argv[1]) if len(sys.argv)>1 else root/'render'
log=[]
def hashes(path):
    raw=sp.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:v:0','-map','0:a:0','-c','copy','-f','streamhash','-hash','sha256','-'])
    return raw.decode().strip().splitlines()
def measure(path):
    # Direct ffmpeg decode at the chosen preview size. No alterations to source media.
    p=sp.Popen(['ffmpeg','-v','error','-i',str(path),'-an','-vf','scale=216:384:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
    arr=np.frombuffer(p.stdout.read(),np.uint8).reshape((-1,384,216,3))
    assert p.wait()==0 and len(arr)==480
    def mad(a,b):
        return np.mean(np.abs(arr[a].astype('f')-arr[b]))
    seam=mad(0,479)
    hold=max(mad(425,i) for i in range(426,433))
    assert max(seam,hold)<1,(seam,hold)
    # Detect the red fill near the tracked thorax. This is a colour check, not a viewer test.
    red=[]
    for f in range(480):
        x,y=np.round(np.array(T.project(f,g.bugxy(f)))/5).astype(int)
        frame=arr[f,max(0,y-9):y+10,max(0,x-23):x+24].astype('i')
        r,green,b=frame.transpose(2,0,1)
        mask=(r>170)&(r-green>108)&(r-b>75)&(green<101)
        # Take the largest connected island. Single codec flecks are irrelevant.
        labels,n=ndimage.label(mask)
        count=0 if not n else max(np.bincount(labels.flatten())[1:])
        red.append(count)
    assert min(red[406:436])>=20,min(red[406:436])
    log.append(f'{path.name} | 216 x 384 RGB decode, 480 frames')
    log.append(f'F479 to F000 mean absolute difference {seam:.4f}/255 | max difference from F425 over hold {hold:.4f}/255')
    for s,e in [(0,35),(36,109),(110,216),(217,248),(249,273),(274,344),(345,399),(400,405),(406,435),(436,479)]:
        sub=red[s:e+1]
        log.append(f'Red patch observed in {sum(c>0 for c in sub)} of {len(sub)} frames F{s:03}–{e:03} | minimum {min(sub)} connected pixels')
    log.append(f'Frames with no tracked red patch {np.where(np.array(red)==0)[0].tolist()}')
    levels=sp.run(['ffmpeg','-hide_banner','-nostats','-i',str(path),'-vn','-filter_complex','ebur128=peak=true','-f','null','-'],stderr=sp.PIPE,check=True)
    stats=levels.stderr.decode().split('Summary:')[-1]
    loud=re.search(r'I:\s+(-?[.\d]+) LUFS',stats)
    peak=re.search(r'Peak:\s+(-?[.\d]+) dBFS',stats)
    if loud and peak:log.append(f'Integrated loudness {loud[1]} LUFS | True peak {peak[1]} dBTP')
    log.append('')
master=folder/'HOODYZ_Mosquito_V3.mp4'
clean=folder/'HOODYZ_Mosquito_V3_Clean.mp4'
guide=root/'edit'/'HOODYZ_Mosquito_V3_VO.mp4'
measure(master)
measure(clean)
if guide.is_file():
    v,a=hashes(guide)
    same=v==hashes(master)[0] and a==hashes(clean)[1]
    log.append('Recording guide matches the main H.264 and clean AAC payloads bit for bit.' if same else 'Recording guide and local exports use different encoded streams. Encoder and font versions may change hashes.')
log.append('The preview checks for a local red area and for visual consistency. Red area alone cannot measure identification, intent or laughter.')
print('\n'.join(log))
(root/'review'/'export.txt').write_text('\n'.join(log)+'\n',encoding='utf-8')
