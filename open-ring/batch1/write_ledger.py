import json,subprocess
D="2026-12-13T18:05:00-06:00"
def att(m): return [{"verifier":v,"date":D,"method":m,"verdict":"confirm","observed":"see batch1/verifier-%s/"%v[-1],"blind":True} for v in ("verifier-A","verifier-B")]
C=[
("C-01","Brocard-Ramanujan witness primes: every n in [10^15+1, 10^15+10000] has a witness prime; 0 failures over 10,000 n (max 12 primes tried).","verified","python witness search"),
("C-02","Erdős #7 slice E1 admits no covering system; exact maximum coverage is 3685/4725 (page bound <=4549/4725 holds but is loose).","verified","CP-SAT optimum + brute-force coverage recompute"),
("C-03","Erdős #7 slice E2 admits no covering system; exact maximum coverage 11,094/15,015, matching the page.","verified","CP-SAT optimum + brute-force recompute"),
("C-04","Erdős #7 slice E3 admits no covering system; exact maximum 41,575/51,975 (page bound <=49,526 holds but is loose).","verified","CRT reduction to E1 (factor 10/11) + brute force"),
("C-05","Erdős #7 slice E4 full set admits no covering (max 540,075/675,675); 9-modulus core (E4 minus 11,13; page never defines 'core') max 3595/4725 <= page's 4444.","verified","CRT reduction + CP-SAT; core reading from brief"),
("C-06","155/231 = 0.670996 to six decimals; 231 = 3*7*11, odd and squarefree.","verified","exact Fraction arithmetic"),
("C-07","Construction-grammar figures reproduce: Δ97, gap 2,135, 0.662314; 0.656355 of 12,833 corresponds uniquely to k = 8423.","verified","exact arithmetic"),
("C-08","Campaign ratios 2.900 and 1.906 reproduce; '~85 doublings' holds only under the multiplicative reading (84.98; subtractive gives 137.6); ratio 204,539/33,135 = 6.17 lies just outside the page's '~3-6x'.","verified","exact arithmetic"),
("C-09","Falsifier Ledger A/B arithmetic reproduces: 1721/802 = 2.1459 (2.15x), 127/86 = +47.7% (+48%), (1721-823)/(802-66) = 1.2201 (1.22x). 'Never faster on 17 of 20' implies 3 exact ties and is uncheckable from the page.","verified","exact arithmetic"),
("C-10","Witness Engine statistics (1.75, 0.519, means 4.875 and 6.375) reproduce.","verified","exact arithmetic"),
("C-11","Witness Table statistics (2.08 = 25/12, +1.00, -0.25, -0.42) are each achievable as averages over 12 directions, with unique numerators.","verified","exhaustive arithmetic"),
("C-12","Observer Engine Exp.1 margin 0.789 - 0.953 = -0.164 reproduces; but the Atlas reports R = 0.821 at δ=1.6, so 0.789 is 'best' only if the undefined δ band excludes 1.6 (margin would be -0.132; still below +0.02 bar).","verified","arithmetic + page cross-reading"),
("C-13","The founding page is internally inconsistent: 825 batches x 15 = 12,375 vs stated 22,400 carriers (and 12,383 confirmed exceeds 12,375 by 8); §10 provenance stops at VL-20261213-0016 while claims to 0024 are cited; 'two full cycles' conflicts with a reported Cycle 3 the same day.","verified","arithmetic + page cross-reading"),
("C-14","Reference-test tallies [5,2,0], 8/8 and Δ97 reproduce, consistent only if refuting VL-002 as written does not count as a 'false refutation'.","verified","exact arithmetic"),
("C-15","NEGATIVE: the page's '~130x thinner' margin claim (Atlas Domains 5-6) is not reproduced; the 10 M33-P/M35-P margin ratios range 11.35-999.8, nearest 170.7. Other items reproduce (447 GiB fits 10 files x 44.68 GiB, file count inferred).","verified","exact arithmetic over all stated margins"),
("C-16","LMFDB curve 1710.i1 (Cremona 1710h3), y^2+xy=x^3-x^2-5589x+161995, has rank 1, torsion Z/2, analytic Sha ~ 1, and contains (179/4, -179/8). Sha is analytic, not proven.","verified","LMFDB lookup + exact point check"),
("C-17","Peer-reviewed bounds on the de Bruijn-Newman constant remain Λ in [0, 0.2]; Erdős #7 (odd covering system) shows no resolution on erdosproblems.com (inferred from text, no explicit badge).","verified","literature/web check"),
]
for cid,s,l,m in C:
    rec={"statement":s,"label":l,"evidence":{"method":m,"brief":"batch1/claims/%s.md"%cid,"reports":["batch1/verifier-A/%s.txt"%cid,"batch1/verifier-B/%s.txt"%cid]},"attestations":att(m),"supersedes":[]}
    r=subprocess.run(["python3","ledger.py","add",json.dumps(rec)],capture_output=True,text=True); print(cid,r.stdout.strip(),r.stderr.strip())
lead={"statement":"LEAD: unrefereed reports (Nov-Dec 2026) of a Lean-certified proof of the Riemann hypothesis would imply Λ = 0; not checked by us; secondary sources only.","label":"lead","evidence":"web sources found independently by both verifiers; no journal refereeing found","attestations":[],"supersedes":[]}
print(subprocess.run(["python3","ledger.py","add",json.dumps(lead)],capture_output=True,text=True).stdout)
cal={"statement":"Auditor calibration, batch 1: 2 planted false expected values (in C-18, C-19) were caught by 2/2 blind verifiers (catch rate 4/4); 0 false alarms on the 17 genuine claims, whose verdicts agreed 17/17 between verifiers.","label":"verified","evidence":"planted key held by coordinator off-disk; verifier summary.csv files","attestations":att("planted-error calibration"),"supersedes":[]}
print(subprocess.run(["python3","ledger.py","add",json.dumps(cal)],capture_output=True,text=True).stdout)
