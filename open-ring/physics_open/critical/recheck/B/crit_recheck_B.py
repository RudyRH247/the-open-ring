"""Recompute B (plain-python statistics) -- critical folder. Raw npz/jsonl + prereg definitions only.
Differences vs a scipy-style implementation: pure-python quadratic fits and jackknife; finer beta grid (5e-5) + parabolic
refinement; coarse C scan + parabola; E2 by variable projection (linear a0,a1,a2) + Nelder-Mead multistart; natural-spline
TN crossings; closed-form linear TN extrapolations. Usage: python crit_recheck_B.py OUT.json"""
import sys, json, glob, math, itertools
import numpy as np
from scipy.interpolate import CubicSpline

ROOT = '/workspace/physics_open/critical/results'
RS = np.random.RandomState(271828)
NB_E1, NB_E2 = 400, 60

def jack_blocks(sums, fn):
    n = len(sums); tot = [sum(col) for col in zip(*sums)]
    full = fn(tot); loo = [fn([t - s for t, s in zip(tot, row)]) for row in sums]
    m = sum(loo) / n
    return full, math.sqrt((n - 1) / n * sum((v - m) ** 2 for v in loo))

def load_rows(tag, q):
    rows = []
    for f in sorted(glob.glob('%s/raw/%s_q%d_L*_b*.npz' % (ROOT, tag, q))):
        z = np.load(f); b = z['blocks']
        if len(b) < 20: continue
        nb = 50 if len(b) >= 50 else len(b); m = len(b) // nb
        sums = [list(b[i * m:(i + 1) * m].sum(axis=0)) for i in range(nb)]
        beta = float(z['beta']); d2 = (2 * math.pi / q) ** 2
        R = lambda s: 0.5 * (s[0] + s[2]) / s[4]
        ups = lambda s: (-2.0 / beta * math.log(R(s)) / d2) if R(s) > 0 else float("nan")
        chi = lambda s: s[6] / s[5]
        r = dict(L=int(z['L']), beta=beta, nraw=len(b))
        for k, fn in (('R', R), ('ups', ups), ('chi', chi)):
            v, e = jack_blocks(sums, fn); r[k] = v; r['d' + k] = e
        rows.append(r)
    return rows

def solve(Mx, v):
    n = len(v); A = [row[:] + [v[i]] for i, row in enumerate(Mx)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c])); A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c:
                f = A[r][c] / A[c][c]; A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]

def quad_coeffs(pts, key):
    xs = [p['beta'] for p in pts]; xc = sum(xs) / len(xs); ys = [p[key] for p in pts]; ws = [1 / p['d' + key] ** 2 for p in pts]
    M = [[sum(w * (x - xc) ** (i + j) for w, x in zip(ws, xs)) for j in range(3)] for i in range(3)]
    v = [sum(w * y * (x - xc) ** i for w, x, y in zip(ws, xs, ys)) for i in range(3)]
    Minv = [solve(M, [1.0 if i == k else 0.0 for i in range(3)]) for k in range(3)]   # columns of inverse
    return solve(M, v), Minv, xc

def quad_on_grid(rows, L, key, grid):
    pts = sorted([r for r in rows if r['L'] == L], key=lambda r: r['beta'])
    c, Mi, xc = quad_coeffs(pts, key)
    x = grid - xc; val = c[0] + c[1] * x + c[2] * x * x
    # variance = sum_ij v_i v_j Minv_ij, v=(1,x,x^2)
    var = Mi[0][0] + 2 * Mi[0][1] * x + (2 * Mi[0][2] + Mi[1][1]) * x ** 2 + 2 * Mi[1][2] * x ** 3 + Mi[2][2] * x ** 4
    return val, np.sqrt(var)

CGRID = np.arange(-4.0, 100.0 + 1e-9, 0.1)
def _c2_of_C(Ls, U, E, grid, C):
    t = 2 * np.log(np.array(Ls, float))[:, None]; a = (2 / (np.pi * grid))[None, :]
    den = t + C[None, :] if np.ndim(C) else t + C
    return (((U - a * (1 + 1 / np.where(den > 0.05, den, np.nan))) / E) ** 2).sum(axis=0)
