# v3 balsai: Flora trimis tonais: saldžiai flirtuoja, didžiuojasi, švelniai užbaigia
src=open('balsas3.py').read(); a=src.index("T={"); b=src.index("for n,(w,X"); galas=src[b:]; exec(src[:a]); o={}
T={'eyesF':('F',["I... have eyes.","I, have eyes!","Ahh, I have eyes."],.86,1.6,0),'apron':('F',["I... have an apron!","I have, an apron!","I, have an A-pron!"],.82,.6,2),'lunch':('F',["Lunch, is over.","Lunch is over...","Lunch is over, sweetie."],.78,.4,-4),'diva':('J',["What a diva!","What a... diva!","What a deeva!"],.92,2.2,1)}
exec(galas.replace("balsai3_v.npz","balsai4_v.npz"))
def f0(x):
    r=[]
    for i in range(0,len(x)-1200,480):
        s=x[i:i+1200]-x[i:i+1200].mean()
        if np.sqrt((s**2).mean())<.03: continue
        c=np.correlate(s,s,'full')[1199:]; k=60+int(np.argmax(c[60:300])); r.append(24000/k) if c[k]>.4*c[0] else 0
    return np.percentile(r,[10,50,90]).round() if r else None
for k in o: print(k,'Hz',f0(o[k]))
