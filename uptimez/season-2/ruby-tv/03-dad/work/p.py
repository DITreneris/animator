exec(open(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))) + '/work/r.py').read().split('def count(')[0])
P_=rkey('ruby_push_take.jpg'); g=P_.astype(int); gr=(g[...,1]>g[...,2]+5)&(g[...,1]>60); x0=1668
P2=P_.copy(); fm=np.zeros(P_.shape[:2],np.uint8); fm[:,:1655]=1; cv2.fillPoly(fm,[np.int32([(1650+0,675),(1655,675),(1680,679),(1686,686),(1687,694),(1681,701),(1655,703),(1650,703)])],1,cv2.LINE_AA); P2[...,3]=P2[...,3]*fm; zz=P2[660:720,1655:].astype(int); P2[660:720,1655:,3]=P2[660:720,1655:,3]*cv2.erode((1-((zz[...,1]>zz[...,2]-4)&(zz[...,1]>50)).astype(np.uint8)),np.ones((2,2),np.uint8))
cv2.imwrite(sys.argv[3] + '/ph.png',cv2.resize(over_(np.full((160,340,3),(120,170,120),np.uint8),P2[600:760,1400:1740].copy()),None,fx=3,fy=3))
AT=(-510,TY+120); tx=800; r2=RM.Rig(); r2.hand=RM.piece(P2,[(707,440),(707,478),(712,540),(990,540),(990,330),(760,330),(724,425)])
FX=1688; FY=692
def push(tipx,tipy,t=None):
    p=max(0,tipx+4-(tx-MT.NW/2)); im=over_(np.zeros((H,W,3),np.uint8),cairo_layer(booth)); im=over_(im,cairo_layer(table)); im=over_(im,cairo_layer(lambda c:MT.slip(c,tx,TOP,p,tipy) if p else MT.tower(c,tx,TOP,30)))
    w=np.array([(tipx-AT[0])/RK,1080+(tipy-AT[1])/RK])-(np.array([FX,FY])-RM.WR); a1,a2=r2.solve(w); o=r2.draw(a1,a2,r2.a0[2],0.); print('elbow',r2.elbow,np.linalg.norm(w-RM.SH))
    im=over_(im,cv2.warpAffine(o,np.float32([[RK,0,AT[0]],[0,RK,AT[1]-1500*RK]]),(W,H),flags=cv2.INTER_AREA)); return live_(over_(im,cairo_layer(lambda c:(c.rectangle(0,TY-40,672,900),c.clip(),table(c)))))
cv2.imwrite(sys.argv[3] + '/p.png',np.hstack([push(tx-98,985)[230:1530],push(tx-20,985)[230:1530]]))
