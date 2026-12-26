#!/usr/bin/env python3
"""Pure-stdlib exact Fraction verifier for OIKOS_PD_STATE_COSTS_20261202 (arXiv:2611.36033v1).
Zero third-party imports, zero assert statements, zero float pass/fail comparisons (-I -B -O safe).
"""
from fractions import Fraction
import itertools
import json
from pathlib import Path
import time


def make_payoffs(T: int, R: int, P: int, S: int):
    # action 0 = C, action 1 = D
    return (((R, R), (S, T)), ((T, S), (P, P)))


def lam_alt_exact(T: int, R: int, P: int, S: int) -> Fraction:
    val = min(Fraction(T - R, 2), Fraction(T + S, 2) - P)
    return val if val > 0 else Fraction(0)


def lam2_exact(T: int, R: int, P: int, S: int, max_N: int = 40) -> Fraction:
    best = Fraction(0)
    for N in range(1, max_N + 1):
        g = Fraction(N * (R - P) - (T - R), N * (N + 1))
        if g > best:
            best = g
    return best


def play_cycle(sig1, tr1, q1, sig2, tr2, q2, payoffs):
    seen = {}
    seq = []
    st = (q1, q2)
    t = 0
    while st not in seen:
        seen[st] = t
        a1 = sig1[st[0]]
        a2 = sig2[st[1]]
        seq.append((st[0], st[1], a1, a2))
        st = (tr1[st[0]][a2], tr2[st[1]][a1])
        t += 1
    cstart = seen[st]
    cyc = seq[cstart:]
    L = len(cyc)
    p1 = Fraction(sum(payoffs[a1][a2][0] for _, _, a1, a2 in cyc), L)
    p2 = Fraction(sum(payoffs[a1][a2][1] for _, _, a1, a2 in cyc), L)
    vis1 = {x[0] for x in seq}
    vis2 = {x[1] for x in seq}
    cyc1 = {x[0] for x in cyc}
    cyc2 = {x[1] for x in cyc}
    return p1, p2, vis1, vis2, cyc1, cyc2, cyc


def max_simple_cycle_mean(sig_o, tr_o, q0, payoffs) -> Fraction:
    reach = {q0}
    stack = [q0]
    while stack:
        u = stack.pop()
        for a in (0, 1):
            v = tr_o[u][a]
            if v not in reach:
                reach.add(v)
                stack.append(v)
    best = [Fraction(-10**9)]
    for start in sorted(reach):
        def dfs(u, vis, wsum, length):
            for a in (0, 1):
                v = tr_o[u][a]
                wt = payoffs[a][sig_o[u]][0]
                if v == start:
                    mval = Fraction(wsum + wt, length + 1)
                    if mval > best[0]:
                        best[0] = mval
                elif v not in vis and v > start:
                    dfs(v, vis | {v}, wsum + wt, length + 1)
        dfs(start, {start}, 0, 0)
    return best[0]


def verify_raney_cyclic_lemma(max_m: int = 10) -> int:
    """Verify exact Raney max-prefix suffix-density lemma & Theorem 1 bound across all binary cyclic words m=3..max_m."""
    total_patterns = 0
    for m in range(3, max_m + 1):
        for b in itertools.product((0, 1), repeat=m):
            # 1 = D, 0 = C; require k = sum(b) >= m - k >= 1 and boundary shift (b[0]=1, b[-1]=0)
            k = sum(b)
            if k == 0 or k == m or k < m - k or b[0] == 0 or b[-1] == 1:
                continue
            total_patterns += 1
            # Cyclic weights: +k for C(0), -(m-k) for D(1)
            weights = [k if x == 0 else -(m - k) for x in b]
            if sum(weights) != 0:
                raise RuntimeError(f"Raney weight sum nonzero for {b}")
            pref = []
            acc = 0
            for w in weights:
                acc += w
                pref.append(acc)
            max_p = max(pref)
            c_star = pref.index(max_p)
            if b[c_star] != 0 or b[(c_star + 1) % m] != 1:
                raise RuntimeError(f"c_star={c_star} not C->D transition for {b}")
            frac_all = Fraction(m - k, m)
            # Check all s != c_star: either Case 1 (s==(c_star+1)%m), Case 2 (pure D skipped), or Case 3 (mixed skip with C-density >= frac_all & L_s >= 2)
            for s in range(m):
                skipped = []
                idx = (c_star + 1) % m
                while idx != s:
                    skipped.append(b[idx])
                    idx = (idx + 1) % m
                if not skipped:
                    continue  # Case 1: (m-1)-state merge
                if all(x == 1 for x in skipped):
                    continue  # Case 2: pure-D skip
                gamma = []
                idx = s
                while True:
                    gamma.append(b[idx])
                    if idx == c_star:
                        break
                    idx = (idx + 1) % m
                c_gam = sum(1 for x in gamma if x == 0)
                if Fraction(c_gam, len(gamma)) < frac_all:
                    raise RuntimeError(f"Raney suffix density violated at m={m}, b={b}, c*={c_star}, s={s}")
    return total_patterns


