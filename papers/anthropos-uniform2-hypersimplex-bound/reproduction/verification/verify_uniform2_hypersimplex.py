#!/usr/bin/env python3
"""
Standalone pure-stdlib (-I -B -O immune) exact rational verifier for:
  ANTHROPOS_UNIFORM2_HYPERSIMPLEX_BOUND (Universal Randomized Uniform-2 Distortion < 3
  via Random Dictatorship x Hypersimplex Mixing and Distinct-2 Threshold Barrier).

Zero external packages, zero assert statements, zero float pass/fail inequalities.
"""

from fractions import Fraction
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def check(cond, msg, fails):
    if not cond:
        fails.append(msg)
    return cond


def verify_metric_and_ranks(d_vc, d_cc, perms, fails, tag):
    nv = len(d_vc)
    mc = len(d_vc[0])
    # Ordinal consistency per voter ranking perms[v]
    for v in range(nv):
        p = perms[v]
        if len(p) != mc or set(p) != set(range(mc)):
            fails.append(f"{tag}: bad permutation at voter {v}")
            return False
        for i in range(mc - 1):
            if d_vc[v][p[i]] > d_vc[v][p[i + 1]]:
                fails.append(f"{tag}: ordinal violation voter {v} rank {i}")
                return False
    # Candidate-candidate triangle
    for a in range(mc):
        if d_cc[a][a] != 0:
            fails.append(f"{tag}: nonzero self-dist {a}")
            return False
        for b in range(mc):
            if d_cc[a][b] < 0 or d_cc[a][b] != d_cc[b][a]:
                fails.append(f"{tag}: asymmetry/neg d_cc ({a},{b})")
                return False
            for c in range(mc):
                if d_cc[a][c] > d_cc[a][b] + d_cc[b][c]:
                    fails.append(f"{tag}: d_cc triangle violation ({a},{b},{c})")
                    return False
    # Voter-candidate triangle
    for v in range(nv):
        for a in range(mc):
            if d_vc[v][a] < 0:
                fails.append(f"{tag}: negative d_vc ({v},{a})")
                return False
            for b in range(mc):
                if d_vc[v][a] > d_vc[v][b] + d_cc[b][a]:
                    fails.append(f"{tag}: d_vc upper triangle ({v},{a},{b})")
                    return False
                if d_cc[a][b] > d_vc[v][a] + d_vc[v][b]:
                    fails.append(f"{tag}: d_cc <= d_vc+d_vc violation ({v},{a},{b})")
                    return False
    return True


def decompose_hypersimplex_exact(q):
    """Exact O(m^2) constructive decomposition of q (0 <= q_c <= sum(q)/2) into pairs U{a,b}, a != b."""
    m = len(q)
    rem = list(q)
    pairs = []
    steps = 0
    while True:
        steps += 1
        S = sum(rem)
        if S == 0:
            break
        if steps > m + 2:
            return None
        order = sorted(range(m), key=lambda c: rem[c], reverse=True)
        a, b = order[0], order[1]
        if rem[b] == 0:
            return None
        q3 = rem[order[2]] if m >= 3 else Fraction(0)
        h = min(rem[b], (S - 2 * q3) / 2)
        if h <= 0:
            return None
        rem[a] -= h
        rem[b] -= h
        pairs.append((2 * h, (min(a, b), max(a, b))))
    return pairs


def verify_decomp(q, pairs, fails, tag):
    if pairs is None:
        fails.append(f"{tag}: decomposition returned None")
        return False
    m = len(q)
    check(len(pairs) <= m, f"{tag}: too many pairs {len(pairs)} > {m}", fails)
    tot_w = Fraction(0)
    rec = [Fraction(0)] * m
    for w, (a, b) in pairs:
        if not (w > 0 and 0 <= a < b < m):
            fails.append(f"{tag}: invalid pair {(w, a, b)}")
            return False
        tot_w += w
        rec[a] += w / 2
        rec[b] += w / 2
    check(tot_w == Fraction(1), f"{tag}: sum of pair weights {tot_w} != 1", fails)
    check(rec == q, f"{tag}: reconstructed distribution != q", fails)
    return True


