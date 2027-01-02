import sys,json; sys.argv=['x','none']
exec(open('film.py').read().split("if __name__=='__main__':")[0])
c=[[n,round(AT[n],4),round(AT[n]+k/30,4)] for n,f,k,st in PLAN]; json.dump(c,open('build/cuts.json','w'))
V=[]
def add(n,t,cx,cy,w): V.append((n,round(t,3),round(t+LEN[n],3),int(cx-w*.62),int(cy-w*.5),int(w*1.24),int(w*1.0)))
ry=lambda sp,my:FY-(sp.shape[0]-my)*KS
ry=lambda sp,my:FY-(sp.shape[0]-my)*KS
gx=lambda g:GX_+g+212*GG; gy=GYF-(806-193)*GG
T=dict(LINES); P=dict(im_don=(350+50,ry(PT,302)-6,90),inside=(gx(18),gy,86),fan=(350+40,ry(CO,306)-8,90),ruleis=(gx(24),gy,86),like=(735,435+539*.8,150),finish=(749,435+539*.8,110),dad=(540,ry(CO,306)-20,110),sentence=(735,435+539*.8,120),earned=(540,300+304*1.98,130),owner=(344,899,86),rules=(XD8+1-25,1820-(PMC.shape[0]-304)*KD8-4,90))
for n,(x,y,w) in P.items(): add(n,T[n],x,y,w)
json.dump(V,open('build/voice.json','w')); print(V)
