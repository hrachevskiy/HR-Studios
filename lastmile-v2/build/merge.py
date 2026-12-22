# -*- coding: utf-8 -*-
"""Merge pairs of slides into one two-page slide (scroll down inside the slide).
Source of truth: the committed HEAD versions (so the script is re-runnable)."""
import re, subprocess, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def head(p):
    return subprocess.run(['git', 'show', '272bb8e:lastmile-v2/' + p], cwd=ROOT, capture_output=True, text=True, check=True).stdout

PAIRS = [('s1', 'n_voice'), ('s2', 's3'), ('s5', 's6'), ('s7', 's8'), ('s9', 's10'), ('s12', 's13'),
         ('s15', 's16'), ('s17', 'n_journey'), ('s18', 's19'), ('s21', 's22'), ('s24', 's25'),
         ('n_ba', 's26'), ('s27', 's28'), ('s31', 's32'), ('s33', 's34'), ('n_contrib', 's35')]

s = head('index.html')
SEC = re.compile(r'<section class="slide([^"]*)" id="([^"]+)"([^>]*)>([\s\S]*?)</section>')
secs = {m.group(2): m for m in SEC.finditer(s)}
attrs = lambda a: dict(re.findall(r'(data-[a-z0-9-]+)="([^"]*)"', a))

def page(cls, pid, a, inner, k):
    A = attrs(a)
    extra = ''.join(f' data-sub-{k2[5:]}="{v}"' for k2, v in A.items() if k2 in ('data-video', 'data-bgfx'))
    return f'<div class="pg pg{k}{cls}" id="{pid}" data-t="{A.get("data-t","")}"{extra} style="top:{k*100}%">{inner}</div>'

out = s
for h, sub in PAIRS:
    mh, ms = secs[h], secs[sub]
    hcls, ha, hin = mh.group(1), mh.group(3), mh.group(4)
    scls, sa, sin = ms.group(1), ms.group(3), ms.group(4)
    keep = ''.join(' ' + c for c in hcls.split() if c in ('center', 'full'))
    new = (f'<section class="slide multi{keep}" id="S_{h}"{ha}>\n<div class="pages">'
           + page(hcls, h, ha, hin, 0) + page(scls, sub, sa, sin, 1) + '</div>\n</section>')
    out = out.replace(mh.group(0), new, 1)
    out = out.replace(ms.group(0), '', 1)

# ---------------- selector rewrites (CSS + JS strings) ----------------
def rew(t):
    t = t.replace('.slide.revealed', ':is(.slide,.pg).revealed')
    t = t.replace('.slide.dense', ':is(.slide,.pg).dense')
    t = t.replace('.slide.vo-on', ':is(.slide,.pg).vo-on')
    t = t.replace('.slide:not(.revealed)', ':is(.slide:not(.multi),.pg):not(.revealed)')
    return t
out = rew(out)

def rep(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a))
    return t.replace(a, b)

# ---------------- main script patches ----------------
out = rep(out, "$$('[data-a]',s).forEach((e,k)=>{if(!e.style.getPropertyValue('--i'))e.style.setProperty('--i',k);});",
 "(s.classList.contains('multi')?$$(':scope>.pages>.pg',s):[s]).forEach(P=>$$('[data-a]',P).forEach((e,k)=>{if(!e.style.getPropertyValue('--i'))e.style.setProperty('--i',k);}));\n"
 "  s._pages=s.classList.contains('multi')?$$(':scope>.pages>.pg',s):[];s._pg=0;\n"
 "  if(s._pages.length){const nav=document.createElement('div');nav.className='pgnav';\n"
 "    nav.innerHTML=s._pages.map((p,k)=>`<button class=\"pd${k?'':' on'}\" data-k=\"${k}\"><i></i><span>${p.dataset.t}</span></button>`).join('');\n"
 "    nav.addEventListener('click',e=>{const b=e.target.closest('.pd');if(b&&slides[cur]===s)setPage(+b.dataset.k,true);});\n"
 "    const cue=document.createElement('div');cue.className='pgcue';cue.innerHTML=`<span class=\"ms\"><i></i></span><span class=\"tx\"><small>ՈԼՈՐԵՔ ՆԵՐՔԵՎ</small><b>${s._pages[1].dataset.t}</b></span><span class=\"ch\"></span>`;\n"
 "    cue.addEventListener('click',()=>{if(slides[cur]===s)setPage(1,true);});s.append(nav,cue);}")

