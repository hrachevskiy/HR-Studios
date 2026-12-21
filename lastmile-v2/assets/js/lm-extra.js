/* Last Mile · extra modules (new slides, interactions, sound) */
(()=>{'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const NS='http://www.w3.org/2000/svg';
const fmt=(v,d=0)=>{const s=Math.abs(v).toFixed(d).split('.');s[0]=s[0].replace(/\B(?=(\d{3})+(?!\d))/g,' ');return (v<0?'−':'')+s.join(',');};
const on=(ev,fn)=>document.addEventListener(ev,e=>fn(e.detail));

/* ---------- district data (2022 census, author's allocation of +27 lockers outside Kentron) ---------- */
const DIST=[
 ['Շենգավիթ',40.1500,44.4850,4],['Մալաթիա-Սեբաստիա',40.1739,44.4458,4],['Նոր Նորք',40.1990,44.5640,4],['Էրեբունի',40.1400,44.5300,4],
 ['Արաբկիր',40.2050,44.5050,3],['Աջափնյակ',40.2000,44.4620,3],['Քանաքեռ-Զեյթուն',40.2120,44.5340,2],['Ավան',40.2170,44.5800,2],['Դավթաշեն',40.2270,44.4930,1]];
window.LM_DIST=DIST;
(function(){const L=$('#n_map .mp-list');if(!L)return;
  DIST.forEach(([n,,,c],i)=>{const d=document.createElement('div');d.className='mp-it';d.dataset.i=i;d.innerHTML=`<span>${n}</span><div class="bar"><i style="--w:${c/4*100}%"></i></div><b>+${c}</b>`;L.appendChild(d);
    d.onmouseenter=()=>document.dispatchEvent(new CustomEvent('lm:district',{detail:i}));d.onmouseleave=()=>document.dispatchEvent(new CustomEvent('lm:district',{detail:-1}));});})();
on('lm:reveal',({el})=>{if(el.id==='n_map')$$('.mp-it .bar i',el).forEach((b,k)=>setTimeout(()=>b.style.width=b.style.getPropertyValue('--w'),300+k*120));});
on('lm:slide',({el})=>{if(el.id!=='n_map')$$('#n_map .mp-it .bar i').forEach(b=>b.style.width='0');});

/* ---------- journey: parcel along the path ---------- */
(function(){const sl=$('#n_journey');if(!sl)return;const p=$('#jrpath',sl),pc=$('.jr-parcel',sl);const L=p.getTotalLength();let raf;
  function run(){cancelAnimationFrame(raf);const t0=performance.now()+300,dur=3200;pc.style.opacity=1;
    (function f(now){let k=Math.max(0,Math.min(1,(now-t0)/dur));k=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;const q=p.getPointAtLength(k*L);
      pc.setAttribute('transform',`translate(${q.x},${q.y-58}) rotate(${Math.sin(now/180)*6})`);if(now-t0<dur+50)raf=requestAnimationFrame(f);})(performance.now());}
  on('lm:reveal',({el})=>{if(el===sl)run();});on('lm:slide',({el})=>{if(el!==sl){cancelAnimationFrame(raf);pc.style.opacity=0;}});})();

/* ---------- before / after ---------- */
(function(){const sl=$('#n_ba');if(!sl)return;const box=$('.ba',sl);
  function rnd(seed){return()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646;};}
  function city(after){const r=rnd(7);const W=1100,H=690;let g=`<svg class="ba-svg" viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice">`;
    for(let x=40;x<W;x+=78)for(let y=40;y<H;y+=78){const w=50+r()*14,h=50+r()*14;g+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="rgba(255,255,255,${.035+r()*.04})"/>`;}
    const hub=[W*.5,H*.52];g+=`<circle cx="${hub[0]}" cy="${hub[1]}" r="26" fill="rgba(0,229,255,.25)" stroke="#00E5FF" stroke-width="3"/><use href="#i-box" x="${hub[0]-15}" y="${hub[1]-15}" width="30" height="30" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/>`;
    const vans=after?14:20, lock=after?67:40;const pts=[];
    for(let i=0;i<lock;i++){const a=r()*6.283,d=120+r()*300;pts.push([hub[0]+Math.cos(a)*d*1.55,hub[1]+Math.sin(a)*d*.95]);}
    for(let i=0;i<vans;i++){const a=r()*6.283,d=90+r()*320;const x=hub[0]+Math.cos(a)*d*1.6,y=hub[1]+Math.sin(a)*d*.95;
      g+=`<path d="M${hub[0]} ${hub[1]} Q ${(hub[0]+x)/2+(r()-.5)*160} ${(hub[1]+y)/2+(r()-.5)*120} ${x} ${y}" fill="none" stroke="${after?'rgba(255,46,136,.45)':'rgba(255,46,136,.85)'}" stroke-width="${after?2:3}" stroke-dasharray="8 8"><animate attributeName="stroke-dashoffset" from="64" to="0" dur="${1.2+r()}s" repeatCount="indefinite"/></path>`;
      g+=`<use href="#i-van" x="${x-13}" y="${y-13}" width="26" height="26" fill="none" stroke="${after?'#B4FF39':'#FFC24B'}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>`;
      if(!after&&i%3===0)g+=`<use href="#i-x" x="${x+12}" y="${y-26}" width="16" height="16" fill="none" stroke="#FF2E88" stroke-width="3" stroke-linecap="round"/>`;}
    pts.forEach(([x,y],i)=>{g+=`<rect x="${x-9}" y="${y-9}" width="18" height="18" rx="4" fill="${after?'#B4FF39':'#FFC24B'}" opacity="${after?.95:.75}"${after?` style="filter:drop-shadow(0 0 8px #B4FF39)"`:''}/>`;});
    return g+'</svg>';}
  const A={t:'ԱՅՍՕՐ',c:'28 000',p:'40 000',l:'12 000',n:'40',cpd:'704,76',C:'56,38'},B={t:'ԱՌԱՋԱՐԿ',c:'20 160',p:'40 000',l:'19 840',n:'67',cpd:'632,77',C:'50,62'};
  function side(o,after){return `<div class="ba-side"><div class="ba-kv"><span>Կուրիերային առաքում</span><b class="${after?'':'hot'}">${o.c}</b></div><div class="ba-kv"><span>PUDO</span><b>${o.p}</b></div>
    <div class="ba-kv"><span>Փոստամատով</span><b class="${after?'hot':''}">${o.l}</b></div><div class="ba-kv"><span>Փոստամատներ, N</span><b class="${after?'hot':''}">${o.n}</b></div><div class="ba-kv"><span>Միջին CPD, դրամ</span><b>${o.cpd}</b></div>
    <div class="ba-big"><div class="lb2">ամսական ծախսեր</div><div class="num ${after?'l':'m'}">${o.C}<small style="font-size:30px"> մլն</small></div></div></div><div>${city(after)}</div>`;}
  $('.ba-a',sl).innerHTML=side(A,false);$('.ba-b',sl).innerHTML=side(B,true);
  let x=50,drag=false,anim;const set=v=>{x=Math.max(2,Math.min(98,v));box.style.setProperty('--x',x+'%');};set(50);
  const pos=e=>{const r=box.getBoundingClientRect();return (e.clientX-r.left)/r.width*100;};
  box.addEventListener('pointerdown',e=>{drag=true;cancelAnimationFrame(anim);box.setPointerCapture(e.pointerId);set(pos(e));e.stopPropagation();});
  box.addEventListener('pointermove',e=>{if(drag)set(pos(e));});box.addEventListener('pointerup',()=>drag=false);
  function sweep(){cancelAnimationFrame(anim);const seq=[[98,0],[98,600],[8,2400],[8,2900],[50,3900]];let t0=performance.now(),i=0,from=x;
    (function f(now){const [to,at]=seq[i];const prev=i?seq[i-1][1]:0;const k=Math.min(1,(now-t0-prev)/Math.max(1,at-prev));const e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;set(from+(to-from)*e);
      if(k>=1){from=to;i++;if(i>=seq.length)return;}anim=requestAnimationFrame(f);})(t0);}
  on('lm:reveal',({el})=>{if(el===sl)setTimeout(sweep,500);});})();

/* ---------- one number: particle morph ---------- */
(function(){const sl=$('#n_one');if(!sl)return;const cv=$('.pm-canvas',sl),cx=cv.getContext('2d');let W,H,P=[],raf,phase=0,running=false;
  function size(){const r=sl.getBoundingClientRect();W=cv.width=r.width*devicePixelRatio;H=cv.height=r.height*devicePixelRatio;}
  function sample(txt,fontPx,y){const o=document.createElement('canvas');o.width=W;o.height=H;const c=o.getContext('2d');c.fillStyle='#fff';c.textAlign='center';c.textBaseline='middle';
    c.font=`800 ${fontPx}px "Space Grotesk","Noto Sans Armenian",sans-serif`;c.fillText(txt,W/2,y);const d=c.getImageData(0,0,W,H).data;const pts=[];const st=Math.max(3,Math.round(4*devicePixelRatio));
    for(let yy=0;yy<H;yy+=st)for(let xx=0;xx<W;xx+=st)if(d[(yy*W+xx)*4+3]>128)pts.push([xx,yy]);return pts;}
  let T1,T2;
  function targets(){const s=H/1080;T1=sample('56,38 մլն',230*s,H*.44);T2=sample('−5,76 մլն ֏',230*s,H*.44);}
  function init(){size();targets();const n=Math.max(T1.length,T2.length);P=Array.from({length:n},(_,i)=>({x:Math.random()*W,y:Math.random()*H,vx:0,vy:0,c:Math.random()}));}
  function goal(set){P.forEach((p,i)=>{const t=set[i%set.length];p.tx=t[0]+(Math.random()-.5)*1.5;p.ty=t[1]+(Math.random()-.5)*1.5;});}
  function burst(){P.forEach(p=>{const a=Math.random()*6.283,s=(8+Math.random()*26)*devicePixelRatio;p.vx+=Math.cos(a)*s;p.vy+=Math.sin(a)*s;});}
  function frame(){cx.fillStyle='rgba(3,6,13,.32)';cx.fillRect(0,0,W,H);const r=1.4*devicePixelRatio;
    P.forEach(p=>{p.vx+=(p.tx-p.x)*.045;p.vy+=(p.ty-p.y)*.045;p.vx*=.82;p.vy*=.82;p.x+=p.vx;p.y+=p.vy;
      cx.fillStyle=phase===2?(p.c<.75?'#B4FF39':'#00E5FF'):(p.c<.7?'#00E5FF':'#FF2E88');cx.fillRect(p.x,p.y,r*1.6,r*1.6);});
    raf=requestAnimationFrame(frame);}
  let tm=[];function seq(){tm.forEach(clearTimeout);tm=[];init();phase=1;goal(T1);cancelAnimationFrame(raf);cx.clearRect(0,0,W,H);frame();
    tm.push(setTimeout(()=>{burst();},2600));tm.push(setTimeout(()=>{phase=2;goal(T2);document.dispatchEvent(new CustomEvent('lm:sfx',{detail:'ding'}));},3000));}
  on('lm:reveal',({el})=>{if(el===sl){running=true;seq();}});
  on('lm:slide',({el})=>{if(el!==sl&&running){running=false;tm.forEach(clearTimeout);cancelAnimationFrame(raf);}});
  sl.addEventListener('click',()=>{if(running){burst();}});})();

/* ---------- scenario buttons on the live model ---------- */
(function(){const rs=$('#c-reset');if(!rs)return;const box=document.createElement('div');box.className='scn';
  const S=[['pes','Պեսիմիստական',20,15],['base','Բազային',28,11],['opt','Օպտիմիստական',30,11]];
  box.innerHTML=S.map(([k,t])=>`<button data-k="${k}">${t}</button>`).join('');rs.parentNode.insertBefore(box,rs);
  const set=(id,v)=>{const e=$('#'+id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));};
  box.querySelectorAll('button').forEach((b,i)=>b.onclick=e=>{e.stopPropagation();const [,,s,f]=S[i];
    const tgt={'c-s':s,'c-f':f,'c-d':100,'c-k':30};const from={};Object.keys(tgt).forEach(k=>from[k]=+$('#'+k).value);const t0=performance.now();
    (function g(now){const k=Math.min(1,(now-t0)/700),e2=1-Math.pow(1-k,3);Object.keys(tgt).forEach(id=>set(id,Math.round(from[id]+(tgt[id]-from[id])*e2)));if(k<1)requestAnimationFrame(g);})(t0);
    box.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));document.dispatchEvent(new CustomEvent('lm:sfx',{detail:'tick'}));});
  rs.addEventListener('click',()=>box.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x.dataset.k==='base')));})();

