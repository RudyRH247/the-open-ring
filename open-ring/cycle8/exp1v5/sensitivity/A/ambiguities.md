# Ambiguities resolved — analyst A (EXPLORATORY, POST HOC)
Forbidden reads: none. Did not open sensitivity/B or any other folder under sensitivity/.

1. "start a fresh rng for each statistic and cell": fresh np.random.default_rng(20261214) for each (statistic, cell, threshold). Because the seed is the same, every cell/threshold gets the same resample index matrix; recorded in case analyst B draws differently.
2. Bootstrap index draw: rng.integers(0, n, size=(10000, n)), as in SPEC s7. CI = np.percentile(boots, [2.5, 97.5]) (numpy default linear), as SPEC.
3. Paired bootstrap = resample seed indices and apply to both gate and open.
4. Worst-case D CI: SPEC specifies a CI method and seed (505000 + k, k = the primary test number of that cell/threshold), so that was used rather than seed 20261214.
5. Median: np.median (even n = 256: mean of the two central order statistics; in a resample, an inf among them makes the median inf). Natural log.
6. W: censored gate = loss even if it were tied with open at the horizon; open is never censored, so no censored-vs-censored case. Ties of uncensored tau count 1/2. (No ties occurred.)
7. Verdict comparisons: strict ">" for "exceed"; "<=" for "≤ θ".
8. Worst case: open tau* = tau (never censored); uncensored gate tau* = max(1, tau) as SPEC.
9. M with median inf would be −inf; did not occur.
