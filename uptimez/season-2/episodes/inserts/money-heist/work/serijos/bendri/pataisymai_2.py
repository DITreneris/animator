"""Going Up with the continuity fixes of jungtys.md, tried and seen; s2/film.py itself is not touched. The same commands as film.py:
   . /tmp/cv/env.sh; OW=540 python3 pataisymai_2.py OUT.mkv a-b | python3 pataisymai_2.py SHEET.png t,t,t
SILL: the window sills of films 3, 4 and 5. For good: the lines go into s2/film.py right after  _d=cv2.imread(ME+"ieina/001.png")...  and only under __main__ as here, because s4/gd_v2.py imports
film.py and shares its plate (film 4 draws its own sills, one of them broken). Pam's sill stays thin: it is thin in films 3, 4 and 5 too.   0.0-0.3, 22.4-23.0, 27.3-27.6 s
MUG: Mr. Vale's cream cup had been cut out together with the cream background, the wall was seen through it; the same drawing gives its own cup back. For good: the line goes into valep(), before
its return.   9.1-9.7 s"""
F="/home/claude/ag/heist/serijos/s2/film.py"
SILL='''if __name__=="__main__":
    def _sill(c,y): c.rectangle(122,y,86,17); fill(c,(.55,.63,.78),5); c.rectangle(126,y+11,78,4); c.set_source_rgb(.38,.45,.60); c.fill()
    for _j in (1,2,3,4): PL[:]=_paint(PL.copy(),lambda c:_sill(c,b_(_j)-16))'''
MUG='''    if n=="vale_puodelis": q=cv2.imread(PK+n+".png")[362:466,264:356,:3].astype(np.float32); p[362:466,264:356]=np.dstack([q,np.ones(q.shape[:2],np.float32)])'''
L=open(F).read().split("\n")
def after(start,new,first=0):
    i=[n for n,l in enumerate(L) if n>=first and l.startswith(start)]; assert i,"s2/film.py has changed: "+start; L.insert(i[0]+1,new); return i[0]
after('_d=cv2.imread(ME+"ieina/001.png")',SILL); after('    if n!="vale_zemyn_telefonas": p[:75,:110]=0',MUG,next(n for n,l in enumerate(L) if l.startswith("def valep(n)")))
import os
if os.environ.get("MUTE"): L.insert(next(n for n,l in enumerate(L) if l.startswith('if __name__=="__main__":') and n>300),"LINES[:]=[]")          # for cold viewers: no bubbles
exec(compile("\n".join(L),F,"exec"),{"__name__":"__main__","__file__":F})
