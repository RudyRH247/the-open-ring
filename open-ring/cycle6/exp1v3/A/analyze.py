"""Exp 1 v3 analysis, implementer A (SPEC s7). Run once after results.csv is complete.
Usage: python3 analyze.py [workdir]
"""
import csv, json, math, sys
from pathlib import Path
import numpy as np

W = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
THETA = 0.01
T_P, T_30, T_600 = 300000, 30000, 600000
G3 = [0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, math.pi]
CONF = list(range(2000, 2256))
CONF64 = CONF[:64]


def fl(x):
    return None if x == '' else float(x)


rows = list(csv.DictReader(open(W / 'results.csv')))
D = {}
cnt = {}
for r in rows:
    key = (int(r['seed']), int(r['T']), r['condition'], fl(r['delta']))
    if r['set'] in ('SANITY',) and r['condition'] == 'noise_gate':
        key = key + (int(r['ci']),)
    assert key not in D, ('duplicate key', key)
    D[key] = r
    cnt[r['set']] = cnt.get(r['set'], 0) + 1

ds = json.loads((W / 'delta_star.json').read_text())
dB, dBf = ds['B'], ds['B_fixed']


def col(seeds, T, cond, delta, c):
    out = []
    for s in seeds:
        out.append(fl(D[(s, T, cond, delta)][c]))
    return out


def arr(seeds, T, cond, delta, c='R_last10'):
    return np.array(col(seeds, T, cond, delta, c), dtype=float)


rng = np.random.default_rng(20261214)
tests = {}
order = []


def verdict(Dv, lo, hi):
    if Dv >= THETA and lo > 0:
        return 'SUPPORTED'
    if hi < THETA:
        return 'FALSIFIED'
    return 'INCONCLUSIVE'


def boot(name, diffs, exploratory=False, label=True):
    diffs = np.asarray(diffs, dtype=float)
    n = len(diffs)
    if n == 0:
        rng.integers(0, 1, size=(10000, 1))
        tests[name] = {'D': None, 'ci_lo': None, 'ci_hi': None, 'verdict': 'NOT EVALUABLE', 'n': 0}
        order.append(name)
        return tests[name]
    idx = rng.integers(0, n, size=(10000, n))
    boots = diffs[idx].mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    Dv = float(diffs.mean())
    t = {'D': Dv, 'ci_lo': float(lo), 'ci_hi': float(hi), 'n': n}
    if label:
        t['verdict'] = verdict(Dv, lo, hi)
    if exploratory:
        t['exploratory'] = True
    tests[name] = t
    order.append(name)
    return t


S = CONF
ctl = arr(S, T_P, 'control', None)
opn = arr(S, T_P, 'open', None)
rB = arr(S, T_P, 'B', dB)
rBf = arr(S, T_P, 'B_fixed', dBf)
# 1-4
boot('H1', rB - ctl)
boot('H2', rB - opn)
boot('H3', rBf - ctl)
boot('H4', rBf - opn)


# 5-6 V1
def gvals(seeds, T, cond, delta):
    g = []
    for s in seeds:
        r = D[(s, T, cond, delta)]
        p, f = fl(r['mean_absdiff_pass']), fl(r['mean_absdiff_fail'])
        g.append(None if (p is None or f is None) else f - p)
    return g


v1 = {}
for name, gate, null, dl in (('V1_B', 'B', 'N_B', dB), ('V1_Bf', 'B_fixed', 'N_Bf', dBf)):
    gg = gvals(S, T_P, gate, dl)
    gn = gvals(S, T_P, null, dl)
    dg = [a - b for a, b in zip(gg, gn) if a is not None and b is not None]
    t = boot(name, dg, label=False)
    ev = len(dg) >= 205
    t['n_evaluable'] = len(dg)
    t['evaluable'] = ev
    if not ev:
        t['verdict'] = 'NOT EVALUABLE'
    else:
        t['verdict'] = 'PASS' if t['ci_lo'] > 0.5 else 'FAIL'
    gdef = [x for x in gg if x is not None]
    ndef = [x for x in gn if x is not None]
    t['mean_g_gate'] = float(np.mean(gdef)) if gdef else None
    t['n_g_gate'] = len(gdef)
    t['mean_g_null'] = float(np.mean(ndef)) if ndef else None
    t['n_g_null'] = len(ndef)
    if gate == 'B':
        gng = [x for x in gvals(S, T_P, 'noise_gate', dB) if x is not None]
        t['mean_g_noise_gate_descriptive'] = float(np.mean(gng)) if gng else None
        t['n_g_noise_gate'] = len(gng)
    t['mean_pass_rate_gate'] = float(np.mean(arr(S, T_P, gate, dl, 'pass_rate')))
    t['mean_pass_rate_null'] = float(np.mean(arr(S, T_P, null, dl, 'pass_rate')))
    v1[name] = t

