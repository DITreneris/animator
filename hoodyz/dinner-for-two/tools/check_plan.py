"""Independent timing and state checks. No external dependencies. Never approves a render."""
import csv,json,math,sys
from pathlib import Path
from copy import deepcopy
D=Path(__file__).resolve().parents[1]/'data'
bounds=[0,48,96,144,258,330,375,504]
voices=[('h_two',2,36),('ai_on',48,63),('h_that',144,179),('ai_know',300,318),('ai_ram',395,430)]
def load():
    with (D/'frames.csv').open(encoding='utf-8-sig',newline='') as inp:
        rows=list(csv.DictReader(inp))
    return rows,*[json.loads((D/(p+'.json')).read_text(encoding='utf8')) for p in ('cuts','lines')]
def check(rows,cuts,lines):
    verdict={}
    def test(name,ok):
        if not ok: raise ValueError(name)
        verdict[name]='PASS'
    test('coverage',len(rows)==504 and [int(r['frame']) for r in rows]==list(range(504)))
    test('clock',all(r['tc']==f'00:00:{f//30:02d}:{f%30:02d}' and abs(float(r['start_s'])*30-f)<.00002 and abs(float(r['out_s'])*30-f-1)<.00002 for f,r in enumerate(rows)))
    test('seven cuts',len(cuts)==7 and all(l=='ABCDEFG'[i] and abs(a*30-bounds[i])<1e-6 and abs(z*30-bounds[i+1])<1e-6 for i,(l,a,z) in enumerate(cuts)))
    test('shot frames',all(r['shot']==l and int(r['shot_f'])==f-a for l,a,z in zip('ABCDEFG',bounds,bounds[1:]) for f,r in enumerate(rows[a:z],a)))
    b=[int(r['beat']) for r in rows]
    test('beat coverage',b[0]==1 and b[-1]==66 and all(y-x in (0,1) for x,y in zip(b,b[1:])) and all(all(r[k].strip() for k in ('Hoody','AI','Eva','action','check','H_R','H_L','AI_R','AI_L','Eva_R','Eva_L','camera')) for r in rows))
    test('line windows',len(lines)==5 and all(v['name']==n and abs(v['start']*30-a)<1e-6 and abs(v['dur']*30-(z-a+1))<1e-6 for v,(n,a,z) in zip(lines,voices)))
    test('bubbles',all(r['bubble']==next((n for n,a,z in voices if a<=f<=z),'') and r['dialogue']==next((v['text'] for v in lines if v['name']==r['bubble']),'') and r['speaker']==('MY AI' if r['bubble'].startswith('ai') else 'Hoody' if r['bubble'] else '') and (r['antenna']=='lit')==(r['speaker']=='MY AI') for f,r in enumerate(rows)))
    def spans(k,v):return [f for f,r in enumerate(rows) if r[k]==v]
    def rng(a,z):return list(range(a,z+1))
    test('tongs handoff',spans('H_L','tongs')==rng(0,14) and spans('AI_L','tongs')==rng(12,157) and spans('tongs','H.L + AI.L')==rng(12,14) and spans('tongs','rest')==rng(158,503))
    test('bib handoff',spans('AI_R','napkin')==rng(65,74) and spans('H_R','cloth corner A')==rng(71,89) and spans('napkin','AI.R + H.R')==rng(71,74) and spans('napkin','collar')==rng(89,218))
    test('free hand',spans('AI_R','brow contact')==rng(184,207) and spans('AI_L','shaker')==rng(165,215) and spans('AI_R','cloth hem')==rng(219,231))
    test('two frame hold',spans('action','Impact hold')==[184,185] and all(rows[184][k]==rows[185][k] for k in rows[0] if k not in ('frame','tc','start_s','out_s','shot_f','sound')))
    test('cloth transfer',spans('napkin','AI.R only')==rng(228,231) and spans('napkin','airborne')==rng(232,235) and spans('napkin','left forearm')==rng(368,503))
    test('blindfold',spans('H_eyes','covered')==rng(236,338) and all((float(r['napkin_cover_pct'])==100)==(236<=f<=338) for f,r in enumerate(rows)))
    test('tray contact',spans('Eva_R','rim • push')==rng(258,265) and spans('Eva_R','rim • brake')==rng(280,286) and spans('tray_drive','coast')==rng(266,279))
    angles=[float(r['tray_deg']) for r in rows]
    test('half turn',angles[:261]==[0]*261 and angles[286:]==[180]*218 and angles[273]==90 and all(0<=y-x<=9 for x,y in zip(angles,angles[1:])))
    test('drive curve',all(abs(angles[i]+angles[546-i]-180)<.001 for i in range(260,287)) and all(angles[i+1]-angles[i]==9 for i in range(266,280)))
    gap=[]
    for f,r in enumerate(rows):
        x,y,u,v=(float(r[k]) for k in ('P1_x','P1_y','P2_x','P2_y'))
        rad=math.radians(angles[f])
        if max(abs(x+u-1080),abs(y+v-2480),abs(u-540-150*math.cos(rad)),abs(v-1240-84*math.sin(rad)))>.002:
            raise ValueError('plate paths')
        gap.append((math.hypot(u-x,(v-y)/.56)-2*108)*.56/4)
    test('plate paths',min(gap)>11.75 and 150+108+22<=286)
    test('meal continuity',all(r['pasta'].startswith('P1') for r in rows[60:]) and all(r['cable'].startswith('P2') for r in rows[112:]) and all(r['season']=='two screws + chip' for r in rows[208:]))
    test('reveal',spans('left_stool','MY AI')==rng(294,503) and spans('right_stool','Eva')==rng(58,503) and min(spans('H_eyes','wide at stool'))-min(spans('left_stool','MY AI'))==45 and min(f for f,r in enumerate(rows) if float(r['eye_scale_pct'])>100)==339)
    test('rail after recognition',spans('rail','HIS DINNER')==rng(0,355) and spans('rail','ITS DINNER')==rng(356,503))
    test('fork and tools',spans('Eva_R','pasta fork')==rng(305,503) and spans('AI_R','cable fork')==rng(379,503) and spans('H_L','grater')==rng(406,503) and spans('H_R','RAM')==rng(415,503))
    test('two strokes',spans('grater','teeth in contact')==rng(434,449)+rng(459,473) and all(float(rows[i]['RAM_slide_pct'])==j for i,j in [(435,0),(449,100),(458,0),(459,0),(473,100)]))
    caught,fall,land=(spans('chip','three + one '+s) for s in ('caught','falling','on P2'))
    test('chip landing',caught[:1]==[471] and caught+fall+land==rng(471,503) and caught[-1]>=477 and len(fall)==6 and land[0]<488
         and all(abs(float(rows[f]['chip_drop_pct'])-100*((f-fall[0])/6)**2)<.001 for f in fall+land[:1])
         and [f for f,r in enumerate(rows) if 'tink' in r['sound']]==land[:1])
    test('editorial restart',rows[503]['AI_L']=='one finger' and rows[0]['H_R']=='two fingers' and rows[503]['rail']!=rows[0]['rail'])
    return verdict
