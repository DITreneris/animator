function church(){
box(-200,-50,940,1000,0,grad('#8bc5ef','#fff0d6'),0)
dot(370,230,41,'#fff2bf',0)
for(let x=215;x<650;x+=68){let y=343+26*Math.sin(x);box(x,y,68,190,2,'#b4c8db',0);for(let i=0;i<3;i++)box(x+14+16*i,y+15,8,17,2,'#8da9c5',0)}
for(let x of [259,434,485]){box(x,424,10,109,0,'#677776',0);dot(x+5,412,39,'#87b1a2',0,60)}
box(-110,261,321,304,0,'#c7d4e0',2,grey)
for(let i=0;i<8;i++){let y=279+i*32;line(-120,y,207,y,1.4,'#adbfd0');for(let x=-70+(i%2)*41;x<210;x+=82)line(x,y,x,y+31,1.4,'#adbfd0')}
stroke(98,170,98,240,12,'#e3ab46',2);stroke(78,191,118,191,12,'#e3ab46',2)
path('M-80 322 L98 215 L237 308 H-80Z','#e7eff4',2,grey)
path('M-80 306 L98 207 L240 299 L231 312 L98 228 L-80 326Z','#54667c',2,'#324158')
dot(98,272,24,'#edf5ff',2,grey);dot(98,272,18,'#8ab5cf',2,grey)
for(let i=0;i<4;i++)group(98,272,1,i*Math.PI/4,()=>line(-17,0,17,0,2,'#48607b'))
for(let [x,y,col] of [[15,302,'#e7edf4'],[25,315,'#73849c'],[31,324,'#755048']])path('M'+x+' 523 V407 Q'+x+' 353 98 '+y+' Q'+(196-x)+' 353 '+(196-x)+' 407 V523Z',col,2,'#536479')
for(let x=46;x<165;x+=17)line(x,391, x,514,2,'#583f40')
line(98,332,98,515,3,'#493338')
for(let x of [6,175]){box(x,388,20,137,2,'#e2edf4',2,grey);box(x-5,379,30,16,2,'#eff5f9',2,grey)}
box(-150,518,860,340,0,'#8796ad',0)
for(let i=0;i<4;i++){let y=510+i*27;box(-120,y,317+i*13,29,2,'#a5b4c6',2,'#687d96');box(-120,y,321+i*13,8,2,'#e3ecf2',1,grey)}
box(-180,620,890,30,1,'#c2ccda',2,'#687d96');box(-180,650,890,270,0,'#66768c',0)
for(let x=-90;x<620;x+=222)box(x,754,124,7,3,'#a2b1c2',0)
}
function lead(){
 let lift=E(302,326)-E(422,438),kick=P(419,421,428),sag=E(420,434)
 if(F>=549)lift=0
 let X=86+10*lift-6*kick,Y=442-15*lift-11*kick+5*P(175,186,202)
 let m=F<174?7:F<222?8:F<237?9:F<307?10:F<319?11:F<331?12:F<408?13:F<414?14:F<419?2:F<435?15:F<585?7:16
 let tilt=moods[m][9]+.075*P(182,195,204)-.12*P(222,229,237)-.08*P(309,314,321)
 if(F>=549)tilt=.22*(1-E(581,587))+.08*P(569,573,581)
 let dx=F>=549?6-6*E(581,586):F>=414&&F<=434?7:undefined
 let dy=F>=549?7-5*E(581,586):F>=414&&F<=434?9:undefined
 dot(89,617,88,'#42507366',0,10)
 path('M1 551 L132 557 L167 591 L18 588Z','#bb8959',2)
 for(let d of [0,1]){
  let x=74+43*d
  limb([[x-12,551],[x+14,540],[x+30,605]],21,'#33415b')
  box(x+16,599,42,20,10,'#1c253a',3);line(x+21,616,x+52,616,2,'#8394a7')
  for(let n of [0,1])line(x+34+6*n,600,x+30+6*n,605,2,'#b7c7d4')
 }
 group(X,Y,.76,.07-.16*lift,()=>{
  hoodie(163+17*lift+10*kick,3*P(168,173,184)-4*P(177,185,196)+6*kick,true)
  group(0,0,1+.07*kick,tilt-.07+.16*lift,()=>face(m,{blink:between(187,190)||between(584,585),dx,dy}))
 })
 let left=[61-7*lift,561-9*lift-16*kick]
 sleeve([X-38,Y+64],[33,541-14*lift],left,17)
 grip(...left,.9,-.6)
 group(12,579,1,-.068,()=>{
  box(0,0,112,65,3,'#d7a86f',2.4);txt('ANYTHING',56,26,17,'#402719',96,.45)
  txt('HELPS',56,53,21,'#402719',98,.5);line(7,8,15,8,2,'#916843');line(95,58,102,58,2,'#916843')
 })
 return [X+36,Y+65]
}
function cupBack(x,y){
 group(x,y,1,0,()=>{
  path('M-29 0 L-23 42 Q0 53 23 42 L29 0Z','#96a8c0',2.4)
  path('M-18 2 L-13 42 L-5 44 L-7 5Z','#e7f2fa',0)
  dot(0,0,30,'#d7e5ef',2,11);dot(0,0,26,'#354159',1.2,8)
 })
}
function cupFront(x,y){
 group(x,y,1,0,()=>{
  path('M-28 1 Q0 17 28 1 L27 10 Q0 25 -27 10Z','#e3edf6',1.8)
  path('M-21 39 Q1 47 21 39',null,1.3,'#677f95')
 })
}
function emptyCup(shoulder){
 // Wrist follows the rotating cup at one fixed local anchor, even on the two taps.
 const a=-Math.PI*E(558,567),shake=P(567,570,573)+1.2*P(579,582,585)
 let X=188-9*E(558,567)+5*shake,Y=540-31*E(550,560)+19*shake-4*P(573,577,581)
 let hand=[X-10*Math.cos(a),Y-10*Math.sin(a)]
 sleeve(shoulder,[138,548-10*E(550,560)],hand,17)
 group(X,Y,1,a,()=>{cupBack(0,-23);cupFront(0,-23)})
 grip(...hand,.96,a)
 if(shake>.46)ray(X+8,Y+3,39,1.77,2,ink,2.1)
}
function donation(x,y){
 let h=E(204,209)-E(213,226)
 group(x+60*(1-h),y-70-53*(1-h),1,0,()=>{
  stroke(68,-58,22,-24,26,'#a993c8',2)
  stroke(29,-30,24,-19,7,'#ede3ff',1.3)
  stroke(19,-23,0,-18,18,'#e1ab8a',1.6)
  line(5,-26,10,-20,1,'#975d50');line(9,-27,14,-21,1,'#975d50')
  if(F<211)coin(0,0)
  for(let d of [-1,1])stroke(d*9,-17,d*(13+10*E(210,213)),-1,6,'#e1ab8a',1.4)
 })
 if(F>=211){
  let t=clamp((F-211)/9),turn=.25+.75*Math.abs(Math.cos(t*Math.PI))
  group(x+7*Math.sin(Math.PI*t),y-70+70*t*t-9*P(220,222,225)-2*P(225,226,228),1,-.24*P(220,223,227),()=>{
   g.scale(turn,1);coin(0,0)
  })
 }
}
// Cup, star and the robot's fingertips are constrained by one trajectory.
function reachRest(t){
 let offer=E(308,332),ready=E(339,351)
 return [227+t-5*offer+3*ready-6*P(308,315,332),474-28*offer-9*ready-10*P(308,316,332)]
}
function transaction(t,shoulder){
 let raise=E(310,337),sag=E(421,434),hug=P(224,232,247)
 let x=159+35*raise-6*hug-9*sag,y=534-26*raise-8*hug+23*sag+2*P(220,221,225)
 let hand=[x-24,y+22]
 if(F<435){sleeve(shoulder,[138+10*raise,548-9*raise],hand,17);cupBack(x,y)}
 let a=E(351,366),grasp=E(367,372),up=E(372,379),pull=E(378,398)
 let cx=mix(x+3*up,249,pull)+t, cy=mix(y-35*up,429,pull)-8*P(379,388,398)
 if(F>=313){
  let offer=E(308,332),ready=E(339,351)
  let rest=reachRest(t)
  let wrist=pair(rest,[cx,cy-25],a)
  let joint=[267+t-17*offer-6*a+17*pull,503-14*offer+8*a-40*pull]
  arm([285+t-11*P(351,367,396)-9*P(307,315,324),469+9*P(351,367,396)+carBounce()],joint,wrist,12)
  if(F<346){
   if(F<314)steeringHand(...wrist,-1)
   else palm(...wrist,.84,-1.44*offer-1.48*ready,-1,w)
  }
 }
 if(F>=204&&F<237)donation(x,y)
 if(F>=237&&F<273)coin(x,y)
 if(F>=273)coin(cx,cy)
 if(F>=346)pinch(mix(225,cx,a),mix(462,cy,a),12+11*E(346,353)-9*grasp)
 if(F<435){cupFront(x,y);grip(...hand,.96,-.24)}
 if(F>=226&&F<235)sparkle(x+15,y-13,P(226,230,235)*.68)
}
