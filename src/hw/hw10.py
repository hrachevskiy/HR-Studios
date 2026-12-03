# -*- coding: utf-8 -*-
# Lesson 10 (teacher's topic 11) — income & expenses. Theme: CONSTRUCTIVISM («Ծախսերի մեքենա»).
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
import hwpage as H
import hwpage2 as P
from hwpage import E, n, table, SITE
XL = "Tema11_Ekamutner_Caxser_Hrachya_Aslanyan.xlsx"
ART = "../../assets/hw/constr"
PAPER, PAP2, RED, RED2, INK, OCH, GREY = "#efe4cc", "#e4d6b6", "#d7261e", "#a8170f", "#161412", "#e8a13a", "#8c8274"
ARM = "ԱԲԳԴԵԶԷԸԹԺ"
CSS = r"""
body{background:#efe4cc;color:#161412;font-family:'Noto Sans Armenian',system-ui,sans-serif;font-size:17px;line-height:1.55}
.cn{font-family:'Noto Sans Armenian';font-stretch:62.5%;font-weight:900;letter-spacing:-.01em;text-transform:uppercase}
.num,.kpi b,td,th{font-family:'Oswald','Noto Sans Armenian',sans-serif;font-variant-numeric:tabular-nums}
.topbar{background:#161412;color:#efe4cc}.topbar a{color:#efe4cc}.topbar a.b{border:2px solid #efe4cc}.topbar a.b.x{background:#d7261e;border-color:#d7261e}
.w10{max-width:1240px;margin:0 auto;padding:0 28px}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:1;opacity:.35;background-image:radial-gradient(rgba(22,20,18,.18) 1px,transparent 1.3px);background-size:6px 6px;mix-blend-mode:multiply}
/* curtain */
.cur{background:#161412}.cur .wg{position:absolute;inset:0;background:#d7261e;clip-path:polygon(0 100%,100% 0,100% 100%);animation:wg 1.3s cubic-bezier(.7,0,.2,1) both}
@keyframes wg{from{clip-path:polygon(0 100%,0 100%,0 100%)}}
.cur .ct{position:relative;text-align:center;color:#efe4cc}.cur .ct b{display:block;font-size:clamp(60px,12vw,170px);line-height:.85;animation:cz .9s cubic-bezier(.3,1.5,.5,1) .3s both}
.cur .ct small{font:700 14px 'Oswald';letter-spacing:.5em}@keyframes cz{from{transform:scale(3) rotate(-12deg);opacity:0}}
/* hero */
.hero{min-height:100vh;background:#efe4cc;color:#161412;align-items:center}
.hero .bgart{position:absolute;inset:0}.hero .bgart{left:30%}.hero .bgart img{width:100%;height:100%;object-fit:cover;object-position:60% 50%}
.hero::after{content:"";position:absolute;inset:0;z-index:2;background:linear-gradient(90deg,#efe4cc 0,#efe4cc 30%,rgba(239,228,204,.6) 40%,rgba(239,228,204,0) 52%)}
.hero .inner{padding:110px 0 80px}
.kick{display:inline-block;font:700 14px 'Oswald';letter-spacing:.32em;background:#161412;color:#efe4cc;padding:7px 14px;transform:rotate(-2deg)}
.hero h1{margin:22px 0 18px;line-height:.9;font-size:clamp(42px,6vw,96px);max-width:70%}.hero h1 .ln>span{background:#efe4cc;padding:0 .1em;box-decoration-break:clone}
.hero h1 .ln{display:block;overflow:hidden}.hero h1 .ln>span{display:inline-block;transform:translateY(110%) rotate(6deg);transition:transform 1s cubic-bezier(.2,.8,.2,1)}
body.ready .hero h1 .ln>span{transform:none}.hero h1 .ln:nth-child(2)>span{transition-delay:.12s}.hero h1 .ln:nth-child(3)>span{transition-delay:.24s}
.hero h1 em{font-style:normal;color:#efe4cc;background:#d7261e;padding:0 .12em;box-shadow:10px 10px 0 #161412}
.hero .lead{max-width:600px;font-size:19px}
.seals{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}.seals a{display:flex;align-items:center;gap:10px;text-decoration:none;color:#161412;font:700 14px 'Noto Sans Armenian';border:3px solid #161412;padding:8px 14px 8px 8px;background:#efe4cc;transition:transform .2s,box-shadow .2s}
.seals a i{font:900 16px 'Oswald';font-style:normal;background:#161412;color:#efe4cc;width:30px;height:30px;display:grid;place-items:center}
.seals a:hover{transform:translate(-4px,-4px);box-shadow:6px 6px 0 #d7261e}.seals a.x{background:#d7261e;color:#efe4cc;border-color:#d7261e}.seals a.x i{background:#efe4cc;color:#d7261e}
.diag{position:absolute;right:-4%;bottom:12%;z-index:3;transform:rotate(-14deg);background:#161412;color:#efe4cc;font:900 22px 'Oswald';letter-spacing:.3em;padding:12px 60px}
/* kpis */
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border:4px solid #161412;background:#efe4cc;position:relative;z-index:5;margin-top:-70px;box-shadow:14px 14px 0 #d7261e}
.kpi{padding:22px 22px;border-right:4px solid #161412;position:relative}.kpi:last-child{border-right:0}.kpi:nth-child(2){background:#161412;color:#efe4cc}
.kpi small{font:700 13px 'Noto Sans Armenian';letter-spacing:.06em;text-transform:uppercase;opacity:.8}.kpi b{display:block;font-size:clamp(34px,4.2vw,60px);line-height:1;margin:8px 0 4px;color:#d7261e;font-weight:700}
.kpi em{font-style:normal;font-size:13.5px;opacity:.8}
/* section heads */
.sec10{padding:100px 0 40px;position:relative;z-index:2}
.sh{display:grid;grid-template-columns:auto 1fr;gap:26px;align-items:end;margin-bottom:34px}
.sh .bn{width:120px;height:120px;background:#d7261e;color:#efe4cc;display:grid;place-items:center;font:900 76px 'Noto Sans Armenian';font-stretch:62.5%;clip-path:polygon(0 0,100% 0,100% 72%,72% 100%,0 100%);transform:rotate(-4deg)}
.sh h2{margin:0;font-size:clamp(38px,5.4vw,78px);line-height:.9}.sh p{margin:12px 0 0;max-width:820px;font-size:18px}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:26px}.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.mt{margin-top:26px}
.pn{background:#efe4cc;border:3px solid #161412;padding:22px 24px;position:relative;box-shadow:8px 8px 0 #161412;transition:transform .25s,box-shadow .25s}
.pn:hover{transform:translate(-3px,-3px);box-shadow:12px 12px 0 #d7261e}
.pn h3{margin:0 0 14px;font:900 25px 'Noto Sans Armenian';font-stretch:62.5%;text-transform:uppercase;display:flex;justify-content:space-between;gap:14px;align-items:baseline;border-bottom:3px solid #161412;padding-bottom:8px}
.pn h3 small{font:600 13px 'Noto Sans Armenian';text-transform:none;opacity:.65}
.pn.dk{background:#161412;color:#efe4cc;box-shadow:8px 8px 0 #d7261e}.pn.dk h3{border-color:#efe4cc}
.pn.rd{background:#d7261e;color:#efe4cc}.pn.rd h3{border-color:#efe4cc}
.pn p{margin:0 0 10px}
/* tables */
.tw{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:16px}
th{background:#161412;color:#efe4cc;font-weight:500;letter-spacing:.06em;padding:10px 10px;text-align:right;font-size:13.5px;text-transform:uppercase}th:first-child{text-align:left}
td{padding:10px;border-bottom:2px solid rgba(22,20,18,.18);text-align:right;font-size:17px}td:first-child{text-align:left;font-family:'Noto Sans Armenian';font-weight:600}
tbody tr:hover td{background:rgba(215,38,30,.08)}tr.tot td{border-top:3px solid #161412;font-weight:700;color:#d7261e}
.pn.dk td{border-color:rgba(239,228,204,.2)}.pn.dk th{background:#d7261e}
.up{color:#1d7a3e}.dn{color:#d7261e}
/* formula banner */
.fx{display:flex;flex-wrap:wrap;gap:.25em;align-items:baseline;font:900 clamp(44px,6.4vw,96px) 'Noto Sans Armenian';font-stretch:62.5%;line-height:1}
.fx span{display:inline-block;opacity:0;transform:translateY(40px) rotate(-6deg);transition:all .7s cubic-bezier(.3,1.4,.5,1);transition-delay:calc(var(--k)*.09s)}
.fx.in span{opacity:1;transform:none}.fx .r{color:#d7261e}.fx .o{color:#e8a13a}.fx .b{background:#161412;color:#efe4cc;padding:0 .14em}
/* charts */
svg.ch{width:100%;height:auto;display:block;overflow:visible}svg.ch text{font-family:'Oswald','Noto Sans Armenian';fill:#161412}
.pn.dk svg.ch text{fill:#efe4cc}
.grow{transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(0);transition:transform 1.1s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--k)*.08s)}
.grx{transform-box:fill-box;transform-origin:0 50%;transform:scaleX(0);transition:transform 1.1s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--k)*.08s)}
svg.ch.play .grow,svg.ch.play .grx{transform:none}
.ln{stroke-dasharray:3000;stroke-dashoffset:3000;transition:stroke-dashoffset 2s cubic-bezier(.4,.1,.2,1) .3s}svg.ch.play .ln{stroke-dashoffset:0}
.pop{opacity:0;transition:opacity .5s 1.4s}svg.ch.play .pop{opacity:1}
.leg{display:flex;gap:18px;flex-wrap:wrap;font-size:14px;margin-top:10px}.leg i{display:inline-block;width:16px;height:16px;margin-right:6px;vertical-align:-3px;border:2px solid #161412}
/* machine (interactive) */
.mach{display:grid;grid-template-columns:.9fr 1.1fr;gap:26px;align-items:center}
.ctrl{display:flex;align-items:center;gap:16px;margin:16px 0 4px}.ctrl label{font:900 22px 'Noto Sans Armenian';font-stretch:62.5%;text-transform:uppercase;white-space:nowrap}
.ctrl output{font:700 44px 'Oswald';color:#d7261e;min-width:110px;text-align:right}
input[type=range]{-webkit-appearance:none;appearance:none;flex:1;height:14px;background:#161412;outline:none;cursor:pointer;clip-path:polygon(0 30%,100% 0,100% 100%,0 70%)}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:34px;height:34px;background:#d7261e;border:4px solid #161412;transform:rotate(45deg)}
input[type=range]::-moz-range-thumb{width:28px;height:28px;background:#d7261e;border:4px solid #161412;border-radius:0}
.dial{display:grid;grid-template-columns:1fr 1fr;gap:0;border:3px solid #161412}.dial div{padding:14px 16px;border-right:3px solid #161412;border-bottom:3px solid #161412}.dial div:nth-child(2n){border-right:0}
.dial div:nth-last-child(-n+2){border-bottom:0}.dial b{display:block;font:700 36px 'Oswald';line-height:1.05}.dial small{font-size:13px;opacity:.75}
.dial .hl{background:#d7261e;color:#efe4cc}.dial .dk{background:#161412;color:#efe4cc}
/* chapter */
.chap{color:#efe4cc;height:80vh}.chap .chi{inset:-12% 0}.chap::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(22,20,18,.1),rgba(22,20,18,.55))}
.chc{z-index:3}.chn{font-family:'Oswald';font-weight:700;color:#efe4cc;text-shadow:8px 8px 0 #d7261e}.chc h2{font:900 clamp(40px,6vw,86px) 'Noto Sans Armenian';font-stretch:62.5%;text-transform:uppercase;background:#161412;display:inline-block;padding:4px 18px;transform:rotate(-3deg)}
.chc p{font-size:19px;background:#d7261e;display:inline-block;padding:4px 14px}
/* strip */
.strip{background:#161412;color:#efe4cc;overflow:hidden;padding:16px 0;transform:rotate(-2deg) scale(1.04);margin:40px 0;position:relative;z-index:3}
.strip .t{display:flex;gap:40px;width:max-content;animation:mq 30s linear infinite;font:900 34px 'Noto Sans Armenian';font-stretch:62.5%;text-transform:uppercase;white-space:nowrap}
.strip .t span:nth-child(odd){color:#d7261e}
/* conclusions */
.man{counter-reset:m;display:grid;gap:14px}.man p{margin:0;display:grid;grid-template-columns:64px 1fr;gap:18px;align-items:start;font-size:18px;padding:16px 18px;background:#efe4cc;border:3px solid #161412}
.man p::before{counter-increment:m;content:counter(m,decimal-leading-zero);font:700 34px/1 'Oswald';color:#efe4cc;background:#d7261e;padding:10px 6px;text-align:center}
.man p:nth-child(even){background:#161412;color:#efe4cc;border-color:#161412}
/* gallery */
.posters{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}.posters figure{margin:0;border:3px solid #161412;background:#161412;transition:transform .3s}.posters figure:hover{transform:rotate(-2deg) scale(1.04);z-index:2}
.posters img{width:100%;display:block;aspect-ratio:16/10;object-fit:cover}.posters figcaption{color:#efe4cc;font:700 13px 'Noto Sans Armenian';padding:8px 10px;display:flex;justify-content:space-between}
.posters figcaption i{font-style:normal;color:#d7261e}
.mq{background:#161412}.mqt img{border:3px solid #efe4cc;border-radius:0}
.foot10{background:#161412;color:#efe4cc;text-align:center;padding:40px 20px;font:600 13px 'Oswald';letter-spacing:.3em;position:relative;z-index:2}
.foot10 b{display:inline-block;background:#d7261e;font:900 30px 'Noto Sans Armenian';font-stretch:62.5%;padding:6px 16px;margin-bottom:10px;letter-spacing:0}
.deckbtn{display:inline-flex;gap:10px;align-items:center;margin-top:18px;text-decoration:none;font:900 22px 'Noto Sans Armenian';font-stretch:62.5%;text-transform:uppercase;background:#161412;color:#efe4cc;padding:14px 22px;box-shadow:8px 8px 0 #d7261e;transition:transform .2s}
.deckbtn:hover{transform:translate(-3px,-3px)}
@media (max-width:900px){.hero .bgart{left:0}.hero h1{max-width:100%}.kpis{grid-template-columns:1fr 1fr}.kpi:nth-child(2){border-right:0}.kpi{border-bottom:4px solid #161412}.g2,.g3,.mach{grid-template-columns:1fr}.posters{grid-template-columns:1fr 1fr}.diag{display:none}
 .hero::after{background:rgba(239,228,204,.86)}.sh{grid-template-columns:1fr}.sh .bn{width:80px;height:80px;font-size:50px}}
"""
def sh(i, t, s=""): return f'<div class="sh rv"><div class="bn">{ARM[i]}</div><div><h2 class="cn">{E(t)}</h2>{f"<p>{s}</p>" if s else ""}</div></div>'
def pn(t, s, body, cls=""): return f'<div class="pn rv {cls}"><h3>{E(t)}<small>{E(s)}</small></h3>{body}</div>'
def fx(parts): return '<div class="fx rv">' + "".join(f'<span class="{c}" style="--k:{k}">{E(t)}</span>' for k, (t, c) in enumerate(parts)) + "</div>"

