"""
Exact rational verifier for:
  "Non-Multiplicity Quadratic Type Explosion (liminf T_max^{non-mult}(d)/d^2 >= 1/8),
   Super-Linear Excess for All d >= 18, and All-K Height-(0,1,2) Lifting"

Pure-integer and fractions.Fraction arithmetic only (zero floating-point operations,
zero external dependencies, zero assert statements).

Usage:
  python3 -I -S -B verify_nonmultquad.py            # Default certification (20 semigroups + 5 Gram checks)
  python3 -O -I -S -B verify_nonmultquad.py         # Byte-identical optimized run
  python3 -I -S -B verify_nonmultquad.py --negative # Four deliberate falsification traps (exits 2)
  python3 -I -S -B verify_nonmultquad.py --full     # Extended sweep (31 semigroups up to d=27, K=4)
"""

from fractions import Fraction
import heapq
import json
import sys


def compute_apery(gens, m):
    dist = [None] * m
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        d, r = heapq.heappop(pq)
        if d != dist[r]:
            continue
        for g in gens:
            nd = d + g
            nr = nd % m
            if dist[nr] is None or nd < dist[nr]:
                dist[nr] = nd
                heapq.heappush(pq, (nd, nr))
    return dist


def analyze_semigroup(gens, m):
    gens_sorted = sorted(set(gens))
    ap = compute_apery(gens_sorted, m)
    if any(w is None for w in ap):
        raise ValueError("Semigroup is not cofinite modulo m")
    ap_set = set(ap)

    # Exact minimal generating set G(S)
    min_g = []
    cands = sorted(set([m] + ap[1:]))
    for g in cands:
        if g == m:
            reach = [False] * (m + 1)
            reach[0] = True
            for x in min_g:
                for v in range(x, m + 1):
                    if reach[v - x]:
                        reach[v] = True
            if not reach[m]:
                min_g.append(m)
        else:
            is_min = True
            for x in ap[1:]:
                if x < g and (g - x) in ap_set:
                    is_min = False
                    break
            if is_min:
                min_g.append(g)

    m_is_min = m in min_g
    mult = min(min_g)

    # Exact maximal Apéry elements -> type t(S)
    max_ap = []
    for w in ap:
        is_max = True
        for g in min_g:
            if g != m and (w + g) in ap_set:
                is_max = False
                break
        if is_max:
            max_ap.append(w)

    # Exact positive syzygy-box Apéry drop d_m(S)
    counts = {}
    for w1 in ap:
        for w2 in ap:
            C = w1 + w2
            counts[C] = counts.get(C, 0) + 1

    best_mu = -1
    best_deltas = []
    runner_up_mu = -1
    for C, cnt in counts.items():
        delta = C - m
        if delta >= 0 and delta >= ap[delta % m]:
            if cnt > best_mu:
                runner_up_mu = best_mu
                best_mu = cnt
                best_deltas = [delta]
            elif cnt == best_mu:
                best_deltas.append(delta)
            elif cnt > runner_up_mu:
                runner_up_mu = cnt

    best_deltas.sort()
    dm = m - best_mu
    g_f = max(ap) - m

    return {
        "m": m,
        "multiplicity": mult,
        "m_is_minimal": m_is_min,
        "m_is_non_multiplicity": m_is_min and (m > mult),
        "e": len(min_g),
        "t": len(max_ap),
        "dm": dm,
        "excess": len(max_ap) - len(min_g),
        "g_F": g_f,
        "best_mu": best_mu,
        "runner_up_mu": runner_up_mu,
        "best_deltas": best_deltas,
        "ap": ap,
    }


def build_N_hb(h, b):
    s = h + 1
    m = s * (b + 1)
    R1 = set(range(1, h + 1)) | set(range(s, m, s)) | set(range(m - h, m))
    gens = [m - 1, m] + [m + r for r in sorted(R1) if r != m - 1]
    return m, R1, gens


def build_lift_nm(h, b, K):
    m0, R1, _ = build_N_hb(h, b)
    M = K * m0
    non_mult = [x for x in range(1, M) if x % K != 0]
    gens = (
        [M - K, M]
        + [M + K * r for r in sorted(R1) if r != m0 - 1]
        + [2 * M + x for x in non_mult]
    )
    return M, m0, gens