# 7-10 V2
v2 = {}
for nm, cond, dl in (('V2_control', 'control', None), ('V2_open', 'open', None), ('V2_B', 'B', dB), ('V2_B_fixed', 'B_fixed', dBf)):
    t = boot(nm, arr(S, T_P, cond, dl, 'R_prev10') - arr(S, T_P, cond, dl), label=False)
    t['verdict'] = 'PASS' if abs(t['D']) <= 0.005 else 'FAIL'
    v2[nm] = t

# exploratory
boot('X11_open-control_TP', opn - ctl, exploratory=True)
c6 = arr(CONF64, T_600, 'control', None); o6 = arr(CONF64, T_600, 'open', None)
b6 = arr(CONF64, T_600, 'B', dB); f6 = arr(CONF64, T_600, 'B_fixed', dBf)
boot('X12_S600_B-control', b6 - c6, True); boot('X13_S600_B-open', b6 - o6, True)
boot('X14_S600_Bf-control', f6 - c6, True); boot('X15_S600_Bf-open', f6 - o6, True)
c3 = arr(S, T_30, 'control', None); o3 = arr(S, T_30, 'open', None)
b3 = arr(S, T_30, 'B', dB); f3 = arr(S, T_30, 'B_fixed', dBf)
boot('X16_S30_B-control', b3 - c3, True); boot('X17_S30_B-open', b3 - o3, True)
boot('X18_S30_Bf-control', f3 - c3, True); boot('X19_S30_Bf-open', f3 - o3, True)
cw = arr(S, T_P, 'control', None, 'R_w150k'); ow = arr(S, T_P, 'open', None, 'R_w150k')
bw = arr(S, T_P, 'B', dB, 'R_w150k'); fw = arr(S, T_P, 'B_fixed', dBf, 'R_w150k')
boot('X20_w150k_B-control', bw - cw, True); boot('X21_w150k_B-open', bw - ow, True)
boot('X22_w150k_Bf-control', fw - cw, True); boot('X23_w150k_Bf-open', fw - ow, True)
c64 = arr(CONF64, T_P, 'control', None); o64 = arr(CONF64, T_P, 'open', None)
b16 = arr(CONF64, T_P, 'B', 1.6)
boot('X24_TP_B1.6-control', b16 - c64, True); boot('X25_TP_B1.6-open', b16 - o64, True)
for V in ('B', 'B_fixed'):
    for dl in G3:
        for comp in ('control', 'open'):
            a = arr(CONF64, T_P, V, dl); b = c64 if comp == 'control' else o64
            boot(f'XC_TP_{V}({dl!r})-{comp}', a - b, True)
            a = arr(S, T_30, V, dl); b = c3 if comp == 'control' else o3
            boot(f'XC_T30_{V}({dl!r})-{comp}', a - b, True)


# curve cell stats
def cell(seeds, T, cond, dl, ctl_arr):
    r = arr(seeds, T, cond, dl)
    t9 = [x for x in col(seeds, T, cond, dl, 'time_to_09') if x is not None]
    pr = col(seeds, T, cond, dl, 'pass_rate')
    pr = [x for x in pr if x is not None]
    return {'mean_R_last10': float(r.mean()), 'frac_ge_0.9': float(np.mean(r >= 0.9)),
            'mean_pass_rate': float(np.mean(pr)) if pr else None,
            'median_t09': float(np.median(t9)) if t9 else None, 'n_reached_09': len(t9),
            'n_below_control_minus_0.1': int(np.sum(r < ctl_arr - 0.1)), 'n': len(seeds)}


curve = {'TP_CONF64': {}, 'T30_CONF': {}}
for lab, seeds, T, carr in (('TP_CONF64', CONF64, T_P, c64), ('T30_CONF', S, T_30, c3)):
    curve[lab]['control'] = cell(seeds, T, 'control', None, carr)
    curve[lab]['open'] = cell(seeds, T, 'open', None, carr)
    for V in ('B', 'B_fixed'):
        for dl in G3:
            curve[lab][f'{V}({dl!r})'] = cell(seeds, T, V, dl, carr)