# ---------- data ----------
FC, VCU = 12500, 19; Q = [0, 100, 200, 300, 400, 500]
P_, VC2, FC2 = 280, 170, 32000; BEP = FC2 / (P_ - VC2)

# ---------- charts ----------
def struct_bars(rows, cols):
    # rows: (label, [(value, colour)...], total)  -> 100% stacked horizontal bars
    w, h = 640, 60 + 90 * len(rows); g = ""
    for i, (lab, parts, tot) in enumerate(rows):
        y = 30 + i * 90; x = 150
        g += f'<text x="0" y="{y+34}" font-size="22" font-weight="700">{E(lab)}</text>'
        for k, (v, c) in enumerate(parts):
            ww = v / tot * 470
            g += f'<rect class="grx" style="--k:{i*2+k}" x="{x:.1f}" y="{y}" width="{ww:.1f}" height="52" fill="{c}" stroke="{INK}" stroke-width="3"/>'
            if ww > 60: g += f'<text class="pop" x="{x+ww/2:.1f}" y="{y+34}" text-anchor="middle" font-size="19" fill="{PAPER if c in (INK,RED) else INK}" style="fill:{PAPER if c in (INK,RED) else INK}">{v/tot*100:.2f}%</text>'
            x += ww
        g += f'<text class="pop" x="{x+8:.1f}" y="{y+34}" font-size="20" font-weight="700">{n(tot)}</text>'
    return f'<svg class="ch" viewBox="0 0 {w} {h}">{g}</svg>'
