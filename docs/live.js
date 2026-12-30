/* Live lightning. The visitor's browser asks the weather services directly, so there is no server and no scheduled job.
To add a network: append one entry to NETS. It must be open data, need no key, and allow web pages to read it (Access-Control-Allow-Origin: *).
get(from, to) takes two Dates and resolves to [[milliseconds, lat, lon], ...], strikes to the ground only.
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
    return p.filter((_, i) => v[i][2] === 0).map(q => [q[2] * 1000, q[0], q[1]]);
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
    : `<i></i> ${replay ? 'Replay of ' + iso(new Date(at0)).slice(0, 16).replace('T', ' ') + ' UTC' : 'Live'}, last ${words()}<br>Newest strike: ${last ? ago(last) : 'none'}${replay ? '' : `<br>Updated ${new Date(updated).toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'})}`}`;
  $('nets').innerHTML = `<tr><th>Network<th>Strikes to the ground, last ${words()}<th>Newest<th>New data</tr>` + NETS.map(n => { const t = newest(n); return `<tr><td>${esc(n.name)}<td>${n.last ? n.s.size.toLocaleString('en') : n.fails ? 'No answer, trying again' : 'Loading…'}${n.last && n.fails ? ' (no answer just now)' : ''}<td>${t ? ago(t) : ''}<td>${n.often}</tr>` }).join('');
  const c = sel ? LIVE.card(sel) : ''; if (sel && c !== shown) card(sel); shown = c;
  draw();
}
window.LIVE = {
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
