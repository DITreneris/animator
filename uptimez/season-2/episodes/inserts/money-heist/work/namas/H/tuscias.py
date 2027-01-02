"""the empty house from the same code: no people, no car, no props; plus one strip per floor for Gemini"""
import sys; sys.path.insert(0,"/home/claude/ag/heist/namas/E")
import namas5x5_v3 as N, numpy as np, cv2
s0=N.stick; p0=N.paint
N.stick=lambda im,*a,**k:im
N.screen=lambda im,tv:im
N.ROOMS[(1,4)]=("1B",100,150,760)
src=open(N.__file__).read()
import re
body=src[src.index('def house('):src.index('RIDER=')]
body=re.sub(r'im=paint\(im,lambda c:\(c\.move_to\(CX\[1\]\+164.*?c\.restore\(\)\)\)','pass',body,flags=re.S)
body=re.sub(r'im=room\(im,IN\+"otto_kabinetas_su_pacientu\.jpg"[^;\n]*','pass',body).replace('im=paint(im,pat);','pass;')
body=re.sub(r'im=paint\(im,lambda c:\(c\.save\(\),c\.translate\(X0,Y0-2\).*?c\.fill\(\)\)\)','pass',body,flags=re.S)
exec(body,N.__dict__)
im=N.house("up",4); im=im[...,:3].clip(0,255).astype(np.uint8)
cv2.imwrite('H/ref/namas_tuscias.png',cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA))
for n,t in zip('54321',('BCD','CBD'[:3],'CBD','DBC','CBD')):
    if n=='4': t='BDC'
    if n=='5': t='BCD'
    r=[cv2.imread('G/kambariai/%s%s.png'%(n,k)) for k in t]; cv2.imwrite('H/ref/aukstas_%s.jpg'%n,np.hstack(r),[1,92])
