"""Leave out ice dates and thicknesses that cannot be right, by the rules in plan.md. usage: python3 ice/FI/clean.py ICE.csv CLEAN.csv     needs numpy, pandas"""
import os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test import dates, load, thick
d = load(sys.argv[1]); o, ob = dates(d, 'out'); f, fb = dates(d, 'frozen'); c, cb = thick(d); bad = pd.concat([ob, fb, cb])[['place', 'day', 'kind']]; k = pd.MultiIndex.from_frame(d[['place', 'day', 'kind']]).isin(pd.MultiIndex.from_frame(bad))
d[~k].rename(columns={'place': 'id'}).drop(columns='t').to_csv(sys.argv[2], index=False, lineterminator='\n'); print(bad.merge(d, on=['place', 'day', 'kind'])[['name', 'day', 'kind', 'value']].to_string()); print(len(d), 'rows,', int(k.sum()), 'left out')
