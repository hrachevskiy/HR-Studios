# -*- coding: utf-8 -*-
import re,sys
P='/home/claude/lmp/index.html'
s=open(P,encoding='utf8').read()

VOICE='''
<!-- ================= NEW · CUSTOMER VOICE ================= -->
<section class="slide" id="n_voice" data-video="0" data-bgfx="voice" data-ch="1" data-t="Սպառողի ձայնը">
 <div class="canvas">
  <div class="hd" style="margin-bottom:30px">
   <div class="tag" data-a="left">Ներածություն · <b>Խնդրի դեմքը</b></div>
   <h2 class="ttl" data-a="up">Վերջին մղոնը՝ <em>սպառողի աչքերով</em></h2>
   <p class="lead" data-a="up">Չորս տիպային իրավիճակ, որոնց հետևում կանգնած են աշխատանքում վերլուծված խնդիրները:</p>
  </div>
  <div class="g4 voice">
   <div class="glass vq tilt" data-a="flip"><div class="vq-ic">🚪</div><div class="vq-t">«Առաքիչը եկավ, երբ աշխատանքի էի։ Հիմա նորից պետք է սպասեմ…»</div><div class="vq-k"><span>Չկայացած առաքում</span><b>f = 15%</b></div></div>
   <div class="glass vq tilt" data-a="flip"><div class="vq-ic">📞</div><div class="vq-t">«Զանգում են առավոտյան 9-ին. “10 րոպեից կլինենք”»</div><div class="vq-k"><span>Ժամկետի անորոշություն</span><b>CX</b></div></div>
   <div class="glass vq tilt" data-a="flip"><div class="vq-ic">🚶</div><div class="vq-t">«Կետը քաղաքի մյուս ծայրում է, իսկ այնտեղ էլ՝ հերթ»</div><div class="vq-k"><span>Ստացման կետի հեռավորություն</span><b>PUDO</b></div></div>
   <div class="glass vq tilt" data-a="flip"><div class="vq-ic">❓</div><div class="vq-t">«Չգիտեմ՝ ծանրոցս հիմա որտեղ է»</div><div class="vq-k"><span>Թափանցիկության պակաս</span><b>OTIF</b></div></div>
  </div>
  <div class="glass vq-bottom" data-a="up">
   <div class="vq-eq"><span class="f">c<sub>c</sub> = c<sub>0</sub> / (1 − f)</span></div>
   <div class="vq-arrow">→</div>
   <div><div class="num m" style="font-size:64px"><span class="cnt" data-to="1000">0</span> → <span class="cnt" data-to="1176">0</span> <small style="font-size:30px">դրամ</small></div>
   <div class="lb" style="font:500 20px var(--arm);color:var(--dim);margin-top:6px">յուրաքանչյուր չկայացած այց թանկացնում է կուրիերային առաքումը <b style="color:#fff">17,6%-ով</b> (f = 15%)</div></div>
  </div>
  <div class="src">Իրավիճակները ընդհանրացված տիպային օրինակներ են · բանաձևը՝ (2), աշխատանքի 1.2 ենթագլուխ</div>
 </div>
</section>
'''

WORLD='''
<!-- ================= NEW · WORLD PRACTICE ================= -->
<section class="slide" id="n_world" data-video="0" data-bgfx="globe" data-ch="2" data-t="Միջազգային փորձ">
 <div class="canvas">
  <div class="globe-host" data-globe="world"></div>
  <div class="hd" style="margin-bottom:28px;position:relative;z-index:2">
   <div class="tag" data-a="left">1.3 · <b>Միջազգային փորձ</b></div>
   <h2 class="ttl" data-a="up">Փոստամատներն արդեն <em>աշխատում են</em></h2>
  </div>
  <div class="col" style="width:880px;gap:20px;position:relative;z-index:2">
   <div class="glass wp" data-a="left"><div class="wp-h"><span class="wp-fl">🇵🇱</span><b>InPost</b><i>Լեհաստան → 9 երկիր</i></div>
    <div class="wp-row"><div><div class="num l" style="font-size:58px"><span class="cnt" data-to="61196">0</span></div><div class="lb2">փոստամատ (2025 վերջ)</div></div>
    <div><div class="num" style="font-size:58px"><span class="cnt" data-to="1.4" data-dec="1">0</span><small style="font-size:28px"> մլրդ</small></div><div class="lb2">ծանրոց 2025-ին</div></div></div></div>
   <div class="glass wp" data-a="left"><div class="wp-h"><span class="wp-fl">🚚</span><b>Արդյունավետություն</b><i>InPost · ITF-OECD</i></div>
    <div class="wp-row"><div><div class="num g" style="font-size:58px">6–8×</div><div class="lb2">ավելի շատ ծանրոց մեկ առաքիչի համար, քան դռնից դուռ</div></div>
    <div><div class="num m" style="font-size:58px">−21%</div><div class="lb2">CO₂՝ ստացման կետերով առաքման դեպքում (Իտալիա)</div></div></div></div>
   <div class="glass wp" data-a="left"><div class="wp-h"><span class="wp-fl">🇺🇸</span><b>Amazon Locker</b><i>ԱՄՆ</i></div>
    <div class="wp-row"><div><div class="num" style="font-size:58px">≈41 000</div><div class="lb2">պահախցային կետ ԱՄՆ-ում (գնահատական)</div></div>
    <div class="wp-note">Եզրահանգում՝ նույն տրամաբանությունը կիրառելի է Երևանում՝ փոքր մասշտաբով → <b>2.3</b></div></div></div>
  </div>
  <div class="src">Աղբյուրներ՝ InPost Group, 2025 տարեկան արդյունքներ · InPost «Why invest» · ITF-OECD, Pick-up consolidation · Red Stag Fulfillment (2026 գնահատական)</div>
 </div>
</section>
'''

