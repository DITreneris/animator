"""Going Up, the third patch (2 Jan 2027), on top of pataisymai_2b.py (v7); no older file is touched. The same commands:
   . /tmp/cv/env.sh; OW=540 python3 pataisymai_2c.py OUT.mkv a-b | python3 pataisymai_2c.py SHEET.png t,t,t          (SKIP=31 leaves block 31 out)"""
import sys; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_2")
P2B="/home/claude/ag/heist/serijos/patikra_2/pataisymai_2b.py"; _s=open(P2B).read(); _s=_s[:_s.rindex("exec(compile(T,F")]; exec(compile(_s,P2B,"exec"))
# 31. Mr. Vale's cup: the white one of One Sip, the same drawing (valeD 14, with its coffee), his head as big and in the same place as before; the cream cup is gone          9.13-9.73 s
VD='''@S.once
def vale_white():
    src=open("/home/claude/ag/heist/serijos/s3/v3/os3c_scena.py").read(); ns=dict(cv2=cv2,np=np,cairo=cairo,A="/home/claude/ag/heist/"); i=src.index("KAVA={"); j=src.index("def vale(sheet,n):"); k=src.index("@once",j)
    exec(src[i:src.index("\\n@once",i) if "\\n@once" in src[i:j] else j],ns); exec(src[j:k],ns); p=ns["vale"]("D",14)[0]; return cv2.resize(p,None,fx=1.222,fy=1.222,interpolation=cv2.INTER_CUBIC).clip(0,255)
'''
block(31,('@S.once\ndef valep(n):',VD+'@S.once\ndef valep(n):'),('    b=NE.vale_wave(); x0,y0,x1,y1=box(b); p=flat(PK+n+".png").copy()','    if n=="vale_puodelis": return vale_white()\n    b=NE.vale_wave(); x0,y0,x1,y1=box(b); p=flat(PK+n+".png").copy()'))
# 32. the handshake: Cain has the same big wig as before and after it, whole, in every picture (perukas.py)          12.47-14.33 s
block(32,('def hs(n): return rgba(ME+"rankos/k_%03d.png"%n)','def hs(n,cut=None): import perukas; return perukas.wigged(n,cut)'),('    p=hs(n); q=p\n    if half: q=p.copy(); q[:,490:]=0','    q=hs(n,490 if half else None)'))
exec(compile(T,F,"exec"),{"__name__":"__main__","__file__":F})
