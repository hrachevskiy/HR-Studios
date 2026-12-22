/* LAST MILE · storybook Yerevan: a juicy, sunny cartoon look for the real-data 3D city (pink tuff, terracotta roofs, puffy clouds, Ararat).
   Geometry stays real (OSM buildings, streets, DEM terrain); materials, sky, light, the 'city rises' animation and post are replaced. */
(function () {
  if (!window.LM3D) return;
  const API = LM3D.cityAPI(), T = API.THREE;
  const LIGHT = `
uniform float build;uniform float ct;
vec3 lightIt(vec3 alb,vec3 n,vec3 w,float sh,float ao){float nl=dot(n,sunDir);
  float k=smoothstep(-.02,.14,nl)*.76+smoothstep(.34,.70,nl)*.24;k*=smoothstep(.15,.85,sh);
  float hi=smoothstep(.12,.55,sunDir.y);vec3 lit=mix(vec3(1.07,.92,.76),vec3(1.02,.98,.90),hi),shd=mix(vec3(.50,.47,.69),vec3(.57,.59,.79),hi)*(.94+.12*n.y);
  float cs=smoothstep(.50,.62,nz(w.xz*.000085+vec2(ct*.0012,0.)));lit*=1.-.15*cs;
  return alb*mix(shd,lit,k)*mix(.8,1.,ao);}
float wave(vec2 p){return build*12500.-length(p);}
vec3 plan(vec3 c,vec2 p,float line){if(build>=1.)return c;float q=wave(p);float on=smoothstep(-250.,500.,q);
  float g=max(1.-smoothstep(0.,.05,abs(fract(p.x/250.)-.5)*-1.+.5),1.-smoothstep(0.,.05,abs(fract(p.y/250.)-.5)*-1.+.5))*.10;
  vec3 b=vec3(.07,.13,.20)+vec3(.20,.42,.52)*(line*.75+g);float f=exp(-pow(q/170.,2.));return mix(b,c,on)+vec3(.55,.85,.80)*f*.55;}
`;
  const SKY = `vec3 skyAt(vec3 d){float y=max(d.y,0.);float s=max(dot(d,sunDir),0.);float hi=smoothstep(.12,.55,sunDir.y);
  vec3 hor=mix(vec3(1.,.84,.70),vec3(.80,.92,.98),hi),mid=mix(vec3(.60,.78,.94),vec3(.45,.75,.95),hi),zen=mix(vec3(.22,.47,.82),vec3(.14,.45,.86),hi);
  vec3 c=mix(hor,mid,smoothstep(0.,.20,y));c=mix(c,zen,smoothstep(.14,.75,y));
  return c+vec3(1.,.78,.48)*(pow(s,8.)*.18+pow(s,60.)*.22);}
`;
  const FOG = `vec3 applyFog(vec3 c,vec3 w){vec3 v=w-cameraPosition;float d=length(v);float hi=smoothstep(.12,.55,sunDir.y);
  float f=1.-exp(-max(d-1800.,0.)*.000050*(1.-.72*smoothstep(900.,4200.,cameraPosition.y)));f=min(f,.56);vec3 fc=mix(vec3(.97,.82,.75),vec3(.70,.85,.96),hi);
  c=mix(c,fc,f);return pow(max(c,0.),vec3(2.2));}
`;
  const cut = (s, a, b, r) => { const i = s.indexOf(a); if (i < 0) return s; const j = s.indexOf(b, i); return s.slice(0, i) + r + s.slice(j); };
  function head(f) { // shared chunk used by every city material
    f = cut(f, 'vec3 skyAt(', 'float shadowF(', SKY);
    f = cut(f, 'vec3 applyFog(', 'vec3 lightIt(', FOG);
    return cut(f, 'vec3 lightIt(', '// --- analysis', LIGHT);
  }
  const riOf = f => { const e = 'return o;}\n'; return f.slice(0, f.lastIndexOf(e) + e.length); };

  const F_SKY = `varying vec3 vd;void main(){vec3 d=normalize(vd);float y=d.y;vec3 c=skyAt(d);float s=max(dot(d,sunDir),0.);
    c=mix(c,vec3(1.,.97,.86),smoothstep(.9988,.9992,s));c+=vec3(1.,.86,.6)*smoothstep(.985,.9990,s)*.18;
    if(y>.02){vec2 uv=d.xz/(y+.12)*.09+vec2(ct*.0012,0.);float cl=nz(uv*vec2(1.,2.6))*.7+nz(uv*vec2(3.,6.))*.3;c=mix(c,vec3(.98,.99,1.),smoothstep(.56,.66,cl)*smoothstep(.02,.16,y)*.42);}
    gl_FragColor=vec4(pow(c,vec3(2.2)),1.);}`;

  const F_GROUND = `varying vec3 vw;varying vec3 vn;uniform float E0;uniform float city;uniform sampler2D lcT;uniform sampler2D stT;uniform float lcOn;uniform vec4 spot;
float hs(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn1(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
float vn2(vec2 p){p=mat2(.8,.6,-.6,.8)*p;return .5+((vn1(p)-.5)*.6+(vn1(p*2.17+7.3)-.5)*.3+(vn1(p*4.9+3.1)-.5)*.2)*.75;} // never tiles
void main(){if(city<.5&&max(abs(vw.x),abs(vw.z))<8000.)discard;vec3 n=normalize(vn);float alt=vw.y+E0;float slope=1.-n.y;
  float d1=nz(vw.xz*.00012),d2=vn2(vw.xz*.0024),d3=mix(nz(vw.xz*.009),d2,smoothstep(1500.,4200.,length(vw-cameraPosition)));
  vec3 dry=mix(vec3(.87,.79,.53),vec3(.80,.80,.48),smoothstep(.45,.55,d2));vec3 grass=mix(vec3(.55,.76,.35),vec3(.66,.83,.42),smoothstep(.44,.56,d3));
  vec3 c=mix(dry,grass,smoothstep(.47,.62,d1*.6+d2*.4)*.8);
  float far=1.-city;
  c=mix(c,mix(vec3(.66,.60,.72),vec3(.56,.53,.70),smoothstep(.4,.6,d2)),smoothstep(.22,.42,slope+smoothstep(1500.,3000.,alt)*.5*far));
  float snowL=3500.+(d2-.5)*1500.-slope*700.;float sn=smoothstep(snowL,snowL+260.,alt);
  float inC=city*(1.-smoothstep(6400.,8950.,max(abs(vw.x),abs(vw.z))));
  vec3 yard=mix(vec3(.92,.84,.72),vec3(.87,.78,.66),smoothstep(.42,.58,d3));float gy=smoothstep(.40,.50,mix(nz(vw.xz*.0042),vn2(vw.xz*.0052),smoothstep(1800.,4200.,length(vw-cameraPosition)))*.7+mix(nz(vw.xz*.021),.5,smoothstep(700.,2200.,length(vw-cameraPosition)))*.3);vec3 gr=mix(vec3(.50,.76,.34),vec3(.62,.82,.40),smoothstep(.44,.56,d3));yard=mix(yard,gr,gy*.92);
  c=mix(c,yard,inC*.92);float water=0.,strt=0.;
  if(lcOn>.5&&inC>.01){vec2 uv=vw.xz/16384.+.5;vec3 lc=smoothstep(.25,.6,texture2D(lcT,uv).rgb);vec3 st=smoothstep(.10,.42,texture2D(stT,uv).rgb);
    vec3 park=mix(vec3(.45,.74,.32),vec3(.56,.82,.38),smoothstep(.46,.54,d3));vec3 wood=mix(vec3(.33,.62,.29),vec3(.41,.69,.33),smoothstep(.46,.54,d3));
    c=mix(c,park,lc.r*inC);c=mix(c,wood,lc.g*inC);{float nr=1.-smoothstep(120.,620.,length(vw-cameraPosition));float ga=max(max(lc.r,lc.g),smoothstep(.40,.50,nz(vw.xz*.0042)*.7+mix(nz(vw.xz*.021),.5,smoothstep(700.,2200.,length(vw-cameraPosition)))*.3))*inC*nr;c*=1.+ga*(nz(vw.xz*.35)-.5)*.55;vec2 fc=floor(vw.xz*.9);float fh=h21(fc);float fl=step(.972,fh)*step(.52,nz(vw.xz*.012))*(1.-smoothstep(.16,.30,length(fract(vw.xz*.9)-.5)));c=mix(c,fract(fh*91.)<.35?vec3(1.,.86,.30):fract(fh*91.)<.7?vec3(1.,.98,.95):vec3(.95,.45,.55),fl*ga);}
    strt=st.r*inC;c=mix(c,vec3(.58,.57,.63),strt);vec3 pav=mix(vec3(.95,.85,.74),vec3(.91,.78,.67),step(.5,fract((vw.x+vw.z)*.08))*step(.5,fract((vw.x-vw.z)*.08)));c=mix(c,pav,st.g*inC*(1.-st.r));
    c=mix(c,vec3(.60,.54,.53),st.b*inC*.8);water=lc.b*inC;}
  if(spot.w>0.){vec2 q=vw.xz-spot.xz;float r=length(q);float tl=step(.04,fract(q.x*.8+q.y*.3))*step(.04,fract(q.y*.8-q.x*.3));c=mix(c,vec3(.94,.84,.73)*(.92+.08*tl),1.-smoothstep(15.,17.,r));}
  c=mix(c,vec3(.97,.98,1.),sn);
  float nl=max(dot(n,sunDir),0.);float sh=shadowF(vw,nl);vec3 col=lightIt(c,n,vw,sh,1.);
  
  if(water>.01){float wf=1.-smoothstep(900.,2600.,length(vw-cameraPosition));float w1=mix(vn2(vw.xz*.012),nz(vw.xz*.018+vec2(t*.02,t*.012)),wf);float w0=smoothstep(.45,.55,w1);vec3 wc=mix(vec3(.16,.62,.82),vec3(.29,.76,.90),w0);wc=mix(wc,vec3(.92,.99,1.),wf*smoothstep(.62,.65,nz(vw.xz*.05+vec2(t*.05,-t*.03))));col=mix(col,wc*mix(.78,1.,sh),water);}
  vec4 ov=overlay(vw,1.);col=mix(col,ov.rgb,min(ov.a*1.7,.86)*inC);
  if(hl.z>0.){float d=length(vw.xz-hl.xy);col=mix(col,vec3(.62,.80,.35),smoothstep(hl.z,hl.z*.2,d)*.28);}
  if(city>.5)col=plan(col,vw.xz,strt+water*.5);gl_FragColor=vec4(applyFog(col,vw),1.);}`;

  const F_BLD = `varying float vt;varying vec3 vw;varying vec3 vn;varying vec2 vuv;varying float vs;varying float vH;varying float vty;varying vec3 vcol;varying float vrise;varying vec2 vctr;
float box(vec2 p,vec2 a,vec2 b,float r){vec2 c=(a+b)*.5,h=(b-a)*.5;vec2 q=abs(p-c)-h+r;float d=length(max(q,0.))+min(max(q.x,q.y),0.)-r;float w=max(fwidth(d),.0005);return 1.-smoothstep(-w,w,d);}
vec3 pick(float h,vec3 a,vec3 b,vec3 c,vec3 d,vec3 e){return h<.2?a:h<.4?b:h<.6?c:h<.8?d:e;}
void main(){vec3 n=normalize(vn);if(!gl_FrontFacing)n=-n;float ty=floor(vty+.5);float u=vuv.x,v=vuv.y;float id=floor(vs*999.+.5);float h1=h11(id*.917+3.1),h2=h11(id*.373+9.7);
  float nl=max(dot(n,sunDir),0.);float sh=shadowF(vw,nl);vec3 base;
  if(ty<.5)base=pick(h1,vec3(.97,.86,.74),vec3(.96,.78,.68),vec3(.90,.86,.86),vec3(.98,.91,.78),vec3(.93,.74,.66));
  else if(ty<1.5)base=pick(h1,vec3(.95,.66,.55),vec3(.92,.58,.49),vec3(.98,.77,.62),vec3(.88,.62,.60),vec3(.98,.83,.67));
  else if(ty<2.5)base=pick(h1,vec3(.55,.80,.93),vec3(.48,.72,.90),vec3(.66,.86,.94),vec3(.42,.66,.86),vec3(.72,.84,.95));
  else if(ty<3.5)base=pick(h1,vec3(1.,.95,.85),vec3(1.,.89,.70),vec3(.97,.82,.72),vec3(.92,.94,.90),vec3(.99,.92,.78));
  else if(ty<4.5)base=pick(h1,vec3(.88,.88,.92),vec3(.93,.89,.82),vec3(.80,.86,.92),vec3(.95,.92,.88),vec3(.86,.82,.82));
  else base=vec3(.97,.82,.62);
  base*=.95+.08*h2;vec3 c;
  if(vt>2.5){c=mix(vec3(.93,.60,.44),base,.35);}
  else if(vt>1.5){c=pick(h2,vec3(.93,.42,.33),vec3(.96,.55,.36),vec3(.80,.36,.32),vec3(.36,.66,.68),vec3(.90,.48,.40));c*=.95+.07*step(.5,fract(u*.55));}
  else if(vt>.5){vec3 r=ty>.5&&ty<1.5?pick(h2,vec3(.90,.52,.41),vec3(.85,.46,.38),vec3(.94,.62,.47),vec3(.88,.73,.62),vec3(.80,.44,.38)):pick(h2,vec3(.90,.83,.76),vec3(.84,.79,.78),vec3(.94,.88,.79),vec3(.88,.70,.60),vec3(.80,.80,.86));
    vec2 cell=floor(vuv/7.),fc=fract(vuv/7.);float kr=h21(cell+floor(id*.91));float kit=step(.93,kr)*box(fc,vec2(.24),vec2(.76),.05);float sol=step(kr,.05)*box(fc,vec2(.1,.2),vec2(.9,.8),.03);
    c=mix(r,vec3(1.),kit*.6);c=mix(c,vec3(.20,.42,.72),sol*step(ty,2.5));}
  else{float fl=3.,cw=3.4,ww=.44,wh=.50,wy=.30;
    if(ty<.5){fl=2.9;cw=3.2;ww=.50;wh=.52;wy=.28;}else if(ty<1.5){fl=3.9;cw=3.9;ww=.42;wh=.62;wy=.20;}else if(ty<2.5){fl=3.6;cw=2.4;ww=.86;wh=.80;wy=.10;}
    else if(ty<3.5){cw=4.2;ww=.34;wh=.46;wy=.32;}else if(ty<4.5){fl=6.;cw=6.;ww=.62;wh=.24;wy=.62;}else{fl=6.;cw=4.6;ww=.18;wh=.5;wy=.3;}
    float aa=clamp(max(fwidth(u)/cw,fwidth(v)/fl)*1.4,0.,1.);float det=1.-smoothstep(.30,.95,aa);
    vec2 f=vec2(fract(u/cw),fract(v/fl));float row=floor(v/fl),col=floor(u/cw);float ins=step(fl,v)*step((row+1.)*fl-.7,vH);float hh=h21(vec2(col,row)+floor(id*.057));
    vec2 a=vec2(.5-ww*.5,wy),b=vec2(.5+ww*.5,wy+wh);float rr=ty>.5&&ty<1.5?.17:.05;
    float fr=box(f,a-vec2(.045,.04),b+vec2(.045,.05),rr+.03)*ins,wi=box(f,a,b,rr)*ins;
    vec3 wall=base;
    if(ty<.5){float lg=step(.45,h21(vec2(floor(col/2.),floor(id*.07))))*step(1.,mod(col,2.));vec3 bal=pick(h21(vec2(col,row)+2.),vec3(1.,.96,.88),vec3(.55,.78,.80),vec3(.96,.72,.45),vec3(1.,.96,.88),vec3(.93,.60,.52));wall=mix(wall,bal,lg*ins*step(f.y,.36)*det);wall*=1.-.10*step(f.y,.05)*det;}
    else if(ty<1.5){wall*=.965+.07*step(.5,h21(vec2(floor(u/1.7+.5*mod(floor(v/1.2),2.)),floor(v/1.2))+floor(id*.09)))*det;float cor=smoothstep(vH-1.5,vH-1.4,v);wall=mix(wall,wall*1.08+.05,cor);wall=mix(wall,wall*1.07+.04,step(f.y,.07)*det*ins);}
    vec3 gl=mix(vec3(.30,.54,.75),vec3(.66,.88,.98),smoothstep(.2,1.,f.y+f.x*.25));gl=mix(gl,vec3(1.,.90,.66),step(.80,hh)*.75);
    vec3 lw=lightIt(wall,n,vw,sh,1.);vec3 lgl=gl*mix(.74,1.06,smoothstep(.2,.8,sh)*smoothstep(-.1,.25,dot(n,sunDir)));
    if(ty>1.5&&ty<2.5){vec3 R=reflect(normalize(vw-cameraPosition),n);vec3 g2=mix(base*.8,skyAt(R),.34)*mix(.80,1.06,sh);g2=mix(g2,g2*1.08+.02,step(.5,hh)*det);c=mix(mix(g2,lw,.15),mix(lw*.92+.08,g2,wi),det);}
    else{vec3 frc=lightIt(vec3(1.,.97,.92),n,vw,sh,1.);vec3 avg=mix(lw,lgl*.9,.24*ins);c=mix(lw,frc,fr);c=mix(c,lgl,wi);c=mix(avg,c,det);}
    float shop=step(.3,v)*step(v,3.3)*step(8.,vH)*step(ty,2.5)*step(.12,fract(u/6.))*step(fract(u/6.),.88);float aw=step(3.,v)*step(v,4.1)*step(8.,vH)*step(ty,1.5);
    vec3 awc=mix(pick(h21(vec2(floor(u/6.),floor(id*.31))),vec3(.95,.40,.36),vec3(.25,.70,.70),vec3(1.,.72,.30),vec3(.50,.72,.40),vec3(.92,.55,.62)),vec3(1.),step(.5,fract(u*.8)));
    c=mix(c,vec3(.55,.76,.86)*mix(.8,1.,sh),shop*det);c=mix(c,lightIt(awc,n,vw,sh,1.),aw*det*.9);
    c*=mix(.82,1.,smoothstep(-1.,9.,v));
  }
  if(vt>.5)c=lightIt(c,n,vw,sh,1.);
  vec4 ov=overlay(vw,vt);c=mix(c,ov.rgb*(.82+.18*max(n.y,0.)),min(ov.a*1.4,.80));
  if(xrOn>0.){float d=length(vctr-xrC.xy);float inX=1.-smoothstep(xrC.z*.9,xrC.z,d);vec3 holo=vec3(.10,.45,.75)+vec3(.4,.9,1.)*step(.85,fract(vuv.y/3.))*.5+vec3(.75,1.,.3)*step(vuv.y,vH*(.25+.65*h2))*.4*step(vt,.5);c=mix(c,holo,xrOn*inX);}
  if(hl.z>0.){float d=length(vw.xz-hl.xy);c=mix(c,vec3(.68,.84,.40),smoothstep(hl.z,hl.z*.2,d)*.22);}
  if(vrise<1.){float ed=1.-vrise;vec3 bl=vec3(.10,.20,.29)+vec3(.35,.78,.82)*(step(.88,fract(vw.y/3.2))*.5+.22);c=mix(c,bl,smoothstep(0.,.75,ed));c+=vec3(.55,.95,.80)*ed*step(vt,.5)*smoothstep(vH-2.5,vH,vuv.y)*.6;}
  gl_FragColor=vec4(applyFog(c,vw),1.);}`;

  const F_ROAD = `varying vec2 vuv;varying float vc;varying vec3 vw;void main(){float cls=mod(vc,10.);float br=step(9.5,vc);float s=abs(vuv.y);
    vec3 c=mix(vec3(.55,.55,.61),vec3(.60,.59,.65),smoothstep(.45,.55,nz(vw.xz*.01)));float aw=fwidth(vuv.y)*1.2;
    c=mix(c,vec3(.96,.89,.79),smoothstep(.86-aw,.86+aw,s));float near=1.-smoothstep(900.,2600.,length(vw-cameraPosition));
    float dash=step(.5,fract(vuv.x/12.))*(1.-smoothstep(.035,.035+aw,s));float lane=cls<.5?(1.-smoothstep(.025,.025+aw,abs(s-.45)))*step(.5,fract(vuv.x/9.)):0.;
    c=mix(c,vec3(1.),(dash*step(cls,1.5)+lane)*.9*near);float ze=step(.5,fract(vuv.y*4.5))*step(fract(vuv.x/140.),.05)*step(s,.8)*(1.-br);c=mix(c,vec3(1.),ze*near);
    float nl=max(sunDir.y,0.);float sh=shadowF(vw,nl);vec3 col=lightIt(c,vec3(0.,1.,0.),vw,sh,1.);vec4 ov=overlay(vw,1.);col=mix(col,ov.rgb,ov.a*.6);col=plan(col,vw.xz,1.);gl_FragColor=vec4(applyFog(col,vw),1.);}`;

  const F_TREE = `varying float vp;varying vec3 vt;varying vec3 vw;varying vec3 vn;varying vec3 vl;void main(){vec3 n=normalize(vn);float leaf=nz(vl.xz*1.4+vl.y*.8+vt.z*9.);if(vp>.5)n=normalize(mix(n,normalize(vl-vec3(0.,1.5,0.)),mix(.35,.8,smoothstep(700.,1200.,length(vw-cameraPosition))))+(leaf-.5)*.5);
    float nl=max(dot(n,sunDir),0.);float sh=shadowF(vw,nl);vec3 c;if(vp<.5)c=vec3(.60,.42,.32);
    else{float h=vt.z;c=h<.34?vec3(.42,.73,.30):h<.62?vec3(.32,.65,.32):h<.84?vec3(.57,.80,.34):h<.955?vec3(.28,.60,.38):h<.98?vec3(.98,.76,.34):vec3(.98,.68,.75);c=mix(c*vec3(.76,.84,.94),c*1.10,smoothstep(-.35,.6,n.y+(leaf-.5)*1.3));}
    vec3 col=lightIt(c,n,vw,mix(sh,1.,.2),1.);vec4 ov=overlay(vw,0.);col=mix(col,ov.rgb,min(ov.a*1.3,.8));gl_FragColor=vec4(applyFog(col,vw),1.);}`;

  const F_LM = `varying float vb;varying vec3 vw;varying vec3 vn;void main(){vec3 n=normalize(vn);float nl=max(dot(n,sunDir),0.);float sh=shadowF(vw,nl);vec3 c;vec3 e=vec3(0.);float b=floor(vb+.5);if(build<1.&&wave(vw.xz)<300.)discard;
    if(b<.5)c=vec3(.96,.36,.30);else if(b<1.5)c=vec3(1.);else if(b<2.5)c=vec3(.80,.84,.90);else if(b<3.5)c=vec3(.86,.70,.62);else if(b<4.5)c=vec3(.38,.68,.62);else if(b<5.5)c=vec3(.66,.62,.70);
    else if(b<6.5){c=vec3(1.,.6,.2);e=vec3(.35,.18,0.);}else if(b<7.5)c=vec3(1.,.93,.80)*(1.-.07*step(fract(vw.y/1.15),.08)*step(abs(n.y),.5));
    else if(b<8.5){float fl=step(abs(n.y),.6);c=mix(vec3(.30,.76,.92),vec3(.95,1.,1.),smoothstep(.52,.60,nz(vec2(vw.x*1.3+vw.z*1.3,vw.y*.9+t*3.)))*(fl*.8+.25));}
    else if(b<9.5)c=vec3(.54,.80,.37);else if(b<10.5)c=vec3(.37,.68,.32);
    else if(b<11.5){vec2 q=(vw.xz-vec2(6.,-8.))/vec2(68.,50.);float r=length(q),an=atan(q.y,q.x);float ring=step(.5,fract(r*7.5));float sp=step(.82,fract(an*7.639));c=mix(vec3(.96,.72,.60),vec3(.66,.60,.66),max(ring*(1.-sp),sp*step(.25,r)));if(r<.16)c=vec3(1.,.80,.62);}
    else{c=vec3(.93,.99,1.);e=vec3(.10);}
    gl_FragColor=vec4(applyFog(lightIt(c,n,vw,sh,1.)+e,vw),1.);}`;

  const sph = (r, x, y, z, sy, det) => { const g = new T.IcosahedronGeometry(r, det || 2); g.scale(1, sy || .8, 1); g.translate(x, y, z); return g; };
  function merge(gs) { let n = 0; gs.forEach(g => n += g.attributes.position.count); const p = new Float32Array(n * 3), q = new Float32Array(n * 3); let o = 0; gs.forEach(g => { p.set(g.attributes.position.array, o); q.set(g.attributes.normal.array, o); o += g.attributes.position.count * 3; }); const G = new T.BufferGeometry(); G.setAttribute('position', new T.BufferAttribute(p, 3)); G.setAttribute('normal', new T.BufferAttribute(q, 3)); return G; }
  function setF(m, body) { m.fragmentShader = riOf(m.fragmentShader) + body; }
  /* a residential entrance with a Globbing locker, standing in central Yerevan with a view of Ararat */
  function entrance(W) {
    if (W.ent) return W.ent; const U = W.bm.uniforms, ri0 = W.__ri0, E = LM3D.buildEntrance(), G = E.G, X = 1112, Z = -428, Y = API.H(X, Z) + .15, cache = new Map(), dm = new T.MeshBasicMaterial({ colorWrite: false });
    const LK = G.children[G.children.length - 1]; const white = new T.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); white.needsUpdate = true;
    G.traverse(o => { if (o.isLight || (Math.abs(o.position.z - 8) < .01 && o.position.x < -5)) { o.visible = false; return; } if (!o.isMesh) return; const p = o.geometry.parameters || {};
      if (o.geometry.type === 'PlaneGeometry' && ((p.width === 40 && p.height === 40) || p.width === 60 || (p.width === 2 && p.height === .15)) || (p.width === 60)) { o.visible = false; return; }
      const m = o.material; if (!m.isMeshStandardMaterial) return; let lk = false; for (let q = o; q && q !== G; q = q.parent) if (q === LK) lk = true; let n = cache.get(m);
      if (!n) { const col = m.color.clone().convertLinearToSRGB(); const big = p.height > 8 || (m.map && p.depth === 1.5) || p.depth === 6.5; if (big) col.setRGB(.99, .80, .68); else if (lk) col.lerp(new T.Color(.7, .72, .7), .06); else if (!m.transparent) { const k = Math.max(col.r, col.g, col.b); if (k < .5) col.lerp(new T.Color(.42, .41, .40), .45); else col.lerp(new T.Color(.86, .80, .74), .35); }
        n = new T.ShaderMaterial({ side: m.side, transparent: m.transparent, depthWrite: !m.transparent, uniforms: Object.assign({}, U, { map: { value: m.map || white }, col: { value: col }, op: { value: m.transparent ? m.opacity : 1 }, gls: { value: m.metalness > .25 && m.map ? .45 : m.transparent ? .7 : m.metalness * .25 }, rep: { value: m.map ? m.map.repeat : new T.Vector2(1, 1) }, em: { value: m.emissive && m.emissiveIntensity && !m.emissiveMap ? m.emissive.clone().multiplyScalar(m.emissiveIntensity * .4) : new T.Color(0) } }),
          vertexShader: 'varying vec3 vw;varying vec3 vn;varying vec2 vu;uniform vec2 rep;void main(){vu=uv*rep;vw=(modelMatrix*vec4(position,1.)).xyz;vn=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*vec4(vw,1.);}',
          fragmentShader: ri0 + 'varying vec3 vw;varying vec3 vn;varying vec2 vu;uniform sampler2D map;uniform vec3 col;uniform float op;uniform float gls;uniform vec3 em;void main(){vec3 n=normalize(vn);if(!gl_FrontFacing)n=-n;vec3 V=normalize(vw-cameraPosition);vec3 a=pow(texture2D(map,vu).rgb,vec3(1./2.2))*col*1.24;float nl=max(dot(n,sunDir),0.);float sh=shadowF(vw+n*.35,nl);vec3 c=lightIt(a,n,vw,sh,1.);vec3 R=reflect(V,n);float fr=.12+.88*pow(1.-max(dot(-V,n),0.),4.);c=mix(c,skyAt(R),fr*gls)+vec3(1.,.9,.7)*pow(max(dot(R,sunDir),0.),50.)*gls*.5*sh+em;gl_FragColor=vec4(applyFog(c,vw),op);}' }); cache.set(m, n); }
      o.material = n; if (!m.transparent && (p.width > 1 || p.height > 1)) { o.userData.depthMat = dm; } });
    { const RING = [[-13, -4, 3.1], [12.5, -5, 3.4], [16.5, 1, 2.7], [-16.5, 3, 2.6], [20, 8, 3], [11, -12, 3.6], [-12, -12, 3.8], [23, -3, 3.3]], m4 = new T.Matrix4(), v = new T.Vector3(), zero = new T.Matrix4().makeScale(0, 0, 0); const cx = X - 11, cz = Z - 15; W.trees.forEach(t => { let ch = 0; for (let i = 0; i < t.count; i++) { t.getMatrixAt(i, m4); v.setFromMatrixPosition(m4); if (Math.hypot(v.x - cx, v.z - cz) < 27 || Math.hypot(v.x - X, v.z - Z) < 15) { const g = null; if (g) { const a = -110 * Math.PI / 180, wx = X + g[0] * Math.cos(a) + g[1] * Math.sin(a), wz = Z - g[0] * Math.sin(a) + g[1] * Math.cos(a), k = g[2]; t.setMatrixAt(i, new T.Matrix4().makeScale(k, k * 1.12, k).setPosition(wx, Y - .2, wz)); t.computeBoundingSphere(); } else t.setMatrixAt(i, zero); ch = 1; } } if (ch) t.instanceMatrix.needsUpdate = true; }); }
    { // smooth, rounder trees around the yard (close-up quality)
      const RT = [[-13, -4, 3.1], [12.5, -5, 3.4], [16.5, 1, 2.7], [-16.5, 3, 2.6], [20, 8, 3], [11, -12, 3.6], [-12, -12, 3.8], [23, -3, 3.3], [-21, -3, 3.2], [27, 5, 3.4]];
      const cg = merge([sph(.8, 0, 1.75, 0, 1, 3), sph(.58, .52, 1.45, .2, .95, 3), sph(.56, -.5, 1.5, -.15, .95, 3), sph(.5, .12, 1.42, -.5, .95, 3), sph(.52, -.1, 1.4, .52, .95, 3), sph(.46, .25, 2.25, .1, .95, 3)]), tg = new T.CylinderGeometry(.075, .12, 1.3, 10).toNonIndexed(); tg.translate(0, .6, 0);
      const vs = 'varying vec3 vw;varying vec3 vn;varying vec3 vl;varying float vi;void main(){vl=position;vi=float(gl_InstanceID);vec4 w=instanceMatrix*vec4(position,1.);vw=w.xyz;vn=normalize(mat3(instanceMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}';
      const M3 = (g, f) => { const m = new T.InstancedMesh(g, new T.ShaderMaterial({ uniforms: U, vertexShader: vs, fragmentShader: ri0 + 'varying vec3 vw;varying vec3 vn;varying vec3 vl;varying float vi;void main(){vec3 n=normalize(vn);float nl=max(dot(n,sunDir),0.);float sh=mix(shadowF(vw+n*.6,nl),1.,.25);vec3 c;' + f + 'gl_FragColor=vec4(applyFog(lightIt(c,n,vw,sh,1.),vw),1.);}' }), RT.length); m.frustumCulled = false; m.userData.depthMat = dm; W.s.add(m); return m; };
      const cr = M3(cg, 'float l=nz(vl.xz*2.2+vl.y*1.3+vi);float l2=nz(vl.xy*6.+vl.z*5.);float k=mod(floor(vi+.5),3.);c=k<.5?vec3(.40,.70,.29):k<1.5?vec3(.31,.62,.31):vec3(.54,.77,.33);c=mix(c*vec3(.74,.84,.94),c*1.13,smoothstep(-.3,.55,n.y+(l-.5)*1.2));c*=.93+.14*step(.5,l2);'), tr = M3(tg, 'c=vec3(.58,.41,.31);');
      const a = -110 * Math.PI / 180, m4 = new T.Matrix4(), q = new T.Quaternion(); RT.forEach((g, i) => { q.setFromAxisAngle(new T.Vector3(0, 1, 0), i * 1.7); m4.compose(new T.Vector3(X + g[0] * Math.cos(a) + g[1] * Math.sin(a), Y - .2, Z - g[0] * Math.sin(a) + g[1] * Math.cos(a)), q, new T.Vector3(g[2], g[2] * 1.05, g[2])); cr.setMatrixAt(i, m4); tr.setMatrixAt(i, m4); });
    }
    G.position.set(X, Y, Z); G.rotation.y = -110 * Math.PI / 180; W.s.add(G); W.spot.value.set(X, Y - .1, Z, 1);
    const pk = new T.Group(), std = c => new T.MeshBasicMaterial({ color: c }); const b1 = new T.Mesh(new T.BoxGeometry(.46, .34, .46), std(0x9a7348)), b2 = new T.Mesh(new T.BoxGeometry(.47, .345, .1), std(0x9fcf3a)); pk.add(b1, b2); G.add(pk); pk.visible = false;
    return W.ent = Object.assign(E, { X, Y, Z, parcel: pk, G });
  }
  function dress(W) {
    if (W.__look) return W; W.__look = 1;
    
    const U = W.bm.uniforms; U.ct = { value: 1000 }; const ri0 = head(riOf(W.bm.fragmentShader));
    [W.tm, W.tm2].forEach(m => { m.uniforms.ct = U.ct; m.uniforms.build = m.uniforms.build || U.build; m.uniforms.spot = W.spot = W.spot || { value: new T.Vector4(0, 0, 0, 0) }; });
    W.__ri0 = ri0;
    const seen = new Set();
    W.s.traverse(o => { const m = o.material; if (!m || seen.has(m) || !m.fragmentShader) return; seen.add(m); if (m.uniforms) { m.uniforms.ct = U.ct; if (!m.uniforms.build) m.uniforms.build = U.build; } if (m.fragmentShader.indexOf('vec3 skyAt(') >= 0) { m.fragmentShader = head(m.fragmentShader); m.needsUpdate = true; } });
    setF(W.sky.material, F_SKY); setF(W.tm, F_GROUND); setF(W.tm2, F_GROUND); setF(W.bm, F_BLD); setF(W.rm, F_ROAD); setF(W.tMat, F_TREE); setF(W.am, F_LM);
    // the bundle names road/line materials am/rm by build order: detect by varyings instead
    seen.forEach(m => { const v = m.vertexShader || '';
      if (/attribute vec2 auv;attribute float ac;/.test(v)) { setF(m, F_ROAD); m.side = T.DoubleSide; } /* roads were back-face culled from above */ else if (/attribute float aband/.test(v)) setF(m, F_LM);
      else if (/attribute float ad;attribute float ac;/.test(v)) m.visible = false;                       // night light-lines
      if (/attribute vec3 acolor/.test(v)) m.fragmentShader = m.fragmentShader.replace('c=vec3(.03,.04,.05);', 'c=vec3(.36,.58,.74);').replace('vec3 c=vc;', 'vec3 c=clamp(vc*1.15+.10,0.,1.);').replace('+skyAt(R)*fr*.5+sunCol*pow(max(dot(R,sunDir),0.),80.)*sh*1.5+e', '+skyAt(R)*fr*.45+vec3(1.,.92,.78)*pow(max(dot(R,sunDir),0.),60.)*sh*.7');
      if (/attribute vec4 aA/.test(v)) m.fragmentShader = m.fragmentShader.replace('vp<.5?vc:', 'vp<.5?clamp(vc*1.35+.10,0.,1.):').replace('vec3(.78,.6,.48)', 'vec3(.98,.78,.64)');
      m.needsUpdate = true; });
    // 'the city rises': a wave from the centre, every house springs up with a small overshoot
    const EASE = 'float bk(float q){float x=q-1.;return max(0.,1.+2.35*x*x*x+1.35*x*x);}';
    const V0 = 'float r=clamp((build*13000.-d)/1400.,0.,1.);r=r*r*(3.-2.*r);vrise=r;', V1 = 'float q=build>=1.?1.:clamp((build*12500.-d-fract(as*7.31)*700.)/1050.,0.,1.);vrise=q;float r=bk(q);';
    const up = m => { if (m.vertexShader.indexOf(V0) < 0) { console.error('rise patch'); return; } m.vertexShader = m.vertexShader.replace(V0, V1).replace('void main(){', EASE + 'void main(){'); m.needsUpdate = true; };
    up(W.bm); if (W.bMesh.userData.depthMat) up(W.bMesh.userData.depthMat);
    W.tMat.vertexShader = W.tMat.vertexShader.replace('float r=clamp((build*13000.-length(w0.xz))/1400.,0.,1.);', 'float r=build>=1.?1.:bk(clamp((build*12500.-900.-length(w0.xz)-fract(w0.x*.137)*500.)/800.,0.,1.));').replace('void main(){', EASE + 'void main(){');
    // 108 000 trees were the heaviest thing on screen: distant groups switch to a light crown
    { const lo = merge([sph(1.02, 0, 1.75, 0, 1, 1)]), tw = new T.CylinderGeometry(.1, .14, 1.1, 4, 1, true).toNonIndexed(); tw.translate(0, .5, 0); const g = merge([lo, tw]), n = g.attributes.position.count, ap = new Float32Array(n).fill(1); for (let i = lo.attributes.position.count; i < n; i++) ap[i] = 0; g.setAttribute('apart', new T.BufferAttribute(ap, 1));
      const hs = [sph(.80, 0, 1.78, 0, 1, 2), sph(.60, .50, 1.42, .22, .95, 2), sph(.58, -.48, 1.48, -.18, .95, 2), sph(.52, .02, 1.40, .50, .95, 2), sph(.48, .1, 1.45, -.52, .95, 2)], t2 = new T.CylinderGeometry(.09, .14, 1.2, 8, 1, true).toNonIndexed(); t2.translate(0, .55, 0); let hc = 0; hs.forEach(q => hc += q.attributes.position.count); const gh = merge([...hs, t2]), hn = gh.attributes.position.count, ha = new Float32Array(hn).fill(1); for (let i = hc; i < hn; i++) ha[i] = 0; gh.setAttribute('apart', new T.BufferAttribute(ha, 1));
      const g0 = merge([new T.IcosahedronGeometry(1.05, 0).translate(0, 1.7, 0)]); g0.setAttribute('apart', new T.BufferAttribute(new Float32Array(g0.attributes.position.count).fill(1), 1));
      W.trees.forEach(t => { const hi = t.geometry, mk2 = b => { const c = new T.BufferGeometry(); for (const k in b.attributes) c.setAttribute(k, b.attributes[k]); c.setAttribute('atint', hi.attributes.atint); return c; }; t.userData.lod = [mk2(gh), mk2(g), mk2(g0)]; if (!t.boundingSphere) t.computeBoundingSphere(); });
      W.lod = () => { const c = W.cam.position; W.trees.forEach(t => { const b = t.boundingSphere, d = Math.max(0, c.distanceTo(b.center) - b.radius); const g = t.userData.lod[d < 380 ? 0 : d < 1050 ? 1 : 2]; if (t.geometry !== g) t.geometry = g; }); }; }
    // Ararat a little prouder
    W.tm2.vertexShader = W.tm2.vertexShader.replace('vn=normal;', 'float dd=length(vw.xz);vw.y+=max(vw.y,0.)*.34*smoothstep(15000.,40000.,dd);vn=normalize(vec3(normal.x*1.15,normal.y,normal.z*1.15));');
    W.tm.vertexShader = 'uniform vec4 spot;' + W.tm.vertexShader.replace('vn=normal;', 'vn=normal;if(spot.w>0.){float k=smoothstep(26.,52.,length(vw.xz-spot.xz));vw.y=mix(spot.y,vw.y,k);vn=normalize(mix(vec3(0.,1.,0.),vn,k));}');
    W.s.traverse(o => { if (o.isInstancedMesh && o.material.fragmentShader && /uniform float night;void main/.test(o.material.fragmentShader)) o.visible = false; }); // night lamp glow
    // lamps: friendlier
    W.s.traverse(o => { if (o.isInstancedMesh && o.material.type === 'MeshBasicMaterial') { o.material.color.setRGB(.09, .085, .14); W.lampM = o; } });

    const mk = (vs, fs, extra) => new T.ShaderMaterial(Object.assign({ uniforms: U, vertexShader: vs, fragmentShader: ri0 + fs }, extra || {}));
    const M = new T.Matrix4(), Q = new T.Quaternion(), P = new T.Vector3(), S = new T.Vector3(), Y = new T.Vector3(0, 1, 0);

    /* puffy clouds on a ring around the city */
    let seed = 11; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    const cg = merge([sph(1, 0, 0, 0, .75), sph(.72, 1.05, -.1, .1), sph(.66, -1.0, -.12, -.1), sph(.62, .45, .48, .05), sph(.5, -.45, .42, .15), sph(.42, 1.75, -.25, 0), sph(.4, -1.65, -.26, .1), sph(.5, .2, -.1, .8), sph(.45, -.3, -.1, -.8), sph(.36, .95, .42, .2), sph(.34, -1.0, .3, .25)]);
    const cm = mk(`varying vec3 vw;varying vec3 vn;void main(){vec3 p=position;if(p.y<-.32)p.y=-.32-(-.32-p.y)*.12;vec4 w=instanceMatrix*vec4(p,1.);vw=w.xyz;vn=normalize(mat3(instanceMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
      `varying vec3 vw;varying vec3 vn;void main(){vec3 n=normalize(vn);float k=smoothstep(-.35,.55,dot(n,sunDir)*.7+n.y*.45);float hi=smoothstep(.12,.55,sunDir.y);vec3 c=mix(mix(vec3(.84,.72,.84),vec3(.70,.80,.93),hi),mix(vec3(1.,.92,.83),vec3(.98,.98,.97),hi),k);
       float d=length(vw-cameraPosition);c=mix(c,skyAt(normalize(vw-cameraPosition)),clamp(d/60000.,0.,.5));gl_FragColor=vec4(pow(c,vec3(2.2)),1.);}`);
    const NC = 52, clouds = new T.InstancedMesh(cg, cm, NC); clouds.frustumCulled = false; const cd = [];
    for (let i = 0; i < NC; i++) { const r = 10500 + rnd() * 27000; cd.push({ a: rnd() * 6.283, r, y: 1900 + rnd() * 2600 + r * .05, s: (380 + rnd() * 760) * (.7 + r / 26000), q: rnd() * 6.28 }); }
    W.s.add(clouds); W.clouds = clouds;

    /* hot-air balloons */
    const prof = []; for (let i = 0; i <= 20; i++) { const a = i / 20 * Math.PI * .93; prof.push(new T.Vector2(Math.max(.05, Math.sin(a) * 9 * (a > 1.9 ? 1 - (a - 1.9) * .30 : 1)), -Math.cos(Math.PI * .93 - a) * -11)); }
    let bg; try { bg = new T.LatheGeometry(prof, 32); } catch (e) { bg = new T.SphereGeometry(9, 32, 20); }
    const bm = mk(`varying vec3 vw;varying vec3 vn;varying vec3 vl;varying float vi;void main(){vl=position;vi=float(gl_InstanceID);vec4 w=instanceMatrix*vec4(position,1.);vw=w.xyz;vn=normalize(mat3(instanceMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
      `varying vec3 vw;varying vec3 vn;varying vec3 vl;varying float vi;void main(){vec3 n=normalize(vl*vec3(1.,.8,1.)+vec3(0.,3.,0.));float g=floor((atan(vl.z,vl.x)/6.2832+.5)*12.);float m=mod(g,3.);float k=mod(floor(vi+.5),4.);
       vec3 a=k<.5?vec3(.93,.22,.22):k<1.5?vec3(.18,.68,.78):k<2.5?vec3(.60,.84,.22):vec3(1.,.55,.26);vec3 b=k<.5?vec3(.18,.34,.78):k<1.5?vec3(1.,.96,.88):k<2.5?vec3(1.,.96,.88):vec3(1.,.86,.46);vec3 c2=k<.5?vec3(1.,.64,.16):k<1.5?vec3(.98,.72,.30):k<2.5?vec3(.16,.62,.70):vec3(1.,.96,.88);
       vec3 c=m<.5?a:m<1.5?b:c2;gl_FragColor=vec4(applyFog(lightIt(c,n,vw,1.,1.),vw),1.);}`, { side: T.DoubleSide });
    const NB = 9, bal = new T.InstancedMesh(bg, bm, NB), bk = new T.InstancedMesh(new T.BoxGeometry(3.2, 2.6, 3.2), mk(`varying vec3 vw;varying vec3 vn;void main(){vec4 w=instanceMatrix*vec4(position,1.);vw=w.xyz;vn=normal;gl_Position=projectionMatrix*viewMatrix*w;}`, `varying vec3 vw;varying vec3 vn;void main(){gl_FragColor=vec4(applyFog(lightIt(vec3(.72,.48,.30),normalize(vn),vw,1.,1.),vw),1.);}`), NB);
    bal.frustumCulled = bk.frustumCulled = false; const BP = [[-900, 330, 500], [650, 260, -900], [-300, 420, -2100], [1500, 380, 900], [-2300, 300, -700], [-1300, 470, 2300], [2600, 350, -1600], [300, 520, 1700], [-600, 240, -3300]];
    W.s.add(bal, bk); W.balloons = [bal, bk];
    /* map pins: solid lime markers instead of additive light (invisible in daylight) */
    { const co = new T.ConeGeometry(8.6, 26, 28, 1, true).toNonIndexed(); co.rotateX(Math.PI); co.translate(0, 13, 0); const pg = merge([co, new T.SphereGeometry(11.6, 28, 20).toNonIndexed().translate(0, 33, 0)]);
      const pm = mk('varying vec3 vw;varying vec3 vn;varying vec3 vl;void main(){vl=position;vec4 w=modelMatrix*vec4(position,1.);vw=w.xyz;vn=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}', 'varying vec3 vw;varying vec3 vn;varying vec3 vl;void main(){vec3 n=normalize(vn);vec3 c=vec3(.62,.90,.14);vec3 q=normalize(vl-vec3(0.,33.,0.));vec2 cd=normalize(cameraPosition.xz-vw.xz);float f=dot(normalize(vec3(cd.x,.35,cd.y)),q);if(vl.y>20.)c=mix(c,vec3(1.),smoothstep(.84,.86,f));vec3 k=lightIt(c,n,vw,1.,1.)*1.06;gl_FragColor=vec4(pow(k,vec3(2.2)),1.);}');
      W.pins.forEach(p => { p.box.geometry = pg; p.box.material = pm; p.box.userData.depthMat = new T.MeshBasicMaterial({ colorWrite: false }); p.ring.material.blending = T.NormalBlending; p.ring.material.color.setRGB(.38, .80, .05); p.beam.visible = false; }); }
    const seat = t => {
      const ck = U.ct.value; cd.forEach((c, i) => { const a = c.a + ck * .0011; P.set(Math.cos(a) * c.r, c.y, Math.sin(a) * c.r); Q.setFromAxisAngle(Y, c.q); S.set(c.s, c.s * .8, c.s); if (P.distanceTo(W.cam.position) < 9000 && W.cam.position.y > 2600) S.setScalar(.001); clouds.setMatrixAt(i, M.compose(P, Q, S)); }); clouds.instanceMatrix.needsUpdate = true;
      BP.forEach((b, i) => { const h = API.H(b[0], b[2]) + b[1] + Math.sin(t * .35 + i * 2) * 9, x = b[0] + t * 2.2, k = 1.9 + (i % 3) * .3; Q.setFromAxisAngle(Y, t * .05 + i); bal.setMatrixAt(i, M.compose(P.set(x, h, b[2]), Q, S.setScalar(k))); bk.setMatrixAt(i, M.compose(P.set(x, h - 15.5 * k, b[2]), Q, S.setScalar(k))); }); bal.instanceMatrix.needsUpdate = bk.instanceMatrix.needsUpdate = true;
    };
    seat(0);

    /* post: soft ink outline from depth, gentle glow, miniature tilt-shift, storybook grade */
    const R = W.r, post = W.post, HF = T.HalfFloatType, main = new T.WebGLRenderTarget(4, 4, { type: HF, samples: W.tier >= 2 ? 4 : 0 }); main.depthTexture = new T.DepthTexture(4, 4); main.depthTexture.type = T.UnsignedIntType;
    const b1 = new T.WebGLRenderTarget(4, 4, { type: HF }), b2 = new T.WebGLRenderTarget(4, 4, { type: HF });
    const cam2 = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), sc2 = new T.Scene(), quad = new T.Mesh(new T.PlaneGeometry(2, 2)); quad.frustumCulled = false; sc2.add(quad);
    const V = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
    const blur = new T.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { a: { value: null }, d: { value: new T.Vector2() } }, vertexShader: V, fragmentShader: 'uniform sampler2D a;uniform vec2 d;varying vec2 v;void main(){vec3 c=texture2D(a,v).rgb*.227;c+=(texture2D(a,v+d*1.385).rgb+texture2D(a,v-d*1.385).rgb)*.316;c+=(texture2D(a,v+d*3.231).rgb+texture2D(a,v-d*3.231).rgb)*.0703;gl_FragColor=vec4(c,1.);}' });
    const fin = new T.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { a: { value: null }, b: { value: null }, z: { value: null }, px: { value: new T.Vector2() }, nf: { value: new T.Vector2() }, tilt: { value: 0 } }, vertexShader: V,
      fragmentShader: `uniform sampler2D a;uniform sampler2D b;uniform sampler2D z;uniform vec2 px;uniform vec2 nf;uniform float tilt;varying vec2 v;
      float iz(vec2 p){float d=texture2D(z,p).r;return (1.-d)*(1./nf.x-1./nf.y)+1./nf.y;}
float occ(float q,vec2 o){float a=iz(v+o),b=iz(v-o);float x=((a+b)*.5-q)/q;return clamp(x*26.,0.,1.)*(1.-smoothstep(.03,.10,x));}
      void main(){vec3 c=texture2D(a,v).rgb,g=texture2D(b,v).rgb;float q=iz(v);float dist=1./q;float r=clamp(600./dist,1.5,7.);
        float o=occ(q,px*vec2(r,0.))+occ(q,px*vec2(0.,r))+occ(q,px*vec2(r,r)*.7)+occ(q,px*vec2(-r,r)*.7);c*=1.-min(o*.14,.34)*(1.-smoothstep(1800.,5000.,dist));
        vec2 e=px*.9;float l=abs(iz(v+vec2(e.x,0.))+iz(v-vec2(e.x,0.))-2.*q)+abs(iz(v+vec2(0.,e.y))+iz(v-vec2(0.,e.y))-2.*q);
        float ink=smoothstep(.012,.050,l/q)*(1.-smoothstep(500.,3200.,dist))*.52;c=mix(c,c*vec3(.34,.20,.27),ink);
        float t=tilt*smoothstep(.26,.60,abs(v.y-.46));c=mix(c,g,t*.7);c=c*.96+g*.07;
        c=pow(max(c,0.),vec3(1./2.2));float y=dot(c,vec3(.3,.55,.15));c=mix(vec3(y),c,1.10);c=mix(c,c*c*(3.-2.*c),.26);
        vec2 k=v-.5;c*=1.-dot(k,k)*.22;gl_FragColor=vec4(c,1.);}` });
    const draw = (m, rt) => { quad.material = m; R.setRenderTarget(rt); R.render(sc2, cam2); };
    post.setSize = (w, h) => { if (W.film) { W._w = w; W._h = h; const k = W.film.ss || 1.5; main.dispose(); main.samples = 0; main.texture.type = T.UnsignedByteType; main.texture.colorSpace = T.SRGBColorSpace; main.setSize(Math.round(w * k), Math.round(h * k)); b1.setSize(w >> 2, h >> 2); b2.setSize(w >> 2, h >> 2); return; } const p = R.getPixelRatio(); W._w = Math.round(w * p); W._h = Math.round(h * p); main.setSize(W._w, W._h); b1.setSize(W._w >> 2, W._h >> 2); b2.setSize(W._w >> 2, W._h >> 2); };
    post.render = () => { U.ct.value = W.ct != null ? W.ct : U.t.value; seat(U.t.value % 4000); U.uRes.value.set(main.width, main.height); if (W.lod) W.lod(); { const h = W.cam.position.y - API.H(W.cam.position.x, W.cam.position.z); if (W.people) W.people.visible = h < 420 && !W.noPeople; if (W.lampM) W.lampM.visible = h < 800; } if (W.sun) W.sun(); const tm = R.toneMapping, cs = R.outputColorSpace; R.toneMapping = T.NoToneMapping; R.outputColorSpace = T.LinearSRGBColorSpace;
      R.setRenderTarget(main); R.clear(); R.render(W.s, W.cam);
      blur.uniforms.a.value = main.texture; blur.uniforms.d.value.set(4 / W._w, 0); draw(blur, b1); blur.uniforms.a.value = b1.texture; blur.uniforms.d.value.set(0, 4 / W._h); draw(blur, b2);
      const u = fin.uniforms; u.a.value = main.texture; u.b.value = b2.texture; u.z.value = main.depthTexture; u.px.value.set(1 / W._w, 1 / W._h); u.nf.value.set(W.cam.near, W.cam.far); u.tilt.value = post.grade.uniforms.tilt.value; draw(fin, null);
      R.toneMapping = tm; R.outputColorSpace = cs; };
    return W;
  }
  // dress the city right after it is first created
  const CS = LM3D.CityScene, w0 = LM3D.warmCity;
  LM3D.CityScene = function (h, m) { const s = new CS(h, m); dress(s.W); return s; }; LM3D.CityScene.prototype = CS.prototype;
  LM3D.warmCity = () => { dress(API.world()); return w0(); };
  const race0 = CS.prototype.race; CS.prototype.race = function (on) { race0.call(this, on); if (on) this.W.trails.forEach(m => { const q = m.material; q.blending = T.NormalBlending;
    if (/float head/.test(q.fragmentShader)) q.fragmentShader = q.fragmentShader.replace(/float c=1\.-abs\(vs\);[\s\S]*$/, 'float a=abs(vs);vec3 k=side<.5?vec3(.90,.13,.10):vec3(.06,.42,.78);k=mix(k,k*1.35+.08,step(.55,fract(vd*.006-t*1.2)));k=mix(k,vec3(1.),smoothstep(.60,.68,a));gl_FragColor=vec4(pow(k,vec3(2.2)),1.-smoothstep(.93,1.,a));}');
    else if (/float ring=smoothstep\(\.09/.test(q.fragmentShader)) q.fragmentShader = q.fragmentShader.replace(/float r=length\(vu\);[\s\S]*$/, 'float r=length(vu);if(r>.8)discard;vec3 k=mix(vec3(.72,.74,.78),side<.5?vec3(.90,.13,.10):vec3(.06,.42,.78),on);k=mix(k,vec3(1.),smoothstep(.56,.60,r));k=mix(k,vec3(1.),(1.-smoothstep(.20,.24,r)));gl_FragColor=vec4(pow(k,vec3(2.2)),1.);}');
    else q.fragmentShader = q.fragmentShader.replace(/float r=length\(vu\);[\s\S]*$/, 'float r=length(vu);float p=fract(t*.9);float a=max(1.-smoothstep(.30,.33,r),smoothstep(.07,0.,abs(r-p*.95))*(1.-p));vec3 k=side<.5?vec3(1.,.20,.14):vec3(.10,.52,.92);k=mix(k,vec3(1.),smoothstep(.22,.25,r)*step(r,.34));gl_FragColor=vec4(pow(k,vec3(2.2)),a);}'); q.needsUpdate = true; }); };
  LM3D.look = { dress, API, entrance };
})();
