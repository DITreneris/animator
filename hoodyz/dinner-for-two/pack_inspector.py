"""One self-contained, frame-addressable copy of the encoded film at 432 px wide."""
from sheets import decoded
from pathlib import Path
import json,csv,subprocess,base64,io,tempfile
from multiprocessing import Pool
from PIL import Image
CACHE=Path(tempfile.gettempdir())/'film41-content.json'
root=Path('.')
def pack(args):
    i,rgb=args
    b=io.BytesIO()
    Image.frombytes('RGB',(432,768),rgb).save(b,'WEBP',method=3,quality=84)
    im=Image.open(io.BytesIO(b.getvalue()));im.load()
    assert im.size==(432,768)
    return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def media():
    with Pool(5) as pool:
        images=list(pool.imap(pack,((i,im.tobytes()) for i,im in enumerate(decoded('review/Dinner_for_Two_G4_1.mp4')))))
    assert len(images)==504
    music=subprocess.check_output(['ffmpeg','-v','error','-i','review/Dinner_for_Two_G4_1.mp4','-vn','-ar','48000','-c:a','libmp3lame','-b:a','112k','-f','mp3','-'])
    return images,'data:audio/mpeg;base64,'+base64.b64encode(music).decode()
def info():
    data=list(csv.DictReader(open('data/frames.csv',encoding='utf-8',newline='')))
    tr=list(map(json.loads,open('review/trace.jsonl',encoding='utf-8')))
    meas=list(csv.DictReader(open('qa/spikes.csv',encoding='utf-8',newline='')))
    windows=list(csv.DictReader(open('data/beats.tsv',encoding='utf-8',newline=''),delimiter='\t'))
    assert len(windows)==66
    return dict(beats=windows,frames=[dict(s=r['sound'],t=r['dialogue'],a=r['tray_deg'],cam=v['cam'],b=next(j for j,k in enumerate(windows) if int(k['in'])<=i<=int(k['out'])),c=v['errors_px'],z=d['scale'],change=d['main_delta'],e=v['eyes_hidden'],seat=v['seated'],warning=d['strict_main_flag']=='1',cut=d['cut']=='1') for i,(r,v,d) in enumerate(zip(data,tr,meas))])
if __name__=='__main__':
    import sys
    if not Path('baseline/Dinner_for_Two_G3b.mp4').is_file():
        sys.exit('needs baseline/Dinner_for_Two_G3b.mp4: the G3b master is not in git, copy it from the machine that rendered it')
    if '--reuse' in sys.argv:imgs,mp3=json.loads(CACHE.read_text(encoding='utf-8'))
    else:
        imgs,mp3=media()
        CACHE.write_text(json.dumps((imgs,mp3)),encoding='utf-8')
    if not Path('monitor.html').is_file():print('Media ready.');sys.exit()
    page=Path('monitor.html').read_text(encoding='utf-8')
    oldmedia=subprocess.check_output(['ffmpeg','-v','error','-i','baseline/Dinner_for_Two_G3b.mp4','-frames:v','31','-vf','scale=432:768:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'])
    sz=432*768*3
    assert len(oldmedia)==sz*31
    older=[pack((i,oldmedia[i*sz:(i+1)*sz])) for i in range(31)]
    for k,item in [('__PRIOR__',older),('__DATA__',info()),('__IMAGES__',imgs),('__MP3__',mp3)]:
        page=page.replace(k,json.dumps(item,ensure_ascii=False,separators=(',',':')))
    Path('review/Dinner_for_Two_G4_1.html').write_text(page,encoding='utf-8')