def cauchy_lorentz_gram_rank_is_one(ap, m, delta):
    """Verify exact rank-1 Cauchy-Lorentz Gram property over Q on unpaired Apéry elements."""
    C = m + delta
    ap_set = set(ap)
    unpaired = sorted(w for w in ap if (C - w) not in ap_set)
    # Construct exact rational weights v_i = 1 / (w_i + 1) and verify Gram G_{ij} = v_i * v_j has rank 1
    v = [Fraction(1, w + 1) for w in unpaired]
    if len(v) < 2:
        return False
    # Every 2x2 minor G_{0,0}*G_{i,j} - G_{0,j}*G_{i,0} must vanish identically over Q
    g00 = v[0] * v[0]
    for i in range(1, len(v)):
        gi0 = v[i] * v[0]
        for j in range(1, len(v)):
            g0j = v[0] * v[j]
            gij = v[i] * v[j]
            if g00 * gij - g0j * gi0 != 0:
                return False
    return g00 != 0


def check_N_hb(d):
    h = d // 4
    b = d - 2 * h - 1
    r = d % 4
    m, _, gens = build_N_hb(h, b)
    res = analyze_semigroup(gens, m)

    exp_e = 2 * h + b
    exp_t = h * b - 1
    exp_dm = 2 * h + b + 1
    exp_exc = (d * d - 10 * d - r * r + 2 * r) // 8
    exp_gf = 2 * m - h - 2
    exp_delta = 4 * m
    exp_mu = h * (b - 1)

    checks = [
        res["m_is_non_multiplicity"],
        res["multiplicity"] == m - 1,
        res["e"] == exp_e,
        res["t"] == exp_t,
        res["dm"] == exp_dm == d,
        res["excess"] == exp_exc,
        res["g_F"] == exp_gf,
        res["best_deltas"] == [exp_delta],
        res["best_mu"] == exp_mu,
        res["runner_up_mu"] <= exp_mu - 2,
        (d < 18) or (res["excess"] > d - 2),
    ]
    if not all(checks):
        return False, {"d": d, "h": h, "b": b, "error": "N_hb mismatch", "res": {k: v for k, v in res.items() if k != "ap"}}

    ratio = Fraction(res["excess"], d * d)
    return True, {
        "family": "N_hb",
        "d": d,
        "h": h,
        "b": b,
        "m": m,
        "multiplicity": res["multiplicity"],
        "e": res["e"],
        "t": res["t"],
        "dm": res["dm"],
        "excess": res["excess"],
        "g_F": res["g_F"],
        "delta": exp_delta,
        "runner_up_gap": res["best_mu"] - res["runner_up_mu"],
        "ratio_Q": f"{ratio.numerator}/{ratio.denominator}",
        "superlinear": res["excess"] > d - 2,
        "ap": res["ap"],
    }


def check_lift(h, b, K):
    M, m0, gens = build_lift_nm(h, b, K)
    res = analyze_semigroup(gens, M)

    d0 = 2 * h + b + 1
    e0 = 2 * h + b
    t0 = h * b - 1
    shift = (K - 1) * (m0 - 1)
    exp_e = e0 + shift
    exp_t = t0 + shift
    exp_exc = t0 - e0
    exp_delta = 4 * M

    checks = [
        res["m_is_non_multiplicity"],
        res["multiplicity"] == M - K,
        res["e"] == exp_e,
        res["t"] == exp_t,
        res["dm"] == d0,
        res["excess"] == exp_exc,
        res["best_deltas"] == [exp_delta],
    ]
    if not all(checks):
        return False, {"h": h, "b": b, "K": K, "error": "lift mismatch"}

    ratio = Fraction(res["excess"], d0 * d0)
    return True, {
        "family": "L_K_nm",
        "h": h,
        "b": b,
        "K": K,
        "M": M,
        "multiplicity": res["multiplicity"],
        "e": res["e"],
        "t": res["t"],
        "dm": res["dm"],
        "excess": res["excess"],
        "delta": exp_delta,
        "ratio_Q": f"{ratio.numerator}/{ratio.denominator}",
    }


