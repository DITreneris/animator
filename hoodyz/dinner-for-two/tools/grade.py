from pathlib import Path as P
from math import dist
import csv, subprocess, hashlib, io, json,sys,base64,re
from score import score
sys.path.insert(0,str(P(__file__).resolve().parent.parent))
from version import V,CHANGED,BASELINE
def write(name,table):
    with open(name,'w',encoding='utf-8-sig',newline='')as f:csv.writer(f,lineterminator='\n').writerows(table)
def rows(name):return list(csv.DictReader(open(name,encoding='utf-8-sig')))
A=P('evals/first_C.txt').read_text(encoding='utf-8');B=P('evals/first_D.txt').read_text(encoding='utf-8')
# These are pre-detail spontaneous accounts. Reader slots A,B denote the two NEW reports, C,D.
q=[
('missed','Two people are having a candlelit dinner with a little robot that’s serving them.',
 'A guy is showing a little robot how to serve dinner for two.',
 'Abu atpažino vakarienę dviem. C matė aptarnavimą, D matė pamokymą. Nė vienas neįvardijo skaičiavimo gesto.'),
('read','The woman gets a plate of red USB cable.',
 'It takes the tongs, gives him spaghetti and proudly serves the girl a coiled red USB cable.',
 'Abu teisingai nurodė Evos porciją. Tik D įvardijo patį žnyplių paėmimą.'),
('read','The guy gets mad and takes a swing at the robot, which ducks, holds him back and keeps seasoning the cables with computer parts. It flips his bib up over his face.',
 'He gets mad and takes a swing at it. It ducks, holds him back with one hand and keeps seasoning the cable with the other. Then it flips his bib over his face.',
 'Abu suprato, kad aptarnavimas tęsiasi per peštynes, o servetėlė uždengia akis.'),
('read','While he can’t see, she spins the plates around and helps herself to his pasta.','While he’s blind the girl spins the plates around and takes the real spaghetti.',
 'Abu įvardijo Evos veiksmą, kol ME nemato. Nauja pora patvirtinta tolesniais sakiniais. Tikslios roboto nusileidimo akimirkos neįvardijo.'),
('read','Now the robot’s got his seat, twirling the cable and asking for a little something extra, and the guy’s become their waiter, grating a stick of RAM like Parmesan.',
 'Now she and the robot are having dinner together and he’s their deadpan waiter, grating a stick of RAM like Parmesan onto the robot’s cable.',
 'Abu apibūdino ME kaip padavėją ir įvardijo RAM bei parmezano pokštą.')]
