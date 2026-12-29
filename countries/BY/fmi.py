"""Belarus: single strokes from Finland's open service, for the mast test (masts.py) and check.py. They are NOT the map.
usage: python3 fmi.py 2025-05-01 2025-10-01 fmi-2025.csv        (end not included; one file per summer)
Finnish Meteorological Institute, CC BY 4.0, no key. Same requests as countries/LT/fetch.py, with a box around Belarus."""
import importlib.util, os, sys
s = importlib.util.spec_from_file_location('lt', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'LT', 'fetch.py'))
lt = importlib.util.module_from_spec(s); s.loader.exec_module(lt)
lt.BBOX = '22.8,51.0,33.2,56.5'
if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    lt.main(sys.argv)
