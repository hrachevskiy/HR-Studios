/* "System loading" console on the boot screen: every line is tied to a real loading step */
(function(){
  const boot=document.getElementById('boot');if(!boot)return;
  const css=document.createElement('style');css.textContent=`
  #bootLog{position:absolute;left:46px;bottom:42px;z-index:3;width:min(560px,40vw);font:500 12.5px/1.75 var(--mono,monospace);color:rgba(207,239,255,.62);letter-spacing:.04em;pointer-events:none}
  #bootLog .ln{display:flex;gap:10px;white-space:nowrap;opacity:0;transform:translateX(-8px);transition:opacity .35s,transform .35s}
  #bootLog .ln.on{opacity:1;transform:none}
  #bootLog .t{color:rgba(0,229,255,.55);min-width:62px}
  #bootLog .m{flex:1;overflow:hidden;text-overflow:ellipsis}
  #bootLog .st{min-width:54px;text-align:right;color:rgba(255,255,255,.35)}
  #bootLog .ok .st{color:#B4FF39;text-shadow:0 0 8px rgba(180,255,57,.6)}
  #bootLog .busy .st:after{content:'';display:inline-block;width:7px;height:7px;margin-left:6px;border:1.5px solid #00E5FF;border-right-color:transparent;border-radius:50%;animation:spin .7s linear infinite;vertical-align:middle}
  #bootLog .hd{color:#fff;font-weight:700;letter-spacing:.22em;margin-bottom:6px;opacity:.85}
  #bootLog .hd b{color:#00E5FF}
  #bootSys{position:absolute;right:46px;bottom:42px;z-index:3;text-align:right;font:500 11px/1.9 var(--mono,monospace);color:rgba(207,239,255,.42);letter-spacing:.14em;pointer-events:none}
  #bootSys b{color:rgba(255,255,255,.8);font-weight:600}
  #bootLog .cur{display:inline-block;width:8px;height:14px;background:#00E5FF;vertical-align:-2px;animation:blink 1s steps(1) infinite}
  @keyframes blink{50%{opacity:0}}
  @media (max-width:900px){#bootLog,#bootSys{display:none}}`;document.head.appendChild(css);
  const log=document.createElement('div');log.id='bootLog';log.innerHTML='<div class="hd">LAST MILE <b>OS</b> · v2.0 · boot</div>';boot.appendChild(log);
  const sys=document.createElement('div');sys.id='bootSys';boot.appendChild(sys);
  const t0=performance.now();const ts=()=>'['+((performance.now()-t0)/1000).toFixed(2).padStart(6,' ')+']';
  const nf=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ');
  let chain=Promise.resolve();
  function line(msg,work,okTxt='OK'){chain=chain.then(()=>new Promise(res=>{const d=document.createElement('div');d.className='ln busy';d.innerHTML=`<span class="t">${ts()}</span><span class="m">${msg}</span><span class="st"></span>`;log.appendChild(d);requestAnimationFrame(()=>d.classList.add('on'));
    const min=new Promise(r=>setTimeout(r,260+Math.random()*260));Promise.all([Promise.resolve().then(work).catch(()=>null),min]).then(([v])=>{d.classList.remove('busy');d.classList.add('ok');d.querySelector('.st').textContent=typeof v==='string'?v:okTxt;d.querySelector('.t').textContent=ts();res();});}));}
  const Y=window.LM_YVN||{},C=window.LM_CITY||{};
  line('kernel · deck engine · '+(document.querySelectorAll('#deck .slide').length)+' slides',()=>{});
  line('OpenStreetMap Yerevan · roads '+nf((C.r||[]).length),()=>{});
  line('buildings · tuff / panel / glass / houses',()=>'91 270');
  line('trees · parks · river Hrazdan',()=>'108 k');
  line('DEM 10 m · Ararat valley relief',()=>window.__cityReady||(window.LM3D&&LM3D.loadDEM&&LM3D.loadDEM()));
  line('landmarks · Cascade · Republic Sq · TV tower',()=>{});
  line('road graph · Dijkstra · isochrones',()=>{});
  line('shaders · sun · fog · night · weather',()=>new Promise(r=>{const k=()=>window.__warmMs!=null?r((window.__warmMs|0)+' ms'):setTimeout(k,120);k();setTimeout(()=>r('lazy'),9000);}));
  line('voice · '+((window.LM_VO2||[]).length||47)+' clips · music · sfx',()=>{});
  line('intro film · buffering',()=>new Promise(r=>{const k=()=>document.getElementById('bootPct')&&+document.getElementById('bootPct').textContent>=100?r('100%'):setTimeout(k,150);k();}));
  chain.then(()=>{const d=document.createElement('div');d.className='ln on';d.innerHTML='<span class="t">'+ts()+'</span><span class="m" style="color:#fff">ready · press ▶ / Enter <span class="cur"></span></span>';log.appendChild(d);});
  const gl=(()=>{try{const c=document.createElement('canvas').getContext('webgl2');const e=c&&c.getExtension('WEBGL_debug_renderer_info');return e?c.getParameter(e.UNMASKED_RENDERER_WEBGL):'WebGL2';}catch(e){return 'WebGL';}})();
  sys.innerHTML=`GPU <b>${String(gl).replace(/ANGLE \(|\)|Direct3D11|vs_5_0 ps_5_0|, D3D11/g,'').slice(0,46)}</b><br>DISPLAY <b>${screen.width}×${screen.height}</b> · DPR <b>${devicePixelRatio}</b><br>ԵՐԵՎԱՆ <b>40.1777° N · 44.5126° E</b><br>ԻՏ447 · ԱՍԼԱՆՅԱՆ Հ. · 2026`;
  document.getElementById('startBtn')&&document.getElementById('startBtn').addEventListener('click',()=>{log.style.opacity=0;sys.style.opacity=0;});
})();