out = rep(out, "function reveal(s){\n  if(!s||s.classList.contains('revealed'))return;\n  s.classList.add('revealed');\n  runCounters(s);\n  $$('h2.ttl, .chap h2',s).forEach(h=>scramble(h));\n  hooks[s.id]&&hooks[s.id]();\n  document.dispatchEvent(new CustomEvent('lm:reveal',{detail:{el:s}}));\n}",
 "function pageEl(s){return s&&s._pages&&s._pages.length?s._pages[s._pg]:s;}\n"
 "function applyPage(s,instant){if(!s._pages.length)return;if(instant){s.classList.add('noanim');}\n"
 "  s.dataset.page=s._pg;s.classList.toggle('p1',s._pg>0);s._pages.forEach((p,i)=>{p.classList.toggle('cur',i===s._pg);if(i===s._pg)p.classList.remove('pg-off');});clearTimeout(s._pt);s._pt=setTimeout(()=>s._pages.forEach((p,i)=>{if(i!==s._pg)p.classList.add('pg-off');}),instant?0:1250);\n"
 "  s.querySelectorAll('.pgnav .pd').forEach((b,i)=>b.classList.toggle('on',i===s._pg));\n"
 "  if(instant){void s.offsetWidth;requestAnimationFrame(()=>s.classList.remove('noanim'));}}\n"
 "function setPage(k,force){const s=slides[cur];if(!s||!s._pages.length)return false;k=Math.max(0,Math.min(s._pages.length-1,k));if(k===s._pg)return false;\n"
 "  const now=performance.now();if(now<navLock&&!force)return true;navLock=now+950;\n"
 "  const prevP=pageEl(s);s._pg=k;applyPage(s);clearTimeout(revealTimer);revealTimer=setTimeout(()=>reveal(s),300);\n"
 "  playSfx();window.LM_PAGE=pageEl(s);updateHud(cur);\n"
 "  document.dispatchEvent(new CustomEvent('lm:slide',{detail:{n:cur,el:pageEl(s),prev:prevP,sub:true}}));return true;}\n"
 "window.LM_SETPAGE=setPage;\n"
 "function reveal(s){\n  if(!s)return;const P=pageEl(s);if(P.classList.contains('revealed'))return;\n"
 "  P.classList.add('revealed');if(P!==s)s.classList.add('mrev');\n  runCounters(P);\n  $$('h2.ttl, .chap h2',P).forEach(h=>scramble(h));\n"
 "  hooks[P.id]&&hooks[P.id]();\n  document.dispatchEvent(new CustomEvent('lm:reveal',{detail:{el:P}}));\n}")

out = rep(out, "function goTo(n,{instant=false}={}){", "function goTo(n,{instant=false,page=0}={}){")
out = rep(out, "setTimeout(()=>{ps.classList.remove('leaving','revealed');if(cur!==prev){pv.pause();}},950);}",
 "setTimeout(()=>{ps.classList.remove('leaving','revealed');if(cur!==prev){pv.pause();ps.classList.remove('mrev');ps._pages.forEach(p=>p.classList.remove('revealed'));}},950);}")
out = rep(out, "s.classList.remove('revealed','leaving');void s.offsetWidth;s.classList.add('active');",
 "s.classList.remove('revealed','leaving','mrev');s._pages.forEach(p=>p.classList.remove('revealed'));if(s._pages.length){s._pg=page==='last'?s._pages.length-1:Math.min(+page||0,s._pages.length-1);applyPage(s,true);}window.LM_PAGE=pageEl(s);void s.offsetWidth;s.classList.add('active');")
out = rep(out, "document.dispatchEvent(new CustomEvent('lm:slide',{detail:{n,el:s,prev:ps||null}}));",
 "document.dispatchEvent(new CustomEvent('lm:slide',{detail:{n,el:pageEl(s),prev:ps?pageEl(ps):null}}));")
out = rep(out, "const next=()=>{if(cur===0&&introPlaying&&!introRevealed){revealIntro();return;}goTo(cur+1);};",
 "const next=()=>{if(cur===0&&introPlaying&&!introRevealed){revealIntro();return;}const s=slides[cur];if(s&&s._pages.length&&s._pg<s._pages.length-1){setPage(s._pg+1);return;}goTo(cur+1);};")
out = rep(out, "const prevS=()=>goTo(cur-1);",
 "const prevS=()=>{const s=slides[cur];if(s&&s._pages.length&&s._pg>0){setPage(s._pg-1);return;}goTo(cur-1,{page:'last'});};")
