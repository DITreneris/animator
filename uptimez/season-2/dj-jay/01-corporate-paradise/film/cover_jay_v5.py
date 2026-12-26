"""B v5 (26 Dec 17:55): the same picture as v4, only the headline changes: WORLD PREMIERE. (the off-air joke belongs to film 2)."""
s=open('cover_jay_v3.py').read().split("if __name__")[0]; a="[('MOSTLY',540,420,200),('ON AIR.',540,604,200)]"; assert a in s; exec(s.replace(a,"[('WORLD',540,424,212),('PREMIERE.',540,604,190)]"))
n=B(); v=cv2.imread('virselis/DJ_Jay_virselis_B_v4.png'); print('sutampa žemiau',cv2.absdiff(n[640:1300],v[640:1300]).max()); o=v.copy(); o[:700]=n[:700]
cv2.imwrite('virselis/DJ_Jay_virselis_B_v5.png',o); checks('B_v5',o)
d=np.where(cv2.absdiff(o,v).max(2)>6); print('pakeista y',d[0].min(),d[0].max()); g=np.where((np.abs(o[:640].astype(int)-[23,28,38]).max(2)<14)); print('antraštė x',g[1].min(),g[1].max(),'y',g[0].min())