JOURNEY='''
<!-- ================= NEW · PARCEL JOURNEY ================= -->
<section class="slide" id="n_journey" data-video="0" data-bgfx="grid" data-ch="3" data-t="Ծանրոցի ճանապարհը">
 <div class="canvas">
  <div class="hd" style="margin-bottom:20px">
   <div class="tag" data-a="left">2.1 · <b>Մեկ ծանրոցի ճանապարհը</b></div>
   <h2 class="ttl" data-a="up">Պահեստից մինչև դուռ՝ <em>ամենաթանկը վերջին քայլն է</em></h2>
  </div>
  <div class="jr" data-a="zoom">
   <svg class="jr-svg" viewBox="0 0 1680 560" preserveAspectRatio="xMidYMid meet">
    <defs>
     <linearGradient id="jrg" x1="0" x2="1"><stop offset="0" stop-color="#00E5FF"/><stop offset="1" stop-color="#B4FF39"/></linearGradient>
     <filter id="jrglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    </defs>
    <path id="jrpath" d="M70 200 C 250 200 260 200 380 200 S 560 200 690 200 S 880 200 1000 200 S 1130 200 1200 200" fill="none" stroke="rgba(0,229,255,.18)" stroke-width="10" stroke-linecap="round"/>
    <path class="jr-draw" d="M70 200 C 250 200 260 200 380 200 S 560 200 690 200 S 880 200 1000 200 S 1130 200 1200 200" fill="none" stroke="url(#jrg)" stroke-width="5" stroke-linecap="round" filter="url(#jrglow)" pathLength="1"/>
    <g class="jr-br">
     <path d="M1200 200 C 1290 200 1300 90 1420 90" stroke="#FF2E88"/><path d="M1200 200 L 1420 200" stroke="#FFC24B"/><path d="M1200 200 C 1290 200 1300 310 1420 310" stroke="#B4FF39"/>
    </g>
    <g class="jr-st">
     <g transform="translate(70,200)"><circle r="44"/><text y="12">🏭</text></g>
     <g transform="translate(380,200)"><circle r="44"/><text y="12">✈️</text></g>
     <g transform="translate(690,200)"><circle r="44"/><text y="12">🛃</text></g>
     <g transform="translate(1000,200)"><circle r="44"/><text y="12">📦</text></g>
     <g transform="translate(1200,200)" class="lm"><circle r="52"/><text y="12">🏁</text></g>
    </g>
    <g class="jr-end">
     <g transform="translate(1460,90)"><text class="jt" x="0" y="-8">Կուրիեր</text><text class="jv" x="0" y="30" fill="#FF2E88">1 176 ֏</text></g>
     <g transform="translate(1460,200)"><text class="jt" x="0" y="-8">PUDO</text><text class="jv" x="0" y="30" fill="#FFC24B">480 ֏</text></g>
     <g transform="translate(1460,310)"><text class="jt" x="0" y="-8">Փոստամատ</text><text class="jv" x="0" y="30" fill="#B4FF39">353 ֏</text></g>
    </g>
    <g class="jr-parcel"><rect x="-16" y="-16" width="32" height="32" rx="6" fill="#FFC24B"/><path d="M-16 -4 H16 M0 -16 V16" stroke="#7a4b00" stroke-width="3"/></g>
   </svg>
   <div class="jr-lb">
    <div style="left:0"><b>01</b>Արտասահմանյան պահեստ<small>7 երկիր · համախմբում</small></div>
    <div style="left:310px"><b>02</b>Միջազգային փոխադրում<small>առաջին և միջին մղոն</small></div>
    <div style="left:620px"><b>03</b>Մաքսային ձևակերպում<small>«Զվարթնոց»</small></div>
    <div style="left:930px"><b>04</b>Տեսակավորում · Երևան<small>ալիքների բաշխում</small></div>
    <div style="left:1130px" class="lmh"><b>05</b>Վերջին մղոն<small>3 ալիք · միավոր ծախս</small></div>
   </div>
  </div>
  <div class="row" style="gap:24px;margin-top:6px">
   <div class="glass" data-a="up" style="flex:1;padding:22px 30px"><span class="idx">ՎԵՐՋԻՆ ՄՂՈՆԻ ԲԱԺԻՆԸ</span><div class="num m" style="font-size:60px">13–75%</div><div class="small">լոգիստիկ ընդհանուր ծախսերում՝ ըստ գրականության [3]</div></div>
   <div class="glass" data-a="up" style="flex:2;padding:22px 30px"><span class="idx">ԻՆՉՈՒ Է ԱՅԴՔԱՆ ԹԱՆԿ</span><div class="txt" style="font-size:22px">Առաջին չորս քայլերում ծանրոցները շարժվում են <b class="hl">միասին</b>՝ հազարներով։ Վերջին մղոնում յուրաքանչյուրն ունի <b class="hl">իր հասցեն, իր ժամը և իր ռիսկը</b>՝ սա է մասշտաբի էֆեկտի կորուստը։ Փոստամատը վերադարձնում է այդ էֆեկտը՝ <b>353 ֏</b> 1 176-ի փոխարեն։</div></div>
  </div>
  <div class="src">Միավոր ծախսեր՝ Գրաֆիկ 8, բանաձևեր (2)–(3) · ընկերության նկարագիր՝ 2.1 ենթագլուխ</div>
 </div>
</section>
'''

