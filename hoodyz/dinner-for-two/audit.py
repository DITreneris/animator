"""Keep the strict scan, then measure the pullback and the reaction independently.
Do not collapse a human edit decision to a software verdict."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import json,csv,subprocess,sys,hashlib
import art
from poses import ROW,CHIP_FALL,CHIP_LAND
from render import BASE
from version import CHANGED,DECLARED,S5_CHANGED
Q=Path('qa')
full='review/Dinner_for_Two_G4_1.mp4'
clean='review/Dinner_for_Two_G4_1_clean.mp4'
def capture(*args):
    return subprocess.check_output(args)
def scan(*args):
    raw=capture('ffmpeg','-v','error','-i',*args,'-vf','scale=270:480','-f','rawvideo','-pix_fmt','gray','-')
    return np.frombuffer(raw,np.uint8).reshape((504,480,270))
def call(name,script,*args,allow=False):
    r=subprocess.run([sys.executable,'tools/'+script+'.py',*args],capture_output=True,encoding='utf-8')
    (Q/(name+'.log')).write_text(r.stdout+r.stderr)
    if r.returncode and not allow:raise ValueError(r.stdout+r.stderr)
    return r
def evidence(camera):
    old=art.camera
    try:
        # Keep identical actor timing. Substitute a fixed lens in a local test render.
        art.camera=lambda f,variant:(camera,art.shots.CAM[camera])
        gr=[]
        for f in range(120,129):
            sf,_=art.draw(f,270,words=False)
            im=Image.frombytes("RGB",(270,480),bytes(sf.get_data()),"raw","BGRX")
            gr.append(np.asarray(im.convert('L'),dtype=np.float32))
        return np.abs(np.diff(gr,axis=0)).mean(axis=(1,2))
    finally:art.camera=old
def media(name,fn,sound):
    props=json.loads(capture('ffprobe','-v','error','-show_streams','-count_frames','-of','json',fn))['streams']
    pts=json.loads(capture('ffprobe','-v','error','-select_streams','v','-show_entries','frame=best_effort_timestamp_time,key_frame','-of','json',fn))['frames']
    assert [s['codec_type'] for s in props]==(['video','audio'] if sound else ['video'])
    v=props[0]
    assert len(pts)==504 and max(abs(i/30-float(p['best_effort_timestamp_time'])) for i,p in enumerate(pts))<.000001
    assert v['codec_name']=='h264' and v['width']==1080 and v['height']==1920 and v['avg_frame_rate']==v['r_frame_rate']=='30/1' and float(v['duration'])==16.8 and int(v['nb_read_frames'])==504
    assert v['color_space']==v['color_primaries']==v['color_transfer']=='bt709' and v['pix_fmt']=='yuv420p'
    if sound:
        a=props[1]
        assert a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2 and abs(float(a['duration'])-16.8)<.001
    key=[i for i,f in enumerate(pts) if f['key_frame']]
    assert all(f in key for f in (0,)+art.CUTS)
    (Q/(name+'-media.json')).write_text(json.dumps(dict(file=fn,sha256=hashlib.sha256(Path(fn).read_bytes()).hexdigest(),streams=props,keyframes=key,cfr_pts_checked=len(pts)),indent=2))
    print(name,len(pts),key)
def delta(frames):
    d=np.abs(np.diff(frames.astype(np.int16),axis=0)).mean(axis=(1,2))
    limit=max(3,4*np.median(d))
    raw=[i+1 for i,v in enumerate(d) if v>limit and i+1 not in art.CUTS and i not in art.CUTS]
    return np.r_[0,d],float(limit),raw
def main():
    media('main',full,True);media('clean',clean,False)
    call('plan','check_plan','--self-test')
    call('trace-self-test','check_trace','--self-test')
    call('trace','check_trace','review/trace.jsonl')
    scans={};monos={}
    for name,file in [('main',full),('clean',clean)]:
        call(name+'-shots','motion',file,'data/cuts.json')
        call(name+'-windows','motion',file)
        r=call(name+'-strict','continuity',file,'--cuts',','.join(map(str,art.CUTS)),'--declared',','.join(map(str,DECLARED)))
        assert not r.stderr and 'frames 504' in r.stdout and 'UNDECLARED: []' in r.stdout
        m=scan(file);monos[name]=m
        scans[name]=delta(m)
        assert str(scans[name][2]) in r.stdout
    zoom=evidence('M')
    # Pixel locality for the face change. Bounding rectangle in 270 x 480 review space.
    d=np.abs(monos['clean'][339].astype(float)-monos['clean'][338])
    frac=float(d[122:382,0:155].sum()/d.sum())
    print('fixed M changes',zoom,'reaction in crop',frac)
    paths=list(map(json.loads,(Q/'drawing.jsonl').read_text().splitlines()))
    tr=list(map(json.loads,Path('review/trace.jsonl').read_text().splitlines()))
    assert all(paths[i]['sha256']==r['hash'] and r['frame']==i for i,r in enumerate(tr))
    assert paths[184]['sha256']==paths[185]['sha256']
    assert all(paths[f]['view'][2]<paths[f-1]['view'][2] for f in range(121,129))
    assert paths[257]['view']==paths[258]['view'] and 'bot_seat' not in paths[293] and 'bot_seat' in paths[294]
    assert tr[338]['eyes_hidden'] and tr[339]['eye_pop'] and paths[338]['view']==paths[339]['view']
    assert all(r['rail']==('HIS DINNER' if r['frame']<356 else 'ITS DINNER') for r in tr)
    assert sum(x['bubble']!=y['bubble'] for x,y in zip(tr,tr[1:]))==10
    assert all(paths[f]['props']['chip'][1]<paths[f+1]['props']['chip'][1] for f in range(CHIP_FALL,CHIP_LAND))
    assert paths[CHIP_FALL]['props']['chip'][0]>paths[CHIP_FALL-1]['props']['chip'][0]
    prior=json.loads((Q/'s5-match.json').read_text())
    assert len(prior)==75 and all(matched==(int(num) not in S5_CHANGED) for num,matched in prior.items())
    assert json.loads((Q/'source-delta.json').read_text())['changed']==CHANGED
    remarks={15:'tongs shut',118:'plug',184:'palm',185:'hold',236:'cloth over eyes',258:'drive starts, no cut',286:'tray stopped',294:'seat',339:'eyes and towel',356:'title changes',446:'shaving',471:'chip',CHIP_LAND:'landing'}
    with (Q/'spikes.csv').open('w',newline='') as file:
        w=csv.writer(file,lineterminator='\n')
        w.writerow(['frame','main_delta','clean_delta','view','scale','cut','strict_main_flag','strict_clean_flag','fixed_M_actor_delta','action'])
        for i,k in enumerate(paths):
            w.writerow([i,round(scans['main'][0][i],4),round(scans['clean'][0][i],4),k['cam'],round(k['view'][2],7),int(i in art.CUTS),
                        int(i in scans['main'][2]),int(i in scans['clean'][2]),round(float(zoom[i-121]),4) if 121<=i<=128 else '',
                        'continuous I to M' if 121<=i<=128 else remarks.get(i,'')])
    result=dict(actual_camera_cuts=art.CUTS, flagged={k:j[2] for k,j in scans.items()},threshold={k:j[1] for k,j in scans.items()},
        zero_motion_test_view='270, fixed M, no overlays, same rig and exposure',max_fixed_view_motion=float(zoom.max()),
        reveal_change_in_crop=frac,normal_eye_pixels_visible_338=tr[338]['eye_zone_visible_pixels'],normal_eye_pixels_visible_339=tr[339]['eye_zone_visible_pixels'],
        audience_lead_frames=next(r['frame'] for r in tr if r['eye_pop'])-next(r['frame'] for r in tr if r['seated']),
        held_ranges=[[a,b,len(set(paths[i]['sha256'] for i in range(a,b+1)))] for a,b in [(184,185),(371,374),(474,CHIP_FALL-1),(CHIP_LAND,487),(488,503)]])
    (Q/'spike-evidence.json').write_text(json.dumps(result,indent=2))
    print(result)
    if max(zoom)>=scans['clean'][1] or frac<.94:raise ValueError('Investigate camera and reaction')
    if any(v[2]!=DECLARED for v in scans.values()):raise ValueError('Spikes differ from declared_motion in data/version.json')
if __name__=='__main__':main()

