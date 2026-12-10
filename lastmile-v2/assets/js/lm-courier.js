/* Courier character: a small Globbing courier lives in the corner, walks in on new slides and reacts
   to the story (tired on the problem slides, happy with lockers, cheering at the result). C toggles. */
(function(){
  const css=document.createElement('style');css.textContent=`
  #courier{position:fixed;right:372px;bottom:30px;z-index:40;width:92px;height:120px;pointer-events:none;transition:transform .9s cubic-bezier(.45,0,.2,1),opacity .5s}
  body:not(.started) #courier,body.intro #courier,body.no-courier #courier{opacity:0}
  #courier.off{transform:translateX(320px);opacity:0}
  #courier svg{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}
  #courier .bob{animation:cBob 2.4s ease-in-out infinite;transform-origin:46px 110px}
  #courier.walk .bob{animation:cWalkBob .42s ease-in-out infinite}
  #courier.walk .lg1{animation:cLeg .42s ease-in-out infinite alternate;transform-origin:40px 86px}
  #courier.walk .lg2{animation:cLeg .42s ease-in-out infinite alternate-reverse;transform-origin:52px 86px}
  #courier.walk .ar1{animation:cArm .42s ease-in-out infinite alternate;transform-origin:32px 58px}
  #courier.cheer .ar1{transform:rotate(150deg);transform-origin:32px 58px}#courier.cheer .ar2{transform:rotate(-150deg);transform-origin:60px 58px}
  #courier.cheer .bob{animation:cJump .55s ease-in-out infinite}
  #courier.sad .hd{transform:translateY(3px) rotate(8deg);transform-origin:46px 46px}#courier.sad .bob{animation:cBob 4s ease-in-out infinite}
  #courier .cloud{opacity:0;transition:opacity .5s}#courier.sad .cloud{opacity:1}
  #courier .drop{animation:cDrop .8s linear infinite}#courier .drop:nth-child(2){animation-delay:.27s}#courier .drop:nth-child(3){animation-delay:.53s}
  #courier .bub{position:absolute;right:70px;bottom:104px;max-width:260px;white-space:nowrap;padding:9px 14px;border-radius:14px 14px 4px 14px;background:rgba(8,20,38,.94);border:1px solid rgba(0,229,255,.4);color:#e9fbff;font:600 14px var(--body,sans-serif);box-shadow:0 10px 30px rgba(0,0,0,.4);opacity:0;transform:translateY(8px) scale(.9);transform-origin:100% 100%;transition:opacity .35s,transform .35s}
  #courier .bub.on{opacity:1;transform:none}
  @keyframes cBob{50%{transform:translateY(-2px)}}@keyframes cWalkBob{50%{transform:translateY(-4px)}}@keyframes cLeg{from{transform:rotate(-24deg)}to{transform:rotate(24deg)}}
  @keyframes cArm{from{transform:rotate(-30deg)}to{transform:rotate(30deg)}}@keyframes cJump{50%{transform:translateY(-12px)}}@keyframes cDrop{from{transform:translateY(0);opacity:1}to{transform:translateY(22px);opacity:0}}`;
  document.head.appendChild(css);
  const el=document.createElement('div');el.id='courier';el.className='off';
  el.innerHTML=`<div class="bub"></div><svg viewBox="0 0 92 120"><g class="cloud"><ellipse cx="46" cy="6" rx="20" ry="8" fill="#5b6b80"/><ellipse cx="34" cy="8" rx="11" ry="7" fill="#6c7d93"/><ellipse cx="58" cy="9" rx="10" ry="6" fill="#6c7d93"/><g fill="#7fd6ff"><rect class="drop" x="36" y="15" width="2" height="6" rx="1"/><rect class="drop" x="46" y="15" width="2" height="6" rx="1"/><rect class="drop" x="56" y="15" width="2" height="6" rx="1"/></g></g>
  <ellipse cx="46" cy="114" rx="22" ry="4" fill="rgba(0,0,0,.35)"/>
  <g class="bob">
   <g class="lg1"><rect x="36" y="84" width="9" height="24" rx="4" fill="#1c2a44"/><rect x="33" y="104" width="14" height="7" rx="3.5" fill="#0c1220"/></g>
   <g class="lg2"><rect x="48" y="84" width="9" height="24" rx="4" fill="#22334f"/><rect x="47" y="104" width="14" height="7" rx="3.5" fill="#0c1220"/></g>
   <path d="M28 58 Q46 50 64 58 L62 90 Q46 94 30 90Z" fill="#00b8d4"/><path d="M28 58 Q46 50 64 58 L63 66 Q46 60 29 66Z" fill="#00E5FF"/><rect x="44" y="60" width="4" height="30" fill="#0090a8"/>
   <g class="ar2"><rect x="60" y="56" width="8" height="26" rx="4" fill="#00b8d4"/><circle cx="64" cy="83" r="4.5" fill="#f2c9a0"/></g>
   <g><rect x="55" y="66" width="24" height="20" rx="2" fill="#c89a5a"/><rect x="55" y="66" width="24" height="5" fill="#e0b878"/><rect x="64" y="66" width="5" height="20" fill="#B4FF39" opacity=".9"/></g>
   <g class="ar1"><rect x="25" y="56" width="8" height="26" rx="4" fill="#00a6c0"/><circle cx="29" cy="83" r="4.5" fill="#f2c9a0"/></g>
   <g class="hd"><circle cx="46" cy="40" r="13" fill="#f2c9a0"/><path d="M32 37 Q33 24 46 24 Q59 24 60 37Z" fill="#B4FF39"/><rect x="56" y="34" width="12" height="4" rx="2" fill="#9be02a"/>
    <circle cx="41" cy="42" r="1.8" fill="#0c1220"/><circle cx="51" cy="42" r="1.8" fill="#0c1220"/><path class="mouth" d="M42 48 Q46 51 50 48" stroke="#8a4b2a" stroke-width="1.8" fill="none" stroke-linecap="round"/></g>
  </g></svg>`;
  document.body.appendChild(el);
  const bub=el.querySelector('.bub'),mouth=el.querySelector('.mouth');
  const L={n_voice:['Նորից տանը չէիք… 😕','sad'],s1:['Ծանոթացե՛ք՝ ես առաքիչն եմ 👋','idle'],s7:['Քիչ հասցե՝ թանկ երթուղի','idle'],s8:['Ես՝ կուրիեր, նա՝ փոստամատ','idle'],
    s20:['Ես թանկ եմ… 1 176 ֏','sad'],s21:['Խցանում… նորից 😩','sad'],n_journey:['Վերջին քայլը իմն է 📦','idle'],s23:['Փոստամատ՝ 24/7 ✓','cheer'],s24:['353 ֏՝ 1 176-ի փոխարեն!','cheer'],
    n_map:['27 նոր փոստամատ 📍','idle'],n_day:['Ցերեկը բոլորը աշխատանքի են…','idle'],n_race:['Ես՝ 18 հասցե, նա՝ 4 փոստամատ 🏁','idle'],s27:['11 ամսում վերադարձ ⏱','cheer'],
    s30:['Գլխավորը՝ բեռնվածությունը','idle'],n_one:['−5,76 մլն ամեն ամիս 🎉','cheer'],n_drone:['Իսկ սա արդեն ապագան է 🚁','cheer'],s36:['Շնորհակալություն! 🙌','cheer']};
  let tm=[];const clr=()=>{tm.forEach(clearTimeout);tm=[];};
  document.addEventListener('lm:slide',e=>{clr();const id=e.detail.el&&e.detail.el.id;const l=L[id];bub.classList.remove('on');el.className='off';
    if(!l||e.detail.n===0)return;
    tm.push(setTimeout(()=>{el.className='walk';},700));
    tm.push(setTimeout(()=>{el.className=l[1]==='idle'?'':l[1];mouth.setAttribute('d',l[1]==='sad'?'M42 50 Q46 47 50 50':'M42 48 Q46 51 50 48');bub.textContent=l[0];bub.classList.add('on');},1650));
    tm.push(setTimeout(()=>bub.classList.remove('on'),7600));});
  addEventListener('keydown',e=>{if(e.key==='c'||e.key==='C'||e.key==='ց')document.body.classList.toggle('no-courier');});
})();