/* ---------- click highlight (tables + bar charts) ---------- */
document.addEventListener('click',e=>{
  const tr=e.target.closest('.tbl tbody tr, .tbl tr');const bar=e.target.closest('svg .br, svg .brh');
  $$('.hl-on').forEach(t=>{if((!tr||!t.contains(tr))&&(!bar||!t.contains(bar))){t.classList.remove('hl-on');$$('.hl-row,.hl-bar',t).forEach(x=>x.classList.remove('hl-row','hl-bar'));}});
  if(tr&&tr.querySelector('td')){const t=tr.closest('table');const was=tr.classList.contains('hl-row');$$('.hl-row',t).forEach(x=>x.classList.remove('hl-row'));
    if(!was){tr.classList.add('hl-row');t.classList.add('hl-on');document.dispatchEvent(new CustomEvent('lm:sfx',{detail:'tick'}));}else t.classList.remove('hl-on');}
  if(bar){const sv=bar.ownerSVGElement;const was=bar.classList.contains('hl-bar');$$('.hl-bar',sv).forEach(x=>x.classList.remove('hl-bar'));
    if(!was){bar.classList.add('hl-bar');sv.classList.add('hl-on');document.dispatchEvent(new CustomEvent('lm:sfx',{detail:'tick'}));}else sv.classList.remove('hl-on');}
},true);