def e1_curve(Ls, U, E, grid):
    """B v2 (corrected after reconciliation): coarse C scan (step 0.1) then vectorised ternary refinement per beta.
    (v1 used a 0.5 step + parabola, which is invalid: chi2(C) is a narrow dip of width ~0.3.)"""
    t = 2 * np.log(np.array(Ls, float))[:, None, None]; a = (2 / (np.pi * grid))[None, :, None]
    den = t + CGRID[None, None, :]
    c2 = (((U[:, :, None] - a * (1 + 1 / np.where(den > 0.05, den, np.nan))) / E[:, :, None]) ** 2).sum(axis=0)
    c2 = np.where(np.isnan(c2), np.inf, c2); i = np.argmin(c2, axis=1); Cb = CGRID[i]
    lo = Cb - 0.12; hi = Cb + 0.12
    for _ in range(60):
        m1 = lo + (hi - lo) / 3; m2 = hi - (hi - lo) / 3
        f1 = _c2_of_C(Ls, U, E, grid, m1); f2 = _c2_of_C(Ls, U, E, grid, m2)
        left = f1 < f2; hi = np.where(left, m2, hi); lo = np.where(left, lo, m1)
    Cf = 0.5 * (lo + hi); ff = _c2_of_C(Ls, U, E, grid, Cf)
    use = np.isfinite(ff) & (ff < c2[np.arange(len(grid)), i])
    return np.where(use, ff, c2[np.arange(len(grid)), i]), np.where(use, Cf, Cb)

def e1(rows, Lmin, Lmax, grid):
    Ls = sorted({r['L'] for r in rows if Lmin <= r['L'] <= Lmax}); U = []; E = []
    for L in Ls:
        u, e = quad_on_grid(rows, L, 'ups', grid); U.append(u); E.append(e)
    c2, Cb = e1_curve(Ls, np.array(U), np.array(E), grid); i = int(np.argmin(c2)); b = float(grid[i])
    if 0 < i < len(grid) - 1:
        a1, b1, c1 = c2[i - 1], c2[i], c2[i + 1]; d = a1 - 2 * b1 + c1
        if d > 0: b = float(grid[i] + 0.5 * (a1 - c1) / d * (grid[1] - grid[0]))
    return b, float(c2[i]), len(Ls) - 1, float(grid[i]), float(Cb[i])

def perturbed(rows):
    return [dict(r, ups=r['ups'] + RS.standard_normal() * r['dups'], chi=r['chi'] + RS.standard_normal() * r['dchi']) for r in rows]

def sdv(v): m = sum(v) / len(v); return math.sqrt(sum((a - m) ** 2 for a in v) / (len(v) - 1))

# ---- E2 by variable projection ----
def e2_setup(rows, Lmin):
    sel = [r for r in rows if r['L'] >= Lmin]
    return (np.array([r['L'] for r in sel], float), np.array([r['beta'] for r in sel]), np.array([r['chi'] for r in sel]), np.array([r['dchi'] for r in sel]))

def e2_chi2(par, data, ret=False):
    L, b, y, e = data; bc, C1, C2 = par; l = np.log(L); eps = bc - b
    f0 = L ** 1.75 * np.abs(l + C1) ** 0.125; Bm = np.column_stack([f0, f0 * eps * (l + C2) ** 2, f0 * eps ** 2 * (l + C2) ** 4])
    sol, *_ = np.linalg.lstsq(Bm / e[:, None], y / e, rcond=None); c2 = float((((Bm @ sol) - y) / e) @ (((Bm @ sol) - y) / e))
    return (c2, sol) if ret else c2

def nelder_mead(f, x0, steps, iters=1500, tol=1e-12):
    n = len(x0); pts = [list(x0)] + [[x0[j] + (steps[j] if j == i else 0) for j in range(n)] for i in range(n)]; vals = [f(p) for p in pts]
    for _ in range(iters):
        o = sorted(range(n + 1), key=lambda i: vals[i]); pts = [pts[i] for i in o]; vals = [vals[i] for i in o]
        if abs(vals[-1] - vals[0]) < tol * (1 + abs(vals[0])): break
        cen = [sum(p[j] for p in pts[:-1]) / n for j in range(n)]
        xr = [cen[j] + (cen[j] - pts[-1][j]) for j in range(n)]; fr = f(xr)
        if fr < vals[0]:
            xe = [cen[j] + 2 * (cen[j] - pts[-1][j]) for j in range(n)]; fe = f(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]: pts[-1], vals[-1] = xr, fr
        else:
            xc = [cen[j] + 0.5 * (pts[-1][j] - cen[j]) for j in range(n)]; fc = f(xc)
            if fc < vals[-1]: pts[-1], vals[-1] = xc, fc
            else:
                pts = [pts[0]] + [[pts[0][j] + 0.5 * (p[j] - pts[0][j]) for j in range(n)] for p in pts[1:]]; vals = [vals[0]] + [f(p) for p in pts[1:]]
    i = min(range(n + 1), key=lambda i: vals[i]); return pts[i], vals[i]

