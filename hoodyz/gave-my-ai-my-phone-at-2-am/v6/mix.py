import numpy as np,wave
fs=48000
total=164*1600
t=np.arange(total)/fs
y=np.zeros((total,2),dtype=float)
rng=np.random.default_rng(763)
def filtered(n,f,w):
    freq=np.fft.rfftfreq(n,1/fs)
    m=np.exp(-0.5*((freq-f)/w)**2)
    a=np.fft.irfft(np.fft.rfft(rng.normal(size=n))*m,n)
    return a/(a.std()+1e-10)
def add(at,x,pan=0):
    i=round(at*1600); trim=max(0,-i)
    x=x[trim:]; i=max(0,i)
    n=min(len(x),len(y)-i)
    if n<=0: return
    y[i:i+n]+=x[:n,None]*np.sqrt(np.array([[.5-.46*pan,.5+.46*pan]]))
def tone(f,at,level,d,pan=0,attack=.002,sweep=0):
    ts=np.arange(int(d*fs))/fs
    env=(1-np.exp(-ts/attack))*np.exp(-5.3*ts/d)*np.minimum(1,(d-ts)*950)
    x=level*env*np.sin(2*np.pi*(f*ts+.5*sweep*ts*ts))
    add(at,x,pan)
def noise(fc,w,at,level,d,pan=0,feather=False):
    ts=np.arange(int(d*fs))/fs
    env=np.sin(np.pi*ts/d)**2 if feather else (1-np.exp(-ts/.0008))*np.exp(-6*ts/d)
    x=level*env*filtered(len(ts),fc,w)
    add(at,x,pan)