out = rep(out, "const cn=chapters[+s.dataset.ch];$('#chapName').innerHTML=cn===s.dataset.t?cn:`${cn}<small>${s.dataset.t}</small>`;",
 "const cn=chapters[+s.dataset.ch],st=(pageEl(s).dataset.t||s.dataset.t);$('#chapName').innerHTML=cn===st?cn:`${cn}<small>${st}</small>`;")
out = rep(out, "it.innerHTML=`<div><b>${String(i+1).padStart(2,'0')}</b>${s.dataset.t}</div>`;",
 "it.innerHTML=`<div><b>${String(i+1).padStart(2,'0')}</b>${s._pages&&s._pages.length?s._pages.map(p=>p.dataset.t).join('<small> ↓ </small>'):s.dataset.t}</div>`;")


# ---------------- city: time-of-day story arc (golden hour -> blue hour finale) ----------------
fly='<div class="city-host" data-city="fly"></div>'
assert out.count(fly)==2
out=out.replace(fly,'<div class="city-host" data-city="fly" data-tod="18.55"></div>',1)
out=out.replace(fly,'<div class="city-host" data-city="fly" data-tod="19.45"></div>',1)
out=rep(out,'<div class="city-host" data-city="dive"></div>','<div class="city-host" data-city="dive" data-tod="18.7"></div>')
out=rep(out,'<div class="city-host" data-city="map"></div>','<div class="city-host" data-city="map" data-tod="17.3"></div>')
out=rep(out,'<div class="city-host" data-city="finale" data-tod="18.3"></div>','<div class="city-host" data-city="finale" data-tod="19.38"></div>')

