import paths
import os,subprocess,sys
def src(g):          # the cut version of a picture if there is one, else the plain shot
    p=f'pov/cut/{g:03d}.png'
    if os.path.exists(p): return p
    d,o=('stage',0) if g<64 else ('drive',48) if g<256 else ('gag',256) if g<320 else ('end',320) if g<576 else ('fin2',0)
    return f'pov/{d}/{g-o:03d}.png'
os.makedirs('pov/f30',exist_ok=True); N=842
for f in os.listdir('pov/f30'): os.remove('pov/f30/'+f)
for n in range(N):
    g=min(703,int(n*704/N+1e-6)); p=src(g); os.symlink(os.path.realpath(p),f'pov/f30/{n:04d}.png')
crf=sys.argv[2]; subprocess.run(f'ffmpeg -y -v error -framerate 30 -i pov/f30/%04d.png -i final_audio.wav -c:v libx264 -preset medium -crf {crf} -profile:v high -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -t {N/30:.4f} -movflags +faststart {sys.argv[1]}'.split(),check=True)
