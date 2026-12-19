const vm=require("node:vm"),fs=require("node:fs"),assert=require("node:assert/strict");
const pet={style:{},dataset:{},setPointerCapture(){},getBoundingClientRect(){return {left:300,top:200,width:200,height:200}}};
const home={style:{},offsetWidth:200,parentElement:{clientWidth:800}};
const elements={pet,home,say:{},sound:{}};
let now=0,hold;
const events={},document={documentElement:{},getElementById:id=>elements[id],querySelectorAll:()=>[]};
const ctx={document,performance:{now:()=>now},matchMedia:()=>({matches:false}),window:{addEventListener:(key,f)=>events[key]=f},setInterval:f=>events.tick=f,setTimeout:(f,t)=>{if(t===520)hold=f;return f},clearTimeout:f=>{if(f===hold)hold=null}};
vm.runInNewContext(fs.readFileSync('dist/guaji.js','utf8'),ctx);
const event=(clientX,clientY)=>({clientX,clientY,isPrimary:true,pointerId:1,button:0});
function check(row,advance=0){now+=advance;events.tick();assert.equal(+pet.dataset.pose.split('-')[0],row)}
function tap(y){const e=event(400,y);pet.onpointerdown(e);pet.onpointerup(e)}
for(let i=0;i<16;i++){
 const t=i*Math.PI/8;
 events.pointermove(event(400+200*Math.sin(t),286-200*Math.cos(t)));
 check(9+Math.floor(i/8));assert.equal(+pet.dataset.pose.split('-')[1],i%8)
}
document.documentElement.onpointerleave();check(0);
tap(240);check(3);check(0,800);tap(330);check(4);now+=100;tap(330);check(5);
pet.onpointerdown(event(400,240));hold();check(6);pet.onpointerup(event(400,240));check(0,1200);
pet.onpointerdown(event(400,240));events.pointermove(event(290,240));check(2);assert.equal(hold,null);
events.pointermove(event(950,240));check(1);assert.equal(parseFloat(home.style.left),684);
pet.onpointerup(event(700,240));check(4);check(0,1000);
pet.onpointerdown(event(400,240));pet.onpointercancel();assert.equal(hold,null);
pet.onclick({detail:0});check(3);check(0,1000);
console.log('Passed gaze, leave, tap, double tap, hold, drag, boundary, cancel and keyboard tests.');