# ---------------- CSS for two-page slides ----------------
CSS = r'''
/* ===== two-page slides: scroll down inside one slide ===== */
.slide.multi>.pages{position:absolute;inset:0;transition:transform 1.15s cubic-bezier(.77,0,.18,1)}
.slide.multi.active>.pages{will-change:transform}
.slide.multi.p1>.pages{transform:translate3d(0,-100%,0)}
.slide.multi.noanim>.pages,.slide.multi.noanim .bg{transition:none!important}
.slide.multi>.pages>.pg{position:absolute;left:0;width:100%;height:100%;transition:opacity .5s ease}
.slide.multi>.pages>.pg:not(.cur){opacity:.12;transition:opacity .55s ease .55s}
.slide.multi.mrev .shade{opacity:1}
.slide.multi .pg.pg-off{visibility:hidden}
.slide.multi .pg:not(.cur) .scene *{animation-play-state:paused!important}
.slide.multi.active .bg{transition:opacity 1s var(--ease),transform 1.3s cubic-bezier(.77,0,.18,1)}
.slide.multi.active.p1 .bg{transform:scale(1.09) translate3d(calc(var(--mx,0)*-10px),calc(-2.6% + var(--my,0)*-6px),0)}
.slide.multi .shade::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,6,14,.0),rgba(3,6,14,.38));opacity:0;transition:opacity 1.1s ease}
.slide.multi.p1 .shade::after{opacity:1}
.pgnav{position:absolute;right:calc(var(--s)*34px);top:50%;transform:translateY(-50%);z-index:8;display:flex;flex-direction:column;gap:calc(var(--s)*26px);pointer-events:auto;opacity:0;transition:opacity .8s .4s}
.slide.multi.mrev .pgnav{opacity:1}
.pgnav:before{content:"";position:absolute;right:calc(var(--s)*7px);top:calc(var(--s)*10px);bottom:calc(var(--s)*10px);width:1px;background:linear-gradient(180deg,rgba(0,229,255,.55),rgba(180,255,57,.55))}
.pgnav .pd{position:relative;display:flex;align-items:center;justify-content:flex-end;gap:calc(var(--s)*12px);background:none;border:0;padding:0;color:#cfefff}
.pgnav .pd i{order:2;width:calc(var(--s)*15px);height:calc(var(--s)*15px);border-radius:50%;border:1.5px solid rgba(0,229,255,.7);background:rgba(3,10,20,.85);transition:transform .45s var(--ease),background .45s,box-shadow .45s}
.pgnav .pd.on i{background:linear-gradient(135deg,#00E5FF,#B4FF39);border-color:transparent;transform:scale(1.35);box-shadow:0 0 18px rgba(0,229,255,.75)}
.pgnav .pd span{order:1;font:600 calc(var(--s)*14px)/1 var(--mono,monospace);letter-spacing:.06em;white-space:nowrap;padding:calc(var(--s)*7px) calc(var(--s)*12px);border-radius:999px;background:rgba(4,10,22,.78);border:1px solid rgba(0,229,255,.22);opacity:0;transform:translateX(8px);transition:opacity .35s,transform .35s;pointer-events:none}
.pgnav .pd:hover span,.slide.multi.pnav .pgnav .pd.on span{opacity:1;transform:none}
.pgcue{position:absolute;left:50%;bottom:calc(var(--s)*16px);transform:translate(-50%,16px);z-index:8;display:flex;align-items:center;gap:calc(var(--s)*16px);padding:calc(var(--s)*10px) calc(var(--s)*24px) calc(var(--s)*10px) calc(var(--s)*12px);border-radius:999px;
  background:linear-gradient(135deg,rgba(6,22,40,.86),rgba(4,12,24,.9));border:1px solid rgba(0,229,255,.32);box-shadow:0 10px 40px rgba(0,0,0,.45),0 0 26px rgba(0,229,255,.16);opacity:0;pointer-events:none;transition:opacity .7s,transform .7s var(--ease);cursor:pointer}
.slide.multi.mrev:not(.p1) .pgcue{pointer-events:auto;animation:pgCue 8s 1.4s both}
.slide.multi.mrev:not(.p1) .pgcue:hover{animation-play-state:paused}
@keyframes pgCue{0%{opacity:0;transform:translate(-50%,14px)}7%,86%{opacity:1;transform:translate(-50%,0)}100%{opacity:0;transform:translate(-50%,6px)}}
.pgcue .ms{position:relative;width:calc(var(--s)*24px);height:calc(var(--s)*36px);border:2px solid rgba(0,229,255,.85);border-radius:calc(var(--s)*13px)}
.pgcue .ms i{position:absolute;left:50%;top:calc(var(--s)*6px);width:calc(var(--s)*4px);height:calc(var(--s)*8px);margin-left:calc(var(--s)*-2px);border-radius:3px;background:#B4FF39;animation:pgWheel 1.6s ease-in-out infinite}
.pgcue .tx small{display:block;font:700 calc(var(--s)*11px)/1 var(--mono,monospace);letter-spacing:.3em;color:#00E5FF;margin-bottom:calc(var(--s)*5px)}
.pgcue .tx b{font:600 calc(var(--s)*19px)/1.1 var(--arm,inherit);color:#fff;white-space:nowrap}
.pgcue .ch{width:calc(var(--s)*12px);height:calc(var(--s)*12px);border-right:2px solid #B4FF39;border-bottom:2px solid #B4FF39;transform:rotate(45deg);animation:pgBob 1.6s ease-in-out infinite;margin-left:calc(var(--s)*4px)}
.pgcue:hover{border-color:rgba(180,255,57,.6)}
@keyframes pgWheel{0%{transform:translateY(0);opacity:1}70%{transform:translateY(calc(var(--s)*12px));opacity:0}100%{opacity:0}}
@keyframes pgBob{0%,100%{transform:translateY(-3px) rotate(45deg)}50%{transform:translateY(3px) rotate(45deg)}}
body.idle .pgcue{opacity:.0!important}
'''
out = rep(out, '</style>', CSS + '</style>', 1) if out.count('</style>') == 1 else out.replace('</style>', CSS + '</style>', 1)
# ---------------- courier + riding parcel at the bottom of the screen: removed ----------------
out = re.sub(r'<script src="assets/js/lm-courier\.js"></script>\n?', '', out)
out = rep(out, '<b>C</b>առաքիչ կերպարը<br>', '')

# ---------------- city as pre-rendered film ----------------
FILM = {'s4': 'rise', 'n_cine': 'dive', 's14': 'kentron', 's21': 'traffic', 's23': 'locker', 'n_map': 'map', 'n_day': 'day', 'n_race': 'race', 'n_drone': 'drone'}
for sid, clip in FILM.items():
    i = out.index(f'id="{sid}"'); j = out.index('class="city-host', i); assert j - i < 1800, sid
    k = out.index('>', j); tag = out[j:k]
    tag = re.sub(r" data-(tod|weather|orbit|race|cam)=(\"[^\"]*\"|'[^']*')", '', tag) + f' data-film="{clip}"'
    out = out[:j] + tag + out[k:]
