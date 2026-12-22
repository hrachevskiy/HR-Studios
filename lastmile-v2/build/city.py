# -*- coding: utf-8 -*-
"""City look upgrade: cinematic grade, cleaner air, night light-dome, richer lit windows.
Patches the committed lm3d.js bundle by exact substrings (re-runnable)."""
import subprocess, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = subprocess.run(['git', 'show', '272bb8e:lastmile-v2/assets/js/lm3d.js'], cwd=ROOT, capture_output=True, text=True, check=True).stdout

def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a))
    s = s.replace(a, b)

# ---- grade: cleaner blacks, filmic split-tone (teal shadows / amber highlights), deeper blue-hour shadows
rep('grain:{value:.035}', 'grain:{value:.016}')
rep('sat:{value:1.08}', 'sat:{value:1.15}')
rep('contrast:{value:1.06}', 'contrast:{value:1.1}')
rep('split:{value:-1}', 'split:{value:-1},nt:{value:0}')
rep('uniform float split;varying vec2 vUv;', 'uniform float split;uniform float nt;varying vec2 vUv;')
rep('c*=1.-vig*smoothstep',
    'float L2=clamp(g,0.,1.);c*=mix(vec3(1.),mix(vec3(.9,1.,1.1),vec3(.8,.96,1.22),nt),(1.-L2)*(1.-L2)*.9);'
    'c*=mix(vec3(1.),vec3(1.07,1.01,.9),smoothstep(.35,1.,L2)*(1.-nt));'
    'c=max(c-vec3(.006*(1.-nt)),0.);'
    'c*=1.-vig*smoothstep')
rep('v.warm.value=', 'v.nt.value=Xt.night.value,v.warm.value=')

# ---- air: far less haze on overview shots (was the beige "smog" look)
rep('ve.fogK=["aerial","race","day"].includes(this.mode)?.42:1',
    've.fogK=["aerial","race","day"].includes(this.mode)?.42:this.mode==="map"?.72:this.mode==="finale"?1.05:.58')
rep('e.fogD.value.set(2600/d', 'e.fogD.value.set(3400/d')

# ---- night sky: warm city light-dome on the horizon + a faint cyan upper glow (brand palette)
rep('// moon\n', 'c+=night*(1.-cloud*.5)*(vec3(1.,.48,.2)*.085*exp(-max(y,0.)*15.)+vec3(.02,.24,.36)*.035*exp(-max(y,0.)*4.));\n    // moon\n')

# ---- lit windows: more of them, warm/cool mix + rare cyan / lime neon accents
rep('float lit=step(.66,h21(vec2(row,col)+vs*57.))', 'float lit=step(.6,h21(vec2(row,col)+vs*57.))')
rep('vec3 lightc=mix(vec3(1.,.72,.40),vec3(.82,.88,1.),step(.8,warm))*(.65+.6*warm);',
    'vec3 lightc=mix(vec3(1.,.72,.40),vec3(.82,.88,1.),step(.78,warm))*(.7+.65*warm);'
    'lightc=mix(lightc,mix(vec3(.15,.9,1.),vec3(.72,1.,.22),step(.5,fract(warm*7.3)))*1.5,step(.962,h21(vec2(col*.37+3.,row*.11)+vs*3.1)));')


# ---- soften the hard square edge of the city tile (visible from the high finale shot)
rep('smoothstep(8200.,11500.,max(abs(vw.x),abs(vw.z)))','smoothstep(6400.,8950.,max(abs(vw.x),abs(vw.z)))')

