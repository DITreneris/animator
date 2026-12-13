function hoodyPortrait(m){
 let t=moods[m][9],x=0,y=0
 if(m===7||m===8){y=9;x=5}
 if(m===6||m===11)y=-6
 group(0,0,1,t*.3,()=>hoodie(173,0,[7,8,9,10,11,12,13,14,15,16].includes(m)))
 for(let d of [-1,1]){
  let tip=[d*64,163],el=[d*72,128]
  if(m===1||m===2){tip=[d*30,142];el=[d*73,138]}
  if(m===5||m===6||m===11){tip=[d*(m===6?116:84),m===6?-16:63];el=[d*(m===6?96:77),m===6?69:123]}
  if(m===4&&d>0){tip=[91,57];el=[83,118]}
  if(m===15){tip=[d*93,87];el=[d*85,138]}
  sleeve([d*49,93],el,tip,24)
  if(m===4&&d===1||m===6||m===15)palm(...tip,1.12,d*.3,d)
  else if(m>2)grip(...tip,1.18,0,d)
 }
 group(x,y,1,t,()=>face(m))
 if(m===1||m===2){
  pig(-2,120,.94,-.15)
  for(let d of [-1,1])grip(35*d,141,1.25,0,d)
 }
}
function asset(isH,m){
 group(0,0,1,0,()=>isH?hoodyPortrait(m):botPortrait(m))
}
function sheet(isH){
 let rows=isH?4:3,N=rows*4,labels=isH?moods.map(q=>q?.[0]):poses,who=isH?'Hoody':'AI'
 for(let i=1;i<=N;i++){
  stage(960,960,2.5)
  group(192,163,1,0,()=>asset(isH,i))
  save('art/'+who+'_'+String(i).padStart(2,'0')+'_'+labels[i].replaceAll(' ','_')+'.png')
 }
 stage(2000,rows*506+257)
 box(0,0,2000,rows*506+257,0,'#101929',0)
 box(53,53,246,74,37,gold,0)
 txt('HOODYZ',176,104,41,ink,184,1.8)
 txt(isH?'ME    /    16 EXPRESSIONS':'MY AI    /    12 POSES',762,107,48,w,824,1.5)
 txt('MY AI MADE ME RICH     /     V4',1648,102,31,'#ccd5e9',599)
 for(let i=1;i<=N;i++){
  let x=51+(i-1)%4*479,y=173+506*Math.floor((i-1)/4)
  box(x,y,458,485,28,isH?'#fff5df':'#d6f1ff',0)
  group(x+229,y+(isH?186:141),isH?1.24:1.32,0,()=>asset(isH,i))
  box(x,y+418,458,67,[0,0,22,22],'#263552',0)
  txt(String(i).padStart(2,'0'),x+46,y+463,28,gold);txt(labels[i],x+252,y+463,31,w,330)
 }
 save('RICH_v4_'+who+'.png')
}
