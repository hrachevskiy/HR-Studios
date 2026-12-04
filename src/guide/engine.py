# -*- coding: utf-8 -*-
# H/R Studios · «Claude սկսնակների համար» — static docs-site generator (Starlight-like layout, no build tools).
import os, re, html, json
E = lambda s: html.escape(str(s))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "claude-guide")
CHECKED = "04.12.2026"

CSS = r"""
:root{--bg:#faf7f2;--bg2:#f2ede4;--pan:#ffffff;--tx:#1f1d1a;--mut:#6b655c;--line:#e4dccf;--acc:#c4623a;--acc2:#e9a07c;--accbg:#fbeee6;--ok:#2f7d4f;--okbg:#e6f3ea;--warn:#a8650c;--warnbg:#fdf1dc;--bad:#b3362c;--badbg:#fbe7e4;--info:#2d5f99;--infobg:#e7eef8;--code:#f1ebe1;--sh:0 1px 2px rgba(0,0,0,.04),0 6px 24px rgba(60,40,20,.06)}
html.dark{--bg:#171513;--bg2:#1f1c19;--pan:#221f1b;--tx:#f0ebe3;--mut:#a39a8d;--line:#35302a;--acc:#e98a5f;--acc2:#c4623a;--accbg:#33241c;--ok:#69c48d;--okbg:#1c2b21;--warn:#e9b360;--warnbg:#2e2516;--bad:#f08a80;--badbg:#321c1a;--info:#8ab4ee;--infobg:#1b2433;--code:#2a2621;--sh:0 1px 2px rgba(0,0,0,.3),0 8px 30px rgba(0,0,0,.25)}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--tx);font:17px/1.7 'Noto Sans Armenian',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--acc)}a:hover{text-decoration-thickness:2px}
code,kbd{font-family:'JetBrains Mono',ui-monospace,monospace;font-size:.88em;background:var(--code);padding:.1em .4em;border-radius:6px}
kbd{border:1px solid var(--line);border-bottom-width:3px}
/* header */
.hdr{position:sticky;top:0;z-index:50;height:64px;display:flex;align-items:center;gap:14px;padding:0 20px;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--tx);font-weight:800;font-size:17px}
.brand svg{width:30px;height:30px}.brand small{display:block;font-weight:500;font-size:11.5px;color:var(--mut);line-height:1}
.hdr .sp{flex:1}.hbtn{border:1px solid var(--line);background:var(--pan);color:var(--tx);border-radius:10px;height:38px;padding:0 12px;cursor:pointer;font:600 14px 'Noto Sans Armenian';display:flex;align-items:center;gap:8px;text-decoration:none}
.hbtn:hover{border-color:var(--acc)}#menuBtn{display:none}
.search{position:relative}.search input{height:38px;width:240px;border:1px solid var(--line);background:var(--pan);color:var(--tx);border-radius:10px;padding:0 12px 0 34px;font:15px 'Noto Sans Armenian'}
.search svg{position:absolute;left:10px;top:10px;width:18px;height:18px;opacity:.5}
.sres{position:absolute;top:44px;right:0;width:380px;max-height:60vh;overflow:auto;background:var(--pan);border:1px solid var(--line);border-radius:12px;box-shadow:var(--sh);display:none;padding:6px}
.sres.on{display:block}.sres a{display:block;padding:9px 12px;border-radius:8px;text-decoration:none;color:var(--tx)}.sres a:hover,.sres a.f{background:var(--accbg)}.sres a small{display:block;color:var(--mut);font-size:13px}
/* layout */
.wrap{display:grid;grid-template-columns:290px minmax(0,1fr) 230px;max-width:1480px;margin:0 auto}
.side{position:sticky;top:64px;height:calc(100vh - 64px);overflow:auto;padding:22px 14px 40px 22px;border-right:1px solid var(--line)}
.side h4{margin:18px 0 6px;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.side a{display:flex;gap:10px;align-items:baseline;padding:6px 10px;border-radius:8px;text-decoration:none;color:var(--tx);font-size:15px;line-height:1.35}
.side a i{font:600 12px 'JetBrains Mono';font-style:normal;color:var(--mut);min-width:20px}
.side a:hover{background:var(--bg2)}.side a.on{background:var(--accbg);color:var(--acc);font-weight:700}.side a.on i{color:var(--acc)}
.side .done{margin-left:auto;font-size:12px;color:var(--ok);display:none}.side a.read .done{display:inline}
main{padding:34px 48px 80px;min-width:0}
.toc{position:sticky;top:64px;height:calc(100vh - 64px);overflow:auto;padding:30px 18px;font-size:14px}
.toc h5{margin:0 0 8px;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.toc a{display:block;padding:4px 0 4px 12px;border-left:2px solid var(--line);color:var(--mut);text-decoration:none;line-height:1.35}.toc a.on{border-color:var(--acc);color:var(--acc);font-weight:600}
.toc .prg{margin-top:16px;height:6px;border-radius:4px;background:var(--line);overflow:hidden}.toc .prg i{display:block;height:100%;width:0;background:var(--acc)}
/* article */
article{max-width:780px}
.crumb{font-size:13.5px;color:var(--mut);display:flex;gap:8px;flex-wrap:wrap;align-items:center}.crumb b{color:var(--acc)}
h1{font-size:clamp(32px,4.2vw,46px);line-height:1.15;margin:8px 0 10px;letter-spacing:-.01em}
.meta{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0 26px;font-size:13.5px}.meta span{background:var(--bg2);border:1px solid var(--line);border-radius:999px;padding:3px 12px;color:var(--mut)}
h2{font-size:27px;line-height:1.25;margin:52px 0 12px;padding-top:6px;scroll-margin-top:80px}
h2 .n{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--accbg);color:var(--acc);font:800 15px 'JetBrains Mono';margin-right:10px;vertical-align:4px}
h3{font-size:20px;margin:30px 0 8px}
p,li{color:var(--tx)}ul,ol{padding-left:1.3em}li{margin:5px 0}
.lead{font-size:19.5px;color:var(--mut);line-height:1.65}
/* callouts */
.cl{border-radius:14px;padding:16px 18px 16px 54px;margin:22px 0;position:relative;border:1px solid transparent}
.cl::before{position:absolute;left:16px;top:15px;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;font:800 15px 'JetBrains Mono'}
.cl b.t{display:block;margin-bottom:2px}.cl p{margin:6px 0}
.cl.tip{background:var(--okbg);border-color:color-mix(in srgb,var(--ok) 30%,transparent)}.cl.tip::before{content:"✓";background:var(--ok);color:#fff}
.cl.warn{background:var(--warnbg);border-color:color-mix(in srgb,var(--warn) 30%,transparent)}.cl.warn::before{content:"!";background:var(--warn);color:#fff}
.cl.bad{background:var(--badbg);border-color:color-mix(in srgb,var(--bad) 30%,transparent)}.cl.bad::before{content:"✕";background:var(--bad);color:#fff}
.cl.info{background:var(--infobg);border-color:color-mix(in srgb,var(--info) 30%,transparent)}.cl.info::before{content:"i";background:var(--info);color:#fff}
.cl.an{background:var(--accbg);border-color:color-mix(in srgb,var(--acc) 30%,transparent)}.cl.an::before{content:"≈";background:var(--acc);color:#fff}
/* boxes */
.why{background:var(--pan);border:1px solid var(--line);border-left:5px solid var(--acc);border-radius:14px;padding:18px 22px;box-shadow:var(--sh)}
.why h4{margin:0 0 6px;font-size:15px;color:var(--acc);text-transform:uppercase;letter-spacing:.06em}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.card{background:var(--pan);border:1px solid var(--line);border-radius:16px;padding:18px 18px;box-shadow:var(--sh)}
.card h4{margin:0 0 6px;font-size:17px}.card p{margin:0;font-size:15.5px;color:var(--mut)}.card .ic{font-size:26px;line-height:1;margin-bottom:8px}
.fig{margin:26px 0;background:var(--pan);border:1px solid var(--line);border-radius:18px;padding:22px;box-shadow:var(--sh);overflow:hidden}
.fig svg{width:100%;height:auto;display:block}.fig figcaption,.fcap{font-size:14px;color:var(--mut);margin-top:12px;text-align:center}
table{width:100%;border-collapse:collapse;font-size:15.5px;margin:18px 0}th{text-align:left;font-size:13px;letter-spacing:.04em;text-transform:uppercase;color:var(--mut);border-bottom:2px solid var(--line);padding:10px}
td{padding:11px 10px;border-bottom:1px solid var(--line);vertical-align:top}tr:hover td{background:var(--bg2)}
.tw{overflow-x:auto}
/* prompt box */
.pr{position:relative;background:var(--code);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:16px 0;font-size:16px;white-space:pre-wrap}
.pr .lb{position:absolute;top:-11px;left:14px;background:var(--acc);color:#fff;font:700 12px 'Noto Sans Armenian';border-radius:6px;padding:1px 9px}
.pr.bad .lb{background:var(--bad)}.pr.good .lb{background:var(--ok)}
.cp{position:absolute;top:10px;right:10px;border:1px solid var(--line);background:var(--pan);color:var(--tx);border-radius:8px;font:600 12.5px 'Noto Sans Armenian';padding:4px 10px;cursor:pointer;opacity:.85}.cp:hover{opacity:1;border-color:var(--acc)}
/* steps */
.steps{counter-reset:s;list-style:none;padding:0;margin:18px 0}.steps>li{counter-increment:s;position:relative;padding:4px 0 18px 58px;margin:0;border-left:2px dashed var(--line);margin-left:20px}
.steps>li:last-child{border-color:transparent}.steps>li::before{content:counter(s);position:absolute;left:-21px;top:0;width:40px;height:40px;border-radius:12px;background:var(--acc);color:#fff;display:grid;place-items:center;font:800 17px 'JetBrains Mono';box-shadow:0 0 0 6px var(--bg)}
.steps>li b.h{display:block;font-size:18px;margin-bottom:2px}
/* try / quiz */
.try{background:linear-gradient(135deg,var(--accbg),var(--pan));border:1px solid var(--line);border-radius:18px;padding:20px 22px;margin:26px 0}
.try h4{margin:0 0 8px;display:flex;gap:10px;align-items:center;font-size:18px}
.quiz{border:1px solid var(--line);border-radius:18px;padding:6px 22px 18px;background:var(--pan);margin:24px 0}
.q{padding:14px 0;border-bottom:1px solid var(--line)}.q:last-child{border:0}.q p{font-weight:700;margin:6px 0 10px}
.q button{display:block;width:100%;text-align:left;border:1px solid var(--line);background:var(--bg);color:var(--tx);border-radius:10px;padding:10px 14px;margin:7px 0;cursor:pointer;font:15.5px 'Noto Sans Armenian';transition:.2s}
.q button:hover{border-color:var(--acc)}.q button.ok{background:var(--okbg);border-color:var(--ok)}.q button.no{background:var(--badbg);border-color:var(--bad)}
.q .ex{display:none;font-size:15px;color:var(--mut);margin-top:8px;padding:10px 12px;border-radius:10px;background:var(--bg2)}.q.done .ex{display:block}
.qs{font:700 14px 'JetBrains Mono';color:var(--acc);margin-top:10px}
/* video */
.vid{position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#000 center/cover;cursor:pointer;box-shadow:var(--sh);margin:14px 0 6px}
.vid::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.65),rgba(0,0,0,0) 55%)}
.vid .pl{position:absolute;left:50%;top:50%;width:76px;height:54px;margin:-27px 0 0 -38px;border-radius:14px;background:#e33;display:grid;place-items:center;z-index:2;transition:transform .2s}.vid:hover .pl{transform:scale(1.1)}
.vid .pl::before{content:"";border-left:20px solid #fff;border-top:12px solid transparent;border-bottom:12px solid transparent;margin-left:5px}
.vid .vt{position:absolute;left:16px;right:16px;bottom:12px;color:#fff;z-index:2;font-weight:700;font-size:16px;line-height:1.3}.vid .vt small{display:block;font-weight:500;opacity:.8;font-size:13px}
.vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0;z-index:3}
.vmeta{font-size:14px;color:var(--mut);margin-bottom:18px}
/* pager */
.pager{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:56px}.pager a{border:1px solid var(--line);background:var(--pan);border-radius:14px;padding:14px 18px;text-decoration:none;color:var(--tx);transition:.2s}
.pager a:hover{border-color:var(--acc);transform:translateY(-2px)}.pager small{display:block;color:var(--mut);font-size:13px}.pager .nx{text-align:right}.pager b{color:var(--acc)}
.srcs{margin-top:40px;border:1px solid var(--line);border-radius:14px;background:var(--pan)}.srcs summary{cursor:pointer;padding:12px 18px;font-weight:700}.srcs ol{margin:0;padding:0 22px 16px 40px;font-size:14.5px}
.foot{border-top:1px solid var(--line);padding:26px 20px;text-align:center;color:var(--mut);font-size:13.5px}
/* H/R brand */
.hrb{display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-size:14px;background:var(--pan);border:1px dashed var(--acc);border-radius:12px;padding:8px 12px;margin:0 0 18px}
.hrb .hrl{font:800 12px 'JetBrains Mono';background:var(--acc);color:#fff;border-radius:6px;padding:2px 7px}.hrb span:nth-child(2){flex:1}
.hrb a{font-weight:700;text-decoration:none;border:1px solid var(--line);border-radius:8px;padding:2px 10px;background:var(--bg)}.hrb a:hover{border-color:var(--acc)}
.hrcard{display:grid;grid-template-columns:120px 1fr;gap:22px;align-items:center;margin:46px 0 0;padding:24px;border-radius:22px;border:1px solid var(--line);background:radial-gradient(circle at 0 0,color-mix(in srgb,var(--acc) 18%,transparent),transparent 60%),var(--pan);box-shadow:var(--sh)}
.hrcard h3{margin:0 0 4px;font-size:24px}.hrcard small{color:var(--mut)}.hrcard p{margin:4px 0 12px;color:var(--mut)}.hrbtns{display:flex;flex-wrap:wrap;gap:10px}.hrbtns .btn{padding:9px 14px;font-size:14.5px}
.hrspin{transform-origin:60px 60px;animation:hrs 14s linear infinite}@keyframes hrs{to{transform:rotate(360deg)}}
@media (max-width:860px){.hrcard{grid-template-columns:1fr}.hrcl svg{width:90px}}
/* level badge */
.lv{display:inline-flex;gap:6px;align-items:center;font-weight:700;color:var(--acc)}
/* hero (start page) */
.hero{border-radius:26px;padding:38px 34px;background:radial-gradient(circle at 85% 20%,color-mix(in srgb,var(--acc) 25%,transparent),transparent 45%),linear-gradient(135deg,var(--pan),var(--accbg));border:1px solid var(--line);position:relative;overflow:hidden}
.hero h1{font-size:clamp(30px,3.6vw,46px);margin:10px 0}.hero .lead{max-width:620px}
.hero .cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border-radius:12px;background:var(--acc);color:#fff;text-decoration:none;font-weight:700}.btn.o{background:var(--pan);color:var(--tx);border:1px solid var(--line)}
.map{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin:22px 0}.map a{text-decoration:none;color:var(--tx)}
.map .card{transition:.2s;height:100%}.map a:hover .card{border-color:var(--acc);transform:translateY(-3px)}
.map .card ul{margin:8px 0 0;padding-left:1.1em;font-size:14.5px;color:var(--mut)}
/* chat mock */
.chat{background:var(--bg);border:1px solid var(--line);border-radius:18px;padding:18px;display:flex;flex-direction:column;gap:12px;min-height:200px}
.msg{max-width:86%;padding:11px 15px;border-radius:16px;font-size:15.5px;line-height:1.55;opacity:0;transform:translateY(10px);transition:.5s}
.msg.u{align-self:flex-end;background:var(--acc);color:#fff;border-bottom-right-radius:4px}.msg.a{align-self:flex-start;background:var(--pan);border:1px solid var(--line);border-bottom-left-radius:4px}
.msg.show{opacity:1;transform:none}.msg .av{font-weight:800;font-size:12.5px;color:var(--acc);display:block;margin-bottom:3px}
.typing{display:inline-flex;gap:4px}.typing i{width:7px;height:7px;border-radius:50%;background:var(--mut);animation:tp 1s infinite}.typing i:nth-child(2){animation-delay:.15s}.typing i:nth-child(3){animation-delay:.3s}
@keyframes tp{50%{transform:translateY(-5px);opacity:.4}}
.replay{margin-top:10px;border:1px solid var(--line);background:var(--pan);color:var(--tx);border-radius:10px;padding:6px 14px;cursor:pointer;font:600 14px 'Noto Sans Armenian'}
/* tokens */
.tok{display:flex;flex-wrap:wrap;gap:5px;font:600 16px 'Noto Sans Armenian'}.tok span{padding:4px 7px;border-radius:7px;border:1px solid rgba(0,0,0,.08);animation:pop .4s both}
@keyframes pop{from{transform:scale(.6);opacity:0}}
/* bars */
.pb{display:grid;grid-template-columns:150px 1fr 60px;gap:10px;align-items:center;margin:7px 0;font-size:15px}.pb .b{height:26px;border-radius:7px;background:var(--bg2);overflow:hidden}.pb .b i{display:block;height:100%;width:0;background:var(--acc);border-radius:7px;transition:width .9s cubic-bezier(.2,.8,.2,1)}
.pb.top .b i{background:linear-gradient(90deg,var(--acc),var(--acc2))}
/* hotspot mock */
.hs{position:relative}.hs .dot{position:absolute;width:30px;height:30px;border-radius:50%;background:var(--acc);color:#fff;font:800 14px 'JetBrains Mono';display:grid;place-items:center;cursor:pointer;box-shadow:0 0 0 6px color-mix(in srgb,var(--acc) 30%,transparent);animation:pul 2s infinite;border:0}
@keyframes pul{50%{box-shadow:0 0 0 12px color-mix(in srgb,var(--acc) 10%,transparent)}}
.hs .dot.on{background:var(--tx);animation:none}
.hsl{display:grid;gap:8px;margin-top:14px}.hsl div{display:grid;grid-template-columns:30px 1fr;gap:10px;padding:8px 10px;border-radius:10px;cursor:pointer;font-size:15px}.hsl div b{color:var(--acc);font-family:'JetBrains Mono'}.hsl div.on{background:var(--accbg)}
/* builder */
.bld{display:grid;gap:8px}.bld label{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border:1px solid var(--line);border-radius:12px;cursor:pointer;background:var(--bg);font-size:15px}
.bld label input{margin-top:5px;accent-color:var(--acc);width:18px;height:18px}.bld label.on{border-color:var(--acc);background:var(--accbg)}
.meter{height:14px;border-radius:8px;background:var(--bg2);overflow:hidden;margin:10px 0 4px}.meter i{display:block;height:100%;background:linear-gradient(90deg,var(--bad),var(--warn),var(--ok));transition:width .5s;width:10%}
/* reveal */
.rv{opacity:0;transform:translateY(16px);transition:opacity .6s,transform .6s}.rv.in{opacity:1;transform:none}
@media (max-width:1180px){.wrap{grid-template-columns:270px minmax(0,1fr)}.toc{display:none}}
@media (max-width:860px){.wrap{grid-template-columns:1fr}.side{position:fixed;left:0;top:64px;width:300px;background:var(--bg);z-index:40;transform:translateX(-100%);transition:transform .3s;box-shadow:var(--sh)}
 body.menu .side{transform:none}#menuBtn{display:flex}main{padding:24px 18px 60px}.search input{width:110px}.sres{width:280px;right:-90px}.hdr{gap:8px;padding:0 10px}.brand>span{font-size:13.5px;line-height:1.15}.hdr a.hbtn{display:none}.brand svg{width:26px;height:26px}.fig{padding:14px;overflow-x:auto}.fig>svg{min-width:600px}.hero{padding:26px 20px}.grid2,.grid3,.map{grid-template-columns:1fr}.brand small{display:none}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}.rv{opacity:1;transform:none}}
"""

LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="var(--acc)"/><g stroke="#fff" stroke-width="3.2" stroke-linecap="round">' + "".join(f'<line x1="20" y1="20" x2="{20+11*__import__("math").cos(a):.1f}" y2="{20+11*__import__("math").sin(a):.1f}"/>' for a in [i*0.785 for i in range(8)]) + '</g><circle cx="20" cy="20" r="4" fill="#fff"/></svg>'

JS = r"""<script>
(function(){
const H=document.documentElement;
try{if(localStorage.getItem('cg-theme')==='dark'||(!localStorage.getItem('cg-theme')&&matchMedia('(prefers-color-scheme:dark)').matches))H.classList.add('dark')}catch(e){}
document.getElementById('themeBtn').onclick=()=>{H.classList.toggle('dark');try{localStorage.setItem('cg-theme',H.classList.contains('dark')?'dark':'light')}catch(e){}};
document.getElementById('menuBtn').onclick=()=>document.body.classList.toggle('menu');
// read marks
let read={};try{read=JSON.parse(localStorage.getItem('cg-read')||'{}')}catch(e){}
document.querySelectorAll('.side a[data-slug]').forEach(a=>{if(read[a.dataset.slug])a.classList.add('read')});
// toc
const hs=[...document.querySelectorAll('article h2[id]')],toc=document.querySelector('.toc .lst');
if(toc){toc.innerHTML=hs.map(h=>`<a href="#${h.id}">${h.textContent}</a>`).join('');
 const links=[...toc.querySelectorAll('a')],bar=document.querySelector('.toc .prg i');
 const on=()=>{let k=0;hs.forEach((h,i)=>{if(h.getBoundingClientRect().top<120)k=i});links.forEach((l,i)=>l.classList.toggle('on',i===k));
  const p=scrollY/(document.documentElement.scrollHeight-innerHeight);if(bar)bar.style.width=Math.min(100,p*100)+'%';
  if(p>.85&&window.SLUG&&!read[SLUG]){read[SLUG]=1;try{localStorage.setItem('cg-read',JSON.stringify(read))}catch(e){}const a=document.querySelector(`.side a[data-slug="${SLUG}"]`);if(a)a.classList.add('read')}};
 addEventListener('scroll',on,{passive:true});on()}
// copy
document.querySelectorAll('.pr[data-copy]').forEach(p=>{const b=document.createElement('button');b.className='cp';b.textContent='Պատճենել';p.appendChild(b);
 b.onclick=()=>{const t=p.querySelector('.tx').innerText;navigator.clipboard&&navigator.clipboard.writeText(t).then(()=>{b.textContent='Պատճենված ✓';setTimeout(()=>b.textContent='Պատճենել',1600)})}});
// quiz
document.querySelectorAll('.quiz').forEach(qz=>{const qs=[...qz.querySelectorAll('.q')];let sc=0,dn=0;const out=qz.querySelector('.qs');
 qs.forEach(q=>q.querySelectorAll('button').forEach(b=>b.onclick=()=>{if(q.classList.contains('done'))return;q.classList.add('done');dn++;
  if(b.dataset.ok){b.classList.add('ok');sc++}else{b.classList.add('no');q.querySelector('button[data-ok]').classList.add('ok')}
  if(out)out.textContent=`Արդյունք՝ ${sc} / ${qs.length}`+(dn===qs.length?(sc===qs.length?' · Հիանալի՛ է 🎉':' · Կարդացեք բացատրությունները և փորձեք նորից'):'')}))});
// video facade
document.querySelectorAll('.vid').forEach(v=>v.onclick=()=>{if(v.querySelector('iframe'))return;const f=document.createElement('iframe');
 f.src='https://www.youtube-nocookie.com/embed/'+v.dataset.id+'?autoplay=1&rel=0'+(v.dataset.t?'&start='+v.dataset.t:'');f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=v.dataset.title||'video';v.appendChild(f)});
// reveal & animated bars
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const t=e.target;t.classList.add('in');t.querySelectorAll('.pb .b i').forEach(i=>i.style.width=i.dataset.w);
  if(t.dataset.chat!==undefined)playChat(t);io.unobserve(t)}}),{threshold:.2});
document.querySelectorAll('.rv,.fig,[data-chat]').forEach(e=>io.observe(e));
// chat sim
window.playChat=function(box){const ms=[...box.querySelectorAll('.msg')];ms.forEach(m=>m.classList.remove('show'));let d=300;
 ms.forEach(m=>{setTimeout(()=>m.classList.add('show'),d);d+=m.classList.contains('u')?900:1500})};
document.querySelectorAll('.replay').forEach(b=>b.onclick=()=>playChat(document.getElementById(b.dataset.for)));
// hotspots
document.querySelectorAll('[data-hs]').forEach(w=>{const dots=[...w.querySelectorAll('.dot')],its=[...w.querySelectorAll('.hsl div')];
 const sel=k=>{dots.forEach((d,i)=>d.classList.toggle('on',i===k));its.forEach((d,i)=>d.classList.toggle('on',i===k))};
 dots.forEach((d,i)=>d.onclick=()=>sel(i));its.forEach((d,i)=>d.onclick=()=>sel(i))});
// prompt builder
document.querySelectorAll('[data-builder]').forEach(b=>{const ls=[...b.querySelectorAll('label')],out=b.querySelector('.bout'),m=b.querySelector('.meter i'),lab=b.querySelector('.mlab');
 const up=()=>{const on=ls.filter(l=>l.querySelector('input').checked);ls.forEach(l=>l.classList.toggle('on',l.querySelector('input').checked));
  out.textContent=on.length?on.map(l=>l.dataset.t).join(' '):'Գրեք ինչ-որ բան...';const p=on.length/ls.length;m.style.width=(10+p*90)+'%';
  lab.textContent=['Շատ թույլ','Թույլ','Միջին','Լավ','Շատ լավ','Գերազանց'][Math.round(p*5)]};
 ls.forEach(l=>l.querySelector('input').onchange=up);up()});
// tokenizer demo
document.querySelectorAll('[data-tok]').forEach(w=>{const inp=w.querySelector('input'),out=w.querySelector('.tok'),cnt=w.querySelector('.tcnt');const cols=['#fde2d3','#dcefe3','#e2e8f8','#f8eccc','#f2dff0','#dff2f5'];
 const run=()=>{const s=inp.value;const parts=s.match(/[Ա-և]{1,4}|[A-Za-z]{1,5}|\d{1,3}|\s+|[^\s]/g)||[];let k=0;
  out.innerHTML=parts.map(p=>/^\s+$/.test(p)?'':`<span style="background:${cols[(k++)%cols.length]};color:#222;animation-delay:${k*.03}s">${p.replace(/</g,'&lt;')}</span>`).join('');cnt.textContent=k};
 inp.oninput=run;run()});
// next-word demo
document.querySelectorAll('[data-nw]').forEach(w=>{const steps=JSON.parse(w.dataset.nw);let i=0;const txt=w.querySelector('.nwt'),bars=w.querySelector('.nwb'),btn=w.querySelector('button');
 const show=()=>{const st=steps[i%steps.length];txt.innerHTML=st.ctx+' <span style="color:var(--acc);font-weight:800">▌</span>';
  bars.innerHTML=st.opts.map((o,k)=>`<div class="pb ${k?'':'top'}"><span>${o[0]}</span><div class="b"><i data-w="${o[1]}%" style="width:0"></i></div><b>${o[1]}%</b></div>`).join('');
  requestAnimationFrame(()=>setTimeout(()=>bars.querySelectorAll('i').forEach(x=>x.style.width=x.dataset.w),30))};
 btn.onclick=()=>{i++;show()};show()});
// search
const idx=window.IDX||[],si=document.getElementById('q'),sr=document.getElementById('sres');
if(si){si.oninput=()=>{const v=si.value.trim().toLowerCase();if(!v){sr.classList.remove('on');return}
  const r=idx.filter(p=>(p.t+' '+p.k).toLowerCase().includes(v)).slice(0,8);
  sr.innerHTML=r.length?r.map((p,i)=>`<a class="${i?'':'f'}" href="${p.u}">${p.t}<small>${p.s}</small></a>`).join(''):'<a>Ոչինչ չի գտնվել</a>';sr.classList.add('on')};
 si.onkeydown=e=>{if(e.key==='Enter'){const a=sr.querySelector('a[href]');if(a)location.href=a.href}if(e.key==='Escape'){si.value='';sr.classList.remove('on')}};
 addEventListener('keydown',e=>{if(e.key==='/'&&document.activeElement!==si){e.preventDefault();si.focus()}});
 document.addEventListener('click',e=>{if(!e.target.closest('.search'))sr.classList.remove('on')})}
})();
</script>"""


