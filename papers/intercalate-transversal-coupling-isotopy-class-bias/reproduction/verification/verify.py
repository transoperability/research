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


def frac_str(q):
    if q.denominator == 1:
        return str(q.numerator)
    return f"{q.numerator}/{q.denominator}"


def main():
    summary = {}
    expected_sizes = {3: 2, 4: 24, 5: 1344}

    for n in (3, 4, 5):
        L0 = generate_L0(n)
        require(len(L0) == expected_sizes[n], f"Unexpected |L0({n})|={len(L0)}")

        by_prefix = defaultdict(set)
        for L in L0:
            for r in range(1, n):
                by_prefix[L[:r]].add(L[r])

        branch_counts = Counter()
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

        total_w = Fraction(0, 1)
        for L in L0:
            br = tuple(len(by_prefix[L[:r]]) for r in range(1, n))
            branch_counts[br] += 1
            w = Fraction(1, 1)
            for b in br:
                w *= Fraction(1, b)
            total_w += w

            I_val = count_intercalates(L)
            T_val = count_transversals(L)
            c2 = sum(1 for x in cycle_type(L[1]) if x == 2)
            require(I_val >= c2, f"2-cycle bound violated at n={n}: I={I_val}, c2={c2}")

            if n == 4:
                require(T_val == I_val - 4, f"n=4 affine relation failed: I={I_val}, T={T_val}")
            if n == 5:
                require(3 * I_val + T_val == 15, f"n=5 affine relation failed: I={I_val}, T={T_val}")

            u = Fraction(1, len(L0))
            it_counts[(I_val, T_val)] += 1
            it_weights[(I_val, T_val)] += w
            ct = cycle_type(L[1])
            ct_counts[ct] += 1
            ct_weights[ct] += w

            E_U_I += u * I_val
            E_P_I += w * I_val
            E_U_T += u * T_val
            E_P_T += w * T_val
            E_U_I2 += u * (I_val * I_val)
            E_P_I2 += w * (I_val * I_val)
            E_U_T2 += u * (T_val * T_val)
            E_P_T2 += w * (T_val * T_val)

        require(total_w == Fraction(1, 1), f"Total P_seq weight != 1 at n={n}")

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
            chi2_isotopy += (pp - pu) * (pp - pu) * Fraction(1, 1) * Fraction(pu.denominator, pu.numerator)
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

    # Exact checks for n=3,4,5
    require(summary["4"]["E_U_I"] == "6" and summary["4"]["E_P_I"] == "16/3", "n=4 E[I] mismatch")
    require(summary["4"]["E_U_T"] == "2" and summary["4"]["E_P_T"] == "4/3", "n=4 E[T] mismatch")
    require(summary["5"]["E_U_I"] == "25/7" and summary["5"]["E_P_I"] == "500/143", "n=5 E[I] mismatch")
    require(summary["5"]["E_U_T"] == "30/7" and summary["5"]["E_P_T"] == "645/143", "n=5 E[T] mismatch")
    require(summary["5"]["Delta_E_I"] == "-75/1001" and summary["5"]["Delta_E_T"] == "225/1001", "n=5 Delta mismatch")

    # Prime cyclic check p=5, 7 (intercalate-free + linear transversals)
    for p in (5, 7):
        Zp = cyclic_square(p)
        require(count_intercalates(Zp) == 0, f"Z_{p} has intercalates")
        linear_trans = 0
        for m in range(1, p - 1):
            syms = {Zp[r][(m * r) % p] for r in range(p)}
            if len(syms) == p:
                linear_trans += p
        require(linear_trans == p * (p - 2), f"Z_{p} linear transversal lower bound failed")

    print(
        f"LATIN_INTERCALATE_PASS n3={summary['3']['L0_size']} "
        f"n4={summary['4']['L0_size']} n5={summary['5']['L0_size']} "
        f"dI4={summary['4']['Delta_E_I']} dT4={summary['4']['Delta_E_T']} "
        f"dI5={summary['5']['Delta_E_I']} dT5={summary['5']['Delta_E_T']} "
        f"tv4={summary['4']['TV_isotopy']} tv5={summary['5']['TV_isotopy']}"
    )


if __name__ == "__main__":
    main()
