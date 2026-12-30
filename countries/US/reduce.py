"""United States: shrinks the big NLDN download to one small file per year, $US_DATA/nldn-YYYY.npz. Needs h5py, numpy. About 15 minutes.
Kept: flashes to the ground per month and per local solar hour, on the source's own 0.1 degree cells. As the authors advise, weak negative
flashes (under 10 kA) are taken off, because newer sensors see more of them and many are cloud lightning."""
import os, shutil, tarfile
from multiprocessing import Pool
import h5py
import numpy as np
from fetch import DATA, have


def one(p):
    y = os.path.basename(p)[:4]
    f = h5py.File(p, 'r')
    n = lambda k: np.nan_to_num(f[k][:])
    t = n('nCntGrid') - n('nIpLowGrid') + n('pCntGrid')                       # local solar hour, lat, lon, month
    np.savez_compressed(f'{DATA}/nldn-{y}', month=t.sum(0).transpose(2, 0, 1).astype('f4'), hod=t.sum(3).astype('f4'),
                        area=f['gridArea'][:], lat=f['lat'][:], lon=f['lon'][:])
    f.close(); os.remove(p)
    return y, float(t.sum())


if __name__ == '__main__':
    T, jobs = DATA + '/tmp', []
    os.makedirs(T, exist_ok=True)
    with Pool(2) as pool, tarfile.open(have('nldn.tgz'), 'r|gz') as tar:
        for m in tar:
            if m.isfile() and m.name.endswith('.nc'):
                while sum(not j.ready() for j in jobs) > 2:                     # each file is 5 GB unpacked in memory: two at a time
                    next(j for j in jobs if not j.ready()).wait()
                p = f'{T}/{os.path.basename(m.name)}'
                with open(p, 'wb') as o:
                    shutil.copyfileobj(tar.extractfile(m), o, 1 << 22)
                jobs.append(pool.apply_async(one, (p,)))
        for j in jobs:
            print(*j.get(), flush=True)
