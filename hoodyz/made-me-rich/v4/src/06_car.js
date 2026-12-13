function wheel(x,y,t){
 group(x,y,1,0,()=>{
  dot(0,0,48,'#121927',3);dot(0,0,41,'#292c3c',1)
  dot(0,0,36,'#bdcddd',2);dot(0,0,32,'#252938',2)
  dot(0,0,24,'#707789',1.8)
  for(let i=0;i<20;i++)group(0,0,1,t+i*Math.PI/10,()=>dot(0,-20,1.25,'#232a37',0))
  box(14,-15,11,30,3,'#e83131',1.4)
  for(let i=0;i<5;i++)group(0,0,1,i*Math.PI*2/5+t,()=>{
   path('M-6 -6 L-3 -21 L-11 -31 H-5 L0 -24 L6 -31 H12 L3 -20 L6 -6Z','#e7eff4',1.2)
  })
  dot(0,0,9,'#292e42',2);dot(0,0,5,gold,1.3);line(-3,-1,3,-1,.85,ink);line(0,-3,0,3,.85,ink)
 })
}
function passenger(x,y,hair,tone,dress,flip){
 let cheers=flip?P(296,304,319):P(274,285,304),sway=flip?Math.sin(F*.13):Math.sin(F*.17-1)
 let jolt=E(436,450)
 group(x+6*jolt,y-3*cheers+2*sway,.80,(flip?.10:-.11)+.04*sway+.13*jolt,()=>{
  box(-47,-67,94,152,42,hair,3);dot(0,-54,36,hair,3)
  box(-35,36,70,198,26,dress,3);stroke(0,25,0,46,16,tone)
  box(-35,-43,70,84,31,tone,3)
  path('M-39 -8 Q-58 -60 0 -64 Q52 -61 37 -9 Q10 -10 -10 -38 Q-21 -12 -39 -8Z',hair,3)
  for(let i of [-1,1]){
   dot(36*i,20,7,gold,1.5)
   group(15*i,4,1,0,()=>path('M-8 0 Q0 -11 8 0',null,3))
  }
  path('M-10 16 H11 Q0 37 -10 16','#a02944',2)
  if(!flip){
   let X=-69-8*cheers,Y=-8-13*cheers+4*sway
   limb([[-28,57],[-69,35],[X,Y]],14,tone,2)
   group(X,Y,1,-.16-.17*cheers+.08*sway,()=>{
    line(0,-31,0,0,6,ink);line(0,-31,0,0,3,w)
    path('M-12 -68 H12 L9 -37 Q0 -18 -9 -37Z','#f2faff',2.5)
    path('M-9 -56 L9 -53 L6 -37 Q0 -25 -6 -37Z',gold,0)
    line(-6,-62,-5,-47,2,w);line(-7,4,7,4,3,ink);dot(0,0,9,tone,2)
   })
  }else{
   let Y=12-17*cheers
   stroke(-22,64,-50,Y,14,tone)
   group(-49,Y,.88,-.54+.12*sway,()=>{
    for(let d of [-1,0,1])group(0,0,1,(.47+.075*sway)*d,()=>{
     box(-18,-74,36,75,1,'#64ce88',2);box(-13,-69,26,64,1,null,1,'#14634b')
     txt('$',0,-32,23,'#14634b')
    })
    dot(0,0,11,tone,2)
   })
  }
 })
}
function steeringHand(x,y,side,scale=1){
 group(x,y,scale,0,()=>{
  g.scale(side,1)
  path('M7 -6 Q5 -11 -3 -10 Q-11 -9 -10 -4 Q-12 0 -10 3 Q-11 8 -4 9 Q5 11 8 6 Q12 1 7 -6Z',w,2.1)
  path('M-9 -3 Q-6 -1 -3 -2 M-9 3 Q-6 4 -3 3',null,1.35,'#535f76')
  path('M2 -5 Q-4 -1 -1 3 Q2 5 6 1',w,1.55)
 })
}
function steeringWheel(){
 // Three spokes and a visible column. The rim occludes the far forearm.
 stroke(228,498,247,477,8,'#46536b',2)
 group(247,476,1,-.12,()=>{
  dot(0,0,20,null,8,23,ink);dot(0,0,20,null,3,23,'#4e5869')
  for(let d of [-1,1])stroke(d*17,-7,0,0,3,'#9dacbf',1.45)
  stroke(0,0,0,19,3,'#9dacbf',1.5)
  dot(0,0,7,'#263348',1.8);dot(0,0,3.8,gold,1)
 })
}
function carBounce(){return 4.4*P(256,262,267)-2*P(262,267,272)-3*E(435,448)}
function driver(){
 let nod=P(307,315,324),lean=P(351,367,396)
 let theta=-.02-.11*E(274,282)-.13*nod-.04*lean+.09*E(436,450)
 let x=314-9*nod-13*lean,y=424+6*nod+8*lean
 let drop=E(285,292),gallery=F<282?6:F<300?7:F<309?8:F<351?9:F<380?10:11
 group(x,y,.76,0,()=>bot(gallery,{tilt:theta,shades:-20+32*drop,
  swing:5*P(312,318,330)-4*P(365,374,385)+6*E(437,451),sag:3*nod,stick:6*lean+9*E(435,451),
  eyes:between(367,377)?'flat':F<285?'tall':'arches'}))
 // Steering contacts are derived from the wheel, then released individually.
 let a=E(278,285)-E(296,305),v=-20+32*drop
 let lens=[x+.76*(58*Math.cos(theta)-v*Math.sin(theta)),y+.76*(v*Math.cos(theta)+58*Math.sin(theta))]
 let palmPos=pair([264,488],lens,1-(1-a)**2);palmPos[1]=mix(488,lens[1],a**2)+8*Math.sin(a*Math.PI)
 let elbow=pair([317,510],[374,471],a);elbow[0]+=22*Math.sin(Math.PI*a);elbow[1]+=10*Math.sin(Math.PI*a);arm([x+31,y+55],elbow,palmPos,12)
 if(F<313)arm([x-29,y+45],[267,503],reachRest(0),12)
 steeringWheel()
 if(F<313)steeringHand(...reachRest(0),-1)
 if(a<.03)steeringHand(...palmPos,1)
 else if(a<.87)dot(...palmPos,8.2,w,2)
 else group(...palmPos,1,theta,()=>{
  path('M-2 9 Q-7 5 -4 1 L-6 -3 Q-7 -8 -2 -8 C6 -11 11 -4 9 2 Q11 9 4 11Z',w,2)
  path('M-6 -2 L1 -2 M-4 3 H1',null,1.65,'#536684')
 })
 if(F>=291&&F<=300)sparkle(lens[0]-13,lens[1]-4,.8*P(291,295,301))
}
function car(t){
 let bounce=carBounce()
 dot(392,679,252,'#2b334b6e',0,9)
 dot(376,675,197,'#1b243d44',0,8)
 dot(328,681,53,'#242842a0',0,5)
 group(0,bounce,1,0,()=>{
  box(240,430,330,119,42,'#202232',3)
  for(let x of [339,443]){box(x,397,55,104,15,'#2e3444');line(x+8,416,x+8,475,2,'#616d86')}
  passenger(304,329,'#efb547','#f4be90','#e73973',false)
  passenger(409,356,'#472534','#a35a39','#44d8d1',true)
  path('M200 537 L228 412 Q231 396 242 406 L259 520Z','#91c6db',4)
  line(208,499,228,425,5,w);line(240,411,256,504,6,'#354159')
  driver()
  // Red side silhouette, bumper and wheel well.
  path('M149 620 Q141 614 145 589 Q147 566 174 544 Q188 523 222 514 L306 509 Q355 503 421 498 L601 498 V650 H384 Q385 573 328 573 Q270 573 272 650 L164 650 Q151 649 149 620Z','#ef1c2a',3)
  path('M149 606 Q197 622 262 596 L253 643 L163 643Z','#a50c2c',1.1,'#920a1d')
  path('M152 647 H266 L260 655 H167Z','#232536',2)
  path('M161 596 Q201 604 251 585 L235 631 H168Z',black,2)
  for(let i=0;i<3;i++)line(171,605+8*i,232,599+8*i,2,'#454e65')
  path('M169 551 Q215 526 272 535 Q323 505 368 524 L454 513',null,5,'#ff8380')
  path('M164 583 Q215 595 264 573',null,3,'#b10125')
  group(225,557,1,-.37,()=>{
   dot(0,0,31,'#afc1d5',3,22);dot(0,0,24,w,2,16)
   dot(-2,-1,12,'#b2d8e9',1.5,12);dot(-2,-1,8,'#f8fffb',0)
   line(8,-7,14,2,2.5,'#d7e3ed')
  })
  path('M398 517 L391 615 Q390 634 410 634 H540',null,2,'#ae1023')
  line(394,642,565,642,5,'#9b0f26');box(416,531,32,7,3,'#881524',1)
  path('M163 566 L177 566 L176 577 L170 581 L165 577Z',gold,1.6)
  line(166,571,174,571,2,ink)
  line(162,586,196,586,4,'#ffb33a');line(203,585,230,581,4,w)
  path('M265 629 Q271 560 333 565 Q389 568 393 635',null,3,'#b5092a')
  path('M291 517 L290 500 H307 L307 517Z',black,2);box(269,491,34,17,8,red,2)
  line(276,495,293,495,2,'#ffacaa')
 })
 wheel(328,632,t/48)
 if(between(259,272)){
   sparkle(310,607,1.13*P(259,263,270))
   sparkle(353,642,.66*P(265,268,272))
 }
}
function street(){
 if(F>=549){
  let a=E(549,577)
  group(225,400,1+.79*a,0,()=>{
   g.translate(-225+94*a,-400-55*a)
   church();emptyCup(lead())
  })
  return
 }
 const t=198*(1-E(234,264))-190*E(435,461)
 let view=F>=451?[4,243+t,420]:F>=435?[1.77,310+t,425]:
 F>=419?[1.90,113,437]:F>=351&&F<399?[1.62,150,442]:
 F>=273&&F<306?[1.64,317,387]:F>=237&&F<273?[4.08,349-30*E(243,263),607]:
 F>=204&&F<237?[3.08,159,507]:[1,225,400]
 group(225,400,view[0],0,()=>{
  g.translate(-view[1],-view[2])
  church();let shoulder=F<435?lead():null
  if(F>=237)group(t,0,1,0,()=>car(t))
  transaction(t,shoulder)
 })
 if(between(399,418)){
  path('M287 573 L316 471 L314 573Z',w,3)
  box(167,569,227,54,14,w,3);line(291,570,310,570,6,w)
  txt('REINVESTING.',280,605,24,blue,197,.75)
 }
}
