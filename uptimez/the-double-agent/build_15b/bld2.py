import importlib,sys,traceback,shutil,glob,subprocess,json,os,collections
for m_ in ("da_throne15","da_acts15b","da_15b_parts"): M_=importlib.import_module(m_); importlib.reload(M_)
import da_throne15 as T15, da_acts15b as AC, da_15b_parts as BP, numpy as np
try:
  for part in ("15b1","15b2"):
    d="/tmp/b15/f_"+part; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); n=0; cuts=[]
    CUT={"01":[8,41,77,110,138],"54":[68],"62":[42],"68":[6,34],"72":[17],"star":[14],"73":[38,50,62,72,96],"74":[18,38,52,99,134,156]}
    for row in BP.PARTS[part]:
        fs=sorted(glob.glob("/tmp/b15/n_%s/*.png"%row[0])); off=0
        assert len(fs)-off>=row[2],(row[0],len(fs))
        c=[0]+CUT.get(row[0],[])+[row[2]]
        for a,b in zip(c,c[1:]): cuts.append([row[0]+("" if len(c)==2 else ":%d"%a),(n+a)/30,(n+b)/30])
        for j in range(row[2]): shutil.copy(fs[off+j],d+"/%05d.png"%n); n+=1
    json.dump(cuts,open("/tmp/ac/%s.json"%part,"w")); print(part,n,n/30)
    m=BP.sound(part,D); assert abs(len(m)-n*1600)<10,(len(m),n*1600); m=np.pad(m,(0,max(0,n*1600-len(m))))[:n*1600]; m.astype(np.float32).tofile("/tmp/b15/%s.f32"%part)
    F=BP.bubbles(part,lambda i: d+"/%05d.png"%i,T15); print("bubble faults",len(F)); [print("BFX",x) for x in F if "kill" in x][:3]; [print("BF",k,v) for k,v in collections.Counter(" ".join(x.split(" ")[0:1]+x.split(" ")[2:])[:150] for x in F).most_common(14)]; C_n=collections.Counter(x.split(":",1)[0].split(" ",2)[2]+":"+x.split(":",1)[1][:60] for x in F); print(C_n)
    subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",d+"/%05d.png","-f","f32le","-ar","48000","-ac","1","-i","/tmp/b15/%s.f32"%part,"-map","0:v","-map","1:a","-vf","format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","18","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-c:a","aac","/tmp/b15/%s_dry.mp4"%part],check=True)
except Exception: traceback.print_exc(file=sys.stdout)
