"""film time <-> story time of Going Up v9: about 4 s shorter than v8 (the stops of the lift, the door, the empty tails)"""
SEG=[(1.40,0.,1.40),(1.335,1.62,2.955),(1.10,2.955,2.96),(.40,2.96,3.36),(.72,3.64,4.36),(.40,4.58,4.98),(.60,5.36,5.96),(.96,6.16,7.12),(.05,7.50,7.55),(.62,7.55,8.62),(.46,8.62,9.08),(2.80,9.60,12.40),(.42,12.40,12.60),(1.02,12.60,13.62),(.34,13.88,14.22),(2.62,14.40,17.02),(3.80,17.02,17.74),(1.62,17.74,19.36),(2.65,20.10,22.75)]
OUT_=.385; TH=3.80; LEN=sum(s[0] for s in SEG)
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