def levels_chart():
    w, h, L, B, T = 640, 400, 60, 350, 20; mx = 24000; Y = lambda v: B - v / mx * (B - T); bw = 60; g = ""
    for v in range(0, mx + 1, 6000): g += f'<line x1="{L}" x2="{w}" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="{INK}" stroke-opacity=".15"/><text x="{L-8}" y="{Y(v)+5:.0f}" text-anchor="end" font-size="15">{v//1000}k</text>'
    pts = []
    for i, q in enumerate(Q):
        x = L + 30 + i * 95
        g += f'<rect class="grow" style="--k:{i}" x="{x}" y="{Y(FC):.0f}" width="{bw}" height="{B-Y(FC):.0f}" fill="{INK}"/>'
        g += f'<rect class="grow" style="--k:{i+3}" x="{x}" y="{Y(FC+VCU*q):.0f}" width="{bw}" height="{Y(FC)-Y(FC+VCU*q):.0f}" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
        g += f'<text class="pop" x="{x+bw/2}" y="{Y(FC+VCU*q)-10:.0f}" text-anchor="middle" font-size="17" font-weight="700">{n(FC+VCU*q)}</text><text x="{x+bw/2}" y="{B+24}" text-anchor="middle" font-size="17">{q}</text>'
        if q: pts.append((x + bw / 2, B - (FC / q) / 140 * (B - T)))
    g += f'<polyline class="ln" points="{" ".join(f"{a:.0f},{b:.0f}" for a,b in pts)}" fill="none" stroke="{OCH}" stroke-width="7"/>'
    g += "".join(f'<rect class="pop" x="{a-9:.0f}" y="{b-9:.0f}" width="18" height="18" fill="{OCH}" stroke="{INK}" stroke-width="3" transform="rotate(45 {a:.0f} {b:.0f})"/>' for a, b in pts)
    return f'<svg class="ch" viewBox="0 0 {w} {h+20}">{g}</svg>'
