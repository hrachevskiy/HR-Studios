/* LAST MILE · city as film: every Yerevan flight is a pre-rendered clip, so the deck runs on any PC.
   <div class="city-host" data-film="rise"></div>  →  poster + video, played once, last frame stays alive with a slow drift. */
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], P = 'assets/film/';
  const LOOP = { rise: 12, kentron: 12.5, traffic: 9, locker: 9, hub: 6, casc: 6, eve: 6 }, PER = 12, HOLD = { rise: 9.4, kentron: 9, traffic: 7, locker: 6.5, hub: 6, casc: 6, eve: 6 }, clamp = (x, a, b) => Math.max(a, Math.min(b, x)), hosts = $$('.city-host[data-film]'), D = window.LM_FILM || {};
  const css = document.createElement('style'); css.textContent = `
.city-host[data-film]{background:#9fd3f2 center/cover no-repeat}
.city-host[data-film] video,.city-host[data-film] .fl-still{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.city-host .fl-cam{position:absolute;inset:0;transform-origin:50% 60%}
.city-host.held .fl-cam{animation:flDrift 40s ease-in-out infinite alternate}
@keyframes flDrift{to{transform:scale(1.045)}}
.city-host .fl-still{opacity:0;transition:opacity .7s ease}.city-host .fl-still.on{opacity:1}
.city-host[data-film]::after{background:linear-gradient(180deg,rgba(4,14,30,.34),transparent 24%,transparent 66%,rgba(4,14,30,.42))!important}
.city-host.city-dim[data-film]::after{background:linear-gradient(180deg,rgba(4,12,26,.62),rgba(4,12,26,.46) 45%,rgba(4,12,26,.66))!important}
#S_s15 .city-host::after,#S_s21 .city-host::after{background:linear-gradient(180deg,rgba(4,12,26,.74),rgba(4,12,26,.62) 45%,rgba(4,12,26,.76))!important}
#n_one .city-host::after,#s36 .city-host::after{background:radial-gradient(75% 62% at 50% 46%,rgba(3,10,24,.80),rgba(3,10,24,.52) 70%,rgba(3,10,24,.40))!important}
#s4 .city-host::after,#s14 .city-host::after{background:linear-gradient(90deg,rgba(3,12,28,.90),rgba(3,12,28,.78) 34%,rgba(3,12,28,.52) 58%,rgba(3,12,28,.04) 88%),linear-gradient(0deg,rgba(3,12,28,.45),transparent 30%)!important}
#n_map .city-host::after,#n_day .city-host::after,#n_race .city-host::after{background:linear-gradient(180deg,rgba(3,12,28,.90),rgba(3,12,28,.70) 15%,rgba(3,12,28,.34) 26%,transparent 40%,transparent 80%,rgba(3,12,28,.66))!important}
.fl-lbl{position:absolute;transform:translate(-50%,-100%);font:700 15px var(--arm);color:#fff;white-space:nowrap;padding:5px 12px;border-radius:999px;background:rgba(6,20,40,.82);border:1px solid rgba(180,255,57,.65);box-shadow:0 6px 18px rgba(4,14,30,.35);opacity:0;transition:opacity .5s,transform .35s;pointer-events:none;z-index:2}
.fl-lbl.rt{transform:translate(-94%,-100%)}.fl-lbl.on{opacity:1}.fl-lbl b{color:#b4ff39;margin-left:6px}.fl-lbl.hot{transform:translate(-50%,-100%) scale(1.45);z-index:5;background:#0b3a26}
.fl-ctl{position:absolute;left:69.3%;top:71%;z-index:6;display:grid;grid-template-columns:1fr 1fr;gap:.5vw;width:24.4%;box-sizing:border-box;pointer-events:auto;padding:.7vw;border-radius:1vw}
.fl-ctl button{font:600 .8vw/1.25 var(--arm,inherit);color:#dff6ff;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);border-radius:999px;padding:.5vw .6vw;cursor:pointer;transition:.25s}
.fl-ctl button.on{background:rgba(180,255,57,.22);border-color:rgba(180,255,57,.8);color:#f0ffd6}
.fl-iso{position:absolute;left:6.3%;top:24.5%;z-index:6;display:none;gap:1vw;font:600 .8vw var(--mono,monospace);color:#fff;padding:8px 14px;border-radius:12px;background:rgba(6,20,40,.72)}.fl-iso.on{display:flex}.fl-iso i{display:inline-block;width:24px;height:10px;border-radius:3px;margin-right:6px}
.dy-panel{position:absolute;right:70px;top:190px;width:430px;padding:26px 28px;border-radius:24px;z-index:3}
.dy-clock{display:flex;align-items:baseline;gap:14px;margin-bottom:16px}.dy-h{font:800 64px var(--mono,monospace);color:#fff;letter-spacing:-.02em}.dy-ph{font-size:20px;color:#9fd7ff}
.dy-row{display:flex;justify-content:space-between;font-size:19px;margin-top:14px}.dy-row b{font:800 22px var(--mono,monospace)}.dy-row b.m{color:var(--magenta,#ff2e88)}.dy-row b.l{color:#b4ff39}
.dy-bar{height:8px;border-radius:9px;background:rgba(255,255,255,.12);margin-top:7px;overflow:hidden}.dy-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#00e5ff,#b4ff39);border-radius:9px}
.dy-bar.m i{background:linear-gradient(90deg,#ff8a3d,#ff2e88)}.dy-note{margin-top:16px;font-size:13px;opacity:.7;line-height:1.35}
.dy-ctl{position:absolute;left:96px;right:560px;bottom:150px;display:flex;align-items:center;gap:16px;padding:14px 20px;border-radius:20px;pointer-events:auto;z-index:3}
.dy-ctl input{flex:1;accent-color:#b4ff39}.dy-play{width:46px;height:46px;border-radius:50%;border:1px solid rgba(180,255,57,.6);background:rgba(180,255,57,.12);color:#eaffc9;font-size:16px;cursor:pointer}.dy-hint{font-size:14px;opacity:.7;white-space:nowrap}
.rc-side{position:absolute;top:330px;width:300px;padding:20px 24px;border-radius:22px;z-index:3}.rc-a{left:80px;border-color:rgba(255,77,58,.7)!important}.rc-b{right:80px;border-color:rgba(60,160,255,.75)!important}
.rc-t{font:700 15px var(--mono,monospace);letter-spacing:.08em}.rc-a .rc-t{color:#ff9a8c}.rc-b .rc-t{color:#8fd0ff}
.rc-n{font:800 54px var(--mono,monospace);margin-top:8px;color:#fff}.rc-n small{font-size:18px;margin-left:8px;opacity:.7}.rc-s{font-size:18px;opacity:.85;margin-top:6px}
.rc-split{position:absolute;top:0;bottom:0;left:50%;z-index:2;pointer-events:none}.rc-split i{position:absolute;left:-2px;top:318px;bottom:0;width:4px;background:rgba(255,255,255,.92);box-shadow:0 0 18px rgba(0,20,50,.45)}.rc-split span{display:none}
.dr-cap{position:absolute;left:96px;bottom:160px;max-width:720px;padding:26px 30px;border-radius:24px;opacity:0!important;transform:translateY(20px);transition:1.2s cubic-bezier(.2,.8,.2,1);animation:none!important}.dr-cap.on{opacity:1!important;transform:none}.dr-cap p{font-size:21px;opacity:.9;margin:0}
.fl-open{position:absolute;right:120px;bottom:150px;z-index:6;pointer-events:auto}`; document.head.appendChild(css);

  hosts.forEach(h => { const n = h.dataset.film; h.style.backgroundImage = `url(${P}${n}.jpg)`; const c = document.createElement('div'); c.className = 'fl-cam'; const v = document.createElement('video'); v.muted = true; v.playsInline = true; v.preload = 'none'; v.poster = P + n + '.jpg'; v.disablePictureInPicture = true; c.appendChild(v); h.prepend(c); h._v = v; h._c = c;
    v.addEventListener('ended', () => { if (!LOOP[n]) h.classList.add('held'); }); });
  const load = (h, full) => { const v = h._v; if (!v.getAttribute('src')) { v.src = P + h.dataset.film + '.mp4'; } v.preload = full ? 'auto' : 'metadata'; };
  /* endless clips: the tail of the clip is a closed camera path, a second copy is faded in over the last second */
  const twin = h => { if (h._w) return h._w; const w = h._v.cloneNode(false); w.removeAttribute('poster'); w.removeAttribute('src'); w.style.cssText = 'opacity:0;transition:opacity .9s linear;z-index:1'; w.muted = true; h._c.insertBefore(w, h._v.nextSibling); return h._w = w; };
  const endless = h => { const n = h.dataset.film, D = LOOP[n]; if (!D) return; clearInterval(h._l); let a = h._v, b = null, busy = 0; h._a = a;
    h._l = setInterval(() => { if (!h._on) { clearInterval(h._l); return; } const t = a.currentTime;
      if (!b && t > D + PER - 6) { b = a === h._v ? twin(h) : h._v; if (!b.getAttribute('src')) b.src = P + n + '.mp4'; b.preload = 'auto'; const go = () => { b.pause(); b.currentTime = D; }; b.readyState >= 1 ? go() : b.addEventListener('loadedmetadata', go, { once: true }); }
      if (b && !busy && (t >= D + PER || a.ended) && b.readyState >= 3 && !b.seeking) { busy = 1; const o = a, k = b, top = k === h._w; k.play().catch(() => {}); if (top) k.style.opacity = 1; else { k.style.opacity = 1; h._w.style.opacity = 0; }
        setTimeout(() => { o.pause(); a = h._a = k; b = null; busy = 0; }, 1000); } }, 60); };
  const free = h => { clearInterval(h._l); if (h._w) { h._w.pause(); h._w.removeAttribute('src'); h._w.load(); h._w.remove(); h._w = null; } const v = h._v; if (v.getAttribute('src')) { v.pause(); v.removeAttribute('src'); v.load(); } h.classList.remove('held'); };
  const play = h => { load(h, true); h.classList.remove('held'); const v = h._v; try { v.currentTime = 0; } catch (e) {} const p = v.play(); p && p.catch(() => {}); if (h._w) { h._w.pause(); h._w.style.opacity = 0; } endless(h);
    clearTimeout(h._g); if (h.dataset.film !== 'n_day' && h.dataset.film !== 'day') h._g = setTimeout(function chk(k) { if (!h._on || v.currentTime > .2 || v.ended) return; if (v.readyState < 2 && v.networkState !== 2) { v.src = P + h.dataset.film + '.mp4'; v.load(); } v.play().catch(() => {}); if ((k | 0) < 6) h._g = setTimeout(chk, 2000, (k | 0) + 1); }, 1800); };
  const stop = h => { clearInterval(h._l); clearTimeout(h._g); h._w && h._w.pause(); h._v.pause(); clearTimeout(h._f); h._f = setTimeout(() => { if (!h._on) free(h); }, 1500); };
  /* clean flight first, text after it */
  let held = null; const release = () => { if (!held) return false; const q = held; held = null; clearInterval(q.i); q.s.classList.remove('filming'); document.body.classList.remove('filming'); if (q.s.classList.contains('active')) q.cb(); return true; };
  const hold = (s, cb) => { release(); const h = $('.city-host[data-film]', s), T = h && HOLD[h.dataset.film]; if (!T) return false; const t0 = performance.now(); s.classList.add('filming'); document.body.classList.add('filming');
    const q = held = { s, cb }; q.i = setInterval(() => { const e = (performance.now() - t0) / 1000, t = h._v.currentTime; if (!s.classList.contains('active') || (e > .4 && t >= T) || e > T + 6 || (e > 7 && t < .1)) release(); }, 80); return true; };
  window.LMFILM = { play, stop, load, hosts, hold, skip: () => release() };
  const pagesOf = i => { const s = $$('section.slide')[i]; return s ? $$('.city-host[data-film]', s) : []; };
  document.addEventListener('lm:slide', e => { const el = e.detail.el, near = [...pagesOf(e.detail.n), ...pagesOf(e.detail.n + 1), ...pagesOf(e.detail.n + 2)]; document.body.classList.toggle('last', el.id === 's36');
    hosts.forEach(h => { const on = el.contains(h) || (h.parentNode.tagName === 'SECTION' && h.parentNode.contains(el)); if (on && !h._on) { h._on = 1; clearTimeout(h._f); if (!h.closest('.cine')) play(h); } else if (!on && h._on) { h._on = 0; stop(h); } });
    setTimeout(() => near.forEach(h => { if (!h._on) load(h, true); }), 1800); });

  /* ---- map: labels + analysis layers (pre-rendered from the same model and camera) ---- */
  (function () { const sl = $('#n_map'); if (!sl) return; const h = $('.city-host', sl), v = h._v, T = D.map || { t: [], p: [] }, C = (window.LM_CITY || {}).d || [];
    const L = C.map(d => { const e = document.createElement('div'); e.className = 'fl-lbl'; e.innerHTML = d[0] + `<b>+${d[3]}</b>`; h._c.appendChild(e); return e; });
    const B = [['heat', 'Պահանջարկ'], ['cov', 'Ծածկույթ 500 մ'], ['iso', 'Իզոխրոններ'], ['arcs', 'Մատակարարման ցանց']], ctl = document.createElement('div'); ctl.className = 'fl-ctl glass'; ctl.innerHTML = B.map(([k, l]) => `<button data-k="${k}">${l}</button>`).join(''); sl.appendChild(ctl);
    const iso = document.createElement('div'); iso.className = 'fl-iso'; iso.innerHTML = '<span><i style="background:#40ff73"></i>≤10 ր</span><span><i style="background:#ffd933"></i>10–20</span><span><i style="background:#ff7326"></i>20–30</span><span><i style="background:#f22640"></i>30–40 րոպե պահեստից</span>'; sl.appendChild(iso);
    const st = {}; let cur = null, raf = 0; const show = k => { cur = k; if (k && !st[k]) { const i = st[k] = new Image(); i.className = 'fl-still'; i.src = P + 'map-' + k + '.jpg'; h._c.insertBefore(i, L[0] || null); i.getBoundingClientRect(); } Object.entries(st).forEach(([q, i]) => i.classList.toggle('on', q === k)); $$('button', ctl).forEach(b => b.classList.toggle('on', b.dataset.k === k)); iso.classList.toggle('on', k === 'iso'); if (k && !v.ended) { v.currentTime = Math.max(0, (v.duration || 10) - .05); } };
    ctl.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; e.stopPropagation(); show(cur === b.dataset.k ? null : b.dataset.k); }); ctl.addEventListener('pointerdown', e => e.stopPropagation());
    const tick = () => { if (!h._on) return; raf = requestAnimationFrame(tick); const t = v.currentTime; if (!T.t.length) return; let i = 0; while (i < T.t.length - 2 && T.t[i + 1] < t) i++; const k = clamp((t - T.t[i]) / (T.t[i + 1] - T.t[i] || 1), 0, 1); L.forEach((e, j) => { const a = T.p[i][j], b = T.p[i + 1][j]; if (!a || !b) return; e.style.left = (a[0] + (b[0] - a[0]) * k) * 100 + '%'; e.style.top = (a[1] + (b[1] - a[1]) * k) * 100 + '%'; e.classList.toggle('rt', a[0] > .6); e.classList.toggle('on', t > 5.2 + j * .18); }); };
    document.addEventListener('lm:slide', e => { if (e.detail.el === sl) { show(null); cancelAnimationFrame(raf); raf = requestAnimationFrame(tick); } });
    document.addEventListener('lm:district', e => L.forEach((x, j) => x.classList.toggle('hot', j === e.detail))); })();

  /* ---- one day in Yerevan: the clock follows the clip ---- */
  (function () { const sl = $('#n_day'); if (!sl) return; const h = $('.city-host', sl), v = h._v, sld = $('.dy-slider', sl), btn = $('.dy-play', sl), A = 7.6, Z = 18.45; let raf = 0;
    const away = x => clamp(.18 + .62 * (1 / (1 + Math.exp(-(x - 8.2) * 2.2))) * (1 - 1 / (1 + Math.exp(-(x - 18.6) * 1.6))) + .05 * Math.exp(-((x - 13) ** 2) / 2), 0, 1);
    const traf = x => clamp(.12 + .78 * Math.exp(-((x - 9) ** 2) / 2.2) + .85 * Math.exp(-((x - 18.6) ** 2) / 3) + .35 * Math.exp(-((x - 13.5) ** 2) / 6), 0, 1);
    const ph = x => x < 11 ? 'առավոտ' : x < 17 ? 'ցերեկ' : 'երեկո'; sld.min = A; sld.max = Z; let last = -1;
    const ui = () => { const x = A + (Z - A) * clamp(v.currentTime / (v.duration || 11), 0, 1); if (Math.abs(x - last) < .005) return; last = x; const hh = Math.floor(x), mm = Math.floor((x - hh) * 60); $('.dy-h', sl).textContent = String(hh).padStart(2, '0') + ':' + String(mm).padStart(2, '0'); $('.dy-ph', sl).textContent = ph(x); const a = away(x), tr = traf(x), f = Math.round(15 * a / .62 * 10) / 10;
      $('.dy-away', sl).textContent = Math.round(a * 100) + '%'; $('.dy-away-b', sl).style.width = a * 100 + '%'; $('.dy-traf', sl).textContent = Math.round(tr * 100) + '%'; $('.dy-traf-b', sl).style.width = tr * 100 + '%'; $('.dy-fail', sl).textContent = f.toFixed(1).replace('.', ',') + '%'; $('.dy-fail-b', sl).style.width = Math.min(100, f / 25 * 100) + '%'; if (document.activeElement !== sld || !v.paused) sld.value = x; };
    const tick = () => { if (!h._on) return; raf = requestAnimationFrame(tick); ui(); btn.textContent = v.paused ? '▶' : '❚❚'; };
    sld.addEventListener('input', () => { v.pause(); h.classList.remove('held'); v.currentTime = (+sld.value - A) / (Z - A) * (v.duration || 11); }); ['pointerdown', 'keydown'].forEach(k => sld.addEventListener(k, e => e.stopPropagation()));
    btn.addEventListener('click', e => { e.stopPropagation(); btn.blur(); if (v.paused) { if (v.ended) v.currentTime = 0; h.classList.remove('held'); v.play().catch(() => {}); } else v.pause(); });
    document.addEventListener('lm:slide', e => { if (e.detail.el === sl) { v.playbackRate = .75; last = -1; cancelAnimationFrame(raf); raf = requestAnimationFrame(tick); } }); })();

  /* ---- route race: numbers follow the clip ---- */
  (function () { const sl = $('#n_race'); if (!sl) return; const h = $('.city-host', sl), v = h._v, R = D.race || { A: { km: 0, min: 1, stops: 18 }, B: { km: 0, min: 1, stops: 4 } }, S = Math.max(R.A.min, R.B.min), fmt = (x, d = 0) => x.toFixed(d).replace('.', ','); let raf = 0;
    const tick = () => { if (!h._on) return; raf = requestAnimationFrame(tick); const el = Math.max(0, v.currentTime - .6) * 22 / 12.9; [['a', R.A], ['b', R.B]].forEach(([k, q]) => { const f = clamp(el / 22 * S / q.min, 0, 1), b = $('.rc-' + k, sl); $('.rc-km', b).textContent = fmt(q.km * f, 1); $('.rc-min', b).textContent = fmt(q.min * f); $('.rc-st', b).textContent = Math.round(q.stops * f); }); };
    document.addEventListener('lm:slide', e => { if (e.detail.el === sl) { cancelAnimationFrame(raf); raf = requestAnimationFrame(tick); } }); })();

  /* ---- drone caption ---- */
  (function () { const sl = $('#n_drone'); if (!sl) return; const cap = $('.dr-cap', sl); let tm; document.addEventListener('lm:slide', e => { clearTimeout(tm); cap.classList.remove('on'); if (e.detail.el === sl) tm = setTimeout(() => cap.classList.add('on'), 11800); }); })();

  /* ---- slide 10: full-width deep-space backdrop, painted once ---- */
  (function () { const sl = $('#n_world'); if (!sl) return; const c = document.createElement('canvas'); c.width = 1600; c.height = 900; c.className = 'spacebg'; const g = c.getContext('2d'); let s = 9; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
    const b = g.createLinearGradient(0, 0, 1600, 900); b.addColorStop(0, '#071a3a'); b.addColorStop(.5, '#051127'); b.addColorStop(1, '#020714'); g.fillStyle = b; g.fillRect(0, 0, 1600, 900); g.globalCompositeOperation = 'lighter';
    const blob = (x, y, R, col, a) => { const q = g.createRadialGradient(x, y, 0, x, y, R); q.addColorStop(0, `rgba(${col},${a})`); q.addColorStop(.5, `rgba(${col},${a * .35})`); q.addColorStop(1, `rgba(${col},0)`); g.fillStyle = q; g.fillRect(x - R, y - R, 2 * R, 2 * R); };
    for (let i = 0; i < 90; i++) { const t = i / 90, x = -80 + t * 1500 + (r() - .5) * 120, y = 860 - t * 820 + (r() - .5) * 190; blob(x, y, 70 + r() * 190, ['20,120,190', '60,60,190', '0,150,170', '130,50,150'][i & 3], .035 + r() * .05); }
    blob(220, 230, 420, '0,140,200', .16); blob(420, 760, 380, '90,60,200', .13); blob(1180, 420, 560, '0,120,190', .15);
    for (let i = 0; i < 1500; i++) { const t = r(), band = i < 900, x = band ? t * 1600 : r() * 1600, y = band ? 860 - t * 820 + (r() + r() + r() - 1.5) * 260 : r() * 900, z = r(); g.fillStyle = `rgba(${z > .8 ? '180,230,255' : z > .7 ? '255,225,190' : '255,255,255'},${.15 + r() * .6})`; const q = z > .985 ? 1.9 : .45 + r() * .8; g.beginPath(); g.arc(x, y, q, 0, 7); g.fill(); if (z > .985) blob(x, y, 14, '150,220,255', .5); }
    sl.prepend(c); const st = document.createElement('style'); st.textContent = '.spacebg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}#n_world .globe-host{left:47%!important;-webkit-mask-image:linear-gradient(90deg,transparent,#000 16%);mask-image:linear-gradient(90deg,transparent,#000 16%)}'; document.head.appendChild(st); })();
})();
