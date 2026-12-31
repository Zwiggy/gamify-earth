"""Which Finnish lakes are regulated, and since when: from Syke's lake register (CC BY 4.0, no key). usage: python3 levels/FI/regulated.py     writes levels/FI/regulated.csv
kind: 1 in force, 2 ended or never started, 3 follows the natural flow, 4 power station permit, 5 other. from_year is empty where the register does not say."""
import csv, importlib.util, os
H = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('lakes', H + '/../../lakes/FI/fetch.py'); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)

if __name__ == '__main__':
    L.B = 'https://rajapinnat.ymparisto.fi/api/jarvirajapinta/1.0/odata/'
    P = {s['Saannostely_Id']: s for s in L.get('Saannostely', orderby='Saannostely_Id')}; J = L.get('JarviSaannostely', orderby='Jarvi_Id'); N = {}
    for i in range(0, len(J), 10):
        for r in L.get('Jarvi', filter=' or '.join(f"Jarvi_Id eq {j['Jarvi_Id']}" for j in J[i:i + 10]), select='Jarvi_Id,Nro,Nimi'): N[r['Jarvi_Id']] = r
    with open(H + '/regulated.csv', 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow('lake_id,lake_number,lake,project,kind,from_year'.split(','))
        for j in J: p = P.get(j['Saannostely_Id'], {}); n = N.get(j['Jarvi_Id'], {}); w.writerow([j['Jarvi_Id'], n.get('Nro'), n.get('Nimi'), p.get('Nimi'), p.get('SaannostelyTyyppi_Id'), (j['VuosiAlku'] or '').strip()])
    print(len(J), 'lakes in', len(P), 'projects,', len(N), 'with a number')
