"""Check one measured record per frame. Artist/renderer must supply observations.
A self-test constructs artificial records; it never conveys picture approval.
"""
import csv,json,sys,math
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'data'
with (D/'frames.csv').open(encoding='utf-8-sig',newline='') as inp: PLAN=list(csv.DictReader(inp))
# Name, first and last required inclusive frames.
CONTACTS=[('tongs_HL',0,14),('tongs_AL',12,157),('napkin_AR',65,74),('napkin_HR',71,89),
('napkin_HL',78,89),('cloth_collar',89,227),('palm_brow',184,207),('shaker_AL',165,215),
('hem_AR',219,231),('tray_ER',258,265),('tray_ER',280,286),('seat_E',58,503),
('seat_A',294,503),('fork_ER',305,503),('fork_AR',379,503),('cloth_forearm',368,503),
('grater_HL',406,503),('ram_HR',415,503),('teeth',434,449),('teeth',459,473)]
def required(f):return {key for key,a,z in CONTACTS if a<=f<=z}
def finite(v):return isinstance(v,(float,int)) and not isinstance(v,bool) and math.isfinite(v)
def assess(f,t):
    p=PLAN[f];errors=[]
    def test(value,label):
        if not value:errors.append(label)
    test(t['frame']==f,'order')
    test(t['eyes_hidden'] is (236<=f<=338),'cloth')
    test(t['eye_pop'] is (339<=f<=348),'reaction')
    test(t['seated'] is (f>=294),'stool')
    test(t['rail']==p['rail'] and t['bubble']==p['bubble'],'overlay')
    test(t['antenna']==p['antenna'],'antenna')
    test(len(t['plate_ids'])==2 and t['plate_ids']==['P1','P2'],'plate IDs')
    for meal in ('P1','P2'):
        point=t[meal]
        test(len(point)==2 and all(finite(v) for v in point) and math.dist(point,[float(p[meal+'_x']),float(p[meal+'_y'])])<=3,meal+' drift')
    contacts=t['errors_px']
    test(set(contacts)==required(f),'contacts')
    test(all(finite(v) and 0<=v<=3 for v in contacts.values()),'contact gap')
    test(len(t['boxes'])>=1+bool(p['bubble']),'missing boxes')
    for x,y,u,v in t['boxes']:
        test(all(map(finite,(x,y,u,v))) and 60<=x<u<=960 and 210<=y<v<=1600,'safe area')
    test(finite(t['min_text_margin']) and t['min_text_margin']>=30,'type inset')
    if p['bubble']:
        test(finite(t['tail_error']) and 0<=t['tail_error']<=3,'bubble tail')
    test(finite(t['story_bottom']) and 0<t['story_bottom']<=1700,'action safe')
    test(t['scale']==[1,.6,1],'scale')
    test(t['pasta_parent']==p['pasta'] and t['cable_parent']==p['cable'],'meal')
    return errors
def demo(f):
    r=PLAN[f]
    return dict(frame=f,eyes_hidden=236<=f<=338,eye_pop=339<=f<=348,seated=f>=294,
        rail=r['rail'],bubble=r['bubble'],antenna=r['antenna'],plate_ids=['P1','P2'],
        P1=[float(r['P1_x']),float(r['P1_y'])],P2=[float(r['P2_x']),float(r['P2_y'])],
        errors_px={k:0 for k in sorted(required(f))},boxes=[[75,230,940,340]]+([[200,400,860,560]] if r['bubble'] else []),
        min_text_margin=32,tail_error=0,story_bottom=1650,scale=[1,.6,1],
        pasta_parent=r['pasta'],cable_parent=r['cable'])
def selftest():
    cases=[(1,dict(frame=5),'order'),(337,dict(eyes_hidden=False),'cloth'),(338,dict(eye_pop=True),'reaction'),(294,dict(seated=False),'stool'),
        (295,dict(rail='ITS DINNER'),'overlay'),(300,dict(antenna='normal'),'antenna'),
        (273,dict(plate_ids=['P1','P1']),'plate IDs'),(271,dict(P2=[0,0]),'P2 drift'),(273,dict(P1=[0,0]),'P1 drift'),
        (184,dict(errors_px={}), 'contacts'),(184,dict(errors_px={**demo(184)['errors_px'],'palm_brow':4}),'contact gap'),
        (305,dict(boxes=[]),'missing boxes'),(100,dict(boxes=[[45,250,890,380]]),'safe area'),
        (303,dict(min_text_margin=20),'type inset'),(303,dict(tail_error=4),'bubble tail'),
        (491,dict(story_bottom=1702),'action safe'),(184,dict(scale=[1,.7,1]),'scale'),(286,dict(cable_parent='P1'),'meal')]
    for f,change,error in cases:
        if error not in assess(f,dict(demo(f),**change)):raise SystemExit('MISSED '+error)
    for f in range(504):
        if assess(f,demo(f)):raise SystemExit('Bad synthetic input')
    print(f'SELF-TEST ONLY | {len(cases)} injected defects caught | no render inspected')
if __name__=='__main__':
    if sys.argv[1:]==['--self-test']:selftest()
    elif sys.argv[1:]==['--schema']:
        for f in (12,184,273,300,434):print(json.dumps(demo(f),ensure_ascii=False))
    elif len(sys.argv)==2:
        try:
            records=[json.loads(line) for line in Path(sys.argv[1]).read_text(encoding='utf-8').splitlines()]
            if len(records)!=504:raise ValueError('need 504 records')
            failures=[(f,err) for f,t in enumerate(records) if (err:=assess(f,t))]
            for f,err in failures[:20]:print('FAIL F%03d'%f,*err)
            if failures:raise ValueError(f'{len(failures)} failed frames')
            print('PASS | supplied trace only | manual review and media gates still required')
        except (ValueError,TypeError,KeyError,OSError) as exc:raise SystemExit('FAIL '+str(exc))
    else:raise SystemExit('Usage: python3 tools/check_trace.py <trace.jsonl> | --schema | --self-test')
