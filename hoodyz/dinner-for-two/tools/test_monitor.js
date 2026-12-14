// Offline logic check. This harness exercises the emitted HTML and does not stand in for a browser layout test.
const { readFileSync }=require('node:fs'),vm=require('node:vm'),assert=require('node:assert')
const html=readFileSync('review/Dinner_for_Two_G4_1.html','utf8')
class Node {
 constructor(){this.value='';this.textContent='';this.children=[];this.classList={toggle(){}}}
 appendChild(c){this.children.push(c)}
 replaceChildren(){this.children=[]}
}
let elements=new Map([...html.matchAll(/ id="([a-z]+)"/g)].map(m=>[m[1],new Node()]))
let keys,raf,t=0
let scope=vm.createContext({
document:{getElementById:k=>elements.get(k),addEventListener:(event,cb)=>{keys=cb},createElement:()=>new Node()},
 Audio:class{pause(){} play(){return Promise.resolve()}},
 performance:{now:()=>t},cancelAnimationFrame(){},requestAnimationFrame:cb=>{raf=cb;return 5},
assert,console})
function run(s){return vm.runInContext(s,scope)}
for(let m of html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))run(m[1])
run("assert.equal(acts.length,66);assert.equal(beats.length,66);assert.equal(frames.length,504);assert.equal(pictures.length,504);assert(soundtrack.startsWith('data:audio/mpeg;base64,'))")
for (let i=0;i<504;i++){
 scope.i=i
 run("paint(i);assert.equal(f,i);assert(pictures[i].startsWith('data:image/webp;base64,'));assert(id('screen').src===pictures[i]);assert.equal(id('action').textContent,acts[frames[i].b]);assert(+beats[frames[i].b].in<=f && f<=+beats[frames[i].b].out);assert(!id('stats').textContent.includes('NaN'));assert(!id('note').textContent.includes('undefined'))")
}
run("step(1);assert.equal(f,0);step(-1);assert.equal(f,503);seek(338);step(1);assert.equal(f,339);step(-1,true);assert.equal(f,330);step(1,true);assert.equal(f,339);id('comment').value='Aš, \"OK\"';id('ok').onclick();assert(csvText().includes('Aš, \"\"OK\"\"'));seek(264);id('fail').onclick();assert(csvText().includes('F264'));id('clear').onclick();assert(!csvText().includes('F264'));id('marks').children[0].onclick();assert.equal(f,339);seek(0);play()")
for(let i=1;i<=504;i++){
 t=i*1000/30+.02;raf()
 assert.equal(run("f"),Math.min(i,503))
}
run("assert.equal(running,false);id('audio').onclick();assert(muted)")
console.log("PASS | 504 WebP slots, 66 ranges, 504 playback steps, final stop, step and jump, note recall, CSV escaping. Logic harness only.")

run("assert.equal(prior.length,31);for(let n=0;n<31;n++){seek(n);id('then').onclick();assert.equal(f,n);assert(id('screen').src===prior[n]);assert.notEqual(prior[n],pictures[n]);id('now').onclick();assert.equal(f,n);assert(id('screen').src===pictures[n])}seek(300);id('then').onclick();assert.equal(f,0);seek(31);assert(id('screen').src===pictures[31]);id('replay').onclick();")
for(let i=1;i<=48;i++){t+=1000/30+.02;raf();assert.equal(run('f'),Math.min(i,47))}
run("assert(!running);assert(!openingOnly);assert(old)")
console.log("PASS | 31 same-frame G3b / G4.1 comparisons. Opening playback stops at F047.")