def waterfall(steps, mx, h=330, unit=""):
    w, L, B, T = 620, 20, h - 50, 20; Y = lambda v: B - v / mx * (B - T); bw = 86; g = ""; run = 0
    for i, (lab, kind, v) in enumerate(steps):
        x = L + i * 120
        if kind == "tot": y0, y1, c = Y(v), B, INK; run = v
        else: a, b = run, run + v; y0, y1 = Y(max(a, b)), Y(min(a, b)); c = RED if v < 0 else OCH; run = b
        g += f'<rect class="grow" style="--k:{i}" x="{x}" y="{y0:.0f}" width="{bw}" height="{max(3,y1-y0):.0f}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
        g += f'<text class="pop" x="{x+bw/2}" y="{y0-10:.0f}" text-anchor="middle" font-size="18" font-weight="700">{n(v, 0, kind!="tot")}{unit}</text><text x="{x+bw/2}" y="{B+24}" text-anchor="middle" font-size="15">{E(lab)}</text>'
        if i < len(steps) - 1: g += f'<line x1="{x+bw}" x2="{x+120}" y1="{Y(run):.0f}" y2="{Y(run):.0f}" stroke="{INK}" stroke-dasharray="5 4"/>'
    return f'<svg class="ch" viewBox="0 0 {w} {h}">{g}</svg>'
def scen_chart():
    w, h, L, B, T = 620, 320, 50, 270, 20; mx = 5000; Y = lambda v: B - v / mx * (B - T); g = ""
    for i, p in enumerate([4000, 4500, 5000, 5500]):
        ab = 4500 * (15 - 14) + (p * 4 - 20000); mc = 4500 * 5 - 20000; x = L + 20 + i * 140
        g += f'<rect class="grow" style="--k:{i}" x="{x}" y="{Y(ab):.0f}" width="50" height="{B-Y(ab):.0f}" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
        g += f'<rect class="grow" style="--k:{i+1}" x="{x+54}" y="{Y(mc):.0f}" width="50" height="{B-Y(mc):.0f}" fill="{INK}"/>'
        g += f'<text class="pop" x="{x+25}" y="{Y(ab)-8:.0f}" text-anchor="middle" font-size="16" font-weight="700">{n(ab)}</text><text class="pop" x="{x+79}" y="{Y(mc)-8:.0f}" text-anchor="middle" font-size="16">{n(mc)}</text>'
        g += f'<text x="{x+52}" y="{B+24}" text-anchor="middle" font-size="16">{n(p)}</text>'
    return f'<svg class="ch" viewBox="0 0 {w} {h}">{g}</svg>'

