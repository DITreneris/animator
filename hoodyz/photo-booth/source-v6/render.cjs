const {createCanvas,Path2D}=require('@napi-rs/canvas'),fs=require('fs'),document={querySelector:()=>createCanvas(720,1280)}
eval(fs.readFileSync('lip.js','utf8')+fs.readFileSync("booth.js","utf8")+';for(let i of process.argv.length>2?process.argv.slice(2).map(Number):Array.from({length:450},(_,i)=>i)){frame(i);fs.writeFileSync("out/"+i+".png",c.toBuffer("image/png",96))}')
