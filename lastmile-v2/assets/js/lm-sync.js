/* Voice-synced highlighting: while the narration plays, the block it is talking about lights up.
   Blocks of the active slide are walked in reading order, in step with the clip's progress. */
(function(){
  const css=document.createElement('style');css.textContent=`
  :is(.slide,.pg).vo-on .vo-blk{transition:opacity .6s,filter .6s,box-shadow .6s}
  :is(.slide,.pg).vo-on .vo-blk:not(.vo-hl){opacity:.62;filter:saturate(.7)}
  :is(.slide,.pg).vo-on .vo-hl{opacity:1;box-shadow:0 0 0 1.5px rgba(0,229,255,.75),0 0 34px rgba(0,229,255,.28),inset 0 0 24px rgba(0,229,255,.08)!important}
  .vo-hl:after{content:'';position:absolute;left:14px;right:14px;bottom:0;height:2px;background:linear-gradient(90deg,transparent,#00E5FF,#B4FF39,transparent);animation:voSweep 2.2s ease-in-out infinite;pointer-events:none;border-radius:2px}
  @keyframes voSweep{0%,100%{opacity:.25;transform:scaleX(.3)}50%{opacity:1;transform:scaleX(1)}}
  body.no-vosync :is(.slide,.pg).vo-on .vo-blk{opacity:1!important;filter:none!important;box-shadow:none!important}`;document.head.appendChild(css);
  let blocks=[],slide=null,idx=-1;
  function collect(s){const all=[...s.querySelectorAll('.glass,.stat,.card,.step,.kpi')].filter(e=>{const r=e.getBoundingClientRect();return r.width>120&&r.height>50&&!e.closest('.vo-skip')&&getComputedStyle(e).position!=='fixed';});
    const top=all.filter(e=>!all.some(o=>o!==e&&o.contains(e)));return top.length>=2&&top.length<=9?top:[];}
  function clear(){if(slide){slide.classList.remove('vo-on');blocks.forEach(b=>b.classList.remove('vo-hl','vo-blk'));}blocks=[];slide=null;idx=-1;}
  document.addEventListener('lm:slide',()=>clear());
  function tick(){requestAnimationFrame(tick);const A=window.LMA,vo=A&&A.vo;const s=(window.LM_PAGE&&window.LM_PAGE.closest('.slide.active'))?window.LM_PAGE:document.querySelector('.slide.active');
    if(!vo||vo.paused||!vo.duration||!s){if(slide&&(!vo||vo.paused))clear();return;}
    if(s!==slide){clear();slide=s;blocks=collect(s);blocks.forEach(b=>{b.classList.add('vo-blk');if(getComputedStyle(b).position==='static')b.style.position='relative';});}
    if(!blocks.length)return;
    const p=(vo.currentTime/vo.duration-.06)/.88;const i=Math.max(0,Math.min(blocks.length-1,Math.floor(p*blocks.length)));
    if(p<0||vo.duration-vo.currentTime<.4){if(idx!==-1){s.classList.remove('vo-on');blocks.forEach(b=>b.classList.remove('vo-hl'));idx=-1;}return;}
    if(i!==idx){s.classList.add('vo-on');blocks.forEach((b,k)=>b.classList.toggle('vo-hl',k===i));idx=i;}}
  requestAnimationFrame(tick);
  addEventListener('keydown',e=>{if(e.key==='j'||e.key==='J'||e.key==='ջ'){document.body.classList.toggle('no-vosync');}});
})();
