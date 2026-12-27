"""Shared bits: borders, folders, levels. Standard library only."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BORDERS = json.load(open(ROOT + '/data/borders.json', encoding='utf-8'))
LEVELS = ['Dark', 'Found', 'Fetched', 'Drawn', 'Checked', 'Tested']
# Files that prove each level. A level counts only if every level below it is there too.
PROOF = {1: ['source.json'], 2: ['fetch.py', 'sample.csv'], 3: ['grid.csv', 'map.png'], 4: ['quality.md'], 5: ['test.md']}
STROKE_COLUMNS = 'time_utc,lat,lon,kind,peak_current_ka,error_km'
CELL = 0.1  # degrees


def folder(cc):
    return f'{ROOT}/countries/{cc}'


def level(cc):
    n = 0
    for k, files in PROOF.items():
        if not all(os.path.exists(f'{folder(cc)}/{f}') for f in files):
            break
        n = k
    return n


def country_folders():
    return sorted(d for d in os.listdir(ROOT + '/countries') if not d.startswith(('_', '.')) and os.path.isdir(folder(d)))


def load(path, default=None):
    return json.load(open(path, encoding='utf-8')) if os.path.exists(path) else default
