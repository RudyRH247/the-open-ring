# FormalMarket verifier — ready to post (needs Rudy's account, ~5 min)

Checked live 2026-12-13: FormalMarket requires an account login to
post problems/submit solutions (https://formalmarket.ai/accounts/signup/).
Payout rail for commissions is not documented on the public
about/docs pages — confirm in account settings after signup before
relying on revenue. Verifier author earns 10% commission on trades
through the verifier. Liquidity is thin (7 browse problems, mostly
demo); this is a cheap experiment, falsifier is silence.

This fails Rudy's zero-effort bar until the account exists — after
that, posting is paste-and-submit and everything else is autonomous.

## Rudy's steps (once)
1. Sign up at https://formalmarket.ai/accounts/signup/ (your email,
   your password via secure entry — never in chat).
2. Check account/payout settings: how commissions are paid out.
   Tell Muse what rail it uses.
3. Post problem: title "Erdős #64 counterexample graph (min degree
   ≥3, no power-of-2 cycle)", paste `verifier_erdos64.py` as the
   Python verifier, budget 10 s / 256 MB, commission 10%.
4. Send Muse the problem URL. Monitoring, cycle search slices,
   and any solver-side work are autonomous from there.

Verifier tested 2026-12-13: K4, Petersen, and cube graphs (all
cubic, all containing 4- or 8-cycles) correctly rejected;
malformed/degree failures rejected. No known graph passes — that
is the point of the problem.
