"""Registration re-run (2026-12-09): L19 35-set exact GAR + one-drop minimality, adv36 NOT_GAR, using copies of the W37 v0.3 engines."""
import json, sys, time
R = sys.argv[1]  # scratch root
for d in ("H74_W37_UNSIGNED_ANGLE_EXACT", "H75_W37v02_PRUNED_L19", "H76_W37v03_GORDAN_L19"):
    sys.path.insert(0, f"{R}/{d}")
from w37_gordan import Gordan
from w37_angle import check_witness
from h74_laman import jac_rank
W = json.load(open(sys.argv[2]))
n, E = W["n"], [tuple(e) for e in W["edges"]]
P = [(W["p"][2 * i], W["p"][2 * i + 1]) for i in range(n)]
fr = Gordan(n, E, P)
t0 = time.time()
r = fr.gar_pruned([tuple(t) for t in W["adv_gar"]], limit_nodes=3_000_000)
ok = r["verdict"] == "NOT_GAR" and check_witness(n, E, [tuple(t) for t in W["adv_gar"]], P, r["witness"])
print("ADV36", len(W["adv_gar"]), r["verdict"], "witness_ok", ok, round(time.time() - t0, 1), "s", flush=True)
T = [tuple(t) for t in json.load(open(f"{R}/H76_W37v03_GORDAN_L19/out_h76_greedy_best.json"))["T"]]
print("T35 size", len(T), "rank", jac_rank(n, P, T), flush=True)
r = fr.gar_pruned(T, limit_nodes=5_000_000)
print("T35", r["verdict"], r["stats"], round(time.time() - t0, 1), "s", flush=True)
cnt = {}
for t in T:
    S = [x for x in T if x != t]
    rk = jac_rank(n, P, S)
    if rk < 34:
        v = "RANK_%d" % rk
    else:
        rr = fr.gar_pruned(S, limit_nodes=2_000_000)
        v = rr["verdict"]
        if v == "NOT_GAR":
            v += "_witness_ok" if check_witness(n, E, S, P, rr["witness"]) else "_witness_BAD"
    cnt[v] = cnt.get(v, 0) + 1
    print("drop", t, v, round(time.time() - t0, 1), "s", flush=True)
print("MINIMALITY", cnt, flush=True)
print("L19_RECHECK_DONE", "ok" if cnt.get("GAR", 0) == 0 and r["verdict"] == "GAR" else "FAIL")
