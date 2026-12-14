"""Make anonymous contact sheets from an already clean, silent, 504-frame rough.
Usage: python3 tools/mute_sheets.py clean.mp4 out_dir
Dependencies: Pillow, ffmpeg and ffprobe. This never removes baked-in captions.
"""
import json,subprocess,sys,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
if len(sys.argv)!=3:raise SystemExit('usage: mute_sheets.py clean.mp4 new_directory')
movie=Path(sys.argv[1]).resolve();out=Path(sys.argv[2])
def run(args):return subprocess.check_output(args,stderr=subprocess.PIPE)
info=json.loads(run(['ffprobe','-v','error','-show_streams','-count_frames','-of','json',str(movie)]))['streams']
v=next(s for s in info if s['codec_type']=='video')
if int(v['nb_read_frames'])!=504 or v['avg_frame_rate']!='30/1' or v['width']*16!=v['height']*9:sys.exit('FAIL | expected 504 frames, 30 fps, 9:16')
if any(s['codec_type'] in ('audio','subtitle') for s in info):sys.exit('FAIL | supply a clean export with no audio or subtitle tracks')
def sample(lo,end,fps):
    return [int(lo+i*30/fps+.5) for i in range(math.ceil((end-lo)*fps/30)) if int(lo+i*30/fps+.5)<end]
def pairs(seq):return [(f,'') for f in seq]
schedules=[('a',pairs(sample(0,504,4)),432),('b',pairs(sample(0,504,8)),432),
 ('c',pairs(sample(0,504,4)),270),('d',pairs(sample(0,90,10)),270),
 ('e',[(f,'END') for f in sample(474,504,10)]+[(f,'START') for f in sample(0,30,10)],270)]
needed={f for _,group,_ in schedules for f,_ in group}
proc=subprocess.Popen(['ffmpeg','-v','error','-i',str(movie),'-vf','scale=432:768','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
frames={}
for f in range(504):
    frame=proc.stdout.read(432*768*3)
    if len(frame)!=432*768*3:raise SystemExit('FAIL | short decode')
    if f in needed:frames[f]=Image.frombytes('RGB',(432,768),frame)
if proc.stdout.read() or proc.wait()!=0:sys.exit('FAIL | decode error')
out.mkdir(parents=True,exist_ok=False)
try:font=ImageFont.truetype('DejaVuSans.ttf',14)
except OSError:font=ImageFont.load_default()
for key,group,w in schedules:
    cols=4 if w==432 else 5
    h=w*16//9;count=cols*3
    for start in range(0,len(group),count):
        subset=group[start:start+count]
        sheet=Image.new('RGB',(cols*w,math.ceil(len(subset)/cols)*(h+28)),'#182544')
        brush=ImageDraw.Draw(sheet)
        for k,(f,label) in enumerate(subset):
            x=k%cols*w;y=k//cols*(h+28)
            sheet.paste(frames[f].resize((w,h),Image.Resampling.LANCZOS),(x,y))
            brush.text((x+7,y+h+4),f'{start+k+1:03d}    F{f:03d}    {f/30:.2f}s    {label}',fill='white',font=font)
        sheet.save(out/f'{key}{start//count+1:02d}.jpg',quality=92,subsampling=0)
print('Contact sheets written. Check manually for text, spoilers and cut-off tiles before showing anyone.')
