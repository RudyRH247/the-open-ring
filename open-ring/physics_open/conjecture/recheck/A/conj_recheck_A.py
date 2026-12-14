"""Recompute A (numpy/scipy style) -- conjecture folder. Reads only the RAW npz files + prereg definitions.
Usage: python conj_recheck_A.py OUT.json [NBOOT]"""
import sys, json, glob, os
import numpy as np
from scipy import stats, optimize

RAW = '/workspace/physics_open/conjecture/results/raw'
MANIFEST = '/workspace/physics_open_recheck/manifest_conj_interim.txt'
KW = dict(theta=-0.2793, df=1.27319, D=-0.00247)
FISCH = (np.sqrt(6.0) - 3.0) / 2.0
LMINS = (16, 24, 32, 48, 64)
SEED = 20261214

def load(names=None):
    d = {}
    for f in sorted(glob.glob(RAW + '/L*_b*.npz')):
        if names is not None and os.path.basename(f) not in names:
            continue
        z = np.load(f)
        L = int(z['L'])
        e = d.setdefault(L, {'dE': [], 'ell': [], 'seed': []})
        e['dE'].append(np.abs(z['EA'] - z['EP'])); e['ell'].append(z['ell'].astype(float)); e['seed'].append(z['seeds'])
    return {L: {k: np.concatenate(v) for k, v in e.items()} for L, e in sorted(d.items())}

def stats_of(x):
    return x.mean(), x.std(ddof=1) / np.sqrt(len(x))

def loglog_fit(L, m, s):
    X = np.column_stack([np.ones(len(L)), np.log(L)])
    w = (m / s) ** 2
    cov = np.linalg.inv(X.T @ (X * w[:, None]))
    b = cov @ (X.T @ (w * np.log(m)))
    chi2 = float(np.sum(w * (np.log(m) - X @ b) ** 2)); dof = len(L) - 2
    q = float(stats.chi2.sf(chi2, dof)) if dof > 0 else float('nan')
    return float(b[1]), float(np.sqrt(cov[1, 1])), chi2, dof, q

def pick_lmin(Ls, M, S):
    """smallest Lmin in LMINS with Q>=0.10 (needs >=3 sizes). returns (lmin, fit, met_rule)"""
    last = None
    for lm in LMINS:
        sel = np.array([L for L in Ls if L >= lm], float)
        if len(sel) < 3:
            break
        i = [Ls.index(int(L)) for L in sel]
        fit = loglog_fit(sel, M[i], S[i]); last = (lm, fit)
        if fit[4] >= 0.10:
            return lm, fit, True
    return last[0], last[1], False

def secondary(Ls, Mdw, Sdw, kind):
    sel = [i for i, L in enumerate(Ls) if L >= 16]
    L = np.array([Ls[i] for i in sel], float); y = Mdw[sel]; s = Sdw[sel]
    if kind == 'dE':
        f = lambda L, A, th, C: A * L ** th + C * L ** -2.0; p0 = [1.0, -0.28, 0.0]
    else:
        f = lambda L, A, d, B: A * L ** d * (1.0 + B / L); p0 = [1.0, 1.27, 0.0]
    p, cov = optimize.curve_fit(f, L, y, p0=p0, sigma=s, absolute_sigma=True, maxfev=50000)
    chi2 = float(np.sum(((y - f(L, *p)) / s) ** 2))
    return float(p[1]), float(np.sqrt(cov[1, 1])), chi2, len(L) - 3

def Dval(th, df):
    return df - 1.0 - 3.0 / (4.0 * (3.0 + th))

def table(data, Ls, idx=None):
    M = {'dE': [], 'ell': []}; S = {'dE': [], 'ell': []}
    for L in Ls:
        for k in ('dE', 'ell'):
            x = data[L][k] if idx is None else data[L][k][idx[L]]
            m, s = stats_of(x); M[k].append(m); S[k].append(s)
    return {k: np.array(v) for k, v in M.items()}, {k: np.array(v) for k, v in S.items()}

def fit_both(Ls, M, S, lmins=None):
    if lmins is None:
        lt, ft, okt = pick_lmin(Ls, M['dE'], S['dE']); ld, fd, okd = pick_lmin(Ls, M['ell'], S['ell'])
    else:
        lt, ld = lmins; okt = okd = True
        def one(lm, k):
            i = [j for j, L in enumerate(Ls) if L >= lm]
            return loglog_fit(np.array([Ls[j] for j in i], float), M[k][i], S[k][i])
        ft, fd = one(lt, 'dE'), one(ld, 'ell')
    return lt, ft, okt, ld, fd, okd

