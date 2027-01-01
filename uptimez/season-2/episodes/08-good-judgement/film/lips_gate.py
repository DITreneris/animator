import os,sys; sys.argv[1]=os.path.abspath(sys.argv[1]); import paths
import subprocess,numpy as np,soundfile as sf,re,sys
s=open('ending.py').read(); LN=re.findall(r'\("(\w+)", "([^"]*)", [\d.]+, (-?[\d.]+), "(\w)"\)',s); V=[]
for n,t,at,w in LN:
    at=float(at); x,q=sf.read('v/%s.wav'%n); v=np.nonzero(abs(x)>.03)[0]; a,b=at+v[0]/q+74/24,at+v[-1]/q+74/24
    box={'r':(350,480,220,110),'c':(270,890,110,90)}.get(w)
    if n=='work': box=(270,560,180,130)
    if w=='s': sh={'oops':-25,'didnt':-95,'hee2':-95,'mistake':-165}[n]; box=(730,1044+sh//2*2,130,84)
    V+=['--voice','%.2f,%.2f,%d,%d,%d,%d'%((a,b)+box)]; print(n,end=' ')
r=subprocess.run(['python3',paths.S2+'../../tools/motion_gate.py',sys.argv[1],'--cuts','cuts.json']+V,capture_output=True,text=True); print('\n'+r.stdout,r.stderr[-500:])