BOT="https://t.me/hrworkshop_bot"; CH="https://t.me/hr_workshop_am"; SITE="https://hrachevskiy.github.io/HR-Studios/"
def brand_top(pre):
    return (f'<div class="hrb"><span class="hrl">H/R</span><span>Այս ուղեցույցը մշակել և հավաքել է <b>H/R Studios</b>-ը</span>'
            f'<a href="{BOT}" target="_blank" rel="noopener">🤖 Բոտ</a><a href="{CH}" target="_blank" rel="noopener">📢 Ալիք</a></div>')
def brand_end(pre):
    return (f'<div class="hrcard"><div class="hrcl"><svg viewBox="0 0 120 120"><defs><linearGradient id="hrg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="var(--acc)"/><stop offset="1" stop-color="var(--acc2)"/></linearGradient></defs>'
            f'<rect x="6" y="6" width="108" height="108" rx="28" fill="url(#hrg)"/><text x="60" y="74" text-anchor="middle" font-size="40" font-weight="800" fill="#fff" font-family="JetBrains Mono">H/R</text>'
            f'<circle cx="60" cy="60" r="56" fill="none" stroke="var(--acc)" stroke-width="2" stroke-dasharray="6 10" class="hrspin"/></svg></div>'
            f'<div><small>Ուղեցույցը մշակել և հավաքել է</small><h3>H/R Studios</h3><p>Ուսումնական աշխատանքներ wow դիզայնով՝ կուրսային, պրեզենտացիա, Excel, կայքեր։ '
            f'Հարցեր ունե՞ք Claude-ի կամ ձեր աշխատանքի մասին — գրեք մեր բոտին։</p>'
            f'<div class="hrbtns"><a class="btn" href="{BOT}" target="_blank" rel="noopener">🤖 @hrworkshop_bot</a><a class="btn o" href="{CH}" target="_blank" rel="noopener">📢 Telegram ալիք</a><a class="btn o" href="{SITE}" target="_blank" rel="noopener">🌐 Կայք</a></div></div></div>')

