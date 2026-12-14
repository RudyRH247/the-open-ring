"""Recompute B (plain-python statistics; numpy only to read npz and to do resample sums).
Method differences vs a numpy/scipy implementation: closed-form 2x2 weighted LSQ, own incomplete-gamma chi2 tail,
variable-projection secondary fits with golden-section search, multinomial-count bootstrap (RandomState), 1500 replicas.
Usage: python conj_recheck_B.py OUT.json [NBOOT]"""
import sys, json, glob, os, math
import numpy as np

RAW_DIR = '/workspace/physics_open/conjecture/results/raw'
LIST = '/workspace/physics_open_recheck/manifest_conj_interim.txt'
SIZES_RULE = (16, 24, 32, 48, 64)
THETA_KW, DF_KW, D_KW = -0.2793, 1.27319, -0.00247
THETA_FISCH = (math.sqrt(6.0) - 3.0) / 2.0

# ---------- chi2 survival function: Q(dof/2, chi2/2), NR-style series / continued fraction ----------
def _gser(a, x):
    ap = a; s = 1.0 / a; d = s
    for _ in range(10000):
        ap += 1.0; d *= x / ap; s += d
        if abs(d) < abs(s) * 1e-16: break
    return s * math.exp(-x + a * math.log(x) - math.lgamma(a))
def _gcf(a, x):
    tiny = 1e-300; b = x + 1.0 - a; c = 1.0 / tiny; d = 1.0 / b; h = d
    for i in range(1, 10000):
        an = -i * (i - a); b += 2.0; d = an * d + b
        if abs(d) < tiny: d = tiny
        c = b + an / c
        if abs(c) < tiny: c = tiny
        d = 1.0 / d; de = d * c; h *= de
        if abs(de - 1.0) < 1e-16: break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h
def chi2_sf(chi2, dof):
    if dof <= 0: return float('nan')
    a, x = dof / 2.0, chi2 / 2.0
    if x <= 0: return 1.0
    return 1.0 - _gser(a, x) if x < a + 1.0 else _gcf(a, x)

# ---------- small linear algebra ----------
def wls_line(xs, ys, ws):
    S = sum(ws); Sx = sum(w * x for w, x in zip(ws, xs)); Sxx = sum(w * x * x for w, x in zip(ws, xs))
    Sy = sum(w * y for w, y in zip(ws, ys)); Sxy = sum(w * x * y for w, x, y in zip(ws, xs, ys))
    det = S * Sxx - Sx * Sx
    slope = (S * Sxy - Sx * Sy) / det; icpt = (Sxx * Sy - Sx * Sxy) / det
    var_slope = S / det
    chi2 = sum(w * (y - icpt - slope * x) ** 2 for w, x, y in zip(ws, xs, ys))
    return slope, math.sqrt(var_slope), chi2

def solve2(a11, a12, a22, b1, b2):
    det = a11 * a22 - a12 * a12
    return (a22 * b1 - a12 * b2) / det, (a11 * b2 - a12 * b1) / det

def golden(f, lo, hi, tol=1e-12):
    g = (math.sqrt(5.0) - 1.0) / 2.0
    a, b = lo, hi; c = b - g * (b - a); d = a + g * (b - a); fc, fd = f(c), f(d)
    while b - a > tol:
        if fc < fd: b, d, fd = d, c, fc; c = b - g * (b - a); fc = f(c)
        else: a, c, fc = c, d, fd; d = a + g * (b - a); fd = f(d)
    return 0.5 * (a + b)

def sec_fit_exponent(Ls, y, s, p_shift, lo, hi):
    """model y = A L^p + C L^(p+p_shift) ; linear in (A,C) for fixed p -> variable projection over p"""
    w = [1.0 / si ** 2 for si in s]
    def chi2(p):
        u = [L ** p for L in Ls]; v = [L ** (p + p_shift) for L in Ls]
        a11 = sum(wi * ui * ui for wi, ui in zip(w, u)); a12 = sum(wi * ui * vi for wi, ui, vi in zip(w, u, v))
        a22 = sum(wi * vi * vi for wi, vi in zip(w, v))
        b1 = sum(wi * ui * yi for wi, ui, yi in zip(w, u, y)); b2 = sum(wi * vi * yi for wi, vi, yi in zip(w, v, y))
        A, C = solve2(a11, a12, a22, b1, b2)
        return sum(wi * (yi - A * ui - C * vi) ** 2 for wi, ui, vi, yi in zip(w, u, v, y))
    grid = [lo + (hi - lo) * i / 400.0 for i in range(401)]
    best = min(range(401), key=lambda i: chi2(grid[i]))
    p = golden(chi2, grid[max(best - 1, 0)], grid[min(best + 1, 400)])
    return p, chi2(p)

def Dfun(th, df): return df - 1.0 - 0.75 / (3.0 + th)

