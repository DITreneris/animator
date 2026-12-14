"""Prove a change stayed inside the region it was meant for: compare two frame folders pixel by pixel.
Usage: region_diff.py OLD NEW [--frames 0-503] [--box x0,y0,x1,y1 ...] [--boxes per_frame.json] [--stage-box x0,y0,x1,y1 ...] [--views drawing.jsonl ...] [--expect-change]
Boxes are in the pixels of the PNGs, x1 and y1 exclusive. --boxes maps a frame number to a list of boxes and adds to --box.
--stage-box is in 1080 x 1920 stage coordinates. It is placed with the camera of every --views log (default qa/drawing.jsonl);
pass the logs of both renders when the cameras differ.
Exits 1 when any pixel outside the boxes differs, or with --expect-change when a frame has no change inside its boxes."""
import argparse,json,math,sys
from pathlib import Path
import numpy as np
from PIL import Image
def span(text):
    out=[]
    for part in text.split(','):
        a,_,b=part.partition('-')
        out+=range(int(a),int(b or a)+1)
    return out
def box(text):return tuple(int(round(float(v))) for v in text.split(','))
def load_views(paths):
    return [{r['frame']:r['view'] for r in map(json.loads,Path(p).read_text(encoding='utf-8').splitlines())} for p in paths]
def on_screen(view,stage_box):
    x,y,z=view;x0,y0,x1,y1=stage_box
    return [math.floor((x0-x)*z)-2,math.floor((y0-y)*z)-2,math.ceil((x1-x)*z)+2,math.ceil((y1-y)*z)+2]
def main(argv=None):
    ap=argparse.ArgumentParser()
    ap.add_argument('old');ap.add_argument('new')
    ap.add_argument('--frames',default='0-503',type=span)
    ap.add_argument('--box',action='append',default=[],type=box)
    ap.add_argument('--boxes')
    ap.add_argument('--stage-box',action='append',default=[],type=box)
    ap.add_argument('--views',action='append')
    ap.add_argument('--expect-change',action='store_true')
    a=ap.parse_args(argv)
    per=json.loads(Path(a.boxes).read_text()) if a.boxes else {}
    if a.stage_box:
        views=load_views(a.views or [Path(__file__).resolve().parents[1]/'qa/drawing.jsonl'])
        for f in a.frames:per.setdefault(str(f),[]).extend(on_screen(v[f],b) for v in views for b in a.stage_box)
    bad=[];empty=[];changed=0
    for f in a.frames:
        old=np.asarray(Image.open(Path(a.old)/('%03d.png'%f)).convert('RGB'),dtype=np.int16)
        new=np.asarray(Image.open(Path(a.new)/('%03d.png'%f)).convert('RGB'),dtype=np.int16)
        assert old.shape==new.shape,(f,old.shape,new.shape)
        diff=np.abs(old-new).max(axis=2)>0
        mask=np.zeros_like(diff)
        for x0,y0,x1,y1 in a.box+[box(','.join(map(str,b))) for b in per.get(str(f),[])]:
            mask[max(y0,0):max(y1,0),max(x0,0):max(x1,0)]=True
        inside=int((diff&mask).sum());outside=diff&~mask
        changed+=inside>0
        if outside.any():
            ys,xs=np.nonzero(outside)
            bad.append(f)
            print('F%03d OUTSIDE %d px, bbox %d,%d,%d,%d'%(f,outside.sum(),xs.min(),ys.min(),xs.max()+1,ys.max()+1))
        elif a.expect_change and not inside and mask.any():empty.append(f)
    print('frames',len(a.frames),'| changed inside',changed,'| outside',bad,'| no change inside',empty if a.expect_change else 'n/a')
    return 1 if bad or empty else 0
if __name__=='__main__':sys.exit(main())
