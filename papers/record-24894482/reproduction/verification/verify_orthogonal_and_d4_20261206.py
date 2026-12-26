import math


def primes_below(limit):
    out = []
    for x in range(2, limit):
        ok = True
        d = 2
        while d * d <= x:
            if x % d == 0:
                ok = False
                break
            d += 1
        if ok:
            out.append(x)
    return out


def verify_twisted_dn():
    # 2D_n(q) with n >= 5 odd, q = p^f == 3 (mod 4)
    primes = [p for p in primes_below(100) if p % 4 == 3]
    triples = 0
    fails = []
    for p in primes:
        for f in range(1, 9, 2):
            q = p ** f
            if q > 10 ** 6:
                break
            for n in range(5, 31, 2):
                triples += 1
                M = (q ** n + 1) // 4
                if M <= 1 or (M - 1) ** 2 <= q ** n:
                    fails.append(("ineq", n, q, M))
                Q = {pow(q, j, M) for j in range(2 * n)}
                hits = [k for k in range(2 * f) if pow(p, k, M) in Q]
                if hits != [0, f]:
                    fails.append(("cong", n, q, M, hits))
    return triples, fails


def verify_split_dn():
    # D_n(q) with n >= 5, q odd
    primes = [p for p in primes_below(100) if p > 2]
    triples = 0
    fails = []
    for p in primes:
        for f in range(1, 9):
            q = p ** f
            if q > 10 ** 6:
                break
            for n in range(5, 31):
                triples += 1
                M = (q ** (n - 1) + 1) // 2
                if M <= 1 or (M - 1) ** 2 <= q ** (n - 1):
                    fails.append(("ineq", n, q, M))
                Q = {pow(q, j, M) for j in range(2 * (n - 1))}
                hits = [k for k in range(f) if pow(p, k, M) in Q]
                if hits != [0]:
                    fails.append(("cong", n, q, M, hits))
    return triples, fails


def verify_d4():
    # D_4(2^f) for f >= 2, and D_4(q) for q >= 5 odd
    even_cases = 0
    odd_cases = 0
    fails = []

    for f in range(2, 20):
        even_cases += 1
        q = 2 ** f
        M = q ** 3 + 1
        if (M - 1) ** 2 <= q ** 3:
            fails.append(("d4_even_ineq", q, M))
        Q = {pow(q, j, M) for j in range(6)}
        hits = [k for k in range(f) if pow(2, k, M) in Q]
        if hits != [0]:
            fails.append(("d4_even_cong", q, M, hits))
        if math.gcd(q ** 2 + 1, q ** 3 + 1) != 1:
            fails.append(("d4_even_gcd", q))

    for p in primes_below(100):
        if p == 2:
            continue
        for f in range(1, 9):
            q = p ** f
            if q < 5 or q > 10 ** 6:
                continue
            odd_cases += 1
            M = (q ** 3 + 1) // 2
            if (M - 1) ** 2 <= q ** 3:
                fails.append(("d4_odd_ineq", q, M))
            Q = {pow(q, j, M) for j in range(6)}
            hits = [k for k in range(f) if pow(p, k, M) in Q]
            if hits != [0]:
                fails.append(("d4_odd_cong", q, M, hits))
            if math.gcd((q ** 2 + 1) // 2, q ** 3 + 1) != 1:
                fails.append(("d4_odd_gcd", q))

    return even_cases, odd_cases, fails


def main():
    td_n, td_fails = verify_twisted_dn()
    sd_n, sd_fails = verify_split_dn()
    d4_e, d4_o, d4_fails = verify_d4()
    ok = len(td_fails) == 0 and len(sd_fails) == 0 and len(d4_fails) == 0
    print("TWISTED_DN_TRIPLES:", td_n, "FAILS:", td_fails)
    print("SPLIT_DN_TRIPLES:", sd_n, "FAILS:", sd_fails)
    print("D4_EVEN_CASES:", d4_e, "D4_ODD_CASES:", d4_o, "FAILS:", d4_fails)
    print("ALL_OK:", ok)
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
