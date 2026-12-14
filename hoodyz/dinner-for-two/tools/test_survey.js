/* Local automated DOM tests. These simulate the event sequences, not a particular browser or device. */
const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
function load(path){
 const html=fs.readFileSync(path,'utf8');
 const nodes=new Map();
 class Element {
  constructor(id){this.id=id;this.hidden=false;this.value='';this.textContent='';this.dataset={};this.currentTime=0;this.paused=true;this.readyState=1;this.ended=false;this.plays=0;this.listeners={};this.classList={toggle(){}};}
  addEventListener(what,cb){this.listeners[what]=cb;}
  emit(what){if(this.listeners[what])this.listeners[what]();if(this['on'+what])this['on'+what]();}
  play(){this.paused=false;this.plays++;this.emit('playing');this.emit('play');return Promise.resolve();}
  pause(){this.paused=true;this.emit('pause');}
 }
 for(const m of html.matchAll(/<([a-z]+)[^>]*? id="([a-zA-Z0-9_]+)"([^>]*?)>/g)){
   const el=new Element(m[2]);nodes.set(m[2],el);el.hidden=m[3].includes('hidden');el.disabled=m[3].includes('disabled');
 }
 const Btn=[...html.matchAll(/<button data-f="(\d+)"/g)].map(g=>{const el=new Element('F'+g[1]);el.dataset.f=g[1];return el;});
 const get=id=>{assert(nodes.has(id),'missing node '+id);return nodes.get(id);};
 let blob;
 const doc={getElementById:get,querySelectorAll:()=>Btn,body:new Element('body'),addEventListener(what,cb){doc[what]=cb;}};
 const scope=vm.createContext({document:doc,window:{scrollTo(){}},URL:{createObjectURL(b){blob=b;return 'blob:local';}},Blob,navigator:{clipboard:{writeText:async t=>doc.clip=t}}});
 const code=html.split('<script>')[1].split('</script>')[0];vm.runInContext(code,scope,{filename:path});
 return {html,get,doc,Btn,blob:()=>blob,run:s=>vm.runInContext(s,scope)};
}
(async()=>{
 const A=load('review/02_Perziura.html'),g=A.get;
 assert(!g('before').hidden&&g('more').hidden&&g('first').hidden);
 g('lock').onclick();g('finish').onclick();assert(!g('before').hidden);
 assert(!/dinner|hoody|servetėl|spageč|robot|žnypl|vakarien|tarkuo|padavėj|kištuk/i.test(A.html.replace(/data:video[^"]+/g,'')));
 g('go').onclick();assert(!g('screen').hidden);assert(g('first').hidden);
 A.doc.hidden=true;A.doc.visibilitychange();assert(g('film').paused);assert(!g('cont').hidden);
 A.doc.hidden=false;g('cont').onclick();assert.equal(g('film').plays,2);
 g('film').ended=true;g('film').emit('ended');assert(!g('first').hidden);assert(g('more').hidden);
 g('go').onclick();g('cont').onclick();assert.equal(g('film').plays,2);
 g('story').value='  ';g('story').oninput();assert(g('lock').disabled);g('lock').onclick();assert(g('more').hidden);
 g('story').value='Ąžuolas, "A"\nŽiūriu ėūš';g('story').oninput();assert(!g('lock').disabled);
 g('lock').onclick();assert(!g('more').hidden&&g('story').readOnly);g('story').value='THIS SHOULD NOT SHOW';
 g('q1').value='=2+2';g('q3').value='<i>tekstą</i>';g('finish').onclick();assert(!g('last').hidden);
 const csv=await A.blob().text();assert(csv.includes('Ąžuolas, ""A""\nŽiūriu ėūš'));assert(!csv.includes('THIS SHOULD NOT SHOW'));assert(csv.includes("'=2+2"));assert(csv.includes('<i>tekstą</i>'));
 await g('copy').onclick();assert.equal(A.doc.clip,g('out').textContent);assert(A.doc.clip.includes('Žiūriu ėūš'));
 console.log('PASS | First answer lock, controls, pause and CSV export in a simulated DOM');})().catch(err=>{console.error(err);process.exitCode=1;});