for _,a,b,c in q:assert a in A and b in B
r=rows('evals/silent-key.csv')
write('evals/results.csv',[['id','A','A_quote','B','B_quote']]+[[n,k,a,k,b] for n,(k,a,b,_)in enumerate(q,1)])
write('evals/evidence.csv',[['id','span','intent','C','C_quote','D','D_quote','assessment_Lt']]+[[n,v['range'],v['intent'],k,a,k,b,c]for n,((k,a,b,c),v)in enumerate(zip(q,r),1)])
raw=rows('evals/results.csv')
assert score(raw)==([4,4],['1'])
assert score([raw[0],dict(raw[1],A='missed'),*raw[2:]])[0]==[3,4]
try:score(rows('evals/people-blank.csv'))
except ValueError:pass
else:raise AssertionError('Should reject empty viewer forms')
P('qa/score.log').write_text(subprocess.check_output([sys.executable,'tools/score.py','evals/results.csv'],text=True,encoding='utf-8')+'Test slots A = C, B = D. Only first accounts available. Both omitted the counting gesture. Extra opening criterion not met. 10/10 quotes match those accounts. Negative controls OK.\n',encoding='utf-8')
print(P('qa/score.log').read_text(encoding='utf-8'))
D=[json.loads(line) for line in open('qa/drawing.jsonl',encoding='utf-8')]
T=[json.loads(line)for line in open('review/trace.jsonl',encoding='utf-8')]
assert len(D)==len(T)==len(BASELINE)==504
assert [i for i in range(504) if BASELINE[i]!=D[i]['sha256']]==CHANGED
assert [i for i in range(504)if D[i]['sha256']!=T[i]['hash']]==[]
assert all(p['max_overreach_px']<=.001 and p['tail_error']<.01 and p['min_text_margin']>30 for p in T)
assert [i for i,t in enumerate(T) if t['eyes_hidden']]==list(range(236,339))
assert [i for i,t in enumerate(T) if t['seated']]==list(range(294,504))
assert all(max(p['errors_px'].values(),default=0)<=3 for p in T)
assert [f for f,t in enumerate(T) if {'tongs_HL','tongs_AL'}<=set(t['errors_px'])]==[12,13,14]
assert [f for f,t in enumerate(T)if 'tongs_HL' in t['errors_px']]==list(range(15))
assert [f for f,t in enumerate(T)if 'tongs_AL' in t['errors_px']]==list(range(12,158))
assert [int(r['frame'])for r in rows('audio/cues.csv')if 'tongs click' in r['cue'].lower()]==[15,24]
controls=[['frame','seconds','screen_gesture','holder','wrist_HL_x','wrist_HL_y','wrist_AL_x','wrist_AL_y','hinge_x','hinge_y','distance_HL_hinge_px','contact_error_px','H_face','E_face','visor']]
for i,p in enumerate(D[:31]):
    hand=p['j']['H.L'][2];grip=p['j']['A.L'][2];hinge=p['tong_origin']
    controls.append([i,round(i/30,4),p['gesture'], p['owners']['tongs'],*[round(z,3)for z in (*hand,*grip,*hinge)],round(dist(hand,hinge),3),max(T[i]['errors_px'].values()),p['hexpr'],p['eexpr'],p['mode']])
write('qa/opening.csv',controls)
assert max(r[10]for r in controls[1:16])<.001 and min(r[10]for r in controls[16:19])>90
# The comparison and decoded-difference files come from tools/compare*.py, which need the G3b masters.
G3B=P('baseline/Dinner_for_Two_G3b.mp4').is_file() and P('baseline/Dinner_for_Two_G3b_clean.mp4').is_file()
if G3B:
    split=rows('qa/comparison-frames.csv')
    assert [int(r['source_each_version'])for r in split]==list(range(48))+[n for n in range(36)for _ in range(4)]+list(range(48))
else:print('SKIP qa/comparison-frames.csv and qa/decoded-*.csv | made by tools/compare*.py, which need the G3b masters in baseline/')
assert len(rows('qa/contacts.csv'))==1778
for name in ['main','clean']:
    media=json.loads(P('qa/'+name+'-media.json').read_text(encoding='utf-8'))
    assert hashlib.sha256(P(media['file']).read_bytes()).hexdigest()==media['sha256']
    assert media['cfr_pts_checked']==504
    if G3B:assert len(rows('qa/decoded-'+name+'.csv'))==504
inspected=[]
for file in ('review/02_Perziura.html','review/Dinner_for_Two_G4_1.html'):
    if not P(file).is_file():
        print('SKIP',file,'| pack_inspector.py needs baseline/Dinner_for_Two_G3b.mp4');continue
    code=P(file).read_text(encoding='utf-8')
    ids=re.findall(' id="([^"]+)"',code)
    assert len(ids)==len(set(ids))
    assert not re.search(r'(?:src|href)="https?:',code)
    if 'Perziura' in file:
        data=base64.b64decode(code.split('data:video/mp4;base64,')[1].split('"')[0],validate=True)
        s=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json','-i','-'],input=data))['streams']
        assert len(s)==1 and s[0]['nb_frames']=='504' and s[0]['width']==540
    else:
        assert code.count('data:image/webp;base64,')==535
        assert code.count('data:audio/mpeg;base64,')==1
    inspected.append(P(file).stem)
print('Validated both MP4s,',' and '.join(inspected) or 'no HTML pages','| all 31 edited opening poses | 1778 contacts |',
      504-len(CHANGED),'frames unchanged from',V['baseline'],'|','240 G3b sync pairs' if G3B else 'G3b comparison skipped')
print('F015–017 distances from empty grip to hinge in master pixels:',[r[10] for r in controls[16:19]])
