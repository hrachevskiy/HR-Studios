/* H/R Studios · Թեմա 12 · calculation engine shared by the solved homework page and the student tool.
   Every function takes plain numbers and returns every intermediate value, so pages can show the full solution. */
(function (G) {
  const DEF = {
    m: { rev: 5000000, cogs: 3000000, opex: 1050000, sga: 500000, rnd: 100000, int: 150000, tax: 50000, assets: 6000000, equity: 3000000 },
    liq: { y0: '2024', y1: '2025', noa: [20000, 25000], inv: [30000, 32000], rec: [45000, 32000], cfi: [30000, 20000], cash: [10000, 8000], eq: [70000, 53000], ltl: [30000, 40000], pay: [20000, 10000], loan: [15000, 14000] },
    stab: { y0: '2024', y1: '2025', noa: [100000, 90000], inv: [71500, 120000], rec: [60500, 30000], cfi: [8000, 2000], cash: [20000, 12000], eq: [140000, 110000], ltl: [35790, 84000], pay: [60800, 30000], loan: [23410, 30000] },
    cred: { y0: '2024', y1: '2025', trade: false, noa: [20000, 25000], inv: [60000, 70000], rec: [25000, 5000], cfi: [20000, 10000], cash: [10000, 7000], eq: [40000, 18000], ltl: [50000, 52000], pay: [30000, 20000], loan: [15000, 27000], rev: [300000, 350000], sp: [23000, 25000], gp: [28000, 30000] },
    prof: { y0: '2024', y1: '2025', rev: [32000000, 35000000], a: [1000000, 1050000], ca: [700000, 800000], e: [600000, 600000], p: [3300000, 4400000] }
  };
  const clone = o => JSON.parse(JSON.stringify(o));
  const div = (a, b) => (b ? a / b : NaN);

  function margins(d) {
    const gp = d.rev - d.cogs, op = gp - d.opex - d.sga - d.rnd, np = op - d.int - d.tax;
    const r = { gp, op, np, gm: div(gp, d.rev), om: div(op, d.rev), nm: div(np, d.rev), roe: div(np, d.equity), roa: div(np, d.assets), at: div(d.rev, d.assets), em: div(d.assets, d.equity) };
    r.norm = { gm: 0.3, om: 0.1, nm: 0.05, roe: 0.1, roa: 0.05 };
    r.costShare = div(d.opex + d.sga + d.rnd, d.rev);
    return r;
  }
  function bal(d, i) {
    const ca = d.inv[i] + d.rec[i] + d.cfi[i] + d.cash[i], cl = d.pay[i] + d.loan[i];
    return { ca, cl, ta: d.noa[i] + ca, tp: d.eq[i] + d.ltl[i] + cl };
  }
  function liquidity(d) {
    return [0, 1].map(i => {
      const b = bal(d, i), A = [d.cash[i] + d.cfi[i], d.rec[i], d.inv[i], d.noa[i]], P = [d.pay[i], d.loan[i], d.ltl[i], d.eq[i]];
      const ok = [A[0] >= P[0], A[1] >= P[1], A[2] >= P[2], A[3] <= P[3]];
      return { ...b, A, P, ok, abs: ok.every(Boolean), surplus: [A[0] - P[0], A[1] - P[1], A[2] - P[2], P[3] - A[3]], cur: A[0] + A[1] - P[0] - P[1], persp: A[2] - P[2],
        k1: div(d.cash[i] + d.cfi[i], b.cl), k2: div(d.cash[i] + d.cfi[i] + d.rec[i], b.cl), k3: div(b.ca, b.cl), balanced: Math.abs(b.ta - b.tp) < 0.5 };
    });
  }
  const STAB_TYPES = ['Ճգնաժամային', 'Անկայուն', 'Կայուն', 'Բացարձակ կայունություն'];
  function stability(d) {
    return [0, 1].map(i => {
      const b = bal(d, i), own = d.eq[i] + d.ltl[i] - d.noa[i];
      const g1 = own + d.pay[i] - d.inv[i], g2 = own + b.cl - d.inv[i], g3 = own + b.cl + d.ltl[i] - d.inv[i];
      const n = (g1 >= 0) + (g2 >= 0) + (g3 >= 0);
      return { ...b, own, g: [g1, g2, g3], n, type: STAB_TYPES[n],
        k: { sca: div(own, b.ca), sinv: div(own, d.inv[i]), ind: div(d.eq[i], b.ta), dep: div(d.ltl[i] + b.cl, b.ta), risk: div(d.ltl[i] + b.cl, d.eq[i]), mob: div(b.ca - b.cl, d.eq[i]), cn: div(b.ca, d.noa[i]) },
        balanced: Math.abs(b.ta - b.tp) < 0.5 };
    });
  }
  const STAB_NORM = { sca: ['≥', 0.1], sinv: ['≥', 0.7], ind: ['≥', 0.5], dep: ['≤', 0.5], risk: ['≤', 1], mob: ['≥', 0.5], cn: ['—', null] };
  const W = [0.05, 0.10, 0.40, 0.20, 0.15, 0.10];
  function catOf(j, x, trade) {
    if (!isFinite(x)) return 3;
    switch (j) {
      case 0: return x >= 0.1 ? 1 : x >= 0.05 ? 2 : 3;
      case 1: return x >= 0.8 ? 1 : x >= 0.5 ? 2 : 3;
      case 2: return x >= 1.5 ? 1 : x >= 1 ? 2 : 3;
      case 3: return trade ? (x >= 0.25 ? 1 : x >= 0.15 ? 2 : 3) : (x >= 0.4 ? 1 : x >= 0.25 ? 2 : 3);
      case 4: return x >= 0.1 ? 1 : x > 0 ? 2 : 3;
      case 5: return x >= 0.06 ? 1 : x > 0 ? 2 : 3;
    }
  }
  const CLASS_TXT = ['', 'Վարկավորումը կասկած չի հարուցում', 'Առկա է որոշակի ռիսկ', 'Վարկավորումը կապված է մեծ ռիսկերի հետ'];
  function credit(d) {
    return [0, 1].map(i => {
      const b = bal(d, i);
      const K = [div(d.cash[i] + d.cfi[i], b.cl), div(d.cash[i] + d.cfi[i] + d.rec[i], b.cl), div(b.ca, b.cl), div(d.eq[i], b.cl + d.ltl[i]), div(d.sp[i], d.rev[i]), div(d.gp[i], d.rev[i])];
      const C = K.map((x, j) => catOf(j, x, d.trade)), S = C.reduce((s, c, j) => s + c * W[j], 0);
      const raw = S <= 1.25 ? 1 : S <= 2.35 ? 2 : 3;
      const cls = (S <= 1.25 && C[4] === 1) ? 1 : (S <= 2.35 && C[4] <= 2) ? 2 : 3;
      return { ...b, K, C, S, raw, cls, txt: CLASS_TXT[cls], downgraded: cls > raw, balanced: Math.abs(b.ta - b.tp) < 0.5 };
    });
  }
  function profit(d) {
    const y = [0, 1].map(i => ({ m: div(d.p[i], d.rev[i]), t: div(d.rev[i], d.ca[i]), roa: div(d.p[i], d.a[i]), ta: div(d.rev[i], d.a[i]), roe: div(d.p[i], d.e[i]), fs: div(d.a[i], d.e[i]) }));
    const [a, b] = y;
    const fP = [(d.ca[1] - d.ca[0]) * a.m * a.t, d.ca[1] * (b.m - a.m) * a.t, d.ca[1] * b.m * (b.t - a.t)];
    const fA = [(b.m - a.m) * a.ta, b.m * (b.ta - a.ta)];
    const fE = [(b.m - a.m) * a.ta * a.fs, b.m * (b.ta - a.ta) * a.fs, b.m * b.ta * (b.fs - a.fs)];
    return { y, fP, fA, fE, dP: d.p[1] - d.p[0], dROA: b.roa - a.roa, dROE: b.roe - a.roe };
  }

  // ---------- formatting ----------
  const nf = (x, d = 0) => !isFinite(x) ? '—' : x.toLocaleString('ru-RU', { minimumFractionDigits: d, maximumFractionDigits: d }).replace(/ /g, ' ').replace(',', '.');
  const pc = (x, d = 1) => !isFinite(x) ? '—' : nf(x * 100, d) + '%';
  const sg = (x, d = 0) => !isFinite(x) ? '—' : (x > 0 ? '+' : x < 0 ? '−' : '') + nf(Math.abs(x), d);

  // ---------- auto-written conclusions (Armenian) ----------
  function textMargins(r) {
    const t = [];
    t.push(`Համախառն շահույթի մարժան ${pc(r.gm)} է՝ հասույթի յուրաքանչյուր 100 դրամից ${nf(r.gm * 100, 1)}-ը մնում է ինքնարժեքը ծածկելուց հետո${r.gm >= 0.3 ? ', ինչը լավ ցուցանիշ է' : ', ինչը ցածր է և վկայում է բարձր ինքնարժեքի մասին'}։`);
    t.push(`Գործառնական մարժան ${pc(r.om)} է․ գործառնական, վարչական և R&D ծախսերը կազմում են հասույթի ${pc(r.costShare)}-ը${r.om < 0.1 ? ' և «ուտում» են շահույթի մեծ մասը' : ''}։`);
    t.push(`Զուտ շահույթի մարժան ${pc(r.nm)} է${r.nm < 0.05 ? '․ տոկոսային ծախսերն ու հարկերը զգալիորեն նվազեցնում են շահույթը' : ''}։`);
    t.push(`ROE = ${pc(r.roe)}, ROA = ${pc(r.roa)}․ Դյուպոն՝ ${pc(r.nm)} × ${nf(r.at, 3)} × ${nf(r.em, 3)} = ${pc(r.nm * r.at * r.em)}։ ${r.roe < 0.1 ? 'Սեփականատիրոջ կապիտալի եկամտաբերությունը ցածր է։' : 'Սեփական կապիտալը օգտագործվում է արդյունավետ։'}`);
    return t;
  }
  function recMargins(r) {
    const t = [];
    if (r.om < 0.1) t.push('Կրճատել գործառնական և վարչական ծախսերը (ավտոմատացում, գնումների վերանայում)՝ գործառնական մարժան բարձրացնելու համար։');
    if (r.nm < r.om * 0.6) t.push('Վերաֆինանսավորել կամ մասամբ մարել վարկերը, որպեսզի նվազեն տոկոսային ծախսերը։');
    if (r.at < 1) t.push('Բարձրացնել ակտիվների շրջանառությունը՝ վաճառել չօգտագործվող ակտիվները, կրճատել պաշարները։');
    if (r.gm < 0.3) t.push('Վերանայել գնագոյացումը և մատակարարների պայմանները՝ համախառն մարժան բարձրացնելու համար։');
    t.push('Պարբերաբար համեմատել մարժաները ճյուղի միջինի հետ և վերահսկել ծախսերի աճը հասույթի աճի համեմատ։');
    return t;
  }
  function textLiq(L, y) {
    const t = [];
    L.forEach((r, i) => {
      const bad = ['Ա1 < Պ1', 'Ա2 < Պ2', 'Ա3 < Պ3', 'Ա4 > Պ4'].filter((_, j) => !r.ok[j]);
      t.push(`${y[i]}թ. հաշվեկշիռը ${r.abs ? 'բացարձակ իրացվելի է․ բոլոր չորս պայմանները կատարված են' : 'բացարձակ իրացվելի չէ․ խախտված է՝ ' + bad.join(', ')}։ Ընթացիկ իրացվելիություն՝ ${sg(r.cur)}, հեռանկարային՝ ${sg(r.persp)}։`);
    });
    const [a, b] = L, d = (x, n) => (x >= n ? 'նորմայից բարձր' : 'նորմայից ցածր');
    t.push(`Գործակիցներ՝ ԳԲԻ ${nf(a.k1, 3)} → ${nf(b.k1, 3)} (${d(b.k1, 0.2)}), ԳԱԻ ${nf(a.k2, 3)} → ${nf(b.k2, 3)} (${d(b.k2, 1)}), ԳԸԻ ${nf(a.k3, 3)} → ${nf(b.k3, 3)} (${d(b.k3, 2)})։${b.k3 > 3 ? ' Շատ բարձր գործակիցները կարող են նշանակել չօգտագործվող («սառեցված») միջոցներ։' : ''}`);
    return t;
  }
  function textStab(S, y) {
    const t = S.map((r, i) => `${y[i]}թ. ΔԳ(1) = ${sg(r.g[0])}, ΔԳ(2) = ${sg(r.g[1])}, ΔԳ(3) = ${sg(r.g[2])} → «${r.type}»։`);
    const [a, b] = S, bad = [];
    if (b.k.ind < 0.5) bad.push(`անկախությունը ${nf(b.k.ind, 3)} < 0.5`);
    if (b.k.dep > 0.5) bad.push(`կախվածությունը ${nf(b.k.dep, 3)} > 0.5`);
    if (b.k.risk > 1) bad.push(`ֆինանսական ռիսկը ${nf(b.k.risk, 3)} > 1`);
    if (b.k.sinv < 0.7) bad.push(`պաշարների ապահովվածությունը ${nf(b.k.sinv, 3)} < 0.7`);
    if (b.k.mob < 0.5) bad.push(`շարժունակությունը ${nf(b.k.mob, 3)} < 0.5`);
    t.push(bad.length ? `${y[1]}թ. նորմայից դուրս են՝ ${bad.join(', ')}։` : `${y[1]}թ. բոլոր հիմնական գործակիցները նորմայի սահմաններում են։`);
    t.push(`Անկախության գործակիցը ${b.k.ind >= a.k.ind ? 'աճել' : 'նվազել'} է ${nf(a.k.ind, 3)} → ${nf(b.k.ind, 3)}, ռիսկի գործակիցը՝ ${nf(a.k.risk, 3)} → ${nf(b.k.risk, 3)}։`);
    return t;
  }
  const KN = ['K1', 'K2', 'K3', 'K4', 'K5', 'K6'];
  function textCred(C, y) {
    const t = C.map((r, i) => `${y[i]}թ. S = ${nf(r.S, 2)}${r.downgraded ? `, սակայն K5 = ${nf(r.K[4], 3)} չի բավարարում ${r.raw}-ին կարգի պայմանին, ուստի` : ' →'} ${r.cls}-րդ կարգ՝ «${r.txt}»։`);
    const [a, b] = C, worse = KN.filter((_, j) => b.C[j] > a.C[j]), better = KN.filter((_, j) => b.C[j] < a.C[j]);
    if (worse.length) t.push(`Վատացել են՝ ${worse.map(k => `${k} (${nf(a.K[KN.indexOf(k)], 3)} → ${nf(b.K[KN.indexOf(k)], 3)})`).join(', ')}։`);
    if (better.length) t.push(`Բարելավվել են՝ ${better.join(', ')}։`);
    t.push(b.cls === 1 ? 'Ընկերությունը վստահելի վարկառու է։' : `1-ին կարգին անցնելու համար պետք է ${b.C[4] > 1 ? 'բարձրացնել իրացման շահութաբերությունը մինչև 10%, ' : ''}${b.C[2] > 1 ? 'բարձրացնել ընթացիկ իրացվելիությունը մինչև 1.5, ' : ''}${b.C[3] > 1 ? 'ամրապնդել սեփական կապիտալը, ' : ''}և հետևել S-ի դինամիկային։`);
    return t;
  }
  function textProf(P, d, y) {
    const names = ['ընթացիկ ակտիվների միջին արժեքի', 'իրացման շահութաբերության', 'ընթացիկ ակտիվների շրջանառելիության'];
    const t = [`Շահույթը ${P.dP >= 0 ? 'աճել' : 'նվազել'} է ${sg(P.dP)} դրամով (${nf(d.p[0])} → ${nf(d.p[1])})։ Գործոններ՝ ${names.map((n, j) => `${n} հաշվին ${sg(P.fP[j])}`).join(', ')}։`];
    const best = P.fP.indexOf(Math.max(...P.fP)), worst = P.fP.indexOf(Math.min(...P.fP));
    t.push(`Գլխավոր դրական գործոնը ${names[best]} փոփոխությունն է${P.fP[worst] < 0 ? `, բացասականը՝ ${names[worst]}` : ''}։`);
    t.push(`ROA ${nf(P.y[0].roa, 4)} → ${nf(P.y[1].roa, 4)} (${sg(P.dROA, 4)})․ ${sg(P.fA[0], 4)} իրացման շահութաբերության, ${sg(P.fA[1], 4)} ակտիվների շրջանառելիության հաշվին։`);
    t.push(`ROE ${nf(P.y[0].roe, 4)} → ${nf(P.y[1].roe, 4)} (${sg(P.dROE, 4)})․ ${sg(P.fE[0], 4)} շահութաբերության, ${sg(P.fE[1], 4)} շրջանառելիության, ${sg(P.fE[2], 4)} կապիտալի կառուցվածքի հաշվին։`);
    return t;
  }
  G.T12 = { DEF, clone, margins, liquidity, stability, credit, profit, STAB_NORM, W, nf, pc, sg, textMargins, recMargins, textLiq, textStab, textCred, textProf, CLASS_TXT };
})(window);
