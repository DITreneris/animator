"""Going Down v8: garsas pagal gd8_film.py laikus; įrankiai – patikra_4/v7/gd7_garsas.py. 0 kreditų.   . /tmp/cv/env.sh; python3 gd8_garsas.py OUT.wav"""
import sys,re; HQ="/home/claude/ag/heist/serijos/patikra_4/"; s=open(HQ+"v7/gd7_garsas.py").read(); m=re.search(r"^N=(dict\(.*\))$",open(HQ+"v6/gd6_film.py").read(),re.M).group(1); N8=eval(m); N8.update(eval("dict("+re.search(r"^N\.update\((.*)\)$",open(HQ+"v8/gd8_film.py").read(),re.M).group(1)+")"))
def R(x,*L):
    for a,b in L: assert a in x,a; x=x.replace(a,b)
    return x
i=s.index("N_=eval("); i2=s.index("; src=open(",i); s=s[:i]+"N_=N8"+s[i2:]
a=s.index("# 5. televizorius"); b=s.index('o=T["otto"]-12.56')
TV='''# 5. televizorius: mojuoja, ekranas, langas, pultelis; spragt – tamsu ir jis krinta
v=T["tv"]; q=tt(1.62); tv=pk(bp(nz(1.62),350,2400)*(.55+.45*np.sin(2*np.pi*3.7*q))*(.6+.4*np.sin(2*np.pi*1.3*q))); e_=np.interp(q,[0,T["tvb"]-v,T["tvb"]-v+.02,T["look"]-v,T["look"]-v+.02,T["rem"]-v,T["rem"]-v+.02,T["click"]-v-.005,T["click"]-v,1.62],[.35,.35,1,1,.35,.35,1,1,0,0]); add(fx,v,tv*e_,.085)
add(fx,v+.10,pk(bp(nz(.10),300,1600)*np.exp(-tt(.10)*35)),.10); add(fx,T["look"]+.06,creak(.14,120),.10); add(fx,T["rem"]+.08,cloth(),.08)
add(hx,T["click"],pk(np.r_[bp(nz(.012),1500,7000),np.zeros(int(.02*S)),bp(nz(.014),700,4500)]),.80); add(hx,T["click"]+.03,pk(np.sin(2*np.pi*np.cumsum(2400*np.exp(-tt(.22)*13)+70)/S)*np.exp(-tt(.22)*10)),.22)
add(fx,T["drop"]+.02,fallw(.34,1400,460),.10); add(fx,T["drop"]+.02,whoosh(.35,300,2200),.33); add(hx,T["otto"],thud(100),.46); add(fx,T["otto"]+.02,light(),.14)
'''
s=s[:a]+TV+s[b:]
s=R(s,('(w,T["slip"]-.02)','(T["look"]+9,T["look"]+9.1)'),('q_=15.98','q_=T["push"]+.61'),('for a,b_ in ((g+.12,T["let"])','for a,b_ in ((T["krato"]-.02,T["let"])'),('(k+.45,r)','(k+.50,r)'))
s=s.replace('add(hx,h+.367,thud(72),.50); add(fx,h+.375,clank(),.22); add(fx,h+.40,spring(.34,110),.10)','add(fx,h+.25,creak(.22,88),.16); add(hx,h+.44,thud(90),.20); add(fx,h+.46,cloth(),.14)')
s=R(s,("exec(j[j.index(\"def lufs(a):\"):])","exec(j[j.index(\"def lufs(a):\"):].replace(\"(-16-I)\",\"(-15.2-I)\"))")); sys.argv=["x",sys.argv[1]]; exec(s)
