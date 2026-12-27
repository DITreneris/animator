"""E03: our own drafts 2b, 6a, 5a rebuilt from his paintings (26 Dec)."""
import os,cv2,cairo,numpy as np
from back_final import paste,draw,blob,R,W
F='/home/claude/ag/out/e03/frames_v3/'; H=os.path.dirname(os.path.abspath(__file__))
def fill(im,P,col): return draw(im,lambda c:([c.line_to(*p) for p in P],c.close_path(),c.set_source_rgb(*col),c.fill()))
rgb=lambda im,x,y:tuple(im[y,x][::-1]/255.)
# 2b: contract in front of him, no card yet
t=R('2_three/take2_picked.jpg'); t=cv2.resize(t,(1449,2576),interpolation=cv2.INTER_AREA) if t.shape[1]!=1449 else t
k=R('3_card/take_picked.jpg'); o=t.copy()
o=fill(o,[(800,1182),(900,1178),(975,1200),(972,1290),(800,1290)],rgb(t,790,1240))
o=paste(o,k,[(745,1140),(745,1262),(800,1240),(872,1214),(866,1150),(900,1040),(893,950),(870,880),(780,870),(800,960),(822,1020),(800,1128)])
o=paste(o,t,[(872,1180),(872,1140),(930,1130),(1000,1160),(1090,1190),(1090,1285),(985,1262),(966,1262),(884,1214)])
o=fill(o,[(884,1150),(912,1118),(950,1118),(990,1236),(962,1264),(880,1264)],rgb(t,790,1240))
def slv(c):
    c.move_to(912,1105); c.curve_to(916,1160,930,1200,972,1238); c.line_to(1000,1190); c.line_to(960,1105); c.close_path(); c.set_source_rgb(*rgb(t,1000,1080)); c.fill(); c.move_to(912,1105); c.curve_to(916,1160,930,1200,972,1238); c.set_source_rgb(.15,.10,.09); c.set_line_width(6); c.stroke()
o=draw(o,slv); o=paste(o,t,[(966,1262),(1010,1165),(1090,1190),(1090,1285),(985,1270)],.6)
cv2.imwrite(H+'/own_2b.png',o); cv2.imwrite(F+'n2b.png',cv2.resize(o,(1080,1920),interpolation=cv2.INTER_AREA))
# 6a: LIVE off
b=cv2.resize(cv2.imread(F+'6a.png'),(1449,2576),interpolation=cv2.INTER_CUBIC); s=R('5_spoon/spoon_picked.png'); w=R('3_card/card_worried.jpg'); tab=rgb(w,640,1300)
b=fill(b,[(400,1165),(600,1140),(665,1160),(700,1260),(712,1400),(618,1408),(612,1338),(400,1300)],tab)
b=fill(b,[(609,1328),(626,1328),(626,1352),(612,1352)],tab); b=fill(b,[(612,1352),(712,1347),(712,1400),(620,1408)],rgb(w,690,1390))
b=paste(b,w,[(130,1200),(150,1000),(190,960),(225,944),(300,975),(385,955),(425,960),(452,1010),(458,1140),(300,1160)])
b=draw(b,lambda c:(c.move_to(140,1196),c.curve_to(300,1155,480,1137,640,1132),c.set_source_rgb(.15,.10,.09),c.set_line_width(8),c.stroke(),blob(c,[(520,1262),(570,1246),(650,1250),(715,1262),(700,1290),(640,1298),(560,1294)],W)))
b=paste(b,s,[(384,958),(418,954),(440,980),(474,1072),(522,1002),(545,980),(640,980),(705,1010),(703,1048),(668,1058),(722,1196),(648,1310),(578,1228),(630,1080),(600,1046),(556,1050),(482,1140),(470,1150),(440,1135),(426,1080),(400,1010)])
b=fill(b,[(402,1040),(418,1028),(446,1036),(450,1062),(440,1104),(420,1112),(404,1090)],rgb(s,480,1080))
cv2.imwrite(H+'/own_6a.png',b); cv2.imwrite(F+'n6a.png',cv2.resize(b,(1080,1920),interpolation=cv2.INTER_AREA))

# 5a: bracelet off, as in his table pictures
a=cv2.imread(F+'5a.png')
def cuff(c):
    c.new_path(); [c.line_to(*p) for p in ((166,618),(312,634),(294,750),(150,734))]; c.close_path(); c.set_source_rgb(.985,.98,.97); c.fill_preserve(); c.set_source_rgb(.15,.10,.09); c.set_line_width(8); c.stroke()
cv2.imwrite(F+'n5a.png',draw(a,cuff))
