/* Lightning seen from space: GOES-19, the US weather satellite over the Americas and the Atlantic. Its camera, the
Geostationary Lightning Mapper, sees the light of flashes by day and night. Off until asked for, because it is a lot of data:
a new file of about 0.2 MB every 20 seconds. The browser reads NOAA's open bucket directly: no key, no server.
A flash is NOT a strike to the ground: the camera cannot tell. So these are kept apart from the strikes of live.js.
?at=2026-06-20T18:00Z replays a past moment. #CARIBBEAN opens the Caribbean with the satellite on. */
(() => {
const MIN = 6e4, B = 'https://noaa-goes19.s3.amazonaws.com/', DIR = 'GLM-L2-LCFA/', START = 10 * MIN, KEEP = 60 * MIN;
const at0 = Date.parse(new URLSearchParams(location.search).get('at')), replay = !isNaN(at0), now = () => replay ? at0 : Date.now();
const p2 = (n, w = 2) => String(n).padStart(w, '0');
const stamp = t => { const d = new Date(t); return [d.getUTCFullYear(), p2(Math.floor((t - Date.UTC(d.getUTCFullYear(), 0, 1)) / 864e5) + 1, 3), p2(d.getUTCHours()), p2(d.getUTCMinutes()) + p2(d.getUTCSeconds())] };
const key = t => { const [y, j, h, m] = stamp(t); return `${DIR}${y}/${j}/${h}/OR_GLM-L2-LCFA_G19_s${y}${j}${h}${m}` };
const begins = k => { const m = /_s(\d{4})(\d{3})(\d\d)(\d\d)(\d\d)/.exec(k); return Date.UTC(+m[1], 0, +m[2], +m[3], +m[4], +m[5]) };
/* Scale factors fixed in NOAA's product: the reader does not hand over all of them. Checked against files from April 2025 to December 2026. */
const TIME = .00038147560553625226, AREA = .1526019, ENERGY = .999996, ENERGY0 = .28515;
let on = false, busy = false, F = [], files = new Map, from = 0, fails = 0, wait = 0, h5 = null, hit = null, view = 'am', bytes = 0;
const get = async (u, kind) => { const r = await fetch(u, {signal: AbortSignal.timeout(30000)}); if (!r.ok) throw Error('HTTP ' + r.status); return r[kind]() };
async function names(a, b) {
  const x = new DOMParser().parseFromString(await get(`${B}?list-type=2&prefix=${DIR}&start-after=${encodeURIComponent(key(a))}&max-keys=400`, 'text'), 'text/xml');
  return [...x.getElementsByTagName('Key')].map(k => k.textContent).filter(k => k.endsWith('.nc') && begins(k) + 2e4 <= b);
}
/* One flash: [milliseconds, lat, lon, seconds it lasted, lit area km², light energy in femtojoules at the camera] */
function read(buf, k) {
  const f = new h5.File(buf, k), v = q => f.get(q).value, u = q => Array.from(v(q), n => n & 65535);
  const la = v('flash_lat'), lo = v('flash_lon'), a = u('flash_time_offset_of_first_event'), l = f.get('flash_time_offset_of_last_event'), b = Array.from(l.value, n => n & 65535), ar = u('flash_area'), en = u('flash_energy'), ok = v('flash_quality_flag');
  if (Math.abs(l.attrs.scale_factor[0] / TIME - 1) > 1e-4) throw Error('the file format has changed');
  const t = begins(k), out = [];
  for (let i = 0; i < la.length; i++) if (ok[i] === 0 && isFinite(la[i]) && isFinite(lo[i])) out.push([t + (a[i] * TIME - 5) * 1000, la[i], lo[i], (b[i] - a[i]) * TIME, ar[i] * AREA, en[i] * ENERGY + ENERGY0]);
  return out;
}
async function tick() {
  if (!on || busy || document.hidden || MODE !== 'l' || Date.now() < wait || (replay && files.size)) return;
  busy = true;
  try {
    h5 = h5 || await import('./lib/jsfive.mjs');
    const t = now(); if (!from || t - Math.max(from, ...[...files.keys()].map(begins)) > START) { files.clear(); from = t - START } /* first time, or back after a long pause: no holes */
    const last = Math.max(from, ...[...files.keys()].map(k => begins(k) + 1e3)), todo = (await names(Math.max(last, t - START), t)).filter(k => !files.has(k)).reverse();
    await Promise.all([...Array(5)].map(async () => { for (let k; on && (k = todo.shift());) { const b = await get(B + k, 'arrayBuffer'); bytes += b.byteLength; files.set(k, read(b, k)); gather() } }));
    fails = 0; wait = 0;
  } catch (e) { fails++; wait = Date.now() + Math.min(10 * MIN, 2 ** fails * 1e4); console.warn('GOES-19', e.message) }
  busy = false; gather();
}
let due = 0;
function gather() {
  if (due) return;
  due = setTimeout(() => { due = 0; const t = now(); files.forEach((_, k) => { if (begins(k) < t - KEEP) files.delete(k) }); F = [...files.values()].flat().sort((a, b) => a[0] - b[0]); if (hit && !F.includes(hit)) hit = null; status(); if (on && !sel && !hit) panel(); draw() }, 250);
}
const span = () => files.size ? Math.max(1, Math.round((Math.max(...[...files.keys()].map(begins)) + 2e4 - Math.min(...[...files.keys()].map(begins))) / MIN)) : 0;
const n = v => v.toLocaleString('en'), many = (v, w) => n(v) + ' ' + (v === 1 ? w : w + 'es');
const inBox = (a, b, c, d) => F.filter(f => f[2] > a && f[1] > b && f[2] < c && f[1] < d).length;
const near = (la, lo, km) => F.filter(f => Math.hypot(f[1] - la, (f[2] - lo) * Math.cos(la * Math.PI / 180)) * 111.2 < km).length;
const late = () => { const s = F.length ? Math.round((now() - F[F.length - 1][0]) / 1000) : 0; return s < 120 ? s + ' seconds' : Math.round(s / 60) + ' minutes' };
function status() {
  $('sat').setAttribute('aria-pressed', on); $('sat').textContent = 'Satellite: ' + (on ? 'on' : 'off');
  $('sats').innerHTML = !on || MODE !== 'l' ? '' : `<i></i> ${!files.size ? (fails ? 'Satellite: no answer, trying again' : 'Loading the satellite…') : `From space, last ${span()} min: ${many(F.length, 'flash')}${fails ? ' (no answer just now)' : ''}`}`;
}
function panel() {
  if (MODE !== 'l') return;
  const c = view === 'ca';
  $('card').innerHTML = `<h2>${c ? 'The Caribbean from space' : 'Lightning from space'}</h2>` + (!files.size ? `<p>${fails ? 'No answer from the satellite data. Trying again by itself.' : 'Loading the last 10 minutes…'}</p>` :
   `<p>In the last ${span()} minutes the satellite saw:</p><p><b>${n(inBox(-90, 8, -58, 27))}</b> in and around the Caribbean Sea<br><b>${n(near(16.25, -61.55, 300))}</b> within 300 km of Guadeloupe<br><b>${n(F.length)}</b> in its whole view, the Americas and the Atlantic</p>${window.SKY ? (s => `<p><b>${n(s.day)}</b> by day, <b>${n(s.night)}</b> at night${s.eclipse ? `, <b>${n(s.eclipse)}</b> during an eclipse of the Sun` : ''}. It misses more flashes by day, when clouds are bright.</p>`)(SKY.split(F)) : ''}<p>${replay ? 'This is a replay of a past moment.' : `The newest flash is ${late()} old. New ones arrive every 20 seconds.`}</p>`) +
   `<p>${c ? '<button id="sam">The Americas</button>' : '<button id="sca">The Caribbean</button>'} <button id="soff">Turn off</button></p>
<p class="d">GOES-19, a US weather satellite 36,000 km up, sees the light of each flash. It cannot tell whether the flash hit the ground, and its place can be off by several km. Zoom in and click a green dot for its length and size. Not for safety: flashes can be missed.</p><p class="d">About 7 MB to start, then up to 0.7 MB a minute while this page is open.</p><p class="d">Data: NOAA GOES-19 GLM</p>`;
  if ($('sca')) $('sca').onclick = () => go('ca'); if ($('sam')) $('sam').onclick = () => go('am'); $('soff').onclick = () => { set(false); card(sel) };
}
function go(v) { if (window.SKY) SKY.close(); view = v; if (window.LIVE) LIVE.clear(); hit = null; sel = sub = null; try { history.replaceState(null, '', v === 'ca' ? '#CARIBBEAN' : '#AMERICAS') } catch (_) {} fit(v === 'ca' ? [-90, 8, -58, 27] : [-125, -50, -30, 50], 1); set(true); panel() }
function set(v) { on = v; hit = null; if (!on) { files.clear(); F = []; from = 0; if (/^#(CARIBBEAN|AMERICAS)$/i.test(location.hash)) try { history.replaceState(null, '', location.pathname + location.search) } catch (_) {} } status(); draw(); tick() }
function flash(f) {
  hit = f; sel = sub = null;
  $('card').innerHTML = `<h2>A flash seen from space</h2><p>${esc(new Date(f[0]).toLocaleString([], {day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit', second: '2-digit'}))}, your time.</p>
<p>It lasted <b>${f[3] < .01 ? 'under 0.01' : f[3].toFixed(2)} seconds</b> and lit up about <b>${n(Math.round(f[4]))} km²</b> of cloud.</p>${window.SKY ? `<p>${SKY.words(f[0], f[1], f[2])}</p>` : ''}<p>Light energy that reached the camera: ${n(+f[5].toPrecision(2))} femtojoules.</p>
<p class="d">Whether it hit the ground is not known: the satellite sees light, not strikes. Place: ${Math.abs(f[1]).toFixed(2)}° ${f[1] < 0 ? 'S' : 'N'}, ${Math.abs(f[2]).toFixed(2)}° ${f[2] < 0 ? 'W' : 'E'}, give or take several km.</p><p><button id="sback">Back</button></p><p class="d">Data: NOAA GOES-19 GLM</p>`;
  $('sback').onclick = () => { hit = null; panel(); draw() }; draw();
}
window.SAT = {
  go, status,
  hash(k) { if (k !== 'CARIBBEAN' && k !== 'AMERICAS') return false; go(k === 'CARIBBEAN' ? 'ca' : 'am'); return true },
  click(u, v) {
    if (!on || MODE !== 'l' || z < 8) return false;
    let best = null, m = 9; for (const f of F) { const d = Math.hypot(X(f[2]) - u, Y(f[1]) - v); if (d <= m) { m = d; best = f } }
    if (best) { flash(best); return true } hit = null; return false;
  },
  draw() {
    if (!on || !F.length) return;
    const t = F[F.length - 1][0], r = Math.max(1.3, Math.min(3.5, z / 9));
    for (const f of F) { const u = X(f[2]), v = Y(f[1]), a = t - f[0]; if (u < -20 || v < -20 || u > W + 20 || v > H + 20) continue;
      x.fillStyle = a < MIN ? '#eafff2' : a < 10 * MIN ? '#6df0a8' : '#2fae74'; x.beginPath(); x.arc(u, v, a < MIN ? r * 1.4 : r, 0, 7); x.fill() }
    if (hit) { x.strokeStyle = '#eafff2'; x.lineWidth = 2; x.beginPath(); x.arc(X(hit[2]), Y(hit[1]), Math.max(8, Math.sqrt(hit[4] / Math.PI) / 111.2 * z), 0, 7); x.stroke() }
  }
};
$('sat').onclick = () => on ? (set(false), card(sel)) : go('am');
status(); setInterval(tick, 5000); document.addEventListener('visibilitychange', tick);
SAT.hash(location.hash.slice(1).toUpperCase());
})();
