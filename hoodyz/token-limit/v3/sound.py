"""Token Limit v3 sound. One frame = 1600 samples; everything wraps over the loop."""
import os,re,numpy as np,soundfile as sf,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; O=H+'build/'; os.makedirs(O,exist_ok=True)
src=open(H+'../sound.py').read().split('def effects')[0].replace('T=17','T=524/30').replace('N=int(SR*T)','N=524*1600')
exec(src)
CUT=21                                                                                          # frames taken out of the chaos: everything written for a later frame moves up with the picture
def add(f,x,vol=.1,pan=0):                                    # wraps
    if f>=222: f-=CUT
    y=vol*x/(np.max(abs(x))+1e-8); i=(round(f*1600)+np.arange(len(y)))%N; np.add.at(audio,i,y[:,None]*np.array([np.sqrt(1-pan),np.sqrt(1+pan)])[None,:])
def rip(f,d,v,lo=1400,hi=8600,p=.05,grain=170):
    t=clock(d); x=noise(t,lo,hi)*(.55+.6*np.maximum(0,oscil(np.cumsum(grain*(1+1.3*t/d))/SR))**2)*np.minimum(t/.006,1)*np.minimum((d-t)/.03,1); add(f,x,v,p)
def rustle(f,d,v,p=0): movement(f,d,v,p,(1100,7600))
def tone(f,seq,v,p=0,d=.13):
    for k,h in enumerate(seq):
        t=clock(d); add(f+k*d*30*.8,(oscil(h*t)+.16*oscil(2*h*t)+.06*oscil(3*h*t))*gate(t,.006,.07),v,p)
def slide(f,d,a,b,v,p=0):
    t=clock(d); h=a*(b/a)**(t/d); add(f,(oscil(np.cumsum(h)/SR)+.2*oscil(np.cumsum(2*h)/SR))*np.sin(pi*t/d)**.6,v,p)
def roll_run(f0,f1,v,peak=1):                                 # paper running off the wall holder: flap plus wooden clicks
    d=(f1-f0)/30; t=clock(d); sp=np.minimum(t/.22,1)*np.minimum((d-t)/.38,1); rate=9+17*sp; ph=np.cumsum(rate)/SR
    x=noise(t,700,6800)*(.35+.65*np.maximum(0,oscil(ph))**1.5)*sp**.7; add(f0,x,v,.05)
    for c in np.flatnonzero(np.diff(np.floor(ph))): plip(f0+c/1600,300+70*peak*sp[c],.10*sp[c]+.02,.05,-.3,.5)
def printer2(f0,f1,v,r0,r1):
    d=(f1-f0)/30; t=clock(d); u=t/d; r=r0*(r1/r0)**u; ph=np.cumsum(r)/SR; ch=np.maximum(0,oscil(ph))**1.2
    m=np.cumsum(230*(r/r0)**.55)/SR; x=(.5*oscil(m)+.3*oscil(2.02*m)+.8*noise(t,800,5200))*(.22+.78*ch)+.35*u*noise(t,90,420)*ch
    add(f0,x*gate(t,.01,.03),v,.08)
RL=[168+r for r in(7,13,19,24,28,32,35,38)]
def creak(f,d,a,b,v,p=0):                                      # hinge
    t=clock(d); h=a+(b-a)*t/d; add(f,(noise(t,500,2600)*np.maximum(0,oscil(np.cumsum(22+34*t/d)/SR))**4+.4*oscil(np.cumsum(h+22*oscil(8*t))/SR))*gate(t,.03,.04),v,p)
def chime(f,ms,v,step=2.2,p=.15):
    for k,m in enumerate(ms):
        t=clock(1.1); h=440*2**((m-69)/12); add(f+k*step,(oscil(h*t)+.35*oscil(2.76*h*t)*np.exp(-7*t)+.18*oscil(2*h*t))*np.exp(-4.2*t)*np.minimum(t/.004,1),v,p-.06*k)
