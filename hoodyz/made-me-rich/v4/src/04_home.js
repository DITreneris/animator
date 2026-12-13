function room(){
 box(0,0,450,800,0,grad('#fff1cd','#ffac76'),0)
 // A window, shelves and desk share a single warm wall.
 box(254,182,183,258,5,'#c7735b',0)
 box(250,177,183,254,5,'#fffae9',2.4,'#78483d');box(262,189,159,230,1,grad('#4faaf8','#baf7ff'),2,'#ac654e')
 dot(373,237,27,'#fff2a1',0)
 for(let x of [278,293,310,394,407])dot(x,x<350?263:281,x===293?14:10,'#f1ffff',0,9)
 for(let i=0;i<7;i++){
  let h=58+36*Math.sin(i*2);box(263+22.4*i,418-h,22.4,h,0,'#83bcdb',0)
 }
 line(341,189,341,418,9,w);line(264,304,419,304,9,w)
 box(242,421,198,13,3,'#fff4d8',2,'#935944')
 box(-9,321,58,8,2,'#c3845b',1.8,'#995644')
 for(let i=0;i<3;i++)box(3+i*11,274+i*4,11,46-i*4,1,['#769783','#ffb754','#cc6666'][i],1.2,'#8e5e4d')
 line(0,482,450,482,3,'#e9946a')
}
function desk(){
 box(-7,514,470,300,0,'#bb6941')
 box(-7,526,468,144,0,'#8e4d3e',0)
 box(-7,514,470,122,0,grad('#fce9b9','#ffb966'))
 box(-7,636,470,18,3,'#e58e47')
 for(let x of [35,265]){line(x,615,x+47,615,2,'#eb9754');line(x+37,620,x+66,620,2,'#eb9754')}
 line(19,692,438,692,3,'#a65436')
}
function laptop(){
 dot(283,584,115,'#8c483a48',0,9)
 path('M198 576 L190 486 Q189 473 202 473 H355 Q369 473 367 487 L359 576Z','#9aafca')
 path('M196 490 Q195 479 204 479 H354',null,3,'#d7e3eb')
 dot(279,524,14,'#deedf8',2);box(174,574,206,11,5,'#d4deed')
 line(263,578,292,578,4,grey)
}
function screen(){
 box(0,0,450,800,0,grad('#ffdda7','#cb8466'),0)
 box(-5,498,465,320,0,'#f5ae67',0)
 dot(225,578,222,'#89443155',0,15)
 box(18,226,414,324,20,'#62718d',5);box(30,239,390,296,14,black,3);box(2,550,446,26,11,'#d7e3ef',4)
 line(185,557,265,557,6,grey)
 for(let i=0;i<4;i++)line(56,386+i*36,392,386+i*36,1,'#33526b')
 for(let i=0;i<8;i++)line(56+i*48,372,56+i*48,501,1,'#253d54')
 let s=P(87,89,93)+P(96,98,102)+P(105,107,112)
 txt(F<87?'$100':F<96?'$1K':F<105?'$10K':'$1,000,000',225,344,74+6*s,green,340+16*s,1.2)
 let pts=[[60,486],[117,453],[151,463],[211,418],[252,437],[321,382],[340,397],[386,358]]
 let u=2*E(80,87)+2*E(88,96)+3*E(97,105),p=pts[0]
 for(let i=1;i<=7;i++){let q=pair(p,pts[i],clamp(u-i+1));line(...p,...q,7,green);p=q}
 dot(...p,9+4*s,w,3,9+4*s,green)
 sparkle(95,277,1.1*P(104,108,117));sparkle(374,268,1.5*P(106,110,119))
}
// Fixed size after unfolding. The bill's two long edges share the same rotating grip points.
function billHands(L,R,tilt,unfold,bend,release,open){
 let x=(L[0]+R[0])/2,y=(L[1]+R[1])/2,k=1.60
 let A=[L[0]-7-114*release,L[1]+5+22*release],B=pair([R[0]+9,R[1]],[396-15*E(37,47),459],open)
 let theta=tilt*.5
 // Thumb closes over the bill while the curled fingertips sit behind it.
 let W=[A[0]-19,A[1]+7],V=[B[0]+18,B[1]]
 sleeve([-23,506],[24,509],W,34)
 group(W[0]-2,W[1]+1,1,-.12,()=>box(-9,-19,12,39,4,'#293c64',2.8))
 group(...A,1,theta,()=>{
  if(F<=60){
   path('M-25 -9 Q-22 -15 -10 -16 L4 -22 Q16 -25 18 -15 L21 6 Q21 19 6 22 L-11 23 Q-21 22 -25 16Z',skin,3)
  }else{
   path('M-25 -9 Q-19 -16 -12 -17 L1 -28 Q10 -35 14 -28 Q16 -23 10 -16 L6 -12 L23 -16 C35 -19 40 -8 33 -3 Q39 5 31 10 Q28 20 12 22 L-8 22 Q-18 20 -25 16Z',skin,3)
   line(33,-3,15,0,2.4,ink);line(30,10,14,11,2.2,ink)
  }
 })
 // Opposing fingers, one hidden by the note and one in front.
 arm([495,448],[444,463],V,29)
 group(...B,1,tilt,()=>{
  box(11,-17,13,34,4,'#d7e4f4',2.5)
  path('M18 -12 Q10 -18 1 -16 L-16 -8 Q-24 -4 -21 5 Q-17 10 -4 5 L6 11 L17 11Z',w,3)
 })
 group(x,y,1,tilt,()=>{
  let sx=.36+.64*unfold
  g.scale(sx,1)
  bill(0,0,k,0,bend)
  if(unfold<.95){
   let u=1-unfold
   path('M-84 -37 L'+(-84+45*u)+' -32 V33 L-84 37Z','#80db94',2)
   path('M84 -37 L'+(84-45*u)+' -32 V33 L84 37Z','#80db94',2)
  }
 })
 if(F<=60)group(...A,1,theta,()=>{
  path('M-19 -9 Q-13 -21 -3 -20 L10 -17 C22 -16 22 -1 12 0 L2 -1 Q-6 10 -14 10',skin,3)
  path('M-20 -7 L-9 -6 L-8 8 L-20 10Z',skin,0)
 })
 group(...B,1,tilt,()=>{
  let gap=14+10*open
  for(let d of [-1,1])limb([[11,d*6],[2,d*gap],[-13,d*(gap-3)]],12.5,w,2.7)
 })
 if(between(62,65))ray(A[0]+21,A[1]-36,13+2*(F-62),-.16,3,ink,3)
}
function handoff(){
 room();desk()
 let p=E(36,47),unfold=E(40,48),pull=E(46,51),r=E(60,65),t=P(51,55,60)
 let x=185+34*p+69*r-11*t+10*P(61,64,69),y=383+86*p-18*r+3*t
 let tilt=-.13*(1-p)+.035*t-.11*r
 // The stopper drops away while the note unfolds.
 stroke(-20,303,105,305,44,blue,3)
 pig(174,304-22*p,1.58,-.13-.16*p,true)
 grip(102,312-15*p,1.98,-.2,1)
 let plug=E(36,48)
 dot(178-98*plug,356+191*plug*plug-7*P(48,50,53),22,'#965036',3,10)
 const dx=1.60*49*(.36+.64*unfold)
 let pos=d=>[x+Math.cos(tilt)*d*dx,y+Math.sin(tilt)*d*dx]
 billHands(pos(-1),pos(1),tilt,unfold,5*(p-pull)+2*t,r,1-pull)
 if(F>=55)say('TRUST ME.',245,188,181,429,400,.78)
}
function home(){
 if(F>=78&&F<120)return screen()
 if(between(36,65))return handoff()
 room()
 let start=F<36,cheer=F>=120
 let crouch=P(125,130,136),jump=P(130,141,153)+.33*P(153,157,162)
 let hy=378-5*P(14,21,28)+11*crouch-35*jump+3*P(3,10,19)
 let hx=111+4*jump
 let pose=start?(F<12?1:F<26?2:3):F<120?4:F<132?5:6
 // Both heads have clearance from the palms at contact.
 let rx=342+9*P(65,67,74),ry=393+8*P(23,28,34)-26*P(131,142,156)+6*P(125,130,136)
 group(hx,hy,.88,0,()=>{
  hoodie(228,6*P(132,137,142)-5*P(142,147,154))
  group(0,0,1,.14-.23*E(9,17)+.18*E(23,32)-.19*P(130,140,154),()=>{
   face(pose,{blink:between(10,11),talk:F<=28?levels[F]:0})
  })
 })
 let rM=start?(F<20?1:2):cheer?5:3
 group(rx,ry,.97,0,()=>bot(rM,{tilt:-.03-.19*P(18,26,35)+.12*P(66,69,75)+.13*jump,look:-4,stick:3*jump,eyes:between(66,77)?'arches':undefined}))
 let a=E(130,141),out=E(146,155),handY=466-143*a+31*out-9*P(155,158,162)
 if(cheer){
  let h=[169+46*a-7*out,handY],r=[287-52*a+25*out,handY+6*out]
  sleeve([hx+41,hy+82],[176+26*a,hy+114-56*a],h)
  sleeve([hx-43,hy+82],[43,hy+115-62*a],[50-26*a,473-152*a+12*out])
  palm(50-26*a,473-152*a+12*out,1.05,-.32,-1)
  arm([rx-37,ry+72],[268,ry+104-78*a],r,16)
  arm([rx+38,ry+72],[399,ry+109-66*a],[406+12*a,456-122*a],16)
  palm(406+12*a,456-122*a,1.04,.28,1,w)
  palm(...h,1.02,-.05-.23*out,1);palm(...r,1.02,.05+.25*out,-1,w)
  if(between(141,146))ray(225,312,24+2*(F-141),0,3,'#e5870b',5)
 }else{
  let u=P(19,28,40)
  if(start)arm([rx+36,ry+73],[rx+60,ry+111-33*u],[rx+58+22*u,ry+131-117*u])
  if(start&&F>=20)palm(rx+58+22*u,ry+131-117*u,.92,.4,1,w)
  else if(start)dot(rx+58+22*u,ry+131-117*u,10,w,2.6)
  if(start){
   arm([rx-37,ry+75],[rx-59,ry+101],[rx-62,ry+126])
   for(let d of [-1,1])sleeve([hx+d*43,hy+77],[hx+69*d,481],[hx+35*d,491-8*P(2,9,16)])
   pig(hx-3,472-7*P(2,9,16),.94,-.09+.10*E(21,35))
   for(let d of [-1,1]){
    let v=[hx+35*d,491-8*P(2,9,16)]
    grip(...v,1.08,-d*.15,d)
   }
  }else{
   arm([rx-36,ry+72],[rx-43,ry+90],[rx-48,ry+116])
   for(let d of [-1,1])sleeve([hx+d*43,hy+77],[hx+60*d,490],[hx+53*d,526])
   let X=284+8*P(66,68,73),Y=443+13*E(71,77)
   arm([rx+35,ry+68],[rx+54,ry+85],[X+42,Y-4])
   bill(X,Y,.83,-.12);for(let d of [-1,1])limb([[X+51,Y-5],[X+46,Y-5+7*d],[X+36,Y-4+6*d]],7,w,1.7)
  }
 }
 desk()
 if(!start){dot(87,558,56,'#9b553136',0,8);pig(86,528,.7,2.77,true)}
 laptop()
 if(start)say('MAKE ME RICH!',18,183,229,125,255,.43)
 if(between(66,77))say('TRUST ME.',234,195,188,336,300)
}
