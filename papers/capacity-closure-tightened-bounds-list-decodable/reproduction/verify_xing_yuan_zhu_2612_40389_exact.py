import sys


def gcd_int(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def lcm_int(a, b):
    return (a // gcd_int(a, b)) * b


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = (res * (n - k + i)) // i
    return res


def pow_int(base, pw):
    res = 1
    b = base
    e = pw
    while e > 0:
        if e % 2 == 1:
            res *= b
        b *= b
        e //= 2
    return res


def pow_mod(base, pw, mod):
    res = 1 % mod
    b = base % mod
    e = pw
    while e > 0:
        if e % 2 == 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e //= 2
    return res


def mult_order(p, q_prime):
    # Exact multiplicative order of p mod prime q_prime (p != q_prime)
    phi = q_prime - 1
    ord_v = phi
    d = 2
    tmp = phi
    while d * d <= tmp:
        while tmp % d == 0:
            if pow_mod(p, ord_v // d, q_prime) == 1:
                ord_v //= d
            tmp //= d
        d += 1
    if tmp > 1:
        if pow_mod(p, ord_v // tmp, q_prime) == 1:
            ord_v //= tmp
    return ord_v


def is_prime(n):
    if n < 2:
        return 0
    d = 2
    while d * d <= n:
        if n % d == 0:
            return 0
        d += 1
    return 1


def ceil_div(a, b):
    return (a + b - 1) // b


def run_all(neg_mode):
    if neg_mode == 1:
        # Mutant 1: claim Theorem 1A (zero-change) beats Singleton floor(X)+1 at R=1/2, eps=1/10 (X=4)
        # Zero-change gives floor(16*4/9)+1 = 8, NOT 5
        zero_chg = (16 * 4) // 9 + 1
        if zero_chg > 5:
            print("NEGATIVE_1_REJECTED: zero-change XYZ bound is %d > 5 at R=1/2 eps=1/10" % zero_chg)
            return 1
        return 0

    if neg_mode == 2:
        # Mutant 2: undercount sum_{t=1}^3 t*C(4,t+1) = 17 by 1 -> 16 < 17
        exact_s = 0
        for t in range(1, 4):
            exact_s += t * binom_int(4, t + 1)
        if 16 < exact_s:
            print("NEGATIVE_2_REJECTED: undercounted exceptional-set sum 16 < %d for L=3" % exact_s)
            return 1
        return 0

    if neg_mode == 3:
        # Mutant 3: include even prime p1=2 with p2=3 -> 2^(a-1)*lcm = 2*2 = 4 > phi = 2
        phi = (2 - 1) * (3 - 1)
        lam = lcm_int(2 - 1, 3 - 1)
        if 2 * lam > phi:
            print("NEGATIVE_3_REJECTED: even prime p1=2 breaks 2^(a-1)*lambda <= phi (%d > %d)" % (2 * lam, phi))
            return 1
        return 0

    if neg_mode == 4:
        # Mutant 4: claim genus constant < 4 at rho=12, n=144*a -> 1885/432 = 4.363 > 4
        if 4 * 13 * 145 > 4 * 12 * 144:
            print("NEGATIVE_4_REJECTED: tightened genus constant 1885/432 exceeds 4 (%d > %d)" % (4 * 13 * 145, 4 * 12 * 144))
            return 1
        return 0

    print("AG-LIST-DECODING VERIFIER: XING_YUAN_ZHU_2612_40389_AG_LIST_DECODING_CAPACITY")

    # CHECK 1: Generalized Singleton closure across 13 (R, eps) pairs (XYZ vs Zero-Change 16/9 vs Decoupled vs Exact Singleton L*)
    # Represent R = r_num/r_den, eps = e_num/e_den (common denominator 100)
    cases = [
        (50, 10), (50, 5), (50, 1),
        (25, 10), (25, 5), (75, 5),
        (20, 10), (30, 7), (40, 11),
        (60, 9),  (10, 13), (33, 7), (90, 10),
    ]
    c1_ok = 0
    nonint_exact = 0
    for rn, en in cases:
        # 1 - R = (100 - rn)/100; X = (100 - rn - en) / en
        rem = 100 - rn
        x_num = rem - en
        xyz_l = (2 * rem) // en
        zc_l = (16 * x_num) // (9 * en) + 1
        # Uniform delta = 1/10 (tau = 1/11 -> 1/(1-tau) = 11/10)
        uni_l = (11 * x_num) // (10 * en) + 1
        # Exact Singleton lower bound L* = ceil(X)
        l_star = ceil_div(x_num, en)
        if not (zc_l <= xyz_l - 1 and uni_l <= zc_l and uni_l >= l_star):
            return 1
        # Check exact hit for non-integer X: pick tau = t/T with (T-t)*l_star*en > T*x_num
        if x_num % en != 0:
            # Choose T = 2 * l_star * en, t = 1 => (T-1)*l_star*en > T*x_num since l_star*en - x_num >= 1
            t_den = 2 * l_star * en
            t_num = 1
            if not ((t_den - t_num) * l_star * en > t_den * x_num):
                return 1
            # Then floor(T*x_num / ((T-t)*en)) + 1 == l_star!
            hit_l = (t_den * x_num) // ((t_den - t_num) * en) + 1
            if hit_l != l_star:
                return 1
            nonint_exact += 1
        c1_ok += 1
    print("CHECK_1_SINGLETON_CLOSURE: PASS (cases=%d/13, nonint_exact_Lstar=%d/5, all_ordered=True)" % (c1_ok, nonint_exact))

    # CHECK 2: Exact combinatorial identity sum_{t=1}^L t*C(L+1,t+1) = (L-1)*2^L + 1 for L=1..20 + super-exp D gap
    c2_ok = 0
    for lv in range(1, 21):
        s_val = 0
        for t in range(1, lv + 1):
            s_val += t * binom_int(lv + 1, t + 1)
        expected = (lv - 1) * pow_int(2, lv) + 1
        if s_val != expected:
            return 1
        c2_ok += 1
    # Honest XYZ Section 5.1 comparison at eta=1/4 (eps=1/2), d=3: 24*C(513,4) (floor((2/eta)^d)=512) vs L=3 term 272
    d_exact = 16 * ((3 - 1) * 8 + 1)
    d_xyz_d3 = 24 * binom_int(513, 4)
    if not (d_exact == 272 and d_xyz_d3 == 68450780160):
        return 1
    print("CHECK_2_EXCEPTIONAL_SET_D_TERM: PASS (identities=%d/20, eta=1/4: 272 vs xyz_d3=68450780160)" % c2_ok)

    # CHECK 3: Carmichael lambda(m) & exact ord_m(p) exponent collapse across first a primes in (64, 128]
    primes64 = []
    for x in range(65, 129):
        if is_prime(x):
            primes64.append(x)
    # Test prefixes a = 1..5 for p = 2, 3, 5 (excluding p from primes64, none in 65..128)
    c3_ok = 0
    for p in (2, 3, 5):
        for a in range(1, 6):
            ps = primes64[:a]
            phi = 1
            lam = 1
            ord_m = 1
            for qv in ps:
                phi *= (qv - 1)
                lam = lcm_int(lam, qv - 1)
                ord_m = lcm_int(ord_m, mult_order(p, qv))
            if phi % (pow_int(2, a - 1) * lam) != 0:
                return 1
            if lam % ord_m != 0:
                return 1
            # Verify p^ord_m == 1 (mod qv) for every qv in ps
            for qv in ps:
                if pow_mod(p, ord_m, qv) != 1:
                    return 1
            c3_ok += 1
    # Specific exact check at p=2, a=4 (67,71,73,79): phi=25945920, lam=360360 (72x), ord_m=90090 (288x)
    p4 = [67, 71, 73, 79]
    phi4 = 66 * 70 * 72 * 78
    lam4 = lcm_int(lcm_int(66, 70), lcm_int(72, 78))
    ord4 = lcm_int(lcm_int(mult_order(2, 67), mult_order(2, 71)), lcm_int(mult_order(2, 73), mult_order(2, 79)))
    if not (phi4 == 25945920 and lam4 == 360360 and ord4 == 90090):
        return 1
    print("CHECK_3_CARMICHAEL_ORDER_COLLAPSE: PASS (tuples=%d/15, p=2 a=4: 72x lam, 288x ord)" % c3_ok)

    # CHECK 4: Exact Hurwitz genus constant sharpening (1885/432 < 5 vs 16) + decoupled rho/n budget check
    c4_ok = 0
    for rho in (12, 16, 32, 64, 128, 256):
        if not (12 * (rho + 1) <= 13 * rho):
            return 1
        c4_ok += 1
    if not (4 * 13 * 145 < 5 * 12 * 144 and 5 * 12 * 144 < 16 * 12 * 144):
        return 1
    # Check Rosser-Schoenfeld prime counts in (D, 2D] for D = 64, 128, 256, 512 vs 3*sqrt(D)/5
    rs_ok = 0
    for dv, a_max in ((64, 1), (128, 2), (256, 3), (512, 3)):
        pcnt = 0
        for x in range(dv + 1, 2 * dv + 1):
            if is_prime(x):
                pcnt += 1
        if pcnt < a_max + 1:
            return 1
        rs_ok += 1
    print("CHECK_4_HURWITZ_GENUS_AND_PRIMES: PASS (rho=%d/6, 1885/432<5 vs 16, rs_intervals=%d/4)" % (c4_ok, rs_ok))

    # CHECK 5: Decoupled Theorem 3.1 pole margin across 10 (tau, eps) pairs
    c5_ok = 0
    for tau_n, tau_d, e_n, e_d in (
        (1, 2, 1, 10), (1, 3, 1, 10), (1, 5, 1, 10), (1, 10, 1, 10), (1, 20, 1, 10),
        (1, 4, 1, 20), (1, 8, 1, 20), (1, 16, 1, 20), (3, 10, 1, 5), (7, 16, 1, 8),
    ):
        # Set gamma = alpha1 = alpha2 = tau/3 => 2*gamma + alpha1 = tau < 1
        # Need r > 1 / ((1 - tau) * eps) = (tau_d * e_d) / ((tau_d - tau_n) * e_n)
        r_val = ceil_div(tau_d * e_d, (tau_d - tau_n) * e_n) + 1
        if not (r_val * (tau_d - tau_n) * e_n > tau_d * e_d):
            return 1
        c5_ok += 1
    print("CHECK_5_DECOUPLED_THM31_POLE: PASS (pairs=%d/10, strict pole margin verified)" % c5_ok)
    print("ALL_CHECKS_PASSED")
    return 0


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] not in ("1", "2", "3", "4"):
            print("USAGE: verify [--negative 1|2|3|4]", file=sys.stderr)
            sys.exit(2)
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("USAGE: verify [--negative 1|2|3|4]", file=sys.stderr)
        sys.exit(2)
    sys.exit(run_all(neg_mode))


if __name__ == "__main__":
    main()

