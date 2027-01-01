import sys,shutil,numpy as np; sys.path.insert(0,'.')
from PIL import Image
import da_split as D, da_throne15 as T15, da_15b_parts as BP
BP.LINES=[l for l in BP.LINES if l[0]=="81h"]; f=lambda i:"/tmp/b15/f_15b2/%05d.png"%i
I=lambda p:np.array(Image.open(p).convert('RGB')).astype(int)
keep={i:I(f(397+i)) for i in range(81)}
for i in range(81): shutil.copy("/tmp/b15/k_81h/%04d.png"%i,f(397+i))
print("old faults",len(BP.bubbles("15b2",f,T15))); print("same as v14 drew",max(int(abs(keep[i]-I(f(397+i))).max()) for i in range(81)))
for i in range(81): shutil.copy("/tmp/b15/n_81h/%04d.png"%i,f(397+i))
F=BP.bubbles("15b2",f,T15); print("new faults",len(F),F[:3])
o=Image.new('RGB',(5*400,711))
for i,n in enumerate((413,433,437,441,460)): o.paste(Image.open(f(n)).convert('RGB').resize((398,711)),(i*400,0))
o.save('/tmp/q/g.png')
