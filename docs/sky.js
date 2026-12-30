/* Sun, Moon and eclipses on the map. Night is shaded; every strike is told apart as day or night; the coming eclipses can be played.
Positions: Astronomy Engine by Don Cross (MIT), lib/astronomy.min.js. Everything is worked out in the browser. Address: #ECLIPSE-2027-08-02 */
(() => {
const MIN = 6e4, DAY = 864e5, R2 = Math.PI / 180, AU = 149597870.69, at0 = Date.parse(new URLSearchParams(location.search).get('at'));
let on = true, ready = false, ecl = null, shown = 0, play = 0, pic = null, picT = 0, list = [];
const live = () => isNaN(at0) ? Date.now() : at0, time = () => ecl ? shown : live();
const memo = new Map;
/* Sun and Moon in km, in the Earth's turning frame: x towards 0 N 0 E, z towards the north pole. */
function bodies(t) {
  t = Math.round(t / 2e4) * 2e4; let r = memo.get(t); if (r) return r;
  const A = Astronomy, q = A.MakeTime(new Date(t)), M_ = A.Rotation_EQJ_EQD(q), g = A.SiderealTime(q) * 15 * R2, c = Math.cos(g), s = Math.sin(g);
  r = [A.Body.Sun, A.Body.Moon].map(b => { const v = A.RotateVector(M_, A.GeoVector(b, q, true)); return [(c * v.x + s * v.y) * AU, (-s * v.x + c * v.y) * AU, v.z * AU] });
  if (memo.size > 4000) memo.clear(); memo.set(t, r); return r;
}
/* Height of the Sun and the Moon in degrees, and the share of the Sun's disc that is hidden. */
function look(t, la, lo) {
  const [S, L] = bodies(t), a = la * R2, o = lo * R2, ca = Math.cos(a), u = [ca * Math.cos(o), ca * Math.sin(o), Math.sin(a)], n = 6378.137 / Math.sqrt(1 - .00669438 * u[2] * u[2]), P = [n * u[0], n * u[1], n * .99330562 * u[2]];
  const f = B => { const v = [B[0] - P[0], B[1] - P[1], B[2] - P[2]], d = Math.hypot(...v); return [v[0] / d, v[1] / d, v[2] / d, d] }, s = f(S), m = f(L), up = v => Math.asin(v[0] * u[0] + v[1] * u[1] + v[2] * u[2]) / R2;
  const h = up(s), p = Math.asin(695700 / s[3]), q = Math.asin(1737.4 / m[3]), k = Math.acos(Math.min(1, s[0] * m[0] + s[1] * m[1] + s[2] * m[2])); let hid = 0;
  if (h > -.83 && k < p + q) if (k <= Math.abs(p - q)) hid = Math.min(1, (q / p) ** 2); else { const x = Math.acos((k * k + p * p - q * q) / (2 * k * p)), y = Math.acos((k * k + q * q - p * p) / (2 * k * q)); hid = (p * p * (x - Math.sin(2 * x) / 2) + q * q * (y - Math.sin(2 * y) / 2)) / (Math.PI * p * p) }
  return {sun: h, moon: up(m), hid};
}
const under = B => [Math.asin(B[2] / Math.hypot(...B)) / R2, Math.atan2(B[1], B[0]) / R2];
/* Shade: darkens through dusk to 12 degrees below the horizon; an eclipse adds its shadow. One pixel is one degree (half a degree in an eclipse). */
function shade(t) {
  const k = ecl && ecl.sun ? 2 : 1, w = 360 * k, h = 168 * k; if (pic && pic.width === w && Math.abs(t - picT) < (ecl ? 1 : 2 * MIN)) return pic;
  const p = document.createElement('canvas'); p.width = w; p.height = h; const c = p.getContext('2d'), I = c.createImageData(w, h), D = I.data, G = new Float32Array(w * h); let i = 0;
  for (let y = 0; y < h; y++) for (let q = 0; q < w; q++, i += 4) { const s = look(t, 84 - (y + .5) / k, -180 + (q + .5) / k), n = Math.max(0, Math.min(1, (-.83 - s.sun) / 11)) * .62, e = s.hid * .85; G[i / 4] = s.hid; if (e > n) { D[i] = 20; D[i + 1] = 6; D[i + 2] = 40; D[i + 3] = 255 * e } else { D[i] = 2; D[i + 1] = 6; D[i + 2] = 26; D[i + 3] = 255 * n } }
  /* Rings where half of the Sun and where nearly all of it (95 %) is hidden. */
  if (ecl && ecl.sun) for (const v of [.5, .95]) for (let j = w; j < G.length - w; j++) if (G[j] >= v && (G[j - 1] < v || G[j + 1] < v || G[j - w] < v || G[j + w] < v)) { D[4 * j] = 255; D[4 * j + 1] = 216; D[4 * j + 2] = 102; D[4 * j + 3] = 230 }
  c.putImageData(I, 0, 0); pic = p; picT = t; return p;
}
const kind = (t, la, lo) => { if (!ready) return ''; const s = look(t, la, lo); return s.hid > .01 ? 'eclipse' : s.sun > -.83 ? 'day' : 'night' };
const words = (t, la, lo) => { if (!ready) return ''; const s = look(t, la, lo), d = Math.round(Math.abs(s.sun)); return s.hid > .01 ? `<b>Eclipse lightning:</b> the Moon hid ${Math.round(s.hid * 100)} % of the Sun.` : s.sun > -.83 ? `<b>Day lightning:</b> the Sun was ${d}° up.` : `<b>Night lightning:</b> the Sun was ${d}° below the horizon${s.moon > 0 ? ' and the Moon was up' : ''}.` };
const split = L => { const c = {day: 0, night: 0, eclipse: 0}; if (ready) for (const p of L) c[kind(p[0], p[1], p[2])]++; return c };
const utc = d => d.toLocaleDateString([], {day: 'numeric', month: 'long', year: 'numeric'}), hm = d => new Date(d).toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
const NAME = {total: 'Total', annular: 'Ring-shaped', partial: 'Partial', penumbral: 'Faint'};
const where = (la, lo) => `${Math.abs(la).toFixed(0)}° ${la < 0 ? 'S' : 'N'}, ${Math.abs(lo).toFixed(0)}° ${lo < 0 ? 'W' : 'E'}`;
function find() {
  const A = Astronomy, a = A.MakeTime(new Date(live() - DAY)), L = []; let s = A.SearchGlobalSolarEclipse(a), m = A.SearchLunarEclipse(a);
  const add = (e, sun) => L.push({sun, t: +e.peak.date, kind: e.kind, la: e.latitude, lo: e.longitude, half: (sun ? 170 : Math.max(e.sd_partial, 30) + 15) * MIN, id: e.peak.date.toISOString().slice(0, 10)});
  for (let i = 0; i < 6; i++) { add(s, true); if (m.kind !== 'penumbral') add(m, false); s = A.NextGlobalSolarEclipse(s.peak); m = A.NextLunarEclipse(m.peak) }
  /* The last total eclipse, because the satellite recorded the lightning around it. */
  for (const d of ['2026-08-11']) add(A.SearchGlobalSolarEclipse(A.MakeTime(new Date(d + 'T00:00Z'))), true);
  list = [...new Map(L.map(e => [e.id, e])).values()].sort((a, b) => a.t - b.t);
}
function table() {
  $('ecl').innerHTML = '<tr><th>Date<th>What<th>Deepest at<th></tr>' + list.map(e => `<tr><td>${esc(utc(new Date(e.t)))}<td>${NAME[e.kind]} eclipse of the ${e.sun ? 'Sun' : 'Moon'}<td>${hm(e.t)} your time${e.sun && isFinite(e.la) ? ', ' + where(e.la, e.lo) : ''}<td><button data-e="${e.id}">Show</button></tr>`).join('');
  $('ecl').querySelectorAll('[data-e]').forEach(b => { b.onclick = () => open_(b.dataset.e) });
}
function panel(extra = '') {
  const e = ecl, past = e.t < Date.now(), sat = e.sun && e.t > Date.UTC(2025, 0, 16) && past;
  $('card').innerHTML = `<h2>${NAME[e.kind]} eclipse of the ${e.sun ? 'Sun' : 'Moon'}</h2><p>${esc(utc(new Date(e.t)))}. On the map: <b id="et">${hm(shown)}</b>, your time.</p><p><input id="es" type="range" aria-label="Time" min="${e.t - e.half}" max="${e.t + e.half}" step="${2 * MIN}" value="${shown}" style="width:100%"></p><p><button id="ep">${play ? 'Stop' : 'Play'}</button> <button id="ex">Back to now</button></p>` +
    (e.sun ? '<p>The dark patch is where the Moon hides the Sun: the darker, the more. The outer ring is where it hides half, the inner one nearly all. Click the map to see how the eclipse looks from there.</p>' : `<p>The Moon can be seen from the shaded half of the Earth, wherever it is above the horizon: the ring marks the place right under it.</p>`) + extra +
    (sat ? `<p><a href="?at=${new Date(shown).toISOString().slice(0, 16)}Z#AMERICAS">The lightning the satellite saw at this moment</a></p>` : '') + '<p class="d">Worked out with Astronomy Engine by Don Cross. Never look at the Sun without proper eclipse glasses.</p>';
  $('es').oninput = v => { shown = +v.target.value; $('et').textContent = hm(shown); draw() }; $('ep').onclick = () => { play = play ? 0 : 1; panel(extra) }; $('ex').onclick = shut;
}
function open_(id) { const e = list.find(e => e.id === id); if (!e) return; if (MODE !== 'l') mode('l'); if (window.LIVE) LIVE.clear(); ecl = e; shown = e.t; play = 0; on = true; sel = sub = null; try { history.replaceState(null, '', '#ECLIPSE-' + id) } catch (_) {} world(); panel(); button(); scrollTo({top: 0, behavior: 'smooth'}) }
function shut() { ecl = null; play = 0; pic = null; try { history.replaceState(null, '', location.pathname + location.search) } catch (_) {} card(sel); draw() }
const button = () => { $('night').setAttribute('aria-pressed', on); $('night').textContent = 'Night: ' + (on ? 'on' : 'off') };
window.SKY = {
  get busy() { return !!ecl },
  kind, words, split, look, close() { if (ecl) { ecl = null; play = 0; pic = null } },
  hash(k) { if (!k.startsWith('ECLIPSE')) return false; if (ready) open_(k.slice(8) || (list.find(e => e.sun && e.t > Date.now()) || {}).id); return true },
  /* For a country's card: when the Sun rises and sets in its middle. */
  card(k) {
    if (!ready || !E[k]) return ''; const w = E[k].w, la = (w[1] + w[3]) / 2, lo = (w[0] + w[2]) / 2, s = look(live(), la, lo), up = s.sun > -.83, o = new Astronomy.Observer(la, lo, 0), r = Astronomy.SearchRiseSet(Astronomy.Body.Sun, o, up ? -1 : 1, new Date(live()), 1);
    return `<p>${up ? 'It is day' : 'It is night'} in the middle of it now${r ? `: the Sun ${up ? 'sets' : 'rises'} at ${hm(+r.date)}, your time` : up ? ', and the Sun does not set today' : ', and the Sun does not rise today'}.</p>`;
  },
  click(u, v) {
    if (!ecl) return false; if (!ecl.sun) return true; const la = Mi((oy - v) / z), lo = ((u - ox) / z + 540) % 360 - 180, o = new Astronomy.Observer(la, lo, 0), l = Astronomy.SearchLocalSolarEclipse(new Date(ecl.t - DAY / 2), o);
    const seen = Math.abs(l.peak.time.date - ecl.t) < DAY / 2 && l.peak.altitude > -.83, k = seen && look(+l.peak.time.date, la, lo);
    panel(`<p><b>From ${where(la, lo)}:</b> ${seen ? `the Moon hides ${l.kind === 'total' ? 'all' : Math.min(99, Math.round(l.obscuration * 100)) + ' %'} of the Sun at ${hm(+l.peak.time.date)}, your time, with the Sun ${Math.max(0, Math.round(l.peak.altitude))}° up.${l.kind === 'total' ? ` It is fully dark for ${Math.round((l.total_end.time.date - l.total_begin.time.date) / 1000)} seconds.` : ''}` : 'no eclipse at its deepest above the horizon.'}</p>`); return true;
  },
  draw() {
    if (!ready || (!on && !ecl)) return; const t = time(), p = shade(t), k = p.width / 360; x.imageSmoothingEnabled = true;
    for (let r = 0; r < p.height; r += 2 * k) { const a = Y(84 - r / k), b = Y(82 - r / k); if (b < 0 || a > H) continue; for (const s of [-360, 0, 360]) { const l = X(-180 + s), w = 360 * z; if (l > W || l + w < 0) continue; if (s && z > W / 300) continue; x.drawImage(p, 0, r, p.width, 2 * k, l, a, w, b - a) } }
    const [S, L] = bodies(t), [a, o] = under(S), [c, d] = under(L), u = X(o), v = Y(a), m = X(d), n = Y(c);
    x.fillStyle = '#ffd866'; x.beginPath(); x.arc(u, v, 7, 0, 7); x.fill(); x.strokeStyle = '#ffd866'; x.lineWidth = 1.5; for (let i = 0; i < 8; i++) { const q = i * Math.PI / 4; x.beginPath(); x.moveTo(u + 10 * Math.cos(q), v + 10 * Math.sin(q)); x.lineTo(u + 14 * Math.cos(q), v + 14 * Math.sin(q)); x.stroke() }
    x.fillStyle = '#cfd8e3'; x.beginPath(); x.arc(m, n, 6, 0, 7); x.fill(); x.strokeStyle = '#0d1117'; x.lineWidth = 1; x.stroke(); if (ecl && !ecl.sun) { x.strokeStyle = '#cfd8e3'; x.lineWidth = 1.5; x.beginPath(); x.arc(m, n, 12, 0, 7); x.stroke() }
  }
};
$('night').onclick = () => { on = !on; button(); draw() }; button();
const s = document.createElement('script'); s.src = 'lib/astronomy.min.js'; s.async = true; s.onload = () => { ready = true; find(); table(); if (window.LIVE) LIVE.show(); if (MODE === 'l' && !SKY.hash(location.hash.slice(1).toUpperCase())) { if (sel && !sub) card(sel); draw() } }; document.head.append(s);
setInterval(() => { if (!play || !ecl) return; shown += 4 * MIN; if (shown > ecl.t + ecl.half) shown = ecl.t - ecl.half; $('et').textContent = hm(shown); $('es').value = shown; draw() }, 160);
setInterval(() => { if (on && !ecl && MODE === 'l' && !document.hidden) draw() }, 2 * MIN);
})();
