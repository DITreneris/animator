"""Render the baseline commit from git and show that every changed pixel lies in a region declared in data/version.json.
Reads the new frames from $DFT_FRAMES, so run it after render.py. Skips when git or the baseline commit is unavailable."""
import io,json,os,shutil,subprocess,sys,tarfile,tempfile,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from version import V,BASELINE
import region_diff as R
def main():
    regions=V.get('regions',[])
    if not regions:print('SKIP region proof | data/version.json declares no regions');return 0
    git=lambda *a:subprocess.run(['git',*a],cwd=ROOT,capture_output=True,text=True).stdout.strip()
    ref=V['baseline_ref']+':'+git('rev-parse','--show-prefix')
    # git archive run inside a subdirectory also filters by it, so archive from the top level
    tree=subprocess.run(['git','archive','--format=tar',ref],cwd=git('rev-parse','--show-toplevel') or ROOT,capture_output=True)
    if tree.returncode:print('SKIP region proof | no git history for',ref,tree.stderr.decode().strip());return 0
    new=Path(os.environ.get('DFT_FRAMES',Path(tempfile.gettempdir())/'d41'))
    work=Path(tempfile.mkdtemp(prefix='dft-baseline-'))
    try:
        tarfile.open(fileobj=io.BytesIO(tree.stdout)).extractall(work/'src',**({'filter':'data'} if hasattr(tarfile,'data_filter') else {}))
        subprocess.run([sys.executable,'render.py','--jobs',os.environ.get('JOBS','5'),'--no-encode'],cwd=work/'src',
                       env=dict(os.environ,DFT_FRAMES=str(work/'frames')),check=True,stdout=subprocess.DEVNULL)
        bad=[f for f in range(504) if hashlib.sha256((work/('frames/full/%03d.png'%f)).read_bytes()).hexdigest()!=BASELINE[f]]
        if bad:print(V['baseline_ref'],'does not render',V['baseline_sources'],'| frames',bad[:10]);return 1
        views=R.load_views([work/'src/qa/drawing.jsonl',ROOT/'qa/drawing.jsonl'])
        boxes={}
        for a,b,kind,box,why in regions:
            for f in range(a,b+1):boxes.setdefault(str(f),[]).extend([R.on_screen(v[f],box) for v in views] if kind=='stage' else [box])
        (work/'boxes.json').write_text(json.dumps(boxes))
        rc=0
        for copy in ('full','clean'):
            print(copy,end=': ',flush=True)
            rc|=R.main([str(work/'frames'/copy),str(new/copy),'--boxes',str(work/'boxes.json')])
        print('regions:','; '.join('F%03d-%03d %s'%(a,b,why) for a,b,_,_,why in regions))
        return rc
    finally:shutil.rmtree(work,ignore_errors=True)
if __name__=='__main__':sys.exit(main())
