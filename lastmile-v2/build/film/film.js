/* offline film: deterministic camera moves for every city clip */
(function(){
const T=LM3D.look.API.THREE,H=LM3D.look.API.H,V=(x,y,z)=>new T.Vector3(x,y,z);
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};const eo=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);const io=x=>{x=Math.min(1,Math.max(0,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
// keys: [x, h(above ground), z] ; height interpolated in log space
function path(k){const lg=k.map(p=>V(p[0],Math.log(p[1]),p[2]));const c=new T.CatmullRomCurve3(lg,false,'centripetal');return u=>{const p=c.getPoint(Math.min(1,Math.max(0,u)));return p}}
const gnd=(p,r)=>{let m=0,n=0;for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){m+=H(p.x+i*r,p.z+j*r);n++}return m/n};
function cam(pk,tk){const a=path(pk),b=path(tk);return u=>{const p=a(u),t=b(u);const hp=Math.exp(p.y),ht=Math.exp(t.y);return [V(p.x,gnd(p,120)+hp,p.z),V(t.x,gnd(t,160)+ht-20,t.z)]}}
const pinsAt=(W,f)=>W.pins.forEach((n,i)=>{const a=f(i,n);n.beam.scale.y=Math.max(.001,a.b);n.box.scale.setScalar(Math.max(.001,a.s));n.ring.material.opacity=a.r||0;if(a.rs)n.ring.scale.setScalar(a.rs)});
const place=(c,p,t)=>{c.position.copy(p);c.lookAt(t);return t};
const ST={};
ST.rise={dur:12,tod:16.4,mode:'aerial',sh:2600,ini(sc){this.c=cam([[-900,1900,-5200],[-500,900,-3900],[60,430,-2700]],[[0,20,200],[-150,30,900],[-420,150,2600]])},
 step(r,sc,cm){const U=sc.W.bm.uniforms;const b=Math.min(1,Math.max(0,(r-.5)/7.6));U.build.value=r>9.6?1:Math.pow(b,1.35);sc.cfg.noBuild=false;pinsAt(sc.W,i=>({b:0,s:0}));const [p,t]=this.c(ss(0,1,r/12)*.55+.45*eo(r/12));return place(cm,p,t)}};
ST.dive={dur:14,tod:16.9,mode:'aerial',sh:0,near:1,ini(sc){const E=this.E=LM3D.look.entrance(sc.W);LM3D.look.yard(sc.W);const d=(b,r)=>[E.X+Math.sin(b*Math.PI/180)*r,E.Z-Math.cos(b*Math.PI/180)*r];this.d=d;
  const k=[[300,9400,-1500],[1500,3600,-3900],[1500,900,-2300],[d(342,170)[0],62,d(342,170)[1]],[d(330,42)[0],9,d(330,42)[1]],[d(322,29)[0],4.1,d(322,29)[1]]];
  const t=[[300,20,-1100],[800,20,-900],[900,40,-300],[E.X,30,E.Z],[E.X+1,25,E.Z+2],[E.X-1.5,24.6,E.Z+1]];this.a=path(k);this.b=path(t);this.y=E.Y;
  // route on the pavement: from the street to the locker
  const P=[];for(let i=0;i<=60;i++){const h=i/60;P.push(V(-1.5+Math.sin(h*3.1)*2.2-4*h,.05,15-h*13.6))}this.P=P;const cv=new T.CatmullRomCurve3(P);this.rt=new T.Mesh(new T.TubeGeometry(cv,120,.045,8,false),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{h:{value:0}},vertexShader:'varying vec2 vu;void main(){vu=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform float h;varying vec2 vu;void main(){if(vu.x>h)discard;gl_FragColor=vec4(mix(vec3(.05,.6,.75),vec3(.45,.8,.08),vu.x),.9);}'}));E.G.add(this.rt);E.parcel.visible=true},
 step(r,sc,cm){const E=this.E;sc.W.yard.tick(r+3);const u=r<10.4?io(r/10.4*.98+.01)*.94:.94+.06*eo((r-10.4)/3.4);const p=this.a(u),t=this.b(u);const g0=gnd(p,90),w=ss(400,90,Math.hypot(p.x-E.X,p.z-E.Z));const tg=gnd(t,120);
  const P=V(p.x,(g0*(1-w)+this.y*w)+Math.exp(p.y),p.z),G=V(t.x,(tg*(1-w)+this.y*w)+Math.exp(t.y)-20,t.z);
  const hi=1-ss(.45,.75,u);pinsAt(sc.W,i=>({b:0,s:hi*7}));
  const q=ss(8.6,12.2,r);this.rt.material.uniforms.h.value=ss(8.4,11.6,r);const o=this.P[Math.floor(q*60)];E.parcel.position.set(o.x,.2+Math.abs(Math.sin(r*7))*.12*(q<1?1:0),o.z);E.parcel.rotation.y=q<1?r*1.6:.2;
  const l=ss(11.2,12.4,r);E.leafs.forEach(({leaf:c,sx:h})=>c.position.x=h*(1.45+l*.62));
  sc._sh=Math.max(60,Math.min(3200,P.distanceTo(G)*1.3));return place(cm,P,G)}};
