# -*- coding: utf-8 -*-
# Lesson 10 (teacher's topic 11) — income & expenses. Theme: RUSSIAN CONSTRUCTIVISM / Bauhaus poster («Ծախսերի մեքենա»).
import os, math, random
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "hw", "constr"); os.makedirs(OUT, exist_ok=True)
W, H = 1600, 1000
PAPER, PAP2, RED, RED2, INK, OCH, GREY, BLUE = "#efe4cc", "#e4d6b6", "#d7261e", "#a8170f", "#161412", "#e8a13a", "#8c8274", "#1f4e79"
STYLE = """<style>
.spin{transform-box:fill-box;transform-origin:center;animation:sp 24s linear infinite}.spin.r{animation-direction:reverse;animation-duration:16s}.spin.f{animation-duration:9s}
@keyframes sp{to{transform:rotate(360deg)}}
.ray{transform-box:view-box;animation:rp 7s ease-in-out infinite alternate}@keyframes rp{from{opacity:.55}to{opacity:1}}
.slide{animation:sl 9s linear infinite}@keyframes sl{from{transform:translateX(0)}to{transform:translateX(220px)}}
.bob{animation:bb 5s ease-in-out infinite alternate}@keyframes bb{to{transform:translateY(-14px)}}
.smk{animation:sm 6s ease-out infinite;opacity:0}@keyframes sm{0%{opacity:0;transform:translate(0,0) scale(.5)}25%{opacity:.85}100%{opacity:0;transform:translate(60px,-160px) scale(1.9)}}
.blink{animation:bl 2.4s steps(2) infinite}@keyframes bl{50%{opacity:.25}}
.tilt{transform-box:fill-box;transform-origin:50% 0;animation:tl 6s ease-in-out infinite alternate}@keyframes tl{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}
.dash{stroke-dasharray:18 14;animation:da 3s linear infinite}@keyframes da{to{stroke-dashoffset:-64}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""
DEFS = f'''<defs>
<filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0.09 0 0 0 0 0.08 0 0 0 0 0.07 0 0 0 .16 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
<pattern id="ht" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="7" cy="7" r="3.2" fill="{INK}"/></pattern>
<pattern id="htr" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="6" cy="6" r="2.6" fill="{RED}"/></pattern>
<pattern id="hts" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="5" cy="5" r="1.6" fill="{INK}" opacity=".55"/></pattern>
<pattern id="lin" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="5" height="12" fill="{INK}"/></pattern>
<radialGradient id="vig" cx="50%" cy="45%" r="75%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3a2a12" stop-opacity=".35"/></radialGradient>
</defs>'''
def svg(body, bg=PAPER, w=W, h=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{STYLE}{DEFS}<rect width="{w}" height="{h}" fill="{bg}"/>{body}'
            f'<rect width="{w}" height="{h}" fill="url(#vig)"/><rect width="{w}" height="{h}" fill="{bg}" filter="url(#gr)" opacity=".9"/></svg>')
def gear(cx, cy, r, teeth=12, col=INK, hole=PAPER, cls="spin", tw=None):
    tw = tw or r * 0.22; pts = []
    for i in range(teeth * 2):
        a = math.pi * 2 * i / (teeth * 2); rr = r + (tw if i % 2 == 0 else 0)
        a1 = a - math.pi / (teeth * 2) * .55; a2 = a + math.pi / (teeth * 2) * .55
        pts += [(cx + rr * math.cos(a1), cy + rr * math.sin(a1)), (cx + rr * math.cos(a2), cy + rr * math.sin(a2))]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    spokes = "".join(f'<rect x="{cx-r*.09:.1f}" y="{cy-r*.78:.1f}" width="{r*.18:.1f}" height="{r*1.56:.1f}" fill="{col}" transform="rotate({k*60} {cx} {cy})"/>' for k in range(3))
    return (f'<g class="{cls}"><path d="{d}" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="{r*.8:.1f}" fill="{hole}"/>{spokes}'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.3:.1f}" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="{r*.12:.1f}" fill="{hole}"/></g>')
def rays(cx, cy, n, r0, r1, col, a0=0, a1=360, w=0.5):
    out = ""
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / n); b = math.radians(a0 + (a1 - a0) * (i + w) / n)
        out += f'<path d="M{cx+r0*math.cos(a):.0f} {cy+r0*math.sin(a):.0f} L{cx+r1*math.cos(a):.0f} {cy+r1*math.sin(a):.0f} L{cx+r1*math.cos(b):.0f} {cy+r1*math.sin(b):.0f} L{cx+r0*math.cos(b):.0f} {cy+r0*math.sin(b):.0f}Z" fill="{col}"/>'
    return f'<g class="ray">{out}</g>'
def factory(x, base, s=1, col=INK, win=OCH, stacks=3, smoke=True):
    g = f'<g transform="translate({x},{base}) scale({s})">'
    for i in range(stacks):
        sx = 40 + i * 120; hh = 260 + (i % 2) * 90
        g += f'<rect x="{sx}" y="{-hh-180}" width="44" height="{hh}" fill="{col}"/><rect x="{sx-6}" y="{-hh-190}" width="56" height="16" fill="{RED}"/>'
        if smoke:
            for k in range(3): g += f'<circle class="smk" cx="{sx+22}" cy="{-hh-210}" r="{26+k*6}" fill="{GREY}" style="animation-delay:{i*1.1+k*2}s"/>'
    # saw roof
    g += f'<path d="M0 0 V-180 L80 -260 V-180 L160 -260 V-180 L240 -260 V-180 L320 -260 V-180 L400 -260 V-180 L480 -260 V0Z" fill="{col}"/>'
    for i in range(6):
        g += f'<path d="M{8+i*80} -188 L{72+i*80} -248 V-188Z" fill="{win}" opacity=".9"/>'
    for i in range(5): g += f'<rect class="blink" style="animation-delay:{i*.37}s" x="{30+i*90}" y="-130" width="48" height="70" fill="{win}"/>'
    return g + '</g>'
def coin(x, y, r, col=OCH, txt="֏"):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="{r*.08:.1f}"/><circle cx="{x}" cy="{y}" r="{r*.78:.1f}" fill="none" stroke="{INK}" stroke-width="{r*.04:.1f}"/>'
            f'<text x="{x}" y="{y+r*.34:.1f}" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="{r:.0f}" fill="{INK}">{txt}</text></g>')
def figure(x, base, s=1, col=INK, arm=-40):
    # geometric worker figure (constructivist, faceless)
    return (f'<g transform="translate({x},{base}) scale({s})"><circle cx="0" cy="-330" r="34" fill="{col}"/><path d="M-46 -290 H46 L60 -140 H-60Z" fill="{col}"/>'
            f'<path d="M-34 -140 L-50 0 H-14 L0 -110 L14 0 H50 L34 -140Z" fill="{col}"/><rect x="40" y="-292" width="26" height="150" fill="{col}" transform="rotate({arm} 52 -286)"/>'
            f'<rect x="-66" y="-292" width="26" height="140" fill="{col}" transform="rotate(14 -52 -286)"/></g>')
def wedge(x1, y1, x2, y2, x3, y3, col=RED): return f'<path d="M{x1} {y1} L{x2} {y2} L{x3} {y3}Z" fill="{col}"/>'
def tower(x, base, w, h, col=INK):
    g = f'<g><rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{col}"/>'
    for i in range(int(h / 70)):
        g += f'<path d="M{x} {base-h+i*70} L{x+w} {base-h+i*70+70} M{x+w} {base-h+i*70} L{x} {base-h+i*70+70}" stroke="{PAPER}" stroke-width="4" opacity=".55"/>'
    return g + '</g>'

def a00():  # hero: factory + red wedge + rays + gears
    b = rays(1250, 230, 22, 120, 1400, PAP2, -200, 160, .5)
    b += wedge(0, 1000, 1600, 260, 1600, 1000, RED)
    b += f'<circle cx="1250" cy="230" r="190" fill="{RED}"/><circle cx="1250" cy="230" r="150" fill="url(#ht)" opacity=".25"/>'
    b += factory(560, 860, 1.25)
    b += gear(1250, 230, 105, 14, INK, RED, "spin") + gear(1080, 420, 62, 10, INK, PAPER, "spin r f")
    b += f'<rect x="-40" y="860" width="1700" height="40" fill="{INK}"/><rect x="0" y="900" width="1600" height="100" fill="url(#lin)" opacity=".85"/>'
    b += f'<g class="slide">{"".join(coin(-200+i*230, 830, 34) for i in range(9))}</g>'
    b += f'<rect x="80" y="120" width="26" height="520" fill="{INK}"/><rect x="130" y="120" width="10" height="520" fill="{RED}"/>'
    return svg(b)
def a01():  # gears: fixed vs variable
    b = f'<rect x="0" y="0" width="760" height="1000" fill="{INK}"/>' + rays(380, 500, 18, 90, 900, "#2a2622", 0, 360, .5)
    b += gear(380, 500, 230, 18, RED, INK, "spin") + gear(860, 330, 150, 12, INK, PAPER, "spin r") + gear(1180, 620, 210, 16, OCH, PAPER, "spin")
    b += gear(1450, 260, 90, 10, INK, PAPER, "spin r f")
    b += f'<rect x="760" y="880" width="840" height="120" fill="url(#ht)" opacity=".35"/>'
    return svg(b)
def a02():  # megaphone + rays (analysis announcement)
    b = rays(420, 520, 16, 160, 1600, RED, -50, 50, .5)
    b += f'<path d="M260 440 L700 250 L700 790 L260 600Z" fill="{INK}"/><rect x="170" y="440" width="100" height="160" fill="{INK}"/><rect x="200" y="600" width="44" height="160" fill="{INK}" transform="rotate(8 222 600)"/>'
    b += f'<ellipse cx="700" cy="520" rx="60" ry="270" fill="{OCH}" stroke="{INK}" stroke-width="12"/>'
    for i, t in enumerate(["%", "֏", "Δ"]): b += f'<text class="bob" style="animation-delay:{i*.8}s" x="{960+i*190}" y="{460+((i%2)*110)}" font-family="Arial Black,Arial" font-weight="900" font-size="{150-i*14}" fill="{INK}">{t}</text>'
    b += f'<circle cx="1380" cy="820" r="120" fill="url(#htr)"/>'
    return svg(b)
def a03():  # conveyor of boxes at increasing levels (production levels)
    b = f'<rect x="0" y="0" width="1600" height="1000" fill="{PAPER}"/>'
    for i in range(6):
        h = 90 + i * 110; x = 120 + i * 230
        b += f'<rect x="{x}" y="{860-h}" width="160" height="{h}" fill="{INK if i%2 else RED}"/><text x="{x+80}" y="{840-h}" text-anchor="middle" font-family="Arial Black,Arial" font-size="40" fill="{INK}">{i*100}</text>'
        for k in range(int(h / 60)): b += f'<rect x="{x+20}" y="{860-h+20+k*60}" width="120" height="36" fill="{OCH if i%2 else PAPER}" opacity=".85"/>'
    b += f'<path d="M80 760 L1520 180" stroke="{INK}" stroke-width="14"/><path class="dash" d="M80 620 L1520 620" stroke="{RED2}" stroke-width="10" fill="none"/>'
    b += f'<rect x="0" y="860" width="1600" height="140" fill="{INK}"/><g class="slide">{"".join(f"<rect x={chr(34)}{-300+i*120}{chr(34)} y={chr(34)}880{chr(34)} width={chr(34)}70{chr(34)} height={chr(34)}40{chr(34)} fill={chr(34)}{OCH}{chr(34)}/>" for i in range(18))}</g>'
    return svg(b)
def a04():  # scales: two methods
    b = rays(800, 260, 24, 60, 1300, PAP2, 0, 360, .5) + f'<circle cx="800" cy="260" r="70" fill="{RED}"/>'
    b += f'<rect x="780" y="260" width="40" height="560" fill="{INK}"/><path d="M640 860 H960 L900 800 H700Z" fill="{INK}"/>'
    b += f'<g class="tilt" style="transform-origin:800px 280px"><rect x="300" y="268" width="1000" height="24" fill="{INK}"/>'
    for x, col in ((360, RED), (1240, OCH)):
        b += f'<path d="M{x} 292 L{x-120} 560 M{x} 292 L{x+120} 560" stroke="{INK}" stroke-width="6"/><path d="M{x-170} 560 H{x+170} L{x+120} 620 H{x-120}Z" fill="{col}"/>'
        b += coin(x - 50, 520, 40) + coin(x + 40, 520, 40) + coin(x, 470, 40)
    b += '</g>'
    b += f'<rect x="0" y="880" width="1600" height="120" fill="url(#ht)" opacity=".4"/>'
    return svg(b)
def a05():  # CVP: crossing lines with BEP target
    b = f'<rect width="1600" height="1000" fill="{INK}"/>' + f'<path d="M0 1000 L1600 120 L1600 1000Z" fill="#221f1c"/>'
    b += f'<path d="M100 520 L1500 140" stroke="{PAPER}" stroke-width="22"/><path d="M100 900 L1500 60" stroke="{RED}" stroke-width="30"/><path class="dash" d="M100 520 L1500 520" stroke="{OCH}" stroke-width="10" fill="none"/>'
    cx, cy = 680, 362
    for r, c in ((150, RED), (110, PAPER), (70, RED), (32, PAPER)): b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="16"/>'
    b += rays(cx, cy, 12, 180, 260, OCH, 0, 360, .25)
    b += f'<path d="M100 900 L{cx} {cy} L100 520Z" fill="url(#htr)" opacity=".5"/><path d="M{cx} {cy} L1500 60 L1500 140Z" fill="{OCH}" opacity=".35"/>'
    return svg(b, INK)
def a06():  # marching geometric workers + banner diagonal
    b = wedge(0, 0, 1600, 0, 0, 620, RED) + rays(1500, 900, 14, 100, 1400, PAP2, 180, 280, .5)
    for i in range(5): b += figure(260 + i * 260, 920, 1.05 - i * .04, INK, -60 + i * 8)
    b += f'<rect x="-20" y="920" width="1640" height="80" fill="{INK}"/><path d="M0 330 L1600 90" stroke="{INK}" stroke-width="70"/>'
    return svg(b)
def a07():  # towers + crane (growth / scale effect)
    b = rays(1300, 1000, 20, 80, 1500, PAP2, 180, 360, .5) + f'<circle cx="1300" cy="1000" r="260" fill="{RED}"/>'
    for i, (h, w) in enumerate([(380, 120), (520, 140), (660, 120), (780, 150)]): b += tower(160 + i * 210, 960, w, h, INK if i != 2 else RED2)
    b += f'<rect x="1000" y="160" width="40" height="800" fill="{INK}"/><rect x="560" y="160" width="900" height="34" fill="{INK}"/><path d="M1020 100 L1040 160 H1000Z" fill="{INK}"/>'
    b += f'<g class="bob"><path d="M700 194 V420" stroke="{INK}" stroke-width="6"/><rect x="650" y="420" width="100" height="70" fill="{OCH}" stroke="{INK}" stroke-width="6"/></g>'
    b += f'<rect x="0" y="960" width="1600" height="40" fill="{INK}"/>'
    return svg(b)
def a08():  # conclusion: big circle + wedge + check
    b = rays(800, 500, 30, 300, 1300, PAP2, 0, 360, .5) + f'<circle cx="800" cy="500" r="300" fill="{RED}"/><circle cx="800" cy="500" r="300" fill="url(#ht)" opacity=".18"/>'
    b += f'<path d="M640 510 L760 630 L990 380" stroke="{PAPER}" stroke-width="64" fill="none" stroke-linecap="square"/>'
    b += wedge(0, 1000, 600, 700, 0, 600, INK) + wedge(1600, 0, 1100, 200, 1600, 420, INK)
    return svg(b)
def a09():  # ledger + stamp
    b = f'<rect width="1600" height="1000" fill="{PAP2}"/><g transform="rotate(-6 800 500)"><rect x="300" y="140" width="1000" height="720" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
    for i in range(12): b += f'<line x1="340" x2="1260" y1="{220+i*52}" y2="{220+i*52}" stroke="{INK}" stroke-width="2" opacity=".35"/><rect x="340" y="{196+i*52}" width="{random.Random(i).randint(200,600)}" height="14" fill="{INK}" opacity=".7"/>'
    b += f'<line x1="900" x2="900" y1="170" y2="840" stroke="{RED}" stroke-width="4"/></g>'
    b += f'<g transform="rotate(14 1220 720)"><circle cx="1220" cy="720" r="160" fill="none" stroke="{RED}" stroke-width="16" filter="url(#rough)"/><circle cx="1220" cy="720" r="122" fill="none" stroke="{RED}" stroke-width="6" filter="url(#rough)"/>'
    b += f'<text x="1220" y="745" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="72" fill="{RED}" filter="url(#rough)">H/R</text></g>'
    return svg(b, PAP2)
ARTS = [a00, a01, a02, a03, a04, a05, a06, a07, a08, a09]
def build():
    for i, f in enumerate(ARTS):
        s = f(); open(os.path.join(OUT, f"{i:02d}.svg"), "w").write(s)
        # light thumbnail: strip grain filter & animations
        t = s.replace('filter="url(#gr)" opacity=".9"', 'opacity="0"').replace(STYLE, "")
        open(os.path.join(OUT, f"{i:02d}_s.svg"), "w").write(t)
    print("art ok", len(ARTS))
if __name__ == "__main__": build()