def build_hw10():
    t91 = table(["Եկամուտներ", "Նախորդ", "%", "Հաշվետու", "%", "Շեղում", "Δ %"], [
        ["Գործառնական", n(15300), "95.63", n(16100), "95.27", '<span class="up">+800</span>', '<span class="dn">−0.36</span>'],
        ["Ոչ գործառնական", n(700), "4.37", n(800), "4.73", '<span class="up">+100</span>', '<span class="up">+0.36</span>'],
        ["Արտասովոր", "–", "–", "–", "–", "–", "–"], ["<b>Ընդամենը</b>", "<b>16,000</b>", "100", "<b>16,900</b>", "100", "<b>+900</b>", "–"]])
    t92 = table(["Ծախսեր", "Նախորդ", "%", "Հաշվետու", "%", "Շեղում", "Δ %"], [
        ["Գործառնական", n(14300), "93.10", n(14685), "91.78", '<span class="dn">+385</span>', "−1.32"],
        ["Ոչ գործառնական", n(900), "5.86", n(1090), "6.81", '<span class="dn">+190</span>', "+0.95"],
        ["Արտասովոր", "–", "–", "–", "–", "–", "–"], ["Շահութահարկ", n(160), "1.04", n(225), "1.41", '<span class="dn">+65</span>', "+0.37"],
        ["<b>Ընդամենը</b>", "<b>15,360</b>", "100", "<b>16,000</b>", "100", "<b>+640</b>", "–"]])
    sb1 = struct_bars([("Նախորդ", [(15300, INK), (700, RED)], 16000), ("Հաշվետու", [(16100, INK), (800, RED)], 16900)], 2)
    sb2 = struct_bars([("Նախորդ", [(14300, INK), (900, RED), (160, OCH)], 15360), ("Հաշվետու", [(14685, INK), (1090, RED), (225, OCH)], 16000)], 3)
    lv = table(["Քանակ", "Հաստատուն", "ՓԾ / միավ.", "ՀԾ / միավ.", "Փոփոխուն", "Ընդհանուր"],
               [[str(q), n(FC), str(VCU), (n(FC / q, 2) if q else "–"), n(VCU * q), f"<b>{n(FC+VCU*q)}</b>"] for q in Q])
    ab = table(["Ներառման մեթոդ", "Քանակ", "Գին", "Գումար"], [["Հասույթ", "4,500", "15", "67,500"], ["Ինքնարժեք (լրիվ)", "4,500", "14", "−63,000"], ["Համախառն շահույթ", "", "", "4,500"],
               ["Չներառված վերադիր", "4,500", "4", "−2,000"], ['<b>Շահույթ</b>', "", "", '<b>2,500</b>']])
    mc = table(["Սահմանային մեթոդ", "Քանակ", "Գին", "Գումար"], [["Հասույթ", "4,500", "15", "67,500"], ["Փոփոխուն ինքնարժեք", "4,500", "10", "−45,000"], ["Սահմանային շահույթ", "", "", "22,500"],
               ["Հաստատուն վերադիր", "", "", "−20,000"], ['<b>Շահույթ</b>', "", "", '<b>2,500</b>']])
    cvpt = table(["Քանակ", "Հաստատուն", "Փոփոխուն", "Ընդհանուր", "Հասույթ", "Շահույթ"],
                 [[str(q), n(FC2), n(q * VC2), n(FC2 + q * VC2), n(q * P_), f'<b class="{"up" if q*(P_-VC2)-FC2>=0 else "dn"}">{n(q*(P_-VC2)-FC2,0,True)}</b>'] for q in range(0, 800, 100)])
    fr = waterfall([("Հասույթ", "tot", 84000), ("Փոփոխ.", "neg", -51000), ("ՍՇ", "tot", 33000), ("Հաստատ.", "neg", -32000), ("Շահույթ", "tot", 1000)], 90000)
    mwa = waterfall([("Հասույթ", "tot", 67500), ("Ինքն.", "neg", -63000), ("Համախ.", "tot", 4500), ("Վերադիր", "neg", -2000), ("Շահույթ", "tot", 2500)], 72000)
    mwm = waterfall([("Հասույթ", "tot", 67500), ("Փոփոխ.", "neg", -45000), ("ՍՇ", "tot", 22500), ("Հաստատ.", "neg", -20000), ("Շահույթ", "tot", 2500)], 72000)
    kp = [("Հաստատուն ծախսեր", 12500, 0, "", "ամսական · Տնային 1"), ("BEP · քանակ", BEP, 1, "", "միավոր · 32,000 ÷ 110"), ("Շահույթ · 2 մեթոդ", 2500, 0, "", "absorption = marginal"), ("Անվտ. պաշար", 3.03, 2, "%", "300 միավորի դեպքում")]
    kps = "".join(f'<div class="kpi rv" style="--i:{i}"><small>{E(l)}</small><b data-count="{v}" data-d="{d}" data-suf="{s}">{n(v,d)}{s}</b><em>{E(e)}</em></div>' for i, (l, v, d, s, e) in enumerate(kp))
    caps = ["Ծախսերի գործարան", "Հաստատուն և փոփոխուն", "Վերլուծության բարձրախոս", "Արտադրության մակարդակներ", "Երկու մեթոդի կշեռք", "CVP խաչմերուկ", "Աշխատանքային ուժ", "Մասշտաբի էֆեկտ", "Եզրակացություն", "Մատյան և կնիք"]
    gal = "".join(f'<figure><a href="{ART}/{k:02d}.svg" data-lb><img src="{ART}/{k:02d}_s.svg" alt="{E(c)}" loading="lazy"></a><figcaption>{E(c)}<i>{k+1:02d}</i></figcaption></figure>' for k, c in enumerate(caps))
    mq = "".join(f'<img src="{ART}/{k:02d}_s.svg" alt="" loading="lazy">' for k in range(10))
    chap = lambda k, num, t, s: (f'<section class="chap"><div class="chi" data-par="0.22" style="background-image:url(\'{ART}/{k:02d}.svg\')"></div>'
                                 f'<div class="chc rv"><span class="chn">{E(num)}</span><h2>{E(t)}</h2><br><p>{E(s)}</p></div></section>')
    words = ["Եկամուտ", "−", "Ծախս", "=", "Արդյունք", "★", "Հծ + Փտծ × Ք", "★", "BEP = 290.9", "★", "Direct costing", "★"]
    strip = '<div class="strip"><div class="t">' + "".join(f"<span>{E(w)}</span>" for w in words * 3) + "</div></div>"
    concl = [
        "Եկամուտներն աճել են 900 հազ. դրամով (+5.6%), ծախսերը՝ 640-ով (+4.2%)․ եկամուտներն աճում են ավելի արագ, ուստի ֆինանսական արդյունքը բարելավվել է։ Գործառնական եկամուտների կշիռը նվազել է 0.36 կետով։",
        "Տնային 1․ հաստատուն ծախսերը 12 500 են (վարձույթ 5 000 + մաշվածություն 3 500 + մշտական աշխատավարձ 4 000), մեկ միավորի փոփոխունը՝ 19։ Ընդհանուր ծախսերը 0 → 500 միավորի դեպքում աճում են 12 500 → 22 000։",
        "Մասշտաբի էֆեկտ․ մեկ միավորի հաստատուն ծախսը 125-ից իջնում է 25 դրամի, լրիվ ինքնարժեքը 500 միավորի դեպքում 44 դրամ է։",
        "Երկու մեթոդով էլ շահույթը 2 500 է, քանի որ արտադրվածը = վաճառվածին։ Տարբերությունը առաջանում է միայն պաշարի փոփոխության դեպքում՝ (արտադրված − վաճառված) × 4։",
        "CVP․ սահմանային շահույթը 110 դրամ է (39.29%), ծախսածածկման կետը՝ 290.9 միավոր կամ 81 455 դրամ։ 300 միավորի դեպքում շահույթը 1 000 է, անվտանգության պաշարը՝ ընդամենը 3.03%։",
        "Առաջարկ․ ավելացնել վաճառքը, իջեցնել 170 դրամ փոփոխուն ծախսը կամ 32 000 հաստատուն ծախսերը. օրինակ՝ փոփոխունի 10 դրամ նվազումը BEP-ը կիջեցնի 266.7 միավորի։"]
    body = H.topbar(XL, "lesson-10.html", "Դաս 10") + f"""
<div class="cur"><div class="wg"></div><div class="ct"><b class="cn">Ծախս</b><small>ԹԵՄԱ 11 · ԴԱՍ 10 · ՀՐԱՉՅԱ ԱՍԼԱՆՅԱՆ</small></div></div>
<section class="hero"><div class="bgart"><img src="{ART}/00.svg" alt=""></div><div class="diag">ԾԱԽՍԵՐԻ ՄԵՔԵՆԱ</div>
<div class="inner w10"><span class="kick fade-up">Դաս 10 · Թեմա 11 · 03.12.2026 · Օ. Ա. Գալստյան</span>
<h1 class="cn"><span class="ln"><span>Եկամուտների</span></span><span class="ln"><span>և <em>ծախսերի</em></span></span><span class="ln"><span>վերլուծություն</span></span></h1>
<p class="lead fade-up">Ֆինանսական արդյունքը մեքենա է․ եկամուտները շարժում են այն, ծախսերը՝ արգելակում։ Ապամոնտաժում ենք մեքենան՝ կազմ, կառուցվածք, հաստատուն և փոփոխուն ծախսեր, երկու հաշվառման մեթոդ և ծախսածածկման կետ։</p>
<nav class="seals fade-up"><a href="#a1"><i>Ա</i>Կազմ</a><a href="#a2"><i>Բ</i>Մակարդակներ</a><a href="#a3"><i>Գ</i>Մեթոդներ</a><a href="#a4"><i>Դ</i>CVP</a><a href="#a5"><i>Ե</i>Եզրակացություն</a><a class="x" href="../../files/{XL}" download><i>⬇</i>Excel</a></nav>
<a class="deckbtn fade-up" href="../../t11/index.html">▶ Ներկայացման ռեժիմ · 14 սլայդ</a></div><div class="scue"></div></section>
<div class="w10" id="excel"><div class="kpis">{kps}</div></div>
<section class="sec10" id="a1"><div class="w10">{sh(0, "Կազմ և կառուցվածք", "Եկամուտը ավելացնում է սեփական կապիտալը, ծախսը՝ նվազեցնում («Հաշվապահական հաշվառման մասին» ՀՀ օրենք, 26.12.2002)։ Վերլուծությունը՝ հորիզոնական և ուղղահայաց մեթոդներով (աղ. 9.1, 9.2)։")}
{fx([("Եկամուտ", ""), ("−", "r"), ("Ծախս", "r"), ("=", ""), ("Արդյունք", "b")])}
<div class="g2 mt">{pn("Աղյուսակ 9.1 · եկամուտներ", "հազ. դր.", t91 + sb1 + '<div class="leg"><span><i style="background:#161412"></i>Գործառնական</span><span><i style="background:#d7261e"></i>Ոչ գործառնական</span></div>')}
{pn("Աղյուսակ 9.2 · ծախսեր", "հազ. դր.", t92 + sb2 + '<div class="leg"><span><i style="background:#161412"></i>Գործառնական</span><span><i style="background:#d7261e"></i>Ոչ գործառնական</span><span><i style="background:#e8a13a"></i>Շահութահարկ</span></div>')}</div>
<div class="g3 mt">{pn("Եկամուտներ", "4 տեսակ", "<p>① Գործառնական (հասույթ + այլ)<br>② Ոչ գործառնական<br>③ Արտասովոր<br>④ Նախորդ տարիների</p>", "dk")}
{pn("Ծախսեր", "5 տեսակ", "<p>① Գործառնական (ինքնարժեք, իրացման, վարչական, այլ)<br>② Ոչ գործառնական<br>③ Արտասովոր<br>④ Նախորդ տարիների<br>⑤ Շահութահարկ</p>")}
{pn("Արդյունք", "նախորդ → հաշվետու", '<p style="font:700 64px Oswald;line-height:1;margin:6px 0">640 → 900</p><p>Եկամուտներն աճել են ավելի արագ (+5.6%), քան ծախսերը (+4.2%)։</p>', "rd")}</div>
<div class="g2 mt">{pn("Ուղղակի և անուղղակի", "ըստ ինքնարժեքում ներառման", "<p><b>Ուղղակի</b>՝ անմիջապես վերագրվում են արտադրատեսակին (ուղղակի նյութական ծախսումներ)։ <b>Անուղղակի</b>՝ հավաքվում են ծախսերի կենտրոններում և բաշխվում գործակիցներով (մեքենա-ժամ, ուղղակի աշխատավարձ)։</p><p><b>Պատվերին</b> վերագրում՝ պատվերային, <b>գործընթացին</b>՝ հոսքային արտադրություն։</p>")}
{pn("Եվրոպական ընդդեմ անգլոամերիկյան", "direct costing", table(["Եվրոպական", "Անգլոամերիկյան"], [["Հասույթ", "Հասույթ"], ["− Ինքնարժեք", "− Փոփոխուն ծախսեր"], ["= Համախառն շահույթ", "= Սահմանային շահույթ"], ["− Իրացման, վարչական", "− Հաստատուն ծախսեր"], ["= Իրացումից շահույթ", "= Իրացումից շահույթ"]]), "dk")}</div></div></section>
{strip}
{chap(1, "Բ", "Հաստատուն և փոփոխուն", "Ծ = Հծ + Փտծ × Ք")}
<section class="sec10" id="a2"><div class="w10">{sh(1, "Տնային 1 · Արտադրության մակարդակներ", "Գործարանի վարձույթ 5 000, մաշվածություն 3 500, մշտական աշխատավարձ 4 000 → <b>ՀԾ = 12 500</b>։ Հումք 10 + աշխատուժ 5 + կոմունալ 4 → <b>ՓԾմ = 19</b>։")}
{fx([("Ծ", ""), ("=", ""), ("12 500", "b"), ("+", ""), ("19", "r"), ("×", ""), ("Ք", "o")])}
<div class="mach mt rv"><div class="pn dk"><h3>Մեքենայի վահանակ<small>քաշեք լծակը</small></h3>
<div class="ctrl"><label for="q1">Ք =</label><input id="q1" type="range" min="0" max="500" step="10" value="300"><output id="q1v">300</output></div>
<div class="dial" style="border-color:#efe4cc"><div><small>Հաստատուն</small><b>12,500</b></div><div class="hl"><small>Փոփոխուն</small><b id="q1vc">5,700</b></div><div><small>Ընդհանուր</small><b id="q1tc">18,200</b></div><div><small>ՀԾ / միավոր</small><b id="q1af">41.67</b></div></div></div>
{pn("Ծախսերը՝ ըստ քանակի", "սև՝ հաստատուն · կարմիր՝ փոփոխուն · դեղին՝ ՀԾ/միավ.", levels_chart())}</div>
<div class="mt">{pn("Լրացված աղյուսակ", "Excel · Ձևանմուշ · Տնային", lv)}</div></div></section>
{chap(4, "Գ", "Երկու մեթոդ", "Absorption ընդդեմ marginal costing")}
<section class="sec10" id="a3"><div class="w10">{sh(2, "Խնդիր · Շահույթը երկու մեթոդով", "Գին 15, ուղղակի նյութ 4, աշխատավարձ 3, փոփոխուն վերադիր 3, հաստատուն վերադիր 20 000 ամսական՝ 5 000 միավորի բազայով (4 դր./միավ.)։ Արտադրվել և վաճառվել է 4 500։")}
<div class="g2">{pn("Վերադիր ծախսերի ներառում", "լրիվ ինքնարժեք 14", ab + mwa)}{pn("Սահմանային ծախսեր", "փոփոխուն ինքնարժեք 10", mc + mwm, "dk")}</div>
<div class="g2 mt">{pn("Ինչու են հավասար", "ստուգում", "<p>Ներառված վերադիր՝ 4 500 × 4 = 18 000, փաստացի՝ 20 000 → <b>2 000 չներառված</b> է և նվազեցնում է շահույթը։ Արտադրվածը = վաճառվածին, պաշար չի մնում, ուստի երկու մեթոդն էլ տալիս են <b>2 500</b>։</p><p style='font:700 26px Oswald'>Տարբերություն = (արտադր. − վաճառք) × 4</p>", "rd")}
{pn("Սցենարներ", "վաճառք՝ 4 500 · կարմիր՝ ներառման, սև՝ սահմանային", scen_chart())}</div></div></section>
{strip}
{chap(5, "Դ", "CVP", "Ինքնարժեք – ծավալ – շահույթ")}
<section class="sec10" id="a4"><div class="w10">{sh(3, "Ծախսածածկման կետ", "Գին 280, հաստատուն ծախսեր 32 000, միավորի փոփոխուն ծախս 170 → սահմանային շահույթ 110 (39.29%)։")}
{fx([("BEP", ""), ("=", ""), ("32 000", "b"), ("÷", ""), ("110", "r"), ("=", ""), ("290.9", "o")])}
<div class="mach mt rv"><div class="pn dk"><h3>CVP վահանակ<small>քաշեք լծակը</small></h3>
<div class="ctrl"><label for="q2">Ք =</label><input id="q2" type="range" min="0" max="700" step="10" value="300"><output id="q2v">300</output></div>
<div class="dial" style="border-color:#efe4cc"><div><small>Հասույթ</small><b id="q2r">84,000</b></div><div><small>Ընդհանուր ծախսեր</small><b id="q2c">83,000</b></div><div class="hl"><small>Շահույթ (վնաս)</small><b id="q2p">1,000</b></div><div><small>Անվտանգության պաշար</small><b id="q2m">3.03%</b></div></div></div>
<div class="pn"><h3>CVP գրաֆիկ<small>BEP 290.9 միավ. · 81,455 դր.</small></h3><svg class="ch" id="cvp" viewBox="0 0 640 400"></svg></div></div>
<div class="g2 mt">{pn("Ֆինանսական արդյունք · 300 միավոր", "դր.", fr, "dk")}{pn("Եկամուտների և ծախսերի աղյուսակ", "0–700 միավոր", cvpt)}</div></div></section>
{chap(8, "Ե", "Եզրակացություն", "Մեքենան աշխատում է, բայց պաշարը փոքր է")}
<section class="sec10" id="a5"><div class="w10">{sh(4, "Մանիֆեստ", "Վեց եզրահանգում՝ երեք առաջադրանքից։")}
<div class="man rv">{"".join(f"<p>{E(c)}</p>" for c in concl)}</div></div></section>
<div class="mq"><div class="mqt">{mq}{mq}</div></div>
<section class="sec10" style="padding-bottom:70px"><div class="w10">{sh(5, "Պաստառներ", "Բոլոր նկարազարդումները ստեղծված են կոդով՝ կոնստրուկտիվիստական պաստառի ոճով, հատուկ այս աշխատանքի համար։ Սեղմեք՝ մեծացնելու համար։")}<div class="posters">{gal}</div></div></section>
<div class="foot10"><b>H/R STUDIOS</b><br>ՀՐԱՉՅԱ ԱՍԼԱՆՅԱՆ · ԻՏ-447 · EXCEL՝ 260 ԲԱՆԱՁԵՎ · 0 ՍԽԱԼ</div>
<script>(function(){{const f=v=>(v<0?'−':'')+Math.abs(v).toLocaleString('en-US',{{maximumFractionDigits:2}});
const q1=document.getElementById('q1'),q2=document.getElementById('q2');
function a(){{const q=+q1.value;q1v.textContent=q;q1vc.textContent=f(19*q);q1tc.textContent=f(12500+19*q);q1af.textContent=q?f(+(12500/q).toFixed(2)):'–'}}
const P=280,FC=32000,V=170,BEP=FC/(P-V),svg=document.getElementById('cvp');
function b(){{const q=+q2.value;q2v.textContent=q;const pr=q*(P-V)-FC;q2r.textContent=f(q*P);q2c.textContent=f(FC+q*V);q2p.textContent=f(pr);q2p.parentElement.style.background=pr<0?'#d7261e':'#1d7a3e';q2m.textContent=q?f(+((q-BEP)/q*100).toFixed(2))+'%':'–';
 const X=x=>60+x/700*560,Y=y=>360-y/200000*340;let g='';
 for(let y=0;y<=200000;y+=50000)g+=`<line x1="60" x2="620" y1="${{Y(y)}}" y2="${{Y(y)}}" stroke="#161412" stroke-opacity=".15"/><text x="52" y="${{Y(y)+5}}" text-anchor="end" font-size="14">${{y/1000}}k</text>`;
 for(let x=0;x<=700;x+=100)g+=`<text x="${{X(x)}}" y="384" text-anchor="middle" font-size="14">${{x}}</text>`;
 g+=`<polygon points="${{X(0)}},${{Y(FC)}} ${{X(BEP)}},${{Y(BEP*P)}} ${{X(0)}},${{Y(0)}}" fill="#d7261e" opacity=".25"/><polygon points="${{X(BEP)}},${{Y(BEP*P)}} ${{X(700)}},${{Y(700*P)}} ${{X(700)}},${{Y(FC+700*V)}}" fill="#e8a13a" opacity=".45"/>`;
 g+=`<line x1="${{X(0)}}" y1="${{Y(FC)}}" x2="${{X(700)}}" y2="${{Y(FC)}}" stroke="#161412" stroke-width="3" stroke-dasharray="10 6"/><line x1="${{X(0)}}" y1="${{Y(FC)}}" x2="${{X(700)}}" y2="${{Y(FC+700*V)}}" stroke="#161412" stroke-width="7"/><line x1="${{X(0)}}" y1="${{Y(0)}}" x2="${{X(700)}}" y2="${{Y(700*P)}}" stroke="#d7261e" stroke-width="9"/>`;
 g+=`<rect x="${{X(BEP)-13}}" y="${{Y(BEP*P)-13}}" width="26" height="26" fill="#e8a13a" stroke="#161412" stroke-width="4" transform="rotate(45 ${{X(BEP)}} ${{Y(BEP*P)}})"/><text x="${{X(BEP)-20}}" y="${{Y(BEP*P)-22}}" text-anchor="end" font-size="20" font-weight="700">BEP 290.9</text>`;
 g+=`<line x1="${{X(q)}}" x2="${{X(q)}}" y1="${{Y(q*P)}}" y2="${{Y(FC+q*V)}}" stroke="${{pr<0?'#d7261e':'#1d7a3e'}}" stroke-width="10"/><line x1="${{X(q)}}" x2="${{X(q)}}" y1="10" y2="360" stroke="#161412" stroke-dasharray="3 5"/>`;
 g+=`<text x="612" y="${{Y(700*P)+30}}" text-anchor="end" font-size="17" font-weight="700" fill="#d7261e" style="fill:#d7261e">ՀԱՍՈՒՅԹ</text><text x="612" y="${{Y(FC+700*V)+30}}" text-anchor="end" font-size="17" font-weight="700">ԾԱԽՍԵՐ</text><text x="612" y="${{Y(FC)-10}}" text-anchor="end" font-size="15">ՀԱՍՏԱՏՈՒՆ</text>`;
 svg.innerHTML=g}}
q1.oninput=a;q2.oninput=b;a();b();}})();</script>"""
    return P.page("constr", "Եկամուտներ և ծախսեր", body, CSS, "Դաս 10 (Թեմա 11) տնային աշխատանք", 1500, RED)

H.FONTS["constr"] = "family=Noto+Sans+Armenian:wdth,wght@62.5..100,400..900&family=Oswald:wght@500;700"
P.PAGES["dasi-10"] = build_hw10
if __name__ == "__main__":
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "hw", "dasi-10"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf8").write(build_hw10()); print("wrote dasi-10")
