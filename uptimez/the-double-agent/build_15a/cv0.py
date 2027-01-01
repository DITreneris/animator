exec(open("/tmp/aud/hd1.py").read().split("EPS=")[0])
import importlib, cover_da15_parts as CV; importlib.reload(CV)
import linecache; linecache.clearcache()
import json
for lab,key,kw in json.load(open("/tmp/aud/cv.json")):
    try: CV.cover(key,D,**{k:(tuple(v) if isinstance(v,list) else v) for k,v in kw.items()}).save("/tmp/aud/cv_%s.png"%lab); print("ok",lab)
    except Exception: traceback.print_exc(file=sys.stdout)