# ------------ helpers used in content ------------
def cl(kind, title, body): return f'<div class="cl {kind}"><b class="t">{title}</b>{body}</div>'
def pr(text, label="Օրինակ հարցում", kind="", copy=True):
    return f'<div class="pr {kind}"{" data-copy" if copy else ""}><span class="lb">{E(label)}</span><div class="tx">{E(text)}</div></div>'
def vid(vid_id, title, who, lang="Անգլերեն", dur="", note="", t=""):
    m = " · ".join(x for x in [who, lang, dur] if x)
    return (f'<div class="vid" data-id="{vid_id}" data-title="{E(title)}"{f" data-t={chr(34)}{t}{chr(34)}" if t else ""} style="background-image:url(https://i.ytimg.com/vi/{vid_id}/hqdefault.jpg)"><div class="pl"></div><div class="vt">{E(title)}<small>{E(m)}</small></div></div>'
            f'<div class="vmeta">{note} <a href="https://www.youtube.com/watch?v={vid_id}" target="_blank" rel="noopener">Բացել YouTube-ում ↗</a></div>')
def quiz(items):
    out = '<div class="quiz"><h4 style="margin:14px 0 0">🧠 Ստուգիր քեզ</h4>'
    for q, opts, ex in items:
        out += f'<div class="q"><p>{q}</p>' + "".join(f'<button{" data-ok=1" if ok else ""}>{o}</button>' for o, ok in opts) + f'<div class="ex">{ex}</div></div>'
    return out + '<div class="qs">Ընտրեք պատասխանները</div></div>'
