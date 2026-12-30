/* Earthquakes of the last 30 days, the whole Earth, from the US Geological Survey: public domain, no key, open to web pages.
The visitor's browser asks directly: the month once, then the last day every 2 minutes. Address: #EARTHQUAKES or #EARTHQUAKES-JP.
Small quakes are only listed fully where the USGS has many stations, mostly in the United States. */
(() => {
const MIN = 6e4, DAY = 864e5, U = 'https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_';
let Q = new Map, last = 0, whole = 0, busy = false, fails = 0, wait = 0, hit = null;
const all = () => [...Q.values()].sort((a, b) => a.t - b.t), n = v => v.toLocaleString('en');
async function load() {
  if (busy || MODE !== 'q' || document.hidden || Date.now() < wait) return;
  busy = true;
  try {
    const big = Date.now() - whole > 6 * 36e5, r = await fetch(U + (big ? 'month' : 'day') + '.geojson', {signal: AbortSignal.timeout(45000)}); if (!r.ok) throw Error('HTTP ' + r.status);
    const L = (await r.json()).features.filter(f => f.properties.type === 'earthquake' && f.geometry && isFinite(f.properties.mag));
    /* The day's list replaces the day, so quakes the USGS withdraws disappear. */
    if (big) Q = new Map; else Q.forEach((q, k) => { if (q.t > Date.now() - DAY + 10 * MIN) Q.delete(k) });
    L.forEach(f => { const [lo, la, km] = f.geometry.coordinates, p = f.properties; Q.set(f.id, {id: f.id, t: p.time, lo, la, km, m: p.mag, p: p.place || 'Place not named', u: p.url, felt: p.felt, auto: p.status !== 'reviewed'}) });
    Q.forEach((q, k) => { if (q.t < Date.now() - 30 * DAY) Q.delete(k) });
    if (hit) hit = Q.get(hit.id) || null; if (big) whole = Date.now(); last = Date.now(); fails = 0; wait = Date.now() + 2 * MIN;
  } catch (e) { fails++; wait = Date.now() + Math.min(30, 2 ** fails) * MIN; console.warn('USGS', e.message) }
  busy = false; show();
}
const ago = t => { const m = Math.max(0, Math.round((Date.now() - t) / MIN)); return m < 2 ? 'just now' : m < 60 ? m + ' min ago' : m < 2880 ? Math.round(m / 60) + ' h ago' : Math.round(m / 1440) + ' days ago' };
const when = t => new Date(t).toLocaleString([], {day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit'});
const size = m => Math.max(1.6, 1.5 * 1.75 ** (m - 2.5)) * Math.min(2, Math.max(1, Math.sqrt(z / 5)));
const inside = k => all().filter(q => { const e = E[k]; let on = false; e.r.forEach((r, i) => { const b = e.b[i]; if (q.lo < b[0] || q.lo > b[2] || q.la < b[1] || q.la > b[3]) return; for (let j = 0, l = r.length - 1; j < r.length; l = j++) { const p = r[j], s = r[l]; if ((p[1] > q.la) !== (s[1] > q.la) && q.lo < (s[0] - p[0]) * (q.la - p[1]) / (s[1] - p[1]) + p[0]) on = !on } }); return on });
const row = q => `<tr data-q="${esc(q.id)}"><td><button data-q="${esc(q.id)}">${q.m.toFixed(1)}</button><td>${esc(q.p)}<td>${Math.max(0, Math.round(q.km))} km<td>${ago(q.t)}</tr>`;
function show() {
  if (MODE !== 'q') return;
  const L = all(), d = L.filter(q => q.t > Date.now() - DAY), top = L.reduce((a, b) => !a || b.m > a.m ? b : a, null);
  $('live').innerHTML = !last ? (fails ? 'Earthquakes: no answer, trying again' : 'Loading earthquakes…') : `<i style="background:#ffe08a"></i> Live, last 30 days<br>Newest: ${ago(L[L.length - 1].t)}<br>${n(d.length)} in the last 24 hours${fails ? '<br>No answer just now, trying again' : ''}`;
  $('n').textContent = last ? `${n(L.length)} earthquakes of magnitude 2.5 or more` : '';
  if (last) $('qtop').innerHTML = '<tr><th>Magnitude<th>Where<th>Depth<th>When</tr>' + L.slice().sort((a, b) => b.m - a.m).slice(0, 12).map(row).join('');
  $('card').innerHTML = card(sel); wire(); draw();
}
function card(k) {
  if (hit) { const q = hit; return `<h2>Magnitude ${q.m.toFixed(1)}</h2><p>${esc(q.p)}</p><p>${esc(when(q.t))}, your time. ${ago(q.t)}.</p><p>It broke <b>${Math.max(0, Math.round(q.km))} km</b> down${q.km > 300 ? ', very deep' : q.km > 70 ? ', deep' : ''}.${q.felt ? `<br>${n(q.felt)} ${q.felt === 1 ? 'person has' : 'people have'} reported feeling it.` : ''}</p>${q.auto ? '<p class="d">Worked out by a computer. No person has checked it yet, so it may change.</p>' : ''}<p><a class="b" target="_blank" rel="noopener" href="${esc(q.u)}">More, at the USGS</a> <button id="qback">Back</button></p><p class="d">Data: US Geological Survey</p>` }
  if (!last) return `<h2>Earthquakes</h2><p>${fails ? 'No answer from the USGS. Trying again by itself.' : 'Loading the last 30 days…'}</p>`;
  if (k) { const L = inside(k), b = L.reduce((a, q) => !a || q.m > a.m ? q : a, null); return `<h2>${esc(E[k].n)}</h2><p><b>${n(L.length)}</b> ${L.length === 1 ? 'earthquake' : 'earthquakes'} of magnitude 2.5 or more under its land in 30 days.</p>${b ? `<p>The strongest: <button data-q="${esc(b.id)}">${b.m.toFixed(1)}</button> ${esc(b.p)}, ${ago(b.t)}.</p>` : ''}<p class="d">Quakes under the sea nearby are not counted here. ${k === 'US' ? '' : 'Outside the United States, many quakes below about 4.5 are missing from this list.'}</p><p class="d">Data: US Geological Survey</p>` }
  const L = all(), b = L.reduce((a, q) => q.m > a.m ? q : a);
  return `<h2>The Earth shakes all the time</h2><p>Every circle is an earthquake of the last 30 days. Bigger circle, stronger quake. Most of them trace the edges of the huge plates that make up the Earth's crust.</p><p>The strongest: <button data-q="${esc(b.id)}">${b.m.toFixed(1)}</button> ${esc(b.p)}, ${ago(b.t)}.</p><p>${n(L.filter(q => q.m >= 4.5).length)} were 4.5 or stronger.</p><p class="d">Pale yellow: the last 24 hours. Orange: the last week. Red: older. A ring: the last hour. Click a circle or a country.</p><p class="d">Data: US Geological Survey</p>`;
}
function pickq(q) { hit = q; sel = sub = null; show() }
function wire() { document.querySelectorAll('[data-q]').forEach(b => { b.onclick = () => { const q = Q.get(b.dataset.q); if (!q) return; z = Math.max(z, 14); const pad = W > 760 ? 360 : 0; ox = (W - pad) / 2 - q.lo * z; oy = H / 2 + M(q.la) * z; pickq(q); scrollTo({top: 0, behavior: 'smooth'}) } }); if ($('qback')) $('qback').onclick = () => { hit = null; show() } }
window.QUAKE = {
  show() { show(); load() }, card: k => { hit = null; setTimeout(wire); return card(k) },
  click(u, v) { if (MODE !== 'q') return false; let best = null, m = 1; for (const q of all()) { const d = Math.hypot(X(q.lo) - u, Y(q.la) - v) / Math.max(8, size(q.m)); if (d < m) { m = d; best = q } } if (best) { pickq(best); return true } return false },
  draw() {
    const t = Date.now(), L = all().sort((a, b) => b.m - a.m);
    for (const q of L) { const u = X(q.lo), v = Y(q.la), r = size(q.m), a = t - q.t; if (u < -60 || v < -60 || u > W + 60 || v > H + 60) continue;
      x.beginPath(); x.arc(u, v, r, 0, 7); x.fillStyle = a < DAY ? '#fff0b8cc' : a < 7 * DAY ? '#ff9d3f88' : '#d8483a66'; x.fill(); x.strokeStyle = a < DAY ? '#fff6d6' : a < 7 * DAY ? '#ffb469' : '#ee6a55'; x.lineWidth = .8; x.stroke();
      if (a < 60 * MIN) { x.strokeStyle = '#ffffff'; x.lineWidth = 1.5; x.beginPath(); x.arc(u, v, r + 7, 0, 7); x.stroke() } }
    if (hit) { x.strokeStyle = '#ffffff'; x.lineWidth = 2.5; x.beginPath(); x.arc(X(hit.lo), Y(hit.la), size(hit.m) + 4, 0, 7); x.stroke() }
  }
};
setInterval(load, 15000); setInterval(() => { if (!document.hidden && !hit) show() }, MIN); document.addEventListener('visibilitychange', load);
})();
