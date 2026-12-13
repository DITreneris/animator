from pathlib import Path
from PIL import Image
import zipfile,csv,subprocess as sp,json
shots=list(csv.DictReader(open('shots.csv')))
assert len(shots)==15 and [k for s in shots for k in range(int(s['First']),int(s['Last'])+1)]==list(range(600))
for f in ['My_AI_Made_Me_Rich_v4.mp4','RICH_v4_No_Voice.mp4','RICH_v4_Silent.mp4']:
 streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 assert len(streams)==(1 if 'Silent' in f else 2)
 m=streams[0]
 assert (m['width'],m['height'],m['r_frame_rate'],m['nb_frames'],float(m['duration']))==(1080,1920,'30/1','600',20.)
 if len(streams)==2:assert streams[1]['channels']==2 and float(streams[1]['duration'])==20.
 sp.run(['ffmpeg','-xerror','-loglevel','error','-i',f,'-f','null','-'],check=True)
 print(f,'OK')
assets=sorted(Path('art').glob('*.png'))
assert len(assets)==28
with zipfile.ZipFile('RICH_v4_Cast.zip','w',8) as z:
 for p in assets:
  im=Image.open(p)
  assert im.size==(960,960) and im.mode=='RGBA'
  a,b,c,d=im.getbbox()
  assert min(a,b,960-c,960-d)>=6,p
  z.write(p,p.name.split('_')[0]+'/'+p.name)
 for k in ['Hoody','AI']:z.write('RICH_v4_'+k+'.png')
with zipfile.ZipFile('RICH_v4_Shots.zip','w',8) as z:
 for s in shots:
  f=int(s['Key pose']);i=int(s['Shot'])
  p,=Path('.').glob('RICH_%02d_*.gif'%i)
  with Image.open(p) as im:assert im.n_frames==int(s['Last'])-int(s['First'])+1
  z.write(p,'Loops/'+p.name)
  z.write('out/%d.png'%f,'Keyframes/%02d_F%03d.png'%(i,f))
 z.write('RICH_v4_Board.png');z.write('shots.csv')
with zipfile.ZipFile('RICH_v4_Source.zip','w',8) as z:
 for p in sorted(Path('src').glob('*.js')):z.write(p)
 for p in ['README.md','voice.wav','levels.json','dialogue.py','mix.py','sounds.py','previews.py','board.py','encode.sh','render.sh','package.py','shots.csv','package.json','requirements.txt']:z.write(p)
for n in ['Source','Cast','Shots']:
 with zipfile.ZipFile('RICH_v4_'+n+'.zip') as z:assert z.testzip() is None;print(n,len(z.namelist()),'OK')
