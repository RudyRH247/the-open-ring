# EXPLORATORY, POST HOC. Sensitivity analyst B (blind). Input: ../../B/results.csv CONF rows.
import csv, json, math, os, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'B', 'results.csv')
ANA = os.path.join(HERE, '..', '..', 'B', 'analysis.json')
L = 300000; WORST = 3000000; NBOOT = 10000; SEED = 20261214
THETA = math.log(1.5)
CELLS = [('B','2.0'),('B','2.2'),('B','2.4'),('B','2.6'),('B_fixed','1.8'),('B_fixed','2.0'),
         ('B_fixed','2.2'),('B_fixed','2.4'),('B_fixed','2.6')]
# SPEC s7 test numbers k for HO99 / HO995 (primary, exploratory 101+/107+)
K = {('B','2.0'):(101,103),('B','2.2'):(1,3),('B','2.4'):(7,9),('B','2.6'):(13,15),
     ('B_fixed','1.8'):(19,21),('B_fixed','2.0'):(25,27),('B_fixed','2.2'):(31,33),
     ('B_fixed','2.4'):(37,39),('B_fixed','2.6'):(107,109)}
TH = [('0.99','tau_099','cens_099',0), ('0.995','tau_0995','cens_0995',1)]
rows = [r for r in csv.DictReader(open(SRC)) if r['set'] == 'CONF']
seeds = sorted({int(r['seed']) for r in rows}); assert seeds == list(range(5000, 5256))
idx_of = {s: i for i, s in enumerate(seeds)}; n = len(seeds)
def col(cond, delta, tcol, ccol):
    tau = np.empty(n); cens = np.zeros(n, bool)
    for r in rows:
        if r['condition'] == cond and r['delta'] == delta:
            i = idx_of[int(r['seed'])]
            cens[i] = (r[tcol] == '') or r[ccol] == '1'
            tau[i] = np.inf if cens[i] else float(r[tcol])
    return tau, cens
ana = json.load(open(ANA))['tests']
def by_k(k):
    return [v for v in ana.values() if v['k'] == k][0]
def spec_ci(x, k):
    rng = np.random.default_rng(505000 + k)
    idx = rng.integers(0, n, size=(NBOOT, n))
    b = x[idx].mean(axis=1)
    lo, hi = np.percentile(b, [2.5, 97.5])
    return float(np.mean(x)), float(lo), float(hi)
def boot_idx():
    rng = np.random.default_rng(SEED)
    return rng.integers(0, n, size=(NBOOT, n))
out = []; checks = []
for cell in CELLS:
    for th, tcol, ccol, j in TH:
        to, co = col('open', '', tcol, ccol)
        tg, cg = col(cell[0], cell[1], tcol, ccol)
        assert not co.any(), 'open censored'
        # 1. W
        w = np.where(cg, 0.0, np.where(tg < to, 1.0, np.where(tg == to, 0.5, 0.0)))
        W = float(w.mean())
        idx = boot_idx(); bw = w[idx].mean(axis=1)
        W_lo, W_hi = (float(v) for v in np.percentile(bw, [2.5, 97.5]))
        n_ties = int(((~cg) & (tg == to)).sum()); n_wins = int(((~cg) & (tg < to)).sum())
        # 2. M
        M = float(np.log(np.median(to)) - np.log(np.median(tg)))
        idx = boot_idx(); mo = np.median(to[idx], axis=1); mg = np.median(tg[idx], axis=1)
        bm = np.log(mo) - np.log(mg)
        bm = np.where(np.isinf(mg), -np.inf, bm)
        M_lo, M_hi = (float(v) for v in np.percentile(bm, [2.5, 97.5]))
        n_inf_boot = int(np.isinf(mg).sum())
        # 3. worst-case D
        k = K[cell][j]
        to_star = np.maximum(1, to)
        tg_star = np.where(cg, L, np.maximum(1, tg))
        xp = np.log(to_star) - np.log(tg_star)
        pD, plo, phi = spec_ci(xp, k)
        ref = by_k(k)
        checks.append((cell, th, k, pD, ref['D'], plo, ref['ci_lo'], phi, ref['ci_hi']))
        tg_w = np.where(cg, WORST, np.maximum(1, tg))
        xw = np.log(to_star) - np.log(tg_w)
        wD, wlo, whi = spec_ci(xw, k)
        # 4. verdict
        m_ok = M_lo > THETA; d_ok = wlo > THETA
        verdict = 'ROBUST' if (m_ok and d_ok) else ('NOT ROBUST' if (not m_ok and not d_ok) else 'MIXED')
        out.append(dict(cell=f"{cell[0]} {cell[1]}", threshold=th, gate_censored=int(cg.sum()), open_censored=int(co.sum()),
            n=n, n_wins=n_wins, n_ties=n_ties, W=W, W_ci_lo=W_lo, W_ci_hi=W_hi,
            median_open=float(np.median(to)), median_gate=float(np.median(tg)), M=M, M_ci_lo=M_lo, M_ci_hi=M_hi,
            M_boot_inf=n_inf_boot, spec_k=k, worst_D=wD, worst_D_ci_lo=wlo, worst_D_ci_hi=whi,
            primary_D=pD, primary_D_ci_lo=plo, primary_D_ci_hi=phi,
            primary_D_analysis_json=ref['D'], primary_D_diff=pD - ref['D'],
            M_lo_gt_theta=m_ok, worst_D_lo_gt_theta=d_ok, verdict=verdict, label='EXPLORATORY POST HOC'))
with open(os.path.join(HERE, 'results_sensitivity.csv'), 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(out[0].keys())); wr.writeheader()
    for o in out:
        wr.writerow({kk: (repr(v) if isinstance(v, float) else v) for kk, v in o.items()})
json.dump(dict(label='EXPLORATORY POST HOC', theta=THETA, rows=out,
    primary_reproduction=[dict(cell=f"{c[0]} {c[1]}", threshold=t, k=k, D=a, D_ref=b, lo=c1, lo_ref=d1, hi=c2, hi_ref=d2)
                          for c, t, k, a, b, c1, d1, c2, d2 in checks]),
    open(os.path.join(HERE, 'results_sensitivity.json'), 'w'), indent=1)
maxdiff = max(max(abs(a-b), abs(c1-d1), abs(c2-d2)) for _,_,_,a,b,c1,d1,c2,d2 in checks)
print('primary reproduction max abs diff vs analysis.json:', maxdiff)
print('theta', repr(THETA), 'numpy', np.__version__, platform.python_version())
f6 = lambda v: f'{v:.6f}'
for o in out:
    print(o['cell'], o['threshold'], o['gate_censored'], f"W {f6(o['W'])} [{f6(o['W_ci_lo'])}, {f6(o['W_ci_hi'])}] ties {o['n_ties']}",
      f"M {f6(o['M'])} [{f6(o['M_ci_lo'])}, {f6(o['M_ci_hi'])}]", f"wD {f6(o['worst_D'])} [{f6(o['worst_D_ci_lo'])}, {f6(o['worst_D_ci_hi'])}]",
      f"pD {f6(o['primary_D'])} [{f6(o['primary_D_ci_lo'])}, {f6(o['primary_D_ci_hi'])}]", o['verdict'])
