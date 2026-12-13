from pathlib import Path
import subprocess as sp,zipfile,concurrent.futures
from PIL import Image
cuts=[0,36,78,120,162,204,237,273,306,351,399,435,462,483,549,600]
names="promise savings climb celebration church donation arrival driver hope theft realization exit slot jackpot cup".split()
def clip(i):
 a,b=cuts[i:i+2]
 name='RICH_%02d_%s.gif'%(i+1,names[i])
 sp.run(['ffmpeg','-loglevel','error','-y','-threads','2','-filter_complex_threads','1','-framerate','30','-start_number',str(a),'-i','out/%d.png','-filter_complex',f'trim=end_frame={b-a},scale=360:640:flags=lanczos,split[l][r];[l]palettegen=max_colors=192[p];[r][p]paletteuse=dither=bayer:bayer_scale=4','-loop','0',name],check=True)
 im=Image.open(name);assert im.n_frames==b-a and im.size==(360,640)
 return name
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 files=list(pool.map(clip,range(15)))