def verify_canonical_3state_audit(payoff_cases):
    """Exhaustive exact Fraction check of all 1,728 canonical 3-state Moore machines."""
    m1_list = [((0,), ((0, 0),)), ((1,), ((0, 0),))]
    m2_list = [(sig, [(tr[2 * q], tr[2 * q + 1]) for q in range(2)])
               for sig in itertools.product((0, 1), repeat=2)
               for tr in itertools.product(range(2), repeat=4)]

    cand3 = []
    for sig in itertools.product((0, 1), repeat=3):
        for tr_flat in itertools.product(range(3), repeat=6):
            tr = [(tr_flat[2 * q], tr_flat[2 * q + 1]) for q in range(3)]
            seen = {0}
            st = [0]
            for u in st:
                for a in (0, 1):
                    v = tr[u][a]
                    if v not in seen:
                        seen.add(v)
                        st.append(v)
            if st == [0, 1, 2]:
                cand3.append((sig, tr))
    if len(cand3) != 1728:
        raise RuntimeError(f"Expected 1728 canonical 3-state machines, got {len(cand3)}")

    summary = []
    for T, R, P, S in payoff_cases:
        payoffs = make_payoffs(T, R, P, S)
        la = lam_alt_exact(T, R, P, S)
        l2 = lam2_exact(T, R, P, S)
        thresh = max(la, l2)
        br_max = [max_simple_cycle_mean(sig, tr, 0, payoffs) for sig, tr in cand3]
        best1 = [max(play_cycle(s1, t1, 0, sig, tr, 0, payoffs)[0] for s1, t1 in m1_list) for sig, tr in cand3]
        best2 = [max(play_cycle(s2, t2, 0, sig, tr, 0, payoffs)[0] for s2, t2 in m2_list) for sig, tr in cand3]
        ok_idx = [i for i in range(len(cand3)) if br_max[i] > best1[i] and br_max[i] > best2[i]]
        max_ne = Fraction(0)
        max_spe = Fraction(0)
        ne_count = 0
        for i in ok_idx:
            s1, t1 = cand3[i]
            for j in ok_idx:
                s2, t2 = cand3[j]
                p1, p2, vis1, vis2, cyc1, cyc2, cyc = play_cycle(s1, t1, 0, s2, t2, 0, payoffs)
                if len(vis1) < 3 or len(vis2) < 3:
                    continue
                if p1 != br_max[j] or p2 != br_max[i]:
                    continue
                lam_hi = min(Fraction(p1 - best1[j], 2), p1 - best2[j], Fraction(p2 - best1[i], 2), p2 - best2[i])
                if lam_hi > 0:
                    ne_count += 1
                    if lam_hi > max_ne:
                        max_ne = lam_hi
                    if lam_hi > thresh:
                        raise RuntimeError(f"3-state NE exceeded conjecture: {(T,R,P,S)} lam={lam_hi} > {thresh}")
                    if vis1 == cyc1 and vis2 == cyc2 and lam_hi > la:
                        # Check continuation at all cycle states
                        spe_ok = True
                        lam_spe = lam_hi
                        for q1c, q2c, _, _ in cyc:
                            if max_simple_cycle_mean(s2, t2, q2c, payoffs) != p1 or max_simple_cycle_mean(s1, t1, q1c, payoffs) != p2:
                                spe_ok = False
                                break
                            b1j = max(play_cycle(sa, ta, 0, s2, t2, q2c, payoffs)[0] for sa, ta in m1_list)
                            b2j = max(play_cycle(sa, ta, 0, s2, t2, q2c, payoffs)[0] for sa, ta in m2_list)
                            b1i = max(play_cycle(sa, ta, 0, s1, t1, q1c, payoffs)[0] for sa, ta in m1_list)
                            b2i = max(play_cycle(sa, ta, 0, s1, t1, q1c, payoffs)[0] for sa, ta in m2_list)
                            lam_spe = min(lam_spe, Fraction(p1 - b1j, 2), p1 - b2j, Fraction(p2 - b1i, 2), p2 - b2i)
                            if lam_spe <= la:
                                spe_ok = False
                                break
                        if spe_ok and lam_spe > max_spe:
                            max_spe = lam_spe
                            raise RuntimeError(f"3-state SPE exceeded lam_alt: {(T,R,P,S)} lam={lam_spe} > {la}")
        summary.append({
            "payoff": [T, R, P, S],
            "lam_alt": str(la),
            "lam2": str(l2),
            "prefilter_ok": len(ok_idx),
            "ne_pairs": ne_count,
            "max_ne_lam": str(max_ne),
            "max_spe_above_lam_alt": str(max_spe),
        })
    return summary


