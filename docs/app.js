/* SPDX-License-Identifier: MIT | Assets retain separate terms. See NOTICE.txt. */
const arm=document.querySelector('#arm'), spin=document.querySelector('#spin');
let frame=0, timer, start;
function rotate(n){
  frame=((n%72)+72)%72;
  arm.src='frames/'+String(frame).padStart(2,'0')+'.webp';
  arm.setAttribute('aria-valuenow',frame*5);
}
function stop(){
  clearInterval(timer);timer=null;
  spin.textContent='▶ Rotate';spin.setAttribute('aria-pressed','false');
}
spin.onclick=()=>{
  if(timer)return stop();
  timer=setInterval(()=>rotate(frame+1),95);
  spin.textContent='Ⅱ Pause';spin.setAttribute('aria-pressed','true');
};
arm.onpointerdown=e=>{stop();start=[e.clientX,frame];arm.setPointerCapture(e.pointerId)};
arm.onpointermove=e=>{if(start)rotate(start[1]+Math.round((e.clientX-start[0])/5))};
arm.onlostpointercapture=()=>{start=null};
arm.onkeydown=e=>{
  if(['ArrowRight','ArrowLeft','Home','End'].includes(e.key)){
    e.preventDefault();stop();
    rotate({ArrowRight:frame+1,ArrowLeft:frame-1,Home:0,End:71}[e.key]);
  }
};
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
const form=document.querySelector('form'), out=document.querySelector('output'), math=document.querySelector('#math');
function compute(){
  const [target,motor,eff]=Array.from(form.elements,x=>x.valueAsNumber);
  const ratio=target/(motor*eff/100);
  if(!(target>0&&motor>0&&eff>0&&eff<=100&&isFinite(ratio)&&ratio>0)){
    out.value='—';math.textContent='Enter positive values. Efficiency cannot exceed 100%.';return;
  }
  out.value=(ratio<.01||ratio>99999?ratio.toExponential(2):ratio.toFixed(2))+' : 1';
  math.textContent=ratio<1?'Below 1:1. No reduction required for torque alone.':target+' ÷ ('+motor+' × '+eff/100+')';
}
form.oninput=compute;form.onsubmit=e=>e.preventDefault();compute();
function mark(){document.querySelectorAll('nav a:not(.brand)').forEach(a=>a.classList.toggle('active',a.hash===(location.hash||'#top')))}
window.onhashchange=mark;mark();