# ---------- data ----------
def load(names=None):
    per = {}
    for f in sorted(glob.glob(RAW_DIR + '/L*_b*.npz')):
        if names is not None and os.path.basename(f) not in names: continue
        z = np.load(f); L = int(z['L'])
        p = per.setdefault(L, [[], [], []])
        p[0].append(np.abs(z['EA'] - z['EP'])); p[1].append(z['ell'].astype(np.float64)); p[2].append(z['seeds'])
    return {L: tuple(np.concatenate(c) for c in per[L]) for L in sorted(per)}

def moments(dE, ell, counts=None):
    """returns (mean_dE, sem_dE, mean_ell, sem_ell) for plain or count-weighted (bootstrap) samples"""
    out = []
    for x in (dE, ell):
        n = len(x)
        if counts is None: m = float(x.sum() / n); v = float(((x - m) ** 2).sum() / (n - 1))
        else:
            m = float(counts @ x / n); v = float((counts @ (x * x) - n * m * m) / (n - 1))
        out += [m, math.sqrt(v / n)]
    return out

def loglog(Ls, means, sems, lmin):
    sel = [i for i, L in enumerate(Ls) if L >= lmin]
    xs = [math.log(Ls[i]) for i in sel]; ys = [math.log(means[i]) for i in sel]; ws = [(means[i] / sems[i]) ** 2 for i in sel]
    sl, se, c2 = wls_line(xs, ys, ws); dof = len(sel) - 2
    return sl, se, c2, dof, chi2_sf(c2, dof)

def choose(Ls, means, sems):
    last = None
    for lm in SIZES_RULE:
        if sum(1 for L in Ls if L >= lm) < 3: break
        r = loglog(Ls, means, sems, lm); last = (lm, r)
        if r[4] >= 0.10: return lm, r, True
    return last[0], last[1], False

def table_from(data, Ls, counts_by_L=None, subset=None):
    T = []
    for L in Ls:
        dE, ell, sd = data[L]
        if subset is not None: dE, ell = dE[subset[L]], ell[subset[L]]
        T.append(moments(dE, ell, None if counts_by_L is None else counts_by_L[L]))
    return T

def two_fits(Ls, T, fixed=None):
    mE = [t[0] for t in T]; sE = [t[1] for t in T]; mL = [t[2] for t in T]; sL = [t[3] for t in T]
    if fixed is None:
        lt, ft, okt = choose(Ls, mE, sE); ld, fd, okd = choose(Ls, mL, sL)
    else:
        lt, ld = fixed; ft, fd = loglog(Ls, mE, sE, lt), loglog(Ls, mL, sL, ld); okt = okd = True
    return lt, ft, okt, ld, fd, okd

def sdev(v):
    m = sum(v) / len(v); return math.sqrt(sum((a - m) ** 2 for a in v) / (len(v) - 1))

def run(data, Lmax, nboot, rs):
    Ls = [L for L in data if len(data[L][0]) >= 25 and L <= Lmax]
    T = table_from(data, Ls)
    return Ls, T, two_fits(Ls, T)

def secondary_pair(Ls, T):
    sel = [i for i, L in enumerate(Ls) if L >= 16]; L16 = [float(Ls[i]) for i in sel]
    # dE: A L^th + C L^-2  -> exponents p and fixed second exponent -2: implement via custom chi2
    y = [T[i][0] for i in sel]; s = [T[i][1] for i in sel]; w = [1 / v ** 2 for v in s]
    def chi2_dE(p):
        u = [L ** p for L in L16]; v = [L ** -2.0 for L in L16]
        a11 = sum(wi * a * a for wi, a in zip(w, u)); a12 = sum(wi * a * b for wi, a, b in zip(w, u, v)); a22 = sum(wi * b * b for wi, b in zip(w, v))
        b1 = sum(wi * a * c for wi, a, c in zip(w, u, y)); b2 = sum(wi * b * c for wi, b, c in zip(w, v, y))
        A, C = solve2(a11, a12, a22, b1, b2)
        return sum(wi * (c - A * a - C * b) ** 2 for wi, a, b, c in zip(w, u, v, y))
    grid = [-0.8 + 1.1 * i / 440.0 for i in range(441)]; bi = min(range(441), key=lambda i: chi2_dE(grid[i]))
    th_s = golden(chi2_dE, grid[max(bi - 1, 0)], grid[min(bi + 1, 440)])
    yl = [T[i][2] for i in sel]; sl = [T[i][3] for i in sel]
    d_s, _ = sec_fit_exponent(L16, yl, sl, -1.0, 0.8, 1.8)        # A L^d + (A B) L^(d-1)
    return th_s, d_s

