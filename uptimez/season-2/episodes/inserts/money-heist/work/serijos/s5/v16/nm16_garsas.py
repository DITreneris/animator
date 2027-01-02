"""Not Mine: the sound: the bought sounds (../../../garsai) and our own synths. To swap Mustard's voice put garsai/mustard_who.wav and garsai/mustard_whose.wav there and run again: bash daryk.sh garsas OUT.mp4   . /tmp/cv/env.sh; python3 nm_garsas.py OUT.wav   (loudness: two passes, -16 LUFS, limited to -1.5 dBTP)"""
import os,sys,subprocess,re,json,glob; OUT0=sys.argv[1]; J_=json.load(open("/tmp/nm16/t/laikai_%s.json"%("B" if os.environ.get("PAB")=="B" else "A"))); TN=J_["T"]; LENF=J_['N']/30.; B_=os.environ.get('PAB')=='B'; V15='/home/claude/ag/heist/serijos/s5/v15/balsai/'
src=open("/home/claude/ag/heist/serijos/s2/garsas.py").read().split("# the bag")[0]; src=src.replace("import laikas as LK; FT=LK.film;","FT=lambda t:t;").replace("int((LK.LEN+LK.OUT_)*S)","int(%.3f*S)"%LENF); exec(src.split('"""',2)[2].replace("os.path.abspath(__file__)","'/home/claude/ag/heist/serijos/s5/v10/nm_garsas.py'"))
H="/home/claude/ag/heist/serijos/s5/v10/balsai/"; MUS=.040; import math
beep=lambda f,d=.05:np.sin(2*np.pi*f*tt(d))*np.hanning(len(tt(d)))
wipe=lambda d=.16,g0=900:pk(bp(nz(d),g0,4200)*np.sin(np.pi*tt(d)/d)**2)
def shot_(): d=.9; q=tt(d); return pk(1.2*pk(bp(nz(d),60,9000)*np.exp(-q*26))+.9*np.sin(2*np.pi*(150*np.exp(-q*16)+44)*q)*np.exp(-q*11)+.35*pk(bp(nz(d),200,1800))*np.exp(-q*6))
def zap(d): q=tt(d); return pk(bp(nz(d)*(rng.random(len(q))>.55)*(.4+.6*(np.sin(2*np.pi*50*q)>0)),1800,9500))*np.exp(-q*5)
plip=lambda f=520:(lambda q:np.sin(2*np.pi*(f+1500*q)*q)*np.exp(-q*34))(tt(.14))
splat=lambda:pk(bp(nz(.24),260,3600)*np.exp(-tt(.24)*20))+.5*np.r_[plip(300),np.zeros(int(.24*S)-int(.14*S))]
def fallw(d,f0=1500,f1=420): q=tt(d); f=f0*(f1/f0)**(q/d); return np.sin(2*np.pi*np.cumsum(f)/S)*np.sin(np.pi*np.minimum(1,q/d))**.4
creak=lambda d,f:(lambda z_:pk(bp(sg.sawtooth(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*2.3*z_)))/S)*(.5+.5*np.sin(2*np.pi*19*z_))**3,250,2600)*np.sin(np.pi*z_/d)))(tt(d))
# every sound of the last film keeps its place inside its own shot; the shots have moved
TO=dict(ask=0.,me=1.40,vale=2.40,son=3.68,shot=4.68,pam=6.06+.5667,drop=7.62,close=8.46,lens=9.56,suz=10.94,cain=12.18,run=13.42,reach=14.28,hole=15.30,lion=16.16,club=17.70)
def warp(t): k=[q for q in TO if t>=TO[q]-1e-6][-1]; return TN[k]+t-TO[k]
add0=add; hx=np.zeros(len(fx))
def add(ch,t,a,g_): return add0(ch,warp(t),a,g_)
GA="/home/claude/ag/heist/garsai/"; raw=lambda n,a=0.,b=99.:(lambda x:x[int(a*S):int(b*S)].copy())(sf.read(GA+n+".wav")[0]); gr=lambda n,a=0.,b=99.:pk(raw(n,a,b))
def fade(x,i=.004,o=.03): n=int(i*S); x=x.copy(); x[:n]*=np.linspace(0,1,n); n=int(o*S); x[-n:]*=np.linspace(1,0,n); return x
_sp="/tmp/nm16/t/splash.wav"; subprocess.run("git -C /home/claude/animator show c03e66c1:uptimez/season-2/fx/terrace/wine-splash.mp3 | ffmpeg -v error -y -i - -ac 1 -ar 48000 "+_sp,shell=True,check=True); SPL=pk(sf.read(_sp)[0])          # the repo's own splash; it hits at .28 s
# her alarm until the shot; his cloth
for i in range(23):
    t=i*.24
    if t<TN["vale"] or TN["shot"]<=t<J_["TS"]-.06: add0(fx,t,beep(1180 if i%2 else 940,.13),.030)
