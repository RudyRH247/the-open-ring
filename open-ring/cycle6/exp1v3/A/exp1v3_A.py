"""Exp 1 v3, blind implementer A. Simulation + stage drivers.
Usage: python3 exp1v3_A.py stage0|stage1|stage2|stage3
Written from SPEC.md / PREREG.md (cycle6/exp1v3). Helpers copied verbatim from ORIG as allowed (SPEC s0.3).
"""
import csv, hashlib, json, math, os, sys, time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ORIGDIR = Path('/workspace/open-ring/sources/upload1/evidence_bundle/observer')
NPROC = 4

N = 200
ALPHA = 0.3
SIGMA0 = 0.6
SIGMA_MIN = 0.02
TWO_PI = 2.0 * math.pi
PI = math.pi
T_P, T_30, T_600 = 300000, 30000, 600000
G3 = [0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, math.pi]
ORIG_DELTAS = [0.05, 0.1, 0.2, 0.4, 0.8, 1.6]
SANITY = list(range(0, 24))
REPV2_CONF = list(range(100, 164))
REPV2_LONG = list(range(100, 132))
TUNE = list(range(1000, 1064))
CONF = list(range(2000, 2256))
CONF64 = CONF[:64]
V2_SEL = list(range(0, 32))
TIMING_SEED = 9001

COLS = ['set', 'seed', 'T', 'condition', 'delta', 'ci', 'final_R', 'R_last10', 'R_prev10',
        'R_w30k', 'R_w150k', 'time_to_09', 'largest_component_frac', 'n_pass', 'n_fail',
        'pass_rate', 'mean_absdiff_pass', 'mean_absdiff_fail']
SET_ORDER = ['SANITY', 'REPV2', 'TUNE', 'CONF', 'CONF64', 'S30', 'S600']
COND_ORDER = ['control', 'open', 'noise_gate', 'B', 'B_fixed', 'N_B', 'N_Bf']


# ---- verbatim from ORIG:23-26 ----
def circ_diff(a, b):
    """a - b wrapped to [-pi, pi]."""
    d = (a - b) % TWO_PI
    return d - TWO_PI if d > math.pi else d


# ---- verbatim from ORIG:29-47 ----
def random_regular_graph(n, deg, rng):
    """Configuration model with whole-matching rejection (simple graph)."""
    while True:
        stubs = np.repeat(np.arange(n), deg)
        rng.shuffle(stubs)
        edges = set()
        ok = True
        for k in range(0, len(stubs), 2):
            u, v = int(stubs[k]), int(stubs[k + 1])
            if u == v:
                ok = False
                break
            e = (u, v) if u < v else (v, u)
            if e in edges:
                ok = False
                break
            edges.add(e)
        if ok:
            return sorted(edges)


# ---- verbatim from ORIG:50-72 ----
def largest_component_frac(phi, edges, tol=0.1):
    n = len(phi)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if abs(circ_diff(phi[u], phi[v])) <= tol:
            adj[u].append(v)
            adj[v].append(u)
    seen = [False] * n
    best = 0
    for s in range(n):
        if seen[s]:
            continue
        stack, size = [s], 0
        seen[s] = True
        while stack:
            x = stack.pop()
            size += 1
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    stack.append(y)
        best = max(best, size)
    return best / n


_GCACHE = {}


def graph_for(seed):
    # ORIG:148-150
    if seed not in _GCACHE:
        if len(_GCACHE) > 8:
            _GCACHE.clear()
        grng = np.random.default_rng(7919 * seed + 13)
        edges = random_regular_graph(N, 4, grng)
        phi0 = list(grng.uniform(0, TWO_PI, size=N))
        _GCACHE[seed] = (edges, phi0)
    return _GCACHE[seed]


def dyn_seed(seed, ci):
    return 1000003 * seed + 101 * ci + 7


def null_seed(seed):
    return 9000011 * seed + 17


CODE = {'control': 0, 'open': 1, 'noise_gate': 2, 'B': 3, 'B_fixed': 4, 'N_B': 5, 'N_Bf': 5}


