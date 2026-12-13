const c=document.querySelector('canvas'),g=c.getContext('2d'),ink='#0d1020',blue='#182544',skin='#ffdfbf',w='#fffefa',gold='#ffd124',cyan='#27caff',brown='#402216'
function shape(fill,s=3,b=ink){if(fill){g.fillStyle=fill;g.fill()}if(s){g.lineWidth=s;g.strokeStyle=b;g.stroke()}}
function box(x,y,a,h,r,f,s,b){g.beginPath();g.roundRect(x,y,a,h,r);shape(f,s,b)}
function dot(x,y,a,f,s,h=a,b){g.beginPath();g.ellipse(x,y,a,h,0,0,7);shape(f,s,b)}
function path(d,f,s,b){let p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(s!==0){g.lineWidth=s||3;g.strokeStyle=b||ink;g.stroke(p)}}
function line(x,y,X,Y,r,col){g.beginPath();g.moveTo(x,y);g.lineTo(X,Y);shape(null,r,col)}
function group(x,y,k,r,fn){g.save();g.translate(x,y);g.scale(k,k);g.rotate(r);fn();g.restore()}
function txt(t,x,y,size,color=ink,max=400){g.font='900 '+size+'px DejaVu Sans';g.textAlign='center';g.fillStyle=color;g.fillText(t,x,y,max)}
function grad(top,end){let z=g.createLinearGradient(0,0,0,800);z.addColorStop(0,top);z.addColorStop(1,end);return z}
function ease(t){t=Math.max(0,Math.min(1,t));return t*t*(3-2*t)}
function curtain(){box(-120,-200,800,1250,0,grad('#ffd8b3','#e76360'),0);for(let x=-80;x<580;x+=74)path('M'+x+' -100 q24 280 -3 1020 l26 0 q-15 -600 4 -1020Z','#b534481e',0)}
let F=0
function arm(x,y,a,b,u,v){
 for(let [size,col] of [[36,ink],[29,blue]]){line(x,y,a,b,size,col);line(a,b,u,v,size,col)}
}
function head(mode,blink=false){
dot(-67,5,14,skin,4);dot(67,5,14,skin,4);box(-68,-69,136,135,58,skin,4)
path('M-65 9 C-91 13 -106 -5 -95 -28 Q-109 -60 -81 -77 Q-80 -113 -40 -116 Q-7 -144 31 -119 Q79 -117 81 -76 Q108 -62 94 -29 Q110 4 77 9 Q58 12 55 -14 Q40 -18 36 -39 Q18 -34 0 -49 Q-14 -34 -35 -39 Q-39 -15 -56 -14 Q-55 3 -65 9Z',brown,4)
for(let d of [-1,1]){
let x=d*28
if(blink&&mode>=2){line(x-14,6,x+14,6,5,ink)}else if(mode==2){dot(x,5,20,w,4,24);dot(x+4,10,7,ink,0,9);path('M'+(x-16)+' -26 q16 -15 32 0',null,5)}
else if(mode==3){dot(x+6*ease((F-286)/8)-5*E(330,342)+6*E(390,401),6,12,ink,0,13);box(x-15,-9,30,13,0,skin,0);line(x-16,3,x+16,3,4,ink);line(x-13,-11,x+13,-11,3,ink)}
else if(blink||mode==1)path('M'+(x-15)+' 7 q14 -22 30 0',null,5)
else{x+=6*(1-ease((F-65)/15));dot(x,3,11,ink,0,14);dot(x-3,-2,3,w,0)}
if(!mode&&F<39)path('M'+(x-10)+' '+(-17-6*P(3,19,30))+' q10 -7 20 0',null,3)
if(mode==1)dot(d*44,23,11,'#ffb19b',0,5)
}
if(F<34){
let o=lip[F]
if(o<.13)path('M-13 34 Q0 42 13 34',null,3)
else if(F<11||F>24)dot(0,37,8+2*o,'#852d41',3,3+8*o)
else group(0,32,1,0,()=>{g.scale(1,.24+.78*o);path('M-16 0 H16 Q14 16 0 16 Q-14 16 -16 0Z','#852d41',3)})
}
else if(mode==2)dot(0,43,12,'#882538',4,8)
else if(mode==3)line(-12,39,12,39,3,ink)
else path('M-19 30 L19 30 Q14 48 0 48 Q-14 48 -19 30Z','#852d41',3)
}
function bend(ang,lift,fn){
g.save();g.translate(0,211);g.rotate(ang);g.scale(1,1+lift/211);g.translate(0,-211);fn();g.restore()
}
function boy(m,tilt,blink){
box(-64,65,128,165,42,blue,4);box(-55,52,110,43,23,'#080e20',3)
let swing=photo?0:4*P(9,17,28)-4*P(28,38,53)+6*P(258,262,271)-3*P(271,277,286)+6*P(398,407,422)
for(let d of [-1,1])path('M'+12*d+' 91 q0 20 '+(swing+2*d)+' 37',null,4,w)
let pop=F>=255&&F<264?Math.sin((F-255)/9*Math.PI):0
group(0,-7*pop+6*ease((F-277)/8)+4*P(275,280,286),1+.065*pop,tilt,()=>head(m,blink))}
function bot(m,tilt){
box(-44,44,88,103,30,w,4);dot(0,94,18,'#d7e3ef',3)
for(let d of [-1,1]){
if(d>0&&F>=105&&F<192&& !photo)continue
if(d<0&&F>=315&&F<435)continue
let lift=d>0&&F<180?ease((F-36)/11)-ease((F-65)/13):0
let x=d*61+lift*(33+10*Math.sin(F*.48)),y=129-99*lift
for(let [n,color] of [[26,ink],[19,w]]){line(d*50,64,d*62+lift*24,96-lift*27,n,color);line(d*62+lift*24,96-lift*27,x,y,n,color)}
dot(x,y,12,w,3)
}
if(lip[F]&&F>32)dot(0,94,5+lip[F]*10,cyan,0)
group(m===4?15:0,0,1,tilt,()=>{
let wob=photo?0:7*Math.sin(F*.52)*Math.exp(-Math.abs(F-87)/17)+9*Math.sin((F-415)*.61)*P(413,416,429);line(0,-53,wob,-80,5,ink);dot(wob,-81,9,cyan,3)
box(-77,-21,154,44,19,'#bac9d9',4);box(-69,-54,138,108,44,w,4);box(-56,-34,112,65,29,'#080f20',0)
for(let d of [-1,1]){let x=d*24
if(m===4){group(x,-3,1,0,()=>path('M0 -19 Q3 -3 17 0 Q3 3 0 19 Q-3 3 -17 0 Q-3 -3 0 -19',gold,0))}
else if(m===1||m==2&&d<0)path('M'+(x-12)+' 2 q12 -18 24 0',null,7,cyan)
else if(m==3){let glance=F<129?-9:0;line(x-9+glance,0,x+9+glance,0,6,cyan)}
else{dot(x,-2,9,cyan,0,14);dot(x-2,-7,3,w,0)}
}})}
function rail(f){box(16,91,418,59,16,w,3);box(25,106,82,30,15,blue,1);dot(38,121,7,skin,2,7,w);txt('HOODYZ',74,125,10,w,49);txt('ME + MY AI',187,130,25,blue,143);box(274,102,151,38,19,gold,2.5);txt(f<146?'OUR PHOTO':'ITS PHOTO',349,128,20,ink,133)}
function say(t,x,y,a,tip,end){let base=x+a/2;path('M'+(base-16)+' '+(y+48)+' L'+tip+' '+end+' L'+(base+17)+' '+(y+48)+'Z',w,3);box(x,y,a,54,14,w,3);txt(t,base,y+36,23,blue,a-27)}
let photo=false
const E=(a,b)=>ease((F-a)/(b-a)),P=(a,b,c)=>E(a,b)-E(b,c)
function room(){
curtain()
box(-40,585,530,72,16,'#226e86',4);box(-40,640,530,220,15,'#164059',4)
for(let d of [0,1])group(d*450,0,1,0,()=>{g.scale(d?-1:1,1);path('M0 0 H106 Q86 178 11 450 L22 800 H0Z','#ad3044',3);path('M0 0 H70 Q55 212 0 358Z','#d7484b',2)})
}
function camera(){
box(109,-15,232,96,23,'#264e63',4);box(121,-17,208,87,18,blue,3)
for(let i=0;i<3;i++)dot(144+15*i,43,5,F>i*23?gold:'#525c74',1.5)
dot(225,35,34,'#7896a3',4);dot(225,35,26,ink,3);dot(225,35,17,'#17436c',0);dot(217,28,6,w,0)
box(272,23,47,24,7,'#fff6bd',2)
}
function star(x,y,r){group(x,y,r/20,0,()=>path('M0 -23 Q2 -2 17 0 Q2 3 0 23 Q-2 2 -17 0 Q-3 -3 0 -23',w,1))}
function thumb(x,y,k,angle){
group(x,y,k,angle,()=>{
path('M-16 -8 Q-14 -17 -2 -17 L5 -17 L11 -33 C14 -43 30 -40 30 -28 L26 -5 Q29 0 25 6 Q24 17 10 18 L-2 18 Q-16 17 -16 8 Z',skin,3)
path('M16 3 Q21 5 26 3 M16 11 Q20 13 23 11',null,1.9,'#a85e3d')
dot(19,-23,10,gold,1.7)
for(let d of [-1,1])dot(19+d*3,-25,1.4,ink,0,2)
path('M14 -21 Q19 -14 24 -21',null,1.7)
})
}
function duo(f,pose=0){
if(photo)curtain();else room()
let h=ease((f-59)/28),q=ease((f-72)/23),b=7*Math.sin(Math.PI*ease(f/35))+5*Math.sin(Math.PI*ease((f-69)/20)),n=8*q+5*Math.sin(Math.PI*ease((f-35)/31))
let lean=.094*P(2,17,35)-.035*P(35,47,63)-.045*P(65,71,79)+.051*q
group(122,417,1,0,()=>{for(let x of [-36,36])box(x-19,207,38,220,18,'#303856',4)
bend(lean,b,()=>{boy(f>=83?1:0,.12*h+.12*Math.sin(Math.PI*ease(f/31)),f>=44&&f<=46)
let t=ease((f-3)/12)-ease((f-29)/13)
arm(-52,99,-78,154,-77+75*t,206-84*t);dot(-77+75*t,206-84*t,17,skin,3)})})
box(264,798-129*h,118,180,13,'#e39730',4);box(256,793-129*h,134,19,9,gold,3)
let bx=323,by=605-129*h,tx=191+69*q,ty=620-84*q-28*Math.sin(Math.PI*q)
arm(175+110*lean,517-b*.51+53*lean,201+13*q+lean*101,572-24*q-24*Math.sin(Math.PI*q),tx,ty)
group(bx,by,1,0,()=>{for(let x of [-22,22])box(x-12,139,24,57,12,w,4)
let bow=photo?0:7*P(34,40,47)-6*P(48,55,61)+8*P(80,86,93)-3*P(90,94,100)
group(0,bow,1,0,()=>bot(pose||((f>30&&f<67)?1:0),pose==1?-.10:pose==2?.09:pose==4?-.07:-.08*Math.sin(f/12)))})
let show=ease((f-82)/10)
if(show>0)thumb(tx,ty,.72+.28*show+.09*Math.sin(Math.PI*show),.8*(1-show))
else dot(tx,ty,16,skin,3)
if(pose==4){star(411,429,13);star(283,446,9);star(400,534,8)}
}
function limb(x,y,a,b,u,v){
for(let [n,color] of [[25,ink],[18,w]]){line(x,y,a,b,n,color);line(a,b,u,v,n,color)}
}
function remote(x,y,k,press){
group(x,y,k,-.14,()=>{
box(-25,-60,50,102,13,blue,4);box(-17,-70,34,11,5,press>.4?'#f44':w,3)
dot(0,-31,17,'#fb4844',3);line(-8,-31,8,-31,4,w);line(0,-39,0,-23,4,w)
box(-14,-4,28,10,5,'#728396',2)
dot(1,28,21,w,3);line(13,17,6,-6-21*press,22,ink);line(13,17,6,-6-21*press,16,w)
if(press>.5)for(let d of [-1,0,1])line(19*d,-80,30*d,-95,5,'#ffce21')
})}
const crops=[[247,342,239],[262,366,199],[268,388,162]]
function picture(i,x,y,width,coords=crops[i]){
let [a,b,size]=coords
g.save();g.beginPath();g.rect(x,y,width,width*.83);g.clip()
let prev=F;F=115;photo=true
group(x,y,width/size,0,()=>{g.translate(-a,-b);duo(110,[1,2,4][i])})
photo=false;F=prev;g.restore()
}
function strip(){
box(-100,0,200,508,4,w,3)
for(let i=0;i<3;i++){picture(i,-91,9+159*i,182);box(-91,9+159*i,182,151,1,null,1.5)}
for(let i=-1;i<=1;i++)dot(i*13,492,4,i===0?'#ec5762':blue,0)}
function shots(){
let i=F<150?0:F<171?1:2,start=129+21*i,p=E(start,start+8),a=i?crops[i-1]:[0,255,460]
let coords=a.map((v,j)=>v+(crops[i][j]-v)*p)
box(0,0,450,800,0,grad('#254362','#0c1125'),0)
box(10,203,430,363,18,'#040815',3)
picture(i,19,213,412,coords)
dot(34,180,6,'#ff544d',0);txt('AUTO',81,187,17,w)
txt('0'+(i+1)+' / 03',387,187,17,w)
for(let d of [1,-1])for(let e of [1,-1]){let x=225+194*d,y=384+159*e;line(x,y,x-21*d,y,4,w);line(x,y,x,y-21*e,4,w)}
for(let j=0;j<3;j++){box(28+j*76,617,70,62,4,w,2);if(F>=143+j*21)picture(j,31+j*76,621,64);else dot(63+j*76,648,6,'#b4c6cf',0)}
let hit=P(start-3,start+1,start+7)
limb(365,824,381,773,355,705);remote(354,673+hit*6,1.26,hit)
let flash=F-start-12
if(flash>=0&&flash<4)box(19,213,412,342,0,'rgba(255,255,255,'+(.92-flash*.23)+')',0)
}
function magnifier(x,y,r){
line(x+r*.68,y+r*.68,x+r*1.52,y+r*1.52,r*.37,ink)
line(x+r*.68,y+r*.68,x+r*1.52,y+r*1.52,r*.22,'#ae5530')
dot(x,y,r,'#92e2f633',r*.13,r,ink);dot(x,y,r*.92,null,r*.045,r*.92,gold)
g.beginPath();g.arc(x,y,r*.77,3.54,4.52);shape(null,r*.075,w)
}
function reaction(){
room()
let wide=F>=285,drop=E(390,406),lift=E(315,338),k=wide?1:1.47,x=wide?134:213,y=wide?426:405
let raise=E(237,251)-.5*E(274,285)
group(x,y,k,0,()=>{
for(let d of [-1,1])box(d*36-19,207,38,220,18,'#303856',4)
let recoil=P(254,258,269), slouch=E(273,283),turn=P(284,300,319)
bend(.044*P(237,251,256)-.077*recoil+.052*turn-.045*drop,13*recoil-11*slouch-12*drop+6*P(394,401,409),()=>{
boy(F<255?1:F<277?2:3,F<255?.05:F>=285?-.12+.27*drop+.07*turn:0,[266,267,272,273].includes(F))
let px=35-51*drop+10*recoil,py=193-39*raise+59*drop+22*recoil+6*slouch
arm(-53,106,-73,188+14*drop,px-34,py);if(F<390)arm(53,106,82,193,px+34,py)
else{
let up=E(390,401),flip=E(402,413),sx=69+46*up+6*P(399,405,411),sy=181-118*up+11*P(407,411,416)-5*P(396,400,404)
arm(53,106,99,191-65*up,sx,sy)
thumb(sx,sy,.75+.61*up,Math.PI*flip-.14*P(398,402,407)+.10*P(411,414,419))
}
group(px,py,.67,.06+.19*drop,()=>{box(-57,-95,114,287,4,'#fffbef',3)
for(let d of [-1,1])if(d<0||F<390)dot(d*55,0,18,skin,3)})
})})
if(wide){
let b=F>=390?P(395,400,410):0
let wince=P(413,416,423),duck=13*wince+6*E(419,426)-7*P(298,310,320),shift=9*wince-7*P(314,332,345)
group(333,597,1,0,()=>{for(let a of [-22,22])box(a-12,139,24,84,12,w,4);group(shift,duck,1,0,()=>bot(F>=414?3:F<307?0:1,-.17+.28*b+.23*E(413,418)))})
if(F>=315){
let u=275-82*lift+39*drop-14*E(414,420),v=692-116*lift+131*drop+23*E(414,420)
limb(284+shift,661+duck,246,686-36*lift,u+44,v+44);magnifier(u,v,48);dot(u+45,v+45,13,w,3)
}
if(F>413&&F<424){let t=P(413,416,424);for(let i=0;i<3;i++)line(368+i*13,526+i*9,368+i*13+t*(8+i*4),526+i*9-t*20,5,ink)}
}
}
function proof(){
box(0,0,450,800,0,grad('#75d2e7','#f7e9ae'),0)
let h=E(345,355),z=E(351,361)
group(93,556,1.61,0,()=>{g.translate(85,-466);strip()})
let x=445-298*h,y=844-321*h
g.save();g.beginPath();g.arc(x,y,103,0,7);g.clip()
group(x,y,1+1.84*z,0,()=>{g.translate(-x+48*z,-y-38*z);group(93,556,1.61,0,()=>{g.translate(85,-466);strip()})})
g.restore();magnifier(x,y,109);dot(x+144,y+144,29,w,4)
if(F>=362)say("YOU'RE IN IT.",170,199,254,424,312)
}
function frame(t){
F=t>=435?0:t;g.setTransform(1.6,0,0,1.6,0,0);g.lineJoin=g.lineCap='round'
if(F<105){duo(F);camera()
if(F>92&&F<104)star(253,488,12*P(92,96,104))
if(F>=2&&F<39)say('ONE TOGETHER?',34,200,244,126,280);else if(F>=39&&F<75)say('SAY CHEESE!',192,226,217,310,395)}
else if(F<129){
let t=E(106,118),p=P(123,128,134)
group(198,421,1.82,0,()=>{g.translate(-323,-476);duo(110,F<119?3:2)
let x=389+17*t,y=651-103*t
limb(373,540,383,593,x,y+21);remote(x,y,.76,p)})
}
else if(F<195)shots()
else if(F<237){
box(0,0,450,800,0,grad('#84e0dc','#2ca9bb'),0);box(48,198,354,55,18,blue,4);box(85,221,280,14,6,ink,0)
g.save();g.beginPath();g.rect(0,228,450,600);g.clip();group(225,228-508*(1-E(195,218))+110*E(229,236),1,0,strip);g.restore()
let d=E(215,228),x=-48+187*d,y=806-235*d+110*E(229,236)
arm(-60,858,14,724,x,y);dot(x,y,28,skin,4)
}
else if(F<345||F>=390)reaction()
else proof()
rail(F)
if(t>=429&&t<=443){let flash=t<435?ease((t-429)/5):1-ease((t-435)/8);box(0,0,450,800,0,'rgba(255,255,255,'+flash+')',0)}
}
