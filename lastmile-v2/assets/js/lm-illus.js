/* LAST MILE · animated SVG illustrations (neon line-art, SMIL + CSS, paused off-slide) */
(function(){
const C='#00E5FF',L='#B4FF39',M='#FF2E88',G='#FFC24B';let UID=0;
const ic=(id,x,y,s,col,sw)=>`<use href="#i-${id}" x="${x-s/2}" y="${y-s/2}" width="${s}" height="${s}" fill="none" stroke="${col||'#eafcff'}" stroke-width="${sw||1.7}" stroke-linecap="round" stroke-linejoin="round"/>`;
function defs(u){return `<defs>
 <filter id="gl${u}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="gs${u}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="10"/></filter>
 <linearGradient id="cl${u}" x1="0" x2="1"><stop offset="0" stop-color="${C}"/><stop offset="1" stop-color="${L}"/></linearGradient>
 <linearGradient id="cm${u}" x1="0" x2="1"><stop offset="0" stop-color="${M}"/><stop offset="1" stop-color="${C}"/></linearGradient>
 <linearGradient id="pn${u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c2238"/><stop offset="1" stop-color="#050b16"/></linearGradient>
 <radialGradient id="hl${u}"><stop offset="0" stop-color="${C}" stop-opacity=".55"/><stop offset="1" stop-color="${C}" stop-opacity="0"/></radialGradient>
 <radialGradient id="hlL${u}"><stop offset="0" stop-color="${L}" stop-opacity=".5"/><stop offset="1" stop-color="${L}" stop-opacity="0"/></radialGradient>
</defs>`;}
const anim=(attr,vals,dur,extra)=>`<animate attributeName="${attr}" values="${vals}" dur="${dur}s" repeatCount="indefinite" ${extra||''}/>`;

const ILLUS={
/* e-commerce growth: phone shop -> parcels fly to homes, growth chart */
ecom(u){const W=600,H=260;let s=defs(u);
  s+=`<ellipse cx="170" cy="236" rx="120" ry="14" fill="url(#hl${u})" opacity=".7"/>`;
  // phone
  s+=`<g transform="translate(110,22)"><rect width="120" height="210" rx="18" fill="url(#pn${u})" stroke="${C}" stroke-width="2" filter="url(#gl${u})"/>
   <rect x="10" y="22" width="100" height="160" rx="6" fill="#071526"/><rect x="45" y="9" width="30" height="5" rx="2.5" fill="${C}" opacity=".5"/>
   <rect x="18" y="32" width="84" height="44" rx="6" fill="rgba(0,229,255,.12)" stroke="${C}" stroke-opacity=".5"/>${ic('cart',60,54,26,C,2)}
   <g>${[0,1,2].map(i=>`<rect x="18" y="${86+i*28}" width="84" height="20" rx="5" fill="rgba(255,255,255,.05)"/><rect x="24" y="${92+i*28}" width="${30+i*12}" height="8" rx="4" fill="${i==1?L:C}" opacity=".7"><animate attributeName="width" values="10;${30+i*12};${30+i*12}" dur="3s" begin="${i*.3}s" repeatCount="indefinite"/></rect>`).join('')}</g>
   <rect x="30" y="168" width="60" height="16" rx="8" fill="${L}"><animate attributeName="opacity" values=".6;1;.6" dur="1.6s" repeatCount="indefinite"/></rect></g>`;
  // houses
  const hs=[[420,190],[500,150],[560,210]];hs.forEach(([x,y],i)=>{s+=`<g transform="translate(${x},${y})"><path d="M-22 10 0-10 22 10V30H-22Z" fill="#081a2c" stroke="${i==1?L:C}" stroke-width="1.6"/><rect x="-6" y="16" width="12" height="14" fill="${G}" opacity=".85"><animate attributeName="opacity" values=".4;1;.4" dur="${2+i*.7}s" repeatCount="indefinite"/></rect></g>`;});
  // arcs + parcels
  hs.forEach(([x,y],i)=>{const p=`M230 ${90+i*10} Q ${300+i*30} ${-10+i*20} ${x} ${y-14}`;s+=`<path d="${p}" fill="none" stroke="url(#cl${u})" stroke-width="1.6" stroke-dasharray="5 7" opacity=".55"><animate attributeName="stroke-dashoffset" values="24;0" dur="1.2s" repeatCount="indefinite"/></path>`;
    s+=`<g filter="url(#gl${u})"><rect x="-8" y="-7" width="16" height="14" rx="2" fill="${G}"/><path d="M-8 -1H8M0 -7V7" stroke="#7a4b00" stroke-width="1.5"/><animateMotion path="${p}" dur="${2.6+i*.4}s" begin="${i*.8}s" repeatCount="indefinite" rotate="auto"/></g>`;});
  // growth sparkline
  s+=`<g transform="translate(300,180)"><path d="M0 60 L40 48 L80 52 L120 30 L160 22 L200 0" fill="none" stroke="${L}" stroke-width="3" stroke-linecap="round" filter="url(#gl${u})" stroke-dasharray="260" stroke-dashoffset="260"><animate attributeName="stroke-dashoffset" values="260;0;0" keyTimes="0;.5;1" dur="5s" repeatCount="indefinite"/></path>
   <circle r="5" fill="${L}"><animateMotion path="M0 60 L40 48 L80 52 L120 30 L160 22 L200 0" dur="5s" keyPoints="0;1;1" keyTimes="0;.5;1" calcMode="linear" repeatCount="indefinite"/></circle></g>`;
  // pulse rings
  s+=`<circle cx="170" cy="128" r="80" fill="none" stroke="${C}" stroke-opacity=".5">${anim('r','70;130','3')}${anim('stroke-opacity','.5;0','3')}</circle>`;
  return [W,H,s];},

/* customer voice: speech waveform + bubbles */
voice(u){const W=620,H=170;let s=defs(u);const N=48;
  for(let i=0;i<N;i++){const x=20+i*12.2,a=10+Math.abs(Math.sin(i*.55))*42*(.4+.6*Math.abs(Math.cos(i*.13)));
    s+=`<rect x="${x}" y="${90-a/2}" width="6" height="${a}" rx="3" fill="url(#cl${u})" opacity=".85"><animate attributeName="height" values="${a};${a*.3};${a*1.15};${a}" dur="${1.2+(i%5)*.17}s" repeatCount="indefinite"/><animate attributeName="y" values="${90-a/2};${90-a*.15};${90-a*.575};${90-a/2}" dur="${1.2+(i%5)*.17}s" repeatCount="indefinite"/></rect>`;}
  const B=[[90,30,M,'door'],[250,22,G,'call'],[410,30,C,'walk'],[560,24,L,'question']];
  B.forEach(([x,y,c,id],i)=>{s+=`<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.8;1" dur="6s" begin="${i*1.5}s" repeatCount="indefinite"/>
    <animateTransform attributeName="transform" type="translate" values="${x} ${y+16};${x} ${y};${x} ${y-6}" keyTimes="0;.15;1" dur="6s" begin="${i*1.5}s" repeatCount="indefinite"/>
    <path d="M-26 -20H26a8 8 0 0 1 8 8V8a8 8 0 0 1-8 8H-4l-8 9-1-9H-26a8 8 0 0 1-8-8V-12a8 8 0 0 1 8-8z" fill="rgba(4,12,22,.85)" stroke="${c}" stroke-width="1.6" filter="url(#gl${u})"/>${ic(id,0,-2,24,c,1.8)}</g>`;});
  return [W,H,s];},

/* six tasks -> one methodology pipeline */
pipeline(u){const W=1680,H=150;let s=defs(u);const X=[110,370,630,890,1150,1410],y=78;const ids=['layers','target','chart','store','route','money'];
  s+=`<path d="M60 ${y} H1560" stroke="rgba(0,229,255,.18)" stroke-width="10" stroke-linecap="round"/>`;
  s+=`<path d="M60 ${y} H1560" stroke="url(#cl${u})" stroke-width="3" stroke-linecap="round" stroke-dasharray="1500" stroke-dashoffset="1500" filter="url(#gl${u})"><animate attributeName="stroke-dashoffset" values="1500;0;0" keyTimes="0;.55;1" dur="6s" repeatCount="indefinite"/></path>`;
  for(let k=0;k<5;k++)s+=`<circle r="4" fill="${k%2?L:C}" filter="url(#gl${u})"><animateMotion path="M60 ${y} H1560" dur="4s" begin="${k*.8}s" repeatCount="indefinite"/></circle>`;
  X.forEach((x,i)=>{const col=i==5?L:C;s+=`<g transform="translate(${x},${y})"><polygon points="0,-44 38,-22 38,22 0,44 -38,22 -38,-22" fill="url(#pn${u})" stroke="${col}" stroke-width="2"/>
     <polygon points="0,-44 38,-22 38,22 0,44 -38,22 -38,-22" fill="none" stroke="${col}" stroke-width="2" opacity="0" filter="url(#gl${u})"><animate attributeName="opacity" values="0;0;1;.2" keyTimes="0;${(i/6*.55).toFixed(2)};${(i/6*.55+.06).toFixed(2)};1" dur="6s" repeatCount="indefinite"/></polygon>
     ${ic(ids[i],0,-6,30,'#eafcff',1.7)}<text y="30" text-anchor="middle" font-family="var(--mono)" font-size="13" font-weight="800" fill="${col}">0${i+1}</text></g>`;});
  s+=`<g transform="translate(1600,${y})"><circle r="40" fill="url(#hlL${u})"/><circle r="26" fill="#0a1a10" stroke="${L}" stroke-width="2.5" filter="url(#gl${u})"><animate attributeName="r" values="24;29;24" dur="1.8s" repeatCount="indefinite"/></circle>${ic('check',0,0,24,L,2.4)}</g>`;
  return [W,H,s];},

/* phone app: tracking -> notification -> locker -> rating */
phone(u){const W=380,H=640;let s=defs(u);
  s+=`<ellipse cx="190" cy="618" rx="150" ry="16" fill="url(#hl${u})"/>`;
  s+=`<g transform="translate(60,20)"><rect width="260" height="560" rx="38" fill="url(#pn${u})" stroke="${C}" stroke-width="2.2" filter="url(#gl${u})"/>
   <rect x="14" y="16" width="232" height="528" rx="28" fill="#06111f"/><rect x="100" y="24" width="60" height="16" rx="8" fill="#000"/>
   <text x="30" y="72" font-family="var(--mono)" font-size="13" fill="${C}" letter-spacing="2">GLOBBING · TRACK</text>`;
  // map card with route
  s+=`<rect x="28" y="86" width="204" height="170" rx="16" fill="#0a1d30" stroke="rgba(0,229,255,.3)"/>`;
  for(let i=0;i<6;i++)s+=`<path d="M${40+i*34} 96V246M40 ${110+i*26}H222" stroke="rgba(0,229,255,.07)"/>`;
  const rp='M50 230 C 80 200, 90 160, 130 150 S 190 120, 210 104';
  s+=`<path d="${rp}" fill="none" stroke="${L}" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 6" filter="url(#gl${u})"><animate attributeName="stroke-dashoffset" values="24;0" dur="1s" repeatCount="indefinite"/></path>
   <circle cx="210" cy="104" r="8" fill="${M}" filter="url(#gl${u})"/><circle cx="210" cy="104" r="8" fill="none" stroke="${M}">${anim('r','8;20','1.6')}${anim('opacity','1;0','1.6')}</circle>
   <g filter="url(#gl${u})">${ic('van',0,0,22,C,2)}<animateMotion path="${rp}" dur="5s" repeatCount="indefinite"/></g>`;
  // timeline steps
  const st=[['Պատվեր','check',L],['Ճանապարհին','van',C],['Փոստամատ','locker',G]];
  st.forEach(([t,id,c],i)=>{const y=290+i*54;s+=`<g><rect x="28" y="${y-20}" width="204" height="42" rx="12" fill="rgba(255,255,255,.04)" stroke="rgba(255,255,255,.08)"/>
    <circle cx="52" cy="${y+1}" r="13" fill="none" stroke="${c}" stroke-width="2"/>${ic(id,52,y+1,16,c,2)}<text x="76" y="${y+6}" font-family="var(--arm)" font-size="15" fill="#dfefff">${t}</text>
    <rect x="166" y="${y-4}" width="52" height="8" rx="4" fill="rgba(255,255,255,.08)"/><rect x="166" y="${y-4}" width="0" height="8" rx="4" fill="${c}"><animate attributeName="width" values="0;52;52;0" keyTimes="0;.25;.9;1" dur="6s" begin="${i*1.2}s" repeatCount="indefinite"/></rect></g>`;});
  // notification toast
  s+=`<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.4;.48;.85;1" dur="6s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 -20;0 -20;0 0;0 0;0 -10" keyTimes="0;.4;.48;.85;1" dur="6s" repeatCount="indefinite"/>
   <rect x="22" y="452" width="216" height="58" rx="14" fill="rgba(180,255,57,.14)" stroke="${L}" stroke-width="1.6" filter="url(#gl${u})"/>${ic('bell',48,481,20,L,2)}
   <text x="68" y="476" font-family="var(--arm)" font-size="13" fill="#fff">Ծանրոցը պատրաստ է</text><text x="68" y="496" font-family="var(--mono)" font-size="12" fill="${L}">PIN 4821 · B3</text></g>`;
  // rating stars
  s+=`<g transform="translate(130,530)">${[0,1,2,3,4].map(i=>`<path transform="translate(${(i-2)*30},0) scale(.9)" d="M0-11 3.2-3.5 11-3.4 4.8 1.6 7 9.4 0 4.8-7 9.4-4.8 1.6-11-3.4-3.2-3.5Z" fill="${G}" opacity=".2"><animate attributeName="opacity" values=".2;.2;1;1;.2" keyTimes="0;${(.55+i*.06).toFixed(2)};${(.6+i*.06).toFixed(2)};.95;1" dur="6s" repeatCount="indefinite"/></path>`).join('')}</g></g>`;
  return [W,H,s];},

/* author contribution: theory -> formulas -> model -> result */
blueprint(u){const W=1680,H=170;let s=defs(u);
  for(let x=0;x<=W;x+=40)s+=`<path d="M${x} 0V${H}" stroke="rgba(0,229,255,.05)"/>`;for(let y=0;y<=H;y+=40)s+=`<path d="M0 ${y}H${W}" stroke="rgba(0,229,255,.05)"/>`;
  const N=[[150,'layers','Տեսություն',C],[520,'chart','Բանաձևեր (1)–(19)',C],[890,'cpu','Ծախսային մոդել',L],[1260,'target','Առաջարկ + KPI',L],[1560,'money','PP 11,4 ամիս',G]];
  for(let i=0;i<N.length-1;i++){const a=N[i][0]+60,b=N[i+1][0]-60;const p=`M${a} 80 C ${a+80} 20, ${b-80} 140, ${b} 80`;
    s+=`<path d="${p}" fill="none" stroke="url(#cl${u})" stroke-width="2" stroke-dasharray="4 8" opacity=".7"><animate attributeName="stroke-dashoffset" values="24;0" dur="1s" repeatCount="indefinite"/></path><circle r="4" fill="${L}" filter="url(#gl${u})"><animateMotion path="${p}" dur="1.8s" begin="${i*.45}s" repeatCount="indefinite"/></circle>`;}
  N.forEach(([x,id,t,c],i)=>{s+=`<g transform="translate(${x},80)"><rect x="-58" y="-44" width="116" height="88" rx="18" fill="url(#pn${u})" stroke="${c}" stroke-width="1.8"/>
    <rect x="-58" y="-44" width="116" height="88" rx="18" fill="none" stroke="${c}" stroke-width="2" filter="url(#gl${u})" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="4.5s" begin="${i*.9}s" repeatCount="indefinite"/></rect>
    ${ic(id,0,-6,34,'#eafcff',1.6)}<text y="66" text-anchor="middle" font-family="var(--arm)" font-size="16" font-weight="600" fill="#dfefff">${t}</text></g>`;});
  return [W,H,s];},
};

const hosts=[...document.querySelectorAll('[data-illus]')];
hosts.forEach(h=>{const f=ILLUS[h.dataset.illus];if(!f)return;const u='x'+(UID++);const [W,H,s]=f(u);
  h.innerHTML=`<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid meet">${s}</svg>`;});
function sync(el){hosts.forEach(h=>{const sv=h.querySelector('svg');if(!sv)return;try{if(el.contains(h)){sv.setCurrentTime(0);sv.unpauseAnimations();}else sv.pauseAnimations();}catch(e){}});}
hosts.forEach(h=>{const sv=h.querySelector('svg');try{sv&&sv.pauseAnimations();}catch(e){}});
document.addEventListener('lm:slide',e=>sync(e.detail.el));
})();