/* ---------- sound design (WebAudio, no files) ---------- */
(function(){let ac;const ok=()=>{const b=$('#bMus');return !(b&&b.classList.contains('off'));};
  const ctx=()=>{if(!ac){try{ac=new (window.AudioContext||window.webkitAudioContext)();}catch(e){}}if(ac&&ac.state==='suspended')ac.resume();return ac;};
  function tone(f,dur,type='sine',vol=.05,glide=0,delay=0){const a=ctx();vol*=(window.LMA?LMA.fxg():1);if(vol<=0)return;if(!a||!ok())return;const t=a.currentTime+delay;const o=a.createOscillator(),g=a.createGain();o.type=type;o.frequency.setValueAtTime(f,t);
    if(glide)o.frequency.exponentialRampToValueAtTime(glide,t+dur);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+.008);g.gain.exponentialRampToValueAtTime(.0001,t+dur);o.connect(g).connect(a.destination);o.start(t);o.stop(t+dur+.02);}
  const S={tick:()=>tone(1800,.05,'square',.018),ding:()=>{tone(1318,.9,'sine',.05);tone(1975,1.1,'sine',.03,0,.07);tone(2637,1.2,'triangle',.015,0,.12);},
    rise:()=>tone(220,.5,'sine',.035,880),count:(n)=>{for(let i=0;i<n;i++)tone(2200+i*40,.035,'square',.01,0,i*.06);}};
  on('lm:sfx',k=>S[k]&&S[k]());
  document.addEventListener('pointerdown',ctx,{once:true});document.addEventListener('keydown',ctx,{once:true});
  const KEY=new Set(['s27','s34','n_one']);
  on('lm:reveal',({el})=>{const c=$$('.cnt',el).length;if(c){setTimeout(()=>S.count(Math.min(14,c*3)),350);}if(KEY.has(el.id))setTimeout(S.ding,1500);});})();
})();

