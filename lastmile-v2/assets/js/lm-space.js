/* Spatial sound: synthesized ambient beds that follow the scene on screen (city hum with cars passing
   left↔right, rain on the "problems" slide, wind high above the city, space hum on the globe) and
   a whoosh on every transition that sweeps in the direction of travel. All generated with WebAudio. */
(function(){
  let ac=null,out=null,beds={},cur=null;const L=()=>window.LMA||{master:.9,fx:1};
  function init(){if(ac)return;try{ac=new (window.AudioContext||window.webkitAudioContext)();}catch(e){return;}
    out=ac.createGain();out.gain.value=0;out.connect(ac.destination);
    const n=ac.sampleRate*4,buf=ac.createBuffer(2,n,ac.sampleRate);for(let c=0;c<2;c++){const d=buf.getChannelData(c);let b=0;for(let i=0;i<n;i++){const w=Math.random()*2-1;b=(b+.02*w)/1.02;d[i]=c?w*.5+b*3:b*3.4+w*.5;}}
    const src=()=>{const s=ac.createBufferSource();s.buffer=buf;s.loop=true;s.start(0,Math.random()*3);return s;};
    const mk=(type,f,q,g)=>{const s=src(),fl=ac.createBiquadFilter();fl.type=type;fl.frequency.value=f;fl.Q.value=q;const gn=ac.createGain();gn.gain.value=0;s.connect(fl);fl.connect(gn);gn.connect(out);return {gn,fl,g};};
    beds.city=mk('lowpass',420,.7,.55);beds.rain=mk('bandpass',2600,.5,.42);beds.wind=mk('bandpass',520,.9,.35);beds.space=mk('lowpass',140,1.2,.5);
    // rain drops crackle on top of the rain bed
    beds.drops=mk('highpass',4200,.7,.18);
    setInterval(()=>{const g=+out.gain.value;if(!g)return;if(cur==='city'&&Math.random()<.5)car();if(cur==='rain'&&Math.random()<.35)car(true);},2400);
    applyMaster();}
  function car(wet){const s=ac.createBufferSource();s.buffer=beds._b||(beds._b=(()=>{const n=ac.sampleRate*3,b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0);let x=0;for(let i=0;i<n;i++){x=(x+.04*(Math.random()*2-1))/1.04;d[i]=x*6;}return b;})());
    const f=ac.createBiquadFilter();f.type='bandpass';f.frequency.value=wet?900:300;f.Q.value=.8;const p=ac.createStereoPanner?ac.createStereoPanner():null;const g=ac.createGain();g.gain.value=0;
    s.connect(f);if(p){f.connect(p);p.connect(g);}else f.connect(g);g.connect(out);const t=ac.currentTime,dir=Math.random()<.5?-1:1,d=2.6;
    if(p){p.pan.setValueAtTime(-dir,t);p.pan.linearRampToValueAtTime(dir,t+d);}
    f.frequency.setValueAtTime((wet?900:300)*1.25,t);f.frequency.linearRampToValueAtTime((wet?900:300)*.8,t+d);
    g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.5,t+d*.5);g.gain.linearRampToValueAtTime(0,t+d);s.start(t);s.stop(t+d+.1);}
  function whoosh(dir){if(!ac)return;const s=ac.createBufferSource();s.buffer=beds._w||(beds._w=(()=>{const n=ac.sampleRate*1,b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1;return b;})());
    const f=ac.createBiquadFilter();f.type='bandpass';f.Q.value=1.4;const p=ac.createStereoPanner?ac.createStereoPanner():null;const g=ac.createGain();s.connect(f);if(p){f.connect(p);p.connect(g);}else f.connect(g);g.connect(out);
    const t=ac.currentTime;f.frequency.setValueAtTime(380,t);f.frequency.exponentialRampToValueAtTime(3200,t+.32);f.frequency.exponentialRampToValueAtTime(700,t+.7);
    if(p){p.pan.setValueAtTime(-.85*dir,t);p.pan.linearRampToValueAtTime(.85*dir,t+.7);}g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.22,t+.25);g.gain.exponentialRampToValueAtTime(.001,t+.75);s.start(t);s.stop(t+.8);}
  function applyMaster(){if(!ac)return;const A=L();const v=(A.master??.9)*(A.amb!=null?A.amb:.7)*(window.__spaceOff?0:1);out.gain.setTargetAtTime(v*.55,ac.currentTime,.3);}
  function setScene(el){if(!ac)return;let k=null;const h=el&&el.querySelector('.city-host'),gh=el&&el.querySelector('.globe-host');
    if(h){const w=+(h.dataset.weather||0),m=h.dataset.city;k=w===1?'rain':(m==='race'||m==='day'||m==='map'||(+(h.dataset.cam?JSON.parse(h.dataset.cam)[0][1]:0)>1500))?'wind':'city';}
    else if(gh)k='space';cur=k;const t=ac.currentTime;
    const lv={city:{city:1},rain:{rain:1,drops:1,city:.35},wind:{wind:1,city:.25},space:{space:1}}[k]||{};
    ['city','rain','wind','space','drops'].forEach(b=>beds[b].gn.gain.setTargetAtTime((lv[b]||0)*beds[b].g,t,.9));}
  const go=()=>{init();if(ac&&ac.state==='suspended')ac.resume();};
  addEventListener('pointerdown',go,{capture:true});addEventListener('keydown',go,{capture:true});
  let last=0;document.addEventListener('lm:slide',e=>{go();const n=e.detail.n;whoosh(n>=last?1:-1);last=n;setTimeout(()=>setScene(e.detail.el),300);});
  document.addEventListener('lm:mixer',applyMaster);setInterval(applyMaster,1500);
  addEventListener('keydown',e=>{if(e.key==='a'||e.key==='A'||e.key==='ա'){window.__spaceOff=!window.__spaceOff;applyMaster();}});
  window.LMSPACE={whoosh,setScene,toggle:()=>{window.__spaceOff=!window.__spaceOff;applyMaster();}};
})();
