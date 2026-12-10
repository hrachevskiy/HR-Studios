/* Phone remote: press Q → a QR code appears; scan it with the phone and the phone becomes a clicker
   (next / back / voice / blackout) that also shows the current slide title and timer.
   Peer-to-peer over WebRTC (PeerJS public broker); needs internet in the room. */
(function(){
  const REMOTE_BASE=window.LM_REMOTE_BASE||'https://hrachevskiy.github.io/hr-studios/lastmile-v2/';
  let peer=null,conns=[],box=null;
  const load=src=>new Promise((r,j)=>{if(document.querySelector(`script[src="${src}"]`))return r();const s=document.createElement('script');s.src=src;s.onload=r;s.onerror=j;document.head.appendChild(s);});
  const key=k=>{document.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true}));window.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true}));};
  function info(){const s=document.querySelector('.slide.active');const all=[...document.querySelectorAll('#deck .slide')];return {t:'info',n:all.indexOf(s)+1,N:all.length,title:s?(s.dataset.t||s.querySelector('h1,h2')?.textContent||''):'',timer:document.getElementById('timer')?.textContent||''};}
  function send(){const m=info();conns.forEach(c=>{try{c.open&&c.send(m);}catch(e){}});}
  async function open(){
    if(!box){box=document.createElement('div');box.id='rmBox';box.innerHTML=`<style>#rmBox{position:fixed;inset:0;z-index:200;display:grid;place-items:center;background:rgba(2,6,14,.82);backdrop-filter:blur(10px)}#rmBox .in{padding:34px 40px;border-radius:26px;background:linear-gradient(160deg,rgba(12,26,48,.96),rgba(4,10,22,.98));border:1px solid rgba(0,229,255,.3);text-align:center;color:#cfefff;font:500 15px var(--body,sans-serif);box-shadow:0 30px 80px rgba(0,0,0,.5)}#rmBox h3{margin:0 0 6px;font:800 26px var(--disp,sans-serif);color:#fff}#rmBox .qr{margin:18px auto;width:260px;height:260px;background:#fff;border-radius:16px;padding:14px}#rmBox .qr canvas,#rmBox .qr img{width:100%!important;height:100%!important}#rmBox .code{font:700 22px var(--mono,monospace);letter-spacing:.3em;color:#B4FF39}#rmBox .st{margin-top:10px;font-size:13px;opacity:.7}#rmBox .x{margin-top:16px;opacity:.55;font-size:12px}</style><div class="in"><h3>📱 Հեռակառավարում</h3><div>Սքանավորեք QR-ը հեռախոսով</div><div class="qr" id="rmQr"></div><div class="code" id="rmCode">····</div><div class="st" id="rmSt">միացում…</div><div class="x">Q / Esc — փակել</div></div>`;document.body.appendChild(box);box.addEventListener('click',e=>{if(e.target===box)close();});}
    box.style.display='grid';
    if(peer)return;
    try{await load('https://cdnjs.cloudflare.com/ajax/libs/peerjs/1.5.4/peerjs.min.js');await load('https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js');}catch(e){document.getElementById('rmSt').textContent='Ինտերնետ չկա — հեռակառավարումը հասանելի չէ';return;}
    const code=String(Math.floor(1000+Math.random()*9000));const id='lastmile-'+code+'-'+Math.random().toString(36).slice(2,6);
    peer=new Peer(id);
    peer.on('open',()=>{const base=/^https?:/.test(location.protocol)?location.href.replace(/[#?].*$/,'').replace(/[^/]*$/,''):REMOTE_BASE;const url=base+'remote.html#'+id;
      document.getElementById('rmQr').innerHTML='';new QRCode(document.getElementById('rmQr'),{text:url,width:232,height:232,colorDark:'#04101c',colorLight:'#ffffff',correctLevel:QRCode.CorrectLevel.M});
      document.getElementById('rmCode').textContent=id.split('-').slice(1).join('-');document.getElementById('rmSt').textContent='սպասում ենք հեռախոսին…';});
    peer.on('error',e=>{document.getElementById('rmSt').textContent='սխալ՝ '+e.type;});
    peer.on('connection',c=>{conns.push(c);c.on('open',()=>{document.getElementById('rmSt').textContent='✓ հեռախոսը միացված է';setTimeout(close,900);send();});
      c.on('data',d=>{if(!d||!d.cmd)return;if(d.cmd==='next')key('ArrowRight');else if(d.cmd==='prev')key('ArrowLeft');else if(d.cmd==='black')black();else if(d.cmd==='voice'&&window.LMA&&LMA.setVoice)LMA.setVoice(!LMA.voiceOn);setTimeout(send,400);});
      c.on('close',()=>{conns=conns.filter(x=>x!==c);});});}
  function black(){let b=document.getElementById('rmBlack');if(!b){b=document.createElement('div');b.id='rmBlack';b.style.cssText='position:fixed;inset:0;background:#000;z-index:300;opacity:0;transition:opacity .5s;pointer-events:none';document.body.appendChild(b);}b.style.opacity=b.style.opacity==='1'?'0':'1';}
  function close(){if(box)box.style.display='none';}
  addEventListener('keydown',e=>{if(!document.body.classList.contains('started'))return;if(e.key==='q'||e.key==='Q'||e.key==='ք'){e.preventDefault();box&&box.style.display==='grid'?close():open();}else if(e.key==='Escape')close();});
  document.addEventListener('lm:slide',()=>setTimeout(send,200));setInterval(()=>{if(conns.length)send();},5000);
})();
