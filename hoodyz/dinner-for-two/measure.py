"""Audit observed drawing events, never the synthetic trace fixture."""
from probes import observe,assess
from tools.check_trace import PLAN
from math import dist
import json,csv,subprocess,sys
from multiprocessing import Pool
from pathlib import Path
from collections import defaultdict
Q=Path('qa')
def report():
    drawings=list(map(json.loads,(Q/'drawing.jsonl').read_text().splitlines()))
    assert len(drawings)==504 and all(p['frame']==f for f,p in enumerate(drawings))
    with Pool(4) as pool:
        rows=pool.map(observe,drawings)
    Path('review/trace.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows))
    errors=defaultdict(list)
    for f,r in enumerate(rows):
        for tag in assess(f,r):errors[tag].append((f,r['story_bottom'] if tag=='action safe' else (r['errors_px'] if tag=='contact gap' else r['eye_pop'])))
        if r['max_overreach_px']>.001:errors['reach'].append(f)
        if 415<=f<474 and bool(r['grater_ram_shared_pixels'])!=('teeth' in r['errors_px']):errors['unexpected stroke'].append(f)
    for k,v in errors.items():print(k,len(v),v[:10])
    stat={}
    for s in ('min_text_margin','story_bottom','tail_error','max_overreach_px'):
        stat[s]=(min if s.startswith('min') else max)(r[s] for r in rows)
    stat['plate_max_error_px']=round(max(dist([float(PLAN[i][k+d]) for d in ['_x','_y']],r[k]) for k in ('P1','P2') for i,r in enumerate(rows)),5)
    stat['contact_max_px']=max(max(r['errors_px'].values(),default=0) for r in rows)
    stat['observed_contacts']=sum(len(r['errors_px']) for r in rows)
    stat['unique_contact_checks']=len(set().union(*(r['errors_px'].keys() for r in rows)))
    stat['max_story_y_by_view']={cam:max(r['story_bottom'] for r in rows if r['cam']==cam) for cam in sorted(set(r['cam'] for r in rows))}
    stat['cloth_covers_both_eyes']=sum(r['eyes_hidden'] for r in rows)
    stat['pop_frames']=sum(r['eye_pop'] for r in rows)
    stat['failures']=dict(errors)
    print({k:v for k,v in stat.items() if k!='failures'})
    (Q/'summary.json').write_text(json.dumps(stat,indent=2))
    with (Q/'contacts.csv').open('w',newline='') as fp:
        wr=csv.writer(fp,lineterminator='\n');wr.writerow(['frame','camera','contact','error_world_px'])
        for r in rows:
            for k,d in r['errors_px'].items():wr.writerow([r['frame'],r['cam'],k,d])
    if errors:sys.exit(1)
if __name__=='__main__':report()
