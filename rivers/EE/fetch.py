"""Estonia's daily river flow and lake level from Keskkonnaagentuur (Estonian Environment
Agency) open hydrometric data, CC BY 4.0, no key. Daily checked series via the EstModel
service behind ilmateenistus.ee historical observations: parameter Q is flow in cubic
metres a second, H is level in metres above the gauge's own zero (written here in cm).
The current year is flagged UNCHECKED by the service and kept, flagged, in the output.
Station places, waters and basins come from the agency's hourly service
(keskkonnaandmed.envir.ee/f_hydroseire); regulated marks are in regulated.csv.
usage: python3 rivers/EE/fetch.py flow|level DAYS.csv   standard library only
Writes id,name,lat,lon,day,value,water,basin,regulated,flag, each place's days in order."""
import csv, json, sys, time, urllib.request

# id, EstModel code, name, lat, lon, water, basin, regulated, kind
STATIONS = [
 (41061,'SJA8821000','Ahja',58.209401,27.112593,'Ahja','Emajõgi','no','flow'),
 (41163,'SJA9946000','Alajõe',59.030896,27.39296,'Alajõgi','Alajõgi','no','flow'),
 (41183,'SJA9683000','Audru',58.423455,24.318862,'Audru','Audru','no','flow'),
 (41202,'SJA2401000','Separa',58.966152,27.036676,'Avijõgi','Avijõgi','no','flow'),
 (41058,'SJA7196000','Elva',58.211619,26.434671,'Elva','Emajõgi','no','flow'),
 (41022,'SJA5524000','Rannu-Jõesuu',58.385461,26.134033,'Võrtsjärv','Emajõgi','no','level'),
 (41025,'SJA7331000','Tartu',58.380022,26.726181,'Emajõgi','Emajõgi','','flow'),
 (41131,'SJA1593000','Põhjaka I',58.892222,25.669553,'Esna','Pärnu','','flow'),
 (41140,'SJA4385000','Riisa',58.479727,24.994434,'Halliste','Pärnu','','flow'),
 (41087,'SJA3814000','Kehra',59.344362,25.340421,'Jägala','Jägala','','flow'),
 (41112,'SJA9179000','Kasari',58.726634,23.99693,'Kasari','Kasari','no','flow'),
 (41107,'SJA4444000','Keila',59.308791,24.434706,'Keila','Keila','no','flow'),
 (41077,'SJA1098000','Sämi',59.373078,26.582772,'Kunda','Kunda','no','flow'),
 (41063,'SJA2259000','Kääpa',58.700695,26.848988,'Kääpa','Kääpa','no','flow'),
 (41159,'SJB4324000','Elu',58.51293,22.697379,'Leisi','Leisi','no','flow'),
 (41097,'SJA1582000','Pajupea',59.380909,24.968918,'Leivajõgi','Pirita','','flow'),
 (41080,'SJA7798000','Arbavere',59.440044,25.963534,'Loobu','Loobu','no','flow'),
 (41154,'SJA7233000','Luguse',58.81026,22.712464,'Luguse','Luguse','no','flow'),
 (41156,'SJA6159000','Uue-Lõve',58.356544,22.834082,'Lõve','Lõve','no','flow'),
 (41200,'SJA7746000','Narva karjäär',59.267222,27.857163,'Mustajõgi (Kirjaku pkr.)','Narva','','flow'),
 (41195,'SJA6683000','Taheva',57.598466,26.349383,'Mustjõgi','Mustjõgi','no','flow'),
 (41010,'SJA4515000','Narva linn',59.382752,28.206653,'Narva','Narva','','flow'),
 (41001,'SJA2718000','Vasknarva',59.001003,27.740386,'Narva','Narva','','flow'),
 (41905,'SJA4875000','Kulgu sadam',59.343576,28.172605,'Narva reservoir','Narva','yes','level'),
 (41137,'SJA6334000','Aesoo',58.515303,25.061826,'Navesti','Pärnu','','flow'),
 (41028,'SJA3204000','Tõrve',58.602486,26.374895,'Pedja','Emajõgi','no','flow'),
 (41920,'SJA5411000','Mehikoorma',58.237748,27.474825,'Peipsi','Narva','no','level'),
 (41925,'SJA5000000','Mustvee',58.846978,26.952581,'Peipsi','Narva','no','level'),
 (41922,'SJA8843000','Praaga',58.436297,27.235444,'Peipsi','Narva','no','level'),
 (41157,'SJA6279000','Kloostrimetsa',59.466291,24.879519,'Pirita','Pirita','','flow'),
 (41015,'SJA5928000','Korela',57.88534,27.726254,'Piusa','Piusa','no','flow'),
 (41184,'SJA8796000','Reola',58.273392,26.742114,'Porijõgi','Emajõgi','no','flow'),
 (41133,'SJA4084000','Tori',58.799416,25.476489,'Prandi','Pärnu','','flow'),
 (41074,'SJA2129000','Lüganuse',59.38386,27.039066,'Purtse','Purtse','','flow'),
 (41175,'SJA8256000','Pajusi',58.703248,25.927792,'Põltsamaa','Emajõgi','','flow'),
 (41085,'SJA4401000','Pudisoo',59.508708,25.594639,'Pudisoo','Pudisoo','no','flow'),
 (41127,'SJA2731000','Oore',58.463253,24.767669,'Pärnu','Pärnu','no','flow'),
 (41125,'SJB3766000','Särevere',58.788998,25.42111,'Pärnu','Pärnu','','flow'),
 (41126,'SJA0234000','Tahkuse',58.518491,24.915769,'Pärnu','Pärnu','','flow'),
 (41193,'SJA5604000','Toila-Oru',59.423112,27.530023,'Pühajõgi','Pühajõgi','','flow'),
 (41065,'SJA2558000','Roostoja',59.023744,27.105679,'Rannapungerja','Rannapungerja','no','flow'),
 (41197,'SJA9057000','Laadi',58.267446,24.646768,'Reiu','Pärnu','','flow'),
 (41174,'SJA7595000','Kaansoo',58.577203,25.221699,'Saarjõgi','Pärnu','','flow'),
 (41132,'SJA4331000','Põhjaka II',58.889139,25.676698,'Särgvere pkr.','Pärnu','','flow'),
 (41198,'SJA4907000','Nurme',58.446319,24.497713,'Sauga','Pärnu','','flow'),
 (41201,'SJA8909000','Varangu',59.472221,26.351556,'Selja','Seljajõgi','no','flow'),
 (41066,'SJA8056000','Tudulinna',59.036109,27.088872,'Tagajõgi','Rannapungerja','','flow'),
 (41191,'SJA3914000','Roosisaare',57.84683,26.980847,'Tamula','Võhandu','no','level'),
 (41199,'SJA8903000','Tarvastu',58.228727,25.884369,'Tarvastu','Emajõgi','no','flow'),
 (41070,'SJA6842000','Tänassilma',58.394902,25.822117,'Tänassilma','Emajõgi','no','flow'),
 (41082,'SJA8764000','Vanaküla',59.467783,25.789245,'Valgejõgi','Valgejõgi','no','flow'),
 (41117,'SJA8799000','Valgu',58.817888,24.645014,'Velise','Kasari','','flow'),
 (41116,'SJA9204000','Konuvere',58.807783,24.412884,'Vigala','Kasari','','flow'),
 (41110,'SJA3959000','Vihterpalu',59.25211,23.866549,'Vihterpalu','Vihterpalu','no','flow'),
 (41128,'SJA1133000','Vodja',58.938982,25.644459,'Vodja','Pärnu','','flow'),
 (41192,'SJA5230000','Kirumpää',57.866022,26.993284,'Võhandu','Võhandu','no','flow'),
 (41019,'SJA4456000','Räpina',58.095585,27.454581,'Võhandu','Võhandu','','flow'),
 (41067,'SJA3413000','Tõlliste',57.851069,26.132519,'Väike Emajõgi','Emajõgi','no','flow'),
 (41103,'SJA2072000','Hüüru',59.380265,24.534933,'Vääna','Vääna','no','flow'),
 (41069,'SJA2835000','Tõrva',58.003807,25.92112,'Õhne','Emajõgi','','flow'),
 (41022,'SJA5524000','Rannu-Jõesuu',58.385461,26.134033,'Emajõgi','Emajõgi','','flow'),
]


def get(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={'Accept': 'application/json',
                'User-Agent': 'gamify-earth rivers/EE fetch (open data, CC BY 4.0)'})
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r)
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def main():
    kind, out = sys.argv[1], sys.argv[2]
    param = 'Q' if kind == 'flow' else 'H'
    rows = []
    for sid, code, name, lat, lon, water, basin, regulated, k in STATIONS:
        if k != kind:
            continue
        data = get(f'https://estmodel.envir.ee/stations/{code}/measurements'
                   f'?parameter={param}&start-year=1860&end-year=2100')
        for d in data:
            value = d['value'] if kind == 'flow' else round(d['value'] * 100)
            rows.append([sid, name, lat, lon, d['startDate'], value, water, basin,
                         regulated, d.get('qualityFlag', '')])
        print(name, len(data), flush=True)
        time.sleep(0.5)
    rows.sort(key=lambda r: (r[0], r[4]))
    with open(out, 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n')
        w.writerow('id,name,lat,lon,day,value,water,basin,regulated,flag'.split(','))
        w.writerows(rows)
    print(len(rows), 'rows,', len({r[0] for r in rows}), 'places,',
          min(r[4] for r in rows), 'to', max(r[4] for r in rows))


if __name__ == '__main__':
    main()