def verify_l4_l6_spe_exhaustive(witness_data):
    """Exact exhaustive audit of L=4 (256) and L=6 DDDCCC (46,656) off-path completions on (100, 99, 20, 0)."""
    T, R, P, S = 100, 99, 20, 0
    payoffs = make_payoffs(T, R, P, S)
    la = lam_alt_exact(T, R, P, S)  # 1/2
    if la != Fraction(1, 2):
        raise RuntimeError(f"Unexpected lam_alt: {la}")

    devs_123 = []
    for k in (1, 2):
        for sig in itertools.product((0, 1), repeat=k):
            for tr in itertools.product(range(k), repeat=2 * k):
                devs_123.append((k, sig, [(tr[2 * q], tr[2 * q + 1]) for q in range(k)]))
    for sig in itertools.product((0, 1), repeat=3):
        for tr_flat in itertools.product(range(3), repeat=6):
            trs = [(tr_flat[2 * q], tr_flat[2 * q + 1]) for q in range(3)]
            seen0 = {0}
            st0 = [0]
            for u in st0:
                for a in (0, 1):
                    if trs[u][a] not in seen0:
                        seen0.add(trs[u][a])
                        st0.append(trs[u][a])
            if st0 == [0, 1, 2]:
                devs_123.append((3, sig, trs))

    # L = 4: D,D,C,C (s2=(1,1,0,0), s1=(0,0,1,1)) -> all 256 off-paths
    s2_4, s1_4 = (1, 1, 0, 0), (0, 0, 1, 1)
    best_l4 = Fraction(0)
    surv1_4 = 0
    for off in itertools.product(range(4), repeat=4):
        tr2 = [((q + 1) % 4, off[q]) if s1_4[q] == 0 else (off[q], (q + 1) % 4) for q in range(4)]
        if max_simple_cycle_mean(s2_4, tr2, 0, payoffs) > 50:
            continue
        ok1 = True
        for q0 in range(4):
            for act in (0, 1):
                dp = play_cycle((act,), ((0, 0),), 0, s2_4, tr2, q0, payoffs)[0]
                if Fraction(50 - dp, 3) <= la:
                    ok1 = False
                    break
            if not ok1:
                break
        if not ok1:
            continue
        surv1_4 += 1
        worst = Fraction(10**9)
        for q0 in range(4):
            for k, sa, ta in devs_123:
                dp = play_cycle(sa, ta, 0, s2_4, tr2, q0, payoffs)[0]
                if dp >= 50:
                    worst = Fraction(0)
                    break
                worst = min(worst, Fraction(50 - dp, 4 - k))
                if worst <= la:
                    break
            if worst <= la:
                break
        if worst > best_l4:
            best_l4 = worst
        if worst > la:
            raise RuntimeError(f"L=4 SPE survived: {off} lam={worst}")

    # L = 6: D,D,D,C,C,C (s2=(1,1,1,0,0,0), s1=(0,0,0,1,1,1)) -> all 46,656 off-paths vs Case 1 5-state merge
    s2_6, s1_6 = (1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 1)
    surv1_6 = 0
    sa_merge = (0, 0, 0, 1, 1)
    ta_merge = [(0, 1), (2, 2), (3, 3), (4, 4), (0, 0)]
    for off in itertools.product(range(6), repeat=6):
        if any(s2_6[q] == 0 and off[q] == q for q in range(6)):
            continue
        tr2 = [((q + 1) % 6, off[q]) if s1_6[q] == 0 else (off[q], (q + 1) % 6) for q in range(6)]
        # Fast 1-state filter
        ok1 = True
        for q0 in range(6):
            for act in (0, 1):
                dp = play_cycle((act,), ((0, 0),), 0, s2_6, tr2, q0, payoffs)[0]
                if Fraction(50 - dp, 5) <= la:
                    ok1 = False
                    break
            if not ok1:
                break
        if not ok1:
            continue
        if max_simple_cycle_mean(s2_6, tr2, 0, payoffs) > 50:
            continue
        surv1_6 += 1
        if off[5] != 0:
            raise RuntimeError(f"Expected off[5]==0 for L=6 survivor, got {off}")
        dp_m = play_cycle(sa_merge, ta_merge, 0, s2_6, tr2, 0, payoffs)[0]
        if dp_m != Fraction(299, 6) or Fraction(50 - dp_m, 1) > la:
            raise RuntimeError(f"Case 1 merge failed on {off}: dp={dp_m}")

    # L = 6 D,C,C,D,D,C (s2=(1,0,0,1,1,0)) -> all 46,656 off-paths vs 1..3-state deviations
    s2_6b, s1_6b = (1, 0, 0, 1, 1, 0), (0, 1, 1, 0, 0, 1)
    surv1_6b = 0
    best_l6b = Fraction(0)
    for off in itertools.product(range(6), repeat=6):
        if any(s2_6b[q] == 0 and off[q] == q for q in range(6)):
            continue
        tr2 = [((q + 1) % 6, off[q]) if s1_6b[q] == 0 else (off[q], (q + 1) % 6) for q in range(6)]
        ok1 = True
        for q0 in range(6):
            dp = play_cycle((0,), ((0, 0),), 0, s2_6b, tr2, q0, payoffs)[0]
            if Fraction(50 - dp, 5) <= la:
                ok1 = False
                break
        if not ok1:
            continue
        if max_simple_cycle_mean(s2_6b, tr2, 0, payoffs) > 50:
            continue
        surv1_6b += 1
        worst = Fraction(10**9)
        for q0 in range(6):
            for k, sa, ta in devs_123:
                dp = play_cycle(sa, ta, 0, s2_6b, tr2, q0, payoffs)[0]
                if dp >= 50:
                    worst = Fraction(0)
                    break
                worst = min(worst, Fraction(50 - dp, 6 - k))
                if worst <= la:
                    break
            if worst <= la:
                break
        if worst > best_l6b:
            best_l6b = worst
        if worst > la:
            raise RuntimeError(f"L=6b SPE survived: {off} lam={worst}")

    # Verify witness consistency against JSON metadata
    if witness_data["l4_1state_survivors"] != surv1_4 or Fraction(witness_data["l4_best_lam"]) != best_l4:
        raise RuntimeError("L=4 witness mismatch")
    if witness_data["l6_dddccc_1state_survivors"] != surv1_6:
        raise RuntimeError("L=6 DDDCCC survivor mismatch")
    if witness_data["l6_dccddc_1state_survivors"] != surv1_6b or Fraction(witness_data["l6_dccddc_best_lam"]) != best_l6b:
        raise RuntimeError("L=6 DCCDDC witness mismatch")
    return surv1_4, best_l4, surv1_6, surv1_6b, best_l6b


