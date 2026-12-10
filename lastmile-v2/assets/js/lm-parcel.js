/* The parcel travels through the whole deck: it rides the progress bar, hops to each new slide,
   and its shipping stamp changes with the stage of the journey (order → flight → customs → sorting → last mile → delivered). */
(function(){
  const prog=document.getElementById('progress');if(!prog)return;
  const css=document.createElement('style');css.textContent=`
  #parcelRide{position:absolute;bottom:31px;transition:bottom .5s cubic-bezier(.45,0,.2,1),opacity .5s;left:0;z-index:30;pointer-events:none;width:0;height:0;transition:opacity .5s}
  body:not(.started) #parcelRide,body.intro #parcelRide{opacity:0}
  #parcelRide .pk{position:absolute;left:-15px;bottom:0;width:30px;height:30px;transform-origin:50% 100%;filter:drop-shadow(0 0 8px rgba(0,229,255,.55))}
  #parcelRide .sh{position:absolute;left:-12px;bottom:-5px;width:24px;height:5px;border-radius:50%;background:radial-gradient(rgba(0,229,255,.55),transparent 70%)}
  #parcelRide .tag{position:absolute;left:18px;bottom:20px;white-space:nowrap;font:700 10px/1 var(--mono,monospace);letter-spacing:.16em;color:#04101c;background:linear-gradient(90deg,var(--cyan,#00E5FF),var(--lime,#B4FF39));padding:4px 7px 4px 8px;border-radius:3px;opacity:.95;transform-origin:0 100%;transition:transform .35s,opacity .35s}
  #parcelRide .tag.flip{transform:scale(.6);opacity:0}
  #parcelRide .tag:before{content:'';position:absolute;left:-4px;bottom:3px;border:4px solid transparent;border-right-color:var(--cyan,#00E5FF);border-left:0}
  #parcelRide .trail{position:absolute;bottom:12px;height:2px;background:linear-gradient(90deg,transparent,var(--cyan,#00E5FF));opacity:0;border-radius:2px}
  #parcelRide .burst{position:absolute;left:-30px;bottom:-15px;width:60px;height:60px;border-radius:50%;border:2px solid var(--lime,#B4FF39);opacity:0}
  body.proj #parcelRide .tag{font-size:12px}`;document.head.appendChild(css);
  const R=document.createElement('div');R.id='parcelRide';
  R.innerHTML=`<div class="trail"></div><div class="sh"></div><svg class="pk" viewBox="0 0 30 30"><path d="M15 3 L27 9 L27 22 L15 28 L3 22 L3 9Z" fill="#c89a5a"/><path d="M15 3 L27 9 L15 15 L3 9Z" fill="#e0b878"/><path d="M15 15 L15 28 L3 22 L3 9Z" fill="#b0824a"/><path d="M9 6 L21 12 L21 16 L18 17.5 L18 13.5 L6 7.5Z" fill="#B4FF39"/><path d="M15 15 L27 9" stroke="#8a6234" stroke-width=".6"/></svg><div class="tag">ՊԱՏՎԵՐ</div><div class="burst"></div>`;
  prog.parentNode.appendChild(R);
  const pk=R.querySelector('.pk'),tag=R.querySelector('.tag'),trail=R.querySelector('.trail'),burst=R.querySelector('.burst');
  const ST=[[0,'ՊԱՏՎԵՐ · ԱՐՏԱՍԱՀՄԱՆ'],[.12,'ՊԱՀԵՍՏ · ՀԱՄԱԽՄԲՈՒՄ'],[.26,'ԹՌԻՉՔ ✈ ԴԵՊԻ ԵՐԵՎԱՆ'],[.36,'ՄԱՔՍԱՅԻՆ · ԶՎԱՐԹՆՈՑ'],[.46,'ՏԵՍԱԿԱՎՈՐՈՒՄ · ԵՐԵՎԱՆ'],[.58,'ՎԵՐՋԻՆ ՄՂՈՆ'],[.74,'ՓՈՍՏԱՄԱՏ · B3'],[.86,'ԴՌԱՆ ՄՈՏ'],[.94,'ՀԱՆՁՆՎԱԾ ✓']];
  let lastX=null,lastStage='';
  function xFor(n){const d=prog.children[n];if(!d)return 0;const pr=prog.getBoundingClientRect(),r=d.getBoundingClientRect(),par=R.offsetParent?R.offsetParent.getBoundingClientRect():{left:0};return r.left+r.width/2-par.left;}
  function place(n,animate){const N=prog.children.length,x=xFor(n);R.style.bottom=x<330?'74px':'31px';const f=N>1?n/(N-1):0;let st=ST[0][1];ST.forEach(s=>{if(f>=s[0])st=s[1];});
    if(st!==lastStage){tag.classList.add('flip');setTimeout(()=>{tag.textContent=st;tag.classList.remove('flip');},animate?380:0);lastStage=st;}
    if(!animate||lastX==null){R.style.transform=`translateX(${x}px)`;lastX=x;return;}
    const x0=lastX,dx=x-x0,h=Math.min(70,18+Math.abs(dx)*.12),dur=Math.min(900,420+Math.abs(dx)*.6);
    R.animate([{transform:`translateX(${x0}px)`},{transform:`translateX(${x}px)`}],{duration:dur,easing:'cubic-bezier(.45,0,.2,1)',fill:'forwards'});
    pk.animate([{transform:'translateY(0) rotate(0) scale(1,1)'},{transform:'translateY(2px) scale(1.15,.82)',offset:.08},{transform:`translateY(${-h}px) rotate(${dx>0?200:-200}deg) scale(1)`,offset:.5},{transform:'translateY(0) rotate(360deg) scale(1.2,.78)',offset:.88},{transform:'translateY(0) rotate(360deg) scale(1,1)'}],{duration:dur,easing:'linear'});
    trail.style.width=Math.abs(dx)+'px';trail.style.left=(dx>0?-dx:0)+'px';trail.style.transform=dx>0?'none':'scaleX(-1)';
    trail.animate([{opacity:0},{opacity:.8,offset:.3},{opacity:0}],{duration:dur+200});
    if(f>=.94)burst.animate([{transform:'scale(.2)',opacity:1},{transform:'scale(2.2)',opacity:0}],{duration:900,delay:dur-80,easing:'ease-out'});
    lastX=x;setTimeout(()=>{R.getAnimations().forEach(a=>{try{a.commitStyles();a.cancel();}catch(e){}});},dur+30);}
  let lastN=0;const tryPlace=(n,a,k=0)=>{const d=prog.children[n];if((!d||!d.getBoundingClientRect().width)&&k<30){setTimeout(()=>tryPlace(n,a,k+1),120);return;}place(n,a&&lastX!=null);};
  document.addEventListener('lm:slide',e=>{lastN=e.detail.n;setTimeout(()=>tryPlace(e.detail.n,true),60);});
  addEventListener('resize',()=>{const a=[...prog.children].findIndex(d=>d.querySelector('i')&&d.querySelector('i').style.width==='100%'&&!(d.nextSibling&&d.nextSibling.querySelector('i').style.width==='100%'));place(Math.max(0,a),false);});
  setTimeout(()=>{if(lastX==null)place(0,false);},500);
})();
/* Parcel cutaway modal: click the riding parcel or press K */
(function(){let box=null,sc=null;
  function open(){if(!window.LM3D||!LM3D.ParcelScene)return;if(!box){box=document.createElement('div');box.id='pcBox';
    box.innerHTML=`<style>#pcBox{position:fixed;inset:0;z-index:190;display:none;place-items:center;background:radial-gradient(circle at 50% 45%,rgba(10,40,70,.88),rgba(2,6,14,.95));backdrop-filter:blur(8px)}#pcBox .st{position:relative;width:min(1100px,80vw);height:min(680px,70vh)}#pcBox h3{position:absolute;left:0;top:-64px;margin:0;font:800 40px var(--disp,sans-serif);color:#fff}#pcBox h3 em{font-style:normal;color:#B4FF39}#pcBox .ly{position:absolute;right:0;top:40px;display:flex;flex-direction:column;gap:12px;font:600 16px var(--body,sans-serif);color:#cfefff}#pcBox .ly i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:10px;vertical-align:-1px}#pcBox .x{position:absolute;left:50%;bottom:-34px;transform:translateX(-50%);font:600 12px var(--mono,monospace);letter-spacing:.2em;color:rgba(207,239,255,.5)}</style>
    <div class="st"><h3>Ծանրոցի <em>ներսում</em></h3><div class="ly"><span><i style="background:#c89a5a"></i>ստվարաթղթե տուփ</span><span><i style="background:#B4FF39"></i>Globbing ժապավեն</span><span><i style="background:#fbfbf7"></i>պիտակ՝ երթուղի, բջիջ, PIN</span><span><i style="background:#dff6ff"></i>պղպջակավոր թաղանթ</span><span><i style="background:#101820;border:1px solid #00E5FF"></i>ապրանքը</span></div><div class="x">K / Esc / կլիկ — փակել</div></div>`;
    document.body.appendChild(box);box.addEventListener('click',close);}
    box.style.display='grid';if(!sc){sc=new LM3D.ParcelScene(box.querySelector('.st'));}sc.start();}
  function close(){if(box){box.style.display='none';sc&&sc.stop();}}
  addEventListener('keydown',e=>{if(!document.body.classList.contains('started'))return;if(e.key==='k'||e.key==='K'||e.key==='կ'){box&&box.style.display==='grid'?close():open();}else if(e.key==='Escape')close();});
  const pk=document.querySelector('#parcelRide .pk');if(pk){pk.style.pointerEvents='auto';pk.style.cursor='pointer';pk.addEventListener('click',open);}
})();
