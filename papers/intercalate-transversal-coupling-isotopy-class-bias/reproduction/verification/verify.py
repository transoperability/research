import json
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def generate_L0(n):
    row0 = tuple(range(n))
    perms = list(permutations(range(n)))
    res = []
    used = [{row0[c]} for c in range(n)]

    def backtrack(rows):
        r = len(rows)
        if r == n:
            res.append(tuple(rows))
            return
        for p in perms:
            ok = True
            for c in range(n):
                if p[c] in used[c]:
                    ok = False
                    break
            if ok:
                for c in range(n):
                    used[c].add(p[c])
                rows.append(p)
                backtrack(rows)
                rows.pop()
                for c in range(n):
                    used[c].remove(p[c])

    backtrack([row0])
    return res


def cycle_type(p):
    n = len(p)
    vis = [False] * n
    cyc = []
    for i in range(n):
        if not vis[i]:
            cur = i
            length = 0
            while not vis[cur]:
                vis[cur] = True
                cur = p[cur]
                length += 1
            cyc.append(length)
    return tuple(sorted(cyc, reverse=True))


def count_intercalates(L):
    n = len(L)
    cnt = 0
    for r1 in range(n):
        for r2 in range(r1 + 1, n):
            for c1 in range(n):
                for c2 in range(c1 + 1, n):
                    if L[r1][c1] == L[r2][c2] and L[r1][c2] == L[r2][c1]:
                        cnt += 1
    return cnt


def count_transversals(L):
    n = len(L)
    cnt = 0
    for p in permutations(range(n)):
        syms = {L[r][p[r]] for r in range(n)}
        if len(syms) == n:
            cnt += 1
    return cnt


def cyclic_square(p):
    return tuple(tuple((r + c) % p for c in range(p)) for r in range(p))


def hamming_distance(A, B):
    n = len(A)
    return sum(1 for r in range(n) for c in range(n) if A[r][c] != B[r][c])


def derangements(n):
    d0, d1 = 1, 0
    if n == 0:
        return d0
    for k in range(2, n + 1):
        d0, d1 = d1, (k - 1) * (d0 + d1)
    return d1


def frac_str(q):
    if q.denominator == 1:
        return str(q.numerator)
    return f"{q.numerator}/{q.denominator}"


