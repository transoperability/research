"""Pure-integer and exact-rational verifier for cell-by-cell vs row-by-row sequential Latin square sampling."""

import json
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from pathlib import Path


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
        if len({L[r][p[r]] for r in range(n)}) == n:
            cnt += 1
    return cnt


def has_orthogonal_mate(L, pool):
    n = len(L)
    for M in pool:
        pairs = set()
        ok = True
        for r in range(n):
            for c in range(n):
                pair = (L[r][c], M[r][c])
                if pair in pairs:
                    ok = False
                    break
                pairs.add(pair)
            if not ok:
                break
        if ok:
            return True
    return False


def frac_str(q):
    if q.denominator == 1:
        return str(q.numerator)
    return f"{q.numerator}:{q.denominator}".replace(":", "/")


def analyze_space(squares, is_reduced):
    n = len(squares[0])
    N = len(squares)
    u = Fraction(1, N)
    c_start = 1 if is_reduced else 0

    by_row = defaultdict(set)
    by_cell = defaultdict(set)
    for L in squares:
        for r in range(1, n):
            by_row[L[:r]].add(L[r])
        flat = [L[r][c] for r in range(1, n) for c in range(c_start, n)]
        for idx in range(len(flat)):
            by_cell[(idx, tuple(flat[:idx]))].add(flat[idx])

    ws_list = []
    wc_list = []
    iso_U = defaultdict(Fraction)
    iso_S = defaultdict(Fraction)
    iso_C = defaultdict(Fraction)
    mate_U = Fraction(0, 1)
    mate_S = Fraction(0, 1)
    mate_C = Fraction(0, 1)

    mate_cache = {}
    for L in squares:
        ws = Fraction(1, 1)
        for r in range(1, n):
            ws *= Fraction(1, len(by_row[L[:r]]))
        wc = Fraction(1, 1)
        flat = [L[r][c] for r in range(1, n) for c in range(c_start, n)]
        for idx in range(len(flat)):
            wc *= Fraction(1, len(by_cell[(idx, tuple(flat[:idx]))]))
        ws_list.append(ws)
        wc_list.append(wc)

        I_val = count_intercalates(L)
        T_val = count_transversals(L)
        key = (I_val, T_val)
        if key not in mate_cache:
            mate_cache[key] = has_orthogonal_mate(L, squares)
        has_mate = mate_cache[key]

        iso_U[key] += u
        iso_S[key] += ws
        iso_C[key] += wc
        if has_mate:
            mate_U += u
            mate_S += ws
            mate_C += wc

    require(sum(ws_list) == Fraction(1, 1), "P_seq total weight != 1")
    require(sum(wc_list) == Fraction(1, 1), "P_cell total weight != 1")

    def moments(dist):
        EI = sum((k[0] * v for k, v in dist.items()), Fraction(0, 1))
        ET = sum((k[1] * v for k, v in dist.items()), Fraction(0, 1))
        EI2 = sum((k[0] * k[0] * v for k, v in dist.items()), Fraction(0, 1))
        ET2 = sum((k[1] * k[1] * v for k, v in dist.items()), Fraction(0, 1))
        return {
            "E_I": frac_str(EI),
            "Var_I": frac_str(EI2 - EI * EI),
            "E_T": frac_str(ET),
            "Var_T": frac_str(ET2 - ET * ET),
        }

    def div_stats(weights, dist):
        tv_full = sum((abs(w - u) for w in weights), Fraction(0, 1)) * Fraction(1, 2)
        chi2_full = sum(((w - u) * (w - u) * N for w in weights), Fraction(0, 1))
        tv_iso = sum((abs(dist[k] - iso_U[k]) for k in iso_U), Fraction(0, 1)) * Fraction(1, 2)
        chi2_iso = Fraction(0, 1)
        for k in iso_U:
            d = dist[k] - iso_U[k]
            inv_u = Fraction(iso_U[k].denominator, iso_U[k].numerator)
            chi2_iso += d * d * inv_u
        wmin = min(weights)
        wmax = max(weights)
        ratio = wmax * Fraction(wmin.denominator, wmin.numerator)
        return {
            "TV_full": frac_str(tv_full),
            "chi2_full": frac_str(chi2_full),
            "TV_iso": frac_str(tv_iso),
            "chi2_iso": frac_str(chi2_iso),
            "min_w": frac_str(wmin),
            "max_w": frac_str(wmax),
            "ratio": frac_str(ratio),
        }

    return {
        "size": N,
        "iso_U": {f"({k[0]},{k[1]})": frac_str(iso_U[k]) for k in sorted(iso_U)},
        "iso_P_seq": {f"({k[0]},{k[1]})": frac_str(iso_S[k]) for k in sorted(iso_U)},
        "iso_P_cell": {f"({k[0]},{k[1]})": frac_str(iso_C[k]) for k in sorted(iso_U)},
        "mate_prob_U": frac_str(mate_U),
        "mate_prob_P_seq": frac_str(mate_S),
        "mate_prob_P_cell": frac_str(mate_C),
        "moments_U": moments(iso_U),
        "moments_P_seq": moments(iso_S),
        "moments_P_cell": moments(iso_C),
        "div_P_seq": div_stats(ws_list, iso_S),
        "div_P_cell": div_stats(wc_list, iso_C),
    }


def check_derangement_theorem(max_n):
    D = {0: 1, 1: 0}
    for k in range(2, max_n + 1):
        D[k] = k * D[k - 1] + (1 if divmod(k, 2)[1] == 0 else -1)
    for n in range(5, max_n + 1):
        lhs = Fraction(D[n - 2], D[n])
        rhs = Fraction(1, (n - 1) * (n - 1))
        require(lhs < rhs, f"Derangement inequality failed at n={n}")
    return D[max_n]


def main():
    root = Path(__file__).resolve().parent.parent
    witness_path = root.joinpath("witnesses", "cell_vs_row_summary.json")
    expected = json.loads(witness_path.read_text(encoding="utf-8"))

    computed = {"L0": {}, "R": {}}
    for n in (3, 4, 5):
        L0 = generate_L0(n)
        R = [L for L in L0 if all(L[r][0] == r for r in range(n))]
        computed["L0"][str(n)] = analyze_space(L0, is_reduced=False)
        computed["R"][str(n)] = analyze_space(R, is_reduced=True)

    d10 = check_derangement_theorem(10)
    computed["derangement_D10"] = d10

    require(computed == expected, "Computed witness summary does not match stored witness JSON")

    print(
        "CELL_VS_ROW_PASS "
        f"L0_4_cell_Z4={computed['L0']['4']['iso_P_cell']['(4,0)']} "
        f"L0_5_cell_Z5={computed['L0']['5']['iso_P_cell']['(0,15)']} "
        f"R_5_cell_Z5={computed['R']['5']['iso_P_cell']['(0,15)']} "
        f"L0_5_ratio_cell={computed['L0']['5']['div_P_cell']['ratio']} "
        f"R_5_ratio_cell={computed['R']['5']['div_P_cell']['ratio']} "
        f"D10={d10}"
    )


if __name__ == "__main__":
    main()