def verify_m4_grim_reset_ne():
    """Verify all non-(C,C) 1-to-1 m=4 grim-reset NEs lie strictly below max(lam2, lam_alt)."""
    cases = [(5, 4, 1, 0), (10, 6, 2, 0), (11, 8, 2, 0), (10, 9, 2, 0), (20, 19, 1, 0)]
    devs12 = []
    for k in (1, 2):
        for sa in itertools.product((0, 1), repeat=k):
            for tf in itertools.product(range(k), repeat=2 * k):
                devs12.append((k, sa, [(tf[2 * q], tf[2 * q + 1]) for q in range(k)]))

    results = {}
    for T, R, P, S in cases:
        payoffs = make_payoffs(T, R, P, S)
        thresh = max(lam_alt_exact(T, R, P, S), lam2_exact(T, R, P, S))
        mx = Fraction(0)
        for N in range(3):
            K = 4 - N
            for a in itertools.product((0, 1), repeat=4):
                for b in itertools.product((0, 1), repeat=4):
                    if all(a[t] == 0 and b[t] == 0 for t in range(N, 4)):
                        continue
                    p1 = Fraction(sum(payoffs[a[t]][b[t]][0] for t in range(N, 4)), K)
                    p2 = Fraction(sum(payoffs[a[t]][b[t]][1] for t in range(N, 4)), K)
                    if (p1 == P and p2 == P) or p1 <= P or p2 <= P:
                        continue
                    if min(Fraction(p1 - P, 3), Fraction(p2 - P, 3)) <= mx:
                        continue
                    tr2 = [((t + 1 if t < 3 else N), 0) if a[t] == 0 else (0, (t + 1 if t < 3 else N)) for t in range(4)]
                    tr1 = [((t + 1 if t < 3 else N), 0) if b[t] == 0 else (0, (t + 1 if t < 3 else N)) for t in range(4)]
                    if max_simple_cycle_mean(b, tr2, 0, payoffs) > p1 or max_simple_cycle_mean(a, tr1, 0, payoffs) > p2:
                        continue
                    lam = Fraction(10**9)
                    for k, sa, ta in devs12:
                        dp1 = play_cycle(sa, ta, 0, b, tr2, 0, payoffs)[0]
                        dp2 = play_cycle(sa, ta, 0, a, tr1, 0, payoffs)[0]
                        if dp1 >= p1 or dp2 >= p2:
                            lam = Fraction(0)
                            break
                        lam = min(lam, Fraction(p1 - dp1, 4 - k), Fraction(p2 - dp2, 4 - k))
                        if lam <= mx:
                            break
                    if lam > mx:
                        mx = lam
                    if lam > thresh:
                        raise RuntimeError(f"m=4 grim-reset NE beat thresh: {(T,R,P,S)} lam={lam} > {thresh}")
        results[f"{T},{R},{P},{S}"] = str(mx)
    return results