E2_STARTS = [(1.053, 0.0, 0.0), (1.05, 1.0, 1.0), (1.06, 3.0, 0.7), (1.056, 0.5, 0.5), (1.04, 2.0, 2.0), (1.065, -0.3, 0.6)]
def e2_fit(rows, Lmin, starts=E2_STARTS):
    data = e2_setup(rows, Lmin); best = None
    for s in starts:
        x, v = nelder_mead(lambda p: e2_chi2(p, data), list(s), [0.003, 0.5, 0.5])
        x, v = nelder_mead(lambda p: e2_chi2(p, data), x, [0.001, 0.2, 0.2])
        if best is None or v < best[1]: best = (x, v)
    c2, sol = e2_chi2(best[0], data, True)
    return best[0], c2, len(data[2]) - 6

def ising_block(rows):
    Ls = sorted({r['L'] for r in rows}); grid = np.arange(0.430, 0.450 + 1e-12, 1e-5); cross = {}
    qs = {}
    for L in Ls:
        c, Mi, xc = quad_coeffs(sorted([r for r in rows if r['L'] == L], key=lambda r: r['beta']), 'R'); qs[L] = (c, xc)
    for L in Ls:
        if 2 * L not in Ls: continue
        f = lambda b: (qs[L][0][0] + qs[L][0][1] * (b - qs[L][1]) + qs[L][0][2] * (b - qs[L][1]) ** 2) - (qs[2 * L][0][0] + qs[2 * L][0][1] * (b - qs[2 * L][1]) + qs[2 * L][0][2] * (b - qs[2 * L][1]) ** 2)
        v = f(grid); idx = [i for i in range(len(grid) - 1) if v[i] * v[i + 1] < 0]
        if idx: i = idx[0]; cross[L] = float(grid[i] - v[i] * (grid[i + 1] - grid[i]) / (v[i + 1] - v[i]))
    sc = {}
    for L in Ls:
        r = [x for x in rows if x['L'] == L and abs(x['beta'] - 0.4407) < 1e-6]
        if r: sc[L] = (r[0]['chi'] / L ** 1.75, r[0]['dchi'] / L ** 1.75)
    return dict(betac_exact=0.5 * math.log(1 + math.sqrt(2)), crossings_L_2L=cross, chi_over_L74_at_0p4407=sc, Ls=Ls)

# ---- TN ----
def tn_load(name):
    d = {}
    for l in open('%s/tn/%s.jsonl' % (ROOT, name)):
        r = json.loads(l); d[(round(r['beta'], 6), r['chi'])] = r
    return d

def tn_cross(d, eta, tk):
    betas = sorted({k[0] for k in d}); chis = sorted({k[1] for k in d}); out = []
    for c1, c2 in zip(chis, chis[1:]):
        bs = [b for b in betas if (b, c1) in d and (b, c2) in d and d[(b, c1)]['m'] > 1e-6 and d[(b, c2)]['m'] > 1e-6]
        if len(bs) < 4: continue
        xe = [-(math.log(d[(b, c2)]['m']) - math.log(d[(b, c1)]['m'])) / (math.log(d[(b, c2)]['xi']) - math.log(d[(b, c1)]['xi'])) for b in bs]
        lx = [0.5 * (math.log(d[(b, c1)]['xi']) + math.log(d[(b, c2)]['xi'])) for b in bs]
        g = [x - (eta / 2 if tk == 'T0' else eta / 2 - 1 / (16 * l)) for x, l in zip(xe, lx)]
        sp = CubicSpline(bs, g, bc_type='natural'); sl = CubicSpline(bs, lx, bc_type='natural')
        for i in range(len(bs) - 1):
            if g[i] * g[i + 1] < 0:
                lo, hi = bs[i], bs[i + 1]
                for _ in range(80):
                    mid = 0.5 * (lo + hi)
                    if sp(lo) * sp(mid) <= 0: hi = mid
                    else: lo = mid
                bstar = 0.5 * (lo + hi); out.append(dict(chi1=c1, chi2=c2, beta_star=bstar, lnxi=float(sl(bstar)))); break
    return out

def lin_fit(l, y, basis):
    Bm = np.column_stack([np.ones_like(l)] + [f(l) for f in basis]); sol, *_ = np.linalg.lstsq(Bm, y, rcond=None)
    rss = float(((Bm @ sol - y) ** 2).sum()); return sol, rss, Bm