out = rep(out, '  <div class="cine-l l3"><div class="door-host"></div></div>\n', '')
for f in ('terrain-data', 'yvn-data', 'lm-city'):
    out = rep(out, f'<script src="assets/js/{f}.js"></script>\n', '')
out = rep(out, '<script src="assets/js/lm-extra.js"></script>\n', '<script src="assets/film/film-data.js"></script>\n<script src="assets/js/lm-film.js"></script>\n<script src="assets/js/lm-extra.js"></script>\n')
out = rep(out, '<b>Y</b>քաղաքի դրոն-ռեժիմ (WASD)<br>', '')
out = rep(out, ' · քաշեք սահիչը</div>', '</div>')
out = rep(out, 'min="7" max="23.5"', 'min="7.6" max="18.45"')
# door from the last slide into the live 3D city
i = out.index('<a href="game/index.html"', out.index('id="s36"')); out = out[:i] + '<div data-a="pop" style="display:flex;gap:16px;margin-top:22px;pointer-events:auto"><a href="city.html" target="_blank" class="chip l" style="font-size:22px;padding:14px 26px;text-decoration:none">🏙 Կենդանի 3D Երևան՝ թռիր քաղաքով</a>' + out[i:]
j = out.index('</a>', i + 200); j = out.index('</a>', out.index('game/index.html', i)) + 4; out = out[:j] + '</div>' + out[j:]
out = out.replace('<a href="game/index.html" target="_blank" class="chip l" data-a="pop" style="margin-top:22px;', '<a href="game/index.html" target="_blank" class="chip l" style="')
# gradient words had their descenders cut off (background box shorter than the Armenian letters)
FIX = """
h2.ttl em .wi,.chap h2 em .wi{padding:.16em .04em .34em;margin:-.16em -.04em -.34em}
h2.ttl:not(.wwrap) em{padding:.16em 0 .34em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
h2.ttl{line-height:1.16}.mega{line-height:1.22!important;padding:.05em .04em .16em}.tag b{padding:.2em 0 .3em}
.num,.odo i,.odo .od-s{padding-bottom:.04em}
.ctrls{transition:opacity .5s}body.started.idle .ctrls{opacity:0;pointer-events:none}
"""
out = out.replace('</style>', FIX + '</style>', 1)
# three more city flights instead of stock video; on two-page slides the city stays behind both pages
def sec(sid): i = out.index(f'id="{sid}"'); return out.rindex('<section', 0, i), out.index('>', i) + 1
_t = '<div class="city-host city-dim" data-city="aerial" data-film="traffic"></div>'; assert out.count(_t) == 1
out = out.replace(_t, '')
for sid, clip, cls in (('S_s21', 'traffic', 'city-dim'), ('S_s15', 'hub', 'city-dim'), ('n_one', 'casc', 'city-dim'), ('s36', 'eve', 'city-dim')):
    a0, b0 = sec(sid); tag = re.sub(r'data-video="\d+"', 'data-video="0" data-bgfx="city"' if 'data-bgfx' not in out[a0:b0] else 'data-video="0"', out[a0:b0])
    out = out[:a0] + tag + f'\n <div class="city-host {cls}" data-film="{clip}"></div>' + out[b0:]
_i = out.index('id="s36"'); _a = out.index('<div class="scene bare" data-scene="skyline"', _i); _b = out.index('</div>', _a) + 6; out = out[:_a] + out[_b:]
# proof-read: numbers and long words
for x, y, c in [
 ('<span class="cnt" data-to="81">0</span></div><div class="lb">առաքում/ամիս', '<span class="cnt" data-to="77">0</span></div><div class="lb">առաքում/ամիս', 1),
 ('[[81,C.mg],[207,C.go]]', '[[77,C.mg],[207,C.go]]', 1),   # 85 000 / (1 176,47 − 70) = 76,8
 ('10–14 ամիս բոլոր սցենարներում', '11–14 ամիս բոլոր սցենարներում', 1),
]:
    assert out.count(x) == c, (out.count(x), x)
    out = out.replace(x, y)
