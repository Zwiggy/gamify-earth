"""Somalia: a rough outline of Somaliland, used only so that check.py and test.py do not count Somaliland's cells as sea.
The project's border for Somalia (data/borders.json) leaves Somaliland out, and no other border in the project takes it in,
so its cells are in no country, like the sea. This outline is built from the project's own borders (Somalia's western edge,
Ethiopia's and Djibouti's borders) and a coast along the Gulf of Aden TYPED IN BY HAND, a little out to sea, from Djibouti to
48.94 E. Its cells are neither land nor sea in the scripts: never the land around anything, never sea. Nothing in the map
comes from it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from common import BORDERS
COAST = [(43.25, 11.5), (43.5, 11.5), (44.0, 10.85), (44.5, 10.55), (45.0, 10.6), (45.7, 10.8), (46.4, 10.85), (47.2, 11.2),
         (48.0, 11.3), (48.94, 11.35)]   # by hand, west to east


def ring():
    """Somaliland as one ring of (lon, lat)."""
    def part(cc, a, b):
        r = [tuple(p) for p in BORDERS[cc]['rings'][0]]
        i, j = r.index(a), r.index(b)
        return r[i:j + 1] if i <= j else r[i:] + r[:j + 1]
    et = part('ET', (42.92, 11.0), (47.98, 8.0))[::-1]          # Ethiopia's border, east to west
    dj = part('DJ', (43.25, 11.5), (42.92, 11.0))[::-1]          # Djibouti's southern border, west to east
    so = part('SO', (47.98, 8.0), (48.94, 11.26))[::-1]          # Somalia's western edge, north to south
    return et + dj[1:] + COAST[1:] + so
