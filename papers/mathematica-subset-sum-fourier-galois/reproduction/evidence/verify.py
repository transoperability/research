"""
Exact pure-Python verifier for:
  Universal Fourier-Galois Deficit Bounds and Unconstrained Deficit-1
  Classification for Subset Sums Modulo 2^n.

Contract:
  - Python 3.9+ standard library only
  - 0 float, 0 assert (safe under /usr/bin/python3 -I -B -O)
  - Exact integer / cyclotomic ring Z[X]/(X^{2^{n-1}} + 1) arithmetic
  - 3 explicit negative controls (negative_control=3/3)
"""

from itertools import combinations, combinations_with_replacement, product
import sys


def v2(x):
    if x == 0:
        return -1
    return (x & -x).bit_length() - 1


def subset_sum_multiplicities(seq, mod):
    counts = [0] * mod
    counts[0] = 1
    mask = mod - 1
    for a in seq:
        nxt = list(counts)
        for r, c in enumerate(counts):
            if c:
                nxt[(r + a) & mask] += c
        counts = nxt
    return counts


def deficit(seq, mod):
    counts = subset_sum_multiplicities(seq, mod)
    return sum(1 for c in counts if c == 0)


def cyclo_mul(p, q, deg):
    """Multiply polynomials in Z[X]/(X^deg + 1) where deg = 2^{n-1}."""
    res = [0] * deg
    for i, pi in enumerate(p):
        if pi == 0:
            continue
        for j, qj in enumerate(q):
            if qj == 0:
                continue
            k = i + j
            if k < deg:
                res[k] += pi * qj
            else:
                res[k - deg] -= pi * qj
    return res


def cyclo_zeta_pow(e, mod):
    """Represent zeta_{mod}^e in Z[X]/(X^{mod/2} + 1)."""
    deg = mod >> 1
    e = e & (mod - 1)
    v = [0] * deg
    if e < deg:
        v[e] = 1
    else:
        v[e - deg] = -1
    return v


def cyclo_fourier_product(seq, r, mod):
    """Exact product_{a in seq} (1 + zeta_{mod}^{r * a}) in Z[X]/(X^{mod/2} + 1)."""
    deg = mod >> 1
    acc = [0] * deg
    acc[0] = 1
    for a in seq:
        term = cyclo_zeta_pow(r * a, mod)
        term[0] += 1
        acc = cyclo_mul(acc, term, deg)
    return acc


