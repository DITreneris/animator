"""Rebuild one or both self-contained movies from the rigs and original sound design."""
import sys, subprocess, argparse, tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def run(args):subprocess.run(args,check=True)
p=argparse.ArgumentParser()
p.add_argument('--out',type=Path,default=root/'render')
p.add_argument('--width',type=int,default=1080)
p.add_argument('--version',choices=['both','main','clean'],default='both')
p.add_argument('--reuse-mix',action='store_true')
o=p.parse_args()
o.out.mkdir(parents=True,exist_ok=True)
if not o.reuse_mix:run([sys.executable,str(root/'src/mix.py')])
with tempfile.TemporaryDirectory() as tmp:
    for variant,filename,wav in [('main','HOODYZ_Mosquito_V3.mp4','mix.wav'),('clean','HOODYZ_Mosquito_V3_Clean.mp4','effects_only.wav')]:
        if o.version not in ['both',variant]:continue
        film=Path(tmp)/'picture.mp4'
        run([sys.executable,str(root/'src/film.py'),str(film),'--width',str(o.width)]+(['--clean'] if variant=='clean' else []))
        muxed=Path(tmp)/filename
        run(['ffmpeg','-hide_banner','-v','error','-y','-i',str(film),'-i',str(root/'audio'/wav),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart','-metadata','title=MY AI TRIED TO KILL A MOSQUITO','-metadata','artist=HOODYZ',str(muxed)])
        # WSL ffmpeg copy remux drops primaries/transfer; stamp the H.264 VUI so qa.py sees bt709/bt709.
        run(['ffmpeg','-hide_banner','-v','error','-y','-i',str(muxed),'-c','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',str(o.out/filename)])
        print('Saved',o.out/filename,flush=True)
