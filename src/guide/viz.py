# -*- coding: utf-8 -*-
# Animated inline-SVG visualizations (colors via CSS vars so they follow light/dark theme)
import math
A="var(--acc)";T="var(--tx)";M="var(--mut)";L="var(--line)";P="var(--pan)";B="var(--bg2)";OK="var(--ok)";BAD="var(--bad)";WARN="var(--warn)";INFO="var(--info)"
F="font-family:'Noto Sans Armenian',sans-serif"
def svg(vb,inner,style=""): return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" style="{F}"><style>{style}</style>{inner}</svg>'
def txt(x,y,s,size=16,fill=T,w=600,anchor="middle",extra=""): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}" {extra}>{s}</text>'
def rr(x,y,w,h,r=14,fill=P,stroke=L,sw=2,extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def claude_star(cx,cy,r,fill=A,cls=""):
    g=f'<g class="{cls}" style="transform-origin:{cx}px {cy}px">'
    for i in range(12):
        a=i*math.pi/6; L2=r if i%2==0 else r*.72
        g+=f'<line x1="{cx}" y1="{cy}" x2="{cx+L2*math.cos(a):.1f}" y2="{cy+L2*math.sin(a):.1f}" stroke="{fill}" stroke-width="{r*.2:.1f}" stroke-linecap="round"/>'
    return g+f'<circle cx="{cx}" cy="{cy}" r="{r*.22:.1f}" fill="{fill}"/></g>'

# 1. AI ⊃ ML ⊃ DL ⊃ LLM nested circles
def ai_family():
    st=".r1,.r2,.r3,.r4{transform-origin:330px 230px;animation:grow 1s cubic-bezier(.2,.8,.2,1) both}.r2{animation-delay:.25s}.r3{animation-delay:.5s}.r4{animation-delay:.75s}@keyframes grow{from{transform:scale(.3);opacity:0}}.pl{animation:pul 2.4s ease-in-out infinite;transform-origin:330px 300px}@keyframes pul{50%{transform:scale(1.06)}}"
    g=f'<g class="r1"><ellipse cx="330" cy="230" rx="310" ry="215" fill="color-mix(in srgb,{INFO} 10%,transparent)" stroke="{INFO}" stroke-width="2"/>{txt(330,48,"Արհեստական բանականություն (AI)",19,INFO,800)}{txt(330,70,"մեքենաներ, որոնք կատարում են «մտավոր» առաջադրանքներ",13,M,500)}</g>'
    g+=f'<g class="r2"><ellipse cx="330" cy="255" rx="240" ry="165" fill="color-mix(in srgb,{OK} 10%,transparent)" stroke="{OK}" stroke-width="2"/>{txt(330,118,"Մեքենայական ուսուցում (ML)",17,OK,800)}{txt(330,138,"սովորում է օրինակներից, ոչ թե կանոններից",13,M,500)}</g>'
    g+=f'<g class="r3"><ellipse cx="330" cy="280" rx="170" ry="115" fill="color-mix(in srgb,{WARN} 12%,transparent)" stroke="{WARN}" stroke-width="2"/>{txt(330,190,"Խորը ուսուցում (նեյրոցանցեր)",16,WARN,800)}</g>'
    g+=f'<g class="r4"><g class="pl"><ellipse cx="330" cy="300" rx="110" ry="68" fill="{A}"/>{txt(330,292,"LLM",24,"#fff",800)}{txt(330,316,"մեծ լեզվական մոդել",13,"#fff",600)}{txt(330,336,"Claude-ն այստեղ է ✦",13,"#fff",800)}</g></g>'
    return svg("0 0 660 460",g,st)

# 2. Training pipeline
def training():
    st=".fl{stroke-dasharray:6 8;animation:fl 1s linear infinite}@keyframes fl{to{stroke-dashoffset:-14}}.dt{animation:mv 3.2s linear infinite}@keyframes mv{0%{offset-distance:0%;opacity:0}10%{opacity:1}90%{opacity:1}100%{offset-distance:100%;opacity:0}}.sp{animation:sp 8s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}"
    boxes=[(20,"📚","Տեքստեր","գրքեր, կայքեր, կոդ"),(220,"⚙️","Ուսուցում","ամիսներ, հազարավոր չիպեր"),(420,"🧠","Մոդել","միլիարդավոր պարամետրեր"),(620,"🙋","Դաստիարակում","մարդիկ գնահատում են պատասխանները")]
    g=f'<path id="tp" d="M110 100 H710" fill="none"/><line x1="110" y1="100" x2="710" y2="100" stroke="{A}" stroke-width="3" class="fl"/>'
    for i,(x,ic,h,s) in enumerate(boxes):
        g+=f'<g>{rr(x,30,180,140,18)}<text x="{x+90}" y="88" font-size="40" text-anchor="middle">{ic}</text>{txt(x+90,124,h,17,T,800)}{txt(x+90,148,s,12.5,M,500)}</g>'
    for k in range(4): g+=f'<circle r="7" fill="{A}" class="dt" style="offset-path:path(\'M190 100 H640\');animation-delay:{k*.8}s"/>'
    g+=f'{rr(250,200,340,64,32,A,A)}{txt(420,239,"Արդյունք՝ օգնական, որի հետ կարելի է զրուցել",15,"#fff",700)}'
    g+=f'<path d="M710 170 Q720 232 590 232" fill="none" stroke="{A}" stroke-width="3" class="fl"/>'
    return svg("0 0 820 280",g,st)

# 3. Search engine vs LLM
def search_vs_llm():
    st=".ln{animation:ln 1.6s ease-in-out infinite alternate}.ln:nth-child(2){animation-delay:.3s}@keyframes ln{from{opacity:.25}to{opacity:1}}.wr{stroke-dasharray:300;stroke-dashoffset:300;animation:wr 3s ease forwards infinite}@keyframes wr{60%,100%{stroke-dashoffset:0}}"
    g=rr(10,10,380,300,20)+rr(410,10,380,300,20,"var(--accbg)",A)
    g+=txt(200,48,"🔎 Որոնողական համակարգ (Google)",17,T,800)+txt(600,48,"✦ Լեզվական մոդել (Claude)",17,A,800)
    for i in range(4):
        y=80+i*52; g+=f'<g class="ln" style="animation-delay:{i*.2}s">{rr(40,y,320,40,10,"var(--bg)")}<rect x="54" y="{y+10}" width="{180-i*20}" height="8" rx="4" fill="{INFO}"/><rect x="54" y="{y+24}" width="{240-i*15}" height="6" rx="3" fill="{L}"/></g>'
    g+=txt(200,298,"Տալիս է հղումներ — կարդում ես ինքդ",13.5,M,600)
    g+=rr(440,80,320,170,14,P)
    for i,w in enumerate([270,250,280,200,240]):
        g+=f'<line x1="460" y1="{108+i*28}" x2="{460+w}" y2="{108+i*28}" stroke="{A}" stroke-width="7" stroke-linecap="round" class="wr" style="animation-delay:{i*.35}s"/>'
    g+=txt(600,298,"Գրում է նոր պատասխան՝ քո հարցի համար",13.5,A,700)
    return svg("0 0 800 320",g,st)

# 4. Anthropic/Claude timeline
def timeline():
    ev=[("2021","Հիմնադրվեց Anthropic-ը","Սան Ֆրանցիսկո, ԱՄՆ"),("2023","Առաջին Claude-ը","հասանելի դարձավ մարդկանց"),("2024","Claude 3 ընտանիք","Haiku · Sonnet · Opus"),("2025","Claude 4 և գործակալներ","Claude Code, վեբ որոնում"),("2026","Claude 5 սերունդ","Opus/Sonnet/Haiku 5.5, Mythos")]
    st=".nd{animation:nd .6s cubic-bezier(.2,.8,.2,1) both}@keyframes nd{from{opacity:0;transform:translateY(20px)}}.ln{stroke-dasharray:760;stroke-dashoffset:760;animation:dr 2.4s ease forwards}@keyframes dr{to{stroke-dashoffset:0}}"
    g=f'<line x1="60" y1="120" x2="820" y2="120" stroke="{L}" stroke-width="6" stroke-linecap="round"/><line x1="60" y1="120" x2="820" y2="120" stroke="{A}" stroke-width="6" stroke-linecap="round" class="ln"/>'
    for i,(y,h,s) in enumerate(ev):
        x=80+i*180; up=i%2==0
        g+=f'<g class="nd" style="animation-delay:{.3+i*.4}s"><circle cx="{x}" cy="120" r="16" fill="{A}" stroke="var(--bg)" stroke-width="5"/>{txt(x,127,"✦",13,"#fff",800)}'
        ty=60 if up else 182
        g+=f'{txt(x,ty-22 if up else ty,y,20,A,800,extra="font-family=\'JetBrains Mono\'")}{txt(x,ty if up else ty+22,h,14,T,700)}{txt(x,(ty+18) if up else ty+40,s,12,M,500)}</g>'
    return svg("0 0 880 240",g,st)

# 5. Model tiers
def tiers():
    rows=[("Haiku","ամենաարագ և «թեթև»",95,45,"կարճ հարցեր, թարգմանություն"),("Sonnet","հավասարակշռված",70,75,"ամենօրյա աշխատանք (լավ սկիզբ)"),("Opus","ամենահզոր",45,95,"բարդ խնդիրներ, երկար աշխատանք")]
    st=".br{transform-origin:left;animation:br 1.2s cubic-bezier(.2,.8,.2,1) both}@keyframes br{from{transform:scaleX(0)}}"
    g=txt(250,30,"⚡ Արագություն",15,INFO,800)+txt(560,30,"🧠 «Խելք» / խորություն",15,A,800)
    for i,(n,d,sp,pw,u) in enumerate(rows):
        y=60+i*96
        g+=f'{rr(10,y,140,76,14,"var(--accbg)",A)}{txt(80,y+36,n,22,A,800)}{txt(80,y+58,d,11.5,M,600)}'
        g+=f'<rect x="170" y="{y+14}" width="170" height="20" rx="10" fill="{B}"/><rect class="br" style="animation-delay:{i*.2}s" x="170" y="{y+14}" width="{170*sp/100}" height="20" rx="10" fill="{INFO}"/>'
        g+=f'<rect x="420" y="{y+14}" width="280" height="20" rx="10" fill="{B}"/><rect class="br" style="animation-delay:{.3+i*.2}s" x="420" y="{y+14}" width="{280*pw/100}" height="20" rx="10" fill="{A}"/>'
        g+=txt(170,y+62,"→ "+u,13,T,600,"start")
    return svg("0 0 720 350",g,st)

# 6. Platforms
def platforms():
    st=".fl{animation:fl 3s ease-in-out infinite}.fl2{animation-delay:.5s}.fl3{animation-delay:1s}@keyframes fl{50%{transform:translateY(-8px)}}.sync{stroke-dasharray:5 7;animation:sy 1s linear infinite}@keyframes sy{to{stroke-dashoffset:-12}}"
    g=f'<path d="M150 210 Q400 300 650 210" fill="none" stroke="{A}" stroke-width="2.5" class="sync"/><path d="M180 200 L400 250 L620 200" fill="none" stroke="{L}" stroke-width="0"/>'
    g+=f'<g class="fl">{rr(40,40,220,150,12)}<rect x="40" y="40" width="220" height="24" rx="12" fill="{B}"/><circle cx="58" cy="52" r="4" fill="{BAD}"/><circle cx="72" cy="52" r="4" fill="{WARN}"/><circle cx="86" cy="52" r="4" fill="{OK}"/>{txt(170,57,"claude.ai",11,M,600)}{claude_star(150,120,28)}{txt(150,225,"🌐 Վեբ (բրաուզեր)",15,T,800)}{txt(150,244,"ցանկացած համակարգչից",12,M,500)}</g>'
    g+=f'<g class="fl fl2">{rr(300,30,200,140,10)}<rect x="290" y="170" width="220" height="14" rx="7" fill="{L}"/>{claude_star(400,100,30)}{txt(400,215,"💻 Desktop հավելված",15,T,800)}{txt(400,234,"Windows և macOS",12,M,500)}</g>'
    g+=f'<g class="fl fl3">{rr(590,30,110,180,20)}<rect x="625" y="40" width="40" height="6" rx="3" fill="{L}"/>{claude_star(645,115,24)}{txt(645,235,"📱 Հեռախոս",15,T,800)}{txt(645,254,"iOS և Android",12,M,500)}</g>'
    g+=txt(400,290,"Մեկ հաշիվ՝ բոլոր սարքերում · զրույցները համաժամեցվում են",14,A,700)
    return svg("0 0 760 305",g,st)

# 7. Signup flow
def signup():
    s=[("🌐","Բացիր","claude.ai"),("✉️","Մուտք","Google, Apple կամ email"),("📱","Հեռախոս","SMS կոդով հաստատում"),("👤","Անուն","ինչպես դիմել քեզ"),("💬","Պատրաստ է","գրիր առաջին հարցը")]
    st=".st{animation:st .5s both}@keyframes st{from{opacity:0;transform:scale(.7)}}.ar{stroke-dasharray:4 6;animation:a 1s linear infinite}@keyframes a{to{stroke-dashoffset:-10}}.go{animation:go 1.4s ease-in-out infinite}@keyframes go{50%{transform:scale(1.1)}}"
    g=""
    for i,(ic,h,d) in enumerate(s):
        x=20+i*160
        if i: g+=f'<line x1="{x-30}" y1="70" x2="{x}" y2="70" stroke="{A}" stroke-width="3" class="ar"/>'
        last=i==len(s)-1
        g+=f'<g class="st" style="animation-delay:{i*.35}s;transform-origin:{x+60}px 70px"><g class="{"go" if last else ""}" style="transform-origin:{x+60}px 70px">{rr(x,20,120,100,18,A if last else P,A if last else L)}<text x="{x+60}" y="72" font-size="34" text-anchor="middle">{ic}</text>{txt(x+60,104,h,15,"#fff" if last else T,800)}</g>{txt(x+60,145,d,11.5,M,600)}<circle cx="{x+108}" cy="26" r="12" fill="var(--bg)" stroke="{A}" stroke-width="2"/>{txt(x+108,31,str(i+1),12,A,800)}</g>'
    return svg("0 0 820 160",g,st)

# 8. context window
def context_window():
    st=".bk{animation:in .5s both}@keyframes in{from{opacity:0;transform:translateY(-30px)}}.sc{animation:sc 6s ease-in-out infinite alternate}@keyframes sc{to{transform:translateX(-120px)}}"
    g=rr(30,40,640,150,20,"var(--bg)")+txt(350,28,"Կոնտեքստի պատուհան = այն ամենը, ինչ Claude-ը «տեսնում է» հիմա",15,T,800)
    items=[("Հրահանգներ",INFO,90),("Քո ֆայլը 📄",WARN,170),("Հարց 1",A,70),("Պատասխան 1",OK,110),("Հարց 2",A,70),("Պատասխան 2",OK,90)]
    x=45
    for i,(n,c,w) in enumerate(items):
        g+=f'<g class="bk" style="animation-delay:{i*.3}s"><rect x="{x}" y="70" width="{w-6}" height="90" rx="10" fill="color-mix(in srgb,{c} 25%,transparent)" stroke="{c}" stroke-width="2"/>{txt(x+(w-6)/2,120,n,12.5,T,700)}</g>'; x+=w
    g+=f'<rect x="30" y="200" width="640" height="16" rx="8" fill="{B}"/><rect x="30" y="200" width="{(x-45)/625*640:.0f}" height="16" rx="8" fill="{A}"/>'
    g+=txt(350,240,"Երբ պատուհանը լցվում է, շատ երկար զրույցում հին մասերը կարող են «մոռացվել» → սկսիր նոր զրույց",13,M,600)
    return svg("0 0 700 255",g,st)

# 9. Prompt anatomy
def anatomy():
    parts=[("Դեր","Դու փորձառու ուսուցիչ ես։",INFO),("Առաջադրանք","Բացատրիր՝ ինչ է գնաճը,",A),("Կոնտեքստ","ես 1-ին կուրսի ուսանող եմ, տնտեսագիտություն չգիտեմ։",OK),("Ձևաչափ","5 կարճ կետով, պարզ հայերենով,",WARN),("Օրինակ","և բեր մեկ օրինակ Երևանի խանութից։","var(--bad)")]
    st=".pt{animation:pt .6s cubic-bezier(.2,.8,.2,1) both}@keyframes pt{from{opacity:0;transform:translateX(-30px)}}"
    g=""
    for i,(h,t,c) in enumerate(parts):
        y=14+i*62
        g+=f'<g class="pt" style="animation-delay:{i*.3}s"><rect x="10" y="{y}" width="150" height="48" rx="12" fill="{c}"/>{txt(85,y+30,h,16,"#fff",800)}<rect x="170" y="{y}" width="580" height="48" rx="12" fill="color-mix(in srgb,{c} 12%,transparent)" stroke="{c}" stroke-width="1.5"/>{txt(186,y+30,t,15,T,600,"start")}</g>'
    return svg("0 0 760 330",g,st)

# 10. iteration loop
def loop():
    st=".rot{transform-origin:300px 180px;animation:r 10s linear infinite}@keyframes r{to{transform:rotate(360deg)}}.nd{animation:p 2.5s ease-in-out infinite}@keyframes p{50%{opacity:.6}}"
    g=f'<circle cx="300" cy="180" r="120" fill="none" stroke="{L}" stroke-width="3"/><g class="rot"><circle cx="300" cy="60" r="9" fill="{A}"/><circle cx="420" cy="180" r="6" fill="{A}" opacity=".5"/></g>'
    nodes=[(300,60,"1. Հարցնում ես","✍️"),(420,180,"2. Claude-ը պատասխանում է","✦"),(300,300,"3. Ստուգում ես","🔍"),(180,180,"4. Ճշտում ես","🎯")]
    for i,(x,y,t,ic) in enumerate(nodes):
        g+=f'<g class="nd" style="animation-delay:{i*.6}s"><circle cx="{x}" cy="{y}" r="38" fill="{P}" stroke="{A}" stroke-width="3"/><text x="{x}" y="{y+10}" font-size="26" text-anchor="middle">{ic}</text></g>'
        ax={0:(x,y-50,"middle"),1:(x+50,y+5,"start"),2:(x,y+62,"middle"),3:(x-50,y+5,"end")}[i]
        g+=txt(ax[0],ax[1],t,14.5,T,800,ax[2])
    g+=txt(300,186,"կրկնիր",15,A,800)
    return svg("0 0 600 380",g,st)

# 11. file types orbit
def files_orbit():
    st=".orb{transform-origin:350px 170px;animation:o 30s linear infinite}.cn{animation:o 30s linear infinite reverse}@keyframes o{to{transform:rotate(360deg)}}"
    fl=[("PDF",BAD),("DOCX",INFO),("XLSX",OK),("CSV",OK),("TXT",M),("JPG",WARN),("PNG",WARN),("HTML",A),("EPUB","#8a5cc4"),("JSON",INFO)]
    g=f'<circle cx="350" cy="170" r="130" fill="none" stroke="{L}" stroke-dasharray="4 8" stroke-width="2"/>{claude_star(350,170,44)}<g class="orb">'
    for i,(n,c) in enumerate(fl):
        a=i*2*math.pi/len(fl); x=350+130*math.cos(a); y=170+130*math.sin(a)
        g+=f'<g style="transform-origin:{x:.0f}px {y:.0f}px" class="cn"><rect x="{x-30:.0f}" y="{y-20:.0f}" width="60" height="40" rx="9" fill="{c}"/>{txt(round(x),round(y+5),n,13,"#fff",800,extra="font-family=\'JetBrains Mono\'")}</g>'
    return svg("0 0 700 340",g+'</g>',st)

# 12. project structure
def project():
    st=".ch{animation:ch .5s both}@keyframes ch{from{opacity:0;transform:translateX(30px)}}.kn{animation:kn 3s ease-in-out infinite}@keyframes kn{50%{transform:translateY(-4px)}}"
    g=rr(10,10,760,310,22,"var(--accbg)",A)+txt(390,46,"📁 Նախագիծ «Կուրսային աշխատանք»",19,A,800)
    g+=rr(30,70,330,110,14)+txt(195,98,"📝 Հրահանգներ",16,T,800)+txt(195,124,"«Պատասխանիր հայերենով,",13,M,600)+txt(195,144,"ակադեմիական ոճով, աղբյուրներով»",13,M,600)
    g+=rr(30,195,330,110,14)+txt(195,222,"📚 Գիտելիքների բազա",16,T,800)
    for i,n in enumerate(["մեթոդիչկա.pdf","տվյալներ.xlsx","գլուխ1.docx"]):
        g+=f'<g class="kn" style="animation-delay:{i*.4}s">{rr(44+i*104,240,98,48,9,P)}{txt(93+i*104,269,n,11,T,700)}</g>'
    g+=txt(565,92,"💬 Զրույցներ նախագծում",16,T,800)
    for i,n in enumerate(["Ներածության պլան","Գլուխ 2-ի ստուգում","Եզրակացություն","Պրեզենտացիայի տեքստ"]):
        g+=f'<g class="ch" style="animation-delay:{i*.3}s">{rr(400,108+i*50,330,40,10,P)}{txt(420,133+i*50,"💬 "+n,13.5,T,600,"start")}</g>'
    g+=f'<path d="M360 150 C380 150 380 130 400 128" stroke="{A}" fill="none" stroke-width="2" stroke-dasharray="4 4"/><path d="M360 250 C385 250 380 240 400 228" stroke="{A}" fill="none" stroke-width="2" stroke-dasharray="4 4"/>'
    return svg("0 0 780 330",g,st)

# 13. artifacts split
def artifact():
    st=".bar{transform-origin:bottom;animation:b 1.4s cubic-bezier(.2,.8,.2,1) both infinite alternate}@keyframes b{from{transform:scaleY(.2)}}.ty{animation:ty 4s steps(28) infinite}@keyframes ty{from{width:0}to{width:300px}}"
    g=rr(10,10,780,300,18)+f'<line x1="340" y1="10" x2="340" y2="310" stroke="{L}" stroke-width="2"/>'
    g+=txt(175,40,"💬 Զրույց",15,M,800)+txt(565,40,"🖼 Artifact (կողային վահանակ)",15,A,800)
    g+=rr(110,60,210,46,14,A,A)+txt(215,88,"Սարքիր բյուջեի գրաֆիկ",13,"#fff",700)
    g+=rr(30,120,240,70,14,"var(--bg)")+txt(150,150,"Պատրաստ է։ Գրաֆիկը",13,T,600)+txt(150,170,"աջ կողմում է 👉",13,T,600)
    g+=rr(110,205,210,46,14,A,A)+txt(215,233,"Ավելացրու «Սնունդ»",13,"#fff",700)
    g+=rr(370,60,400,230,12,"var(--bg)")
    hs=[120,80,150,60,110,170]; cs=[A,INFO,OK,WARN,A,OK]
    for i,h in enumerate(hs):
        g+=f'<rect class="bar" style="animation-delay:{i*.15}s" x="{400+i*60}" y="{260-h}" width="40" height="{h}" rx="6" fill="{cs[i]}"/>'
    g+=f'<line x1="390" y1="262" x2="750" y2="262" stroke="{M}" stroke-width="2"/>'
    return svg("0 0 800 320",g,st)

# 14. memory
def memory():
    st=".m{animation:m 3s ease-in-out infinite}@keyframes m{50%{transform:translateY(-6px)}}.dl{stroke-dasharray:5 6;animation:d 1.2s linear infinite}@keyframes d{to{stroke-dashoffset:-11}}"
    g=""
    for i,(t,s) in enumerate([("Զրույց երեկ","«Ես սովորում եմ ՀԱՊՀ-ում»"),("Զրույց այսօր","«Գրիր իմ ռեզյումեն»")]):
        x=20+i*480
        g+=rr(x,40,260,110,16)+txt(x+130,74,"💬 "+t,15,T,800)+txt(x+130,104,s,13,M,600)
    g+=f'<g class="m">{rr(300,30,180,130,20,"var(--accbg)",A)}<text x="390" y="88" font-size="38" text-anchor="middle">🧠</text>{txt(390,120,"Հիշողություն",16,A,800)}{txt(390,142,"կարևոր փաստեր",12,M,600)}</g>'
    g+=f'<line x1="280" y1="95" x2="300" y2="95" stroke="{A}" stroke-width="3" class="dl"/><line x1="480" y1="95" x2="500" y2="95" stroke="{A}" stroke-width="3" class="dl"/>'
    g+=txt(390,195,"Միացված հիշողության դեպքում Claude-ը կարող է օգտագործել նախորդ զրույցներից ստացված համատեքստը",13,T,600)
    g+=txt(390,218,"Կարող ես դիտել, խմբագրել կամ անջատել Settings-ում · Incognito զրույցները չեն պահվում հիշողությունում",12.5,M,600)
    return svg("0 0 780 230",g,st)

# 15. web search flow
def search_flow():
    st=".s{animation:s .5s both}@keyframes s{from{opacity:0;transform:translateY(14px)}}.ar{stroke-dasharray:4 6;animation:a 1s linear infinite}@keyframes a{to{stroke-dashoffset:-10}}"
    st+=".mg{animation:mg 1.6s ease-in-out infinite;transform-origin:center}@keyframes mg{50%{transform:rotate(-15deg)}}"
    steps=[("❓","Հարց","«Ի՞նչ եղանակ է Գյումրիում»"),("🔎","Որոնում","Claude-ը որոնում է կայքերում"),("📄","Կարդում է","ընտրում է աղբյուրներ"),("✅","Պատասխան","հղումներով [1] [2]")]
    g=""
    for i,(ic,h,d) in enumerate(steps):
        x=15+i*195
        if i: g+=f'<line x1="{x-25}" y1="75" x2="{x}" y2="75" stroke="{A}" stroke-width="3" class="ar"/>'
        g+=f'<g class="s" style="animation-delay:{i*.4}s">{rr(x,20,165,110,16,"var(--accbg)" if i==3 else P,A if i==3 else L)}<text x="{x+82}" y="68" font-size="32" text-anchor="middle">{ic}</text>{txt(x+82,98,h,15,T,800)}{txt(x+82,118,d,11,M,600)}</g>'
    return svg("0 0 800 145",g,st)

# 16. hallucination: confidence vs truth
def hallucination():
    st=".bb{animation:bb 2s ease-in-out infinite}@keyframes bb{50%{transform:translateY(-5px)}}.cr{stroke-dasharray:120;stroke-dashoffset:120;animation:cr 1s .8s forwards}@keyframes cr{to{stroke-dashoffset:0}}"
    g=rr(10,10,360,250,18)+rr(390,10,360,250,18)
    g+=txt(190,46,"😎 Պատասխանը վստահ է հնչում…",15,T,800)+txt(570,46,"…բայց կարող է սխալ լինել",15,BAD,800)
    g+=f'<g class="bb">{rr(40,70,300,120,14,"var(--bg)")}{txt(190,108,"«Այդ գիրքը գրել է",14,T,600)}{txt(190,132,"Ա. Պետրոսյանը 1987-ին,",14,T,600)}{txt(190,156,"էջ 214»",14,T,600)}</g>'
    g+=txt(190,230,"Մոդելը կարող է «հորինել» փաստեր, թվեր, հղումներ",13,M,600)
    g+=f'<circle cx="570" cy="130" r="60" fill="color-mix(in srgb,{BAD} 12%,transparent)" stroke="{BAD}" stroke-width="3"/><path class="cr" d="M540 100 L600 160 M600 100 L540 160" stroke="{BAD}" stroke-width="8" stroke-linecap="round"/>'
    g+=txt(570,230,"Սա կոչվում է «հալյուցինացիա»",14,BAD,800)
    return svg("0 0 760 270",g,st)

# 17. trust traffic light
def traffic():
    rows=[(OK,"Կարելի է վստահել (ստուգելով)","բացատրություններ, գաղափարներ, տեքստի խմբագրում, թարգմանություն, ամփոփում"),(WARN,"Պարտադիր ստուգիր","թվեր, ամսաթվեր, անուններ, մեջբերումներ, աղբյուրներ, օրենքներ, գներ"),(BAD,"Մի՛ վստահիր միայն AI-ին","բժշկական, իրավական, ֆինանսական որոշումներ, քննության պատասխաններ առանց ստուգման")]
    st=".lt{animation:lt 3s infinite}.lt2{animation-delay:1s}.lt3{animation-delay:2s}@keyframes lt{0%,30%{opacity:1}40%,100%{opacity:.35}}"
    g=rr(20,15,90,270,30,"#222","#222")
    for i,(c,h,d) in enumerate(rows):
        y=60+i*90
        g+=f'<circle cx="65" cy="{y}" r="32" fill="{c}" class="lt lt{i+1}"/>{rr(135,y-38,620,76,14,"color-mix(in srgb,"+c+" 10%,transparent)",c)}{txt(155,y-8,h,16,T,800,"start")}{txt(155,y+18,d,12.5,M,600,"start")}'
    return svg("0 0 770 300",g,st)

# 18. voice wave
def voice():
    st="".join(f".w{i}{{animation:w 1.1s ease-in-out {i*.08:.2f}s infinite}}" for i in range(28))+"@keyframes w{50%{transform:scaleY(.25)}}"
    g=f'<circle cx="80" cy="90" r="55" fill="{A}"/><text x="80" y="106" font-size="46" text-anchor="middle">🎙️</text>'
    for i in range(28):
        h=20+abs(math.sin(i*.7))*90; x=170+i*20
        g+=f'<rect class="w{i}" style="transform-origin:{x+5}px 90px" x="{x}" y="{90-h/2:.0f}" width="10" height="{h:.0f}" rx="5" fill="{A if i%3 else INFO}"/>'
    g+=txt(400,175,"Խոսում ես → Claude-ը լսում, մտածում և պատասխանում է ձայնով",14,T,700)
    return svg("0 0 760 190",g,st)

# 19. plans bar chart
def plans_chart():
    data=[("Free",0,"$0"),("Pro",20,"$20"),("Max",100,"$100"),("Ultra",200,"$200")]
    st=".pb{transform-origin:bottom;animation:pb 1.2s cubic-bezier(.2,.8,.2,1) both}@keyframes pb{from{transform:scaleY(0)}}"
    g=f'<line x1="60" y1="250" x2="700" y2="250" stroke="{L}" stroke-width="2"/>'
    for i,(n,v,lab) in enumerate(data):
        x=100+i*150; h=max(6,v); c=[M,A,INFO,"#8a5cc4"][i]
        g+=f'<rect class="pb" style="animation-delay:{i*.2}s" x="{x}" y="{250-h}" width="90" height="{h}" rx="10" fill="{c}"/>{txt(x+45,240-h,lab,18,T,800,extra="font-family=\'JetBrains Mono\'")}{txt(x+45,276,n,16,T,800)}'
    g+=txt(380,30,"Անհատական պլաններ · ամսական գին (ԱՄՆ դոլար)",15,M,700)
    g+=txt(380,302,"Free-ն էլ բավարար է սովորելու և ամենօրյա հարցերի համար",13,A,700)
    return svg("0 0 760 315",g,st)

# 20. 5-hour window gauge
def limits():
    st=".nd{transform-origin:200px 170px;animation:nd 5s ease-in-out infinite alternate}@keyframes nd{from{transform:rotate(-80deg)}to{transform:rotate(70deg)}}.rf{animation:rf 5s linear infinite}@keyframes rf{to{transform:rotate(360deg)}}"
    g=f'<path d="M60 170 A140 140 0 0 1 340 170" fill="none" stroke="{B}" stroke-width="26" stroke-linecap="round"/><path d="M60 170 A140 140 0 0 1 200 30" fill="none" stroke="{OK}" stroke-width="26" stroke-linecap="round"/><path d="M200 30 A140 140 0 0 1 300 72" fill="none" stroke="{WARN}" stroke-width="26"/><path d="M300 72 A140 140 0 0 1 340 170" fill="none" stroke="{BAD}" stroke-width="26" stroke-linecap="round"/>'
    g+=f'<g class="nd"><line x1="200" y1="170" x2="200" y2="58" stroke="{T}" stroke-width="6" stroke-linecap="round"/></g><circle cx="200" cy="170" r="14" fill="{T}"/>'
    g+=txt(200,215,"Օգտագործման սահմանաչափ",16,T,800)
    g+=rr(400,40,330,170,18)+f'<g style="transform-origin:470px 100px" class="rf"><path d="M470 70 A30 30 0 1 1 440 100" fill="none" stroke="{A}" stroke-width="6" stroke-linecap="round"/><path d="M432 92 L440 104 L450 92" fill="{A}"/></g>'
    g+=txt(600,96,"Վերականգնվում է",15,T,800)+txt(600,118,"յուրաքանչյուր 5 ժամը մեկ",14,A,800)+txt(565,160,"+ կա շաբաթական սահմանաչափ",13,M,600)+txt(565,182,"երկար ֆայլերը «ծախսում» են ավելի շատ",12.5,M,600)
    return svg("0 0 760 230",g,st)

# 21. privacy toggles
def privacy():
    st=".tg{animation:tg 4s ease-in-out infinite}@keyframes tg{0%,45%{transform:translateX(0)}55%,100%{transform:translateX(30px)}}.bgt{animation:bgt 4s ease-in-out infinite}@keyframes bgt{0%,45%{fill:var(--line)}55%,100%{fill:var(--ok)}}.sh{animation:sh 3s ease-in-out infinite;transform-origin:110px 120px}@keyframes sh{50%{transform:scale(1.07)}}"
    g=f'<g class="sh"><path d="M110 30 L180 58 V120 C180 165 150 195 110 212 C70 195 40 165 40 120 V58 Z" fill="var(--accbg)" stroke="{A}" stroke-width="4"/><text x="110" y="140" font-size="52" text-anchor="middle">🔒</text></g>'
    rows=[("Help improve Claude","Թույլ տալ՝ իմ զրույցներով մարզել մոդելները"),("Incognito chat","Զրույց, որը չի պահվում պատմությունում"),("Memory","Հիշել ինձ զրույցից զրույց")]
    for i,(h,d) in enumerate(rows):
        y=34+i*66
        g+=f'{rr(230,y,520,56,12)}{txt(250,y+24,h,15,T,800,"start",extra="font-family=\'JetBrains Mono\'")}{txt(250,y+44,d,12.5,M,600,"start")}<rect class="bgt" style="animation-delay:{i*.7}s" x="670" y="{y+16}" width="60" height="26" rx="13" fill="{L}"/><circle class="tg" style="animation-delay:{i*.7}s" cx="684" cy="{y+29}" r="10" fill="#fff"/>'
    g+=txt(490,240,"Settings → Privacy · դու ես որոշում",14,A,800)
    return svg("0 0 760 250",g,st)

# 22. never share
def never_share():
    items=["🔑 Գաղտնաբառեր","💳 Քարտի համարներ","🪪 Անձնագրի տվյալներ","🏦 Բանկային կոդեր","📟 SMS կոդեր","🧾 Ուրիշի անձնական տվյալներ"]
    st=".ns{animation:ns .5s both}@keyframes ns{from{opacity:0;transform:scale(.8)}}.x{stroke-dasharray:60;stroke-dashoffset:60;animation:x .5s forwards}@keyframes x{to{stroke-dashoffset:0}}"
    g=txt(380,30,"Երբեք մի՛ ուղարկիր չաթին",17,BAD,800)
    for i,t in enumerate(items):
        x=20+(i%3)*250; y=50+(i//3)*80
        g+=f'<g class="ns" style="animation-delay:{i*.15}s;transform-origin:{x+110}px {y+30}px">{rr(x,y,230,62,14,"var(--badbg)",BAD)}{txt(x+100,y+38,t,15,T,700)}<path class="x" style="animation-delay:{.5+i*.15}s" d="M{x+196} {y+18} l20 26 M{x+216} {y+18} l-20 26" stroke="{BAD}" stroke-width="5" stroke-linecap="round"/></g>'
    return svg("0 0 770 220",g,st)

# 23. use cases grid w/ icons pulse
def usecases():
    it=[("🎓","Ուսում","բացատրություններ, թեստեր"),("✍️","Գրել","նամակ, էսսե, պոստ"),("🌍","Թարգմանել","հայ · ռուս · անգլ"),("📊","Տվյալներ","Excel, գրաֆիկներ"),("💻","Կոդ","ծրագրեր, կայքեր"),("💡","Գաղափարներ","բիզնես, նվերներ"),("📄","Ամփոփել","PDF, հոդվածներ"),("🗓","Պլանավորել","գրաֆիկ, ճամփորդություն")]
    st=".u{animation:u .5s both}@keyframes u{from{opacity:0;transform:translateY(20px)}}.ic{animation:ic 2.4s ease-in-out infinite}@keyframes ic{50%{transform:translateY(-5px)}}"
    g=""
    for i,(ic,h,d) in enumerate(it):
        x=10+(i%4)*190; y=10+(i//4)*140
        g+=f'<g class="u" style="animation-delay:{i*.1}s">{rr(x,y,175,125,18)}<text class="ic" style="animation-delay:{i*.2}s" x="{x+87}" y="{y+52}" font-size="36" text-anchor="middle">{ic}</text>{txt(x+87,y+84,h,16,T,800)}{txt(x+87,y+106,d,12,M,600)}</g>'
    return svg("0 0 770 290",g,st)

# 24. agent loop
def agent_loop():
    st=".rot{transform-origin:380px 160px;animation:r 6s linear infinite}@keyframes r{to{transform:rotate(360deg)}}"
    g=f'<circle cx="380" cy="160" r="110" fill="none" stroke="{L}" stroke-width="3" stroke-dasharray="6 8"/><g class="rot"><circle cx="380" cy="50" r="10" fill="{A}"/></g>{claude_star(380,160,40)}'
    nd=[(380,50,"🗺 Պլանավորում"),(490,160,"🛠 Գործողություն"),(380,270,"👀 Արդյունքի ստուգում"),(270,160,"🔁 Ուղղում")]
    for i,(x,y,t) in enumerate(nd):
        w=170; g+=f'{rr(x-w/2,y-20,w,40,20,P,A)}{txt(x,y+6,t,14,T,800)}'
    g+=rr(600,40,150,240,16,"var(--accbg)",A)+txt(675,70,"Գործիքներ",14,A,800)
    for i,t in enumerate(["📁 ֆայլեր","🌐 բրաուզեր","💻 տերմինալ","🔎 որոնում","📧 հավելվածներ"]): g+=txt(675,104+i*36,t,13.5,T,700)
    g+=rr(10,110,150,100,16)+txt(85,148,"👤 Դու տալիս ես",13.5,T,800)+txt(85,170,"նպատակ",13.5,T,800)+txt(85,192,"և վերահսկում",12,M,600)
    return svg("0 0 760 320",g,st)

# 25. chat vs agent
def chat_vs_agent():
    st=".cv{animation:cv .6s both}@keyframes cv{from{opacity:0}}"
    g=rr(10,10,370,200,18)+rr(400,10,370,200,18,"var(--accbg)",A)
    g+=txt(195,44,"💬 Զրույց (chat)",17,T,800)+txt(585,44,"🤖 Գործակալ (agent)",17,A,800)
    L1=["Մեկ հարց → մեկ պատասխան","Դու ես կատարում քայլերը","Ֆայլերը փոխում ես ինքդ","Լավ է՝ հարցերի, տեքստերի համար"]
    L2=["Նպատակ → բազմաթիվ քայլեր","Claude-ը ինքն է կատարում","Աշխատում է ֆայլերով, ծրագրերով","Լավ է՝ երկար առաջադրանքների համար"]
    for i in range(4):
        g+=f'<g class="cv" style="animation-delay:{i*.25}s">{txt(40,84+i*32,"• "+L1[i],14,T,600,"start")}{txt(430,84+i*32,"• "+L2[i],14,T,600,"start")}</g>'
    return svg("0 0 780 220",g,st)

# 26. hero art
def hero():
    st=".o1{transform-origin:200px 200px;animation:o 22s linear infinite}.o2{transform-origin:200px 200px;animation:o 34s linear infinite reverse}@keyframes o{to{transform:rotate(360deg)}}.cs{animation:cs 4s ease-in-out infinite;transform-origin:200px 200px}@keyframes cs{50%{transform:scale(1.08) rotate(8deg)}}.bub{animation:bu 3s ease-in-out infinite}@keyframes bu{50%{transform:translateY(-8px)}}"
    g=f'<circle cx="200" cy="200" r="170" fill="none" stroke="{A}" stroke-opacity=".25" stroke-width="2" stroke-dasharray="3 9"/><circle cx="200" cy="200" r="120" fill="none" stroke="{A}" stroke-opacity=".35" stroke-width="2"/>'
    g+=f'<g class="o1">'+"".join(f'<circle cx="{200+170*math.cos(a*math.pi/3):.0f}" cy="{200+170*math.sin(a*math.pi/3):.0f}" r="{7 if a%2 else 11}" fill="{A}" opacity=".8"/>' for a in range(6))+'</g>'
    g+='<g class="o2">'+"".join(f'<text x="{200+120*math.cos(a*math.pi/2):.0f}" y="{208+120*math.sin(a*math.pi/2):.0f}" font-size="26" text-anchor="middle">{e}</text>' for a,e in enumerate(["💬","📄","🌍","💡"]))+'</g>'
    g+=f'<circle cx="200" cy="200" r="72" fill="{A}"/>'+claude_star(200,200,46,"#fff","cs")
    g+=f'<g class="bub">{rr(250,40,130,44,22,P,A)}{txt(315,68,"Բարև 👋",16,T,800)}</g>'
    return svg("0 0 400 400",g,st)

# 27. how LLM "thinks": text → tokens → numbers → prediction
def tokens_flow():
    st=".f{animation:f .6s both}@keyframes f{from{opacity:0;transform:translateY(10px)}}.ar{stroke-dasharray:4 6;animation:a 1s linear infinite}@keyframes a{to{stroke-dashoffset:-10}}"
    cols=[("Տեքստ","«Բարև, ինչպե՞ս ես»",T),("Թոքեններ","Բար | և | , | ինչ | պե | ՞ս | ես",WARN),("Թվեր","8721 · 102 · 11 · 5530 · …",INFO),("Կանխատեսում","→ «Լավ եմ, շնորհակալ…»",A)]
    g=""
    for i,(h,s,c) in enumerate(cols):
        y=10+i*68
        if i: g+=f'<line x1="380" y1="{y-14}" x2="380" y2="{y}" stroke="{A}" stroke-width="3" class="ar"/>'
        g+=f'<g class="f" style="animation-delay:{i*.4}s"><rect x="40" y="{y}" width="160" height="50" rx="12" fill="{c}"/>{txt(120,y+31,h,15,"#fff" if c!=T else "var(--bg)",800)}{rr(210,y,520,50,12,P,c)}{txt(470,y+31,s,15,T,600)}</g>'
    return svg("0 0 760 285",g,st)