def analyze(data, Lmax, nboot, rng):
    Ls = [L for L in data if len(data[L]['dE']) >= 25 and L <= Lmax]
    M, S = table(data, Ls)
    lt, ft, okt, ld, fd, okd = fit_both(Ls, M, S)
    th, df = ft[0], fd[0]; D = Dval(th, df)
    sth = secondary(Ls, M['dE'], S['dE'], 'dE'); sdf = secondary(Ls, M['ell'], S['ell'], 'ell')
    sys_th, sys_df, sys_D = abs(th - sth[0]), abs(df - sdf[0]), abs(D - Dval(sth[0], sdf[0]))
    # parametric-free bootstrap: resample disorder samples within each L (same indices for dE and ell)
    bf = np.empty((nboot, 3)); br = np.empty((nboot, 3)); rl = np.empty((nboot, 2), int)
    for r in range(nboot):
        idx = {L: rng.integers(0, len(data[L]['dE']), len(data[L]['dE'])) for L in Ls}
        Mb, Sb = table(data, Ls, idx)
        a = fit_both(Ls, Mb, Sb, lmins=(lt, ld)); bf[r] = (a[1][0], a[4][0], Dval(a[1][0], a[4][0]))
        c = fit_both(Ls, Mb, Sb); br[r] = (c[1][0], c[4][0], Dval(c[1][0], c[4][0])); rl[r] = (c[0], c[3])
    sf = bf.std(axis=0, ddof=1); sr = br.std(axis=0, ddof=1)
    tot = lambda a, b: float(np.hypot(a, b))
    out = dict(Ls=Ls, counts={str(L): int(len(data[L]['dE'])) for L in Ls},
               theta=th, df=df, D=D, lmin_theta=lt, lmin_df=ld, lmin_rule_met=[okt, okd],
               Q_theta=ft[4], Q_df=fd[4], chi2_theta=ft[2], chi2_df=fd[2], dof_theta=ft[3], dof_df=fd[3],
               theta_fitsig=ft[1], df_fitsig=fd[1],
               theta_sec=sth[0], df_sec=sdf[0], theta_sec_sig=sth[1], df_sec_sig=sdf[1],
               s_theta_stat=float(sf[0]), s_df_stat=float(sf[1]), s_D_stat=float(sf[2]),
               s_theta_sys=sys_th, s_df_sys=sys_df, s_D_sys=sys_D,
               s_theta_tot=tot(sf[0], sys_th), s_df_tot=tot(sf[1], sys_df), s_D_tot=tot(sf[2], sys_D),
               s_D_stat_reselectLmin=float(sr[2]), s_theta_stat_reselectLmin=float(sr[0]), s_df_stat_reselectLmin=float(sr[1]),
               frac_boot_lmin_changed=float(np.mean((rl[:, 0] != lt) | (rl[:, 1] != ld)), ),
               n_boot=nboot)
    # split sample: even seeds -> theta ; odd seeds -> df
    ev = {L: np.where(data[L]['seed'] % 2 == 0)[0] for L in Ls}; od = {L: np.where(data[L]['seed'] % 2 == 1)[0] for L in Ls}
    Me, Se = table(data, Ls, ev); Mo, So = table(data, Ls, od)
    ae = fit_both(Ls, Me, Se, lmins=(lt, ld)); ao = fit_both(Ls, Mo, So, lmins=(lt, ld))
    out['D_split'] = Dval(ae[1][0], ao[4][0])
    out['s_D_split'] = float(np.hypot(ae[1][1] * 3.0 / (4.0 * (3.0 + ae[1][0]) ** 2), ao[4][1]))
    # prereg verdicts
    sT, sF, sD = out['s_theta_tot'], out['s_df_tot'], out['s_D_tot']
    out['H1'] = 'PASS' if abs(th - KW['theta']) <= 2 * sT else 'FAIL'
    out['H2'] = 'PASS' if abs(df - KW['df']) <= 2 * sF else 'FAIL'
    if D / sD <= -3 and abs(D - KW['D']) <= 2 * sD: h3 = 'independent support for KW violation'
    elif abs(D) <= 2 * sD and abs(D - KW['D']) >= 3 * sD: h3 = 'supports R, tension with KW'
    else: h3 = 'inconclusive at our precision'
    out['H3'] = h3
    out['H3_stats'] = dict(D_over_sD=D / sD, absD_over_sD=abs(D) / sD, dist_to_KW_over_sD=abs(D - KW['D']) / sD)
    out['H4'] = 'Fisch theta not excluded' if abs(th - FISCH) <= 2 * sT else 'Fisch theta excluded by our data'
    out['H1_z'] = abs(th - KW['theta']) / sT; out['H2_z'] = abs(df - KW['df']) / sF; out['H4_z'] = abs(th - FISCH) / sT
    out['table'] = {str(L): dict(absdE=[float(M['dE'][i]), float(S['dE'][i])], ell=[float(M['ell'][i]), float(S['ell'][i])]) for i, L in enumerate(Ls)}
    return out

if __name__ == '__main__':
    nb = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    rng = np.random.default_rng(SEED)
    full = load(); names = set(l.strip() for l in open(MANIFEST) if l.strip()); interim = load(names)
    res = {}
    for tag, data in (('full', full), ('interim', interim)):
        for lab, Lmax in (('all', 10 ** 9), ('L128', 128)):
            res[tag + '_' + lab] = analyze(data, Lmax, nb, rng)
            print(tag, lab, 'D=%.6f sD_tot=%.6f' % (res[tag + '_' + lab]['D'], res[tag + '_' + lab]['s_D_tot']), res[tag + '_' + lab]['H3'], flush=True)
    json.dump(res, open(sys.argv[1], 'w'), indent=1, default=float)
