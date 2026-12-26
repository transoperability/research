"""Registration re-check of the L19 results (2026-12-09), using copies of the W37 engines.
usage: l19_recheck.py <engine_root> <l19_witness.json> <T35.json> <mode> [<witness_out_or_in.json>]
modes: adv36   - re-derive the NOT_GAR counterexample for the reference 36-set and check it independently of the search
       t35     - exact GAR verdict and Jacobian rank of the 35-set
       drops   - for each one-angle deletion: rank, and for rank-34 ones an exact NOT_GAR counterexample (saved)
       replay  - fast: ranks of all deletions + check_witness on the saved counterexamples (no search)"""
import json, sys, time
R = sys.argv[1]
for d in ("H74_W37_UNSIGNED_ANGLE_EXACT", "H75_W37v02_PRUNED_L19", "H76_W37v03_GORDAN_L19"):
    sys.path.insert(0, f"{R}/{d}")
from w37_gordan import Gordan
from w37_angle import check_witness
from h74_laman import jac_rank
W = json.load(open(sys.argv[2]))
n, E = W["n"], [tuple(e) for e in W["edges"]]
P = [(W["p"][2 * i], W["p"][2 * i + 1]) for i in range(n)]
T = [tuple(t) for t in json.load(open(sys.argv[3]))["T"]]
mode = sys.argv[4]; t0 = time.time()
enc = lambda q: [[str(a), str(b)] for a, b in q] if isinstance(q, list) else str(q)
if mode == "adv36":
    A = [tuple(t) for t in W["adv_gar"]]
    r = Gordan(n, E, P).gar_pruned(A, limit_nodes=3_000_000)
    print("ADV36 size", len(A), "rank", jac_rank(n, P, A), "verdict", r["verdict"], "witness_ok", r["verdict"] == "NOT_GAR" and check_witness(n, E, A, P, r["witness"]))
elif mode == "t35":
    r = Gordan(n, E, P).gar_pruned(T, limit_nodes=5_000_000)
    print("T35 size", len(T), "rank", jac_rank(n, P, T), "verdict", r["verdict"], "nodes", r["stats"]["nodes"], round(time.time() - t0, 1), "s")
elif mode == "drops":
    fr = Gordan(n, E, P); out = {}
    for t in T:
        S = [x for x in T if x != t]; rk = jac_rank(n, P, S)
        if rk == 34:
            r = fr.gar_pruned(S, limit_nodes=3_000_000)
            ok = r["verdict"] == "NOT_GAR" and check_witness(n, E, S, P, r["witness"])
            out[str(list(t))] = {"rank": rk, "verdict": r["verdict"], "witness": r.get("witness"), "witness_ok": ok}
        else:
            out[str(list(t))] = {"rank": rk}
        print("drop", t, out[str(list(t))].get("verdict", "RANK_%d" % rk), round(time.time() - t0, 1), "s", flush=True)
    json.dump(out, open(sys.argv[5], "w"), default=str)
elif mode == "replay":
    saved = json.load(open(sys.argv[5])); r33 = nok = 0
    for t in T:
        S = [x for x in T if x != t]; rk = jac_rank(n, P, S); s = saved[str(list(t))]
        if rk < 34: r33 += 1; continue
        if s.get("verdict") == "NOT_GAR" and check_witness(n, E, S, P, s["witness"]): nok += 1
    print("L19_T35_MINIMAL deletions", len(T), "rank_lt_34", r33, "not_gar_witness_ok", nok, "minimal", r33 + nok == len(T))
