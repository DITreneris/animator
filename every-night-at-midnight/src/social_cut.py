# The posted cut: the same 7.5 s loop started one bar in (1.5 s), so the devil's
# shadow is already rising in the first frame. Picture and music are rotated by
# the same bar, so the seam stays where it was and the music still starts on a downbeat.
import numpy as np, wave, subprocess, glob, shutil
from PIL import Image
START=45                                    # frames at 30 fps = one bar at 120 BPM
fs=sorted(glob.glob('out/f*.png')); n=len(fs)
for name in ('macabre_loop.wav','macabre_loop_x3.wav'):
    with wave.open(name) as w: p=w.getparams(); a=np.frombuffer(w.readframes(p.nframes),np.int16).reshape(-1,2)
    a=np.roll(a,-int(round(START/30*p.framerate)),0)
    with wave.open(name.replace('macabre_loop','social_loop'),'wb') as w: w.setparams(p); w.writeframes(a.tobytes())
with open('social_list.txt','w') as f:
    for i in range(n): f.write(f"file 'out/f{(i+START)%n:03d}.png'\nduration {1/30:.6f}\n")
enc="-c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
subprocess.run(f"ffmpeg -y -loglevel error -f concat -safe 0 -r 30 -i social_list.txt -i social_loop.wav -vf noise=alls=4:allf=t+u,scale=out_color_matrix=bt709:out_range=tv -r 30 -crf 16 -maxrate 14M -bufsize 28M -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {enc} every_night_at_midnight_social_1080.mp4",shell=True,check=True)
subprocess.run(f"ffmpeg -y -loglevel error -stream_loop 2 -f concat -safe 0 -r 30 -i social_list.txt -i social_loop_x3.wav -vf scale=540:960:flags=lanczos:out_color_matrix=bt709:out_range=tv,noise=alls=3:allf=t+u -r 30 -crf 20 -maxrate 6M -bufsize 12M -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {enc} every_night_at_midnight_social_540_x3.mp4",shell=True,check=True)
subprocess.run(f"ffmpeg -y -loglevel error -stream_loop 2 -f concat -safe 0 -r 30 -i social_list.txt -i social_loop_x3.wav -vf noise=alls=4:allf=t+u,scale=out_color_matrix=bt709:out_range=tv -r 30 -crf 16 -maxrate 14M -bufsize 28M -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {enc} every_night_at_midnight_social_1080_x3.mp4",shell=True,check=True)
shutil.copy(fs[90],'every_night_at_midnight_cover.png')   # 3.0 s: she reaches up into the open mouth