for t in (.04,1.12,1.50,1.78,2.08,4.72): add(fx,t,wipe(),.11); add(fx,t+.20,wipe(.14,1300),.07)
add(fx,.34,whoosh(.30,500,2400),.08)                                                             # he lifts the cloth
add(fx,1.13,pk(bp(nz(.10),200,1400)*np.exp(-tt(.10)*40)),.14); add(fx,1.50,whoosh(.14),.14)
# Vale's click; the son
add(fx,3.00,pk(ring(((1500,.6),(2700,.4)),.05,90)),.44); add(fx,3.02,thud(160),.12); add(fx,3.77,pk(ring(((1500,.6),(2700,.4)),.05,90)),.16)
for i,t in enumerate((3.84,3.96,4.12,4.26,4.42,4.56)): add(fx,t,np.sign(beep((660,880,740,990,660,1100)[i],.06))*.5,.022)
# the cloth slips off; the shot
add(fx,4.90,wipe(.22,1100),.16)
TS_=J_["TS"]; add0(fx,TS_,shot_(),.62); add0(fx,TS_,fade(gr("G12_suvis",0,.5)),.50); add0(fx,TS_+.066,fade(gr("G13_lempa",.155,.85),.001,.06),.34)      # the bought shot over ours; the lamp bursts when the post is hit
add(fx,5.57,pk(ring(((1500,.6),(2700,.4)),.05,90)),.22); add(fx,5.62,whoosh(.20,500,2600),.14); add(fx,5.89,pk(bp(nz(.06),200,1500)*np.exp(-tt(.06)*50)),.16)
# Pam: the same shot again from below, the coffee
add(fx,7.00,pk(shot_()),.30); add(fx,7.10,whoosh(.26,500,3000),.22); add(fx,7.09,fade(SPL[int(.27*S):int(.46*S)],.002,.08),.16); add(fx,7.62,fallw(.50,1500,420),.08); add(fx,7.62,whoosh(.48,250,1900),.16)
add(fx,8.12,fade(SPL[int(.27*S):int(1.0*S)],.001,.2),.62); add(fx,8.13,thud(120),.20); add(fx,8.20,creak(.14,110),.07); add(fx,8.24,whoosh(.14,300,1500),.10)
add(fx,8.52,pk(bp(nz(.40),300,1500)*np.sin(np.pi*tt(.40)/.40)),.07); add(fx,8.96,pk(bp(nz(.36),1800,8000)*(.3+.7*rng.random(int(.36*S)))*np.sin(np.pi*tt(.36)/.36)),.20)
# the lens, one hand; Suzan; Cain
add(fx,9.66,whoosh(.20,400,2000),.14); add(fx,9.84,pk(ring(((2100,.5),(3150,.3)),.2,24)),.08); add(fx,10.16,whoosh(.18,350,2000),.16); add(fx,10.30,step(),.14)
add(fx,11.38,whoosh(.10,500,2600),.10); add(fx,11.53,whoosh(.14,500,3000),.22); add(fx,11.91,light(),.36)
add(fx,12.18,creak(.20,110),.10); add(fx,12.62,(lambda q:np.sin(2*np.pi*(260+1100*q/.16)*q)*np.exp(-q*9))(tt(.16)),.26); add(fx,13.08,thud(150),.20); add(fx,13.26,thud(190),.10); pass                                          # his light stays on: he runs out of a lit room
# he runs out of his room; the stairs are only heard, faster and louder, into the next picture; the ground window
RN=TN["run"]; P_=TN["reach"]
for u in (.07,.16,.25): add0(fx,RN+u,step(),.30)
add0(fx,RN+.06,whoosh(.20,400,2200),.16)
for k,u in enumerate((-.03,.03,.085,.14,.19,.235)): add0(fx,P_+u,step(),.30+.04*k); add0(fx,P_+u,thud(150-8*k),.10+.02*k)
add0(fx,P_,light(),.30)
# he peeks, reaches, leans too far; the fall; the bang
H_,L_,P_=J_["hit"],J_["lean"],TN["reach"]; S2_=J_["second"]
add0(fx,P_+.26,creak(.12,210),.08); add0(fx,P_+.54,whoosh(.16,500,2600),.24); add0(fx,L_+.04,whoosh(.16,300,1500),.16); add0(fx,L_+.10,creak(.12,170),.08); add0(fx,L_+.134,pk(bp(nz(.05),500,3800))*np.exp(-tt(.05)*60),.26)
SC=J_['fall']-.02; add0(vo,SC,fade(gr("cain_krinta",.01,.01+H_-.012-SC),.006,.012),.62)                      # after the three pictures of nothing; the bang cuts it
add0(fx,J_["fall"]+.07,whoosh(H_-J_["fall"]-.07,250,2200),.16)
add0(hx,H_-.07,gr("G1_bang"),1.); add0(hx,H_,thud(46),.55); add0(fx,H_+.10,fade(gr("G2_spyruokles",.05,.80),.01,.1),.30)
add0(fx,H_+.07,pk(bp(nz(.12),1500,8000)*(.3+.7*rng.random(int(.12*S))))*np.sin(np.pi*tt(.12)/.12),.14); add0(fx,H_+.30,fade(gr("G18_krepsys",0,.5)),.26)
flop=pk(bp(nz(.13),120,1100)*np.exp(-tt(.13)*30)+.5*np.sin(2*np.pi*150*tt(.13))*np.exp(-tt(.13)*36)); add0(fx,S2_+.01,flop,.24)
add0(vo,J_["limp"]-.02,fade(gr("cain_uf")),.34); LV=J_["live"]; add0(fx,LV,beep(1568,.07),.20); add0(fx,LV+.09,beep(2093,.09),.20); add0(fx,J_["smile"],pk(bp(nz(.10),600,2600))*np.exp(-tt(.10)*36),.14); add0(fx,J_["smile"]-.07,creak(.12,130),.05); add0(fx,TN["hole"]+.10,pk(ring(((2100,.5),(3150,.3)),.2,24)),.07)
# the sticker, then nothing at all
add0(fx,TN['lion']+.10,pk(bp(nz(.20),1500,8000)*(.3+.7*rng.random(int(.20*S)))*np.sin(np.pi*tt(.20)/.20)),.24); add0(fx,TN['lion']+.24,whoosh(.26,900,5000),.10)
# cards, his chair, the sign
for t in (17.76,17.90,18.03): add(fx,t,wipe(.10,1500),.11)
add(fx,18.68,wipe(.10,1500),.16); add(fx,18.90,pk(bp(nz(.07),500,4000)*np.exp(-tt(.07)*55)),.34); 
_cl=lambda f=2600,d=.05:(np.sin(2*np.pi*f*tt(d))*.5+np.sin(2*np.pi*f*1.53*tt(d))*.3+rng.normal(size=int(d*S))*.35)*np.exp(-tt(d)*140); _r=ring(((540,.5),(910,.3)),.4,12); _k=(np.sin(2*np.pi*420*tt(.16))*.7+np.sin(2*np.pi*1180*tt(.16))*.4)*np.exp(-tt(.16)*45); _k[:int(.05*S)]+=_cl(1700)[:int(.05*S)]
klak=np.r_[_k*.55,np.zeros(len(_r)-len(_k))]+_r*.16; klak=pk(klak)                                    # film 1's own sound of the sign (ep1/film_v13.py, clack + ring)
DF=J_['flip']-TN['club']-1.92
add(fx,19.62+DF,whoosh(.34,400,2200),.16)
for u,g_ in ((-.23,1.),(-.16,1.),(-.07,.9)): add(fx,19.98+DF+u-.05,whoosh(.10),.10*g_)
add(fx,19.98+DF,klak,.80)
chipk=lambda a:pk(ring(((2350,.7),(3600,.5),(5200,.3)),.10,55)+.5*pk(bp(nz(.10),1500,7000))*np.exp(-tt(.10)*90))*a
add(fx,18.92,chipk(1.),.09); add(fx,21.18,wipe(.12,2000),.10); add(fx,21.47,chipk(1.),.34); add(fx,21.61,chipk(1.),.12)
MUST={n:(GA+"mustard_%s.wav"%n if os.path.exists(GA+"mustard_%s.wav"%n) else H+n+".wav") for n in ("who","whose")}                    # Mr. Mustard's two lines: swapped by putting the files there
# the new moves: the son goes under his sill; the cards are taken up again and sorted
add0(fx,4.25,whoosh(.28,300,1700),.13); add0(fx,4.50,thud(130),.14); CL=TN["club"]
for u,g_ in ((3.70,.12),(3.79,.12),(3.86,.14),(4.00,.08),(4.07,.08),(4.17,.08)): add0(fx,CL+u,wipe(.07,1600),g_)
V=(("who",.04,1.,MUST["who"]),("me",1.48,1.,GA+"filipe_1.wav"),("vale",3.08,.95,H+"vale.wav"),("son",3.72,.95,GA+"sunus_1.wav"),("whose",9.62,1.,V15+"whose.wav"),("suzan",11.08,.95,H+"suzan.wav"),("cain",12.48,1.,H+"cain.wav"),("open",17.70+J_["line"]-TN["club"],1.,V15+"mine.wav" if B_ else H+"open.wav"))
for n,t,g,p_ in V: a=rd(p_); a=a*.20/np.sqrt((a[np.abs(a)>.03]**2).mean()); add(vo,t,np.tanh(a*1.15),g); print(n,os.path.basename(p_),"%.2f -> %.2f (%.2f s)"%(warp(t),warp(t)+len(a)/S,len(a)/S))
# the gag: two notes up after "Me.", the low wrong one on Vale's switch; all three, slowly, when his eyes go to the lion
gg_=np.zeros(len(fx)); add0(gg_,TN["me"]+.50,gr("motyvas_12"),.30); add0(gg_,TN["vale"]+.60-.055,fade(gr("motyvas_3"),.004,.4),.20); add0(gg_,TN["club"]+.44-.02,gr("motyvas_visas"),.20)
POPS={int(k):v for p in sorted(glob.glob(sys.argv[2] if len(sys.argv)>2 else '/tmp/nm16/j/*.json')) for k,v in json.load(open(p)).items()}
for f_,w in sorted(POPS.items()): add0(fx,f_/30.,pop(),.09); print('pop %.3f %s'%(f_/30.,w))        # on the bubble's own first frame
# the theme: bars of 2 s; each piece stops on a bar's first beat, exactly on its joke; from the bang to the casino no music at all
TH=rd("/home/claude/ag/heist/garsai/tema_bolero.wav"); BAR=2*60/120.1*2; pos=0.; mu=np.zeros(len(fx)+S)
for a_,b_,g_ in ((0.,TN["me"]+.50,1.),(TN["son"]+.02,J_["TS"],1.),(TN["lens"]+.03,TN["run"]-.05,1.),(P_,H_,.9),(J_["flip"]+.40,LENF-.02,.8)):
    d_=b_-a_; k=math.ceil((pos+d_)/BAR-1e-6)*BAR
    if k>len(TH)/S: k=math.ceil(d_/BAR)*BAR
    o=k-d_; x=TH[int(o*S):int(k*S)].copy(); n=int(.03*S); x[:n]*=np.linspace(0,1,n); z_=int((.35 if b_>LENF-.1 else .02)*S); x[-z_:]*=np.linspace(1,0,z_); i=int(a_*S); mu[i:i+len(x)]+=x*g_; pos=k; print("theme %.2f-%.2f from %.2f"%(a_,b_,o))
