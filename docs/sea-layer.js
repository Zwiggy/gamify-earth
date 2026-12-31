/* Water temperature: the sea, and lakes and rivers (their key has .l at the end, as in FI.l). The visitor's browser asks the weather service for its stations, so there is no server and no scheduled job. Address: #WATER or #WATER-FI (the old #SEA works too)
To add a country's live stations: append one entry to NETS. It must be open data, need no key, and allow web pages to read it.
If the service publishes only once a day, add daily: 1; the map then takes the newest reading of the last three days and says how old it is.
get(from, to) resolves to [[milliseconds, station id as in sea/XX/stations.csv or lakes/XX/stations.csv, name, lat, lon, degrees C], ...]. */
window.SEAS = (() => {
const MIN = 6e4, HOUR = 36e5, iso = t => new Date(t).toISOString().slice(0, 19) + 'Z';
const D = {...SEA.c, ...Object.fromEntries(Object.entries(SEA.lakes).map(([k, c]) => [k + '.l', c]))}, fresh = k => k.endsWith('.l');
const NETS = {FI: {async get(a, b) {
  const one = async (q, p) => { const r = await fetch(`https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::${q}::multipointcoverage&parameters=${p}&timestep=60&starttime=${iso(a)}&endtime=${iso(b)}`, {signal: AbortSignal.timeout(45000)}); if (!r.ok) throw Error('HTTP ' + r.status); const s = await r.text();
    const cut = m => { const i = s.indexOf(m); return i < 0 ? [] : s.slice(s.indexOf('>', i) + 1, s.indexOf('</', i)).split('\n').map(l => l.trim()).filter(Boolean).map(l => l.split(/\s+/).map(Number)) }, pos = cut('<gmlcov:positions'), v = cut('doubleOrNilReasonTupleList'); if (pos.length !== v.length) throw Error('unexpected answer');
    const at = {}; for (const m of s.matchAll(/<gml:Point gml:id="point-(\d+)"[\s\S]*?<gml:name>([^<]*)<\/gml:name>\s*<gml:pos>\s*([\d.]+)\s+([\d.]+)/g)) at[+m[3] + ',' + +m[4]] = [m[1], m[2]];
    return pos.map((q, i) => [q[2] * 1000, ...(at[q[0] + ',' + q[1]] || ['', '']), q[0], q[1], v[i][0]]) };
  const R = await Promise.allSettled([one('mareograph', 'TW_PT1H_AVG'), one('wave', 'TWATER')]); if (R.every(r => r.status !== 'fulfilled')) throw R[0].reason; return R.flatMap(r => r.status === 'fulfilled' ? r.value : []) }}, EE: {daily: 1, async get(a, b) {
  const q = `https://keskkonnaandmed.envir.ee/f_hydroseire?select=jaam_kood,jaam_nimi,jaam_laiuskraad,jaam_pikkuskraad,timeline_ts_utc,vaartus&aegrida_nimi=eq.WT%20avg&jaam_taisnimi=like.*ranniku*&timeline_ts_utc=gte.${iso(a).slice(0, 19)}&timeline_ts_utc=lt.${iso(b).slice(0, 19)}&order=timeline_ts_utc.asc`;
  const r = await fetch(q, {signal: AbortSignal.timeout(45000)}); if (!r.ok) throw Error('HTTP ' + r.status);
  const d = await r.json();
  return d.filter(x => x.vaartus != null).map(x => [Date.parse(x.timeline_ts_utc + 'Z'), String(x.jaam_kood), x.jaam_nimi, x.jaam_laiuskraad, x.jaam_pikkuskraad, x.vaartus]) }}, 'FI.l': {daily: 1, async get(a, b) {
  const r = await fetch(`https://rajapinnat.ymparisto.fi/api/Hydrologiarajapinta/1.1/odata/LampoPintavesi?$filter=${encodeURIComponent(`Aika ge datetime'${iso(a).slice(0, 10)}T00:00:00'`)}&$orderby=Aika`, {headers: {Accept: 'application/json'}, signal: AbortSignal.timeout(45000)}); if (!r.ok) throw Error('HTTP ' + r.status);
  const at = Object.fromEntries((D['FI.l'].st || []).map(s => [s.i, s])); return (await r.json()).value.filter(q => at[q.Paikka_Id]).map(q => { const s = at[q.Paikka_Id]; return [Date.parse(q.Aika + 'Z') + 6 * HOUR, s.i, s.n, s.y, s.x, +q.Arvo] }) }}};
let now = {}, last = 0, next = 0, fails = 0, busy = false, hit = null;
/* What is usual today: between the middles of the ten-day stretches */
function usual(s, t = Date.now()) { if (!s.m) return null; const d = new Date(t), p = d.getUTCMonth() * 3 + Math.min(2.99, (d.getUTCDate() - 1) / 10) - .5, i = Math.floor(p), f = p - i, a = s.m[(i + 36) % 36], b = s.m[(i + 1) % 36]; return a && b ? a.map((q, j) => q * (1 - f) + b[j] * f) : a || b }
const all = () => Object.keys(D).flatMap(k => { const L = (D[k].st || []).map(s => ({...s, k})), have = new Set(L.map(s => s.i)); for (const i in now[k] || {}) if (!have.has(i)) { const n = now[k][i]; L.push({i, k, n: n.n, y: n.y, x: n.x}) } return L.map(s => { const n = (now[k] || {})[s.i]; return n ? {...s, y: n.y, x: n.x, now: n} : s }) });
const word = (v, u) => !u ? '' : v > u[2] ? 'much warmer than usual' : v < u[1] ? 'much colder than usual' : Math.abs(v - u[0]) < .5 ? 'as usual' : v > u[0] ? 'a little warmer than usual' : 'a little colder than usual', hue = (v, u) => !u ? '#c3ccd6' : v > u[2] ? '#ff7a45' : v < u[1] ? '#4aa3ff' : Math.abs(v - u[0]) < .5 ? '#dfe6ee' : v > u[0] ? '#ffc38f' : '#a9d2ff';
const deg = v => (Math.abs(v) < .05 ? 0 : v).toFixed(1).replace('-', '−'), name = s => s.n.replace('aaltopoiju', '(wave buoy)').trim(), hm = t => new Date(t).toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'}), dm = t => new Date(t).getDate() + ' ' + MON[new Date(t).getMonth()] + ' at ' + hm(t), slow = s => NETS[s.k] && NETS[s.k].daily;
async function load() {
  if (busy || MODE !== 's' || document.hidden || Date.now() < next) return; busy = true; const T = Date.now();
  const R = await Promise.allSettled(Object.keys(NETS).map(k => NETS[k].get(T - (NETS[k].daily ? 72 : 6) * HOUR, T).then(L => [k, L]))); let ok = false;
  for (const r of R) { if (r.status !== 'fulfilled') { console.warn('sea', r.reason && r.reason.message); continue } const [k, L] = r.value, o = {}; L.forEach(p => { if (p[1] && isFinite(p[5]) && p[5] >= -1 && p[5] <= 32 && (!o[p[1]] || o[p[1]].t < p[0])) o[p[1]] = {t: p[0], n: p[2], y: p[3], x: p[4], c: p[5]} }); now[k] = o; ok = true }
  if (ok) { last = T; fails = 0 } else fails++; busy = false; next = Date.now() + (ok ? 10 : Math.min(30, 2 ** fails)) * MIN; show();
}
function show() {
  if (MODE !== 's') return; const A = all().filter(s => s.now), L = A.filter(s => !slow(s)), D = A.length - L.length;
  $('live').innerHTML = !last ? (fails ? 'Live stations: no answer, trying again' : 'Loading live stations…') : `<i style="background:#ffb27d"></i> Live: ${L.length} stations${L.length ? `<br>Newest: ${hm(Math.max(...L.map(s => s.now.t)))}` : ''}${D ? `<br>Once a day: ${D} stations` : ''}${fails ? '<br>No new answer just now' : ''}`;
  $('card').innerHTML = card(sel); wire(); draw();
}
/* A station's usual year, with the present as a dot */
function year(s) {
  const w = 300, h = 110, v = s.m.filter(Boolean).flat().concat(s.now ? [s.now.c] : []), hi = Math.ceil(Math.max(...v) / 5) * 5, lo = Math.min(0, Math.floor(Math.min(...v))), px = i => 22 + (i + .5) * (w - 26) / 36, py = c => 6 + (hi - c) / (hi - lo) * (h - 24);
  const run = []; s.m.forEach((q, i) => { if (!q) return; if (i && s.m[i - 1]) run[run.length - 1].push(i); else run.push([i]) }); const d = new Date, p = d.getMonth() * 3 + Math.min(2.99, (d.getDate() - 1) / 10) - .5;
  return `<svg viewBox="0 0 ${w} ${h}" width="100%" role="img" aria-label="The usual temperature through the year">${[0, hi / 2, hi].map(c => `<line x1="22" x2="${w}" y1="${py(c)}" y2="${py(c)}" stroke="#26303b"/><text x="0" y="${py(c) + 4}" fill="#9aa7b4" font-size="10">${c}°</text>`).join('')}${run.map(r => `<polygon points="${r.map(i => px(i) + ',' + py(s.m[i][2])).concat([...r].reverse().map(i => px(i) + ',' + py(s.m[i][1]))).join(' ')}" fill="#3d6d9966"/><polyline points="${r.map(i => px(i) + ',' + py(s.m[i][0])).join(' ')}" fill="none" stroke="#8fc6ff" stroke-width="2"/>`).join('')}${s.now ? `<circle cx="${px(p)}" cy="${py(s.now.c)}" r="5" fill="${hue(s.now.c, usual(s))}" stroke="#fff" stroke-width="1.5"/>` : ''}${'JFMAMJJASOND'.split('').map((m, i) => `<text x="${px(i * 3 + 1) - 3}" y="${h - 3}" fill="#9aa7b4" font-size="10">${m}</text>`).join('')}</svg>`;
}
function years(Y) { const m = Math.max(...Y.map(y => Math.abs(y[1]))), a = Y[0][0], n = Y[Y.length - 1][0] - a + 1, w = 300 / n; return `<svg viewBox="0 0 300 92" width="100%" role="img" aria-label="Each August against the average one">${Y.map(([y, v]) => `<rect x="${(y - a) * w}" width="${w * .8}" y="${v > 0 ? 40 - 38 * v / m : 40}" height="${Math.max(.5, 38 * Math.abs(v) / m)}" fill="${v > 0 ? '#f2a33a' : '#5aa9e6'}"><title>${y}: ${v > 0 ? '+' : ''}${deg(v)} °C</title></rect>`).join('')}<text x="0" y="90" fill="#9aa7b4" font-size="10">${a}</text><text x="276" y="90" fill="#9aa7b4" font-size="10">${a + n - 1}</text></svg>` }
const line = s => { const u = usual(s); return `<tr><td><button data-w="${s.k}/${esc(s.i)}">${esc(name(s))}</button><td>${s.now ? `<b style="color:${hue(s.now.c, u)}">${deg(s.now.c)}°</b>` : ''}<td>${u ? deg(u[0]) + '°' : ''}</tr>` };
function card(k) {
  if (hit) { const s = all().find(s => s.k === hit[0] && s.i === hit[1]); if (s) { const u = usual(s); return `<h2>${esc(name(s))}</h2>${s.now ? `<p>The ${fresh(s.k) ? 'water' : 'sea'} ${slow(s) ? 'was' : 'is'} <b>${deg(s.now.c)} °C</b>${u ? `, ${word(s.now.c, u)}` : ''}. Measured ${fresh(s.k) ? 'on ' + new Date(s.now.t).getDate() + ' ' + MON[new Date(s.now.t).getMonth()] : slow(s) ? 'on ' + dm(s.now.t) : 'at ' + hm(s.now.t)}, your time.${fresh(s.k) ? ' Read once a day, in the morning.' : slow(s) ? ' This service publishes once a day.' : ''}</p>` : `<p>No reading in the last ${slow(s) ? '3 days' : '6 hours'}. ${fresh(s.k) && +s.l < new Date().getFullYear() - 1 ? `This place was measured until ${s.l}.` : 'Some stations rest for the winter.'}</p>`}${u ? `<p>Usual at this time of year: ${deg(u[0])} °C. Eight days in ten are between ${deg(u[1])} and ${deg(u[2])}.</p>` : ''}${s.m && s.m.some(Boolean) ? year(s) + `<p class="d">The line is the usual year, the band holds eight days in ten, the dot is the newest reading. From ${s.f} to ${s.l}.</p>` : '<p class="d">A new station: too few years to say what is usual.</p>'}<p><button id="wback">Back</button></p><p class="d">Data: ${esc((D[s.k] || {}).a)}</p>` } }
  if (!k) return `<h2>How warm is the water?</h2><p>Circles are stations in the sea, lakes and rivers, with the newest temperature. Orange is warmer than usual for the time of year, blue is colder, white is as usual. A dark circle has no reading just now: most lake stations rest while the lakes are frozen.</p><p>The small squares show a usual August: yellow is warm, blue is cool.</p><p>Bring your own country's sea, lakes and rivers.</p><p><button class="go" id="cp">Copy the task for your agent</button></p>`;
  const e = E[k], bars = c => `<div class="lv">${[1, 2, 3, 4, 5].map(i => `<i class="${i <= c.l ? 'on' : ''}"></i>`).join('')}</div>`; let h = `<h2>${esc(e.n)}</h2>`;
  for (const [q, what, dir] of [[k, 'Sea', 'sea'], [k + '.l', 'Lakes and rivers', 'lakes']]) { const c = D[q]; if (!c) continue;
    h += `<h3>${what}: level ${c.l} of 5</h3>${bars(c)}`; if (c.w) h += `<p>${esc(c.w)}</p>`; if (c.yr) h += `<p class="d">Each bar is one August, against the average one.</p>${years(c.yr)}`;
    const L = c.st ? all().filter(s => s.k === q && (s.now || s.m)) : [], rest = dir === 'lakes' ? L.filter(s => !s.now && +s.l >= new Date().getFullYear() - 1) : [];
    if (c.st) h += `<table class="s"><tr><th>Station<th>${slow({k: q}) ? 'Newest' : 'Now'}<th>Usual</tr>${L.filter(s => dir === 'sea' || s.now).concat(rest).sort((a, b) => (dir === 'lakes' ? !!b.now - !!a.now : 0) || b.y - a.y).map(line).join('')}</table>`;
    h += `<p class="d">${esc(c.p)}. Data: ${esc(c.a)}</p><p><a class="b" href="${REPO}/tree/main/${dir}/${k}">Files and test</a></p>` }
  const s = D[k], l = D[k + '.l']; if (!s && !l) h += `<p>Nobody has brought this country's water yet: sea, lakes or rivers.</p>`; else if (!l) h += `<p>Its lakes and rivers are still open.</p>`; else if (!s) h += `<p>If it has a coast, its sea is still open.</p>`;
  if (!s || !l || s.l < 5 || l.l < 5) h += `<p><button class="go" id="cp">Copy the task for your agent</button></p>`; return h;
}
const prompt = k => `Read SEA.md in ${REPO}. ${k ? `Bring the water temperatures of ${E[k].n} (${k}): ${SEA.c[k] ? '' : 'its sea' + (SEA.lakes[k] ? '' : ', or ')}${SEA.lakes[k] ? '' : 'its lakes and rivers'}` : 'Pick a country with no water temperatures yet, find its open measurements'} and take it as many levels up as you can. Ask me before you create an account, accept terms, or open a pull request.`;
function choose(k, i) { hit = [k, i]; const s = all().find(s => s.k === k && s.i === i); sel = k.slice(0, 2); if (s && z < 40) { z = 45; ox = (W - (W > 760 ? 360 : 0)) / 2 - s.x * z; oy = H / 2 + M(s.y) * z } show() }
function wire() { document.querySelectorAll('[data-w]').forEach(b => { b.onclick = () => { const [k, i] = b.dataset.w.split('/'); choose(k, i); scrollTo({top: 0, behavior: 'smooth'}) } }); if ($('wback')) $('wback').onclick = () => { hit = null; show() }; task(sel, prompt(sel)) }
const RAMP = [[0, 34, 87], [60, 77, 110], [124, 123, 120], [188, 175, 111], [255, 234, 70]], ramp = v => { v = Math.max(0, Math.min(.999, v)) * 4; const i = v | 0, f = v - i; return `rgb(${RAMP[i].map((q, j) => Math.round(q + (RAMP[i + 1][j] - q) * f))})` };
return {
  show() { show(); load() }, card(k) { hit = null; setTimeout(() => { if (MODE === 's') wire() }); return card(k) },
  count() { const n = new Set(Object.keys(D).filter(k => D[k].l >= 3).map(k => k.slice(0, 2))).size; return `Water temperature: ${n} of ${K.length} countries and territories measured` },
  page() { $('speople').innerHTML = '<tr><th>Player<th>Agent<th>Countries<th>Points</tr>' + SEA.people.map(p => `<tr><td>${esc(p.human)}<td>${esc(p.agents.join(', '))}<td>${p.countries.map(c => esc(E[c].n)).join(', ')}<td>${p.points}</tr>`).join('') },
  click(u, v) { if (MODE !== 's') return false; let b = null, m = 15; for (const s of all()) { const d = Math.hypot(X(s.x) - u, Y(s.y) - v); if (d < m) { m = d; b = s } } if (b) choose(b.k, b.i); return !!b },
  draw() {
    for (const k in D) { const c = D[k], q = c.sq || []; for (let i = 0; i < q.length; i += 3) { const u = X(q[i] / 10), v = Y(q[i + 1] / 10 + .1), w = z / 10, h = Y(q[i + 1] / 10) - v; if (u > W || v > H || u + w < 0 || v + h < 0) continue; x.fillStyle = ramp((q[i + 2] - 14) / 6); x.fillRect(u, v, Math.max(1.4, w + .3), Math.max(1.4, h + .3)) } }
    const L = all().filter(s => s.now || !fresh(s.k) || z >= 12).sort((a, b) => !!a.now - !!b.now), put = [];
    for (const s of L) { const u = X(s.x), v = Y(s.y); if (u < -20 || v < -20 || u > W + 20 || v > H + 20) continue; const r = s.now ? Math.max(3.5, Math.min(8, z * .18)) : 3; x.beginPath(); x.arc(u, v, r, 0, 7); x.fillStyle = s.now ? hue(s.now.c, usual(s)) : '#0d1117'; x.fill(); x.strokeStyle = s.now ? '#0d1117' : '#9aa7b4'; x.lineWidth = s.now ? 1.5 : 1; x.stroke();
      if (hit && hit[0] === s.k && hit[1] === s.i) { x.strokeStyle = '#ffffff'; x.lineWidth = 2; x.beginPath(); x.arc(u, v, r + 4, 0, 7); x.stroke() }
      if (s.now && z > 14) { const t = deg(s.now.c) + '°' + (z > 70 ? '  ' + name(s) : ''); x.font = '600 13px system-ui,sans-serif'; const w = x.measureText(t).width, a = [u + r + 4, v - 8, u + r + 4 + w, v + 8]; if (put.some(p => a[0] < p[2] && a[2] > p[0] && a[1] < p[3] && a[3] > p[1])) continue; put.push(a); x.fillStyle = '#ffffff'; x.shadowColor = '#0d1117'; x.shadowBlur = 5; x.fillText(t, u + r + 4, v + 5); x.shadowBlur = 0 } }
  },
  load,
  /* Show a country's own stations, or false if it has none */
  fit(k) { const L = [...(D[k] || {}).st || [], ...(D[k + '.l'] || {}).st || []]; if (!L.length) return false; const a = L.map(s => s.x), b = L.map(s => s.y); fit([Math.min(...a) - 1, Math.min(...b) - .4, Math.max(...a) + 1, Math.max(...b) + .4], 1); return true }
};
})();
SEAS.page(); setInterval(() => SEAS.load(), 15000);