curve['TP_CONF_primary'] = {'control': cell(S, T_P, 'control', None, ctl), 'open': cell(S, T_P, 'open', None, ctl),
                            f'B({dB!r})': cell(S, T_P, 'B', dB, ctl), f'B_fixed({dBf!r})': cell(S, T_P, 'B_fixed', dBf, ctl),
                            f'N_B({dB!r})': cell(S, T_P, 'N_B', dB, ctl), f'N_Bf({dBf!r})': cell(S, T_P, 'N_Bf', dBf, ctl),
                            f'noise_gate({dB!r})': cell(S, T_P, 'noise_gate', dB, ctl)}
curve['S600_CONF64'] = {'control': cell(CONF64, T_600, 'control', None, c6), 'open': cell(CONF64, T_600, 'open', None, c6),
                        f'B({dB!r})': cell(CONF64, T_600, 'B', dB, c6), f'B_fixed({dBf!r})': cell(CONF64, T_600, 'B_fixed', dBf, c6)}

# S-7
tm = json.loads((W / 'tune_means.json').read_text())
s7 = {}
for V, dstar in (('B', dB), ('B_fixed', dBf)):
    means = {dl: curve['TP_CONF64'][f'{V}({dl!r})']['mean_R_last10'] for dl in G3}
    best = G3[0]
    for dl in G3:
        if means[dl] > means[best]:
            best = dl
    s7[V] = {'delta_star': dstar, 'conf64_best': best, 'equal': best == dstar, 'tune': tm[V]}


# claims
def claim(hc, ho, v1t, v2names):
    v2ok = all(v2[n]['verdict'] == 'PASS' for n in v2names)
    if v1t['verdict'] == 'FAIL':
        return 'VOID', ['V1 FAIL']
    if not v2ok:
        return 'HORIZON-LIMITED', ['V2 FAIL: ' + ', '.join(n for n in v2names if v2[n]['verdict'] != 'PASS')]
    a, b = tests[hc]['verdict'], tests[ho]['verdict']
    if a == 'SUPPORTED' and b == 'SUPPORTED' and v1t['verdict'] == 'PASS':
        return 'ADOPTED', []
    if b == 'SUPPORTED' and a != 'SUPPORTED' and v1t['verdict'] == 'PASS':
        return 'PARTIAL', []
    reasons = []
    if a == 'SUPPORTED' and b != 'SUPPORTED':
        reasons.append('ATTRIBUTION FAILURE')
    if a == 'FALSIFIED' or b == 'FALSIFIED':
        reasons.append('FALSIFIED')
    if a != 'SUPPORTED' and b != 'SUPPORTED' and a != 'FALSIFIED' and b != 'FALSIFIED':
        reasons.append('INCONCLUSIVE')
    if v1t['verdict'] == 'NOT EVALUABLE':
        reasons.append('VALIDITY NOT ESTABLISHED')
    return 'NOT ADOPTED', reasons


cB = claim('H1', 'H2', v1['V1_B'], ['V2_control', 'V2_open', 'V2_B'])
cBf = claim('H3', 'H4', v1['V1_Bf'], ['V2_control', 'V2_open', 'V2_B_fixed'])
san = json.loads((W / 'sanity.json').read_text())
headroom = float(1 - opn.mean())
signs = {}
for a, b in (('H1', 'X16_S30_B-control'), ('H2', 'X17_S30_B-open'), ('H3', 'X18_S30_Bf-control'), ('H4', 'X19_S30_Bf-open')):
    signs[a] = {'T_P': tests[a]['D'], 'T_30': tests[b]['D'], 'sign_disagree': (tests[a]['D'] > 0) != (tests[b]['D'] > 0)}

analysis = {
    'sanity': {k: san[k]['pass'] for k in ('S_ORIG', 'S_REP', 'S_PI', 'S_DET', 'S_DISJ')} | {'max_diffs': {
        'S_ORIG_final_R': san['S_ORIG']['max_abs_diff_final_R'], 'S_REP': san['S_REP']['max_abs_diff'],
        'S_PI': san['S_PI']['max_abs_diff_vs_open']}},
    'delta_star': {'B': dB, 'B_fixed': dBf, 'interior': {'B': dB not in (0.8, math.pi), 'B_fixed': dBf not in (0.8, math.pi)}},
    'tests': tests, 'test_order': order,
    'claims': {'B': {'outcome': cB[0], 'reason': cB[1]}, 'B_fixed': {'outcome': cBf[0], 'reason': cBf[1]}},
    'ceiling_headroom': headroom, 'sign_T30_vs_TP': signs,
    'curve': curve, 'S7': s7, 'counts': {'n_runs_by_set': cnt},
}
(W / 'analysis.json').write_text(json.dumps(analysis, indent=1))


