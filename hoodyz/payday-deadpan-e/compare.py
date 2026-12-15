"""Five real-time detail comparisons from the D and E masters, with E sound."""
import argparse
import json
from pathlib import Path
import subprocess as sp

# D start, E start, length, then shared crop and title. Revisit overlapping
# action on three floors in succession. Neither film is stretched or frozen.
SHOTS = [
    (116, 97, 56, 642, 446,   0,1166, '01     ANTRAS CIKLAS'),
    (282,237, 60, 642, 446,   0,1166, '02     STRIGIMAS'),
    (348,297, 46, 552, 384,   0, 320, '03     BOSAS'),
    (388,333, 45, 564, 392, 516, 708, '04     VADYBININKAS'),
    (407,351,121, 796, 552,   0,1118, '05     ATLYGIS'),
]

def probe(src):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams',
                                      '-of','json',str(src)]))['streams']

def compare(d_path,e_path,target,font):
    for i,src in enumerate([d_path,e_path]):
        assert src.is_file(),src
        video,audio=probe(src)
        assert [int(video['nb_frames']),video['width'],video['height'],video['r_frame_rate']]==[
            [528,480][i],1080,1920,'30/1'],src
        assert audio['sample_rate']=='48000',src
        assert all(shot[i]+shot[2]<=int(video['nb_frames']) for shot in SHOTS)
    assert font.is_file(),font
    filters=[]
    count=len(SHOTS)
    for i,version in enumerate(['D','E']):
        ink=['0xE2E9F0','0xFFCA45'][i]
        lab=['Ankstesnė versija','Nauja versija'][i]
        filters.append(f'[{i}:v]split={count}'+''.join(f'[v{i}{j}]' for j in range(count)))
        for j,shot in enumerate(SHOTS):
            _,_,length,w,h,x,y,section=shot
            a=shot[i]
            filters.append(f"[v{i}{j}]trim=start_frame={a}:end_frame={a+length},setpts=PTS-STARTPTS,"
                f"crop={w}:{h}:{x}:{y},scale=1080:750:flags=lanczos,setsar=1,pad=1080:846:0:96:color=0x142336,"
                f"drawtext=fontfile={font}:text='{version}':fontsize=53:fontcolor={ink}:x=34:y=(96-text_h)/2,"
                f"drawtext=fontfile={font}:text='{lab}':fontsize=31:fontcolor={ink}:x=99:y=(96-text_h)/2+1,"
                f"drawtext=fontfile={font}:text='{section}':fontsize=27:fontcolor=0xC4D5E4:x=w-text_w-35:y=(96-text_h)/2+1[o{i}{j}]")
        filters.append(''.join(f'[o{i}{j}]' for j in range(count))+f'concat=n={count}:v=1:a=0[half{i}]')
    filters.append('[half0][half1]vstack=inputs=2,format=yuv420p[out]')
    # Join adjacent clips before applying tiny fades at discontinuities.
    runs=[]
    for _,a,length,*_ in SHOTS:
        if runs and a==runs[-1][1]:runs[-1][1]+=length
        else:runs.append([a,a+length])
    filters.append(f'[1:a]asplit={len(runs)}'+''.join(f'[a{j}]' for j in range(len(runs))))
    for i,(a,b) in enumerate(runs):
        filters.append(f'[a{i}]atrim=start_sample={1600*a}:end_sample={1600*b},asetpts=PTS-STARTPTS,'
                       f'afade=t=in:ns=480,afade=t=out:ss={1600*(b-a)-720}:ns=720[x{i}]')
    filters.append(''.join(f'[x{j}]' for j in range(len(runs)))+f'concat=n={len(runs)}:v=0:a=1[audio]')
    sp.run(['ffmpeg','-hide_banner','-v','error','-y','-i',str(d_path),'-i',str(e_path),
            '-filter_complex',';'.join(filters),'-map','[out]','-map','[audio]','-r','30',
            '-c:v','libx264','-preset','veryfast','-crf','16','-color_range','tv',
            '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
            '-movflags','+faststart','-c:a','aac','-b:a','224k',str(target)],check=True)
    v,a=probe(target)
    n=sum(shot[2] for shot in SHOTS)
    assert int(v['nb_frames'])==n
    assert abs(float(a['duration'])-n/30)<.024
    print('PASS',target,n,'frames',a['duration'],'s')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('original',type=Path)
    p.add_argument('--new',type=Path,default=Path('renders/Payday-Deadpan-E.mp4'))
    p.add_argument('--target',type=Path,default=Path('Payday-D-E.mp4'))
    p.add_argument('--font',type=Path,default=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
    args=p.parse_args()
    compare(args.original,args.new,args.target,args.font)