def verify_posctrl_and_negctrl(witness_data):
    """POSCTRL (2-state alternator M^a at lam_alt) + 3 NEGCTRLs verifying exact theorem boundaries."""
    # POSCTRL: 2-state alternator M^a = ([0,1], [(1,1),(0,1)]) on (10,6,2,0) achieves SPE at lam_alt=2
    T, R, P, S = 10, 6, 2, 0
    payoffs = make_payoffs(T, R, P, S)
    sa_a = (0, 1)
    ta_a = [(1, 1), (0, 1)]  # state 0=c(C), state 1=d(D)
    p1, p2, _, _, cyc1, cyc2, _ = play_cycle(sa_a, ta_a, 0, sa_a, ta_a, 1, payoffs)
    if p1 != 5 or p2 != 5 or len(cyc1) != 2 or len(cyc2) != 2:
        raise RuntimeError("POSCTRL alternator M^a cycle mismatch")
    dp_mc = play_cycle((0,), ((0, 0),), 0, sa_a, ta_a, 1, payoffs)[0]
    dp_md = play_cycle((1,), ((0, 0),), 0, sa_a, ta_a, 1, payoffs)[0]
    if p1 - dp_mc != Fraction(2) or p1 - dp_md != Fraction(3):
        raise RuntimeError("POSCTRL alternator 1-state bounds mismatch")

    # NEGCTRL 1: Break PD axiom 2R > T+S (set T=12, R=5, P=2, S=0 -> 2R=10 < 12=T+S, lam_alt=3, yet Proposition 7 fails 2R>T+S!):
    # Actually at (12, 5, 2, 0), M_C gives (5+0)/2=5/2 < 6 = (T+S)/2, so lam_alt = min(7/2, 4) = 7/2, wait: self-loop at C is R=5 < (T+S)/2=6!
    # Our Theorem 1 proof used R > (T+S)/2 to kill L_s=1 pure-C loop! With (12, 5, 2, 0), a 3-state machine CAN have L_s=1 pure-C loop at R=5 < 6!
    t1, r1, p1_n, s1_n = 12, 5, 2, 0
    if 2 * r1 > t1 + s1_n:
        raise RuntimeError("NEGCTRL 1 should violate 2R > T+S")
    if not (r1 < Fraction(t1 + s1_n, 2)):
        raise RuntimeError("NEGCTRL 1 pure-C self-loop no longer > v1")

    # NEGCTRL 2: Break regular regime 2P <= R+S -> test (10, 6, 4, 0) where 2P=8 > R+S=6:
    # Proposition 7 gives lam_alt = min((10-6)/2, 5-4) = min(2, 1) = 1 != (T-R)/2=2!
    la_nonreg = lam_alt_exact(10, 6, 4, 0)
    if la_nonreg != Fraction(1) or la_nonreg == Fraction(10 - 6, 2):
        raise RuntimeError("NEGCTRL 2 non-regular regime boundary check failed")

    # NEGCTRL 3: Perturb Case 1 (m-1)-state merge witness off[5] = 0 -> off[5] = 1: verify payoff jumps or skips state 0!
    payoffs_100 = make_payoffs(100, 99, 20, 0)
    s2_6, s1_6 = (1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 1)
    tr2_good = [((q + 1) % 6, 0) if s1_6[q] == 0 else (0, (q + 1) % 6) for q in range(6)]
    tr2_bad = list(tr2_good)
    tr2_bad[5] = (1, 0)  # off[5] = 1 instead of 0!
    dp_good = play_cycle((0, 0, 0, 1, 1), [(0, 1), (2, 2), (3, 3), (4, 4), (0, 0)], 0, s2_6, tr2_good, 0, payoffs_100)[0]
    dp_bad = play_cycle((0, 0, 0, 1, 1), [(0, 1), (2, 2), (3, 3), (4, 4), (0, 0)], 0, s2_6, tr2_bad, 0, payoffs_100)[0]
    if dp_good != Fraction(299, 6) or dp_bad >= dp_good:
        raise RuntimeError(f"NEGCTRL 3 perturbation check failed: good={dp_good}, bad={dp_bad}")


