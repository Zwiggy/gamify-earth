"""Has Estonia's sea warmed? Rules, fixed before the combined fit was run: August is the main test.
Each place is compared only with itself: one value per place, year and month, split into place, year and
day-of-month. Places are 0.1-degree squares for profiles and stations for the coastal network; a place needs
that month in at least 5 years, a year at least 3 places. Slope is the middle of all slopes between pairs of
years, against 10,000 shuffles of whole five-year blocks. May, June, July, September, October the same way.
usage: python3 sea/EE/test.py PROFILES.csv DAYS.csv   standard library; matplotlib only for warming.png.
Writes result.json, years.csv and warming.png."""
import csv, collections, json, math, os, random, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def square(lat, lon): return f"{math.floor(lat * 10) / 10:.1f},{math.floor(lon * 10) / 10:.1f}"
def load(profiles, days):
    obs = [dict(place=square(float(r['latitude']), float(r['longitude'])), year=int(r['time'][:4]), month=int(r['time'][5:7]),
                day=int(r['time'][8:10]), temp=float(r['temp']), qc=str(float(r['temp_qc'])) if r.get('temp_qc') else 'none', lat=float(r['latitude']), lon=float(r['longitude']))
           for r in csv.DictReader(open(profiles, encoding='utf-8'))]
    coast = [dict(place='station:' + r['id'], year=int(r['day'][:4]), month=int(r['day'][5:7]), day=int(r['day'][8:10]),
                  temp=float(r['mean_c']), qc='coastal', lat=float(r['lat']), lon=float(r['lon']))
             for r in csv.DictReader(open(days, encoding='utf-8'))]
    return obs, coast
def fit(data, month, minplace=5, minyearplaces=3):
    g = collections.defaultdict(list)
    for o in data:
        if o['month'] == month: g[(o['place'], o['year'])].append(o)
    q = [dict(place=k[0], year=k[1], temp=statistics.mean(x['temp'] for x in v), day=statistics.mean(x['day'] for x in v),
              lat=statistics.mean(x['lat'] for x in v), lon=statistics.mean(x['lon'] for x in v)) for k, v in g.items()]
    while True:
        pc = collections.Counter(x['place'] for x in q); yc = collections.Counter(x['year'] for x in q)
        q2 = [x for x in q if pc[x['place']] >= minplace and yc[x['year']] >= minyearplaces]
        if len(q2) == len(q): break
        q = q2
    if not q: return None
    places = sorted({x['place'] for x in q}); years = sorted({x['year'] for x in q})
    byp = {p: [x for x in q if x['place'] == p] for p in places}; byy = {y: [x for x in q if x['year'] == y] for y in years}
    P = {p: 0 for p in places}; Y = {y: 0 for y in years}; b = 0
    for _ in range(3000):
        P1 = {p: statistics.mean([x['temp'] - Y[x['year']] - b * (x['day'] - 15.5) for x in byp[p]]) for p in places}
        Y1 = {y: statistics.mean([x['temp'] - P1[x['place']] - b * (x['day'] - 15.5) for x in byy[y]]) for y in years}
        m = statistics.mean(Y1.values()); Y1 = {y: v - m for y, v in Y1.items()}
        den = sum((x['day'] - 15.5) ** 2 for x in q)
        b1 = sum((x['day'] - 15.5) * (x['temp'] - P1[x['place']] - Y1[x['year']]) for x in q) / den if den else 0
        err = max(max(abs(P1[p] - P[p]) for p in places), max(abs(Y1[y] - Y[y]) for y in years), abs(b1 - b)); P, Y, b = P1, Y1, b1
        if err < 1e-9: break
    return dict(places=places, years=years, P=P, Y=Y, daycoef=b, q=q)
def theilsen(years, Y):
    return statistics.median([(Y[years[j]] - Y[years[i]]) / (years[j] - years[i])
                              for i in range(len(years)) for j in range(i + 1, len(years))]) * 10
def chance(years, Y, n=10000, seed=7):
    rng = random.Random(seed); vals = [Y[y] for y in years]; obs = abs(theilsen(years, Y))
    blocks = [vals[i:i + 5] for i in range(0, len(vals), 5)]; cnt = 0
    for _ in range(n):
        rng.shuffle(blocks); w = [v for bl in blocks for v in bl]
        if abs(theilsen(years, dict(zip(years, w)))) >= obs: cnt += 1
    return (cnt + 1) / (n + 1) * 100
def boot_ci(years, Y, n=2000, seed=11):
    rng = random.Random(seed); out = []
    for _ in range(n):
        ys = [rng.choice(years) for _ in years]
        if len(set(ys)) < 5: continue
        vs = [Y[y] for y in ys]; mx = statistics.mean(ys); mv = statistics.mean(vs); den = sum((x - mx) ** 2 for x in ys)
        if den: out.append(sum((x - mx) * (v - mv) for x, v in zip(ys, vs)) / den * 10)
    out.sort(); return [round(out[int(.025 * len(out))], 2), round(out[int(.975 * len(out))], 2)]
def summarise(f):
    return dict(places=len(f['places']), years=f"{f['years'][0]}-{f['years'][-1]}", n_years=len(f['years']),
                degrees_per_decade=round(theilsen(f['years'], f['Y']), 3),
                chance_percent=round(chance(f['years'], f['Y']), 2), boot95=boot_ci(f['years'], f['Y']))