ST.kentron={dur:12.5,tod:16.6,mode:'aerial',sh:1500,near:4,ini(){this.c=cam([[1150,330,-3000],[640,190,-2150],[330,130,-1500],[190,105,-900],[120,92,-560]],[[500,60,-1500],[300,60,-1150],[120,55,-500],[-60,60,200],[-190,72,620]])},
 step(r,sc,cm){pinsAt(sc.W,()=>({b:0,s:1.5}));const u=r/12.5;const [p,t]=this.c(.35*u+.65*(1-Math.pow(1-u,1.7)));return place(cm,p,t)}};
ST.traffic={dur:9,tod:17.2,mode:'aerial',sh:700,near:3,ini(){this.c=cam([[-40,120,-2452],[-150,88,-2440],[-262,70,-2436]],[[-900,20,-2395],[-900,20,-2395],[-1000,22,-2393]])},
 step(r,sc,cm){pinsAt(sc.W,()=>({b:0,s:0}));sc.W.traffic.density=1;sc.W.traffic.speedK=.35;const [p,t]=this.c(1-Math.pow(1-r/9,1.6));return place(cm,p,t)}};
ST.locker={dur:9,tod:16.9,mode:'aerial',sh:45,near:.3,ini(sc){const E=this.E=LM3D.look.entrance(sc.W);LM3D.look.yard(sc.W);E.parcel.visible=true;this.m=new T.Matrix4()},
 step(r,sc,cm){const E=this.E;sc.W.yard.tick(r+17);pinsAt(sc.W,()=>({b:0,s:0}));E.G.updateMatrixWorld();const u=1-Math.pow(1-r/9,1.8);const a=-.95+u*.75,R=11.5-u*3.6;const L=V(-5.6,1.35,-.9);const p=V(L.x+Math.sin(a)*R,2.6-.7*u,L.z+Math.cos(a)*R).applyMatrix4(E.G.matrixWorld),t=V(L.x+1.6+.9*u,1.75,L.z).applyMatrix4(E.G.matrixWorld);E.parcel.position.set(-4.3,.17,.55);E.parcel.rotation.y=.4;return place(cm,p,t)}};
ST.map={dur:10,tod:15.2,mode:'aerial',sh:5200,ini(){this.c=cam([[1500,900,-3300],[2300,2300,-6800],[3300,5150,-10700]],[[0,30,200],[-900,30,300],[-1600,30,0]])},
 step(r,sc,cm){pinsAt(sc.W,(i)=>{const q=Math.min(1,Math.max(0,(r-3.2-i*.14)/.8)),x=q-1,z=q?Math.max(0,1+2.7*x*x*x+1.7*x*x):0;const Z=((r+i*.37)%2.2)/2.2;return {b:0,s:z*11.5,r:q*(1-Z)*.8,rs:4.6*(.5+Z*2.2)}});const w=ss(0,1,r/8.2)*.4+.6*eo(r/8.6);cm.fov=42+14*w;cm.updateProjectionMatrix();const [p,t]=this.c(w);return place(cm,p,t)}};
ST.day={dur:11,tod:7.6,mode:'aerial',sh:2200,ini(sc){sc.W.noPeople=true;this.c=cam([[-1500,520,-2500],[-1150,470,-2560],[-800,430,-2520]],[[-100,40,300],[-140,40,300],[-180,40,300]])},
 step(r,sc,cm){const h=7.6+(18.45-7.6)*(r/11);LM3D.setTOD(h);sc.W.ct=1000+r*95;pinsAt(sc.W,()=>({b:0,s:1.9}));sc.W.traffic.speedK=2.2;const [p,t]=this.c(r/11);return place(cm,p,t)}};
