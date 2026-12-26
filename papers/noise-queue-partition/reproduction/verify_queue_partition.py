"""Exact rational verifier for contiguous partitions of a linear noise queue.

Checks all algebraic identities, exact bounds, counterexamples, exhaustive
integer-composition sweeps, and structural negative controls using only the
Python standard library (integers and fractions.Fraction). Read-and-print only.
"""

from fractions import Fraction
import sys


def s12_block(b):
    """Twelve times the within-block SSE on b consecutive unit-spaced points."""
    return b * (b * b - 1)


def s12_partition(sizes):
    """Twelve times total within-block SSE for a sequence of block sizes."""
    total = 0
    for b in sizes:
        total += s12_block(b)
    return total


def ratio_sse(sizes):
    """Exact normalized SSE ratio R(sizes) = S_12(sizes) / (f * (f^2 - 1))."""
    f = sum(sizes)
    return Fraction(s12_partition(sizes), f * (f * f - 1))


def ratio_linf(sizes):
    """Exact normalized max-gap ratio on a unit-spaced linear schedule."""
    f = sum(sizes)
    return Fraction(max(sizes) - 1, f - 1)


def balanced_sizes(f, n):
    """Return the unique balanced partition (descending) of f into n blocks."""
    q, r = divmod(f, n)
    return [q + 1] * r + [q] * (n - r)


def tail_sizes(f, n):
    """Return the tail-dumping partition placing the whole remainder last."""
    q, r = divmod(f, n)
    return [q] * (n - 1) + [q + r]


def s12_closed_form(f, n):
    """Closed-form S_12 for the balanced partition of f into n blocks."""
    q, r = divmod(f, n)
    return n * q * (q * q - 1) + 3 * r * q * (q + 1)


def disc_closed_form(f, n):
    """Closed-form discriminant D(f, n) = n^2 * S_12,opt(f, n) - f(f^2 - 1)."""
    q, r = divmod(f, n)
    return q * n * (3 * r * (n - r) - (n * n - 1)) - r * (r * r - 1)


def sse_arbitrary(vals, sizes):
    """Exact within-block SSE for arbitrary values partitioned contiguously."""
    total = Fraction(0)
    idx = 0
    for b in sizes:
        blk = vals[idx:idx + b]
        idx += b
        mean = Fraction(sum(blk), b)
        for v in blk:
            d = Fraction(v) - mean
            total += d * d
    return total


def max_gap_arbitrary(vals, sizes):
    """Exact maximum within-block span for contiguous blocks of sorted values."""
    best = 0
    idx = 0
    for b in sizes:
        blk = vals[idx:idx + b]
        idx += b
        gap = blk[-1] - blk[0]
        if gap > best:
            best = gap
    return best


def all_compositions_dp(f, n):
    """Find minimum S_12, uniqueness (up to sorting), min max-size, and count.

    Uses exact bottom-up dynamic programming over (blocks_used, total_size).
    Because S_12 is additive over blocks, we track the exact count of ordered
    compositions achieving each minimum by summing over last-block choices.
    """
    inf = f * f * f + 1
    # dp[k][s] = (min_s12, min_max_b, count_compositions, opt_sorted_tuples)
    dp = [[None] * (f + 1) for _ in range(n + 1)]
    dp[0][0] = (0, 0, 1, frozenset([()]))
    for k in range(1, n + 1):
        for s in range(k, f + 1):
            best_s12 = inf
            best_max = f + 1
            total_comp = 0
            opt_multisets = set()
            for b in range(1, s - (k - 1) + 1):
                prev = dp[k - 1][s - b]
                if prev is None:
                    continue
                p_s12, p_max, p_cnt, p_sets = prev
                total_comp += p_cnt
                cand_s12 = p_s12 + s12_block(b)
                if cand_s12 < best_s12:
                    best_s12 = cand_s12
                    opt_multisets = set()
                    for t in p_sets:
                        opt_multisets.add(tuple(sorted(t + (b,), reverse=True)))
                elif cand_s12 == best_s12:
                    for t in p_sets:
                        opt_multisets.add(tuple(sorted(t + (b,), reverse=True)))
                cand_max = b if b > p_max else p_max
                if cand_max < best_max:
                    best_max = cand_max
            dp[k][s] = (best_s12, best_max, total_comp, frozenset(opt_multisets))
    return dp[n][f]


def record(results, name, ok, detail=""):
    results.append((name, bool(ok), detail))