def tn_fit(cr, form, n):
    cr = cr[-n:]; l = np.array([c['lnxi'] for c in cr]); y = np.array([c['beta_star'] for c in cr]); m = len(y)
    if form == 'X2':
        if m < 3: return None
        def rss_b(b): return lin_fit(l, y, [lambda t: 1 / (t + b) ** 2])[1] if np.all(np.abs(l + b) > 1e-6) else 1e30
        grid = np.linspace(-l.min() * 0.95, 60, 3000); k = int(np.argmin([rss_b(b) for b in grid]))
        lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
        for _ in range(100):
            m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            if rss_b(m1) < rss_b(m2): hi = m2
            else: lo = m1
        b = 0.5 * (lo + hi); sol, rss, Bm = lin_fit(l, y, [lambda t: 1 / (t + b) ** 2]); npar = 3
        # covariance of bc with b held (approx; b is a nonlinear parameter) -> use full Jacobian numerically
        J = np.column_stack([np.ones_like(l), 1 / (l + b) ** 2, -2 * sol[1] / (l + b) ** 3]); par = np.r_[sol, b]
    else:
        basis = {'X1': [lambda t: 1 / t ** 2], 'X3': [lambda t: 1 / t ** 2, lambda t: 1 / t ** 3], 'P1': [lambda t: np.exp(-t)], 'P2': [lambda t: np.exp(-t), lambda t: np.exp(-2 * t)]}[form]
        npar = 1 + len(basis)
        if m < npar: return None
        sol, rss, J = lin_fit(l, y, basis)
    dof = m - npar
    if dof > 0:
        cov = np.linalg.pinv(J.T @ J) * rss / dof; err = float(math.sqrt(cov[0, 0]))
    else: err = float('nan')
    return dict(form=form, npairs=n, betac=float(sol[0]), err=err, dof=dof)

def tn_run(name, eta, kind):
    d = tn_load(name); res = dict(name=name, crossings={}, fits=[]); forms = ['X1', 'X2', 'X3'] if kind == 'bkt' else ['P1', 'P2']
    for t in (['T0', 'T1'] if kind == 'bkt' else ['T0']):
        cr = tn_cross(d, eta, t); res['crossings'][t] = cr
        for form, n in itertools.product(forms, (3, 4, 5)):
            if len(cr) >= n:
                r = tn_fit(cr, form, n)
                if r: r['target'] = t; res['fits'].append(r)
    return res

if __name__ == '__main__':
    out = {}
    for tag, q, lo, hi in (('q5hi', 5, 1.040, 1.070), ('xy', 64, 1.105, 1.135)):
        grid = np.arange(lo, hi + 1e-9, 5e-5); rows = load_rows(tag, q)
        res = dict(nrows=len(rows), Ls=sorted({r['L'] for r in rows}), sweeps_per_row=sorted({r['nraw'] * 200 for r in rows}), nan_rows=sum(1 for r in rows if not math.isfinite(r['dups'])))
        res['upsilon'] = {'%d@%.4f' % (r['L'], r['beta']): [r['ups'], r['dups']] for r in rows}; res['E1'] = {}
        for Lmin in (16, 24, 32, 48):
            bc, c2, dof, bgrid, C = e1(rows, Lmin, 256, grid)
            bs = [e1(perturbed(rows), Lmin, 256, grid)[0] for _ in range(NB_E1)]
            res['E1'][Lmin] = dict(betac=bc, betac_gridpoint=bgrid, stat=sdv(bs), chi2=c2, dof=dof, C=C)
            if Lmin == 32: res['E1_chi2_min_over_beta_per_dof'] = c2 / dof
        b0 = res['E1'][32]['betac']; sysv = max(abs(res['E1'][k]['betac'] - b0) for k in (16, 24, 48))
        res['E1_final'] = dict(betac=b0, stat=res['E1'][32]['stat'], sys=sysv, tot=math.hypot(res['E1'][32]['stat'], sysv))
        res['E2'] = {}
        for Lmin in (16, 24, 32, 48):
            p, c2, dof = e2_fit(rows, Lmin); bs = []
            for _ in range(NB_E2):
                pr = perturbed(rows); bs.append(e2_fit(pr, Lmin, starts=[tuple(p)])[0][0])
            res['E2'][Lmin] = dict(betac=float(p[0]), stat=sdv(bs), chi2=c2, dof=dof, C1=float(p[1]), C2=float(p[2]))
        b0 = res['E2'][32]['betac']
        res['E2_final_prereg_sys_16_24_48'] = dict(betac=b0, stat=res['E2'][32]['stat'], sys=max(abs(res['E2'][k]['betac'] - b0) for k in (16, 24, 48)))
        res['E2_final_code_sys_24_48'] = dict(betac=b0, stat=res['E2'][32]['stat'], sys=max(abs(res['E2'][k]['betac'] - b0) for k in (24, 48)))
        out[tag] = res; print(tag, res['E1_final'], res['E2_final_prereg_sys_16_24_48'], flush=True)
    out['ising'] = ising_block(load_rows('ising', 2))
    out['TN'] = dict(q5=tn_run('q5', 0.25, 'bkt'), q8=tn_run('q8', 0.25, 'bkt'), ising_fine=tn_run('ising_fine', 0.25, 'power'))
    json.dump(out, open(sys.argv[1], 'w'), indent=1, default=float)