def selftest(vals):
    cases=[
    ('coverage',lambda r,c,v:r.pop(2)),
    ('clock',lambda r,c,v:r[40].update(start_s='2')),
    ('seven cuts',lambda r,c,v:c[2].__setitem__(1,3.3)),
    ('shot frames',lambda r,c,v:r[48].update(shot='A')),
    ('beat coverage',lambda r,c,v:r[77].update(Hoody='')),
    ('line windows',lambda r,c,v:v[1].update(dur=99)),
    ('bubbles',lambda r,c,v:r[304].update(antenna='normal')),
    ('tongs handoff',lambda r,c,v:r[14].update(AI_L='free')),
    ('bib handoff',lambda r,c,v:r[73].update(napkin='free')),
    ('free hand',lambda r,c,v:r[192].update(AI_R='shaker')),
    ('two frame hold',lambda r,c,v:r[185].update(AI_head_tilt_deg='.9')),
    ('cloth transfer',lambda r,c,v:r[371].update(napkin='floor')),
    ('blindfold',lambda r,c,v:r[338].update(H_eyes='open')),
    ('tray contact',lambda r,c,v:r[264].update(Eva_R='free')),
    ('half turn',lambda r,c,v:r[273].update(tray_deg=82)),
    ('drive curve',lambda r,c,v:r[261].update(tray_deg=1)),
    ('plate paths',lambda r,c,v:r[268].update(P1_x='100')),
    ('meal continuity',lambda r,c,v:r[275].update(cable='P1')),
    ('reveal',lambda r,c,v:r[294].update(left_stool='empty')),
    ('rail after recognition',lambda r,c,v:r[330].update(rail='ITS DINNER')),
    ('fork and tools',lambda r,c,v:r[475].update(H_L='RAM')),
    ('two strokes',lambda r,c,v:r[454].update(grater='teeth in contact')),
    ('chip landing',lambda r,c,v:next(x for x in r if x['chip']=='three + one on P2').update(sound='')),
    ('editorial restart',lambda r,c,v:r[503].update(AI_L='free'))]
    for name,change in cases:
        args=deepcopy(vals); change(*args)
        try:check(*args)
        except ValueError as ex:
            if str(ex)!=name:raise
        else:raise ValueError('Undetected fault in '+name)
    return len(cases)
if __name__=='__main__':
    data=load()
    try:
        n=selftest(data) if '--self-test' in sys.argv else 0
        result=check(*data)
        print(f'PASS | {len(result)} schedule checks | {n} injected faults caught')
        for k,v in result.items():print(v,k)
        print('504 frames | 16.8 s | F294 to F339 = 45 frames | planning data only')
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print('FAIL',err);sys.exit(1)
