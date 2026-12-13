// Named face keys are shared by the shot renderer and the acting sheets.
//                     gaze x,y    eyebrow y,angle,curve per side    head tilt
const moods=[null,
 ['Protective',  0, 7, -17,-.37, 5, -17, .37,5, .15],
 ['Hesitant',    6, 2, -13,-.30, 8, -24, .45,7,-.12],
 ['Suspicious',  8, 3,  -9, .18, 2, -11,-.27,2, .08],
 ['Trusting',    5, 1, -19,-.08, 7, -19, .08,7,-.06],
 ['Amazed',      5, 5, -24, .13,10, -24,-.13,10,.05],
 ['Ecstatic',    0, 0, -19,-.02, 6, -19, .02,6,-.13],
 ['Exhausted',  -2, 6, -12, .02, 4, -12,-.02,4, .18],
 ['Defeated',    2, 8, -13,-.46, 8, -13, .46,8, .26],
 ['Grateful',    3, 7, -19,-.34, 8, -19, .34,8, .11],
 ['Curious',     8,-3, -15, .12, 4, -26, .12,8,-.25],
 ['Recognition', 7,-1, -23, .05, 9, -23,-.05,9,-.08],
 ['Relieved',    0, 0, -16,-.25, 4, -16, .25,4, .1],
 ['Expectant',   0, 0, -18,-.03, 7, -18, .03,7,-.08],
 ['Confused',    7, 7, -14,-.38, 6, -24,-.14,8, .16],
 ['Horrified',   6, 7, -26, .13,12, -26,-.13,12,.02],
 ['Deadpan',     0, 3, -14,  0, 0, -14,  0,0,0]
]
function face(m,o={}){
 const row=moods[m],dx=o.dx??row[1],dy=o.dy??row[2]
 dot(-66,8,14,skin,4);dot(66,8,14,skin,4);box(-68,-69,136,135,58,skin,4)
 path('M-65 9 C-94 15 -106 -5 -95 -28 Q-109 -60 -81 -77 Q-80 -113 -40 -116 Q-7 -144 31 -119 Q79 -117 81 -76 Q108 -62 94 -29 Q110 4 77 9 Q58 12 55 -14 Q40 -18 36 -39 Q18 -34 0 -49 Q-14 -34 -35 -39 Q-39 -15 -56 -14 Q-55 3 -65 9Z',brown,4)
 for(let d of [-1,1]){
  const x=d*28+dx*.33, i=d<0?3:6
  if([6,9,13].includes(m))dot(d*44,23,11,rose,0,5)
  if(o.blink)line(x-11,6,x+11,6,4.7,ink)
  else if(m===6)group(x,7,1,0,()=>path('M-13 0 Q0 -23 13 0',null,5.2))
  else if(m===12||m===13||(m===14&&d<0))group(x,5,1,0,()=>{
   path(m===12?'M-14 -2 Q0 6 14 -2':'M-14 -3 Q0 12 14 -3',null,4.5)
  })
  else if(m===15){
   dot(x,5,20.5,w,4,23.5);dot(x+dx,5+dy,7,ink,0,8.5)
  }else{
   let wide=m===5||m===11||m===14,k=wide?1.18:m===9?.93:1
   let X=d*28+dx,Y=4+dy*.66
   if(m===3||m===7||m===16){
    let h=m===3?4:m===16?1:2
    group(X,h,1,m===3?-d*.21:m===7?d*.13:0,()=>{
     clip(-14,0,28,23,()=>{dot(0,Y-h,11.3,ink,0,12);dot(-3,4,2.1,w,0)})
     line(-15,0,15,0,4.3,ink)
    })
    if(m===7)group(X,23,1,d*.12,()=>path('M-8 -1 Q0 3 8 -1',null,2.2,'#b0786e'))
   }else{
    dot(X,Y,11.5*k,ink,0,14*k);dot(X-3*k,Y-5*k,3.2*k,w,0)
    if(m===9||m===11)dot(X+4,Y+3,1.9,w,0)
   }
  }
  group(x,row[i],1,row[i+1],()=>path('M-12 0 Q0 '+(-row[i+2])+' 12 0',null,m===15?5.5:4.2))
 }
 group(dx*.60,0,1,0,()=>{
  const lips='#8b2e3c'
  if(o.talk>.15){
   let wide=between(12,17)||between(24,28)
   let h=(wide?3:7)*o.talk+1.6
   dot(0,37,wide?13:10,lips,3.4,h)
   if(wide)line(-8,35,8,35,3.2,w)
  }else if(o.talk!==undefined&&between(5,27))line(-9,37,9,37,4,ink)
  else switch(m){
   case 1:path('M-11 38 Q-7 32 0 37 Q6 41 11 35',null,4);break
   case 2:dot(0,39,7,lips,3.5,5);break
   case 3:line(-8,37,13,35,4,ink);break
   case 4:path('M-14 32 Q0 49 14 32',null,4);break
   case 5:dot(0,40,9,lips,3.5,11);break
   case 6:case 11:
    group(0,32,m===6?1:.73,0,()=>{
     path('M-21 -2 H21 Q19 21 0 21 Q-19 21 -21 -2Z',lips,4)
     path('M-12 14 Q0 5 12 14 Q0 24 -12 14Z','#fa8794',0)
    });break
   case 7:path('M-11 39 Q0 35 13 40',null,4);break
   case 8:path('M-15 44 Q0 27 15 44',null,4);break
   case 9:path('M-9 36 Q-1 45 12 33',null,4);break
   case 10:dot(1,36,6,lips,3,5);break
   case 12:path('M-13 32 Q0 49 17 33 Q6 54 -13 32Z',lips,3);break
   case 13:path('M-19 30 Q0 56 19 30',null,4.5);break
   case 14:path('M-10 38 Q-4 34 9 39',null,4);break
   case 15:dot(1,43,12.5,lips,4,8);break
   default:line(-13,38,13,38,4,ink)
  }
 })
}
function hoodie(h=164,sway=0,patch=false){
 box(-62,58,124,h-58,32,blue,4);box(-56,50,112,43,23,collar,3)
 for(let d of [-1,1])path('M'+(d*12)+' 91 q0 20 '+(d*2+sway)+' 36',null,4.4,w)
 if(patch)group(-28,h-26,1,.25,()=>{
  box(-14,-10,28,20,2,'#a97e61',2)
  for(let d of [-1,1]){line(d*8,-13,d*8,-7,2,ink);line(d*8,7,d*8,13,2,ink)}
 })
}
function palm(x,y,k=1,angle=0,side=1,col=skin){
 group(x,y,k,angle,()=>{
  g.scale(side,1)
  path('M-9 11 Q-17 1 -18 -6 C-19 -11 -14 -12 -10 -7 L-8 -4 L-8 -17 C-8 -24 0 -26 2 -21 Q11 -24 11 -14 L11 4 Q10 15 1 16 Q-6 17 -9 11Z',col,2.6)
  line(2,-19,2,-10,1.7,ink)
 })
}
function sleeve(a,b,c,width=20){
 limb([a,b,c],width,blue,2.1)
 let u=pair(b,c,.88)
 group(...u,1,Math.atan2(c[1]-b[1],c[0]-b[0]),()=>box(-6,-width/2-1,8,width+2,3,'#283958',1.8))
}
function grip(x,y,k=1,angle=0,side=1){
 group(x,y,k,angle,()=>{
  g.scale(side,1)
  path('M-11 -7 Q-16 5 -7 11 Q1 16 10 8 Q15 2 11 -4 Q11 -12 3 -11 Q-7 -14 -11 -7Z',skin,2.5)
  path('M-1 -5 Q6 -10 10 -5',null,1.6,'#a8624f')
 })
}
