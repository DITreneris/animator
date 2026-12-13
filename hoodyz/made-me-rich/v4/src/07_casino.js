function insert(){
 // F461 and F462 share the same coin radius, contact points and center, (249,436).
 box(0,0,450,800,0,grad('#39104b','#b93666'),0)
 box(16,190,418,544,40,'#d62247',6)
 box(35,207,380,489,28,'#690f38',5,gold)
 for(let i=0;i<12;i++)dot(57+30.5*i,229,7,(i+Math.floor(F/4))%2?w:gold,1)
 for(let x of [71,106,141])group(x,346,1,0,()=>{
  path('M0 -21 L12 0 L0 21 L-12 0Z','#bd264a',2,'#de4961')
 })
 box(121,500,256,99,16,gold,5)
 box(134,514,230,71,9,'#d98c12',2)
 box(149,527,200,43,14,ink,3)
 line(169,532,328,532,3,'#493852')
 for(let x of [146,352])dot(x,577,4,'#ffec93',1)
 let p=E(465,473),q=clamp((F-473)/7),l=E(473,482),Y=436+88*p
 let wrist=[249+63*l,Y-100-197*l]
 limb([[524,393],[357,484+5*p-195*l],wrist],52,w,9.6)
 clip(0,0,450,550,()=>coin(249,Y+105*q*q,4))
 pinch(wrist[0],wrist[1]+100,14+9*E(472,475),4)
 if(F>=479)for(let d of [-1,1])ray(249+d*133,549,18,d*1.57,3,w,4)
}
function casino(){
 if(F<483)return insert()
 const win=F>=518
 box(0,0,450,800,0,win?grad('#951d5e','#f54e58'):grad('#2d1649','#811453'),0)
 group(225,366,1,0,()=>{
  for(let i=0;i<18;i++)group(0,0,1,i*Math.PI/9+.008*(F-518),()=>{
   path('M0 0 L-45 530 H45Z',win?'#ffd03e63':'#b4589238',0)
  })
 })
 box(19,181,412,540,47,'#d92449',5);box(37,198,376,489,29,'#70153b',4,gold)
 for(let i=0;i<12;i++){
  dot(57+30.5*i,216,8,'#882a34',1.8)
  dot(57+30.5*i,215,6.6,win?(i+Math.floor(F/3))%2?gold:w:i%3===Math.floor(F/3)%3?w:'#ef963a',0)
 }
 box(35,242,380,183,12,'#20162e',4)
 for(let i=0;i<3;i++){
  let x=106+119*i,stop=[496,506,518][i],rem=stop-F
  let u=rem>0?.30*(rem>=4?rem-2:rem*rem/8):-.033*P(stop,stop+1,stop+3)
  box(x-56,254,112,159,12,'#fffcf0',5,rem<=0?gold:ink)
  clip(x-53,258,106,151,()=>{
   for(let j=-1;j<2;j++){let v=Math.floor(u)+j;txt(String((7+v+90)%9),x,378+(v-u)*148,123,v===0?red:blue,96,2)}
   for(let h of [258,399])box(x-56,h,112,11,0,'#2d18401a',0)
  })
  if(rem<=0)sparkle(x+36,273,1.35*P(stop,stop+3,stop+9))
 }
 for(let d of [-1,1])for(let i=0;i<5;i++){
  let t=F-524-i*4-(d===1?2:0)
  if(t>0){
   let u=t/(23+i),Y=779-(285+9*i)*Math.sin(Math.PI*Math.min(1,u))
   let X=225+d*(109+4*t+12*Math.sin(i*3+t*.2))
   bill(X,Y,.7+.14*Math.cos(i),d*(t*.18+i))
  }
 }
 let lift=E(519,526),j=P(518,525,534)+.79*P(531,538,547),k=P(513,517,520)
 let y=569+9*k-29*j
 group(225,y,1.68,0,()=>{
  for(let d of [-1,1])stroke(d*23,128,d*23,180,22,w,3)
  bot(12,{shades:11-58*E(518,524)-6*P(521,525,529),sag:4*k+6*P(524,530,534)-6*P(533,537,544),
   tilt:-.08+.14*j-.08*P(529,535,540),swing:10*P(522,531,538)-10*P(532,541,548),
   eyes:win?'stars':F>=512?'flat':'tall',stick:6*j,look:0})
  for(let d of [-1,1]){
   let X=d*(75+22*lift+6*j),Y=93-113*lift-6*j
   arm([d*40,75],[d*(64+12*lift),113-71*lift],[X,Y],16)
   if(lift>.3)palm(X,Y,1.03,d*.29,d,w)
   else dot(X,Y,11,w,2.5)
  }
 })
 if(win)for(let d of [-1,1]){
  sparkle(225+d*153,452+8*d,1.36*(P(523,528,535)+P(537,542,548)))
  sparkle(225+d*76,218,1.55*P(527,533,540))
 }
}
