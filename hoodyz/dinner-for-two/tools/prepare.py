from pathlib import Path as P
import csv,json
def load(path,sep=','):
    with open(path,encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f,delimiter=sep))
def save(path,items,sep=','):
    with open(path,'w',encoding='utf8',newline='')as f:
        wr=csv.DictWriter(f,fieldnames=list(items[0]),delimiter=sep);wr.writeheader();wr.writerows(items)
beats=load('data/beats.tsv','\t')
poses=[
('Count both places','Two close fingers move down toward the two empty plates. The other hand lifts the tongs out of the pan.','Look at the handle. Start the reach on the near side of the bowl.','Meet his eyes. Lift the left hand toward the scarf.','Two distinct fingertips below his face. No offering of the tool.'),
('Choose Eva','Extend the index above the lowered head of the robot. Look across to Eva.','Dip under the gesture. Reach across the island with an open palm.','Nod with a smile and touch the upper chest.','The host points at Eva and she answers. The metal handle is still his.'),
('Catch the handle','Do not let go of the hinge. Keep pointing.','Close fingers on the lower handle, then initiate the tug.','Relax the smile and look down.','Two simultaneous grips with 76 px between wrist anchors, F012 through F014.'),
('Snatch the tongs','F015 open palm. F016–017 try to catch the missing tool. Close on air by F018. Recover.','Snap right and upward. First click F015. Keep the utensil in one grip.','Hold a moment then lower the hand.','A flash of surprise, then an empty fist. No white eye discs.'),
('Count himself in','Turn the right thumb toward the chest. Nod, then settle back to a smile.','Second click at F024. Ease over the pan.','Return to the host. Finish lowering the hand.','Nine frames for the self-point. Match the retained picture at F031.')]
for b,vals in zip(beats,poses):
    for k,v in zip(('action','Hoody','AI','Eva','check'),vals):b[k]=v
save('data/beats.tsv',beats,'\t')
for path in ('data/frames.csv','assets/blocking.csv'):
    frames=load(path)
    for i,r in enumerate(frames[:31]):
        b=beats[int(r['beat'])-1]
        for k in ('action','Hoody','AI','Eva','check'):r[k]=b[k]
        r['Eva_L']='hand at scarf' if 8<=i<=17 else 'raise hand' if 3<=i<=7 else 'lower hand' if 18<=i<=25 else 'free'
        r['Eva_eyes']='closed smile' if 8<=i<=11 else 'tongs' if 12<=i<=20 else 'Hoody'
        r['H_eyes']='empty grip' if 15<=i<=21 else 'Eva'
        r['visor']='open' if i<9 else 'focus' if i<15 else 'happy' if i<23 else 'focus'
        if 5<=i<=11:r['AI_L']='reach tongs'
        if 15<=i<=21:r['H_L']='open hand' if i<=16 else 'closing' if i==17 else 'empty fist'
    save(path,frames)
d=json.loads(P('data/directions.json').read_text(encoding='utf-8'));d['shots'][0][5:]=['Hoody counts both covers and points to Eva. She nods. MY AI grabs the tongs while he looks away.','Check open fingers, shared handle, release, empty fist and self-point. No early USB.','Who starts the transfer? Who did the host count in?']
P('data/directions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')

d=json.loads(P('data/directions.json').read_text(encoding='utf-8'))
frames=load('data/frames.csv')
for name in ['H_R','H_L','AI_L','Eva_L','visor','H_eyes','Eva_eyes']:
    if name not in d['tracks']:continue
    d['tracks'][name]=[[i,r[name]]for i,r in enumerate(frames)if not i or r[name]!=frames[i-1][name]]
P('data/directions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