MAP='''
<!-- ================= NEW · 3D MAP ================= -->
<section class="slide" id="n_map" data-video="0" data-bgfx="city" data-ch="3" data-t="Նոր փոստամատների քարտեզ">
 <div class="city-host" data-city="map"></div>
 <div class="canvas" style="pointer-events:none">
  <div class="hd" style="margin-bottom:0;position:relative;z-index:2">
   <div class="tag" data-a="left">2.3.1 · <b>Հեղինակի առաջարկ</b></div>
   <h2 class="ttl" data-a="up">Որտե՞ղ են <em>27 նոր փոստամատները</em></h2>
  </div>
  <div class="glass mp-panel" data-a="right">
   <div class="mp-top"><div><div class="num" style="font-size:56px"><span class="cnt" data-to="40">0</span></div><div class="lb2">գործող</div></div><div class="mp-ar">→</div><div><div class="num l" style="font-size:56px"><span class="cnt" data-to="67">0</span></div><div class="lb2">առաջարկվող (N₁)</div></div></div>
   <div class="mp-list"></div>
   <div class="mp-note">Բաշխումը՝ վարչական շրջանների բնակչությանը համամասնորեն (2022 մարդահամար), <b>Կենտրոնից դուրս</b>, որտեղ գործող ցանցն արդեն խիտ է</div>
  </div>
  <div class="src" style="right:620px">Քարտեզ՝ © OpenStreetMap contributors (ODbL) · N₁ = ⌈19 840 / 300⌉ = 67, բանաձև (6) · շրջանների բնակչություն՝ ՀՀ 2022 մարդահամար</div>
 </div>
</section>
'''

BA='''
<!-- ================= NEW · BEFORE / AFTER ================= -->
<section class="slide" id="n_ba" data-video="0" data-bgfx="grid" data-ch="3" data-t="Այսօր և առաջարկ">
 <div class="canvas">
  <div class="hd" style="margin-bottom:22px">
   <div class="tag" data-a="left">2.3.1 · <b>Աղյուսակ 10</b></div>
   <h2 class="ttl" data-a="up">Քաշեք սահիչը՝ <em>այսօր ↔ առաջարկ</em></h2>
  </div>
  <div class="ba glass" data-a="zoom">
   <div class="ba-l ba-a"></div>
   <div class="ba-l ba-b"></div>
   <div class="ba-h"><i></i><span>⟷</span></div>
   <div class="ba-tag a">ԱՅՍՕՐ · ելակետ</div><div class="ba-tag b">ԱՌԱՋԱՐԿ · սցենար</div>
  </div>
  <div class="src">Աղբյուր՝ Աղյուսակներ 9–10, բանաձևեր (4)–(10) · քաշեք մկնիկով կամ սեղմեք ← → սահիչի վրա</div>
 </div>
</section>
'''

