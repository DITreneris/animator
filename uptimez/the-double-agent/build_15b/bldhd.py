import cairo,importlib,sys,traceback,shutil,glob,subprocess,json,os,collections
import da_hd15, speech_gate as sg; importlib.reload(da_hd15)
for m_ in ("da_throne15","da_acts15b","da_15b_parts"): M_=importlib.import_module(m_); importlib.reload(M_)
import da_throne15 as T15, da_15b_parts as BP
da_hd15.FRAMES="/tmp/b15/F_"
import speech
if not hasattr(speech,"_m0"): speech._m0=speech._metrics
_RR=cairo.ImageSurface; _MK=__import__("kit").Ctx(cairo.Context(_RR(cairo.FORMAT_RGB24,540,960)),0)
speech._metrics=lambda k,*a,**kw: speech._m0(_MK,*a,**kw)
try:
  for part in ("15b1","15b2"):
    d="/tmp/b15/F_"+part; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); n=0
    for row in BP.PARTS[part]:
        fs=sorted(glob.glob("/tmp/b15/h_%s/*.png"%row[0])); assert len(fs)>=row[2]
        for j in range(row[2]): shutil.copy(fs[j],d+"/%05d.png"%n); n+=1
    print(part,n)
    with da_hd15.on(): BP.bubbles(part,lambda i: d+"/%05d.png"%i,T15)
except Exception: traceback.print_exc(file=sys.stdout)
speech._metrics=speech._m0