ST.race={dur:14.5,tod:15.6,mode:'race',sh:5200,ini(sc){this.c=cam([[-800,6900,-8000],[-800,6500,-7500]],[[-800,20,100],[-800,20,100]]);this.go=0},
 step(r,sc,cm){if(!this.go){sc.split=.5;sc.race(true);this.go=1;this.t0=sc.raceT0;}sc.raceT0=this.t0-Math.max(0,r-.6)*1000*(22/12.9-1)+ (r<.6?r*1000:600);pinsAt(sc.W,()=>({b:0,s:0}));const [p,t]=this.c(ss(0,1,r/14.5));return place(cm,p,t)}};
ST.drone={dur:14.5,tod:16.8,mode:'finale',sh:900,near:.4,ini(sc){},step(r,sc,cm,dt){pinsAt(sc.W,()=>({b:0,s:0}));const u=sc.finale(r*1.34,dt*1.34,cm);{const D=sc.W.drone,f=sc.fin;D.lookAt(f.b.wx,D.position.y,f.b.wz);D.rotateX(-.10*(1-ss(9,12,r))+Math.sin(r*2.1)*.02);D.rotateZ(Math.sin(r*1.7)*.03)}{const g=sc.fin.tgt.clone();g.y+=.4;cm.position.lerp(g,.55*ss(9.4,13.8,r));cm.lookAt(sc.W.drone.position.clone().lerp(g,.5))}sc._sh=Math.max(40,Math.min(1500,cm.position.distanceTo(sc.fin.tgt)*1.1));return u}};
ST.hub={dur:6,tod:16.8,mode:'aerial',sh:620,near:2,ini(){this.c=cam([[520,250,-900],[330,140,-560],[215,92,-370]],[[60,30,-200],[0,22,0],[-30,20,60]])},step(r,sc,cm){pinsAt(sc.W,()=>({b:0,s:0}));const [p,t]=this.c(1-Math.pow(1-Math.min(1,r/6),1.8));return place(cm,p,t)}};
ST.casc={dur:6,tod:17.2,mode:'aerial',sh:900,near:3,ini(){this.c=cam([[900,330,-2700],[560,220,-2250],[395,165,-1960]],[[250,60,-1300],[190,55,-1000],[120,52,-700]])},step(r,sc,cm){pinsAt(sc.W,()=>({b:0,s:0}));const [p,t]=this.c(1-Math.pow(1-Math.min(1,r/6),1.8));return place(cm,p,t)}};
ST.eve={dur:6,tod:18.35,mode:'aerial',sh:2200,near:4,ini(){this.c=cam([[700,300,-3900],[560,360,-3500],[430,400,-3200]],[[100,120,-600],[-60,150,400],[-160,170,900]])},step(r,sc,cm){pinsAt(sc.W,()=>({b:0,s:0}));const [p,t]=this.c(1-Math.pow(1-Math.min(1,r/6),1.8));return place(cm,p,t)}};
// endless tail: after the flight the camera keeps swaying on a closed path, so the clip can loop under the text
const LP=12,SW={rise:[5,.02],kentron:[7,.03],traffic:[8,.05],locker:[9,.03],hub:[22,.04],casc:[12,.05],eve:[5,.03]};
for(const n in SW){const S=ST[n],D=S.dur,st=S.step.bind(S),[A,Z]=SW[n];S.dur=D+LP+1;S.step=(r,sc,cm,dt)=>{if(r<=D)return st(r,sc,cm,dt);const q=(r-D)/LP*Math.PI*2;
  const g0=st(D-.05,sc,cm,dt).clone(),p0=cm.position.clone();const g=st(D,sc,cm,dt).clone(),p=cm.position.clone();const k=Math.sin(q)*LP/(2*Math.PI);
  const P=p.clone().add(p.clone().sub(p0).multiplyScalar(k/.05)),G=g.clone().add(g.clone().sub(g0).multiplyScalar(k/.05));
  const a=A*Math.PI/180*(1-Math.cos(q))/2,x=P.x-G.x,z=P.z-G.z,m=1-Z*(1-Math.cos(q));P.set(G.x+(x*Math.cos(a)-z*Math.sin(a))*m,G.y+(P.y-G.y)*m,G.z+(x*Math.sin(a)+z*Math.cos(a))*m);
  if(sc.W.yard)sc.W.yard.tick(r+17);cm.position.copy(P);cm.lookAt(G);return G}}
