"""film time <-> story time: the middle is tighter, the theft longer (audit 1 Jan 18:29)"""
SEG=[(2.955,0.,2.955),(1.50,2.955,2.96),(2.02,2.96,4.98),(1.84,5.28,7.12),(.05,7.50,7.55),(.74,7.55,8.62),(.62,8.62,9.24),(4.02,9.60,13.62),(3.14,13.88,17.02),(4.10,17.02,17.74),(1.86,17.74,19.60),(4.45,19.90,24.35)]
OUT_=.30; LEN=sum(s[0] for s in SEG)
def story(T):
    for d,a,b in SEG:
        if T<d-1e-7: return a+(b-a)*T/d
        T-=d
    return SEG[-1][2]+T
def film(t):
    T=0.
    for d,a,b in SEG:
        if t<a: return T
        if t<b: return T+d*(t-a)/(b-a)
        T+=d
    return T+(t-SEG[-1][2])
