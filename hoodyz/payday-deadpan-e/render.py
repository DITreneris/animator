"""Generate the acting test, close-ups and an optional effects track."""
import argparse, os, json
from pathlib import Path
import subprocess as sp
HERE=Path(__file__).resolve().parent
if (HERE / 'out/fontconfig.xml').is_file():
    os.environ.setdefault("FONTCONFIG_FILE", str(HERE / 'out/fontconfig.xml'))
from PIL import Image,ImageDraw,ImageFont
from episode import stage,picture,COUNT,R
from export import encoder
from edit import NAME,frame,cue

STORY=tuple(map(frame,(3,143,190,410,466)))
END=tuple(map(frame,(533,559,589,615)))
JAM_DETAILS=[
    (frame(190), (0,1192,500,1592), 'ONE HAND'),
    (frame(348), (0,333,425,673), 'ONE FINGER'),
    (frame(393), (0,1192,500,1592), 'TWO HANDS'),
    (frame(470), (0,333,425,673), 'NO ROOM'),
    (frame(520), (640,737,1080,1089), 'GUARDED')
]
STILLS=sorted(set(STORY+END+(0,COUNT-1)+tuple(t[0] for t in JAM_DETAILS)))
OUT=HERE/'renders'

def verify(path,sound=False):
    data=json.loads(sp.check_output(['ffprobe','-v','error','-show_format','-count_frames','-show_streams','-of','json',str(path)]))
    streams=data['streams']
    assert len(streams)==1+int(sound)
    v=streams[0]
    for k,target in [('codec_type','video'),('codec_name','h264'),('width',1080),('height',1920),
                     ('nb_read_frames',str(COUNT)),('r_frame_rate','30/1'),('pix_fmt','yuv420p'),
                     ('color_space','bt709'),('color_transfer','bt709'),('color_primaries','bt709'),
                     ('color_range','tv')]:
        assert v[k]==target,(k,v[k],target)
    assert abs(float(v['duration'])-COUNT/30)<.001
    if sound:
        a=streams[1]
        assert a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2
        assert abs(float(a['duration'])-COUNT/30)<.024
    print('PASS',path.name,COUNT,'frames',v['duration'],'s','AAC' if sound else 'silent')

def frames(folder,header=True,stills=False):
    folder.mkdir(exist_ok=True,parents=True)
    bg=stage(header)
    path=folder/'silent.mp4'
    proc=None if stills else sp.Popen(encoder(path),stdin=sp.PIPE)
    try:
        for i in STILLS if stills else range(COUNT):
            sf=picture(cue(i),bg)
            sf.flush()
            if i in STILLS:sf.write_to_png(str(folder/f'F{i:03}.png'))
            if proc:proc.stdin.write(sf.get_data())
    finally:
        if proc:
            proc.stdin.close()
            if proc.wait():raise RuntimeError('FFmpeg export failed')
    if proc:verify(path)
    return path

def review(folder):
    pad=24;gap=10
    W=5*270+4*gap+2*pad
    bg='#152239'
    im=Image.new('RGB',(W,1277),bg)
    d=ImageDraw.Draw(im)
    file=str(R.ROOT/'fonts/LilitaOne-Regular.ttf')
    def tag(x,y,text,size=22,col='#F9C948',anchor='lm'):
        d.text((x,y),text,font=ImageFont.truetype(file,size),fill=col,anchor=anchor)
    def cell(x,y,w,h,f,crop=None):
        a=Image.open(folder/f'F{f:03}.png').convert('RGB')
        if crop:a=a.crop(crop)
        im.paste(a.resize((w,h),Image.Resampling.LANCZOS),(x,y))
    tag(pad,34,'PAYDAY',32)
    tag(pad+149,35,'ME + MY AI    /    E',21,'#DEECF6')
    tag(W-pad,35,f'{COUNT/30:.1f} s    /    30 fps    /    9:16',19,'#D6E4ED','rm')
    for j,(f,t) in enumerate(zip(STORY,['THE ORDER','THE DELIVERY','RESISTANCE','THE LAST PUSH','PAYDAY'])):
        x=pad+280*j
        cell(x,65,270,480,f)
        tag(x,568,t,21)
        tag(x+268,568,f'{f/30:.2f} s',17,'#D9E7F5','rm')
    d.line([(pad,602),(W-pad,602)],fill='#4B617B',width=2)
    tag(pad,635,'THE COST OF A COIN',25)
    tag(W-pad,635,'DETAIL    /    SAME CAMERA',18,'#D5E4F0','rm')
    for j,(f,box,label) in enumerate(JAM_DETAILS):
        x=pad+280*j
        cell(x,667,270,216,f,box)
        tag(x,904,label,21)
        tag(x+268,904,f'{f/30:.2f} s',17,'#D9E7F5','rm')
    d.line([(pad,933),(W-pad,933)],fill='#4B617B',width=2)
    tag(pad,966,'THE LAST COIN',25)
    tag(W-pad,966,'DETAIL    /    SAME CAMERA',18,'#D5E4F0','rm')
    for j,(f,t) in enumerate(zip(END,['ONE COIN','STILL SMILING','THANKS','BACK TO WORK'])):
        x=pad+350*j
        cell(x,998,340,194,f,(0,1167,792,1619))
        tag(x,1223,t)
        tag(x+338,1223,f'{f/30:.2f} s',17,'#D9E7F5','rm')
    im.save(folder/(NAME+'-Board.png'))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--no-rail',action='store_true')
    parser.add_argument('--board-only',action='store_true')
    parser.add_argument('--silent',action='store_true')
    parser.add_argument('--remix',action='store_true')
    args=parser.parse_args()
    folder=OUT/'clean' if args.no_rail else OUT
    if not args.remix:
        frames(folder,not args.no_rail,args.board_only)
        review(folder)
    if not args.silent and not args.board_only:
        from sound import produce
        target=produce(folder)
        verify(target,True)
if __name__=='__main__':main()

