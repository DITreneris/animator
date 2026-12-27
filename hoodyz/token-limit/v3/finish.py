import os,numpy as np,soundfile as sf,subprocess,re,json
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/build')
m=np.load('mix.npy'); N=len(m); out='token-limit-v3-film.mp4'
sf.write('t3.wav',np.concatenate([m*.5]*3),48000,subtype='FLOAT')
def go(g):
    subprocess.run(['ffmpeg','-y','-v','error','-i','t3.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=70:level=0,aresample=48000','-c:a','pcm_f32le','l3.wav'],check=True)
    x,_=sf.read('l3.wav'); x=x[N:2*N]; sf.write('master.wav',x,48000,subtype='PCM_24'); e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','master.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+)',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1])
g=12
for _ in range(5): I,P=go(g); print(round(g,1),I,P); g+=-15-I if abs(I+15)>.2 else 0
subprocess.run(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i film.raw -i master.wav -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 15 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t {545/30:.6f} -movflags +faststart {out}'.split(),check=True)
json.dump([dict(name='ai_limit',start=10.03,dur=1.55,text="You've reached your token limit.")],open('../lines.json','w'))