/* ---------- 3D city scenes (map + chapter fly-through) ---------- */
(function(){if(!window.LM3D||!window.LM_CITY)return;const S=new Map();
  const READY=(LM3D.loadDEM?LM3D.loadDEM():Promise.resolve()).catch(()=>{});window.__cityReady=READY;
  {const warm=()=>{if(window.__noWarm)return;READY.then(()=>{try{const t=performance.now();LM3D.warmCity&&LM3D.warmCity();window.__warmMs=performance.now()-t;}catch(e){console.warn(e)}});};if('requestIdleCallback' in window)requestIdleCallback(warm,{timeout:2000});else setTimeout(warm,1200);}
  function get(host){if(S.has(host))return S.get(host);let sc;try{sc=new LM3D.CityScene(host,host.dataset.city);}catch(e){console.warn('3D off',e);S.set(host,null);return null;}
    {const lay=document.createElement('div');lay.style.cssText='position:absolute;inset:0;pointer-events:none;z-index:2';host.appendChild(lay);if(host.dataset.city==='map'&&host.closest('#n_map'))sc.addLabels(lay);else sc.addBeamLabels(lay);}
    S.set(host,sc);return sc;}
  document.addEventListener('lm:slide',e=>{const el=e.detail.el;S.forEach((sc,h)=>{if(sc&&!el.contains(h))sc.stop();});
    READY.then(()=>{if(!document.body.contains(el)||!el.classList.contains('active')&&el.dataset.cityAny!=='1'){}el.querySelectorAll('.city-host').forEach(h=>{const sc=get(h);if(!sc)return;if(window.LMCITY&&LMCITY.cfgFor)sc.set(LMCITY.cfgFor(h,el)||{});sc.start();});});});
  document.addEventListener('lm:district',e=>{S.forEach((sc,h)=>{if(sc&&h.dataset.city==='map')sc.setFocus(e.detail);});});
})();