_i = out.index('id="s17"'); _j = out.index('</section>', _i); _z = out[_i:_j]
for w in ('անհամա&shy;պատասխանություն', 'գերծանրա&shy;բեռնվածություն'): _z = _z.replace(w.replace('&shy;', ''), w)
out = out[:_i] + _z + out[_j:]
# narrator is always off until it is switched on by hand
for x, y in [
 ("const o=Object.assign({},d,c);o.duck=1;", "const o=Object.assign({},d,c);o.voiceOn=false;o.duck=1;"),
 (",voiceOn:o.voiceOn}))", "}))"),
 # city slides: the flight plays clean first, the text comes after it (→ shows the text at once)
 ("else revealTimer=setTimeout(()=>reveal(s),instant?0:REVEAL_DELAY);", "else if(instant||dir<0||!window.LMFILM||!LMFILM.hold(s,()=>{if(cur===n)reveal(s);}))revealTimer=setTimeout(()=>reveal(s),instant?0:REVEAL_DELAY);"),
 ("const next=()=>{if(cur===0&&introPlaying&&!introRevealed){revealIntro();return;}", "const next=()=>{if(cur===0&&introPlaying&&!introRevealed){revealIntro();return;}if(window.LMFILM&&LMFILM.skip())return;"),
 # thank-you slide: no neon fluid, studio line at the very bottom
 (' <canvas class="fluid" data-off="1"></canvas>\n', ''),
 ('<script src="assets/js/webgl-fluid.js"></script>\n', ''),
]:
    assert out.count(x) == 1, (out.count(x), x)
    out = out.replace(x, y)
_i = out.index('id="s36"'); _a = out.index('<a class="hrw"', _i); _b = out.index('</a>', _a) + 4; _h = out[_a:_b]
out = out[:_a] + out[_b:]; _e = out.index('</section>', _i); out = out[:_e] + ' ' + _h.replace('data-a="up" ', '') + '\n' + out[_e:]
out = out.replace('</head>', """<style>
#s36>.hrw{position:absolute;left:50%;bottom:1.5vh;transform:translateX(-50%);z-index:6;margin:0;padding:.5vh 1.3vw;font-size:clamp(12px,1.02vw,20px);white-space:nowrap;background:none;border:0;opacity:0;transition:opacity .8s .9s}
.ba-side{gap:7px!important;padding-bottom:26px!important}.ba-kv{padding-bottom:6px!important}.ba-big .num{font-size:54px!important;line-height:1.05}
#s36>.hrw{text-shadow:0 1px 3px #020814,0 0 14px #020814}
#s36.revealed>.hrw{opacity:1}#s36>.hrw span{font-size:.92em}
body.last #progress,body.last #counter,body.last #timer{opacity:0;pointer-events:none}#progress,#counter,#timer,#hud .brand,#chapName{transition:opacity .6s}
.slide .canvas{transition:opacity .7s}.slide.filming .canvas{opacity:0!important;pointer-events:none}
.city-host[data-film]::after{transition:opacity 1.1s}.slide.filming .city-host[data-film]::after{opacity:0}
body.filming #hud .brand,body.filming #chapName,body.filming #timer,body.filming #counter,body.filming .ctrls{opacity:0}
</style>
</head>""", 1)
# figure / chart numbers as in the final coursework PDF (11 figures, 8 charts, 11 infographics, 12 tables, 19 formulas)
for x, y in [
 ('Միավոր ծախսեր՝ Գրաֆիկ 8, բանաձևեր', 'Միավոր ծախսեր՝ Գրաֆիկ 5, բանաձևեր'),
 ('<b>Աղյուսակ 5 · Գրաֆիկ 4–5</b>', '<b>Աղյուսակ 5 · Գրաֆիկ 4</b>'),
 ('2.1 · <b>Գրաֆիկ 6</b>', '2.1 · <b>Աղյուսակ 5</b>'),
 ('<b>Նկար 9 · Աղյուսակ 6 · Գրաֆիկ 7</b>', '<b>Նկար 9 · Աղյուսակ 6</b>'),
 ('<b>Նկար 11 · Աղյուսակ 9</b>', '<b>Աղյուսակ 9</b>'),
 ('<b>Գրաֆիկ 8–9 · (2), (3)</b>', '<b>Գրաֆիկ 5 · (2), (3)</b>'),
 ('<b>Գրաֆիկ 10 · (4)–(7)</b>', '<b>Գրաֆիկ 6 · (4)–(7)</b>'),
 ('<b>Աղյուսակ 10 · Գրաֆիկ 11–12</b>', '<b>Աղյուսակ 10 · Գրաֆիկ 7</b>'),
 ('<b>Գրաֆիկ 13 · (11)–(13)</b>', '<b>Գրաֆիկ 8 · (11)–(13)</b>'),
 ('<b>Աղյուսակ 11 · Գրաֆիկ 14</b>', '<b>Աղյուսակ 11</b>'),
 ('2.3.1 · <b>Գրաֆիկ 15</b>', '2.3.1 · <b>Բանաձև (3)</b>'),
 ('<b>Աղյուսակ 12 · Գրաֆիկ 16</b>', '<b>Աղյուսակ 12 · Ինֆոգրաֆիկա 11</b>'),
 ('2.3.3 · <b>Նկար 12</b>', '2.3.3 · <b>Նկար 11</b>'),
 ('վայրերում (Գրաֆիկ 15)', 'վայրերում (2.3.1)'),
 ('ԳՐԱՖԻԿ 8 · ՄԵԿ', 'ԳՐԱՖԻԿ 5 · ՄԵԿ'), ('ԳՐԱՖԻԿ 9 · c', 'c'), ('ԳՐԱՖԻԿ 12 · ', 'ԳՐԱՖԻԿ 7 · '), ('ԳՐԱՖԻԿ 14 · ', ''),
 ('data-to="12">0</span></div><div class="small">նկար', 'data-to="11">0</span></div><div class="small">նկար'),
 ('data-to="16">0</span></div><div class="small">գրաֆիկ', 'data-to="8">0</span></div><div class="small">գրաֆիկ'),
]:
    assert out.count(x) == 1, (out.count(x), x)
    out = out.replace(x, y)