# REPORT.md
def f4(x, k=4):
    return 'blank' if x is None else f'{x:+.{k}f}'


def trow(n):
    t = tests[n]
    return f"| {n} | {f4(t['D'])} | [{f4(t['ci_lo'])}, {f4(t['ci_hi'])}] | {t['n']} | {t.get('verdict','')} |"


def dstr(d):
    return 'math.pi' if d == math.pi else repr(d)


L = []
L.append('# Exp 1 v3 - REPORT (implementer A)\n')
L.append('## Sanity (Stage 0)\n')
L.append('| gate | result | numbers |\n|---|---|---|')
L.append(f"| S-ORIG | {'PASS' if san['S_ORIG']['pass'] else 'FAIL'} | graphs match: {san['S_ORIG']['graphs_match']}; {san['S_ORIG']['n_runs']} runs; max abs diff final_R = {san['S_ORIG']['max_abs_diff_final_R']!r} (bar 1e-12) |")
L.append(f"| S-REP | {'PASS' if san['S_REP']['pass'] else 'FAIL'} | {san['S_REP']['n_rows']} rows, missing {san['S_REP']['missing']}; max abs diff (final_R, R_last10) = {san['S_REP']['max_abs_diff']!r} (bar 1e-9) |")
L.append(f"| S-PI | {'PASS' if san['S_PI']['pass'] else 'FAIL'} | max abs diff vs open = {san['S_PI']['max_abs_diff_vs_open']!r}; B(pi) pass_rate exactly 1: {san['S_PI']['B_pi_pass_rate_exactly_1']}; null p all ones: {san['S_PI']['null_p_all_ones']} |")
L.append(f"| S-DET | {'PASS' if san['S_DET']['pass'] else 'FAIL'} | {san['S_DET']['values']} |")
L.append(f"| S-DISJ | {'PASS' if san['S_DISJ']['pass'] else 'FAIL'} | sets disjoint {san['S_DISJ']['sets_disjoint']}, RNG value collision {san['S_DISJ']['rng_value_collision']} |\n")
L.append('## delta* (Stage 1, TUNE seeds 1000..1063, T=300000)\n')
for V in ('B', 'B_fixed'):
    t = tm[V]
    edge = s7[V]['delta_star'] in (0.8, math.pi)
    L.append(f"**{V}: delta* = {dstr(t['delta_star'])}** ({'EDGE PICK, claim is edge-selected' if edge else 'interior'}); argmax delta = {dstr(t['best'])}, SE = {t['se']:.6f}, threshold m_best - SE = {t['threshold']:.6f}.\n")
    L.append('| delta | m_delta (TUNE) | CONF64 mean R_last10 |\n|---|---|---|')
    for dl in G3:
        L.append(f"| {dstr(dl)} | {t['m_delta'][repr(dl)]:.6f} | {curve['TP_CONF64'][f'{V}({dl!r})']['mean_R_last10']:.6f} |")
    L.append(f"\nS-7: CONF64-best delta = {dstr(s7[V]['conf64_best'])}; equals delta*: {s7[V]['equal']}.\n")
L.append('## Primary tests (CONF 2000..2255, n=256, T=300000, R_last10; theta=0.01)\n')
L.append('| test | D | 95% CI | n | verdict |\n|---|---|---|---|---|')
for n in ('H1', 'H2', 'H3', 'H4'):
    L.append(trow(n))
L.append(f"\nMeans at T_P (CONF): control {ctl.mean():.6f}, open {opn.mean():.6f}, B({dstr(dB)}) {rB.mean():.6f}, B_fixed({dstr(dBf)}) {rBf.mean():.6f}. Ceiling headroom 1 - mean(open) = {headroom:.6f}" + (' (BELOW theta 0.01)' if headroom < THETA else '') + '.\n')
L.append('## V1 (validity, time-matched null)\n')
for nm in ('V1_B', 'V1_Bf'):
    t = v1[nm]
    L.append(f"- {nm}: mean dg = {f4(t['D'])} rad, CI [{f4(t['ci_lo'])}, {f4(t['ci_hi'])}], evaluable seeds {t['n_evaluable']}/256 (need 205), bar CI lo > 0.5: **{t['verdict']}**. mean g gate = {t['mean_g_gate']} (n={t['n_g_gate']}), mean g null = {t['mean_g_null']} (n={t['n_g_null']}); mean pass rate gate {t['mean_pass_rate_gate']:.6f}, null {t['mean_pass_rate_null']:.6f}." + (f" noise_gate(delta*_B) mean g (descriptive) = {t['mean_g_noise_gate_descriptive']} (n={t['n_g_noise_gate']})." if 'n_g_noise_gate' in t else ''))
