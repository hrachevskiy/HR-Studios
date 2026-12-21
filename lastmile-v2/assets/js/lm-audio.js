/* LAST MILE · audio mixer + per-slide narration (ElevenLabs, female voice)
   Files: assets/audio/vo/vo-01.mp3 … vo-47.mp3 (slide index + 1). Missing files are skipped silently. */
(function(){
  const A=window.LMA;if(!A)return;
  const $=s=>document.querySelector(s);
  const mus=$('#music');
  const vo=new Audio();vo.preload='auto';A.vo=vo;
  let curN=-1,pend=0,speaking=false,ok={},gen=0;
  // narration files are numbered by the ORIGINAL slide order; map by slide id so new slides don't shift them
  const VO_IDS=["s0", "s1", "n_voice", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "s11", "s12", "s13", "n_world", "n_cine", "s14", "s15", "s16", "s17", "n_journey", "s18", "s19", "s20", "s21", "s22", "s23", "s24", "s25", "n_map", "n_ba", "s26", "s27", "s28", "s29", "s30", "s31", "s32", "s33", "s34", "n_one", "n_contrib", "s35", "s36", "n_qa", "n_lim"];
  const SL=[...document.querySelectorAll('.slide')];
  const src=n=>{const id=typeof n==='string'?n:(SL[n]&&SL[n].id);if(window.LM_VO2&&LM_VO2.indexOf(id)>=0)return 'assets/audio/vo2/'+id+'.mp3';const k=VO_IDS.indexOf(id);return k<0?'':'assets/audio/vo/'+(window.LM_VO_EXT&&LM_VO_EXT[id]||('vo-'+String(k+1).padStart(2,'0')+'.mp3'));};

  /* ---------- ducking ---------- */
  let duckRaf=0;
  function setDuck(d,ms){clearInterval(duckRaf);const from=A.duck,t0=performance.now();
    duckRaf=setInterval(()=>{const k=Math.max(0,Math.min(1,(performance.now()-t0)/ms));A.duck=from+(d-from)*k;applyMusic();if(k>=1)clearInterval(duckRaf);},33);}
  function applyMusic(){if(mus&&!mus.paused)mus.volume=Math.max(0,Math.min(1,A.mv()));}

  /* ---------- narration ---------- */
  function stopVoice(fast){clearTimeout(pend);if(!speaking&&vo.paused)return;
    const v0=vo.volume,t0=performance.now(),ms=fast?160:420;
    const my=++gen,iv=setInterval(()=>{if(my!==gen){clearInterval(iv);return;}const k=Math.max(0,Math.min(1,(performance.now()-t0)/ms));vo.volume=Math.max(0,Math.min(1,v0*(1-k)));if(k>=1){clearInterval(iv);vo.pause();}},30);
    speaking=false;ui();setDuck(1,700);}
  function playVoice(n,delay){clearTimeout(pend);if(!A.voiceOn||ok[n]===false||!src(n))return;
    pend=setTimeout(()=>{if(n!==curN||!A.voiceOn)return;gen++;
      vo.src=src(n);vo.currentTime=0;vo.volume=Math.min(1,A.vv());
      vo.play().then(()=>{speaking=true;ui();setDuck(.32,500);}).catch(()=>{});},delay);}
  vo.addEventListener('error',()=>{ok[curN]=false;speaking=false;ui();setDuck(1,500);});
  vo.addEventListener('ended',()=>{speaking=false;ui();setDuck(1,1200);});

  document.addEventListener('lm:promo',()=>stopVoice());
  document.addEventListener('lm:slide',e=>{const n=e.detail.n;curN=n>0&&e.detail.el&&e.detail.el.id?e.detail.el.id:n;stopVoice(true);
    if(n>0)playVoice(curN,850);});
  document.addEventListener('lm:reveal',e=>{const el=e.detail.el;if(el&&el.id==='s0'&&curN<=0){curN=0;playVoice(0,900);}});

  /* ---------- mixer panel ---------- */
  const css=document.createElement('style');css.textContent=`
#sndPanel{position:fixed;right:40px;bottom:152px;z-index:70;width:360px;padding:22px 24px 18px;border-radius:22px;
 background:linear-gradient(160deg,rgba(12,26,48,.94),rgba(4,10,22,.96));border:1px solid rgba(0,229,255,.28);
 box-shadow:0 30px 80px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.03) inset,0 0 40px rgba(0,229,255,.12);
 font:500 14px var(--mono,monospace);color:#cfefff;opacity:0;transform:translateY(14px) scale(.97);pointer-events:none;transition:opacity .3s,transform .35s cubic-bezier(.2,.8,.2,1)}
#sndPanel.on{opacity:1;transform:none;pointer-events:auto}
#sndPanel h4{margin:0 0 16px;font:700 13px var(--mono,monospace);letter-spacing:.32em;color:var(--cyan,#00e5ff)}
#sndPanel .row{display:grid;grid-template-columns:1fr 48px;align-items:center;gap:4px 12px;margin:0 0 14px}
#sndPanel .row label{grid-column:1/3;display:flex;align-items:center;gap:10px;font:600 15px var(--arm,sans-serif);color:#e8f7ff}
#sndPanel .row label svg{width:18px;height:18px;stroke:var(--cyan,#00e5ff);fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#sndPanel output{font:600 13px var(--mono,monospace);color:var(--lime,#b4ff39);text-align:right}
#sndPanel input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:6px;border-radius:6px;outline:none;
 background:linear-gradient(90deg,var(--cyan,#00e5ff) 0,var(--lime,#b4ff39) var(--p,50%),rgba(255,255,255,.12) var(--p,50%))}
#sndPanel input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px rgba(0,229,255,.25),0 0 16px rgba(0,229,255,.8);cursor:pointer}
#sndPanel input[type=range]::-moz-range-thumb{width:18px;height:18px;border:0;border-radius:50%;background:#fff;box-shadow:0 0 16px rgba(0,229,255,.8)}
#sndPanel .tg{display:flex;align-items:center;justify-content:space-between;padding:12px 14px;margin:4px 0 12px;border-radius:14px;background:rgba(0,229,255,.06);border:1px solid rgba(0,229,255,.16);cursor:pointer;font:600 15px var(--arm,sans-serif);color:#e8f7ff}
#sndPanel .sw{width:46px;height:26px;border-radius:26px;background:rgba(255,255,255,.15);position:relative;transition:background .3s}
#sndPanel .sw:after{content:'';position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:#fff;transition:transform .3s cubic-bezier(.2,.8,.2,1)}
#sndPanel .tg.on .sw{background:linear-gradient(90deg,var(--cyan,#00e5ff),var(--lime,#b4ff39))}
#sndPanel .tg.on .sw:after{transform:translateX(20px)}
#sndPanel .act{display:flex;gap:10px}
#sndPanel .act button{flex:1;padding:10px 0;border-radius:12px;border:1px solid rgba(0,229,255,.3);background:rgba(0,229,255,.08);color:#e8f7ff;font:600 14px var(--arm,sans-serif);transition:background .25s}
#sndPanel .act button:hover{background:rgba(0,229,255,.22)}
#bSnd{position:relative}
#bSnd .eq{position:absolute;left:50%;bottom:-12px;transform:translateX(-50%);display:flex;gap:2px;height:8px;align-items:flex-end;opacity:0;transition:opacity .3s}
#bSnd .eq i{width:3px;background:var(--lime,#b4ff39);border-radius:2px;height:3px;animation:eqb .9s ease-in-out infinite}
#bSnd .eq i:nth-child(2){animation-delay:-.3s}#bSnd .eq i:nth-child(3){animation-delay:-.6s}
#bSnd.speak .eq{opacity:1}#bSnd.speak{border-color:var(--lime,#b4ff39);box-shadow:0 0 22px rgba(180,255,57,.35)}
@keyframes eqb{50%{height:8px}}
body.lite #sndPanel{backdrop-filter:none}`;
  document.head.appendChild(css);
  const ico={m:'<svg viewBox="0 0 24 24"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 010 7"/></svg>',
    mu:'<svg viewBox="0 0 24 24"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>',
    v:'<svg viewBox="0 0 24 24"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v4"/></svg>',
    fx:'<svg viewBox="0 0 24 24"><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/></svg>'};
  const P=document.createElement('div');P.id='sndPanel';
  P.innerHTML=`<h4>ՁԱՅՆ · AUDIO</h4>
   <div class="tg" data-k="voiceOn"><span>Ձայնային ուղեկցում (դիկտոր)</span><span class="sw"></span></div>
   ${[['master','Ընդհանուր ձայն',ico.m],['voice','Դիկտորի ձայն',ico.v],['music','Երաժշտություն',ico.mu],['fx','Էֆեկտներ',ico.fx]].map(([k,t,i])=>
   `<div class="row"><label>${i}${t}</label><input type="range" min="0" max="100" step="1" data-k="${k}"><output></output></div>`).join('')}
   <div class="act"><button data-a="replay">↻ Կրկնել դիկտորին</button><button data-a="stop">■ Լռեցնել</button></div>`;
  document.body.appendChild(P);
  const btn=$('#bSnd');if(btn)btn.insertAdjacentHTML('beforeend','<span class="eq"><i></i><i></i><i></i></span>');
  function paint(){P.querySelectorAll('input[type=range]').forEach(r=>{const k=r.dataset.k,v=Math.round(A[k]*100);r.value=v;r.style.setProperty('--p',v+'%');r.nextElementSibling.textContent=v;});
    P.querySelector('.tg').classList.toggle('on',!!A.voiceOn);}
  function ui(){btn&&btn.classList.toggle('speak',speaking);}
  P.addEventListener('input',e=>{const r=e.target;if(!r.dataset.k)return;A[r.dataset.k]=r.value/100;A.save();paint();if(r.dataset.k==='music'&&typeof musicOn!=='undefined'&&!musicOn&&A.music>0&&typeof setMusic==='function')setMusic(true);
    applyMusic();if(!vo.paused)vo.volume=Math.min(1,A.vv());});
  P.querySelector('.tg').addEventListener('click',()=>{setVoice(!A.voiceOn);});
  P.addEventListener('click',e=>{const a=e.target.dataset&&e.target.dataset.a;if(a==='replay'){A.voiceOn||setVoice(true);ok[curN]=undefined;playVoice(curN===-1?0:curN,0);}if(a==='stop')stopVoice();});
  function setVoice(on){A.voiceOn=on;A.save();paint();if(!on)stopVoice();else if(curN!==-1)playVoice(curN,200);
    window.toast&&toast(on?'Դիկտոր՝ միացված':'Դիկտոր՝ անջատված');}A.setVoice=setVoice;
  function toggle(on){P.classList.toggle('on',on??!P.classList.contains('on'));}
  btn&&btn.addEventListener('click',e=>{e.stopPropagation();toggle();});
  document.addEventListener('pointerdown',e=>{if(P.classList.contains('on')&&!P.contains(e.target)&&e.target!==btn&&!(btn&&btn.contains(e.target)))toggle(false);});
  P.addEventListener('keydown',e=>e.stopPropagation());
  addEventListener('keydown',e=>{const k=e.key;if(!document.body.classList.contains('started'))return;
    if(k==='v'||k==='V'||k==='վ'){setVoice(!A.voiceOn);}
    else if(k==='s'||k==='S'||k==='ս'){toggle();}
    else if(k==='Escape')toggle(false);});
  paint();
})();