import re as _re
for _x in _re.findall(r'(?:ԳՐԱՖԻԿ|Գրաֆիկ|գրաֆիկ)\w*\s*(?:<[^>]+>)?\s*\d+[^<]{0,60}', out): print('chart ref:', _x)
open(os.path.join(ROOT, 'index.html'), 'w').write(out)

# ---------------- module patches ----------------
def patch(p, pairs):
    t = rew(head(p))
    for a, b in pairs:
        t = rep(t, a, b)
    open(os.path.join(ROOT, p), 'w').write(t)
    print('patched', p)

patch('assets/js/lm-audio.js', [
 ("document.addEventListener('lm:slide',e=>{const n=e.detail.n;curN=n;stopVoice(true);\n    if(n>0)playVoice(n,850);});",
  "document.addEventListener('lm:slide',e=>{const n=e.detail.n;curN=n>0&&e.detail.el&&e.detail.el.id?e.detail.el.id:n;stopVoice(true);\n    if(n>0)playVoice(curN,850);});"),
 ("const src=n=>{const id=SL[n]&&SL[n].id;", "const src=n=>{const id=typeof n==='string'?n:(SL[n]&&SL[n].id);"),
 ("playVoice(Math.max(0,curN),0);", "playVoice(curN===-1?0:curN,0);"),
 ("else if(curN>=0)playVoice(curN,200);", "else if(curN!==-1)playVoice(curN,200);"),
])
patch('assets/js/lm-extra.js', [
 ("cx.fillStyle='rgba(3,6,13,.32)';cx.fillRect(0,0,W,H);const r=1.4", "cx.globalCompositeOperation='destination-out';cx.fillStyle='rgba(0,0,0,.32)';cx.fillRect(0,0,W,H);cx.globalCompositeOperation='source-over';const r=1.4"),
 ("(function(){if(!window.LM3D||!window.LM_CITY)return;const S=new Map();", "window.__warmMs=0;(function(){if(!window.LM3D||!window.LM_CITY||!document.querySelector('.city-host:not([data-film])'))return;const S=new Map();"),
 ("let cineT=[],door=null,city=null;", "let cineT=[];"),
 ("const dh=sl.querySelector('.door-host');\n", "\n"),
 ("    if(!city){try{city=new LM3D.CityScene(ch,'dive');const lay=document.createElement('div');lay.style.cssText='position:absolute;inset:0;pointer-events:none;z-index:2';ch.appendChild(lay);city.addBeamLabels(lay);}catch(e){}}if(!door){try{door=new LM3D.DoorScene(dh);door.load();}catch(e){console.warn(e)}}\n", "    LMFILM.load(ch,true);\n"),
 ("city&&city.start();L[1].classList.add('on');", "LMFILM.play(ch);L[1].classList.add('on');"),
 ("at(10400,()=>{C[1].classList.remove('on');door&&door.start();L[2].classList.add('on');L[1].classList.remove('on');});", "at(11200,()=>{C[1].classList.remove('on');});"),
 ("    at(11600,()=>{city&&city.stop();});\n", ""),
 ("at(12600,()=>{C[2].classList.add('on');", "at(17900,()=>{C[2].classList.add('on');"),
 ("door&&door.stop();city&&city.stop();", ""),
 ("document.addEventListener('lm:slide',e=>{const nx=e.detail.el,pv=e.detail.prev;const ni=slides.indexOf(nx);",
  "const SEC=x=>x&&(x.closest&&x.closest('section.slide')||x);\n  document.addEventListener('lm:slide',e=>{const nx=SEC(e.detail.el),pv=SEC(e.detail.prev);const ni=slides.indexOf(nx);"),
 ("document.addEventListener('lm:slide',e=>{const nx=e.detail.el,pv=e.detail.prev;if(!pv||pv===nx||",
  "document.addEventListener('lm:slide',e=>{const nx=SEC(e.detail.el),pv=SEC(e.detail.prev);if(e.detail.sub||!pv||pv===nx||"),
 ("(function(){let last=performance.now(),acc=0,n=0,bad=0;const forced=(()=>{try{return localStorage.getItem('lm-lite');}catch(e){return null;}})();\n  if(forced==='1')document.body.classList.add('lite');if(forced)return;",
  "(function(){let last=performance.now(),acc=0,n=0,bad=0;const forced=(()=>{try{return localStorage.getItem('lm-lite');}catch(e){return null;}})();\n  if(forced==='1')document.body.classList.add('lite');if(forced)return;\n  if((navigator.deviceMemory&&navigator.deviceMemory<=4)||(navigator.hardwareConcurrency&&navigator.hardwareConcurrency<=2)){document.body.classList.add('lite');console.info('[LM] lite mode: low-memory device');}"),
 ("const all=()=>document.querySelectorAll('section.slide').forEach(fit);", "const all=()=>document.querySelectorAll('section.slide, .pg').forEach(fit);"),
])
patch('assets/js/lm-boot.js', [
 ("line('DEM 10 m · Ararat valley relief',()=>window.__cityReady||(window.LM3D&&LM3D.loadDEM&&LM3D.loadDEM()));", "line('DEM 10 m · Ararat valley relief',()=>{});"),
 ("line('shaders · sun · fog · night · weather',()=>new Promise(r=>{const k=()=>window.__warmMs!=null?r((window.__warmMs|0)+' ms'):setTimeout(k,120);k();setTimeout(()=>r('lazy'),9000);}));", "line('Yerevan flights · 9 film clips',()=>{});"),
 ("line('voice · '+((window.LM_VO2||[]).length||47)+' clips · music · sfx',()=>{});", "line('music · sfx',()=>{});"),
])
patch('assets/js/lm-sync.js', [
 ("const s=document.querySelector('.slide.active');", "const s=(window.LM_PAGE&&window.LM_PAGE.closest('.slide.active'))?window.LM_PAGE:document.querySelector('.slide.active');"),
])
False and patch('assets/js/lm-city.js', [
 ("tod: st.night ? 21.2 : 17.5", "tod: st.night ? 19.5 : 17.3"),
 ("const activeSlide = () => $('.slide.active') || $('.slide.on') || null;",
  "const activeSlide = () => (window.LM_PAGE && window.LM_PAGE.closest('.slide.active') ? window.LM_PAGE : null) || $('.slide.active') || $('.slide.on') || null;"),
])
for p in ['assets/css/lm-extra.css', 'assets/js/lm-illus.js', 'assets/js/lm-parcel.js', 'assets/js/lm-space.js', 'assets/js/lm-remote.js', 'assets/js/lm-charts3d.js']:
    t = head(p); t2 = rew(t)
    if t2 != t: open(os.path.join(ROOT, p), 'w').write(t2); print('rewrote', p)
print('slides now', len(re.findall(r'<section class="slide', out)))

# lm-parcel.js: keep only the 3D parcel cutaway (key K), drop the parcel riding the progress bar
t = rew(head('assets/js/lm-parcel.js'))
t = t[t.index('/* Parcel cutaway modal'):].replace('click the riding parcel or press K', 'press K')
open(os.path.join(ROOT, 'assets/js/lm-parcel.js'), 'w').write(t)
c = os.path.join(ROOT, 'assets/js/lm-courier.js')
if os.path.exists(c): os.remove(c)
