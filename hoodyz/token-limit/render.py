"""HOODYZ • My AI Gave Me One Square. Run from this directory."""
from pathlib import Path
import argparse, sys, subprocess as sp
import cartoon, sound
def run():
    cli=argparse.ArgumentParser()
    cli.add_argument('--fast',action='store_true',help='Render at native size for a faster preview')
    cli.add_argument('--clean',action='store_true',help='Remove the series rail and the two speech bubbles')
    cli.add_argument('--keys',action='store_true',help='Export poses as PNGs')
    cli.add_argument('--remix',action='store_true',help='Regenerate music and effects and record or synthesize the voices')
    cli.add_argument('--out',type=Path,default=Path('output'))
    args=cli.parse_args()
    root=args.out
    root.mkdir(exist_ok=True,parents=True)
    sounds=Path('mix')
    if args.remix or not (sounds/'Master.wav').exists():sound.mix(sounds)
    wide=1080 if args.fast else 2160
    assert sys.byteorder=='little'
    out=root/'Hoodyz_Token_Limit.mp4'
    cmd=['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y',
        '-f','rawvideo','-pix_fmt','bgra','-s',f'{wide}x{wide*16//9}','-r','30','-i','pipe:0',
        '-i',str(sounds/'Master.wav'),'-map','0:v:0','-map','1:a:0','-filter_threads','3',
        '-vf','scale=1080:1920:flags=lanczos+accurate_rnd:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1',
        '-c:v','libx264','-preset','veryfast' if args.fast else 'fast','-threads','5','-crf','15' if args.fast else '14',
        '-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',
        '-c:a','aac','-b:a','224k','-ar','48000','-metadata','title=My AI Gave Me One Square | HOODYZ',str(out)]
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        for i in range(cartoon.LENGTH):
            surf=cartoon.frame(i,wide,not args.clean)
            if args.keys and i in (0,19,58,60,61,66,67,87,94,126,131,132,137,176,197,225,245,279,326,337,357,382,417,456,470,504):
                surf.write_to_png(str(root/f'{i:03}.png'))
            proc.stdin.write(surf.get_data())
            if i%90==0:print(f'Frame {i} / {cartoon.LENGTH}',flush=True)
        proc.stdin.close()
        if proc.wait():raise RuntimeError('FFmpeg reported a video error')
    versions=[out]
    for label in ('Dub','NoVoices'):
        movie=root/('Hoodyz_Token_Limit_'+label+'.mp4')
        sp.run(['ffmpeg','-v','error','-y','-i',str(out),'-i',str(sounds/(label+'.wav')),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',str(movie)],check=True)
        versions.append(movie)
    for path in versions:
        n=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',str(path)])
        assert int(n.strip())==510
        print(path, '510 frames at 30 fps')
if __name__=='__main__':run()