def ceil_pow2_rat(num, den):
    """Exact integer ceil(2^(num / den)) for integers num, den > 0."""
    if num <= 0:
        return 1
    q = num // den
    rem = num % den
    if rem == 0:
        return 1 << q
    # Need smallest integer k >= 1 such that k^den >= 2^num
    target = 1 << num
    lo = 1 << q
    hi = 1 << (q + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if pow(mid, den) >= target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def fourier_galois_lower_bound(prof):
    """Exact integer prefix-peeled Fourier-Galois lower bound for profile prof."""
    n = len(prof)
    r0 = 0
    while r0 < n and prof[r0] == 1:
        r0 += 1
    if r0 == n:
        return 0
    sub = prof[r0:]
    m = len(sub)
    best = 0
    for v in range(m):
        if sub[v] != 0:
            continue
        uv = sum(sub[v + 1:])
        den = 1 << v
        num = (uv - 1) * den + sum(sub[w] * (1 << w) for w in range(v))
        lb = ceil_pow2_rat(num, den)
        # Sharpened exact L1 bound at v = 1 via Gaussian integers Z[i]
        if v == 1 and sub[0] >= 1:
            l1_lb = 1 << (uv + ((sub[0] - 1) // 2))
            if l1_lb > lb:
                lb = l1_lb
        if lb > best:
            best = lb
    return (1 << r0) * best


def gen_dyck_profiles(n, idx=0, cur=(), s=0):
    if idx == n:
        if s == n:
            yield cur
        return
    for mv in range(0, n - s + 1):
        if s + mv >= idx + 1:
            for tail in gen_dyck_profiles(n, idx + 1, cur + (mv,), s + mv):
                yield tail


def exact_min_deficit_for_profile(prof):
    n = len(prof)
    mod = 1 << n
    choices = []
    for v, cnt in enumerate(prof):
        odds = [2 * k + 1 for k in range(1 << (n - 1 - v))]
        for _ in range(cnt):
            choices.append([o << v for o in odds])
    # Fix first entry via odd dilation invariance
    choices[0] = [choices[0][0]]
    best = mod
    for seq in product(*choices):
        d = deficit(seq, mod)
        if d < best:
            best = d
            if best == 0:
                break
    return best


def main():
    fails = 0

    # ------------------------------------------------------------------
    # 1. Theorem 1: Unconstrained deficit-1 exhaustive census (n=2..5)
    #    Normalized by sign flips (sum == 0 mod 2^n) and odd dilation (a_1 = 1)
    # ------------------------------------------------------------------
    thm1_census_ok = 0
    thm1_fourier_checks = 0
    for n in (2, 3, 4, 5):
        mod = 1 << n
        deg = mod >> 1
        found = []
        # For n=2, (1, 3) has sum 0 mod 4 and deficit 1 (note a_1=1, a_2=3)
        for rest in combinations(range(2, mod), n - 1):
            if ((1 + sum(rest)) & (mod - 1)) != 0:
                continue
            seq = (1,) + rest
            if deficit(seq, mod) == 1:
                found.append(seq)
        expected = tuple([1 << k for k in range(n - 1)] + [(1 << (n - 1)) + 1])
        if found != [expected]:
            fails += 1
        else:
            thm1_census_ok += 1
            # Verify exact missing residue z* = 2^{n-1} and exact Fourier identity
            counts = subset_sum_multiplicities(expected, mod)
            if counts[0] != 2 or counts[deg] != 0:
                fails += 1
            for r in range(1, mod):
                poly = cyclo_fourier_product(expected, r, mod)
                want = [0] * deg
                want[0] = 2 if (r & 1) else 0
                if poly != want:
                    fails += 1
                else:
                    thm1_fourier_checks += 1

    # Also verify exact Fourier identity for n=6, 7 canonical sequence
    for n in (6, 7):
        mod = 1 << n
        deg = mod >> 1
        seq = tuple([1 << k for k in range(n - 1)] + [(1 << (n - 1)) + 1])
        if deficit(seq, mod) != 1:
            fails += 1
        for r in (1, 2, 3, 4, 5, deg, mod - 1):
            poly = cyclo_fourier_product(seq, r, mod)
            want = [0] * deg
            want[0] = 2 if (r & 1) else 0
            if poly != want:
                fails += 1
            else:
                thm1_fourier_checks += 1

    # ------------------------------------------------------------------
    # 2. Theorem 2: Cyclotomic norm Phi_{2^s}(-1) = 2 (s=2..12) +
    #    Universal Fourier-Galois lower bound across ALL 21 Dyck profiles (n=2,3,4)
    # ------------------------------------------------------------------
    norm_checks = 0
    for s in range(2, 13):
        # Phi_{2^s}(X) = X^{2^{s-1}} + 1 -> Phi_{2^s}(-1) = (-1)^{2^{s-1}} + 1 = 2
        half = 1 << (s - 1)
        val = (1 if (half % 2 == 0) else -1) + 1
        if val != 2:
            fails += 1
        else:
            norm_checks += 1

    dyck_total = 0
    dyck_valid = 0
    dyck_tight = 0
    for n in (2, 3, 4):
        for prof in gen_dyck_profiles(n):
            dyck_total += 1
            ex = exact_min_deficit_for_profile(prof)
            lb = fourier_galois_lower_bound(prof)
            if lb <= ex:
                dyck_valid += 1
                if lb == ex:
                    dyck_tight += 1
            else:
                fails += 1

    # ------------------------------------------------------------------
    # 3. Theorem 3: Sharp all-odd exponential lower bound 2^{floor((n-1)/2)}
    #    Exact Z[i] verification + exact attainment for n=2, 3, 4, 5
    # ------------------------------------------------------------------
    all_odd_witnesses = {
        2: (1, 1),
        3: (1, 1, 3),
        4: (1, 3, 5, 7),
        5: (1, 3, 5, 7, 13),
    }
    all_odd_exact = 0
    for n, seq in all_odd_witnesses.items():
        mod = 1 << n
        lb = 1 << ((n - 1) // 2)
        d_wit = deficit(seq, mod)
        # Exact Z[i] product prod (1 + i^a)
        re_acc, im_acc = 1, 0
        for a in seq:
            # i^a: a%4==1 -> (1, 1); a%4==3 -> (1, -1)
            re_t = 1
            im_t = 1 if (a & 3) == 1 else -1
            re_acc, im_acc = (
                re_acc * re_t - im_acc * im_t,
                re_acc * im_t + im_acc * re_t,
            )
        l1_norm = abs(re_acc) + abs(im_acc)
        if d_wit != lb or l1_norm != 2 * lb:
            fails += 1
        else:
            all_odd_exact += 1

    # Exhaustive check that n=5 all-odd minimum deficit is indeed 4
    odds32 = [2 * k + 1 for k in range(16)]
    min_d5 = 32
    for rest in combinations_with_replacement(odds32, 4):
        d = deficit((1,) + rest, 32)
        if d < min_d5:
            min_d5 = d
    if min_d5 != 4:
        fails += 1

    # ------------------------------------------------------------------
    # 4. Negative Controls (negative_control=3/3)
    # ------------------------------------------------------------------
    negative_control = 0

    # NC1: All-odd (1,3,5,7) mod 16 has deficit 2 (not 1), and D_hat(4) = +4 != 0
    d_nc1 = deficit((1, 3, 5, 7), 16)
    f_nc1 = cyclo_fourier_product((1, 3, 5, 7), 4, 16)
    if d_nc1 == 2 and f_nc1[0] == 4 and all(c == 0 for c in f_nc1[1:]):
        negative_control += 1
    else:
        fails += 1

    # NC2: Perturbing canonical (1,2,4,9) mod 16 to (1,2,4,5) breaks deficit-1 (deficit=3)
    d_nc2 = deficit((1, 2, 4, 5), 16)
    if d_nc2 == 3:
        negative_control += 1
    else:
        fails += 1

    # NC3: Non-Dyck profile (0, 2, 1) mod 8 (m_0 = 0) has deficit 4 = FG lower bound
    lb_nc3 = fourier_galois_lower_bound((0, 2, 1))
    d_nc3 = deficit((2, 2, 4), 8)
    if lb_nc3 == 4 and d_nc3 == 4:
        negative_control += 1
    else:
        fails += 1

    if fails != 0:
        print(f"RESURRECTION_SUBSET_SUM_FAIL fails={fails}")
        sys.exit(1)

    print(
        "RESURRECTION_SUBSET_SUM_FOURIER_GALOIS_PASS "
        f"thm1_census={thm1_census_ok}/4 "
        f"thm1_fourier={thm1_fourier_checks} "
        f"norm_checks={norm_checks}/11 "
        f"dyck_profiles={dyck_valid}/{dyck_total}(tight={dyck_tight}/{dyck_total}) "
        f"all_odd_n2to5={all_odd_exact}/4(n5_min={min_d5}) "
        f"negative_control={negative_control}/3"
    )


if __name__ == "__main__":
    main()