def analyze(data, Lmax, nboot, rs):
    Ls, T, (lt, ft, okt, ld, fd, okd) = run(data, Lmax, nboot, rs)
    th, df = ft[0], fd[0]; D = Dfun(th, df)
    th_s, d_s = secondary_pair(Ls, T)
    sys_th, sys_df, sys_D = abs(th - th_s), abs(df - d_s), abs(D - Dfun(th_s, d_s))
    bf, br = [], []; changed = 0
    for _ in range(nboot):
        counts = {L: np.bincount(rs.randint(0, len(data[L][0]), len(data[L][0])), minlength=len(data[L][0])).astype(np.float64) for L in Ls}
        Tb = table_from(data, Ls, counts)
        a = two_fits(Ls, Tb, fixed=(lt, ld)); bf.append((a[1][0], a[4][0], Dfun(a[1][0], a[4][0])))
        c = two_fits(Ls, Tb); br.append((c[1][0], c[4][0], Dfun(c[1][0], c[4][0]))); changed += (c[0] != lt or c[3] != ld)
    sd = [sdev([r[k] for r in bf]) for k in range(3)]; sr = [sdev([r[k] for r in br]) for k in range(3)]
    hyp = lambda a, b: math.hypot(a, b)
    o = dict(Ls=Ls, counts={str(L): int(len(data[L][0])) for L in Ls}, theta=th, df=df, D=D, lmin_theta=lt, lmin_df=ld,
             lmin_rule_met=[okt, okd], Q_theta=ft[4], Q_df=fd[4], chi2_theta=ft[2], chi2_df=fd[2], dof_theta=ft[3], dof_df=fd[3],
             theta_fitsig=ft[1], df_fitsig=fd[1], theta_sec=th_s, df_sec=d_s,
             s_theta_stat=sd[0], s_df_stat=sd[1], s_D_stat=sd[2], s_theta_sys=sys_th, s_df_sys=sys_df, s_D_sys=sys_D,
             s_theta_tot=hyp(sd[0], sys_th), s_df_tot=hyp(sd[1], sys_df), s_D_tot=hyp(sd[2], sys_D),
             s_theta_stat_reselectLmin=sr[0], s_df_stat_reselectLmin=sr[1], s_D_stat_reselectLmin=sr[2],
             frac_boot_lmin_changed=changed / nboot, n_boot=nboot)
    # split-sample (even seeds -> theta, odd -> df)
    ev = {L: np.where(data[L][2] % 2 == 0)[0] for L in Ls}; od = {L: np.where(data[L][2] % 2 == 1)[0] for L in Ls}
    ae = two_fits(Ls, table_from(data, Ls, subset=ev), fixed=(lt, ld)); ao = two_fits(Ls, table_from(data, Ls, subset=od), fixed=(lt, ld))
    o['D_split'] = Dfun(ae[1][0], ao[4][0]); o['s_D_split'] = hyp(ae[1][1] * 3.0 / (4.0 * (3.0 + ae[1][0]) ** 2), ao[4][1])
    sT, sF, sD = o['s_theta_tot'], o['s_df_tot'], o['s_D_tot']
    o['H1'] = 'PASS' if abs(th - THETA_KW) <= 2 * sT else 'FAIL'
    o['H2'] = 'PASS' if abs(df - DF_KW) <= 2 * sF else 'FAIL'
    if D / sD <= -3 and abs(D - D_KW) <= 2 * sD: o['H3'] = 'independent support for KW violation'
    elif abs(D) <= 2 * sD and abs(D - D_KW) >= 3 * sD: o['H3'] = 'supports R, tension with KW'
    else: o['H3'] = 'inconclusive at our precision'
    o['H3_stats'] = dict(D_over_sD=D / sD, absD_over_sD=abs(D) / sD, dist_to_KW_over_sD=abs(D - D_KW) / sD)
    o['H4'] = 'Fisch theta not excluded' if abs(th - THETA_FISCH) <= 2 * sT else 'Fisch theta excluded by our data'
    o['H1_z'] = abs(th - THETA_KW) / sT; o['H2_z'] = abs(df - DF_KW) / sF; o['H4_z'] = abs(th - THETA_FISCH) / sT
    o['table'] = {str(L): dict(absdE=[T[i][0], T[i][1]], ell=[T[i][2], T[i][3]]) for i, L in enumerate(Ls)}
    return o

if __name__ == '__main__':
    nb = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    rs = np.random.RandomState(4242)
    full = load(); names = set(l.strip() for l in open(LIST) if l.strip()); interim = load(names)
    res = {}
    for tag, data in (('full', full), ('interim', interim)):
        for lab, Lmax in (('all', 10 ** 9), ('L128', 128)):
            k = tag + '_' + lab; res[k] = analyze(data, Lmax, nb, rs)
            print(k, 'D=%.6f sD_tot=%.6f' % (res[k]['D'], res[k]['s_D_tot']), res[k]['H3'], flush=True)
    json.dump(res, open(sys.argv[1], 'w'), indent=1)
