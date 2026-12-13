from pathlib import Path
import subprocess as sp,zipfile,concurrent.futures
from PIL import Image
cuts=[0,39,75,90,105,129,195,237,315,390,450]
names=['booth','request','pose','contact','remote','crops','print','reaction','magnifier','thumbs_down']
cuts[2]=65
cuts[3]=84
names[:4]=['request','wave','rise','contact']
def clip(i):
 a,b=cuts[i:i+2]
 name='PB_%02d_%s.gif'%(i+1,names[i])
 sp.run(['ffmpeg','-loglevel','error','-y','-threads','2','-filter_complex_threads','1','-framerate','30','-start_number',str(a),'-i','out/%d.png','-filter_complex',f'trim=end_frame={b-a},scale=360:640:flags=lanczos,split[l][r];[l]palettegen=max_colors=192[p];[r][p]paletteuse=dither=bayer:bayer_scale=4','-loop','0',name],check=True)
 im=Image.open(name);assert im.n_frames==b-a and im.size==(360,640)
 return name
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 files=list(pool.map(clip,range(10)))
with zipfile.ZipFile('Hoodyz_v6_GIFs.zip','w',8) as z:
 for f in files:z.write(f)
print(files)