def run_checks(mutate=0):
    results = []

    # 1. Even-division baseline cases
    even_cases = 0
    for f in (8, 12, 16, 24):
        for n in (2, 4):
            q = f // n
            bal = balanced_sizes(f, n)
            r_dir = ratio_sse(bal)
            r_frm = Fraction(q * q - 1, f * f - 1)
            ok = (r_dir == r_frm) and (r_dir < Fraction(1, n * n))
            even_cases += 1 if ok else 0
    record(results, "even_baseline_8", even_cases == 8, f"{even_cases}/8")

    # 2. Robin-Hood transfer identity over all valid pairs (bj, bi) with 1 <= bj <= bi - 2 <= 33
    rh_pairs = 0
    rh_ok = 0
    for bi in range(3, 36):
        for bj in range(1, bi - 1):
            lhs = (s12_block(bi) + s12_block(bj)) - (s12_block(bi - 1) + s12_block(bj + 1))
            rhs = 3 * (bi - bj - 1) * (bi + bj)
            if mutate == 1 and bi == 5 and bj == 3:
                rhs = rhs + 1
            rh_pairs += 1
            if lhs == rhs and lhs > 0:
                rh_ok += 1
    record(results, "robin_hood_pairs", rh_ok == rh_pairs and rh_pairs == 561, f"{rh_ok}/{rh_pairs}")

    # 3. Closed-form SSE, discrete excess, and sharp 1/n^2 boundary for n in [2,12], f in [n,80]
    total_pairs = 0
    n2_odd_eq = 0
    n2_even_lt = 0
    nge3_lt = 0
    formula_ok = 0
    for n in range(2, 13):
        for f in range(n, 81):
            q, r = divmod(f, n)
            bal = balanced_sizes(f, n)
            s_dir = s12_partition(bal)
            s_frm = s12_closed_form(f, n)
            excess_dir = n * n * s_dir - (f * f * f - n * n * f)
            excess_frm = r * (n - r) * (3 * f + n - 2 * r)
            disc_dir = n * n * s_dir - f * (f * f - 1)
            disc_frm = disc_closed_form(f, n)
            r_opt = ratio_sse(bal)
            inv_n2 = Fraction(1, n * n)
            if s_dir == s_frm and excess_dir == excess_frm and disc_dir == disc_frm:
                formula_ok += 1
            total_pairs += 1
            if n == 2 and r == 1:
                if r_opt == inv_n2 and disc_dir == 0:
                    n2_odd_eq += 1
            elif n == 2 and r == 0:
                if r_opt < inv_n2 and disc_dir < 0:
                    n2_even_lt += 1
            else:
                if r_opt < inv_n2 and disc_dir < 0:
                    nge3_lt += 1
    record(
        results,
        "closed_form_814",
        formula_ok == 814 and total_pairs == 814,
        f"{formula_ok}/{total_pairs}",
    )
    record(
        results,
        "boundary_n2_odd_eq_39",
        n2_odd_eq == 39,
        f"{n2_odd_eq}/39",
    )
    record(
        results,
        "boundary_n2_even_lt_40",
        n2_even_lt == 40,
        f"{n2_even_lt}/40",
    )
    record(
        results,
        "boundary_nge3_lt_735",
        nge3_lt == 735,
        f"{nge3_lt}/735",
    )

    # 4. Example (f=17, n=4) and tail-dumping failures (f=6,14,18,19, n=4)
    r17_opt = ratio_sse(balanced_sizes(17, 4))
    r18_opt = ratio_sse(balanced_sizes(18, 4))
    r18_tail = ratio_sse(tail_sizes(18, 4))
    r19_opt = ratio_sse(balanced_sizes(19, 4))
    r19_tail = ratio_sse(tail_sizes(19, 4))
    if mutate == 2:
        r18_tail = Fraction(1, 16)
    record(results, "f17_n4_opt_25_408", r17_opt == Fraction(25, 408) and r17_opt < Fraction(1, 16), str(r17_opt))
    record(results, "f18_n4_opt_20_323", r18_opt == Fraction(20, 323) and r18_opt < Fraction(1, 16), str(r18_opt))
    record(results, "f18_n4_tail_65_969", r18_tail == Fraction(65, 969) and r18_tail > Fraction(1, 16), str(r18_tail))
    record(results, "f19_n4_opt_7_114", r19_opt == Fraction(7, 114) and r19_opt < Fraction(1, 16), str(r19_opt))
    record(results, "f19_n4_tail_43_570", r19_tail == Fraction(43, 570) and r19_tail > Fraction(1, 16), str(r19_tail))

    # 5. Optimal l_infinity max-gap ratio over n in [2,12], f in [n,80]
    linf_eq_r1 = 0
    linf_lt_other = 0
    for n in range(2, 13):
        for f in range(n, 81):
            q, r = divmod(f, n)
            bal = balanced_sizes(f, n)
            ceil_fn = q if r == 0 else q + 1
            r_inf = ratio_linf(bal)
            r_inf_frm = Fraction(ceil_fn - 1, f - 1)
            if r_inf != r_inf_frm:
                continue
            if r == 1 and r_inf == Fraction(1, n):
                linf_eq_r1 += 1
            elif r != 1 and r_inf < Fraction(1, n):
                linf_lt_other += 1
    r17_linf = ratio_linf(balanced_sizes(17, 4))
    record(results, "linf_r1_eq_160", linf_eq_r1 == 160, f"{linf_eq_r1}/160")
    record(results, "linf_other_lt_654", linf_lt_other == 654, f"{linf_lt_other}/654")
    record(results, "f17_n4_linf_1_4", r17_linf == Fraction(1, 4), str(r17_linf))

    # 6. Exhaustive integer-composition DP sweep: n in [2,5], f in [n,24]
    dp_cases = 0
    dp_ok = 0
    total_comps = 0
    for n in range(2, 6):
        for f in range(n, 25):
            min_s12, min_max, cnt, opt_sets = all_compositions_dp(f, n)
            bal = tuple(balanced_sizes(f, n))
            q, r = divmod(f, n)
            ceil_fn = q if r == 0 else q + 1
            dp_cases += 1
            total_comps += cnt
            if min_s12 == s12_closed_form(f, n) and min_max == ceil_fn and opt_sets == frozenset([bal]):
                dp_ok += 1
    record(results, "dp_cases_86", dp_ok == 86 and dp_cases == 86, f"{dp_ok}/{dp_cases}")
    record(results, "dp_compositions_55430", total_comps == 55430, str(total_comps))

    # 7. Strictly convex schedule counterexample: sigma_k = k^2, f=8, n=2
    sq_vals = [k * k for k in range(8)]
    sse_44 = sse_arbitrary(sq_vals, [4, 4])
    sse_53 = sse_arbitrary(sq_vals, [5, 3])
    gap_44 = max_gap_arbitrary(sq_vals, [4, 4])
    gap_53 = max_gap_arbitrary(sq_vals, [5, 3])
    if mutate == 3:
        gap_53 = 34
    record(results, "convex_sse_44_658", sse_44 == Fraction(658), str(sse_44))
    record(results, "convex_sse_53_1388_3", sse_53 == Fraction(1388, 3) and sse_53 < sse_44, str(sse_53))
    record(results, "convex_gap_44_33", gap_44 == 33, str(gap_44))
    record(results, "convex_gap_53_24", gap_53 == 24 and gap_53 < gap_44, str(gap_53))

    # 8. Explicit perturbation check for f=17, n=4: (5,4,4,4) -> (5,5,4,3) adds +24 to S_12
    pert_diff = s12_partition([5, 5, 4, 3]) - s12_partition([5, 4, 4, 4])
    record(results, "f17_n4_pert_plus24", s12_partition([5, 4, 4, 4]) == 300 and pert_diff == 24, str(pert_diff))

    # 9. Point-sum SSE formula and first/second forward differences for 1 <= b <= 40
    ps_ok = 0
    for b in range(1, 41):
        mean = Fraction(b - 1, 2)
        sse_dir = sum((Fraction(j) - mean) * (Fraction(j) - mean) for j in range(b))
        sse_frm = Fraction(b * (b * b - 1), 12)
        d1_dir = s12_block(b + 1) - s12_block(b)
        d1_frm = 3 * b * (b + 1)
        d2_dir = (s12_block(b + 2) - s12_block(b + 1)) - d1_dir
        d2_frm = 6 * (b + 1)
        if sse_dir == sse_frm and d1_dir == d1_frm and d2_dir == d2_frm:
            ps_ok += 1
    record(results, "point_sum_and_diffs_40", ps_ok == 40, f"{ps_ok}/40")

    # 10. Exact tail-dumping discriminant D_tail over n in [2,12], f in [n,80] and f=6,14 witnesses
    dt_ok = 0
    for n in range(2, 13):
        for f in range(n, 81):
            q, r = divmod(f, n)
            d_dir = n * n * s12_partition(tail_sizes(f, n)) - f * (f * f - 1)
            d_frm = (n - 1) * (n * q * (3 * r * r - n - 1) + (n + 1) * r * (r * r - 1))
            if d_dir == d_frm:
                dt_ok += 1
    r6_tail = ratio_sse(tail_sizes(6, 4))
    r14_tail = ratio_sse(tail_sizes(14, 4))
    dt_pass = (
        dt_ok == 814
        and r6_tail == Fraction(4, 35)
        and r6_tail > Fraction(1, 16)
        and r14_tail == Fraction(32, 455)
        and r14_tail > Fraction(1, 16)
    )
    record(results, "tail_discriminant_814", dt_pass, f"{dt_ok}/814;f6={r6_tail};f14={r14_tail}")

    passed = 0
    failed = 0
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1
        print(f"[{status}] {name}: {detail}")
    print(f"SUMMARY PASSED={passed} FAILED={failed} MUTATE={mutate}")
    return 0 if failed == 0 else 1


def main():
    mutate = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--mutate":
        mutate = int(args[1])
    elif len(args) != 0:
        print("USAGE: python3 -I -B verify_queue_partition.py [--mutate 1|2|3]")
        sys.exit(2)
    sys.exit(run_checks(mutate=mutate))


if __name__ == "__main__":
    main()
