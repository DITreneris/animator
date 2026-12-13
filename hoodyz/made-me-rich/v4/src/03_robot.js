const poses=[null,'Ready','Trust me','Take the bill','Tug','High five','Driving','Lower shades','Recognition','Open hand','Take the coin','Reinvesting','Jackpot']
function arm(a,b,c,width=15){
 limb([a,b,c],width,w,2.4)
 let m=pair(b,c,.78)
 if(Math.hypot(m[0]-c[0],m[1]-c[1])>6)group(...m,1,Math.atan2(c[1]-b[1],c[0]-b[0]),()=>line(0,-width*.4,0,width*.4,2,'#869bb8'))
}
function pinch(x,y,spread=14,k=1,angle=0){
 group(x,y,k,angle,()=>{
  dot(0,-25,12,w,2.2,10)
  for(let d of [-1,1])limb([[d*5,-21],[d*spread,-13],[d*spread,-3]],7,w,1.55)
 })
}
function bot(m,opts={}){
 const fancy=m>=6, tilt=opts.tilt??([0,.02,-.16,-.06,.08,.08,0,-.08,-.14,-.07,-.15,-.08,.06][m])
 let sag=opts.sag??0,swing=opts.swing??0
 box(-43,38,86,103,27,w,4);dot(0,93,18,'#dbe6f5',3)
 if(fancy){
  for(let i=0;i<13;i++){
   let l=Math.sin(Math.PI*i/12)
   dot(-39+6.5*i+swing*l,53+(31+sag)*l,5.6,i%2?gold:'#f8ad15',1.8)
  }
  group(swing,99+sag,1,-swing*.035,()=>{
   dot(0,0,16,gold,2.6);dot(0,0,12,null,1,'#e29411');txt('$',0,7,20,ink,18,.4)
  })
 }
 group(0,0,1,tilt,()=>{
  let stick=opts.stick||0
  let speak=F>36?levels[F]:0
  if(speak>.17)dot(stick,-84,11+5*speak,'#79efff77',0)
  line(0,-51,stick,-84,5,ink);dot(stick,-84,9+1.7*speak,cyan,3)
  if(speak>.17)dot(stick,-84,5*speak,w,0)
  box(-78,-22,156,44,21,'#bfcddd',4);box(-69,-54,138,108,43,w,4)
  let follow=opts.look??(m>=6&&m<=11?-5:0)
  box(-56+follow*.36,-37,112,68,31,black,0)
  let gaze=opts.eyes??(['','tall','arches','tall','flat','arches','tall','arches','arches','arches','flat','arches','stars'][m])
  for(let d of [-1,1]){
   group(d*22+follow,fancy&&m!==12?-10:-4,1,0,()=>{
    if(gaze==='arches')path('M-11 5 Q0 -13 11 5',null,7,cyan)
    if(gaze==='tall'){dot(0,0,8,cyan,0,12);dot(-2,-5,2.6,w,0)}
    if(gaze==='flat')line(-8,0,8,0,6,cyan)
    if(gaze==='stars')path('M0 -16 L5 -6 L16 -5 L8 3 L10 15 L0 9 L-10 15 L-8 3 L-16 -5 L-5 -6Z',gold,0)
   })
  }
  if(fancy){
   let y=opts.shades??(m===12?-48:m===6?-20:12)
   group(0,y,1,0,()=>{
    line(-68,0,68,0,6,ink);line(-68,0,68,0,4,gold)
    for(let d of [-1,1])group(d*31,0,1,0,()=>{
     let p='M-26 -5 Q-17 -9 22 -6 Q29 -5 26 6 L23 17 Q21 26 12 26 H-13 Q-22 26 -25 17 L-28 4 Q-30 -3 -26 -5Z'
     path(p,'#1c203c',6);path(p,null,3.8,gold)
     line(-9,-1,-20,13,3.1,'#a8ccee');line(-1,-1,-12,13,1.6,'#a8ccee')
    })
   })
  }
 })
}
function wheelGrip(x,y,k=1,r=-.4){group(x,y,k,r,()=>{
 dot(0,0,29,null,12,29,ink);dot(0,0,29,null,5,29,'#3b4660')
 for(let i=0;i<3;i++)group(0,0,1,i*Math.PI*2/3,()=>line(0,0,0,26,6,ink))
 dot(0,0,9,'#27324e',2);dot(0,0,4,gold,0)
})}
// Drawn at native cast scale for isolated character assets.
function botPortrait(m){
 let L=[-58,119],R=[58,119],el=[-57,96],er=[57,96]
 for(let d of [-1,1])stroke(d*23,128,d*23,180,22,w,3)
 if(m===2){L=[-91,38];el=[-73,105]}
 if(m===3||m===4){L=m===3?[-96,91]:[-115,74];el=m===3?[-66,118]:[-76,82];R=m===3?[54,110]:[87,111]}
 if(m===5||m===12){L=[-112,-27];el=[-91,40];R=[108,m===5?1:-27];er=[87,41]}
 if(m>=6&&m<=8){L=[-105,62];el=[-70,106];R=m===7?[60,3]:[-57,86];er=m===7?[83,68]:[40,123]}
 if(m===9){L=[-119,51];el=[-73,100]}
 if(m===10||m===11){L=m===10?[-109,103]:[-106,8];el=m===10?[-74,78]:[-72,91]}
 bot(m,{swing:m===12?10:0,shades:m===7?8:undefined})
 arm([-39,75],el,L,17);arm([39,75],er,R,17)
 if(m>=6&&m<=8)wheelGrip(-81,74,.98)
 if(m===5||m===12||m===2||m===9)palm(...L,1,m===9?-1.35:-.25,-1,w)
 else if(m===3||m===4){bill(L[0]-29,L[1],.58,m===4?-.24:.12);dot(...L,8.5,w,2.6)}
 else if(m===10||m===11){
  coin(L[0],L[1]+31,1.31);pinch(L[0],L[1]+31,14,1.3)
 }else dot(...L,11,w,3)
 if(m===12||m===5)palm(...R,1,.26,1,w)
 else dot(...R,11,w,3)
 if(m===12){sparkle(-99,-63,1.06);sparkle(87,-81,1.56)}
}