def save(name,mult):
    fade = np.minimum(1,np.maximum(0,(np.min((t,t[-1]-t),axis=0))/.018))[:,None]
    data=y*fade*mult
    # Soft peak protection
    data=.93*np.tanh(data/.93)
    print(name,round(20*np.log10(abs(data).max()),2),'peak dBFS',round(20*np.log10(data.std()),2),'rms dBFS')
    with wave.open(name,'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(fs);w.writeframes((data*32766).astype('<i2').tobytes())
def ambience(n,level):
    for p in [-.67,.67]:
        air=level*(.0038*filtered(n,248,87)+.0012*filtered(n,1155,590))
        add(0,air,p)
def wing(onset,volume,p,d=.15):
    noise(415,201,onset-.94,.77*volume,d,p,True)
    noise(1234,461,onset-.4,volume*.52,d*.9,p,True)
    noise(2920,1013,onset+.41,volume*.31,d*.58,p,True)
    for i in range(3):
        noise(1890+330*i,461,onset+.57*i,volume*.24,.051,p,True)
def chirp(at, hz, hz2, duration, level, p):
    s=np.arange(round(duration*fs))/fs
    k=s/duration
    wobble=4.8*np.sin(2*np.pi*15*s)
    phase=2*np.pi*np.cumsum(hz+(hz2-hz)*k**.5+wobble)/fs
    fl=1+.09*np.sin(2*np.pi*26*s)
    x=level*np.sin(np.pi*k)**1.35*fl*(np.sin(phase)+.29*np.sin(phase*2)+.087*np.sin(phase*3))
    add(at,x,p)
def pencil(at,end,level,p):
    samples=round((end-at)*1600)
    s=np.arange(samples)/fs
    u=s/(s[-1]+.0001)
    pressure=.75+.22*np.cos(38*s)+.05*np.sin(1000*s)+.09*filtered(samples,52,29)
    env=(np.sin(np.pi*u)**.67)*pressure
    rough=filtered(samples,3810,1260)*.47+filtered(samples,1650,645)*.49+filtered(samples,5470,661)*.13
    add(at,env*level*rough,p)
def ball(at,p=.1,v=1.):
    tone(530,at,v*.084,.08,p,sweep=-1100)
    tone(904,at+.08,v*.079,.054,p,sweep=1400)
    noise(2420,1080,at,.051*v,.083,p)
def paper(at,level,d,pan):
    noise(1330,600,at,level,d,pan,True)
    noise(3760,1380,at+.75,level*.62,d*.73,pan,True)
    noise(550,340,at+1.5,level*.74,d*.77,pan,True)
def make_latch():
    # Store one dry sound so the final lock replays the original sample.
    global y
    bed=y
    y=np.zeros((6*1600,2),dtype=float)
    at=0.
    noise(2220,920,at,.104,.045,-.44)
    tone(812,at,.199,.084,-.44,sweep=-1340)
    tone(257,at+.4,.301,.153,-.43,sweep=-730)
    noise(1430,712,at+.5,.091,.077,-.44)
    noise(380,231,at+.62,.087,.133,-.32)
    latch=y
    y=bed
    return latch
def latch_at(frame):
    a=round(frame*1600)
    y[a:a+len(latch)]+=latch
def phrase(fn,at,p,level):
    r=wave.open(fn,'rb')
    x=np.frombuffer(r.readframes(r.getnframes()),dtype='<i2').astype(float)/32768
    x=.45*np.tanh(x*level/(.45*x.std()))
    add(at,x,p)
    add(at+.41,x*.052,-p)
    add(at+.85,x*.038,p)
# v7 (opt-in, HOODYZ_V7=1): Tomas's recordings replace the synthesised effects and voices (v7sound.py).
import os
V7=os.environ.get('HOODYZ_V7') is not None
GAIN=float(os.environ.get('MIXGAIN','2.54'))
o_paper=paper
def block(kind,at,fn,dur=None): fn()
if V7:
    import v7sound; v7sound.install(globals())
# Bird insert. The same sound runs beneath Hoody's smile.
for i,f in enumerate((21,30,39)):
    p=(i-1)*.52
    for j in (0,1):
        wing(f-16+8.8*j,.018+.022*j,p,.185)
    noise(1750,760,f,.053,.054,p)
    tone(223+38*i,f,.212,.126,p,sweep=-492)
    tone([735,882,1102][i],f+.18,.176,.187,p,sweep=-984)
    tone([1453,1740,2180][i],f+.18,.044,.086,p,sweep=-2500)
    noise(630,188,f+.62,.035,.092,p)
paper(38,.016,.195,.18)
for j in (0,1):
    for i in range(3):
        at=(50+34*j+6*i)
        p=(i-1)*.43
        noise(2840,1480,at,.047,.061,p)
        tone(432+i*37,at,.148,.099,p,sweep=-1100)
        tone(910+i*19,at,.048,.077,p)
# Electrical switch at the far window.
def switch():
    noise(2800,1600,116,.122,.061,.27)
    tone(1340,116,.162,.055,.27)
    noise(1700,920,116.85,.108,.073,.27)
    tone(385,116.9,.216,.109,.27,sweep=-340)
block('switch',116,switch)
for i in [-1,0,1]:
    p=i*.58
    a=121+2.5*abs(i)
    for k in (0,1):
        wing(a+8.35*k-(.36*i),.058-.029*k,p*(1-.66*k),.182)
    noise(1180,665,a,.032,.069,p)
# Hold the birds on the far side of the edit, while her AI reaches in.
# The sounds of the second ripple carry beneath Hoody's smile.
insert=y.copy()
total=564*1600
t=np.arange(total)/fs
y=np.zeros((total,2),dtype=float)
ambience(total,.61)
y[238*1600:344*1600] += 1.34*insert[:106*1600]
y[386*1600:444*1600] += 1.34*insert[106*1600:]
background=y.copy()
if V7:
    def ref(fn,level):
        r=wave.open(fn,'rb'); x=np.frombuffer(r.readframes(r.getnframes()),dtype='<i2').astype(float)/32768
        x=.45*np.tanh(x*level/(.45*x.std())); return np.sqrt(np.mean(x[np.abs(x)>.01]**2))
    rh=ref('voice_h.wav',.156); ra=ref('voice_a.wav',.147)
    v7_voice('h_line_take2.wav',.5,rh,.04)
    v7_voice('ai_journaling.wav',64,ra,-.10)
    # His reactions: the blush at the typing dots, the shock as the hand comes in, the deadpan.
    v7_voice('h_mm.wav',322.5,.55*rh,.04)
    v7_voice('h_oh.wav',460.5,.75*rh,.04)
    v7_voice('h_sigh.wav',475.5,.5*rh,.04)
else:
    phrase('voice_h.wav',.5,.04,.156)
    phrase('voice_a.wav',64,-.10,.147)
voices=y-background
# Thumb, safe and the offered pencil
noise(740,407,31,.017,.26,.23,True)
noise(403,270,43,.026,.26,.04,True)
ball(54,-.27,.87)
noise(280,157,61.3,.063,.20,-.41,True)
tone(237,65,.123,.123,-.42,sweep=-270)
latch=make_latch()
if V7:
    lx=v7_latch(np.abs(latch).max()*0.5); latch=np.zeros_like(latch); n=min(len(lx),len(latch)); latch[:n]=lx[:n,None]*np.sqrt(np.array([[.5+.46*.44,.5-.46*.44]]))
latch_at(69.25)
noise(465,220,75,.015,.29,-.19,True)
ball(87,-.08,.7)
ball(94,.05,.78)
pencil(94,103,.043,.15)
pencil(102,110,.038,.12)
ball(114,.19,1.15)
# The paper peels. The AI checks the case just before the pigeon opens one eye.
def peel():
    o_paper(120.9,.030,.20,.11)
    for j in range(8):
        noise(2455,1371,122+float(j)*.52,.033-.0016*j,.029,.22)
block('peel',120.9,peel)
tone(330,127.6,.128,.099,-.5,sweep=-220)
noise(2420,1430,127.6,.028,.066,-.5)
tone(419,131.4,.07,.07,-.5,sweep=-240)
chirp(130.1,338,504,.164,.058,.50)
chirp(134.7,507,296,.34,.075,.53)
paper(148.8,.026,.23,.43)
ball(153,.5,.75)
for j in (0,1,2):
    wing(157+8.7*j,.051-.005*j,.36+.2*j,.168)
wing(176,.042,-.61)
ball(181,-.36,.63)
paper(180,.035,.28,-.38)
wing(190,.046,-.52)
wing(198,.03,-.74)
noise(1240,653,195,.023,.14,.42,True)
ball(213,.27,.87)
pencil(215.8,220.3,.048,-.16)
pencil(219.8,226.6,.046,-.11)
pencil(226,230.3,.048,.03)
pencil(229.9,235.6,.04,.07)
# Keep his drawing and her interruption distinct.
ball(331,.03,.62)
pencil(331,344,.026,-.05)
pencil(344,348,.027,.02)
def palm_out(at,pan):
    noise(652,240,at,.019,.212,pan,True)
    noise(1435,425,at+.41,.007,.123,pan,True)
    tone(748,at+4,.047,.067,pan,sweep=-1220)
    tone(350,at+4.35,.063,.078,pan,sweep=-690)
if not V7:   # v7: her room 2 is the Gemini 'ye' beat now; its sounds are the snatch at 362
    palm_out(344.7,.43)
    noise(390,217,354,.009,.29,.26,True)
    noise(492,299,364,.021,.28,.22,True)
else:
    pencil(350,360,.03,.25)   # she writes
# Both hands get the very same pencil tap, swapped left to right.
def transfer_sample():
    global y
    bed=y
    y=np.zeros((5*1600,2),dtype=float)
    ball(0,.27,1.31)
    tone(1140,.55,.084,.085,.27,sweep=-650)
    noise(1911,1140,1.,.026,.061,.27)
    roll=y
    y=bed
    return roll
tap=transfer_sample()
for f,side in ([] if V7 else [(376,1),(508,-1)]):
    y[f*1600:(f+5)*1600]+=tap[:,::side]
noise(538,237,379.4,.024,.18,.38,True)
# Nobody speaks over the disappearing birds.
pencil(425,441,.03,.09)
pencil(440,452,.027,.02)
palm_out(448,-.49)
noise(514,268,453,.016,.19,-.12,True)
noise(492,299,492,.019,.29,-.03,True)
# Pull the runner open and take the pencil over its groove.
def runner():
    noise(483,207,511,.028,.176,-.40,True)
    noise(1327,517,512,.013,.157,-.38,True)
    tone(311,517,.107,.116,-.42,sweep=-626)
    noise(942,431,517.1,.035,.092,-.44)
block('runner',511,runner)
# The wood makes contact, then the end of the pencil comes to rest.
def wood():
  for base,gain,pan in [(528.65,1.,.07),(532.3,.36,.25)]:
    tone(539,base,.144*gain,.135,pan,sweep=-341)
    tone(989,base,.128*gain,.082,pan,sweep=214)
    tone(1731,base,.054*gain,.066,pan,sweep=-122)
    noise(1820,763,base,.082*gain,.067,pan)
    noise(561,210,base+.5,.03*gain,.107,pan)
block('wood',528.65,wood)
# The slider accelerates across the desk. A quiet stop, then the same latch as the phone.
def slide():
  for j in range(3):
    start=546.9+j*2
    amp=[.022,.032,.026][j]
    noise(398+41*j,165,start,amp,.157,-.43+.4*j,True)
    noise(1283+149*j,551,start,.42*amp,.146,-.43+.4*j,True)
  tone(198,555.83,.166,.142,.27,sweep=-315)
  noise(730,336,555.9,.056,.104,.21)
block('slide',546.9,slide)
latch_at(558)
# The case locks exactly as it did in V4. The courier returns both times.
v4=y.copy()
y=np.zeros((81*1600,2),dtype=float)
ambience(len(y),.61)
y=np.concatenate([v4,y],axis=0)
voices=np.pad(voices,((0,81*1600),(0,0)))
wing(563.2,.032,.58,.163)
wing(568.8,.048,.42,.141)
ball(573,.44,.97)
tone(249,573.4,.134,.112,.44,sweep=-345)
chirp(573.8,334,501,.158,.082,.48)
chirp(578.65,504,301,.21,.076,.39)
both=y.copy()
random_state=rng.bit_generator.state

# A. A close rustle and a short series of collisions of wooden barrels.
y=both[:624*1600].copy()
noise(580,250,584,.009,.148,.04,True)
wing(590,.039,.14,.196)
paper(592,.018,.137,.2)
def bundle():
  for i in range(5):
    at=596.3+i*.69
    side=.13+.072*i
    tone(503+41*i,at,.116-.008*i,.104,side,sweep=-502)
    tone(1045+79*i,at+.08,.047,.079,side,sweep=-331)
    noise(2080,960,at,.045-.004*i,.059,side)
block('bundle',596.3,bundle)
# A tiny two-part bell on the wink. Leave the last pose quiet.
tone(1568,606.7,.095,.35,.08,.0013,-11)
tone(3134,606.7,.024,.15,.08,.0011,-18)
tone(2093,608.3,.069,.29,.12,.001,-15)
if V7:
    # his tug of war ends: the same snatch as hers when his AI wins (master 506)
    noise(3200,1700,505.6,.07,.045,-.35); tone(880,505.6,.09,.06,-.35,sweep=2400); noise(900,500,506.2,.03,.08,-.35)
    # her window goes dark and the typing stops: a soft falling cancel 'bloop'
    tone(988,396,.07,.13,.08,sweep=-620); tone(659,396.18,.06,.16,.08,sweep=-380)
    noise(3200,1700,366.6,.07,.045,.3); tone(880,366.6,.09,.06,.3,sweep=2400); noise(900,500,367.2,.03,.08,.3)
A=y.copy()

# B. The last tap is the same one as the two confiscated pencils.
y=both.copy()
rng.bit_generator.state=random_state
palm_out(578,-.37)
noise(600,280,588,.013,.27,.25,True)
wing(593,.024,.34,.144)
ball(599,.34,.7)
noise(414,239,601,.018,.412,.12,True)
wing(616,.029,-.05,.155)
y[622*1600:627*1600]+=tap[:,::-1]
tone(231,622.3,.103,.155,-.15,sweep=-394)
chirp(622.5,403,317,.14,.069,-.12)
chirp(627.7,315,198,.255,.081,-.06)
B=y.copy()

# Deliver the masters, corresponding full-length effects stems, and the two tags.
def duck(track):
    # v7: effects step back 6 dB wherever someone speaks (series rule: no effect on a spoken word).
    v=voices[:len(track)]; e=np.abs(v).max(1)
    w=480; k=np.convolve((e>.003).astype(float),np.ones(w*3)/(w*3),'same')
    g=1-.5*np.clip(k*3,0,1)
    return v+(track-v)*g[:,None]
if V7: A=duck(A); B=duck(B)
for name,track in [('A',A),('B',B)]:
    t=np.arange(len(track))/fs
    y=track
    save('mix_'+name+'.wav',GAIN)
    y=track-voices[:len(track)]
    save('FX_'+name+'.wav',GAIN)
    y=voices[:len(track)]
    save('Dialogue_'+name+'.wav',GAIN)
    y=track[522*1600:].copy()
    t=np.arange(len(y))/fs
    save('Ending_'+name+'.wav',GAIN)
# The comparison reel plays the two versions in order with the same visual cut in.
y=np.concatenate([A[522*1600:],B[522*1600:]],axis=0)
t=np.arange(len(y))/fs
save('AB.wav',GAIN)
