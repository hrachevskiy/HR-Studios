/* Parcel cutaway modal: press K */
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