def tube(f,d,v):                                               # bare cardboard on its axle: krrrk
    t=clock(d); ph=np.cumsum(30*np.sin(pi*np.minimum(1,t/d))**.7+6)/SR; add(f,noise(t,420,3000)*np.maximum(0,oscil(ph))**3*gate(t,.01,.05),v,.08)
    for c in np.flatnonzero(np.diff(np.floor(ph))): plip(f+c/1600,360,.05,.03,.08,.4)
def effects():
    t=np.arange(N)/SR; k=lambda h:round(h*N/SR)/(N/SR); bed=.5*noise(t,145,620)+.25*oscil(t*k(100))+.12*oscil(t*k(200)); L=9600; w=np.linspace(0,1,L); pre=bed[:L].copy(); bed[-L:]=bed[-L:]*(1-w)+pre[::-1]*w; add(0,bed,.011)
    tube(0,.26,.34); tube(9.5,.36,.38); rustle(14,.26,.05,.1); plip(25,1300,.05,.03,.05,.5)                 # empty tube, the scrap falls
    plip(28,150,.30,.10,-.1,.6); plip(37,140,.22,.10,-.1,.6)                                              # panic: two heartbeats
    plip(51.5,900,.10,.03,.35,.4); creak(52,.24,420,760,.22,.35); plip(57,95,.46,.16,.3,.7); movement(56,.16,.22,-.2); tone(58,(660,880),.09,.3,.09)   # caught; both hands to the hoodie
    slide(76,.30,320,470,.05,-.15)                                                                        # relief
    rip(98,.13,.36,p=.3); rustle(106,.20,.12,.3); plip(111,1700,.10,.03,.1,.3); tone(112,(740,698),.07,.1,.08); rustle(117,.12,.12,.25); rustle(121,.12,.12,.25); tone(120,(392,330),.09,.2,.12)   # looks, shakes its head
    movement(129,.24,.26,.3,(900,5200)); plip(131,620,.10,.05,.1,.6); rustle(138,.14,.12,.4)
    rip(140,.12,.22,p=.25); movement(145,.16,.16,-.05); slide(149.5,.16,300,900,.12,.2); movement(150,.20,.30,.2,(900,6500)); plip(152,1700,.10,.02,0,.2)       # his fingers snap on air
    for n,f in enumerate(RL):
        rip(f-4.2+.12*n,.10,.30+.012*n,1500+120*n,8800,.2+.05*(-1)**n); movement(f,.18,.17+.014*n,.3,(900,6200)); plip(f,620-34*n,.10+.008*n,.04,.05,.5)
        rustle(f+8,.13,.05+.010*n,.4)
    movement(222,.30,.22,.35,(250,2400))                                                                 # the heap settles
    rip(228,.10,.16,p=.2); chime(233,(84,88,91,96),.15); chime(253,(88,93),.06,3)                        # the perfect one
    for f,v in((276,.20),(283,.24),(289,.28)): plip(f,130,v,.10,-.05,.6)                                  # two millimetres
    slide(296.5,.15,340,980,.13,.2); movement(296.5,.22,.32,.2,(900,6800)); tone(299,(233,),.13,.1,.16)    # snatched; 0
    plip(352,1500,.34,.035,0,.2); plip(352.4,420,.16,.05,0,.4)                                            # fingertips meet: nothing
    plip(377,1900,.03,.02,-.05,.3)                                                                        # one blink in the silence
    for q in range(8): rustle(390+q*3,.10,.055,.3)                                                        # the square waves
    creak(397,.18,520,640,.07,.4)
    plip(416.5,85,.48,.18,-.1,.7); slide(417,.26,300,620,.09,-.15); movement(419,.18,.20,-.2)             # she sees him
    for f,v in((424,.16),(430,.13)): plip(f,140,v,.09,-.1,.6)
    creak(443,.18,700,430,.15,.35); plip(449,90,.56,.18,.35,.8); plip(449.5,900,.12,.03,.35,.4)           # door shut
    rustle(453,.12,.12,.35); chime(456,(79,84),.07,3,.1); rustle(461,.24,.30,.15); plip(469,260,.07,.05,.2,1); movement(473,.18,.09,-.2); rustle(479,.08,.10,-.15)      # a corner; Eva pushes the square out and lets go; he takes it
    plip(483.5,190,.34,.07,.2,.7); plip(484,1100,.12,.03,.2,.3)
    rustle(485.5,.20,.20,.05); rip(492,.27,.80,1200,9200,.05,120); plip(492,110,.30,.12,.1,.7); movement(495,.20,.18,.2)
    rustle(505,.06,.04,.05); rustle(511,.06,.04,.05); plip(515,1900,.03,.02,-.05,.3)                       # the tiny triangle, examined
    movement(527,.20,.08,.05); plip(532,260,.24,.06,.08,.8); tube(533,.16,.10)                            # stuck back on the tube
