"""Recompute A (numpy/scipy) -- critical folder: MC E1/E2/H1/H2/C0 + TN-eta. Reads RAW npz/jsonl + prereg definitions only.
Usage: python crit_recheck_A.py OUT.json"""
import sys, json, glob, os, itertools
import numpy as np
from scipy import optimize, interpolate

ROOT = '/workspace/physics_open/critical/results'
rng = np.random.default_rng(31415926)
NB_E1, NB_E2 = 300, 60

def rows_for(tag, q):
    rows = []
    for f in sorted(glob.glob('%s/raw/%s_q%d_L*_b*.npz' % (ROOT, tag, q))):
        z = np.load(f); b = z['blocks']
        if len(b) < 20: continue
        nb = 50 if len(b) >= 50 else len(b)
        bb = b[:len(b) // nb * nb].reshape(nb, -1, b.shape[1]).sum(axis=1)
        beta = float(z['beta']); d = 2 * np.pi / q
        tot = bb.sum(0); loo = tot[None, :] - bb
        def est(s, kind):
            R = 0.5 * (s[..., 0] + s[..., 2]) / s[..., 4]
            if kind == 'R': return R
            if kind == 'ups': return -2.0 / beta * np.log(R) / d ** 2
            return s[..., 6] / s[..., 5]
        row = dict(L=int(z['L']), beta=beta, nblocks=nb, nrawblocks=len(b))
        for kind in ('R', 'ups', 'chi'):
            full = float(est(tot, kind)); l = est(loo, kind)
            row[kind] = full; row['d' + kind] = float(np.sqrt((nb - 1) / nb * np.sum((l - l.mean()) ** 2)))
        rows.append(row)
    return rows

def quad_fit(rows, L, key, grid=None):
    pts = sorted([r for r in rows if r['L'] == L], key=lambda r: r['beta'])
    x = np.array([p['beta'] for p in pts]); y = np.array([p[key] for p in pts]); e = np.array([p['d' + key] for p in pts])
    xc = x.mean(); X = np.vander(x - xc, 3); w = 1 / e ** 2
    cov = np.linalg.inv(X.T @ (X * w[:, None])); c = cov @ (X.T @ (w * y))
    if grid is None: return c, cov, xc
    V = np.vander(grid - xc, 3)
    return V @ c, np.sqrt(np.einsum('ij,jk,ik->i', V, cov, V))

def wm_chi2_min(Ls, U, E, betas):
    """U,E: (nL, nbeta). min over C of sum ((U - a(1+1/(2lnL+C)))/E)^2, vectorised Gauss-Newton after coarse scan"""
    t = 2 * np.log(np.array(Ls, float))[:, None]; a = 2 / (np.pi * betas)[None, :]
    lo = -t.min() + 0.05
    def chi2(C): return np.sum(((U - a * (1 + 1 / (t + C[None, :]))) / E) ** 2, axis=0)
    Cs = np.linspace(max(lo, -4.0), 60.0, 400); best = np.array([chi2(np.full(len(betas), c)) for c in Cs])
    C = Cs[np.argmin(best, axis=0)].copy(); c2 = best.min(axis=0)
    for _ in range(25):
        den = t + C[None, :]
        r = (U - a * (1 + 1 / den)) / E; J = a / den ** 2 / E
        step = np.sum(r * J, axis=0) / np.maximum(np.sum(J * J, axis=0), 1e-300)
        Cn = np.clip(C - 0.0 - (-step), lo, 1e3)   # r = y - f, dr/dC = +a/den^2/E -> C_new = C - sum(r*dr)/sum(dr^2)
        Cn = np.clip(C - step, lo, 1e3)
        c2n = chi2(Cn); ok = c2n < c2; C = np.where(ok, Cn, C); c2 = np.where(ok, c2n, c2)
    return c2, C

def e1(rows, Lmin, Lmax, grid):
    Ls = sorted({r['L'] for r in rows if Lmin <= r['L'] <= Lmax})
    U = []; E = []
    for L in Ls:
        u, e = quad_fit(rows, L, 'ups', grid); U.append(u); E.append(e)
    c2, C = wm_chi2_min(Ls, np.array(U), np.array(E), grid)
    i = int(np.argmin(c2)); return float(grid[i]), float(c2[i]), len(Ls) - 1, c2, float(C[i])

def perturb(rows):
    return [dict(r, ups=r['ups'] + rng.normal() * r['dups'], chi=r['chi'] + rng.normal() * r['dchi']) for r in rows]

def chen(X, bc, a0, a1, a2, C1, C2):
    L, b = X; eps = bc - b; l = np.log(L)
    return L ** 1.75 * np.abs(l + C1) ** 0.125 * (a0 + a1 * eps * (l + C2) ** 2 + a2 * eps ** 2 * (l + C2) ** 4)

STARTS = [[1.053, 0.8, -0.2, 0, 0, 0], [1.05, 1.0, -0.1, 0.01, 1, 1], [1.06, 0.8, -0.2, 0.0, 3.0, 0.7], [1.056, 0.9, -0.15, 0.007, 0.5, 0.5], [1.04, 0.7, -0.3, 0, 2, 2]]
def e2(rows, Lmin, p0s=None, starts=STARTS):
    sel = [r for r in rows if r['L'] >= Lmin]
    L = np.array([r['L'] for r in sel], float); b = np.array([r['beta'] for r in sel]); y = np.array([r['chi'] for r in sel]); e = np.array([r['dchi'] for r in sel])
    best = None
    for p0 in (p0s or starts):
        try:
            s = optimize.least_squares(lambda p: (chen((L, b), *p) - y) / e, np.array(p0, float), method='lm', max_nfev=20000)
        except Exception: continue
        c2 = float(np.sum(s.fun ** 2))
        if best is None or c2 < best[1]: best = (s, c2)
    s, c2 = best
    cov = np.linalg.pinv(s.jac.T @ s.jac)
    return s.x, np.sqrt(np.diag(cov)), c2, len(y) - 6

def ising(rows):
    bc = np.log(1 + np.sqrt(2)) / 2; Ls = sorted({r['L'] for r in rows}); cross = {}
    for L in Ls:
        if 2 * L not in Ls: continue
        c1, _, x1 = quad_fit(rows, L, 'R'); c2, _, x2 = quad_fit(rows, 2 * L, 'R')
        # difference polynomial in beta (shift to common origin 0.44)
        p1 = np.poly1d(c1); p2 = np.poly1d(c2)
        d = np.poly1d([0]); 
        f = lambda bb: p1(bb - x1) - p2(bb - x2)
        grid = np.linspace(0.430, 0.450, 20001); v = f(grid); s = np.where(np.diff(np.sign(v)))[0]
        if len(s): cross[L] = float(optimize.brentq(f, grid[s[0]], grid[s[0] + 1]))
    sc = {}
    for L in Ls:
        r = [x for x in rows if x['L'] == L and abs(x['beta'] - 0.4407) < 1e-6]
        if r: sc[L] = (r[0]['chi'] / L ** 1.75, r[0]['dchi'] / L ** 1.75)
    return dict(betac_exact=float(bc), crossings_L_2L=cross, chi_over_L74_at_0p4407=sc, Ls=Ls)

# ------------------------------- TN -------------------------------
def tn_load(name):
    d = {}
    for l in open('%s/tn/%s.jsonl' % (ROOT, name)):
        r = json.loads(l); d[(round(r['beta'], 6), r['chi'])] = r
    return d

def tn_crossings(d, eta, tkind):
    betas = sorted({k[0] for k in d}); chis = sorted({k[1] for k in d}); out = []
    for c1, c2 in zip(chis[:-1], chis[1:]):
        bs = [b for b in betas if (b, c1) in d and (b, c2) in d and d[(b, c1)]['m'] > 1e-6 and d[(b, c2)]['m'] > 1e-6]
        if len(bs) < 4: continue
        xe = []; lx = []
        for b in bs:
            r1, r2 = d[(b, c1)], d[(b, c2)]
            xe.append(-(np.log(r2['m']) - np.log(r1['m'])) / (np.log(r2['xi']) - np.log(r1['xi']))); lx.append(0.5 * (np.log(r1['xi']) + np.log(r2['xi'])))
        xe, lx, bs = map(np.array, (xe, lx, bs))
        g = xe - (eta / 2 if tkind == 'T0' else eta / 2 - 1 / (16 * lx))
        sp = interpolate.CubicSpline(bs, g); sl = interpolate.CubicSpline(bs, lx)
        roots = [optimize.brentq(sp, bs[i], bs[i + 1]) for i in range(len(bs) - 1) if g[i] * g[i + 1] < 0]
        if roots: out.append(dict(chi1=c1, chi2=c2, beta_star=float(roots[0]), lnxi=float(sl(roots[0]))))
    return out

def tn_fit(cr, form, npairs):
    cr = cr[-npairs:]; l = np.array([c['lnxi'] for c in cr]); y = np.array([c['beta_star'] for c in cr])
    npar = {'X1': 2, 'X2': 3, 'X3': 3, 'P1': 2, 'P2': 3}[form]
    if len(y) < npar: return None
    mod = {'X1': lambda p: p[0] + p[1] / l ** 2, 'X2': lambda p: p[0] + p[1] / (l + p[2]) ** 2, 'X3': lambda p: p[0] + p[1] / l ** 2 + p[2] / l ** 3,
           'P1': lambda p: p[0] + p[1] * np.exp(-l), 'P2': lambda p: p[0] + p[1] * np.exp(-l) + p[2] * np.exp(-2 * l)}[form]
    s = optimize.least_squares(lambda p: mod(p) - y, np.r_[y[-1], np.zeros(npar - 1)], method='lm', max_nfev=50000)
    dof = len(y) - npar
    if dof > 0:
        cov = np.linalg.pinv(s.jac.T @ s.jac) * np.sum(s.fun ** 2) / dof; err = float(np.sqrt(cov[0, 0]))
    else: err = float('nan')
    return dict(form=form, npairs=npairs, betac=float(s.x[0]), err=err, dof=dof)

def tn_analysis(name, eta, kind):
    d = tn_load(name); res = dict(name=name, crossings={}, fits=[])
    forms = ['X1', 'X2', 'X3'] if kind == 'bkt' else ['P1', 'P2']
    for t in (['T0', 'T1'] if kind == 'bkt' else ['T0']):
        cr = tn_crossings(d, eta, t); res['crossings'][t] = cr
        for form, n in itertools.product(forms, (3, 4, 5)):
            if len(cr) >= n:
                r = tn_fit(cr, form, n)
                if r: r['target'] = t; res['fits'].append(r)
    return res

if __name__ == '__main__':
    out = {}
    CFG = {'q5hi': (5, np.linspace(1.040, 1.070, 301)), 'xy': (64, np.linspace(1.105, 1.135, 301))}
    for tag, (q, grid) in CFG.items():
        rows = rows_for(tag, q); res = dict(nrows=len(rows), Ls=sorted({r['L'] for r in rows}), sweeps_per_row=sorted({r['nrawblocks'] * 200 for r in rows}), nan_rows=sum(1 for r in rows if not np.isfinite(r['dups'])))
        res['upsilon'] = {str(r['L']) + '@%.4f' % r['beta']: [r['ups'], r['dups']] for r in rows}
        res['E1'] = {}
        for Lmin in (16, 24, 32, 48):
            bc, c2, dof, c2curve, Cbest = e1(rows, Lmin, 256, grid)
            bs = [e1(perturb(rows), Lmin, 256, grid)[0] for _ in range(NB_E1)]
            res['E1'][Lmin] = dict(betac=bc, stat=float(np.std(bs, ddof=1)), chi2=c2, dof=dof, C=Cbest, edge=bool(bc <= grid[0] + 1e-9 or bc >= grid[-1] - 1e-9))
            if Lmin == 32: res['E1_chi2_min_over_beta_per_dof'] = c2 / dof
        b0 = res['E1'][32]['betac']; sysv = max(abs(res['E1'][k]['betac'] - b0) for k in (16, 24, 48))
        res['E1_final'] = dict(betac=b0, stat=res['E1'][32]['stat'], sys=sysv, tot=float(np.hypot(res['E1'][32]['stat'], sysv)))
        res['E2'] = {}
        for Lmin in (16, 24, 32, 48):
            try:
                p, err, c2, dof = e2(rows, Lmin)
                bs = []
                for _ in range(NB_E2):
                    try: bs.append(e2(perturb(rows), Lmin, p0s=[p])[0][0])
                    except Exception: pass
                res['E2'][Lmin] = dict(betac=float(p[0]), err_cov=float(err[0]), stat=float(np.std(bs, ddof=1)), chi2=c2, dof=dof)
            except Exception as ex: res['E2'][Lmin] = dict(err=str(ex))
        b0 = res['E2'][32]['betac']
        res['E2_final_prereg_sys_16_24_48'] = dict(betac=b0, stat=res['E2'][32]['stat'], sys=max(abs(res['E2'][k]['betac'] - b0) for k in (16, 24, 48) if 'betac' in res['E2'][k]))
        res['E2_final_code_sys_24_48'] = dict(betac=b0, stat=res['E2'][32]['stat'], sys=max(abs(res['E2'][k]['betac'] - b0) for k in (24, 48) if 'betac' in res['E2'][k]))
        out[tag] = res
        print(tag, res['E1_final'], flush=True)
    out['ising'] = ising(rows_for('ising', 2))
    out['TN'] = dict(q5=tn_analysis('q5', 0.25, 'bkt'), q8=tn_analysis('q8', 0.25, 'bkt'), ising_fine=tn_analysis('ising_fine', 0.25, 'pow') if False else tn_analysis('ising_fine', 0.25, 'power'))
    json.dump(out, open(sys.argv[1], 'w'), indent=1, default=float)