ONE='''
<!-- ================= NEW · ONE NUMBER ================= -->
<section class="slide center" id="n_one" data-video="0" data-bgfx="particles" data-ch="4" data-t="Մեկ թիվ">
 <canvas class="pm-canvas"></canvas>
 <div class="canvas" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;pointer-events:none">
  <div class="tag" data-a="blur" style="justify-content:center">Ամփոփում · <b>մեկ թվով</b></div>
  <div class="one-gap"></div>
  <div class="one-sub" data-a="up">ամսական ծախսերի նվազում · <b>56,38 → 50,62 մլն ֏</b> · ամեն ամիս</div>
 </div>
</section>
'''

CONTRIB='''
<!-- ================= NEW · CONTRIBUTION ================= -->
<section class="slide" id="n_contrib" data-video="0" data-bgfx="grid" data-ch="4" data-t="Հեղինակի ներդրումը">
 <div class="canvas">
  <div class="hd" style="margin-bottom:30px">
   <div class="tag" data-a="left">Եզրակացություն · <b>Նորույթ</b></div>
   <h2 class="ttl" data-a="up">Ինչ է արվել <em>հեղինակի կողմից</em></h2>
  </div>
  <div class="g3 contrib">
   <div class="glass card tilt" data-a="flip"><span class="idx">01 · ՄԵԹՈԴԱԲԱՆՈՒԹՅՈՒՆ</span><h4>Վերջին մղոնի տնտեսական գնահատման մոդել</h4><p>Միավոր ծախսեր, չկայացած առաքումներ, հոսքերի վերաբաշխում, ROI և PP՝ մեկ համակարգում, բանաձևեր (1)–(19)</p></div>
   <div class="glass card tilt" data-a="flip"><span class="idx">02 · ՀԱՇՎԱՐԿ</span><h4>«Գլոբբինգ»-ի երկու սցենարի ծախսային մոդել</h4><p>Ելակետ և առաջարկ՝ C₀ = 56,38 → C₁ = 50,62 մլն դրամ, CPD՝ 704,76 → 632,77</p></div>
   <div class="glass card tilt" data-a="flip"><span class="idx">03 · ԱՌԱՋԱՐԿ</span><h4>Համակցված միջոցառում</h4><p>24-ժամյա զեղչ + փոստամատների ընդլայնում (+27) + ժամանակահատվածի հաստատում. PP՝ 11,4 ամիս</p></div>
   <div class="glass card tilt" data-a="flip"><span class="idx">04 · ՀՈՒՍԱԼԻՈՒԹՅՈՒՆ</span><h4>Զգայունության վերլուծություն</h4><p>s × f ցանցում բոլոր սցենարները շահութաբեր են. PP՝ 9,9–14,1 ամիս</p></div>
   <div class="glass card tilt" data-a="flip"><span class="idx">05 · ԿԱՌԱՎԱՐՈՒՄ</span><h4>KPI-համակարգ և ճանապարհային քարտեզ</h4><p>OTIF, FTSR, CPD, CSAT, NPS՝ ելակետից մինչև թիրախ, 4 եռամսյակ</p></div>
   <div class="glass card tilt" data-a="flip"><span class="idx">06 · ԳՈՐԾԻՔ</span><h4>Ինտերակտիվ մոդել</h4><p>Հաշվարկը կարելի է ստուգել իրական ժամանակում՝ փոխելով s, f, d և K պարամետրերը</p></div>
  </div>
 </div>
</section>
'''

