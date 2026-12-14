#!/usr/bin/env python3
# Feasibility smoke test (designer). Counts only. Computes NO dipole.
import numpy as np, time
from astropy.io import fits
P='/workspace/open-ring-data/catwise/zenodo_8303800/'
t0=time.time()
h=fits.open(P+'catwise_agns_masked_final_w1lt16p5_alpha.fits', memmap=True)
d=h[1].data; cols=h[1].columns
print('NROWS', len(d)); print('NCOLS', len(cols.names)); print(cols.names)
flux=d['k']*d['nu_W1_iso']**d['alpha_W1']
sel=flux>8.52707e-28
print('N_flux_gt_cut', int(sel.sum()))
w1=d['w1']; print('w1 range', float(w1.min()), float(w1.max()), 'N w1<=16.4', int((w1<=16.4).sum()))
a=-d['alpha_W1'][sel]; print('mean alpha (S21 sign) sel', float(a.mean()), 'median', float(np.median(a)))
print('n nonfinite flux', int((~np.isfinite(flux)).sum()))
print('min |b| sel', float(np.abs(d['b'][sel]).min()))
m=fits.open(P+'MASKS_exclude_master_final.fits')[1].data
print('MASK rows', len(m), m.columns.names)
print('circles pa<=2 & r<15:', int(((m['pa']<=2)&(m['radius']<15)).sum()), 'ellipses pa>2:', int((m['pa']>2).sum()), 'radius in [15,30):', int(((m['radius']>=15)&(m['radius']<30)).sum()))
print('elapsed s', round(time.time()-t0,1))