# ================= memory diet for weak PCs (4 GB RAM, iGPU) =================
# Buildings: build straight into compact typed arrays (no giant JS number arrays -> peak RAM 1.7 GB -> ~0.35 GB),
# normals int8, colours uint8, type ids uint8 (bit-identical look), and free the JS copies after GPU upload.
rep('e=[],n=[],i=[],r=[],o=[],a=[],l=[],c=[],h=[],u=[],f=(x,_,y,b,E,M,S,C,w,P,L,N,I,U,z,O)=>{e.push(x,_,y),n.push(b,E,M),i.push(S),r.push(C),o.push(w,P),a.push(L),l.push(N),c.push(I),h.push(U[0],U[1],U[2]),u.push(z,O)}',
    'VC=0,CAP=0,e=new Float32Array(0),n=new Int8Array(0),i=new Float32Array(0),r=new Uint8Array(0),o=new Float32Array(0),a=new Float32Array(0),l=new Float32Array(0),c=new Uint8Array(0),h=new Uint8Array(0),u=new Float32Array(0),'
    'GR=()=>{let N2=CAP?Math.ceil(CAP*1.5):1<<19,F=(A,k)=>{let B=new A.constructor(N2*k);B.set(A);return B};e=F(e,3);n=F(n,3);i=F(i,1);r=F(r,1);o=F(o,2);a=F(a,1);l=F(l,1);c=F(c,1);h=F(h,3);u=F(u,2);CAP=N2},'
    'f=(x,_,y,b,E,M,S,C,w,P,L,N,I,U,z,O)=>{VC>=CAP&&GR();let k=VC*3,q=VC*2;e[k]=x;e[k+1]=_;e[k+2]=y;n[k]=Math.round(b*127);n[k+1]=Math.round(E*127);n[k+2]=Math.round(M*127);i[VC]=S;r[VC]=C;o[q]=w;o[q+1]=P;a[VC]=L;l[VC]=N;c[VC]=I;h[k]=Math.round(U[0]*255);h[k+1]=Math.round(U[1]*255);h[k+2]=Math.round(U[2]*255);u[q]=z;u[q+1]=O;VC++}')
FREE = '.onUpload(lmFree)'
rep('function Tp(s){', 'function lmFree(){this.array=null}function Tp(s){')
rep('m.setAttribute("position",new ht(e,3)),m.setAttribute("normal",new ht(n,3)),m.setAttribute("ah",new ht(i,1)),m.setAttribute("at",new ht(r,1)),m.setAttribute("auv",new ht(o,2)),m.setAttribute("as",new ht(a,1)),m.setAttribute("ab",new ht(l,1)),m.setAttribute("aty",new ht(c,1)),m.setAttribute("acol",new ht(h,3)),m.setAttribute("actr",new ht(u,2)),m.computeBoundingSphere(),m}',
    'm.setAttribute("position",new Te(e.slice(0,VC*3),3)),e=null,m.computeBoundingSphere(),m.setAttribute("normal",new Te(n.slice(0,VC*3),3,!0)),m.setAttribute("ah",new Te(i.slice(0,VC),1)),m.setAttribute("at",new Te(r.slice(0,VC),1)),m.setAttribute("auv",new Te(o.slice(0,VC*2),2)),m.setAttribute("as",new Te(a.slice(0,VC),1)),m.setAttribute("ab",new Te(l.slice(0,VC),1)),m.setAttribute("aty",new Te(c.slice(0,VC),1)),m.setAttribute("acol",new Te(h.slice(0,VC*3),3,!0)),m.setAttribute("actr",new Te(u.slice(0,VC*2),2)),'
    'Object.values(m.attributes).forEach(A=>A' + FREE + '),m}')
# terrain grids: free CPU copies once they live on the GPU
rep('o.setY(a,h)}return r.computeVertexNormals(),r}', 'o.setY(a,h)}return r.computeVertexNormals(),r.computeBoundingSphere(),Object.values(r.attributes).forEach(A=>A' + FREE + '),r.index&&r.index' + FREE + ',r}')

# ---- lite mode (L key / weak PCs): let the 3D city drop its render scale further when frames are slow
rep('s._ft>24&&n>Math.min(1,Ku.pr)?(n=Math.max(Math.min(1,Ku.pr),n-.12),e.setPixelRatio(n),s.resize&&s.resize()):s._ft<14&&n<Ku.pr&&(n=Math.min(Ku.pr,n+.08)',
    's._ft>24&&n>LMF()?(n=Math.max(LMF(),n-.12),e.setPixelRatio(n),s.resize&&s.resize()):s._ft<14&&n<LMC()&&(n=Math.min(LMC(),n+.08)')
rep('function Us(s,t){', 'function LMF(){return document.body.classList.contains("lite")?.7:Math.min(1,Ku.pr)}function LMC(){return document.body.classList.contains("lite")?.9:Ku.pr}function Us(s,t){')

# population can be raised for the offline film
rep('{cars:1600,vans:70}', '{cars:window.__cars||1600,vans:window.__vans||70}')
rep('?7e3:2600', '?(window.__ppl||7e3):2600')

# expose the entrance+locker model so it can stand inside the city
rep('buildLocker:Tc', 'buildLocker:Tc,buildEntrance:lb')

open(os.path.join(ROOT, 'assets/js/lm3d.js'), 'w').write(s)
print('lm3d patched', len(s))
