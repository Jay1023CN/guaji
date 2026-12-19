'use strict';
const $ = id => document.getElementById(id);
const pet = $('pet'), home = $('home'), say = $('say'), sound = $('sound');
const counts = [6,8,8,4,5,8,6,6,6];
const messages = ['','','','嗨，见到你啦！','呱，起飞！','晕乎乎的…','再摸一下嘛','让我画两笔','嗯…仔细看看'];
const rates = [210,82,82,155,125,155,190,150,180];
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
let audio, enabled=false, press, action, direction, lastTap=-1000;
let hideTimer, idleAt=performance.now()+10000;
function speak(text) {
  clearTimeout(hideTimer);
  say.textContent=text;
  say.hidden=false;
  hideTimer=setTimeout(()=>say.hidden=true,1750);
}
function chirp(row) {
  if(!enabled || !audio) return;
  const osc=audio.createOscillator(), volume=audio.createGain(), t=audio.currentTime;
  osc.type='sine';
  osc.frequency.setValueAtTime(row===4?290:460,t);
  osc.frequency.exponentialRampToValueAtTime(row===4?850:270,t+.15);
  volume.gain.setValueAtTime(.0001,t);
  volume.gain.exponentialRampToValueAtTime(.085,t+.02);
  volume.gain.exponentialRampToValueAtTime(.0001,t+.19);
  osc.connect(volume).connect(audio.destination);
  osc.start(t);osc.stop(t+.2);
}
sound.onclick=()=>{
  if(!window.AudioContext) return speak('这里暂时不能发声');
  audio ||= new AudioContext();
  audio.resume();
  enabled=!enabled;
  sound.textContent=enabled?'声音开':'声音关';
  sound.setAttribute('aria-pressed',String(enabled));
  chirp(3);
};
function play(row, text=messages[row]){
  const now=performance.now();
  action={row,start:now,end:now+rates[row]*counts[row]*(row===7?3:1)};
  idleAt=now+12000;
  if(text) speak(text);
  chirp(row);
}
function frame(row,col){
  const key=row+'-'+col;
  if(pet.dataset.pose===key) return;
  pet.dataset.pose=key;
  pet.style.backgroundPosition=(100*col/7)+'% '+(10*row)+'%';
}
function follow(x,y){
  const b=pet.getBoundingClientRect();
  const dx=x-b.left-b.width/2, dy=y-b.top-b.height*.43;
  const distance=Math.hypot(dx,dy);
  if(distance>b.width*1.85 || distance<7) {direction=null;return}
  const angle=(Math.atan2(dx,-dy)*8/Math.PI+16)%16;
  if(direction==null || Math.abs((angle-direction+24)%16-8)>.62)
    direction=Math.round(angle)%16;
}
function move(x){
  const margin=Math.max(home.offsetWidth*.58,92);
  home.style.left=Math.max(margin,Math.min(home.parentElement.clientWidth-margin,x))+'px';
}
function release(){
  if(press) clearTimeout(press.timer);
  press=null;direction=null;
}
pet.onpointerdown=e=>{
  if(!e.isPrimary||e.button!==0||press)return;
  pet.setPointerCapture(e.pointerId);
  const b=pet.getBoundingClientRect();
  press={id:e.pointerId,x:e.clientX,y:e.clientY,left:b.left+b.width/2,head:e.clientY<b.top+b.height*.49};
  press.timer=setTimeout(()=>{press.held=true;play(6)},520);
};
window.addEventListener('pointermove',e=>{
  if(!e.isPrimary)return;
  idleAt=performance.now()+12000;
  if(!press){follow(e.clientX,e.clientY);return}
  const dx=e.clientX-press.x;
  if(!press.drag && Math.hypot(dx,e.clientY-press.y)>9){
    press.drag=true;clearTimeout(press.timer);say.hidden=true;action=null;
  }
  if(press.drag){
    press.row=e.clientX<(press.prev??press.x)?2:1;
    press.prev=e.clientX;move(press.left+dx);
  }
});
pet.onpointerup=e=>{
  if(!press||e.pointerId!==press.id)return;
  const {drag,held,head}=press;
  release();
  if(drag){play(4,'站稳啦！');return}
  if(held)return;
  const now=performance.now();
  if(now-lastTap<310) {play(5);lastTap=-1000}
  else {play(head?3:4);lastTap=now}
};
pet.onpointercancel=pet.onlostpointercapture=release;
window.addEventListener('blur',release);
document.documentElement.onpointerleave=()=>direction=null;
window.onresize=()=>move(home.parentElement.clientWidth/2);
pet.onclick=e=>{if(e.detail===0)play(3)};
pet.onkeydown=e=>{
  if(['ArrowLeft','ArrowRight'].includes(e.key)){
    e.preventDefault(); const right=e.key==='ArrowRight';
    move(home.offsetLeft+(right?36:-36));play(right?1:2);
  }
  if(e.key==='ArrowUp'){e.preventDefault();play(4)}
};
document.querySelectorAll('[data-row]').forEach(b=>b.onclick=()=>play(Number(b.dataset.row)));
function tick(now){
  if(press?.drag) frame(press.row,Math.floor(now/82)%8);
  else if(action && now<action.end){
    const {row,start}=action;
    frame(row,Math.floor((now-start)/rates[row])%counts[row]);
  } else if(direction!=null) frame(9+Math.floor(direction/8),direction%8);
  else if(!reduced && !press && now>=idleAt) {play(6,"还在吗？");idleAt=Infinity;}
  else frame(0,reduced?0:Math.min(5,Math.floor((now%3600)/205)));
}
speak('嗨，我是呱叽！');
setInterval(()=>{if(!document.hidden)tick(performance.now())},32);
