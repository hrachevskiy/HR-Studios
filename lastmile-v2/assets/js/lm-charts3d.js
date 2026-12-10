/* 3D charts: hosts with data-b3 get a three.js bar chart while their slide is on screen */
(function(){const D={unit:{unit:'֏',items:[{label:'Կուրիեր',value:1176,color:'#FF2E88'},{label:'PUDO',value:480,color:'#00E5FF'},{label:'Փոստամատ',value:353,color:'#B4FF39'}]}};
  const made=new Map();
  document.addEventListener('lm:slide',e=>{made.forEach((c,h)=>{if(!e.detail.el.contains(h))c.stop();});
    e.detail.el.querySelectorAll('.b3-host').forEach(h=>{if(!window.LM3D||!LM3D.Bars3D)return;let c=made.get(h);
      if(!c){try{c=new LM3D.Bars3D(h,D[h.dataset.b3]);made.set(h,c);}catch(err){const sv=h.parentNode.querySelector('svg');if(sv)sv.style.visibility='visible';return;}}
      setTimeout(()=>{c.t0=null;c.running=false;c.start();},600);});});})();