def run_checks(neg_mode=None):
    summary = {}
    expected_sizes = {3: 2, 4: 24, 5: 1344}
    full_div = {}
    dh_stats = {}
    c2_stats = {}
    profiles = {}
    profile_splits = {}

    for n in (3, 4, 5):
        L0 = generate_L0(n)
        require(len(L0) == expected_sizes[n], f"Unexpected |L0({n})|={len(L0)}")

        C = cyclic_square(n)
        by_prefix = defaultdict(set)
        for L in L0:
            for r in range(1, n):
                by_prefix[L[:r]].add(L[r])

        branch_counts = Counter()
        branch_weights = defaultdict(Fraction)
        branch_it_counts = defaultdict(Counter)
        branch_it_weights = defaultdict(lambda: defaultdict(Fraction))
        it_counts = Counter()
        it_weights = defaultdict(Fraction)
        ct_counts = Counter()
        ct_weights = defaultdict(Fraction)

        E_U_I = Fraction(0, 1)
        E_P_I = Fraction(0, 1)
        E_U_T = Fraction(0, 1)
        E_P_T = Fraction(0, 1)
        E_U_I2 = Fraction(0, 1)
        E_P_I2 = Fraction(0, 1)
        E_U_T2 = Fraction(0, 1)
        E_P_T2 = Fraction(0, 1)
        E_U_dH = Fraction(0, 1)
        E_P_dH = Fraction(0, 1)
        E_U_c2 = Fraction(0, 1)
        E_P_c2 = Fraction(0, 1)

        total_w = Fraction(0, 1)
        u = Fraction(1, len(L0))
        tv_full = Fraction(0, 1)
        chi2_p_u = Fraction(0, 1)
        chi2_u_p = Fraction(0, 1)

        for L in L0:
            br = tuple(len(by_prefix[L[:r]]) for r in range(1, n))
            branch_counts[br] += 1
            w = Fraction(1, 1)
            for b in br:
                w *= Fraction(1, b)
            total_w += w
            branch_weights[br] += w

            diff_sq = w - u
            if diff_sq < 0:
                diff_sq = -diff_sq
            tv_full += diff_sq
            chi2_p_u += (w - u) * (w - u) * Fraction(u.denominator, u.numerator)
            chi2_u_p += (u - w) * (u - w) * Fraction(w.denominator, w.numerator)

            I_val = count_intercalates(L)
            T_val = count_transversals(L)
            c2 = sum(1 for x in cycle_type(L[1]) if x == 2)
            c2_bound = c2 + 3 if neg_mode == "drop_c2" and n == 4 else c2
            require(I_val >= c2_bound, f"2-cycle bound violated at n={n}: I={I_val}, bound={c2_bound}")

            if n == 4:
                require(T_val == I_val - 4, f"n=4 affine relation failed: I={I_val}, T={T_val}")
            if n == 5:
                require(3 * I_val + T_val == 15, f"n=5 affine relation failed: I={I_val}, T={T_val}")

            it_counts[(I_val, T_val)] += 1
            it_weights[(I_val, T_val)] += w
            branch_it_counts[br][(I_val, T_val)] += 1
            branch_it_weights[br][(I_val, T_val)] += w

            ct = cycle_type(L[1])
            ct_counts[ct] += 1
            ct_weights[ct] += w

            dH = hamming_distance(C, L)
            E_U_dH += u * dH
            E_P_dH += w * dH
            E_U_c2 += u * c2
            E_P_c2 += w * c2

            E_U_I += u * I_val
            E_P_I += w * I_val
            E_U_T += u * T_val
            E_P_T += w * T_val
            E_U_I2 += u * (I_val * I_val)
            E_P_I2 += w * (I_val * I_val)
            E_U_T2 += u * (T_val * T_val)
            E_P_T2 += w * (T_val * T_val)

        tv_full *= Fraction(1, 2)
        require(total_w == Fraction(1, 1), f"Total P_seq weight != 1 at n={n}")

        target_dh = n * (n - 2) + (1 if neg_mode == "wrong_dh" and n == 4 else 0)
        require(E_U_dH == target_dh and E_P_dH == target_dh, f"dH(C,L) mismatch at n={n}")
        dh_stats[n] = (frac_str(E_U_dH), frac_str(E_P_dH))

        c2_formula = Fraction(n * (n - 1) * derangements(n - 2), 2 * derangements(n))
        require(E_P_c2 == c2_formula, f"E_P[c2] mismatch at n={n}: {E_P_c2} vs {c2_formula}")
        c2_stats[n] = (frac_str(E_U_c2), frac_str(E_P_c2))
        full_div[n] = (frac_str(tv_full), frac_str(chi2_p_u), frac_str(chi2_u_p))
        profiles[n] = dict(branch_counts)
        profile_splits[n] = {
            br: (branch_counts[br], dict(branch_it_counts[br]), {k: frac_str(v) for k, v in branch_it_weights[br].items()})
            for br in sorted(branch_counts)
        }

        Var_U_I = E_U_I2 - E_U_I * E_U_I
        Var_P_I = E_P_I2 - E_P_I * E_P_I
        Var_U_T = E_U_T2 - E_U_T * E_U_T
        Var_P_T = E_P_T2 - E_P_T * E_P_T

        tv_isotopy = Fraction(0, 1)
        chi2_isotopy = Fraction(0, 1)
        for pair in it_counts:
            pu = Fraction(it_counts[pair], len(L0))
            pp = it_weights[pair]
            diff = pp - pu
            if diff < 0:
                diff = -diff
            tv_isotopy += diff
            chi2_isotopy += (pp - pu) * (pp - pu) * Fraction(pu.denominator, pu.numerator)
        tv_isotopy *= Fraction(1, 2)

        summary[str(n)] = {
            "L0_size": len(L0),
            "E_U_I": frac_str(E_U_I),
            "E_P_I": frac_str(E_P_I),
            "Delta_E_I": frac_str(E_P_I - E_U_I),
            "E_U_T": frac_str(E_U_T),
            "E_P_T": frac_str(E_P_T),
            "Delta_E_T": frac_str(E_P_T - E_U_T),
            "Var_U_I": frac_str(Var_U_I),
            "Var_P_I": frac_str(Var_P_I),
            "Var_U_T": frac_str(Var_U_T),
            "Var_P_T": frac_str(Var_P_T),
            "TV_isotopy": frac_str(tv_isotopy),
            "chi2_isotopy": frac_str(chi2_isotopy),
            "isotopy_classes": {
                f"({k[0]},{k[1]})": {
                    "count": it_counts[k],
                    "U": frac_str(Fraction(it_counts[k], len(L0))),
                    "P_seq": frac_str(it_weights[k]),
                }
                for k in sorted(it_counts)
            },
            "row1_cycle_types": {
                str(k): {
                    "count": ct_counts[k],
                    "U": frac_str(Fraction(ct_counts[k], len(L0))),
                    "P_seq": frac_str(ct_weights[k]),
                }
                for k in sorted(ct_counts)
            },
        }

    # Exact checks: expectations & shifts
    require(summary["3"]["E_U_I"] == "0" and summary["3"]["E_P_I"] == "0", "n=3 E[I] mismatch")
    require(summary["3"]["E_U_T"] == "3" and summary["3"]["E_P_T"] == "3", "n=3 E[T] mismatch")
    require(summary["4"]["E_U_I"] == "6" and summary["4"]["E_P_I"] == "16/3", "n=4 E[I] mismatch")
    require(summary["4"]["E_U_T"] == "2" and summary["4"]["E_P_T"] == "4/3", "n=4 E[T] mismatch")
    require(summary["4"]["Delta_E_I"] == "-2/3" and summary["4"]["Delta_E_T"] == "-2/3", "n=4 Delta mismatch")
    require(summary["5"]["E_U_I"] == "25/7" and summary["5"]["E_P_I"] == "500/143", "n=5 E[I] mismatch")
    require(summary["5"]["E_U_T"] == "30/7" and summary["5"]["E_P_T"] == "645/143", "n=5 E[T] mismatch")
    expected_dt5 = "-225/1001" if neg_mode == "flip_dt5" else "225/1001"
    require(summary["5"]["Delta_E_I"] == "-75/1001" and summary["5"]["Delta_E_T"] == expected_dt5, "n=5 Delta mismatch")

    # Exact checks: variances
    require(summary["4"]["Var_U_I"] == "12" and summary["4"]["Var_P_I"] == "80/9", "n=4 Var(I) mismatch")
    require(summary["4"]["Var_U_T"] == "12" and summary["4"]["Var_P_T"] == "80/9", "n=4 Var(T) mismatch")
    require(summary["5"]["Var_U_I"] == "75/49" and summary["5"]["Var_P_I"] == "36000/20449", "n=5 Var(I) mismatch")
    require(summary["5"]["Var_U_T"] == "675/49" and summary["5"]["Var_P_T"] == "324000/20449", "n=5 Var(T) mismatch")

    # Exact checks: isotopy-class & full square-level divergences
    require(summary["4"]["TV_isotopy"] == "1/12" and summary["4"]["chi2_isotopy"] == "1/27", "n=4 iso div mismatch")
    require(summary["5"]["TV_isotopy"] == "75/4004" and summary["5"]["chi2_isotopy"] == "75/20449", "n=5 iso div mismatch")
    require(full_div[4] == ("1/6", "1/9", "1/8"), "n=4 full div mismatch")
    require(full_div[5] == ("295/2002", "1965/20449", "155/1176"), "n=5 full div mismatch")

    # Exact checks: branching profiles & splits (Theorem 4)
    p4 = profile_splits[4]
    require(p4[(9, 2, 1)][0] == 12 and p4[(9, 2, 1)][1] == {(4, 0): 12}, "n=4 profile (9,2,1) mismatch")
    require(p4[(9, 4, 1)][0] == 12 and p4[(9, 4, 1)][1] == {(4, 0): 6, (12, 8): 6}, "n=4 profile (9,4,1) mismatch")
    p5 = profile_splits[5]
    require(
        p5[(44, 12, 2, 1)][0] == 480
        and p5[(44, 12, 2, 1)][1] == {(4, 3): 480}
        and p5[(44, 12, 2, 1)][2] == {(4, 3): "5/11"},
        "n=5 profile (44,12,2,1) mismatch",
    )
    require(
        p5[(44, 13, 2, 1)][0] == 384
        and p5[(44, 13, 2, 1)][1] == {(0, 15): 144, (4, 3): 240}
        and p5[(44, 13, 2, 1)][2] == {(0, 15): "18/143", (4, 3): "30/143"},
        "n=5 profile (44,13,2,1) mismatch",
    )
    require(
        p5[(44, 13, 4, 1)][0] == 480
        and p5[(44, 13, 4, 1)][1] == {(4, 3): 480}
        and p5[(44, 13, 4, 1)][2] == {(4, 3): "30/143"},
        "n=5 profile (44,13,4,1) mismatch",
    )

    # Exact checks: isotopy class masses & row-1 marginals
    require(summary["4"]["isotopy_classes"]["(4,0)"]["P_seq"] == "5/6", "n=4 Z4 mass mismatch")
    require(summary["4"]["isotopy_classes"]["(12,8)"]["P_seq"] == "1/6", "n=4 V4 mass mismatch")
    require(summary["5"]["isotopy_classes"]["(0,15)"]["P_seq"] == "18/143", "n=5 Z5 mass mismatch")
    require(summary["5"]["isotopy_classes"]["(4,3)"]["P_seq"] == "125/143", "n=5 non-group mass mismatch")
    require(summary["5"]["row1_cycle_types"]["(3, 2)"]["P_seq"] == "5/11", "n=5 (3,2) marginal mismatch")
    require(summary["5"]["row1_cycle_types"]["(5,)"]["P_seq"] == "6/11", "n=5 (5,) marginal mismatch")

    # Gift formula check for n=6,7 (no full enumeration needed)
    require(Fraction(6 * 5 * derangements(4), 2 * derangements(6)) == Fraction(27, 53), "n=6 c2 formula mismatch")
    require(Fraction(7 * 6 * derangements(5), 2 * derangements(7)) == Fraction(154, 309), "n=7 c2 formula mismatch")

    # Prime cyclic check p=5, 7 (intercalate-free, affine lower bound, and exact T(Z_p))
    exact_t_zp = {5: 15, 7: 133}
    for p in (5, 7):
        Zp = cyclic_square(p)
        require(count_intercalates(Zp) == 0, f"Z_{p} has intercalates")
        linear_trans = 0
        for m in range(1, p - 1):
            syms = {Zp[r][(m * r) % p] for r in range(p)}
            if len(syms) == p:
                linear_trans += p
        require(linear_trans == p * (p - 2), f"Z_{p} linear transversal lower bound failed")
        t_full = count_transversals(Zp)
        require(t_full == exact_t_zp[p], f"Z_{p} full transversal count mismatch: {t_full}")

    # Witness JSON cross-check (read-only)
    here = os.path.dirname(os.path.abspath(__file__))
    witness_path = os.path.join(os.path.dirname(here), "witnesses", "intercalate_transversal_summary.json")
    with open(witness_path, "r", encoding="utf-8") as f:
        witness = json.load(f)
    require(witness == summary, "witness JSON mismatch")

    print(
        f"LATIN_INTERCALATE_PASS n3={summary['3']['L0_size']} "
        f"n4={summary['4']['L0_size']} n5={summary['5']['L0_size']} "
        f"dI4={summary['4']['Delta_E_I']} dT4={summary['4']['Delta_E_T']} "
        f"dI5={summary['5']['Delta_E_I']} dT5={summary['5']['Delta_E_T']} "
        f"tv4={summary['4']['TV_isotopy']} tv5={summary['5']['TV_isotopy']} "
        f"tvFull4={full_div[4][0]} tvFull5={full_div[5][0]} "
        f"dH=3,8,15 c2P=2/3,5/11,27/53,154/309 tz5=15 tz7=133 witness=OK"
    )


def main():
    args = sys.argv[1:]
    neg_mode = None
    if len(args) == 0:
        neg_mode = None
    elif args == ["--negative-drop-c2"]:
        neg_mode = "drop_c2"
    elif args == ["--negative-flip-dt5"]:
        neg_mode = "flip_dt5"
    elif args == ["--negative-wrong-dh"]:
        neg_mode = "wrong_dh"
    else:
        print(f"ERROR: unknown argument(s): {' '.join(args)}", file=sys.stderr)
        sys.exit(2)

    try:
        run_checks(neg_mode=neg_mode)
    except RuntimeError as exc:
        print(f"NEGATIVE_CONTROL_FAIL: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
