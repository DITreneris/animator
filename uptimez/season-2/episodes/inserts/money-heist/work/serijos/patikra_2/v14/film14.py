"""Going Up v14: be Vale. Po „Shh!“ liftas vos šliaužia aukštyn, jis vėl tris kartus trenkia mygtuką, liftas pasiduoda: krinta ir šauna pro tamsų, uždarytą Vale aukštą pas Cainą. Visa kita – v12/film12.py.
   . /tmp/cv/env.sh; python3 film14.py OUT.mkv a-b | laikai"""
import sys,os; C14=sys.argv[1:]; sys.argv=["x"]; sys.dont_write_bytecode=True; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_2/v12")
from film12 import *; import film12 as M12
A0,B0=7.6333,10.90; NK=30                                     # nuo kur iki kur (film11 laiku) ir kiek kadrų vietoj to
KR=.70                                                        # šliaužia iki Vale aukšto
HIT=(.50,.633,.767)
def p6(u):
    """šliaužia R3 -> R2 (virpa), mygtukas, mygtukas, mygtukas; durys neatsidaro, langas tamsus"""
    t=tw(u); UP[0]=True; q=lin(0,KR,u); y=mix(R[3],R[2],q+.03*math.sin(q*2*math.pi*5)) if u<KR else R[2]+(1.5 if int(u*30)%2 else -1.5)
    V_=(405,mix(500,330,es(lin(0,KR+.05,u))),560); act=u<.37
    ex=((1,3,213,mus,True),(2,3,RUBS[int((7.6333+t)*30)//5%4],tvf,True)) if act else robo(True,(0,1,1),0,False)
    im=rooms(8.0,y,None,("otto","vale"),ex)
    on=[h for h in HIT if h-.01<=u<h+.07]; hit=bool(on)
    def f(q_,fl):
        if u<.40: return fig(q_,F("reakcijos",12),138,XC+(1 if int(t*15)%4<2 else -1),fl,True)
        return fig(button(q_,y,u>=HIT[0]),F("tarp",8),140,XC+(2 if hit else -5),fl,False)
    im=inl(im,y,f)
    if hit: im=button_hit(im,y)
    return view(im,*V_)
M12.SPL[1]=(A0,B0,NK,p6,"lift creeps, he hits the button three times, it gives up"); M12.p6=p6
TAB=M12.TAB=M12.table(); N14=M12.N12=len(TAB); frame=M12.frame; new=M12.new
def start(fn): return [k for k,(q,_k) in enumerate(TAB) if q is fn][0]/FPS
TL=[("viršus, „Guard this.“",0),("gatvės durys",new(2.60)),("vestibiulis",new(3.6667)),("Otto",new(4.1667)),("mygtukas ×3",new(4.9333)),("Otto nusivilia",new(5.7667)),("Mustard, „Shh!“",new(6.3333)),("liftas šliaužia",start(p6)),("vėl mygtukas ×3",start(p6)+HIT[0]),("liftas krinta",new(10.90)),("šauna pro Vale aukštą",new(11.14)),("Cain",new(11.42)),("„Vote Cain!“",new(12.46)),("viršus, robotas",new(14.16)),("vagystė",start(p3)),("„Perfetto.“",start(p4)),("veidrodis",new(20.5)),("galas",N14/FPS)]
if __name__=="__main__" and C14:
    if C14[0]=="laikai":
        json.dump(dict(N=N14,start={str(i+1):start(f_) for i,f_ in enumerate((p1,p6,p3,p4,p5))},segs=[[math.ceil(a*FPS-.02)/FPS,math.ceil(b*FPS-.02)/FPS,n/FPS] for a,b,n,_f,_w in M12.SPL]),open(S_+"patikra_2/v14/laikai.json","w")); C_=[q for q in TL if q[0].split(",")[0] in ("viršus","gatvės durys","vestibiulis","Otto","Otto nusivilia","Mustard","vagystė","„Perfetto.“","veidrodis","galas") and "robotas" not in q[0]]+[("mygtukas",new(4.9333)),("vagystė 2",start(p3)+14/FPS)]; C_.sort(key=lambda q:q[1]); json.dump([[a,round(b,4),round(d,4)] for (a,b),(_c,d) in zip(C_,C_[1:])],open(S_+"patikra_2/v14/cuts.json","w"),ensure_ascii=False); print(C_)
    else:
        a,b=(int(x) for x in C14[1].split("-")); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",C14[0]],stdin=subprocess.PIPE)
        for f in range(a,min(b,N14)): p.stdin.write(cv2.resize(frame(f),(540,960),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