QA='''
<!-- ================= BACKUP · Q&A ================= -->
<section class="slide" id="n_qa" data-video="0" data-bgfx="grid" data-ch="5" data-t="Պահուստ՝ հարց-պատասխան">
 <div class="canvas">
  <div class="hd" style="margin-bottom:26px">
   <div class="tag" data-a="left">Պահուստային · <b>Q&amp;A</b></div>
   <h2 class="ttl" data-a="up">Հնարավոր հարցեր՝ <em>կարճ պատասխաններ</em></h2>
  </div>
  <div class="g3 qa">
   <div class="glass card" data-a="up"><span class="idx">ՏՎՅԱԼՆԵՐ</span><h4>Որտեղի՞ց են ելակետային տվյալները</h4><p>Բաց աղբյուրներ և փորձագիտական գնահատում (Աղյուսակ 9). մոդելը ճշգրտվում է ընկերության ներքին տվյալներով</p></div>
   <div class="glass card" data-a="up"><span class="idx">ԵՆԹԱԴՐՈՒԹՅՈՒՆ</span><h4>Ինչու՞ s = 28%</h4><p>25–30% թիրախային միջակայքի միջին արժեքն է. 20–30% բոլոր դեպքերում PP ≤ 14,1 ամիս</p></div>
   <div class="glass card" data-a="up"><span class="idx">ՎԱՏԱԳՈՒՅՆ ԴԵՊՔ</span><h4>Իսկ եթե զեղչը չաշխատի՞</h4><p>s = 20%, f = 15% դեպքում՝ +3,09 մլն դրամ/ամիս, PP = 14,1 ամիս. միջոցառումը մնում է շահութաբեր</p></div>
   <div class="glass card" data-a="up"><span class="idx">ԱԼԻՔ</span><h4>Ինչու՞ ոչ միայն կուրիերներ</h4><p>Միավոր ծախսը՝ 1 176 ֏ կուրիերով, 480 ֏ PUDO-ով, 353 ֏ փոստամատով</p></div>
   <div class="glass card" data-a="up"><span class="idx">ԹՈՂՈՒՆԱԿՈՒԹՅՈՒՆ</span><h4>Որտեղի՞ց 67 փոստամատ</h4><p>N₁ = ⌈19 840 / 300⌉ = 67. մեկ փոստամատը՝ ամսական 300 առաքում</p></div>
   <div class="glass card" data-a="up"><span class="idx">ՌԻՍԿ</span><h4>Ո՞րն է հիմնական ռիսկը</h4><p>Փոստամատի ցածր բեռնվածությունը. տեղադրում՝ բարձր անցողիկությամբ վայրերում (Գրաֆիկ 15)</p></div>
  </div>
 </div>
</section>
'''

LIM='''
<!-- ================= BACKUP · ASSUMPTIONS ================= -->
<section class="slide" id="n_lim" data-video="0" data-bgfx="grid" data-ch="5" data-t="Պահուստ՝ ենթադրություններ">
 <div class="canvas">
  <div class="hd" style="margin-bottom:26px">
   <div class="tag" data-a="left">Պահուստային · <b>Մոդելի սահմանները</b></div>
   <h2 class="ttl" data-a="up">Ինչ է ներառում մոդելը <em>և ինչ՝ ոչ</em></h2>
  </div>
  <div class="g2">
   <div class="glass" data-a="left"><span class="idx" style="color:var(--lime)">✓ ՆԵՐԱՌՈՒՄ Է</span>
    <div class="pm"><div class="p">Կուրիերային առաքումը՝ կրկնակի փորձերով, (2)</div><div class="p">PUDO և փոստամատների ծախսերը՝ շահագործում և ամորտիզացիա</div><div class="p">Հոսքերի վերաբաշխումը կուրիերից փոստամատներ, (4)–(5)</div><div class="p">Զեղչերի ծախսը՝ d · β · L, (7)</div><div class="p">Ներդրման վերադարձը՝ PP և ROI, (12)–(13)</div></div></div>
   <div class="glass" data-a="right"><span class="idx" style="color:var(--magenta)">✕ ՉԻ ՆԵՐԱՌՈՒՄ</span>
    <div class="pm"><div class="p">Ընտրության վարքագծային էֆեկտները</div><div class="p">Վարձակալության արժեքի տարբերությունները ըստ թաղամասերի</div><div class="p">Հավատարմության երկարաժամկետ էֆեկտը</div><div class="p">Մարզերի PUDO ցանցի ընդլայնման ծախսերը</div><div class="p">Արդյունքները կողմնորոշիչ են և ճշգրտվում են իրական տվյալներով</div></div></div>
  </div>
 </div>
</section>
'''

def ins_after(sid,html):
    global s
    m=re.search(r'<section[^>]*id="%s".*?</section>\n'%sid,s,re.S); assert m,sid
    s=s[:m.end()]+html+s[m.end():]
assert 'id="n_voice"' not in s
ins_after('s1',VOICE)
ins_after('s13',WORLD)
ins_after('s17',JOURNEY)
ins_after('s25',MAP+BA)
ins_after('s34',ONE+CONTRIB)
ins_after('s36',QA+LIM)
s=s.replace("const chapters=['Տիտղոսաթերթ','Ներածություն','Գլուխ 1','Գլուխ 2','Եզրակացություն'];","const chapters=['Տիտղոսաթերթ','Ներածություն','Գլուխ 1','Գլուխ 2','Եզրակացություն','Պահուստային'];")
open(P,'w',encoding='utf8').write(s)
print('ok', s.count('<section class="slide'))
