#!/usr/bin/env python3
"""Independent recomputation of the MOV embedding-degree certificate.

Shares no code with verification/verify_pairing_mov_embedding.py:
  * point counts by summing Legendre symbols (Euler criterion) over ALL p abscissae,
    rather than by any trace or character-sum shortcut;
  * primality by Miller-Rabin over twelve bases;
  * multiplicative order by factorising r-1 with trial division and reducing, plus a
    minimality sweep over EVERY proper divisor of the order (the checker tests k/2 only).

Run: /usr/bin/python3 -I -B -O verification/indep_mov_embedding.py
"""
import time


def isprime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def count_points(a, b, p):
    s = 0
    for x in range(p):
        f = (x * x * x + a * x + b) % p
        if f:
            s += 1 if pow(f, (p - 1) // 2, p) == 1 else -1
    return p + 1 + s


def factor(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def mult_order(base, mod):
    m = mod - 1
    for q in set(factor(m)):
        while m % q == 0 and pow(base, m // q, mod) == 1:
            m //= q
    return m


def divisors(n):
    return [d for d in range(1, n) if n % d == 0]


def main():
    t0 = time.time()

    p1, r1 = 65011, 16253
    n1 = count_points(1, 0, p1)
    k1 = mult_order(p1, r1)
    print(f"SS  p={p1} p%4={p1 % 4} p_prime={isprime(p1)} N={n1} p+1={p1 + 1} "
          f"t={p1 + 1 - n1} r={r1} r_prime={isprime(r1)} r=(p+1)/4={(p1 + 1) // 4} "
          f"N%r={n1 % r1} k={k1} p^k%r={pow(p1, k1, r1)}")

    p2, r2 = 65521, 65437
    n2 = count_points(7, 29, p2)
    k2 = mult_order(p2, r2)
    disc = (4 * 7 ** 3 + 27 * 29 ** 2) % p2
    print(f"ORD p={p2} p%4={p2 % 4} p_prime={isprime(p2)} N={n2} r_prime={isprime(n2)} "
          f"t={p2 + 1 - n2} k={k2} disc={disc} ratio={k2 / k1} "
          f"r-1={factor(r2 - 1)}")
    ds = divisors(k2)
    print(f"MIN k2={k2} proper_divisors={len(ds)} violating={[d for d in ds if pow(p2, d, r2) == 1]}")

    n_neg = count_points(1, 0, 65521)
    print(f"NEG1 same equation p=65521: N={n_neg} t={65522 - n_neg} supersingular={n_neg == 65522}")
    print(f"NEG2 k=1 holds for SS: {pow(p1, 1, r1) == 1}")
    print(f"NEG3 k/2 holds for ORD: {pow(p2, k2 // 2, r2) == 1}")

    ok = (n1 == p1 + 1 and k1 == 2 and n2 == 65437 and isprime(65437)
          and k2 == 16359 and not [d for d in ds if pow(p2, d, r2) == 1] and n_neg != 65522)
    if not ok or n_neg != 65344 or len(ds) != 15 or disc != 24079:
        raise SystemExit("Curve arithmetic certificate mismatch")
    print(f"INDEP_MOV_DONE all_match={ok} wall={time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