def simulate(seed, T, cond, delta, ci, p_blocks=None):
    """One run, SPEC s1/s3. Returns (metrics dict, pass-count per 1000-step block or None)."""
    edges, phi0 = graph_for(seed)
    E = len(edges)
    rng = np.random.default_rng(dyn_seed(seed, ci))
    edge_idx = rng.integers(0, E, size=T).tolist()
    flip = rng.integers(0, 2, size=T).tolist()
    z = rng.standard_normal(size=(T, 2))
    z0 = z[:, 0].tolist()
    z1 = z[:, 1].tolist()
    del z
    code = CODE[cond]
    if code == 5:
        nrng = np.random.default_rng(null_seed(seed))
        u_arr = nrng.random(size=T).tolist()
        assert p_blocks is not None and len(p_blocks) == T // 1000
    phi = [float(p) for p in phi0]
    sx = sum(math.cos(p) for p in phi)
    sy = sum(math.sin(p) for p in phi)
    sigma = [SIGMA0] * (2 * E)
    cos, sin, atan2, hypot = math.cos, math.sin, math.atan2, math.hypot
    Rs = [0.0] * T
    blocks = [0] * (T // 1000)
    n_pass = 0
    n_fail = 0
    sum_ap = 0.0
    sum_af = 0.0
    gated = code != 0
    t09 = 0 if hypot(sx, sy) / N >= 0.9 else None
    for t in range(T):
        e = edge_idx[t]
        uu, vv = edges[e]
        if flip[t]:
            i = vv; j = uu; d = 2 * e + 1
        else:
            i = uu; j = vv; d = 2 * e
        pi_ = phi[i]
        pj = phi[j]
        if code == 0:
            obs_j = pj + 0.6 * z0[t]
            obs_i = pi_ + 0.6 * z1[t]
            dd = (obs_j - pi_) % TWO_PI
            if dd > PI:
                dd = dd - TWO_PI
            new_i = pi_ + ALPHA * dd
            dd = (obs_i - pj) % TWO_PI
            if dd > PI:
                dd = dd - TWO_PI
            new_j = pj + ALPHA * dd
            sx += cos(new_i) - cos(pi_)
            sy += sin(new_i) - sin(pi_)
            phi[i] = new_i % TWO_PI
            sx += cos(new_j) - cos(pj)
            sy += sin(new_j) - sin(pj)
            phi[j] = new_j % TWO_PI
        else:
            # absolute true phase difference (pre-step), circ_diff(phi_i, phi_j)
            ad = (pi_ - pj) % TWO_PI
            if ad > PI:
                ad = ad - TWO_PI
            ad = abs(ad)
            if code == 1:
                ok = True
            elif code == 2:
                err = (z0[t] * sigma[d] - 0.0) % TWO_PI
                if err > PI:
                    err = err - TWO_PI
                ok = abs(err) <= delta
            elif code == 3:
                rep = pj + sigma[d] * z0[t]
                err = (rep - pi_) % TWO_PI
                if err > PI:
                    err = err - TWO_PI
                ok = abs(err) <= delta
            elif code == 4:
                rep = pj + 0.6 * z0[t]
                err = (rep - pi_) % TWO_PI
                if err > PI:
                    err = err - TWO_PI
                ok = abs(err) <= delta
            else:
                ok = u_arr[t] < p_blocks[t // 1000]
            if ok:
                n_pass += 1
                sum_ap += ad
                blocks[t // 1000] += 1
                ci_ = cos(pi_); cj = cos(pj); si = sin(pi_); sj = sin(pj)
                mean = atan2(si + sj, ci_ + cj)
                dd = (mean - pi_) % TWO_PI
                if dd > PI:
                    dd = dd - TWO_PI
                new_i = pi_ + ALPHA * dd
                dd = (mean - pj) % TWO_PI
                if dd > PI:
                    dd = dd - TWO_PI
                new_j = pj + ALPHA * dd
                sx += cos(new_i) - ci_
                sy += sin(new_i) - si
                phi[i] = new_i % TWO_PI
                sx += cos(new_j) - cj
                sy += sin(new_j) - sj
                phi[j] = new_j % TWO_PI
                if code == 2 or code == 3:
                    s_ = 0.9 * sigma[d]
                    sigma[d] = s_ if s_ > SIGMA_MIN else SIGMA_MIN
            else:
                n_fail += 1
                sum_af += ad
                if code == 2 or code == 3:
                    s_ = 0.92 * sigma[d]
                    sigma[d] = s_ if s_ > SIGMA_MIN else SIGMA_MIN
        R = hypot(sx, sy) / N
        Rs[t] = R
        if t09 is None and R >= 0.9:
            t09 = t + 1
    Ra = np.array(Rs)
    w = T // 10
    out = {
        'final_R': float(Rs[-1]),
        'R_last10': float(Ra[T - w:T].mean()),
        'R_prev10': float(Ra[T - 2 * w:T - w].mean()),
        'R_w30k': float(Ra[27000:30000].mean()) if T >= 30000 else None,
        'R_w150k': float(Ra[135000:150000].mean()) if T >= 150000 else None,
        'time_to_09': t09,
        'largest_component_frac': largest_component_frac(phi, edges),
    }
    if gated:
        out['n_pass'] = n_pass
        out['n_fail'] = n_fail
        out['pass_rate'] = n_pass / T
        out['mean_absdiff_pass'] = (sum_ap / n_pass) if n_pass > 0 else None
        out['mean_absdiff_fail'] = (sum_af / n_fail) if n_fail > 0 else None
    else:
        out.update(n_pass=None, n_fail=None, pass_rate=None, mean_absdiff_pass=None, mean_absdiff_fail=None)
    if cond == 'open':
        out['mean_absdiff_fail'] = None
    return out, (blocks if gated else None)


MATCH = {'N_B': 'B', 'N_Bf': 'B_fixed'}


def run_job(job):
    """job = (set, seed, T, [(cond, delta, ci, emit), ...]). Null conditions reuse/re-run their gate."""
    sname, seed, T, items = job
    rows = []
    cache = {}
    for cond, delta, ci, emit in items:
        if cond in MATCH:
            key = (MATCH[cond], delta, 0)
            if key not in cache:
                cache[key] = simulate(seed, T, MATCH[cond], delta, 0)
            blocks = cache[key][1]
            p = [b / 1000 for b in blocks]
            m, _ = simulate(seed, T, cond, delta, ci, p_blocks=p)
            m['_p_all_ones'] = all(x == 1.0 for x in p)
        else:
            res = simulate(seed, T, cond, delta, ci)
            cache[(cond, delta, ci)] = res
            m = res[0]
        if emit:
            row = {'set': sname, 'seed': seed, 'T': T, 'condition': cond, 'delta': delta, 'ci': ci}
            row.update(m)
            rows.append(row)
    return rows


def fmt(x):
    if x is None:
        return ''
    if isinstance(x, float):
        return repr(x)
    return str(x)


def sort_key(r):
    return (SET_ORDER.index(r['set']), r['seed'], r['T'], COND_ORDER.index(r['condition']),
            -1.0 if r['delta'] is None else r['delta'], r['ci'])


def append_rows(rows, path=HERE / 'results.csv', fresh=False):
    rows = sorted(rows, key=sort_key)
    mode = 'w' if fresh else 'a'
    with open(path, mode, newline='') as f:
        w = csv.writer(f)
        if fresh:
            w.writerow(COLS)
        for r in rows:
            w.writerow([fmt(r.get(c)) for c in COLS])


def run_pool(jobs, label, log):
    t0 = time.time()
    rows = []
    done = 0
    with Pool(NPROC) as pool:
        for rs in pool.imap_unordered(run_job, jobs, chunksize=1):
            rows.extend(rs)
            done += 1
            if done % max(1, len(jobs) // 10) == 0 or done == len(jobs):
                msg = f'[{label}] jobs {done}/{len(jobs)} runs {len(rows)} wall {time.time()-t0:.0f}s'
                print(msg, flush=True)
                log.write(msg + '\n'); log.flush()
    return rows, time.time() - t0


def steps_of(jobs):
    s = 0
    for _, _, T, items in jobs:
        n = len(items) + sum(1 for c in items if c[0] in MATCH and not any(x[0] == MATCH[c[0]] and x[1] == c[1] for x in items))
        s += n * T
    return s


def load_timing():
    p = HERE / 'timing.json'
    return json.loads(p.read_text()) if p.exists() else {'stages': {}}


def save_timing(tj):
    (HERE / 'timing.json').write_text(json.dumps(tj, indent=1))


def budget_check(tj, label, est_steps):
    # projected single-core total = cpu so far + remaining estimate at measured us/step
    st = tj['stages']
    cpu = sum(v['cpu_est_s'] for v in st.values())
    steps = sum(v['steps'] for v in st.values())
    usps = cpu / steps if steps else 2e-6
    remaining = {'stage1': 1536 * T_P, 'stage2': 256 * 7 * T_P,
                 'stage3': (64 * 22 * T_P) + 256 * 26 * T_30 + 64 * 4 * T_600}
    order = ['stage1', 'stage2', 'stage3']
    rem = sum(remaining[k] for k in order[order.index(label):])
    proj = cpu + rem * usps
    tj.setdefault('projections', []).append({'before': label, 'cpu_so_far_s': cpu, 'us_per_step': usps * 1e6,
                                             'projected_total_single_core_s': proj})
    save_timing(tj)
    print(f'budget: projected single-core total {proj/3600:.2f} h (limit 2 h)', flush=True)
    if proj > 7200:
        sys.exit('STOP: projected single-core time exceeds 2 h (SPEC s0.7). Ask the designer.')


def finish_stage(tj, label, wall, steps):
    tj['stages'][label] = {'wall_s': wall, 'steps': steps, 'cpu_est_s': wall * NPROC if label != 'stage0' else wall * NPROC}
    save_timing(tj)


# ------------------------- Stage 0 -------------------------
def stage0():
    log = open(HERE / 'sanity_log.md', 'a')
    log.write(f'\n## Stage 0 attempt {time.strftime("%Y-%m-%d %H:%M:%S %Z")}\n')
    tj = load_timing()
    t0 = time.time()
    results = {}
    # S-DISJ
    # (a) the seed sets of SPEC s4 pairwise disjoint; (b) the designer's list: TUNE, CONF, v2 SEL, v2 CONF, timing seed.
    # SANITY (0..23) is by design a subset of v2 SEL and REPV2 equals v2 CONF (both reproduction-only), so they are not in list (b).
    groups = [{'SANITY': SANITY, 'REPV2': REPV2_CONF, 'TUNE': TUNE, 'CONF': CONF},
              {'TUNE': TUNE, 'CONF': CONF, 'V2_SEL': V2_SEL, 'V2_CONF': REPV2_CONF, 'TIMING': [TIMING_SEED]}]
    sets = dict(groups[0]); sets.update(groups[1])
    disj = True
    for grp in groups:
        names = list(grp)
        for a in range(len(names)):
            for b in range(a + 1, len(names)):
                if set(grp[names[a]]) & set(grp[names[b]]):
                    disj = False
    assert set(CONF64) <= set(CONF) and set(REPV2_LONG) <= set(REPV2_CONF)
    allseeds = sorted(set().union(*[set(v) for v in sets.values()]))
    gvals = [7919 * s + 13 for s in allseeds]
    dvals = [dyn_seed(s, ci) for s in allseeds for ci in range(7)]
    nvals = [null_seed(s) for s in allseeds]
    allv = gvals + dvals + nvals
    coll = len(allv) != len(set(allv))
    results['S_DISJ'] = {'pass': disj and not coll, 'sets_disjoint': disj, 'rng_value_collision': coll}
    log.write(f'S-DISJ: {results["S_DISJ"]}\n')

    # S-ORIG
    raw = json.loads((ORIGDIR / 'exp1_raw.json').read_text())
    graphs_ok = True
    for s in SANITY:
        edges, phi0 = graph_for(s)
        g = raw['graphs'][str(s)]
        if [list(e) for e in edges] != g['edges']:
            graphs_ok = False
        if [round(float(p), 6) for p in phi0] != g['phi0']:
            graphs_ok = False
    jobs = []
    for s in SANITY:
        items = [('control', None, 0, True)] + [('noise_gate', dl, k + 1, True) for k, dl in enumerate(ORIG_DELTAS)]
        jobs.append(('SANITY', s, T_30, items))
    # S-REP
    ref = list(csv.DictReader(open(ROOT / 'REF' / 'v2_reference.csv')))
    by = {}
    for r in ref:
        k = (int(r['seed']), int(r['T']))
        dl = float(r['delta']) if r['delta'] else None
        by.setdefault(k, []).append((r['condition'], dl, 0, True))
    for (s, T), items in sorted(by.items()):
        jobs.append(('REPV2', s, T, items))
    # S-PI
    for s in range(8):
        items = [('open', None, 0, True), ('B', PI, 0, True), ('B_fixed', PI, 0, True), ('N_B', PI, 0, True), ('N_Bf', PI, 0, True)]
        jobs.append(('SANITY', s, T_30, items))
    # S-DET (seed 2000 control twice; not written to results.csv, see ambiguities.md)
    jobs.append(('SDET', 2000, T_30, [('control', None, 0, True)]))
    jobs.append(('SDET', 2000, T_30, [('control', None, 0, True)]))
    jobs.sort(key=lambda j: -j[2] * len(j[3]))
    rows, wall = run_pool(jobs, 'stage0', log)
    nsteps = steps_of(jobs)

    # compare S-ORIG
    ref_orig = {}
    for r in raw['runs']:
        ref_orig[(r['seed'], r['condition'])] = r['final_R']
    cmp_rows = []
    maxd_orig = 0.0
    n_orig = 0
    for r in rows:
        if r['set'] == 'SANITY' and r['condition'] in ('control', 'noise_gate') and r['seed'] in SANITY and (r['condition'] != 'control' or r['T'] == T_30):
            if r['condition'] == 'control':
                cname = 'control'
            else:
                cname = f'delta_{r["delta"]}'
            refv = ref_orig[(r['seed'], cname)]
            dd = abs(r['final_R'] - refv)
            maxd_orig = max(maxd_orig, dd)
            n_orig += 1
            cmp_rows.append(['S-ORIG', r['seed'], r['T'], r['condition'], fmt(r['delta']), r['ci'], 'final_R', repr(r['final_R']), repr(refv), repr(dd)])
    results['S_ORIG'] = {'pass': graphs_ok and n_orig == 168 and maxd_orig <= 1e-12, 'graphs_match': graphs_ok,
                         'n_runs': n_orig, 'max_abs_diff_final_R': maxd_orig}
    log.write(f'S-ORIG: {results["S_ORIG"]}\n')

    # compare S-REP
    got = {(r['seed'], r['T'], r['condition'], r['delta']): r for r in rows if r['set'] == 'REPV2'}
    maxd_rep = 0.0
    n_rep = 0
    missing = 0
    for rr in ref:
        k = (int(rr['seed']), int(rr['T']), rr['condition'], float(rr['delta']) if rr['delta'] else None)
        if k not in got:
            missing += 1
            continue
        g = got[k]
        for col in ('final_R', 'R_last10'):
            refv = float(rr[col])
            dd = abs(g[col] - refv)
            maxd_rep = max(maxd_rep, dd)
            cmp_rows.append(['S-REP', k[0], k[1], k[2], fmt(k[3]), 0, col, repr(g[col]), repr(refv), repr(dd)])
        n_rep += 1
    results['S_REP'] = {'pass': n_rep == 352 and missing == 0 and maxd_rep <= 1e-9, 'n_rows': n_rep,
                        'missing': missing, 'max_abs_diff': maxd_rep}
    log.write(f'S-REP: {results["S_REP"]}\n')

    # S-PI
    pis = {}
    for r in rows:
        if r['set'] == 'SANITY' and r['seed'] < 8 and r['condition'] in ('open', 'B', 'B_fixed', 'N_B', 'N_Bf') and r['T'] == T_30:
            pis[(r['seed'], r['condition'])] = r
    maxd_pi = 0.0
    pr_ok = True
    ones_ok = True
    for s in range(8):
        o = pis[(s, 'open')]
        for c in ('B', 'B_fixed', 'N_B', 'N_Bf'):
            r = pis[(s, c)]
            for col in ('final_R', 'R_last10'):
                maxd_pi = max(maxd_pi, abs(r[col] - o[col]))
            if c in ('N_B', 'N_Bf') and not r.get('_p_all_ones'):
                ones_ok = False
        if pis[(s, 'B')]['pass_rate'] != 1:
            pr_ok = False
    results['S_PI'] = {'pass': maxd_pi <= 1e-12 and pr_ok and ones_ok, 'max_abs_diff_vs_open': maxd_pi,
                       'B_pi_pass_rate_exactly_1': pr_ok, 'null_p_all_ones': ones_ok}
    log.write(f'S-PI: {results["S_PI"]}\n')

    # S-DET
    det = [r for r in rows if r['set'] == 'SDET']
    same = len(det) == 2 and det[0]['R_last10'] == det[1]['R_last10'] and det[0]['final_R'] == det[1]['final_R']
    results['S_DET'] = {'pass': same, 'values': [[repr(d['final_R']), repr(d['R_last10'])] for d in det]}
    log.write(f'S-DET: {results["S_DET"]}\n')

    allpass = all(v['pass'] for v in results.values())
    results['ALL_PASS'] = allpass
    log.write(f'ALL_PASS: {allpass}; wall {wall:.1f}s\n')
    log.close()
    keep = [r for r in rows if r['set'] in ('SANITY', 'REPV2')]
    for r in keep:
        r.pop('_p_all_ones', None)
    append_rows(keep, fresh=True)
    with open(HERE / 'results_sanity_compare.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['test', 'seed', 'T', 'condition', 'delta', 'ci', 'metric', 'value', 'reference', 'abs_diff'])
        w.writerows(cmp_rows)
    (HERE / 'sanity.json').write_text(json.dumps(results, indent=1))
    finish_stage(tj, 'stage0', wall, nsteps)
    print(json.dumps(results, indent=1))
    if not allpass:
        sys.exit('SANITY FAILED: STOP')


def require(cond, msg):
    if not cond:
        sys.exit('STOP: ' + msg)


def check_frozen_code():
    p = HERE / 'code.sha256'
    require(p.exists(), 'code.sha256 missing')
    for line in p.read_text().split('\n'):
        if line.strip():
            h, fn = line.split()
            require(hashlib.sha256((HERE / fn).read_bytes()).hexdigest() == h, f'{fn} changed after freeze')


# ------------------------- Stage 1 -------------------------
def stage1():
    require(json.loads((HERE / 'sanity.json').read_text()).get('ALL_PASS') is True, 'sanity not passed')
    check_frozen_code()
    require(not (HERE / 'delta_star.json').exists(), 'delta_star.json exists already; never recomputed')
    tj = load_timing()
    budget_check(tj, 'stage1', 0)
    log = open(HERE / 'run_log.txt', 'a')
    jobs = []
    for s in TUNE:
        for dl in G3:
            jobs.append(('TUNE', s, T_P, [('B', dl, 0, True), ('B_fixed', dl, 0, True)]))
    rows, wall = run_pool(jobs, 'stage1', log)
    require(len(rows) == 1536, 'TUNE run count')
    append_rows(rows)
    finish_stage(tj, 'stage1', wall, steps_of(jobs))
    # selection rule, SPEC s5 Stage 1 (computed by code; table not printed)
    tm = {}
    ds = {}
    for V in ('B', 'B_fixed'):
        per = {dl: np.array([r['R_last10'] for r in sorted([r for r in rows if r['condition'] == V and r['delta'] == dl], key=lambda r: r['seed'])]) for dl in G3}
        m = {dl: float(per[dl].mean()) for dl in G3}
        best = G3[0]
        for dl in G3:
            if m[dl] > m[best]:
                best = dl
        se = float(per[best].std(ddof=1) / math.sqrt(64))
        star = min(dl for dl in G3 if m[dl] >= m[best] - se)
        ds[V] = star
        tm[V] = {'m_delta': {repr(dl): m[dl] for dl in G3}, 'best': best, 'se': se, 'threshold': m[best] - se,
                 'delta_star': star, 'n_seeds': {repr(dl): int(len(per[dl])) for dl in G3}}
    (HERE / 'tune_means.json').write_text(json.dumps(tm, indent=1))
    txt = json.dumps({'B': ds['B'], 'B_fixed': ds['B_fixed']})
    (HERE / 'delta_star.json').write_text(txt)
    (HERE / 'delta_star.sha256').write_text(hashlib.sha256(txt.encode()).hexdigest() + '  delta_star.json\n')
    print('delta_star', txt)


def read_delta_star():
    txt = (HERE / 'delta_star.json').read_text()
    h = (HERE / 'delta_star.sha256').read_text().split()[0]
    require(hashlib.sha256(txt.encode()).hexdigest() == h, 'delta_star.json hash mismatch')
    d = json.loads(txt)
    return d['B'], d['B_fixed']


# ------------------------- Stage 2 -------------------------
def stage2():
    check_frozen_code()
    dB, dBf = read_delta_star()
    tj = load_timing()
    budget_check(tj, 'stage2', 0)
    log = open(HERE / 'run_log.txt', 'a')
    jobs = []
    for s in CONF:
        items = [('control', None, 0, True), ('open', None, 0, True), ('B', dB, 0, True), ('B_fixed', dBf, 0, True),
                 ('noise_gate', dB, 0, True), ('N_B', dB, 0, True), ('N_Bf', dBf, 0, True)]
        jobs.append(('CONF', s, T_P, items))
    rows, wall = run_pool(jobs, 'stage2', log)
    require(len(rows) == 256 * 7, 'CONF run count')
    for r in rows:
        r.pop('_p_all_ones', None)
    append_rows(rows)
    finish_stage(tj, 'stage2', wall, steps_of(jobs))
    (HERE / 'stage2.done').write_text(str(len(rows)))


# ------------------------- Stage 3 -------------------------
def stage3():
    check_frozen_code()
    require((HERE / 'stage2.done').exists(), 'stage 2 not finished')
    dB, dBf = read_delta_star()
    tj = load_timing()
    budget_check(tj, 'stage3', 0)
    log = open(HERE / 'run_log.txt', 'a')
    jobs = []
    for s in CONF64:
        items = []
        for dl in G3:
            if dl != dB:
                items.append(('B', dl, 0, True))
            if dl != dBf:
                items.append(('B_fixed', dl, 0, True))
        for k in range(0, len(items), 4):
            jobs.append(('CONF64', s, T_P, items[k:k + 4]))
    for s in CONF:
        items = [('control', None, 0, True), ('open', None, 0, True)] + [(V, dl, 0, True) for V in ('B', 'B_fixed') for dl in G3]
        jobs.append(('S30', s, T_30, items))
    for s in CONF64:
        jobs.append(('S600', s, T_600, [('control', None, 0, True), ('open', None, 0, True), ('B', dB, 0, True), ('B_fixed', dBf, 0, True)]))
    jobs.sort(key=lambda j: -j[2] * len(j[3]))
    rows, wall = run_pool(jobs, 'stage3', log)
    exp_n = 64 * 22 + 256 * 26 + 64 * 4
    require(len(rows) == exp_n, f'stage3 run count {len(rows)} != {exp_n}')
    append_rows(rows)
    finish_stage(tj, 'stage3', wall, steps_of(jobs))
    (HERE / 'stage3.done').write_text(str(len(rows)))


if __name__ == '__main__':
    {'stage0': stage0, 'stage1': stage1, 'stage2': stage2, 'stage3': stage3}[sys.argv[1]]()
