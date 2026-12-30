/* The aurora layer. The visitor's browser asks NOAA for the live oval and storm strength, and the Finnish weather service
for its stations, so there is no server and no scheduled job.
To add a country's live stations: append one entry to NETS. It must be open data, need no key, and allow web pages to read it.
get(from, to) resolves to [[milliseconds, lat, lon, north part of the field in nT], ...], one value every 10 minutes. */
window.AUR = (() => {
const MIN = 6e4, HOUR = 36e5, SWPC = 'https://services.swpc.noaa.gov/', iso = t => new Date(t).toISOString().slice(0, 19) + 'Z';
const ask = async u => { const r = await fetch(u, {signal: AbortSignal.timeout(45000)}); if (!r.ok) throw Error('HTTP ' + r.status); return r.text() };
const NETS = {FI: {name: 'Finnish Meteorological Institute', async get(a, b) {
  const s = await ask('https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::magnetometer::simple&parameters=MAGNX_PT1M_AVG&timestep=10&starttime=' + iso(a) + '&endtime=' + iso(b));
  return [...s.matchAll(/<gml:pos>([\d.]+) ([\d.]+)\s*<\/gml:pos>[\s\S]*?<BsWfs:Time>([^<]+)<\/BsWfs:Time>[\s\S]*?ParameterValue>([^<]+)</g)].map(m => [Date.parse(m[3]), +m[1], +m[2], +m[4]]).filter(p => isFinite(p[3]));
}}};
let G = null, pic = null, when = 0, kp = null, fail = 0, next = 0, busy = false, now = {};
/* Height of the sun in degrees, good to about a degree */
function sun(lat, lon, t) { const d = t / 864e5 - 10957.5, r = Math.PI / 180, g = (357.53 + .98560028 * d) * r, L = (280.46 + .98564736 * d + 1.915 * Math.sin(g) + .02 * Math.sin(2 * g)) * r, e = 23.44 * r;
  const dec = Math.asin(Math.sin(e) * Math.sin(L)), ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), H = (280.46 + 360.98564737 * d + lon) * r - ra;
  return Math.asin(Math.sin(lat * r) * Math.sin(dec) + Math.cos(lat * r) * Math.cos(dec) * Math.cos(H)) / r }
const val = (lon, lat) => { const a = Math.max(0, Math.min(179.999, lat + 90)), o = ((lon % 360) + 360) % 360, i = a | 0, j = o | 0, f = a - i, g = o - j, k = (j + 1) % 360; return (G[i][j] * (1 - g) + G[i][k] * g) * (1 - f) + (G[i + 1][j] * (1 - g) + G[i + 1][k] * g) * f };
/* The oval as one picture in the map's own projection. Bright where it is dark outside, faint in daylight. */
function paint() { const c = document.createElement('canvas'), w = c.width = 1080, top = M(84.9), h = c.height = Math.round(2 * top * 3), g = c.getContext('2d'), im = g.createImageData(w, h), t = Date.now();
  for (let v = 0; v < h; v++) { const lat = Mi(top - (v + .5) / 3); if (Math.abs(lat) < 35) continue;
    for (let u = 0; u < w; u++) { const lon = (u + .5) / 3 - 180, p = val(lon, lat); if (p < 2) continue;
      const q = Math.min(1, p / 60), n = Math.max(0, Math.min(1, -sun(lat, lon, t) / 9)), i = 4 * (v * w + u);
      im.data[i] = 40 + 150 * q * q; im.data[i + 1] = 200 + 55 * q; im.data[i + 2] = 130 + 40 * q; im.data[i + 3] = 255 * .9 * Math.pow(Math.max(0, Math.min(1, (p - 2) / 45)), .75) * (.25 + .75 * n) } }
  g.putImageData(im, 0, 0); pic = c }
async function load() { if (busy || Date.now() < next) return; busy = true;
  const T = Date.now(), R = await Promise.allSettled([ask(SWPC + 'json/ovation_aurora_latest.json').then(JSON.parse), ask(SWPC + 'products/noaa-planetary-k-index.json').then(JSON.parse), ...Object.keys(NETS).map(k => NETS[k].get(T - 80 * MIN, T).then(L => [k, L]))]);
  if (R[0].status === 'fulfilled') { const o = R[0].value; G = [...Array(181)].map(() => new Float32Array(360)); o.coordinates.forEach(([a, b, p]) => { G[b + 90][a % 360] = p }); when = Date.parse(o['Forecast Time']); fail = 0; paint() } else fail++;
  if (R[1].status === 'fulfilled') { const l = R[1].value.slice(-1)[0]; kp = l && isFinite(l.Kp) ? +l.Kp : null }
  R.slice(2).forEach(r => { if (r.status !== 'fulfilled') return; const [k, L] = r.value, by = {}; L.forEach(p => (by[p[1].toFixed(2) + ',' + p[2].toFixed(2)] = by[p[1].toFixed(2) + ',' + p[2].toFixed(2)] || []).push(p));
    now[k] = {}; for (const q in by) { const P = by[q].sort((a, b) => a[0] - b[0]).slice(-6), v = P.map(p => p[3]); if (P.length > 4 && T - P[P.length - 1][0] < HOUR) now[k][q] = {d: Math.round(Math.max(...v) - Math.min(...v)), t: P[P.length - 1][0]} }
    /* A big swing that neither of the two nearest stations feels is a fault, not aurora */
    const Q = Object.keys(now[k]).map(q => [q, ...q.split(',').map(Number)]), out = Q.filter(([q, y, o]) => { const n = Q.filter(r => r[0] !== q).sort((r, s) => Math.hypot(r[1] - y, (r[2] - o) / 2.4) - Math.hypot(s[1] - y, (s[2] - o) / 2.4)).slice(0, 2).map(r => now[k][r[0]].d), d = now[k][q].d; return n.length && d >= 100 && d > 5 * Math.max(...n) });
    out.forEach(r => delete now[k][r[0]]) });
  busy = false; next = Date.now() + (fail ? Math.min(30, 2 ** fail) : 5) * MIN; show() }
const live = (k, s) => (now[k] || {})[s.y.toFixed(2) + ',' + s.x.toFixed(2)];
const word = d => d < 50 ? 'quiet' : d < 100 ? 'unsettled' : d < 300 ? 'active' : 'storm', hue = d => d < 50 ? '#7d8b99' : d < 100 ? '#e6d06a' : d < 300 ? '#ff9d4a' : '#ff5d6c';
const top = k => { let m = null; if (G) { for (const b of E[k].b) for (let a = Math.floor(b[1]) + .5; a < b[3]; a++) for (let o = Math.floor(b[0]) + .5; o < b[2]; o++) if (at(X(o), Y(a), {[k]: E[k]})) { const p = val(o, a); if (!m || p > m[0]) m = [p, a, o] } if (!m) { const b = E[k].w, a = (b[1] + b[3]) / 2, o = (b[0] + b[2]) / 2; m = [val(o, a), a, o] } } return m };
const hm = t => new Date(t).toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
const kpw = k => k < 4 ? 'quiet' : k < 5 ? 'unsettled' : k < 6 ? 'small storm' : k < 7 ? 'moderate storm' : k < 8 ? 'strong storm' : 'great storm';
function show() { if (MODE !== 'a') return;
  $('live').innerHTML = !G ? (fail ? 'Live aurora: no answer, trying again' : 'Loading live aurora…') : `<i style="background:#7dffb0"></i> Forecast for ${hm(when)}${kp !== null ? `<br>Storm strength (Kp) ${kp.toFixed(1)} of 9: ${kpw(kp)}` : ''}${fail ? '<br>No new answer just now' : ''}`;
  draw(); if (!sel || E[sel]) card(sel) }
const bars = (v, L, name) => { const m = Math.max(...v.map(q => q || 0), .1); return `<div class="bars" role="img" aria-label="${name}">${v.map((q, i) => `<i title="${L(i)}: ${q === null ? 'no data' : q + ' %'}" style="height:${Math.max(2, 44 * (q || 0) / m)}px"></i>`).join('')}</div>` };
return {
  load, show,
  draw() {
    if (pic) { const t = M(84.9); x.globalCompositeOperation = 'screen'; x.imageSmoothingEnabled = true; x.drawImage(pic, X(-180), oy - t * z, 360 * z, 2 * t * z); x.globalCompositeOperation = 'source-over' }
    const S = AURORA.seen; for (let i = 0; i < S.length; i += 3) { const u = X(S[i]), v = Y(S[i + 1] + 1), w = z, h = Y(S[i + 1]) - v; if (u > W || v > H || u + w < 0 || v + h < 0) continue; const r = Math.max(.9, Math.min(z * .42, 1 + Math.sqrt(S[i + 2]) * z / 22)); x.fillStyle = 'rgba(214,170,255,.75)'; x.beginPath(); x.arc(u + w / 2, v + h / 2, r, 0, 7); x.fill() }
    for (const k in AURORA.c) { const c = AURORA.c[k]; if (!c.st) continue; path(E[k]); x.strokeStyle = '#b9ffd6'; x.lineWidth = 1.2; x.stroke();
      c.st.forEach(s => { const n = live(k, s), u = X(s.x), v = Y(s.y), r = Math.max(3, Math.min(9, z * .5)); x.beginPath(); x.arc(u, v, r, 0, 7); x.fillStyle = n ? hue(n.d) : '#0d1117'; x.fill(); x.strokeStyle = '#ffffff'; x.lineWidth = 1.5; x.stroke();
        if (z > 14) { x.font = '13px system-ui,sans-serif'; x.fillStyle = '#ffffff'; x.shadowColor = '#0d1117'; x.shadowBlur = 5; x.fillText(s.n + (n ? '  ' + n.d + ' nT' : ''), u + r + 5, v + 4); x.shadowBlur = 0 } }) }
  },
  card(k) {
    if (!k) return `<h2>Where the aurora is now</h2><p>Green is the chance of aurora overhead in the next hour or so. It is bright where the sky is dark and faint in daylight.</p><p>Purple dots are people who saw it, 2014-2025: bigger for more nights.</p><p>White rings are stations that feel the aurora's electric currents. Finland's are the first. Bring your own country's.</p>`;
    const e = E[k], c = AURORA.c[k] || {l: 0}, b = AURORA.by[k], t = top(k); let h = `<h2>${esc(e.n)}</h2><div class="lv">${[1, 2, 3, 4, 5].map(i => `<i class="${i <= c.l ? 'on' : ''}"></i>`).join('')}</div><p>Aurora level ${c.l} of 5: ${LEVELS[c.l]}</p>`;
    if (t) { const s = sun(t[1], t[2], Date.now()); h += `<p>Now: ${t[0] < 1 ? 'no aurora expected overhead' : `<b>${Math.round(t[0])} %</b> chance overhead, where it is highest`}${t[0] >= 1 ? s > 0 ? ', but the sun is up there' : s > -6 ? ', but it is still twilight there' : ', and it is dark there' : ''}. Cloud is not counted.</p>` }
    h += `<p>${b ? `People reported aurora ${b[0].toLocaleString('en')} times on ${b[1].toLocaleString('en')} nights, 2014-2025.` : 'Nobody has reported aurora to Aurorasaurus from here, 2014-2025.'}</p>`;
    if (c.st) { const l = c.st.some(s => live(k, s)); h += `<table class="s"><tr><th>Station${l ? '<th>Last hour' : ''}<th>Active hours</tr>` + c.st.map(s => { const n = live(k, s); return `<tr><td>${esc(s.n)}${l ? `<td>${n ? `<b style="color:${hue(n.d)}">${n.d} nT</b> ${word(n.d)}` : 'no answer'}` : ''}<td>${(100 * s.a / s.t).toFixed(1)} %</tr>` }).join('') + '</table>';
      const s = c.st[0], g = c.st.reduce((a, s) => a.map((q, i) => q + (s.h[i] || 0) / c.st.length), Array(24).fill(0)).map(q => +q.toFixed(1)), m = c.st.reduce((a, s) => a.map((q, i) => q + (s.m[i] || 0) / c.st.length), Array(12).fill(0)).map(q => +q.toFixed(1));
      h += `<p class="d">An hour is active when the north part of the field swings by at least 100 nT (nanotesla). ${esc(c.p)}. Seen every minute, about twice as many hours would count.</p><p>By hour of the day, UTC</p>${bars(g, i => String(i).padStart(2, '0') + ':00', 'Active hours by hour of the day')}<div class="ax"><span>0</span><span>6</span><span>12</span><span>18</span><span>23</span></div><p>By month</p>${bars(m, i => MON[i], 'Active hours by month')}<div class="ax"><span>Jan</span><span>Dec</span></div><p class="d">Data: ${esc(c.a)}</p><p><a class="b" href="${REPO}/tree/main/aurora/${k}">Files and test</a></p>` }
    if (c.l < 5) h += `<p><button class="go" id="cp">Copy the task for your agent</button></p>`;
    return h },
  prompt: k => `Read AURORA.md in ${REPO}. ${k ? `Bring the aurora measurements of ${E[k].n} (${k})` : 'Pick a country with no aurora measurements yet, find its open magnetometer data'} and take it as many aurora levels up as you can. Ask me before you create an account, accept terms, or open a pull request.`,
  count() { const n = Object.values(AURORA.c).filter(c => c.l >= 3).length; return `Aurora: ${n} of ${K.length} countries and territories measured` },
  page() { $('apeople').innerHTML = '<tr><th>Player<th>Agent<th>Countries<th>Points</tr>' + AURORA.people.map(p => `<tr><td>${esc(p.human)}<td>${esc(p.agents.join(', '))}<td>${p.countries.map(c => esc(E[c].n)).join(', ')}<td>${p.points}</tr>`).join('');
    $('aseen').innerHTML = '<tr><th>Country<th>Nights with a report<th>Reports</tr>' + Object.keys(AURORA.by).sort((a, b) => AURORA.by[b][1] - AURORA.by[a][1]).slice(0, 20).map(k => `<tr data-c="${k}"><td><button data-c="${k}">${esc(E[k].n)}</button><td>${AURORA.by[k][1]}<td>${AURORA.by[k][0].toLocaleString('en')}</tr>`).join('');
    $('aseen').onclick = e => { const t = e.target.closest('[data-c]'); if (t) pick(t.dataset.c, 1) } }
};
})();