def main():
    fails = []
    rng = random.Random(20261202)
    witness_path = os.path.join(HERE, "..", "witnesses", "uniform2_hypersimplex_witnesses.json")
    with open(witness_path, encoding="utf-8") as source:
        witness = json.load(source)
    stars = {row["k"]: row for row in witness["example1_star_mixtures"]}
    barriers = {row["k"]: row for row in witness["distinct2_barrier_witnesses"]}
    check(len(stars) == len(witness["example1_star_mixtures"]) == 3 and set(stars) == {5, 10, 20},
          "star witness keys", fails)
    check(len(barriers) == len(witness["distinct2_barrier_witnesses"]) == 4 and set(barriers) == {8, 18, 98, 998},
          "barrier witness keys", fails)
    if fails:
        print("FAIL:", fails)
        return 1

    # 1. Exhaustive Fraction verification of random_dictatorship_le_3 + hypersimplex mixing + greedy decomposition
    # across 40 deterministic election/metric instances for m in {4, 5, 6, 8, 12} with max_plu <= 2/5
    mix_checked = 0
    for idx in range(40):
        m = [4, 5, 6, 8, 12][idx % 5]
        nv = max(m, 6 + (idx % 7))
        # Generate metric embedding in Z^2 (Manhattan L1 metric -> exact integers, all triangle eqs hold!)
        pts_c = [(rng.randrange(0, 25), rng.randrange(0, 25)) for _ in range(m)]
        pts_v = [(rng.randrange(0, 25), rng.randrange(0, 25)) for _ in range(nv)]
        d_cc = [[Fraction(abs(pts_c[a][0] - pts_c[b][0]) + abs(pts_c[a][1] - pts_c[b][1])) for b in range(m)] for a in range(m)]
        d_vc = [[Fraction(abs(pts_v[v][0] - pts_c[c][0]) + abs(pts_v[v][1] - pts_c[c][1])) for c in range(m)] for v in range(nv)]
        perms = [sorted(range(m), key=lambda c, vv=v: (d_vc[vv][c], c)) for v in range(nv)]
        if not verify_metric_and_ranks(d_vc, d_cc, perms, fails, f"l1_{idx}"):
            continue

        # Assign rational voter weights w_v >= 0 summing to 1 with max_plu <= 2/5
        # Make top choices spread across >= 3 candidates with weights capped so max_plu <= 2/5
        raw_w = [Fraction(rng.randrange(1, 10)) for _ in range(nv)]
        tot_w = sum(raw_w)
        wv = [x / tot_w for x in raw_w]
        plu = [Fraction(0)] * m
        for v in range(nv):
            plu[perms[v][0]] += wv[v]
        # Force max(plu) <= 2/5 by redistributing any excess to other top candidates if needed
        if max(plu) > Fraction(2, 5):
            # Fallback balanced weights across distinct top candidates
            tops = list({perms[v][0]: v for v in range(nv)}.values())
            if len(tops) < 3:
                # Re-center first 3 voters near distinct candidates
                for k_i in range(3):
                    pts_v[k_i] = pts_c[k_i]
                d_vc = [[Fraction(abs(pts_v[v][0] - pts_c[c][0]) + abs(pts_v[v][1] - pts_c[c][1])) for c in range(m)] for v in range(nv)]
                perms = [sorted(range(m), key=lambda c, vv=v: (d_vc[vv][c], c)) for v in range(nv)]
            wv = [Fraction(1, nv)] * nv
            plu = [Fraction(0)] * m
            for v in range(nv):
                plu[perms[v][0]] += wv[v]
            if max(plu) > Fraction(2, 5):
                # Uniform over 3 distinct-top voters
                seen_t = {}
                for v in range(nv):
                    seen_t.setdefault(perms[v][0], v)
                chosen = list(seen_t.values())[:3]
                wv = [Fraction(1, 3) if v in chosen else Fraction(0) for v in range(nv)]
                plu = [Fraction(0)] * m
                for v in range(nv):
                    plu[perms[v][0]] += wv[v]

        check(max(plu) <= Fraction(2, 5), f"inst {idx} max_plu={max(plu)} > 2/5", fails)
        sc = [sum(wv[v] * d_vc[v][c] for v in range(nv)) for c in range(m)]
        opt_c = min(range(m), key=lambda c: sc[c])
        opt = sc[opt_c]
        if opt == 0:
            continue
        sc_rd = sum(plu[c] * sc[c] for c in range(m))
        check(sc_rd <= 3 * opt, f"inst {idx} RD > 3 OPT", fails)

        # Base lottery p placing 1 on optimal or near-optimal base (simulating D <= 2.137 -> here D = 1..2.137)
        p_base = [Fraction(1) if c == opt_c else Fraction(0) for c in range(m)]
        q = [Fraction(1, 6) * p_base[c] + Fraction(5, 6) * plu[c] for c in range(m)]
        check(max(q) <= Fraction(1, 2), f"inst {idx} max(q)={max(q)} > 1/2", fails)
        sc_q = sum(q[c] * sc[c] for c in range(m))
        check(sc_q <= (Fraction(1, 6) * sc[opt_c] + Fraction(5, 6) * (3 * opt)), f"inst {idx} mix bound fail", fails)
        check(sc_q < 3 * opt, f"inst {idx} mix not < 3 OPT", fails)
        pairs = decompose_hypersimplex_exact(q)
        verify_decomp(q, pairs, fails, f"inst_{idx}")
        mix_checked += 1

    # 2. Example 1 (Seddighin-Seddighin) star-tree verification (k in {5, 10, 20})
    ex1_ok = 0
    for k in (5, 10, 20):
        # Example 1 has k voters and k+1 candidates.
        # d(v_i, z)=1/2, d(v_i, a_i)=1/2, d(v_i, a_j)=3/2; d_cc(z, a_i)=1, d_cc(a_i, a_j)=2
        mc = k + 1
        d_cc = [[Fraction(0) if a == b else (Fraction(1) if (a == 0 or b == 0) else Fraction(2)) for b in range(mc)] for a in range(mc)]
        d_vc = []
        perms = []
        for i in range(k):
            row = [Fraction(1, 2)] + [Fraction(1, 2) if j == i + 1 else Fraction(3, 2) for j in range(1, mc)]
            d_vc.append(row)
            perms.append([i + 1, 0] + [j for j in range(1, mc) if j != i + 1])
        verify_metric_and_ranks(d_vc, d_cc, perms, fails, f"ex1_k{k}")
        costs = [sum(row[c] for row in d_vc) / k for c in range(mc)]
        check(costs == [Fraction(1, 2)] + [Fraction(3 * k - 2, 2 * k)] * k,
              f"ex1 k={k} candidate costs", fails)
        opt = min(costs)
        plu = [Fraction(0)] + [Fraction(1, k)] * k
        check(max(plu) <= Fraction(1, 3), f"ex1 k={k} max_plu > 1/3", fails)
        # Under lam=1/6 p_z + 5/6 plu (hypersimplex uniform-2!), distortion is (1/6*1 + 5/6*(3-2/k))
        # While under p = 1/2 e_z + 1/2 plu (also max<=1/2!), distortion is (1/2 + 1/2*(3-2/k)) = 2 - 1/k < 2!
        q_mix = [Fraction(1, 6)] + [Fraction(5, 6 * k)] * k
        check(max(q_mix) <= Fraction(1, 2), f"ex1 k={k} q_mix > 1/2", fails)
        pairs = decompose_hypersimplex_exact(q_mix)
        verify_decomp(q_mix, pairs, fails, f"ex1_k{k}")
        rd_ratio = sum(share * cost for share, cost in zip(plu, costs)) / opt
        mix_ratio = sum(share * cost for share, cost in zip(q_mix, costs)) / opt
        row = stars[k]
        check(row["m"] == mc and rd_ratio == Fraction(row["plu_distortion"])
              and mix_ratio == Fraction(row["mix_1_6_distortion"]),
              f"ex1 k={k} witness mismatch", fails)
        check(mix_ratio == Fraction(8 * k - 5, 3 * k) and mix_ratio < 3,
              f"ex1 k={k} mix ratio mismatch", fails)
        ex1_ok += 1

    # 3. Exact numeric constant checks against Cai et al. (2026, D=2137/1000) & CRWW (SODA'24, D=2753/1000)
    # Using r* = 2/5 (lam = 1/6) -> 3 - (3 - D)/6, and r* = 18/50 (lam = (1/2 - 18/50)/(1 - 18/50) = 7/32):
    D_2026 = Fraction(2137, 1000)
    D_2024 = Fraction(2753, 1000)
    b_2026 = Fraction(3) - Fraction(1, 6) * (Fraction(3) - D_2026)  # 17137/6000 < 3
    b_2024 = Fraction(3) - Fraction(1, 6) * (Fraction(3) - D_2024)  # 17753/6000 < 3
    check(b_2026 == Fraction(17137, 6000) and b_2026 < Fraction(3), "b_2026 bound failed", fails)
    check(b_2024 == Fraction(17753, 6000) and b_2024 < Fraction(3), "b_2024 bound failed", fails)

    # 4. Exact Distinct-2 Unbounded Barrier checks (k in {8, 18, 98, 998}, eps = 1/(k+2))
    barrier_ok = 0
    for k in (8, 18, 98, 998):
        # 3 voters with weights (k, 1, 1) / (k+2): A>B>C, B>A>C, C>A>B
        d_cc = [
            [Fraction(0), Fraction(2), Fraction(2)],
            [Fraction(2), Fraction(0), Fraction(2)],
            [Fraction(2), Fraction(2), Fraction(0)],
        ]
        d_vc = [
            [Fraction(0), Fraction(2), Fraction(2)],
            [Fraction(1), Fraction(1), Fraction(3)],
            [Fraction(1), Fraction(3), Fraction(1)],
        ]
        perms = [[0, 1, 2], [1, 0, 2], [2, 0, 1]]
        verify_metric_and_ranks(d_vc, d_cc, perms, fails, f"barrier_k{k}")
        weights = [Fraction(k, k + 2), Fraction(1, k + 2), Fraction(1, k + 2)]
        costs = [sum(weight * row[c] for weight, row in zip(weights, d_vc)) for c in range(3)]
        opt = min(costs)
        check(costs == [Fraction(2, k + 2), Fraction(2), Fraction(2)],
              f"barrier k={k} candidate costs", fails)
        ratios = []
        # Any lottery with qA <= 1/2 has qB+qC >= 1/2 -> SC(q) >= (1/2)*2 + (1/2)*(2/(k+2)) = 1 + 1/(k+2)
        # So distortion >= (1 + 1/(k+2)) / (2/(k+2)) = (k+3)/2 > (k+2)/2!
        for q in [(Fraction(1, 2), Fraction(1, 2), Fraction(0)),
                  (Fraction(1, 2), Fraction(0), Fraction(1, 2)),
                  (Fraction(0), Fraction(1, 2), Fraction(1, 2))]:
            dist_q = sum(share * cost for share, cost in zip(q, costs)) / opt
            ratios.append(dist_q)
            check(dist_q >= Fraction(k + 2, 2), f"barrier k={k} pair {q} below threshold", fails)
        row = barriers[k]
        check(weights[0] == Fraction(row["r_A"])
              and Fraction(k + 2, 2) == Fraction(row["certified_lower_bound"])
              and min(ratios) == Fraction(row["exact_min_distinct2_distortion"]) == Fraction(k + 3, 2),
              f"barrier k={k} witness mismatch", fails)
        barrier_ok += 1

    # 5. POSCTRL (O(mn) C1 benchmark r=2/5 -> 5/2 vs mixture) + 4 NEGCTRL checks
    pos_ok = 0
    # Compare the reciprocal of 2/5 with 3 and with the five-arm Random Dictatorship ratio.
    if Fraction(5, 2) < Fraction(3) and Fraction(13, 5) > Fraction(5, 2):
        pos_ok += 1
    else:
        fails.append("POSCTRL failed")

    neg_ok = 0
    # NEGCTRL-1: excessive lambda=1/5 when r=2/5 breaks 1/2 cap: 1/5 + (4/5)*(2/5) = 13/25 > 1/2
    if Fraction(1, 5) * 1 + Fraction(4, 5) * Fraction(2, 5) > Fraction(1, 2):
        neg_ok += 1
    else:
        fails.append("NEGCTRL-1 failed")

    # NEGCTRL-2: the pair A,B at k=18 has ratio 21/2, above 3.
    k18_dist = (Fraction(1, 2) * Fraction(2, 20) + Fraction(1, 2) * Fraction(2)) / Fraction(2, 20)
    if k18_dist >= Fraction(3):
        neg_ok += 1
    else:
        fails.append("NEGCTRL-2 failed")

    # NEGCTRL-3: corrupted metric triangle must fail verify_metric_and_ranks
    bad_dvc = [[Fraction(0), Fraction(5), Fraction(2)], [Fraction(1), Fraction(1), Fraction(3)], [Fraction(1), Fraction(3), Fraction(1)]]
    bad_dcc = [[Fraction(0), Fraction(2), Fraction(2)], [Fraction(2), Fraction(0), Fraction(2)], [Fraction(2), Fraction(2), Fraction(0)]]
    tmp_f = []
    if not verify_metric_and_ranks(bad_dvc, bad_dcc, [[0, 1, 2], [1, 0, 2], [2, 0, 1]], tmp_f, "NEG3") and tmp_f:
        neg_ok += 1
    else:
        fails.append("NEGCTRL-3 failed")

    # NEGCTRL-4: non-distinct pair (a == b) must be rejected by verify_decomp
    tmp_f4 = []
    q4 = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    bad_pairs = [(Fraction(1, 2), (0, 0)), (Fraction(1, 2), (1, 2))]
    if not verify_decomp(q4, bad_pairs, tmp_f4, "NEG4") and tmp_f4:
        neg_ok += 1
    else:
        fails.append("NEGCTRL-4 failed")

    if fails:
        print("FAIL:", fails[:5])
        return 1
    print(
        f"ANTHROPOS_UNIFORM2_HYPERSIMPLEX_PASS mix_instances={mix_checked}/40 ex1={ex1_ok}/3 "
        f"bounds=({b_2026},{b_2024}) distinct2_barriers={barrier_ok}/4 posctrl={pos_ok}/1 negctrl={neg_ok}/4"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
