"""Adjudicate two independent cold readings. Human reviewer codes each observation."""
import csv,sys
from pathlib import Path
def score(rows):
    if len(rows)!=5 or [str(i) for i in range(1,6)]!=[r['id'] for r in rows]:raise ValueError('expected beats 1 to 5')
    out=[];shared=[]
    for person in ('A','B'):
        for r in rows:
            if r[person] not in ('read','misread','missed') or not r[person+'_quote'].strip():raise ValueError('missing evidence or rating for '+person+' beat '+r['id'])
        out.append(sum(r[person]=='read' for r in rows))
    for r in rows:
        if r['A']!='read' and r['B']!='read':shared.append(r['id'])
    return out,shared
if __name__=='__main__':
    if len(sys.argv)!=2:sys.exit('Usage: python3 tools/score.py results.csv')
    try:
        with Path(sys.argv[1]).open(newline='',encoding='utf-8-sig') as file:points,shared=score(list(csv.DictReader(file)))
    except (OSError,ValueError,KeyError) as err:sys.exit('PENDING | '+str(err))
    print('G4 raw scores',points,'of 5. Inspect shared misses',shared)
    if min(points)<4:sys.exit('FAIL | restage the unclear action')
    print('PASS | numerical threshold only. Review common misreads and gather sound-on reactions separately.')
