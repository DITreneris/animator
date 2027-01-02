import os; H=os.path.dirname(os.path.abspath(__file__))+'/'
import re
s=open(H+'balsas3.py').read().split("J={'today'")[0]; exec(s)
def emo(a,st,vib=.5,trem=.22,f=8.5,sat=2.2,kyla=0.):                 # panika: aukščiau, dreba nuo kratymo, kyla į galą, prisotinta
    a=B.ps(a,st); n=len(a); t=np.arange(n)/SR
    r=2**((vib*np.sin(2*np.pi*f*t)+kyla*(t/t[-1]))/12); p=np.cumsum(r); p=p/p[-1]*(n-1)*1.; a=np.interp(np.linspace(0,n-1,n),np.arange(n),np.interp(p,np.arange(n),a)); a=a*(1-trem*(.5+.5*np.sin(2*np.pi*f*t+1)))
    a=np.tanh(a/np.abs(a).max()*sat); return (a/np.sqrt((a**2).mean())*.13).astype('float32')
J={'dont':(["I don't understand!","I don't, understand!","I don't understand it!"][:2],(1.0,.9),(2.6,4.)),'going':(["What's going on?!","What is going on?!","What's, going on?!"],(1.0,.88),(3.,4.5)),'one7':(["One! One out of five!"],(1.,.92),(2.8,)),'aah':(["Aaah!","Waaah!"],(.8,),(3.5,))}
o={}
for n,(T,S,P) in J.items():
    i=0
    for x in T:
        for sp in S:
            for st in P:
                a=emo(B.line(x,VJ,sp),st,kyla=1.2 if n in('dont','going') else 0); o[f'{n}#{i}']=a; print(n,i,x,sp,st,round(len(a)/SR,2),'|',asr(a)); i+=1
np.savez(H+'balsai7.npz',**o)
