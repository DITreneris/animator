fs.mkdirSync('out',{recursive:true})
fs.mkdirSync('art',{recursive:true})
function render(frame){
 F=frame
 reset(2.4)
 if(F<162) home()
 else if(F<462||F>=549) street()
 else casino()
 rail()
}
let args=process.argv.slice(2)
if(!args.length||args[0]==='sheets'){sheet(true);sheet(false)}
if(args[0]!=='sheets'){
 stage(1080,1920,2.4)
 const frames=!args.length?Array.from({length:600},(_,i)=>i):args.map(Number)
 for(let n of frames){render(n);save('out/'+n+'.png')}
}