/* ---------- globes + cinematic ---------- */
(function(){if(!window.LM3D)return;const WH=[[39.7,-75.5],[51.5,-0.12],[50.1,8.68],[45.46,9.19],[23.13,113.26],[55.75,37.62],[25.2,55.27]];const EVN=[40.18,44.51];
  const G=new Map();
  function globe(host){if(G.has(host))return G.get(host);let g=null;try{
    if(host.dataset.globe==='world'){g=new LM3D.GlobeScene(host,{focus:[47,12],offsetX:0,points:[[52.23,21.01,0xb4ff39,1],[48.85,2.35,0xb4ff39],[51.5,-0.12,0xb4ff39],[41.9,12.5,0xb4ff39],[40.4,-3.7,0xb4ff39],[50.85,4.35,0xb4ff39],[40.18,44.51,0xff2e88,1]],
      routes:[[[52.23,21.01],[48.85,2.35],0xb4ff39],[[52.23,21.01],[51.5,-0.12],0xb4ff39],[[52.23,21.01],[41.9,12.5],0xb4ff39],[[52.23,21.01],[40.4,-3.7],0xb4ff39],[[52.23,21.01],[50.85,4.35],0xb4ff39]],
      bars:[[52.23,21.01,61196,0xb4ff39,'61 196','InPost · Եվրոպա'],[39.5,-98.3,41000,0x00e5ff,'≈41 000','Amazon Locker · ԱՄՆ'],[40.18,44.51,67,0xff2e88,'40 → 67','Globbing · Երևան']],
      tour:[[22,16,5],[12,-96,5],[16,42,30]]});}
    else g=new LM3D.GlobeScene(host,{focus:EVN,points:[...WH.map(p=>[...p,0x00e5ff]),[...EVN,0xb4ff39,1]],routes:WH.map((w,i)=>[w,EVN,i%2?0x00e5ff:0xb4ff39])});
  }catch(e){console.warn('globe off',e);}G.set(host,g);return g;}
  let cineT=[],door=null,city=null;
  function cine(sl){cineT.forEach(clearTimeout);cineT=[];const L=[...sl.querySelectorAll('.cine-l')],C=[...sl.querySelectorAll('.cine-cap')],F=sl.querySelector('.cine-flash');
    L.forEach(l=>l.classList.remove('on'));C.forEach(c=>c.classList.remove('on'));
    const v=sl.querySelector('.cine-vid');const ch=sl.querySelector('.city-host');const dh=sl.querySelector('.door-host');
    if(!city){try{city=new LM3D.CityScene(ch,'dive');const lay=document.createElement('div');lay.style.cssText='position:absolute;inset:0;pointer-events:none;z-index:2';ch.appendChild(lay);city.addBeamLabels(lay);}catch(e){}}if(!door){try{door=new LM3D.DoorScene(dh);door.load();}catch(e){console.warn(e)}}
    if(v){try{v.currentTime=0;v.playbackRate=1;const pr=v.play();pr&&pr.catch(()=>{});}catch(e){}}L[0].classList.add('on');
    const at=(ms,f)=>cineT.push(setTimeout(f,ms));
    at(700,()=>C[0].classList.add('on'));
    at(4300,()=>C[0].classList.remove('on'));
    at(5900,()=>{F.classList.remove('go');void F.offsetWidth;F.classList.add('go');city&&city.start();L[1].classList.add('on');L[0].classList.remove('on');document.dispatchEvent(new CustomEvent('lm:sfx',{detail:'rise'}));});
    at(7000,()=>{v&&v.pause();C[1].classList.add('on');});
    at(10400,()=>{C[1].classList.remove('on');door&&door.start();L[2].classList.add('on');L[1].classList.remove('on');});
    at(11600,()=>{city&&city.stop();});
    at(12600,()=>{C[2].classList.add('on');document.dispatchEvent(new CustomEvent('lm:sfx',{detail:'ding'}));});}
  function stopCine(){cineT.forEach(clearTimeout);cineT=[];door&&door.stop();city&&city.stop();document.querySelectorAll('.cine-vid').forEach(v=>{try{v.pause()}catch(e){}});}
  document.addEventListener('lm:slide',e=>{const el=e.detail.el;G.forEach((g,h)=>{if(g&&!el.contains(h))g.stop();});if(el.id!=='n_cine')stopCine();
    if(el.id==='n_cine')cine(el);else el.querySelectorAll('.globe-host').forEach(h=>{const g=globe(h);g&&g.start();});});
})();