L.append('\n## V2 (convergence: mean(R_prev10 - R_last10), |.| <= 0.005)\n')
L.append('| cond | mean | 95% CI | verdict |\n|---|---|---|---|')
for nm in ('V2_control', 'V2_open', 'V2_B', 'V2_B_fixed'):
    t = v2[nm]
    L.append(f"| {nm} | {t['D']:+.6f} | [{t['ci_lo']:+.6f}, {t['ci_hi']:+.6f}] | {t['verdict']} |")
L.append('\n## Secondary / exploratory (no adoption weight)\n')
L.append('| test | D | 95% CI | n | label |\n|---|---|---|---|---|')
for n in order:
    if n.startswith('X') and not n.startswith('XC'):
        L.append(trow(n) + ' EXPLORATORY')
L.append('\nSign of T=30000 vs T_P differences: ' + '; '.join(f"{k}: T_P {v['T_P']:+.4f} vs T30 {v['T_30']:+.4f}" + (' SIGN DISAGREES' if v['sign_disagree'] else '') for k, v in signs.items()) + '\n')
L.append('### Full curves (EXPLORATORY)\n')
for lab in ('TP_CONF64', 'T30_CONF'):
    L.append(f'\n{lab}\n\n| cell | mean R_last10 | frac>=0.9 | pass rate | median t09 (n reached) | n < control-0.1 | D vs control [CI] | D vs open [CI] |\n|---|---|---|---|---|---|---|---|')
    for k, c in curve[lab].items():
        dc = do = ''
        if k not in ('control', 'open'):
            pre = 'XC_TP_' if lab == 'TP_CONF64' else 'XC_T30_'
            a, b = tests[pre + k + '-control'], tests[pre + k + '-open']
            dc = f"{a['D']:+.4f} [{a['ci_lo']:+.4f}, {a['ci_hi']:+.4f}]"
            do = f"{b['D']:+.4f} [{b['ci_lo']:+.4f}, {b['ci_hi']:+.4f}]"
        pr = '' if c['mean_pass_rate'] is None else f"{c['mean_pass_rate']:.4f}"
        mt = '' if c['median_t09'] is None else f"{c['median_t09']:.0f}"
        L.append(f"| {k} | {c['mean_R_last10']:.4f} | {c['frac_ge_0.9']:.3f} | {pr} | {mt} ({c['n_reached_09']}) | {c['n_below_control_minus_0.1']} | {dc} | {do} |")
L.append('\nPrimary-set cells (CONF, T_P, n=256) and S600 (CONF64, T=600000):\n')
L.append('| set | cell | mean R_last10 | frac>=0.9 | pass rate | median t09 (n reached) | n < control-0.1 |\n|---|---|---|---|---|---|---|')
for lab in ('TP_CONF_primary', 'S600_CONF64'):
    for k, c in curve[lab].items():
        pr = '' if c['mean_pass_rate'] is None else f"{c['mean_pass_rate']:.4f}"
        mt = '' if c['median_t09'] is None else f"{c['median_t09']:.0f}"
        L.append(f"| {lab} | {k} | {c['mean_R_last10']:.4f} | {c['frac_ge_0.9']:.3f} | {pr} | {mt} ({c['n_reached_09']}) | {c['n_below_control_minus_0.1']} |")
L.append('\n## Verdicts (SPEC s7, no interpretation)\n')
for n in ('H1', 'H2', 'H3', 'H4'):
    L.append(f"- {n}: {tests[n]['verdict']}")
L.append(f"- V1_B: {v1['V1_B']['verdict']}; V1_Bf: {v1['V1_Bf']['verdict']}")
L.append('- V2: ' + ', '.join(f"{n} {v2[n]['verdict']}" for n in v2))
L.append(f"- Claim_B: **{cB[0]}**" + (f" ({', '.join(cB[1])})" if cB[1] else ''))
L.append(f"- Claim_Bf: **{cBf[0]}**" + (f" ({', '.join(cBf[1])})" if cBf[1] else ''))
(W / 'REPORT.md').write_text('\n'.join(L) + '\n')
print('analysis written; tests', len(order))