B=545/36                                                                                         # 119 BPM
def music():
    v=.115; n=lambda q,m,w=1,d=.26,p=.05: note((q*B)%545,m,v*w,d,p)
    def ch(q,ms,w=.5): [n(q,m,w,.18,.12) for m in ms]
    n(0,45,1.0,.4); n(1,52,.6,.3); n(1,60,.4,.2)                                                        # A minor, alone
    for q,r,c in((5,48,(64,67,72)),(6,43,(62,67,71)),(7,48,(64,67,72)),(8,43,(62,65,71))): n(q,r,1.15,.36,-.08); ch(q+.5,c)      # the robot's cheerful tune
    for q,m in((5,79),(5.5,76),(6,74),(6.5,79),(7,76),(7.5,72),(8,74)): n(q,m,.75)
    n(9,45,1.1,.4)                                                                                       # stops for the snatch
    for i in range(5): r=(45,46,47,48,49)[i]; n(11+i*.5,r,1.15+.05*i,.22,-.08); ch(11.25+i*.5,(r+15,r+19,r+24),.45+.04*i)   # winds up by half-steps
    for i in range(8): n(11.6+i*.25,69+i,.5+.04*i,.12,.1)
    for i,m in enumerate((60,64,67,72,76,79)): n(16.6+i*.25,m,.55,.5,.1*(-1)**i)                          # heavenly, then nothing but his pulse
    n(25.75,48,.9,.3); ch(26.25,(64,67,72),.4); n(26,79,.6); n(26.5,76,.6); n(26.75,72,.6)              # bye-bye
    n(30.5,60,.6,.4); n(30.75,64,.6,.4); n(31,67,.6,.4); n(31.4,72,.65,.5)                              # hope
    n(33.4,48,.7,.3); n(34,47,.7,.3); n(34.9,46,.8,.4)                                                  # walks down into the A minor of frame 0
def master(ai,start=301,slot=70):
    global audio,gen; tr={}
    for n in('fx','mu','ai'):
        gen=np.random.default_rng(855); audio=np.zeros((N,2)); globals().update(audio=audio,gen=gen)
        if n=='fx': effects()
        elif n=='mu': music()
        else: x,_=sf.read(ai); print('line',round((start-CUT)/30,2),'to',round((start-CUT)/30+len(x)/SR,2)); add(start,x,.62,-.07)
        if n!='mu':
            room=gen.normal(size=(12480,2))*np.exp(-np.arange(12480)/SR*20)[:,None]; room=np.stack([band(room[:,j],185,5500) for j in(0,1)],1); room*=.06/np.linalg.norm(room,axis=0)
            F=np.fft.rfft; audio=audio+np.fft.irfft(F(audio,axis=0)*F(room,n=N,axis=0),n=N,axis=0)
        tr[n]=audio
    a=round((start-CUT)*1600); b=a+len(x); g=np.ones(N); g[a:b]=.62; k=np.hanning(4800); g=np.convolve(np.r_[g[-2400:],g,g[:2400]],k/k.sum(),'same')[2400:-2400,None]
    m=tr['ai']+tr['fx']*(.35+.65*g)+tr['mu']*g*1.15; rms=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9)
    print('voice',round(rms(tr['ai'][a:b]),1),'music under it',round(rms((1.15*tr['mu']*g)[a:b]),1),'fx under it',round(rms((tr['fx']*(.35+.65*g))[a:b]),1)); return m,tr
if __name__=='__main__':
    m,tr=master(H+'my_ai_limit.wav'); np.save(O+'mix.npy',m); sf.write(O+'mix_raw.wav',m*.5,SR,subtype='FLOAT')