mu=mu[:len(fx)]/np.sqrt((TH**2).mean())*MUS; env=sg.sosfiltfilt(sg.butter(1,10,fs=S,output="sos"),np.abs(vo)).clip(0); duck=1-.6*np.clip(env/.06,0,1); room=bp(rng.normal(size=len(fx)),90,420)*.012
from scipy.ndimage import uniform_filter1d as uf,minimum_filter1d as mf
def cap(x,db,d):
    """no stretch of d seconds louder than db: slow gain, no clipping"""
    n=int(d*S); e=np.sqrt(uf(x**2,n)+1e-12); return x*uf(mf(np.minimum(1,10**(db/20)/e),n),n)
rest=(fx*.72*duck+gg_*.8*(1-.5*np.clip(env/.06,0,1))+mu*.9*duck+vo*.60)[:N]; hx=hx[:N]; hx=np.tanh(hx/np.abs(hx).max()*2.)/np.tanh(2.)*.76; GAP=3.9                # the bang is dense and stays under the limiter; everything else stays GAP dB under it (40 ms)
BANG=20*np.log10(np.sqrt(uf(hx**2,int(.04*S)).max())); print('bang %.1f dB'%BANG); z=int(.06*S); z_=np.ones(N); z_[-z:]=np.linspace(1,0,z)
def mix(drive): r=cap(cap(rest*drive,BANG-GAP,.04),BANG-GAP-1.2,.2); sf.write("/tmp/nm16_raw.wav",((r+hx+room[:N])*z_)*.5,S,subtype="FLOAT"); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/nm16_raw.wav","-af","volume=6.02dB,aresample=192000,alimiter=limit=0.79:level=disabled:attack=1:release=40,aresample=48000","-c:a","pcm_s16le",OUT0],check=True)
def meas(p): r=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[1]; return float(re.search(r"I:\s+(-?[\d.]+)",r).group(1)),float(re.search(r"Peak:\s+(-?[\d.]+)",r).group(1))
drive=1.5
for _ in range(7): mix(drive); i,p=meas(OUT0); print("drive %.2f: %.1f LUFS, %.1f dBTP"%(drive,i,p)); drive*=10**((-15.85-i)*1.3/20) if abs(i+15.85)>.08 else 1
fl=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*S):int(b*S)]**2).mean())+1e-9); ev=lambda x:20*np.log10(np.percentile(np.sqrt(uf((x[:N]*drive)**2,int(.04*S))+1e-12)[::480],99.5)); mm=(mu*.9*duck)[:N]*drive; mm=mm[np.abs(mm)>1e-5]; print("music rms %.1f, effects loudest 40 ms %.1f"%(20*np.log10(np.sqrt((mm**2).mean())),ev(fx*.72*duck)))
