"""Fetch the electric field at Sodankylä, one file a day, from the CEDA archive.

    python3 efield/FI/fetch.py FOLDER

Needs a free CEDA account. Make a token at https://services.ceda.ac.uk/account/token/
and save it in ~/.config/ceda-token (never in this repo). It lasts three days.
Every file is checked against the archive's own checksum. Files already there are kept.
"""
import hashlib, json, pathlib, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = "/badc/glocaem/data/sodankyla/1minute"
LIST = "https://data.ceda.ac.uk"
GET = "https://dap.ceda.ac.uk"


def listing(path):
    for n in range(4):
        try:
            with urllib.request.urlopen(f"{LIST}{path}?json", timeout=60) as r:
                return json.load(r)["items"]
        except OSError:
            if n == 3:
                raise
            time.sleep(2 * (n + 1))


def main(folder):
    folder = pathlib.Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    token = (pathlib.Path.home() / ".config/ceda-token").read_text().strip()
    years = [i["path"] for i in listing(ROOT) if i["type"] == "dir"]
    with ThreadPoolExecutor(4) as pool:
        months = [i["path"] for y in pool.map(listing, years) for i in y if i["type"] == "dir"]
        files = [i for m in pool.map(listing, months) for i in m if i["name"].endswith(".csv")]

        def one(item):
            out = folder / item["name"]
            good = lambda b: hashlib.md5(b).hexdigest() == item["md5"]
            if out.exists() and good(out.read_bytes()):
                return "kept"
            for n in range(4):
                try:
                    ask = urllib.request.Request(f"{GET}{item['path']}?download=1")
                    # unredirected: the token goes to CEDA and nowhere else
                    ask.add_unredirected_header("Authorization", "Bearer " + token)
                    with urllib.request.urlopen(ask, timeout=90) as r:
                        body = r.read()
                    if good(body):
                        out.write_bytes(body)
                        return "fetched"
                except OSError:
                    pass
                time.sleep(2 * (n + 1))
            return "failed " + item["name"]

        done = list(pool.map(one, files))
    bad = [d for d in done if d.startswith("failed")]
    print(len(files), "files,", done.count("fetched"), "fetched,", done.count("kept"), "kept,", len(bad), "failed")
    print("\n".join(bad))
    return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
