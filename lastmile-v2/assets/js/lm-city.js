/* LAST MILE · 3D Yerevan: per-slide city settings, map control panel, day timelapse, route race split, drone mode */
(function () {
  if (!window.LM3D) return;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  let firstBuild = true;
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));

  /* ---------- per-slide configuration from data-attributes ---------- */
  window.LMCITY = {
    cfgFor(h, sl) {
      const d = h.dataset; const c = { layers: {}, race: false };
      c.tod = d.tod != null ? +d.tod : null; c.weather = d.weather != null ? +d.weather : 0;
      c.noBuild = !(firstBuild && sl && sl.id === 's4'); if (sl && sl.id === 's4') firstBuild = false;
      if (d.cam) try { c.cam = JSON.parse(d.cam); } catch (e) { }
      if (d.orbit) c.orbit = +d.orbit; if (d.tilt) c.tilt = +d.tilt;
      (d.layers || '').split(',').filter(Boolean).forEach(k => c.layers[k] = 1);
      c.timelapse = 0; c.top = 0;
      return c;
    }
  };
  const scOf = (h) => h && h.__sc;
  // remember the scene object on its host (lm-extra creates it)
  const _CS = LM3D.CityScene; LM3D.CityScene = function (host, mode) { const s = new _CS(host, mode); host.__sc = s; return s; }; LM3D.CityScene.prototype = _CS.prototype;

  const css = document.createElement('style'); css.textContent = `
.city-dim::after{background:linear-gradient(180deg,rgba(2,5,11,.55),rgba(2,5,11,.35) 40%,rgba(2,5,11,.7))!important}
.cty-ctl{position:absolute;left:120px;top:282px;z-index:6;display:flex;flex-wrap:wrap;gap:10px;max-width:880px;pointer-events:auto;padding:14px 16px;border-radius:20px}
.cty-ctl button{font:600 16px var(--arm,inherit);color:#dff6ff;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:999px;padding:9px 16px;cursor:pointer;transition:.25s}
.cty-ctl button:hover{background:rgba(0,229,255,.14)}
.cty-ctl button.on{background:rgba(180,255,57,.18);border-color:rgba(180,255,57,.7);color:#eaffc9;box-shadow:0 0 18px rgba(180,255,57,.25)}
.cty-ctl .sep{width:1px;background:rgba(255,255,255,.14);margin:0 2px}
.cty-ctl input[type=range]{width:180px;accent-color:#b4ff39}
.cty-ctl .tm{font:600 15px var(--mono,monospace);color:#b4ff39;min-width:52px;align-self:center}
.cty-iso{position:absolute;left:124px;top:388px;z-index:6;display:none;gap:8px;font:600 14px var(--mono,monospace);color:#e8f6ff}
.cty-iso.on{display:flex}.cty-iso i{display:inline-block;width:26px;height:10px;border-radius:3px;margin-right:6px;vertical-align:middle}
.drone-hint{position:fixed;left:50%;top:104px;transform:translateX(-50%);z-index:80;padding:10px 20px;border-radius:999px;background:rgba(4,10,22,.85);border:1px solid rgba(180,255,57,.5);color:#eaffc9;font:600 15px var(--mono,monospace);opacity:0;transition:.3s;pointer-events:none}
.drone-hint.on{opacity:1}
.city-host.drone{cursor:grab}
.dy-panel{position:absolute;right:70px;top:190px;width:430px;padding:26px 28px;border-radius:24px;z-index:3}
.dy-clock{display:flex;align-items:baseline;gap:14px;margin-bottom:16px}.dy-h{font:800 64px var(--mono,monospace);color:#fff;letter-spacing:-.02em}.dy-ph{font-size:20px;color:#9fd7ff}
.dy-row{display:flex;justify-content:space-between;font-size:19px;margin-top:14px}.dy-row b{font:800 22px var(--mono,monospace)}.dy-row b.m{color:var(--magenta,#ff2e88)}.dy-row b.l{color:#b4ff39}
.dy-bar{height:8px;border-radius:9px;background:rgba(255,255,255,.08);margin-top:7px;overflow:hidden}.dy-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#00e5ff,#b4ff39);border-radius:9px;transition:width .2s}
.dy-bar.m i{background:linear-gradient(90deg,#ff8a3d,#ff2e88)}
.dy-note{margin-top:16px;font-size:13px;opacity:.6;line-height:1.35}
.dy-ctl{position:absolute;left:96px;right:560px;bottom:150px;display:flex;align-items:center;gap:16px;padding:14px 20px;border-radius:20px;pointer-events:auto;z-index:3}
.dy-ctl input{flex:1;accent-color:#b4ff39}.dy-play{width:46px;height:46px;border-radius:50%;border:1px solid rgba(180,255,57,.6);background:rgba(180,255,57,.12);color:#eaffc9;font-size:16px;cursor:pointer}
.dy-hint{font-size:14px;opacity:.6;white-space:nowrap}
.rc-side{position:absolute;top:340px;width:300px;padding:20px 24px;border-radius:22px;z-index:3}.rc-a{left:80px;border-color:rgba(255,77,58,.5)!important}.rc-b{right:80px;border-color:rgba(180,255,57,.55)!important}
.rc-t{font:700 15px var(--mono,monospace);letter-spacing:.08em;opacity:.85}.rc-a .rc-t{color:#ff8a7a}.rc-b .rc-t{color:#c8ff7a}
.rc-n{font:800 54px var(--mono,monospace);margin-top:8px;color:#fff}.rc-n small{font-size:18px;margin-left:8px;opacity:.6}
.rc-s{font-size:18px;opacity:.75;margin-top:6px}
.rc-split{position:absolute;top:0;bottom:0;left:50%;width:0;z-index:4;pointer-events:auto;cursor:ew-resize}
.rc-split i{position:absolute;left:-1px;top:0;bottom:0;width:2px;background:transparent}
.rc-split span{position:absolute;top:52%;left:-30px;width:60px;height:60px;border-radius:50%;display:grid;place-items:center;background:rgba(4,10,22,.85);border:2px solid #fff;color:#fff;font-size:22px;box-shadow:0 0 30px rgba(0,0,0,.6)}
.dr-cap{position:absolute;left:96px;bottom:160px;max-width:720px;padding:26px 30px;border-radius:24px;opacity:0;transform:translateY(20px);transition:1.2s cubic-bezier(.2,.8,.2,1)}
.dr-cap.on{opacity:1;transform:none}.dr-cap p{font-size:21px;opacity:.85;margin:0}
`;
  document.head.appendChild(css);

  const hint = document.createElement('div'); hint.className = 'drone-hint'; hint.textContent = 'ԴՐՈՆ · W A S D · Q/E բարձրություն · մկնիկ՝ նայել · Shift՝ արագ · Y/Esc՝ դուրս'; document.body.appendChild(hint);
  document.addEventListener('lm:drone', e => hint.classList.toggle('on', !!e.detail));

  const activeSlide = () => (window.LM_PAGE && window.LM_PAGE.closest('.slide.active') ? window.LM_PAGE : null) || $('.slide.active') || $('.slide.on') || null;
  const activeHost = () => { const s = activeSlide(); return s && $('.city-host', s); };
  // Y toggles drone mode on any city slide
  addEventListener('keydown', e => { if (e.target.closest && e.target.closest('input,textarea')) return; if (e.code !== 'KeyY') return; const sc = scOf(activeHost()); if (!sc || !sc.running) return; e.preventDefault(); e.stopImmediatePropagation(); sc.setFree(!sc.free); }, true);

  /* ---------- n_map: analysis controls ---------- */
  (function () {
    const sl = $('#n_map'); if (!sl) return; const host = $('.city-host', sl);
    const ctl = document.createElement('div'); ctl.className = 'cty-ctl glass';
    const B = [['heat', 'Պահանջարկ'], ['cov', 'Ծածկույթ 500 մ'], ['iso', 'Իզոխրոններ'], ['arcs', 'Մատակարարման ցանց'], ['xray', 'Ռենտգեն'], ['flat', '2D ⇄ 3D']];
    ctl.innerHTML = B.map(([k, l]) => `<button data-k="${k}">${l}</button>`).join('') + `<span class="sep"></span><button data-w="night">Գիշեր</button><button data-w="rain">Անձրև</button><button data-w="snow">Ձյուն</button><span class="sep"></span><button data-d="1">🚁 Դրոն (Y)</button>`;
    sl.appendChild(ctl);
    const iso = document.createElement('div'); iso.className = 'cty-iso'; iso.innerHTML = '<span><i style="background:#40ff73"></i>≤10 ր</span><span><i style="background:#ffd933"></i>10–20</span><span><i style="background:#ff7326"></i>20–30</span><span><i style="background:#f22640"></i>30–40 րոպե պահեստից</span>'; sl.appendChild(iso);
    const st = { layers: {}, weather: 0, night: false };
    const apply = () => { const sc = scOf(host); if (!sc) return; const L = Object.assign({}, st.layers);
      if (L.xray) { const D = window.LM_CITY; const f = sc.focus >= 0 ? D.d[sc.focus] : D.d[4]; L.xray = [f[1], f[2], 1200]; }
      sc.set({ layers: L, weather: st.weather, tod: st.night ? 19.5 : 17.3 }); sc.cfg.top = L.flat ? 1 : 0; iso.classList.toggle('on', !!L.iso);
      $$('button[data-k]', ctl).forEach(b => b.classList.toggle('on', !!st.layers[b.dataset.k]));
      $$('button[data-w]', ctl).forEach(b => b.classList.toggle('on', (b.dataset.w === 'night' && st.night) || (b.dataset.w === 'rain' && st.weather === 1) || (b.dataset.w === 'snow' && st.weather === 2))); };
    ctl.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; e.stopPropagation();
      if (b.dataset.k) { st.layers[b.dataset.k] = !st.layers[b.dataset.k]; }
      if (b.dataset.w === 'night') st.night = !st.night; if (b.dataset.w === 'rain') st.weather = st.weather === 1 ? 0 : 1; if (b.dataset.w === 'snow') st.weather = st.weather === 2 ? 0 : 2;
      if (b.dataset.d) { const sc = scOf(host); sc && sc.setFree(!sc.free); return; }
      apply(); });
    ctl.addEventListener('pointerdown', e => e.stopPropagation());
    document.addEventListener('lm:slide', e => { if (e.detail.el === sl) setTimeout(apply, 50); });
  })();

  /* ---------- n_day: a day in Yerevan (timelapse) ---------- */
  (function () {
    const sl = $('#n_day'); if (!sl) return; const host = $('.city-host', sl); const sld = $('.dy-slider', sl), play = $('.dy-play', sl);
    let playing = true, h = 7.5;
    // share of residents away from home on a working day (stylised), traffic index
    const away = (x) => clamp(.18 + .62 * (1 / (1 + Math.exp(-(x - 8.2) * 2.2))) * (1 - 1 / (1 + Math.exp(-(x - 18.6) * 1.6))) + .05 * Math.exp(-((x - 13) ** 2) / 2), 0, 1);
    const traf = (x) => clamp(.12 + .78 * Math.exp(-((x - 9) ** 2) / 2.2) + .85 * Math.exp(-((x - 18.6) ** 2) / 3) + .35 * Math.exp(-((x - 13.5) ** 2) / 6) - (x > 22 ? .1 : 0), 0, 1);
    const ph = x => x < 11 ? 'առավոտ' : x < 17 ? 'ցերեկ' : x < 20.5 ? 'երեկո' : 'գիշեր';
    const ui = () => { const hh = Math.floor(h), mm = Math.floor((h - hh) * 60); $('.dy-h', sl).textContent = String(hh).padStart(2, '0') + ':' + String(mm).padStart(2, '0'); $('.dy-ph', sl).textContent = ph(h);
      const a = away(h), tr = traf(h), f = Math.round(15 * a / .62 * 10) / 10;
      $('.dy-away', sl).textContent = Math.round(a * 100) + '%'; $('.dy-away-b', sl).style.width = a * 100 + '%';
      $('.dy-traf', sl).textContent = Math.round(tr * 100) + '%'; $('.dy-traf-b', sl).style.width = tr * 100 + '%';
      $('.dy-fail', sl).textContent = f.toFixed(1).replace('.', ',') + '%'; $('.dy-fail-b', sl).style.width = Math.min(100, f / 25 * 100) + '%';
      sld.value = h; };
    sld.addEventListener('input', () => { h = +sld.value; playing = false; play.textContent = '▶'; }); sld.addEventListener('pointerdown', e => e.stopPropagation()); sld.addEventListener('keydown', e => e.stopPropagation());
    play.addEventListener('click', e => { e.stopPropagation(); playing = !playing; play.textContent = playing ? '❚❚' : '▶'; });
    document.addEventListener('lm:slide', e => { if (e.detail.el !== sl) return; h = 7.5; playing = true; play.textContent = '❚❚';
      setTimeout(() => { const sc = scOf(host); if (!sc) return; sc.onFrame = (s, t, dt) => { if (playing) { h += dt * .55; if (h > 23.5) h = 7; } LM3D.setTOD(h); ui(); }; }, 80); });
  })();

  /* ---------- n_race: door-to-door vs lockers, split screen ---------- */
  (function () {
    const sl = $('#n_race'); if (!sl) return; const host = $('.city-host', sl); const sp = $('.rc-split', sl); let split = .5, drag = false;
    const setS = (x) => { split = clamp(x, .12, .88); sp.style.left = split * 100 + '%'; const sc = scOf(host); if (sc) sc.split = split; };
    sp.addEventListener('pointerdown', e => { drag = true; e.stopPropagation(); sp.setPointerCapture(e.pointerId); });
    sp.addEventListener('pointermove', e => { if (!drag) return; const r = sl.getBoundingClientRect(); setS((e.clientX - r.left) / r.width); });
    sp.addEventListener('pointerup', () => drag = false);
    const fmt = (v, d = 0) => v.toFixed(d).replace('.', ',');
    document.addEventListener('lm:slide', e => { if (e.detail.el !== sl) { const sc = scOf(host); if (sc) { sc.split = null; sc.race(false); } return; }
      setTimeout(() => { const sc = scOf(host); if (!sc) return; setS(.5); sc.race(true); const I = sc.raceInfo;
        sc.onFrame = (s) => { const p = s.raceProg || [0, 0]; [['a', I.A, p[0]], ['b', I.B, p[1]]].forEach(([k, R, f]) => { const box = $('.rc-' + k, sl);
          $('.rc-km', box).textContent = fmt(R.km * f, 1); $('.rc-min', box).textContent = fmt(R.min * f); $('.rc-st', box).textContent = Math.round(R.stops * f); }); }; }, 120); });
  })();

  /* ---------- n_drone: caption after landing ---------- */
  (function () { const sl = $('#n_drone'); if (!sl) return; const cap = $('.dr-cap', sl); let tm;
    document.addEventListener('lm:slide', e => { clearTimeout(tm); cap.classList.remove('on'); if (e.detail.el === sl) tm = setTimeout(() => cap.classList.add('on'), 15500); }); })();
})();
