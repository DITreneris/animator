'use strict'
// Scene units 450 x 800. All frame numbers are zero-based, inclusive.
const {createCanvas,Path2D}=require('@napi-rs/canvas'),fs=require('fs')
let canvas,g,F=0
const levels=JSON.parse(fs.readFileSync('levels.json','utf8'))
const ink='#0c1020',blue='#182544',skin='#ffdfbf',w='#fffefa',gold='#ffd124',cyan='#27caff',brown='#3e2115',
 grey='#8293a8',red='#f32631',black='#0c1527',green='#53ed92',collar='#06101f',rose='#ffb099'
const mix=(a,b,t)=>a+(b-a)*t,clamp=x=>Math.max(0,Math.min(1,x)),ease=t=>clamp(t)**2*(3-2*clamp(t))
const E=(a,b)=>ease((F-a)/(b-a)),P=(a,b,c)=>E(a,b)-E(b,c),between=(a,b)=>F>=a&&F<=b
const pair=(A,B,t)=>A.map((a,i)=>mix(a,B[i],t))
function stage(width,height,scale=1){
 canvas=createCanvas(width,height);g=canvas.getContext('2d');reset(scale)
}
function reset(scale=1){g.setTransform(scale,0,0,scale,0,0);g.lineCap=g.lineJoin='round'}
function save(filename){fs.writeFileSync(filename,canvas.toBuffer('image/png'))}
function shape(fill,s=3,b=ink){if(fill){g.fillStyle=fill;g.fill()}if(s){g.lineWidth=s;g.strokeStyle=b;g.stroke()}}
function box(x,y,a,h,r,f,s,b){g.beginPath();g.roundRect(x,y,a,h,r);shape(f,s,b)}
function dot(x,y,a,f,s,h=a,b){g.beginPath();g.ellipse(x,y,a,h,0,0,7);shape(f,s,b)}
function path(d,f,s,b){let p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(s!==0){g.lineWidth=s||3;g.strokeStyle=b||ink;g.stroke(p)}}
function line(x,y,X,Y,r,col){g.beginPath();g.moveTo(x,y);g.lineTo(X,Y);shape(null,r,col)}
function group(x,y,k,r,fn){g.save();g.translate(x,y);g.scale(k,k);g.rotate(r);fn();g.restore()}
function grad(top,end){let z=g.createLinearGradient(0,0,0,800);z.addColorStop(0,top);z.addColorStop(1,end);return z}
function stroke(x,y,X,Y,r,col,s=2.6){line(x,y,X,Y,r+2*s,ink);line(x,y,X,Y,r,col)}
function txt(t,x,y,size,color=ink,max=400,weight=0){
 g.font='bold '+size+'px DejaVu Sans';g.textAlign='center';g.fillStyle=color
 if(weight){g.lineWidth=weight;g.strokeStyle=color;g.strokeText(t,x,y,max)}
 g.fillText(t,x,y,max)
}
function clip(x,y,width,height,fn){g.save();g.beginPath();g.rect(x,y,width,height);g.clip();fn();g.restore()}
function limb(points,width,color,r=2.3){
 for(const [size,col] of [[width+2*r,ink],[width,color]]){
  g.beginPath();g.moveTo(...points[0]);points.slice(1).forEach(p=>g.lineTo(...p));shape(null,size,col)
 }
}
function ray(x,y,r,ang,n=3,col=gold,thick=4){
 for(let i=0;i<n;i++)group(x,y,1,ang+(i-(n-1)/2)*.62,()=>line(0,-r,0,-r*1.52,thick,col))
}
function rail(){
 box(16,91,418,59,16,w,3);box(24,105,82,31,15,blue,1)
 dot(36,120,7.6,w,0);dot(36,121,5.9,skin,0);txt('HOODYZ',73,125,11,w,51,.6)
 txt('ME + MY AI',187,130,26,blue,143,.85)
 group(349,121,1+.065*P(296,300,306),0,()=>{
  box(-75,-19,150,38,19,gold,2.6);txt(F<296?'OUR MONEY':'ITS MONEY',0,7,21,ink,133,.75)
 })
}
function say(t,x,y,a,tip,end,alignment=.55){
 let base=x+a*alignment
 path('M'+(base-12)+' '+(y+48)+' L'+tip+' '+end+' L'+(base+12)+' '+(y+48)+'Z',w,3)
 box(x,y,a,54,14,w,3);line(base-7,y+53,base+7,y+53,6,w)
 txt(t,x+a/2,y+36,24,blue,a-26,.75)
}
function bill(x,y,k,r=0,bend=0){group(x,y,k,r,()=>{
 const edge=(X,Y,color,width)=>path('M-'+X+' '+(-Y)+' Q0 '+(-Y+2*bend)+' '+X+' '+(-Y)+' V'+Y+' Q0 '+(Y+2*bend)+' -'+X+' '+Y+'Z',color,width)
 edge(54,24,'#47ba79',3);edge(48,18,'#c7f6a7',1.8)
 for(let d of [-1,1])dot(d*41,bend*.42,3,'#298961',0)
 txt('$100',0,9+bend,25,'#103b32',68,.5)
})}
function pig(x,y,k,r,open=false){group(x,y,k,r,()=>{
 for(let d of [-1,1])box(d*24-8,20,16,24,5,'#ea7799',3)
 path('M-51 -6 q-10 -15 -15 -4 q-4 9 5 8 q6 -5 -8 -9',null,3)
 dot(0,0,53,'#ff9bb2',3,38);path('M14 -26 L22 -49 Q39 -43 38 -21','#ff9bb2')
 line(-20,-31,5,-31,5,ink);dot(29,-7,4,ink,0);dot(27,-9,1,w,0)
 dot(48,9,14,'#f3718e',3,10);for(let a of [44,52])dot(a,9,2,ink,0,4)
 path('M-42 -11 q3 -6 11 -9',null,3,'#ffdbdb');dot(24,5,6,'#ed748d',0,3)
 if(open)dot(0,34,21,ink,2,7)
})}
function coin(x,y,k=1){
group(x,y,k,0,()=>{dot(0,0,14,'#dc8525',1.5);dot(-.4,-1,12.5,gold,1,'#ae6f18')
path('M0 -11 L3 -4 L10 -4 L5 1 L6 8 L0 4 L-6 8 L-5 1 L-10 -4 L-3 -4Z','#1050b4',0)
path('M-10 -3 Q-9 -9 -4 -10',null,1.3,w)})}
function sparkle(x,y,k){if(k>0)group(x,y,k,0,()=>path('M0 -12 Q2 -2 10 0 Q2 2 0 12 Q-2 2 -10 0 Q-2 -2 0 -12',w,1))}