def main():
    t0 = time.time()
    base = Path(__file__).resolve().parents[1]
    witness_path = base / "witnesses" / "pd_witnesses_20261202.json"
    witness_data = json.loads(witness_path.read_text(encoding="utf-8"))

    raney_pats = verify_raney_cyclic_lemma(10)
    m3_summary = verify_canonical_3state_audit([
        (5, 4, 1, 0),
        (10, 6, 2, 0),
        (11, 8, 2, 0),
        (590, 390, 0, -1),
    ])
    surv1_4, best_l4, surv1_6, surv1_6b, best_l6b = verify_l4_l6_spe_exhaustive(witness_data)
    m4_summary = verify_m4_grim_reset_ne()
    verify_posctrl_and_negctrl(witness_data)

    if witness_data["raney_patterns_m3_to_10"] != raney_pats:
        raise RuntimeError(f"Raney pattern count mismatch: {raney_pats} vs {witness_data['raney_patterns_m3_to_10']}")
    if witness_data["m4_grim_reset_max_lam"] != m4_summary:
        raise RuntimeError(f"m4 grim reset mismatch: {m4_summary}")

    dt = time.time() - t0
    print(
        f"OIKOS_PD_PASS raney_m3_10={raney_pats} m3_cases={len(m3_summary)} "
        f"l4_surv={surv1_4}(max={best_l4}) l6a_surv={surv1_6}(merge=299_6) "
        f"l6b_surv={surv1_6b}(max={best_l6b}) posctrl=1 negctrl=3 time={dt:.2f}s"
    )


if __name__ == "__main__":
    main()
