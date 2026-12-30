/* Live lightning. The visitor's browser asks the weather services directly, so there is no server and no scheduled job.
To add a network: append one entry to NETS. It must be open data, need no key, and allow web pages to read it (Access-Control-Allow-Origin: *).
get(from, to) takes two Dates and resolves to [[milliseconds, lat, lon], ...], strikes to the ground only. If the network
tells them, add three more: strokes in the flash, peak current in kA, and how far off the place may be, in km.
?at=2026-06-20T18:00Z in the address replays a past moment instead of now. */
(() => {
const MIN = 6e4, HOUR = 36e5, DAY = 24 * HOUR, iso = d => d.toISOString().slice(0, 19) + 'Z';
const at0 = Date.parse(new URLSearchParams(location.search).get('at')), replay = !isNaN(at0), now = () => replay ? at0 : Date.now();
async function text(u, missing) {
  const r = await fetch(u, {signal: AbortSignal.timeout(45000)});
  if (r.status === 404 && missing !== undefined) return missing;
  if (!r.ok) throw Error('HTTP ' + r.status);
  return r.text();
}
const NETS = [
  {cc: 'FI', name: "Finland's network", who: 'Finnish Meteorological Institute', every: 2 * MIN, often: 'every 2 minutes',
   async get(a, b) {
    const s = await text('https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::lightning::multipointcoverage&starttime=' + iso(a) + '&endtime=' + iso(b));
    const cut = m => { const i = s.indexOf(m); return i < 0 ? [] : s.slice(s.indexOf('>', i) + 1, s.indexOf('</', i)).split('\n').map(l => l.trim()).filter(Boolean).map(l => l.split(/\s+/).map(Number)) };
    const p = cut('<gmlcov:positions'), v = cut('doubleOrNilReasonTupleList');
    if (p.length !== v.length) throw Error('unexpected answer');
    return p.map((q, i) => [q[2] * 1000, q[0], q[1], ...v[i]]).filter(q => q[5] === 0).map(q => [q[0], q[1], q[2], Math.max(1, q[3]), q[4], q[6]]);
   }},
  {cc: 'DK', name: "Denmark's network", who: 'Danish Meteorological Institute (DMI)', every: 5 * MIN, often: 'every 5 minutes',
   async get(a, b) {
    const one = async t => JSON.parse(await text('https://opendataapi.dmi.dk/v2/lightningdata/collections/observation/items?limit=20000&bbox=7,54,16,58&sortorder=observed,DESC&type=' + t + '&datetime=' + iso(a) + '/' + iso(b))).features;
    return (await Promise.all([one(0), one(1)])).flat().map(f => [Date.parse(f.properties.observed), f.geometry.coordinates[1], f.geometry.coordinates[0]]);
   }},
  {cc: 'SE', name: "Sweden's network", who: 'SMHI', every: 2 * HOUR, often: 'once a day, by SMHI', whole: true,
   async get(a, b) {
    const days = []; for (let t = Math.floor(a / DAY) * DAY; t <= b; t += DAY) days.push(new Date(t));
    const files = await Promise.all(days.map(d => text(`https://opendata-download-lightning.smhi.se/api/version/latest/year/${d.getUTCFullYear()}/month/${d.getUTCMonth() + 1}/day/${d.getUTCDate()}/data.csv`, '')));
    return files.flatMap(f => { const L = f.trim().split('\n'), h = L[0].split(';'), c = n => h.indexOf(n), [y, m, d, H, M, S, la, lo, k] = ['year', 'month', 'day', 'hours', 'minutes', 'seconds', 'lat', 'lon', 'cloudIndicator'].map(c);
     return L.slice(1).map(l => l.split(';')).filter(r => r[k] === '0').map(r => [Date.UTC(r[y], r[m] - 1, r[d], r[H], r[M], r[S]), +r[la], +r[lo]]) });
   }}];
let on = true, span = DAY, updated = 0, shown = '';
NETS.forEach(n => { n.s = new Map; n.last = 0; n.next = 0; n.fails = 0 });
const list = n => [...n.s.values()], add = (n, L) => { const t = now(); L.forEach(p => { if (p[0] <= t && isFinite(p[1]) && isFinite(p[2])) n.s.set(p.join(), p) }); n.s.forEach((p, k) => { if (p[0] < t - span) n.s.delete(k) }) };
async function load(n, from) {
  const t = now();
  n.busy = true;
  try { add(n, await n.get(new Date(from), new Date(t))); n.last = t; n.fails = 0; updated = Date.now() }
  catch (e) { n.fails++; console.warn(n.name, e.message) }
  n.busy = false;
  n.next = Date.now() + (n.fails ? Math.min(30 * MIN, 2 ** n.fails * MIN) : n.every);
}
/* Ask again a little before the last answer, because strikes can arrive late. Doubles are dropped. */
const since = n => n.last ? Math.max(now() - span, n.last - (n.whole ? DAY : 20 * MIN)) : now() - span;
let running = false;
async function tick() {
  if (running || !on || document.hidden || MODE !== 'l') return;
  const due = NETS.filter(n => Date.now() >= n.next && !(replay && n.last));
  if (!due.length) return;
  running = true;
  await Promise.all(due.map(n => load(n, since(n)).then(show)));
  /* A quiet day: look back a week instead, so there is something to see. */
  if (span === DAY && NETS.some(n => n.last) && NETS.reduce((s, n) => s + n.s.size, 0) < 50) { span = 7 * DAY; NETS.forEach(n => { n.last = 0 }); await Promise.all(NETS.map(n => load(n, now() - span))) }
  running = false; show();
}
const words = () => span === DAY ? '24 hours' : '7 days';
const newest = n => list(n).reduce((m, p) => Math.max(m, p[0]), 0);
const ago = t => { const m = Math.max(0, Math.round((now() - t) / MIN)); return m < 1 ? 'just now' : m < 60 ? m + ' min ago' : m < 2880 ? Math.round(m / 60) + ' h ago' : Math.round(m / 1440) + ' days ago' };
function show() {
  if (MODE !== 'l') return;
  const last = Math.max(...NETS.map(newest)), ok = NETS.some(n => n.last);
  $('live').innerHTML = !on ? 'Live lightning is off' : !ok ? (NETS.every(n => n.fails) ? 'Live lightning: no answer, trying again' : 'Loading live lightning…')
    : `<i></i> ${replay ? 'Replay of ' + iso(new Date(at0)).slice(0, 16).replace('T', ' ') + ' UTC' : 'Live dots'}, last ${words()}<br>Newest strike: ${last ? ago(last) + ' <button id="hear">Hear the thunder</button>' : 'none'}${replay ? '' : `<br>Updated ${new Date(updated).toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'})}`}`;
  const hb = $('hear'); if (hb) hb.onclick = LIVE.hear;
  $('nets').innerHTML = `<tr><th>Network<th>Strikes to the ground, last ${words()}<th>Newest<th>New data</tr>` + NETS.map(n => { const t = newest(n); return `<tr><td>${esc(n.name)}<td>${n.last ? n.s.size.toLocaleString('en') : n.fails ? 'No answer, trying again' : 'Loading…'}${n.last && n.fails ? ' (no answer just now)' : ''}<td>${t ? ago(t) : ''}<td>${n.often}</tr>` }).join('');
  if (window.SKY) { const s = SKY.split(NETS.flatMap(list)), n = s.day + s.night + s.eclipse; $('dn').innerHTML = n ? `Of the live strikes of the last ${words()}, <b>${s.day.toLocaleString('en')}</b> fell by day and <b>${s.night.toLocaleString('en')}</b> at night${s.eclipse ? `, and <b>${s.eclipse.toLocaleString('en')}</b> during an eclipse of the Sun` : ''}.` : '' }
  const c = sel ? LIVE.card(sel) : ''; if (sel && c !== shown) card(sel); shown = c;
  draw();
}
/* Hear the thunder: opens Boomtect by Janne Särkelä (MIT, https://github.com/janne-s/Boomtect) in a new tab with this strike,
at its real place. The whole scene travels in the link. The channel's shape is Boomtect's own guess. */
let hit = null, ear = null;
const KM = 111.2, NESW = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west'];
const away = () => { const e = (ear[1] - hit[2]) * KM * Math.cos(hit[1] * Math.PI / 180), n = (ear[0] - hit[1]) * KM; return {e, n, d: Math.hypot(e, n), w: NESW[Math.round(((Math.atan2(e, n) * 180 / Math.PI + 360) % 360) / 45) % 8]} };
const stand = (d, w = 2) => { const a = w * Math.PI / 4; ear = [hit[1] + d * Math.cos(a) / KM, hit[2] + d * Math.sin(a) / KM / Math.cos(hit[1] * Math.PI / 180)] };
function boom() {
  const {e, n, d} = away(), day = iso(new Date(hit[0])).slice(0, 16).replace('T', ' '), seed = Math.abs(Math.round(hit[0] / 1000 + hit[1] * 1e5 + hit[2] * 1e5)) % 2147483647;
  /* Boomtect names the scene after the last two parts of the address, so the last field is the name people see. */
  const s = {format: 'boomtect.scene', mode: 'thunder', place: {name: 'Strike ' + day + ' UTC', latitude: hit[1], longitude: hit[2]}, 
    emitters: [{kind: 'lightning', name: 'Strike ' + day + ' UTC', seed, flashType: 'cloud-to-ground', strokeCount: Math.min(20, hit[3] || 1), baseMetres: {x: 0, y: 0, z: 0}, topMetres: {x: 500, y: 200, z: 4500}}],
    receivers: [{name: 'You', type: 'binaural', positionMetres: {x: Math.round(e * 1000), y: Math.round(n * 1000), z: 1.7}, headingDegrees: Math.round((Math.atan2(-e, -n) * 180 / Math.PI + 360) % 360)}], from: `/Strike ${day} UTC/${d.toFixed(1)} km away`};
  return 'https://janne-s.github.io/Boomtect/?scene=' + encodeURIComponent('data:application/json,' + encodeURIComponent(JSON.stringify(s)));
}
function strike(p, go) {
  hit = p; sel = sub = null; if (!ear || go) stand(3);
  const a = away(), n = NETS.find(n => n.s.has(p.join()));
  $('card').innerHTML = `<h2>Hear the thunder</h2><p>A strike to the ground, ${esc(new Date(p[0]).toLocaleString([], {day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit', second: '2-digit'}))}, your time.${p[4] ? `<br>Peak current ${Math.abs(p[4])} kA${p[3] > 1 ? `, ${p[3]} strokes in the flash` : ''}.` : ''}${p[5] ? `<br>The place may be off by ${p[5]} km.` : ''}</p>${window.SKY ? `<p>${SKY.words(p[0], p[1], p[2])}</p>` : ''}
<p>You stand <b>${a.d < 10 ? a.d.toFixed(1) : Math.round(a.d)} km ${a.w}</b> of it. The thunder reaches you after ${Math.round(a.d * 1000 / 340)} seconds.${a.d > 15 ? ' This far away, thunder is often not heard at all.' : ''}</p><p>Click the map to stand somewhere else.</p>
<p>${[1, 3, 10].map(d => `<button data-km="${d}">${d} km</button>`).join(' ')}</p><p><a class="b" id="boom" style="background:#e8a04c;border-color:#e8a04c;color:#0d1117;font-weight:600" target="_blank" rel="noopener" href="${esc(boom())}">Listen in Boomtect</a></p>
<p class="d">Boomtect, by <a href="https://github.com/janne-s/Boomtect" target="_blank" rel="noopener">Janne Särkelä</a>, works out the sound. Press Play there. For hills and echoes, open Terrain there and choose Load terrain. The place, the time${p[3] ? ', the number of strokes' : ''} and your distance are real. The shape of the lightning is the program's guess, so this is a likely thunder, not a recording.</p>${n ? `<p class="d">Strike: ${esc(n.who)}</p>` : ''}`;
  $('card').querySelectorAll('[data-km]').forEach(b => { b.onclick = () => { const w = NESW.indexOf(away().w); stand(+b.dataset.km, w); strike(hit) } });
  if (go) { z = Math.max(z, 420); const pad = W > 760 ? 360 : 0; ox = (W - pad) / 2 - p[2] * z; oy = H / 2 + M(p[1]) * z }
  draw();
}
window.LIVE = {
  /* A click on the map: on a strike, or on a place to listen from. Says whether it used the click. */
  click(u, v) {
    if (!on || MODE !== 'l') return false;
    if (z >= 12) { let best = null, m = 9; for (const p of NETS.flatMap(list)) { const d = Math.hypot(X(p[2]) - u, Y(p[1]) - v); if (d < m) { m = d; best = p } } if (best && best !== hit) { strike(best, true); return true } }
    if (hit) { const e = [Mi((oy - v) / z), (u - ox) / z], old = ear; ear = e; if (away().d <= 40) { strike(hit); return true } ear = old; hit = null }
    return false;
  },
  clear() { hit = ear = null },
  newest() { const L = NETS.flatMap(list); return L.length && L.reduce((a, b) => b[0] > a[0] ? b : a) },
  hear() { const p = LIVE.newest(); if (p) { strike(p, true); scrollTo({top: 0, behavior: 'smooth'}) } },
  show() { show(); tick() },
  draw() {
    if (!on) return;
    const t = now(), r = Math.max(1.6, Math.min(4, z / 9));
    const P = NETS.flatMap(list).sort((a, b) => a[0] - b[0]);
    for (const p of P) {
      const u = X(p[2]), v = Y(p[1]), a = t - p[0];
      if (u < -20 || v < -20 || u > W + 20 || v > H + 20) continue;
      x.fillStyle = a < HOUR ? '#ffffff' : a < 6 * HOUR ? '#a6ecff' : '#4db2ff';
      x.beginPath(); x.arc(u, v, a < HOUR ? r * 1.5 : r, 0, 7); x.fill();
      if (a < 15 * MIN) { x.strokeStyle = '#ffffff'; x.lineWidth = 1.5; x.beginPath(); x.arc(u, v, r * 4, 0, 7); x.stroke() }
    }
    if (hit) { const a = [X(hit[2]), Y(hit[1])], b = [X(ear[1]), Y(ear[0])]; x.strokeStyle = '#ffc06b'; x.lineWidth = 2; x.setLineDash([5, 5]); x.beginPath(); x.moveTo(...a); x.lineTo(...b); x.stroke(); x.setLineDash([]);
      x.beginPath(); x.arc(...a, 9, 0, 7); x.stroke(); x.fillStyle = '#ffc06b'; x.beginPath(); x.arc(...b, 7, 0, 7); x.fill(); x.font = '14px system-ui,sans-serif'; x.fillStyle = '#ffffff'; x.shadowColor = '#0d1117'; x.shadowBlur = 5; x.fillText('You', b[0] + 11, b[1] + 5); x.fillText('Strike', a[0] + 13, a[1] - 10); x.shadowBlur = 0 }
  },
  card(k) { const n = NETS.find(n => n.cc === k); return n && on && n.last ? `<p>Live: ${esc(n.name)} saw ${n.s.size.toLocaleString('en')} strikes to the ground in the last ${words()}, some of them outside the country.</p>` : '' }
};
$('onoff').onclick = () => { on = !on; $('onoff').textContent = 'Live: ' + (on ? 'on' : 'off'); $('onoff').setAttribute('aria-pressed', on); show(); tick() };
/* New countries: when the board on the server has changed, load the page again, but only while nobody is using it. */
let used = Date.now(), tag = null, asked = 0;
['pointerdown', 'keydown', 'wheel'].forEach(e => addEventListener(e, () => { used = Date.now() }, {passive: true}));
async function board() {
  if (replay || !location.protocol.startsWith('http') || Date.now() - asked < 30 * MIN) return;
  asked = Date.now();
  try { const r = await fetch('board.js', {method: 'HEAD', cache: 'no-cache'}), t = r.ok && r.headers.get('etag'); if (t) { if (tag && t !== tag) { if (Date.now() - used > 5 * MIN) return location.reload(); asked = Date.now() - 25 * MIN } else tag = t } } catch (_) {}
}
show(); tick(); board();
setInterval(() => { tick(); board() }, 15000); setInterval(() => { if (on && !document.hidden) show() }, MIN);
document.addEventListener('visibilitychange', () => { tick(); board() });
})();