let sc,cur,N,i0,W;const now=performance.now.bind(performance);
window.FILM={shots:Object.fromEntries(Object.entries(ST).map(([k,v])=>[k,v.dur])),
 async open(name,w,h,ss,extra){await LM3D.loadDEM();LM3D.warmCity();await new Promise(r=>setTimeout(r,1800));N=now()+1e6;performance.now=()=>N;cur=ST[name];const host=document.getElementById('h');host.style.cssText=`position:fixed;left:0;top:0;width:${w}px;height:${h}px`;
  sc=new LM3D.CityScene(host,cur.mode);W=sc.W;W.film={ss};W.r.setPixelRatio(1);W.r.setPixelRatio=()=>{};sc.cfg.tod=cur.tod;sc.cfg.noBuild=name!=='rise';sc.cfg.continuous=false;sc.cfg.tilt=['rise','map','race'].includes(name)?.45:0;sc.cfg.cam=[[0,500,-500],[0,0,0]];
  if(name==='map')sc.addLabels(document.createElement('div')),sc.labels.length=0;
  cur.ini&&cur.ini(sc);LM3D.look.life(W);const S=W.shadow,TS=T;W.shadow.on=false;let key='';const U=W.bm.uniforms,scam=S.cam;
  // own steady shadow map: re-rendered only when the view centre really moves
  W.sun=()=>{const c=sc._u||V(0,0,0),raw=sc._sh||cur.sh;const size=Math.pow(1.35,Math.ceil(Math.log(raw)/Math.log(1.35)));const st=size*.22;const d=U.sunDir.value;const P=W.cam.position;const f=c.clone().sub(P);const L=f.length();const m=P.clone().addScaledVector(f.normalize(),Math.min(L,size*.8));
   const k=[Math.round(m.x/st),Math.round(m.z/st),size.toFixed(1),d.x.toFixed(3),d.y.toFixed(3),U.build.value.toFixed(cur===ST.rise?2:0),(cur===ST.dive||cur===ST.drone)?Math.round(sc._r*4):0].join();U.shOn.value=1;if(k===key)return;key=k;
   const q=V(Math.round(m.x/st)*st,0,Math.round(m.z/st)*st);q.y=H(q.x,q.z);scam.left=-size;scam.right=size;scam.top=size;scam.bottom=-size;scam.near=10;scam.far=26000;scam.updateProjectionMatrix();const tx=size*2/S.size;scam.position.copy(q).addScaledVector(d,9000);scam.up.set(0,1,0);scam.lookAt(q);scam.updateMatrixWorld();
   U.shM.value.multiplyMatrices(scam.projectionMatrix,scam.matrixWorldInverse);const sv=[];W.s.traverse(v=>{if(v.isMesh||v.isLineSegments||v.isPoints){sv.push([v,v.material,v.visible]);if(v.userData.depthMat)v.material=v.userData.depthMat;else v.visible=false}});const R=W.r,p=R.getRenderTarget();R.setRenderTarget(S.rt);R.clear();U.shOn.value=0;R.render(W.s,scam);R.setRenderTarget(p);sv.forEach(([v,m,b])=>{v.material=m;v.visible=b});U.shOn.value=1;};
  let last=0;sc.shot=(r,e,cm,S2)=>{sc._r=r;cm.near=cur.near||6;cm.updateProjectionMatrix();const u=cur.step(r,sc,cm,e);sc._u=u.clone?u.clone():u;return u};if(extra)eval(extra);
  __q.length=0;sc.start();i0=N;sc.r_=0;return Math.round(cur.dur*24)},
 frame(i,skip){N=i0+i*1000/24;const rr=W.post.render;if(skip)W.post.render=()=>{};__q.splice(0).forEach(f=>f(N));if(skip){W.post.render=rr;return null}return W.r.domElement.toDataURL('image/jpeg',.96)},
 get sc(){return sc}};
})();
