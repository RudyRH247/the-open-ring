import subprocess, json, statistics as st, sys
SEEDS=list(range(101,117))  # 16 paired seeds
DELTAS=[0.05,0.1,0.2,0.4,0.8,1.2,1.6,2.4,3.2]
INBAND=[0.05,0.1,0.2,0.4,0.8,1.2,1.6]
def run(sigma,T,tag):
    rows=[]
    for s in SEEDS:
        for d in [-1]+DELTAS:
            o=subprocess.check_output(["./oe",str(s),str(T),str(sigma),str(d),"0.25"]).decode()
            rows.append(json.loads(o))
    json.dump(rows,open(f"raw_{tag}.json","w"))
    ctrl=[r["R"] for r in rows if r["delta"]<0]
    out={"tag":tag,"sigma":sigma,"T":T,"n_seeds":len(SEEDS),"control_R_mean":st.mean(ctrl),"control_R_sd":st.stdev(ctrl),
         "control_ge09":sum(x>=0.9 for x in ctrl),"control_comp":st.mean(r["comp"] for r in rows if r["delta"]<0),"gate":{}}
    for d in DELTAS:
        g=[r for r in rows if r["delta"]==d]
        R=[r["R"] for r in g]
        out["gate"][d]={"R_mean":st.mean(R),"R_sd":st.stdev(R),"ge09":sum(x>=0.9 for x in R),"comp":st.mean(r["comp"] for r in g),
                        "passrate":st.mean(r["pass"]/(r["pass"]+r["fail"]) for r in g)}
    best=max(INBAND,key=lambda d:out["gate"][d]["R_mean"])
    out["best_inband_delta"]=best
    out["margin_control_minus_bestgate"]=out["control_R_mean"]-out["gate"][best]["R_mean"]
    out["verdict"]="REPRODUCES" if out["margin_control_minus_bestgate"]>0.02 else "DOES NOT REPRODUCE"
    return out
cfgs=[(0.30,30000,"primary"),(0.80,30000,"sens_sigma0.8"),(0.05,30000,"expl_sigma0.05"),(0.30,300000,"expl_T300k")]
res=[run(*c) for c in cfgs]
json.dump(res,open("summary.json","w"),indent=1)
for o in res:
    print("==",o["tag"],"sigma",o["sigma"],"T",o["T"],"control R %.4f (sd %.4f, R>=0.9 in %d/16, comp %.3f)"%(o["control_R_mean"],o["control_R_sd"],o["control_ge09"],o["control_comp"]))
    for d,g in o["gate"].items(): print("  delta %-4s R %.4f sd %.4f  R>=0.9 %2d/16 comp %.3f pass %.3f"%(d,g["R_mean"],g["R_sd"],g["ge09"],g["comp"],g["passrate"]))
    print("  best in-band delta",o["best_inband_delta"],"margin(control-best) %.4f"%o["margin_control_minus_bestgate"],o["verdict"])