/* ---------- 3D locker (s23) ---------- */
(function(){if(!window.LM3D)return;let sc=null;const box=document.querySelector('.locker3d');if(!box)return;const sms=box.querySelector('.lk-sms'),cell=box.querySelector('.lk-cell'),pin=box.querySelector('.lk-pin');let tm;
  const cells=['C2','D3','B1','B5','A1','D6','C3'];
  document.addEventListener('lm:slide',e=>{const here=e.detail.el.contains(box);
    if(!here){sc&&sc.stop();sms.classList.remove('on');return;}
    if(!sc){try{sc=new LM3D.LockerScene(box.querySelector('.lk-host'),{onEvent:(k,c)=>{cell.textContent=cells[c%cells.length];pin.textContent=String(1000+((c*7919+4821)%9000));sms.classList.add('on');document.dispatchEvent(new CustomEvent('lm:sfx',{detail:'tick'}));clearTimeout(tm);tm=setTimeout(()=>sms.classList.remove('on'),2600);}});}catch(err){console.warn(err);return;}}
    sc.start();});
})();

/* ---------- auto-fit: keep content clear of the top bar / bottom HUD ---------- */
(function(){const AV=1080-112-118;
  function span(c){let top=1e9,bot=-1e9;[...c.children].forEach(k=>{const p=getComputedStyle(k).position;if(p==='absolute'||p==='fixed'||!k.offsetHeight)return;top=Math.min(top,k.offsetTop);bot=Math.max(bot,k.offsetTop+k.offsetHeight);});return bot>top?bot-top:0;}
  function fit(sl){const c=sl.querySelector(':scope>.canvas');if(!c||sl.dataset.fit)return;sl.dataset.fit='1';
    const kids=[...c.children].filter(k=>{const p=getComputedStyle(k).position;return p!=='absolute'&&p!=='fixed';});
    let z=1;for(let i=0;i<4;i++){const h=span(c);if(h<=AV+2)break;z=Math.max(.9,z*AV/h);kids.forEach(k=>k.style.zoom=z);}
    if(z<1)sl.dataset.fit=z.toFixed(3);}
  window.LM_FIT=fit;
  document.addEventListener('lm:slide',e=>fit(e.detail.el));
  const all=()=>document.querySelectorAll('section.slide, .pg').forEach(fit);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>setTimeout(all,300));else setTimeout(all,1000);
})();

/* ---------- neon fluid on the thank-you slide ---------- */
(function(){const cv=document.querySelector('#s36 canvas.fluid');if(!cv||!window.WebGLFluid)return;let inited=false;
  document.addEventListener('lm:slide',e=>{const on=e.detail.el.id==='s36';
    if(on){cv.removeAttribute('data-off');if(!inited){inited=true;setTimeout(()=>{try{WebGLFluid(cv,{TRIGGER:'hover',IMMEDIATE:true,AUTO:true,INTERVAL:3800,SPLAT_COUNT:4,TRANSPARENT:true,BACK_COLOR:{r:0,g:0,b:0},
      SIM_RESOLUTION:128,DYE_RESOLUTION:1024,DENSITY_DISSIPATION:1.6,VELOCITY_DISSIPATION:.35,CURL:24,SPLAT_RADIUS:.22,SPLAT_FORCE:5200,SHADING:true,COLORFUL:true,COLOR_UPDATE_SPEED:6,
      BLOOM:true,BLOOM_INTENSITY:.55,BLOOM_THRESHOLD:.55,SUNRAYS:false});}catch(err){console.warn('fluid',err);}},350);}}
    else cv.dataset.off='1';});
})();