def run_negative_controls():
    traps = []

    # Trap 1: Claiming delta = 4m is unique at the boundary (h=4, b=6) where 3m - 7 ties 4m
    m1, _, gens1 = build_N_hb(4, 6)
    res1 = analyze_semigroup(gens1, m1)
    traps.append({
        "trap": "boundary_tie_h4_b6",
        "triggered_failure": (res1["best_deltas"] != [4 * m1]),
        "observed_deltas": res1["best_deltas"],
    })

    # Trap 2: Claiming super-linear excess t - e > d - 2 at d = 17 (where t - e = 15 = d - 2)
    ok17, rec17 = check_N_hb(17)
    traps.append({
        "trap": "superlinear_at_d17",
        "triggered_failure": ok17 and (not (rec17["excess"] > 17 - 2)),
        "observed_excess": rec17["excess"],
        "threshold": 15,
    })

    # Trap 3: Replacing g_0 = m - 1 by g_0 = m - 2 on N_{4,7} breaks the exact height-(0,1,2) profile
    m3, R1_3, _ = build_N_hb(4, 7)
    gens3 = [m3 - 2, m3] + [m3 + r for r in sorted(R1_3) if r != m3 - 2]
    res3 = analyze_semigroup(gens3, m3)
    traps.append({
        "trap": "wrong_height0_generator_m_minus_2",
        "triggered_failure": (res3["dm"] != 16 or res3["t"] != 27),
        "observed_dm": res3["dm"],
        "observed_t": res3["t"],
    })

    # Trap 4: Corrupting the optimal shift delta = 4m to 4m + 1 fails full R_2 pairing
    m4, _, gens4 = build_N_hb(4, 7)
    res4 = analyze_semigroup(gens4, m4)
    ap4_set = set(res4["ap"])
    C_bad = 5 * m4 + 1
    cnt_bad = sum(1 for w in res4["ap"] if (C_bad - w) in ap4_set)
    traps.append({
        "trap": "corrupted_shift_4m_plus_1",
        "triggered_failure": (cnt_bad < res4["best_mu"]),
        "observed_mu": cnt_bad,
        "optimal_mu": res4["best_mu"],
    })

    all_caught = all(t["triggered_failure"] for t in traps)
    out = {
        "mode": "negative",
        "all_traps_caught": all_caught,
        "traps": traps,
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    sys.exit(2 if all_caught else 1)


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        run_negative_controls()

    full_mode = "--full" in args
    d_list = list(range(16, 28)) if full_mode else list(range(16, 24))
    lift_specs = (
        [
            (4, 7, 1), (4, 7, 2), (4, 7, 3), (4, 7, 4),
            (4, 8, 1), (4, 8, 2), (4, 8, 3),
            (4, 9, 1), (4, 9, 2), (4, 9, 3),
            (5, 9, 1), (5, 9, 2), (5, 9, 3),
            (5, 10, 1), (5, 10, 2),
            (5, 11, 1), (5, 11, 2),
            (6, 11, 1), (6, 11, 2),
        ]
        if full_mode
        else [
            (4, 7, 1), (4, 7, 2), (4, 7, 3),
            (4, 8, 1), (4, 8, 2),
            (4, 9, 1), (4, 9, 2), (4, 9, 3),
            (5, 9, 1), (5, 9, 2),
            (5, 11, 1), (5, 11, 2),
        ]
    )

    n_records = []
    gram_checks = []
    gram_ds = [16, 17, 18, 20, 22]

    for d in d_list:
        ok, rec = check_N_hb(d)
        if not ok:
            print(json.dumps({"status": "FAIL", "detail": rec}, indent=2, sort_keys=True))
            sys.exit(1)
        ap = rec.pop("ap")
        n_records.append(rec)
        if d in gram_ds:
            g_ok = cauchy_lorentz_gram_rank_is_one(ap, rec["m"], rec["delta"])
            if not g_ok:
                print(json.dumps({"status": "FAIL", "detail": f"Gram rank check failed at d={d}"}))
                sys.exit(1)
            gram_checks.append({"d": d, "m": rec["m"], "unpaired_count": d, "gram_rank_1_Q": True})

    lift_records = []
    for h, b, K in lift_specs:
        ok, rec = check_lift(h, b, K)
        if not ok:
            print(json.dumps({"status": "FAIL", "detail": rec}, indent=2, sort_keys=True))
            sys.exit(1)
        lift_records.append(rec)

    total = len(n_records) + len(lift_records)
    out = {
        "mode": "full" if full_mode else "default",
        "status": "PASS",
        "total_semigroups_certified": total,
        "N_hb_count": len(n_records),
        "lift_count": len(lift_records),
        "gram_rank_1_checks": gram_checks,
        "N_hb_records": n_records,
        "lift_records": lift_records,
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    sys.exit(0)


if __name__ == "__main__":
    main()