def tryit(title, body): return f'<div class="try"><h4>🧪 {title}</h4>{body}</div>'
def why(body): return f'<div class="why"><h4>Ինչու՞ է սա պետք իմանալ</h4>{body}</div>'
def fig(svg, cap=""): return f'<figure class="fig">{svg}{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>'
def steps(items): return '<ol class="steps">' + "".join(f'<li><b class="h">{h}</b>{b}</li>' for h, b in items) + "</ol>"
def cards(items, cols=3): return f'<div class="grid{cols}">' + "".join(f'<div class="card rv"><div class="ic">{i}</div><h4>{h}</h4><p>{p}</p></div>' for i, h, p in items) + "</div>"
def tbl(head, rows): return '<div class="tw"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>"
def chat(cid, msgs):
    m = "".join(f'<div class="msg {r}">{"<span class=av>Claude</span>" if r == "a" else ""}{t}</div>' for r, t in msgs)
    return f'<div class="chat" id="{cid}" data-chat>{m}</div><button class="replay" data-for="{cid}">↻ Կրկնել անիմացիան</button>'

def page(slug, title, section, body, nav, idx, depth=1, sources=(), meta=(), num=None):
    pre = "../" * depth
    side = ""
    for sec, items in nav:
        side += f"<h4>{E(sec)}</h4>"
        for s, t, n in items:
            side += f'<a href="{pre}{s}/" data-slug="{s}" class="{"on" if s == slug else ""}"><i>{n}</i><span>{E(t)}</span><span class="done">✓</span></a>'
    flat = [(s, t) for _, it in nav for s, t, _ in it]
    k = [s for s, _ in flat].index(slug)
    pv = flat[k - 1] if k > 0 else None; nx = flat[k + 1] if k + 1 < len(flat) else None
    pager = '<div class="pager">' + (f'<a href="{pre}{pv[0]}/"><small>← Նախորդ</small><b>{E(pv[1])}</b></a>' if pv else "<span></span>") + (f'<a class="nx" href="{pre}{nx[0]}/"><small>Հաջորդ →</small><b>{E(nx[1])}</b></a>' if nx else "<span></span>") + "</div>"
    src = ""
    if sources:
        src = '<details class="srcs"><summary>📚 Աղբյուրներ ({})</summary><ol>'.format(len(sources)) + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in sources) + "</ol></details>"
    mt = '<div class="meta">' + "".join(f"<span>{m}</span>" for m in meta) + f'<span>Ստուգված՝ {CHECKED}</span></div>'
    idxj = json.dumps([dict(u=pre + i["u"], t=i["t"], s=i["s"], k=i["k"]) for i in idx], ensure_ascii=False)
    return f"""<!doctype html><html lang="hy"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} · Claude-ը սկսնակների համար · H/R Studios</title><meta name="description" content="{E(title)} — մանրամասն ուղեցույց հայերենով՝ Claude-ից օգտվել սովորողների համար">
<link rel="icon" href="{pre}../assets/logo_sm.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700;800&display=swap">
<script>try{{if(localStorage.getItem('cg-theme')==='dark'||(!localStorage.getItem('cg-theme')&&matchMedia('(prefers-color-scheme:dark)').matches))document.documentElement.classList.add('dark')}}catch(e){{}}</script>
<style>{CSS}</style></head><body><script>window.SLUG={json.dumps(slug)};window.IDX={idxj};</script>
<header class="hdr"><button class="hbtn" id="menuBtn" aria-label="Մենյու">☰</button><a class="brand" href="{pre}start/">{LOGO}<span>Claude սկսնակների համար<small>H/R Studios · ուղեցույց հայերենով</small></span></a><span class="sp"></span>
<div class="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q" placeholder="Որոնում… ( / )" autocomplete="off"><div class="sres" id="sres"></div></div>
<button class="hbtn" id="themeBtn" aria-label="Մուգ/լուսավոր">◐</button><a class="hbtn" href="{pre}../index.html" title="H/R Studios">H/R</a></header>
<div class="wrap"><nav class="side">{side}</nav><main><article><div class="crumb"><span>{E(section)}</span>{f"<b>· Դաս {num}</b>" if num else ""}</div>{brand_top(pre)}<h1>{E(title)}</h1>{mt}{body}{src}{brand_end(pre)}{pager}</article></main>
<aside class="toc"><h5>Այս էջում</h5><div class="lst"></div><div class="prg"><i></i></div></aside></div>
<div class="foot">Մշակել և հավաքել է <b>H/R Studios</b>-ը · <a href="{BOT}">@hrworkshop_bot</a> · <a href="{CH}">Telegram ալիք</a> · Անկախ ուսումնական ուղեցույց, կապ չունի Anthropic ընկերության հետ · Տեղեկությունները ստուգված են {CHECKED}-ին, ծառայությունները կարող են փոխվել</div>{JS}</body></html>"""

def build(PAGES, NAV):
    idx = [dict(u=p["slug"] + "/", t=p["title"], s=p["section"], k=re.sub(r"<[^>]+>", " ", p["body"])[:1500]) for p in PAGES]
    for p in PAGES:
        d = os.path.join(OUT, p["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf8").write(
            page(p["slug"], p["title"], p["section"], p["body"], NAV, idx, sources=p.get("src", ()), meta=p.get("meta", ()), num=p.get("num")))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf8").write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=start/"><a href="start/">Սկսել</a>')
    print("built", len(PAGES), "pages ->", os.path.abspath(OUT))
