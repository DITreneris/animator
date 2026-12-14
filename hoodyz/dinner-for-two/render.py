"""Lossless renders, pose observations and progressive review copies. Use Python 3.10+."""
from pathlib import Path
import sys,hashlib,subprocess,os,json,time,argparse,tempfile
from multiprocessing import Pool
from art import draw,G,CUTS,ROOT
from PIL import Image
BASE=Path(os.environ.get('DFT_FRAMES', Path(tempfile.gettempdir())/'d41'))
def go(f):
    sf,p=draw(f,words=False)
    # First branch is unlettered by construction. Do not mask or remove lettering after the fact.
    sf.flush()
    clean=Image.frombytes("RGB",(1080,1920),bytes(sf.get_data()),"raw","BGRX")
    clean.save(BASE/('clean/%03d.png'%f),compress_level=1)
    p['type']=G.draw(f,p['view'],p)
    file=BASE/('full/%03d.png'%f)
    sf.write_to_png(str(file))
    record={k:v for k,v in p.items() if k not in ('row','inverse')}
    record['sha256']=hashlib.sha256(file.read_bytes()).hexdigest()
    (BASE/('log/%03d.json'%f)).write_text(json.dumps(record,ensure_ascii=False),encoding='utf-8')
    return f
def assemble():
    path=ROOT/'qa/drawing.jsonl'
    with path.open('w') as stream:
        for i in range(504):
            stream.write((BASE/('log/%03d.json'%i)).read_text()+'\n')
    observed={r['frame']:r['sha256'] for r in map(json.loads,path.read_text().splitlines())}
    a={};b={}
    for line in (ROOT/'data/S5.sha256').read_text().splitlines():
        sha,path=line.split()
        (a if '/A/' in path else b)[int(Path(path).stem[1:])]=sha
    a.update(b)
    result={str(k):v==observed[k] for k,v in sorted(a.items())}
    (ROOT/'qa/s5-match.json').write_text(json.dumps(result,indent=2))
    print(sum(result.values()),'of',len(result),'prior S5 PNG hashes, take B')
    reference=(ROOT/'data/G3b-source.sha256').read_text().splitlines()
    assert len(reference)==504
    changed=[i for i,line in enumerate(reference) if observed[i]!=line.split()[0]]
    (ROOT/'qa/source-delta.json').write_text(json.dumps(dict(changed=changed,unchanged_count=504-len(changed)),indent=2))
    print('Changed source frames:',changed)
    assert changed==list(range(31)),changed
def encode(name):
    target=ROOT/'review'/('Dinner_for_Two_G4_1_clean.mp4' if name=='clean' else 'lettered_silent.mp4')
    vf='scale=iw:ih:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setsar=1,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709'
    keys='expr:'+'+'.join('eq(n,%d)'%i for i in (0,)+CUTS)
    subprocess.run(['ffmpeg','-hide_banner','-v','error','-y','-threads','3','-framerate','30','-i',str(BASE/name/'%03d.png'),
        '-frames:v','504','-an','-vf',vf,'-c:v','libx264','-preset','veryfast','-crf','15','-tune','animation',
        '-threads','5','-g','120','-sc_threshold','0','-keyint_min','1','-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709',
        '-force_key_frames',keys,'-r','30','-fps_mode','cfr','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
        '-color_range','tv','-movflags','+faststart',str(target)],check=True)
    print(target.name, target.stat().st_size,flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--jobs',type=int,default=5)
    parser.add_argument('--only',nargs='*',type=int)
    parser.add_argument('--encode-only',action='store_true')
    parser.add_argument('--no-encode',action='store_true')
    args=parser.parse_args()
    for path in (ROOT/'qa',ROOT/'review',BASE/'clean',BASE/'full',BASE/'log'):path.mkdir(exist_ok=True,parents=True)
    start=time.monotonic()
    if not args.encode_only:
        with Pool(args.jobs) as pool:
            for n,j in enumerate(pool.imap_unordered(go,args.only if args.only else range(504))):
                if (n+1)%50==0:print(n+1,round(time.monotonic()-start,1),'sec',flush=True)
    if not args.only or len(list((BASE/'log').glob('*.json')))==504:assemble()
    if not args.no_encode:encode('full');encode('clean')