if __name__ == '__main__':
    obs, coast = load(sys.argv[1], sys.argv[2]); R = {}
    for label, data in [('profiles', obs), ('coastal', coast), ('combined', obs + coast)]:
        R[label] = {}
        for month in (5, 6, 7, 8, 9, 10):
            f = fit(data, month)
            if f: R[label][str(month)] = summarise(f)
    for label, data, mp in [('august_qc1_profiles_plus_coastal', [o for o in obs if o['qc'] == '1.0'] + coast, 5),
                            ('august_places_ge3', obs + coast, 3), ('august_places_ge8', obs + coast, 8)]:
        f = fit(data, 8, minplace=mp)
        R[label] = dict(places=len(f['places']), n_years=len(f['years']),
                        degrees_per_decade=round(theilsen(f['years'], f['Y']), 3),
                        chance_percent=round(chance(f['years'], f['Y']), 2)) if f else None
    f = fit(obs + coast, 8)
    for label, years in [('august_without_first_10', [y for y in f['years'] if y > f['years'][0] + 9]),
                         ('august_without_last_10', [y for y in f['years'] if y <= f['years'][-1] - 10])]:
        R[label] = dict(n_years=len(years), degrees_per_decade=round(theilsen(years, f['Y']), 3),
                        chance_percent=round(chance(years, f['Y'], 4000), 2))
    def region(o):
        if o['lat'] >= 59.3: return 'Gulf of Finland'
        if o['lat'] < 58.7 and o['lon'] < 24.6: return 'Gulf of Riga'
        return 'Other'
    aug = [o for o in obs if o['month'] == 8 and region(o) != 'Other']
    regs = ['Gulf of Finland', 'Gulf of Riga']; years = sorted({o['year'] for o in aug})
    Rm = {r: 0 for r in regs}; Y = {y: 0 for y in years}; b = 0
    for _ in range(2000):
        R1 = {r: statistics.mean([o['temp'] - Y[o['year']] - b * (o['day'] - 15.5) for o in aug if region(o) == r]) for r in regs}
        Y1 = {y: statistics.mean([o['temp'] - R1[region(o)] - b * (o['day'] - 15.5) for o in aug if o['year'] == y]) for y in years}
        m = statistics.mean(Y1.values()); Y1 = {y: v - m for y, v in Y1.items()}
        den = sum((o['day'] - 15.5) ** 2 for o in aug)
        b1 = sum((o['day'] - 15.5) * (o['temp'] - R1[region(o)] - Y1[o['year']]) for o in aug) / den
        if max(abs(R1[r] - Rm[r]) for r in regs) < 1e-9: Rm, Y, b = R1, Y1, b1; break
        Rm, Y, b = R1, Y1, b1
    rng = random.Random(3); byyear = collections.defaultdict(list)
    for o in aug: byyear[o['year']].append(o)
    diffs = []
    for _ in range(2000):
        sample = [o for y in [rng.choice(years) for _ in years] for o in byyear[y]]
        ym = {y: statistics.mean([o['temp'] for o in sample if o['year'] == y]) for y in {o['year'] for o in sample}}
        g1 = [o['temp'] - ym[o['year']] for o in sample if region(o) == 'Gulf of Riga']
        g0 = [o['temp'] - ym[o['year']] for o in sample if region(o) == 'Gulf of Finland']
        if g1 and g0: diffs.append(statistics.mean(g1) - statistics.mean(g0))
    diffs.sort()
    R['region_august_profiles'] = dict(
        gulf_of_riga_minus_finland_c=round(Rm['Gulf of Riga'] - Rm['Gulf of Finland'], 2),
        boot95_years=[round(diffs[int(.025 * len(diffs))], 2), round(diffs[int(.975 * len(diffs))], 2)],
        n={r: sum(region(o) == r for o in aug) for r in regs},
        raw_mean={r: round(statistics.mean([o['temp'] for o in aug if region(o) == r]), 2) for r in regs})
    R['counts'] = dict(sdc_bbox=20874, sdc_kept=8027, sdc_dedup=7693, emodnet_bbox=13201, emodnet_ee_water=4067,
                       emodnet_after_dedup=3612, emodnet_new=1471, profiles_dedup=len(obs),
                       coastal_station_days=len(coast), coastal_stations=len({o['place'] for o in coast}))
    json.dump(R, open(os.path.join(HERE, 'result.json'), 'w'), indent=1)
    with open(os.path.join(HERE, 'years.csv'), 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n'); w.writerow(['year', 'august_c'])
        for y in f['years']: w.writerow([y, round(f['Y'][y], 2)])
    print(json.dumps(R['combined'], indent=1))
    try:
        import matplotlib; matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        xs = f['years']; ys = [f['Y'][y] for y in xs]; slope = theilsen(xs, f['Y']) / 10
        mid = statistics.mean(xs)
        fig, ax = plt.subplots(figsize=(9, 5), facecolor='#0d1117'); ax.set_facecolor('#0d1117')
        ax.scatter(xs, ys, c='#ff8a4c', edgecolors='white', zorder=3)
        ax.plot(xs, [slope * (x - mid) for x in xs], color='#4aa3ff', lw=2)
        ax.axhline(0, color='#5b6875', lw=.8); ax.grid(color='#1e2732')
        ax.set_ylabel('August, degrees C from the average August', color='#e6edf3')
        ax.set_title("Estonia's sea in August, each place against itself", color='#e6edf3')
        ax.tick_params(colors='#b8c3ce')
        for s in ax.spines.values(): s.set_color('#2b3442')
        fig.tight_layout(); fig.savefig(os.path.join(HERE, 'warming.png'), dpi=100, facecolor=fig.get_facecolor())
    except ImportError:
        print('matplotlib missing: warming.png not redrawn')