/* ---------- WebGL shader transitions between slide backgrounds ---------- */
(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  const cv=document.createElement('canvas');cv.id='fxTrans';document.body.appendChild(cv);
  const gl=cv.getContext('webgl',{premultipliedAlpha:false,alpha:true});if(!gl){cv.remove();return;}
  const vs=`attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
  const fs=`precision highp float;varying vec2 v;uniform sampler2D A,B;uniform float t,ra,rb,sa,fa,fb,ha,hb,da,db,dir;uniform vec2 res;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p*=2.03;a*=.5;}return s;}
  vec3 hue(vec3 c,float a){const vec3 k=vec3(.57735);float ca=cos(a);return c*ca+cross(k,c)*sin(a)+k*dot(k,c)*(1.-ca);}
  vec2 cover(vec2 uv,float r){float sr=res.x/res.y;vec2 s=sr>r?vec2(1.,r/sr):vec2(sr/r,1.);return (uv-.5)*s+.5;}
  vec3 samp(sampler2D T,vec2 uv,float r,float f,float hh,float d){vec2 q=cover(uv,r);if(f>.5)q.x=1.-q.x;q.y=1.-q.y;return hue(texture2D(T,q).rgb,hh)*d;}
  void main(){vec2 uv=v;float e=t;float w=fbm(uv*3.+vec2(t*.6,0.))*.55+(dir>0.?uv.x:1.-uv.x)*.45;
    float edge=smoothstep(e*1.25-.18,e*1.25,w);float m=1.-edge;
    vec2 disp=vec2((fbm(uv*4.+t)-.5),(fbm(uv*4.-t)-.5))*.12;
    vec3 a=samp(A,uv+disp*e,ra,fa,ha,da),b=samp(B,uv-disp*(1.-e),rb,fb,hb,db);
    vec3 c=mix(a,b,m);float glow=smoothstep(.055,0.,abs(w-e*1.25+.09));c+=vec3(0.,.85,1.)*glow*.55+vec3(.7,1.,.22)*glow*glow*.35;
    gl_FragColor=vec4(c,1.);}`;
  function sh(tp,src){const s=gl.createShader(tp);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))console.warn(gl.getShaderInfoLog(s));return s;}
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);gl.useProgram(pr);
  const bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
  const lp=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);
  const U={};['A','B','t','ra','rb','fa','fb','ha','hb','da','db','dir','res'].forEach(k=>U[k]=gl.getUniformLocation(pr,k));gl.uniform1i(U.A,0);gl.uniform1i(U.B,1);
  const texs=[gl.createTexture(),gl.createTexture()];texs.forEach(tx=>{gl.bindTexture(gl.TEXTURE_2D,tx);[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(p=>gl.texParameteri(gl.TEXTURE_2D,p,gl.CLAMP_TO_EDGE));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);});
  const cache=new Map();
  function img(sl){const vid=sl.dataset.video;let key=vid==='0'?'gen':vid;if(cache.has(key))return cache.get(key);
    let o;if(key==='gen'){const c=document.createElement('canvas');c.width=64;c.height=36;const g=c.getContext('2d');const gr=g.createRadialGradient(32,20,2,32,18,46);gr.addColorStop(0,'#06283a');gr.addColorStop(1,'#020509');g.fillStyle=gr;g.fillRect(0,0,64,36);o={el:c,ok:true,r:16/9};}
    else{const im=new Image();o={el:im,ok:false,r:16/9};im.onload=()=>{o.ok=true;o.r=im.naturalWidth/im.naturalHeight;};im.src=(window.LM_THUMBS&&LM_THUMBS[vid])||`assets/poster/video-${vid}.jpg`;}
    cache.set(key,o);return o;}
  function vfx(sl){const o={};(sl.dataset.vfx||'').split(';').forEach(p=>{if(!p)return;const [k,v]=p.split(':');o[k.trim()]=v===undefined?true:v.trim();});return {f:o.f?1:0,h:(parseFloat(o.h)||0)*Math.PI/180,d:parseFloat(o.d)||1};}
  const slides=[...document.querySelectorAll('section.slide')];
  const SEC=x=>x&&(x.closest&&x.closest('section.slide')||x);
  document.addEventListener('lm:slide',e=>{const nx=SEC(e.detail.el),pv=SEC(e.detail.prev);const ni=slides.indexOf(nx);img(nx);if(ni+1<slides.length)img(slides[ni+1]);if(ni>0)img(slides[ni-1]);});
  let raf=0;
  document.addEventListener('lm:slide',e=>{const nx=SEC(e.detail.el),pv=SEC(e.detail.prev);if(e.detail.sub||!pv||pv===nx||document.body.classList.contains('no-fx'))return;
    const A=img(pv),B=img(nx);if(!A.ok||!B.ok)return;const va=vfx(pv),vb=vfx(nx);const dir=slides.indexOf(nx)>=slides.indexOf(pv)?1:-1;
    let bad=false;const W=innerWidth,H=innerHeight,dpr=Math.min(devicePixelRatio||1,1.25);cv.width=Math.round(W*dpr*.6);cv.height=Math.round(H*dpr*.6);gl.viewport(0,0,cv.width,cv.height);
    [[0,A.el],[1,B.el]].forEach(([i,el])=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,texs[i]);try{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,el);}catch(err){bad=true;}});if(bad)return;
    gl.uniform1f(U.ra,A.r);gl.uniform1f(U.rb,B.r);gl.uniform1f(U.fa,va.f);gl.uniform1f(U.fb,vb.f);gl.uniform1f(U.ha,va.h);gl.uniform1f(U.hb,vb.h);gl.uniform1f(U.da,va.d*.8);gl.uniform1f(U.db,vb.d*.8);gl.uniform1f(U.dir,dir);gl.uniform2f(U.res,W,H);
    cancelAnimationFrame(raf);const t0=performance.now(),D=window.LM_TRANS_D||700;cv.style.transition='none';cv.style.opacity='1';cv.classList.add('on');
    (function fr(now){const k=Math.min(1,(now-t0)/D);const ek=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;gl.uniform1f(U.t,ek);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
      if(k<1)raf=requestAnimationFrame(fr);else{cv.style.transition='opacity .35s ease';cv.style.opacity='0';setTimeout(()=>cv.classList.remove('on'),360);}})(t0);});
})();

/* key T: toggle shader transitions */
(function(){try{if(localStorage.getItem('lm-nofx')==='1')document.body.classList.add('no-fx');}catch(e){}
  document.addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea'))return;if(e.code!=='KeyX')return;const off=document.body.classList.toggle('no-fx');try{localStorage.setItem('lm-nofx',off?'1':'0');}catch(_){}
    const t=document.getElementById('toast');if(t){t.textContent=off?'Անցումներ՝ պարզ':'Անցումներ՝ shader';t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('on'),1400);}});})();

/* ---------- performance governor: turns on lite mode when frames are slow ---------- */
(function(){let last=performance.now(),acc=0,n=0,bad=0;const forced=(()=>{try{return localStorage.getItem('lm-lite');}catch(e){return null;}})();
  if(forced==='1')document.body.classList.add('lite');if(forced)return;
  if((navigator.deviceMemory&&navigator.deviceMemory<=4)||(navigator.hardwareConcurrency&&navigator.hardwareConcurrency<=2)){document.body.classList.add('lite');console.info('[LM] lite mode: low-memory device');}
  (function f(now){const dt=now-last;last=now;if(!document.hidden&&dt<200){acc+=dt;n++;}
    if(n>=90){const avg=acc/n;acc=0;n=0;if(avg>21)bad++;else bad=Math.max(0,bad-1);
      if(bad>=2&&!document.body.classList.contains('lite')){document.body.classList.add('lite');console.info('[LM] lite mode on, avg frame',avg.toFixed(1));}}
    requestAnimationFrame(f);})(last);
  document.addEventListener('keydown',e=>{if(e.code!=='KeyL'||e.target.closest&&e.target.closest('input,textarea'))return;const on=document.body.classList.toggle('lite');try{localStorage.setItem('lm-lite',on?'1':'0');}catch(_){}
    const t=document.getElementById('toast');if(t){t.textContent=on?'Թեթև ռեժիմ՝ միացված':'Թեթև ռեժիմ՝ անջատված';t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('on'),1400);}});
})();
