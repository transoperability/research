#!/usr/bin/env python3
"""Exact integer Walsh and algebraic degree checks for six Boolean tables."""
import time


def fail(msg):
    raise RuntimeError("BOOL8_FRONTIER_FAIL: " + msg)


def popcount(x):
    return bin(x).count("1")


def parity(x):
    return popcount(x) & 1


def fwht_walsh(tt):
    """Exact integer Walsh-Hadamard transform W_f(u) = sum_x (-1)^(f(x) ^ (u.x))."""
    N = len(tt)
    W = [1 if bit == 0 else -1 for bit in tt]
    h = 1
    while h < N:
        step = h << 1
        for i in range(0, N, step):
            for j in range(i, i + h):
                u = W[j]
                v = W[j + h]
                W[j] = u + v
                W[j + h] = u - v
        h = step
    return W


def anf_degree(tt):
    """Exact algebraic degree via fast Mobius transform over GF(2)."""
    N = len(tt)
    c = list(tt)
    h = 1
    while h < N:
        step = h << 1
        for i in range(0, N, step):
            for j in range(i, i + h):
                c[j + h] ^= c[j]
        h = step
    deg = 0
    for u, coeff in enumerate(c):
        if coeff:
            w = popcount(u)
            if w > deg:
                deg = w
    return deg


def analyze_bool(name, tt, expected_t):
    N = len(tt)
    if N != 256:
        fail(f"{name}: length {N} != 256")
    wt = sum(tt)
    W = fwht_walsh(tt)
    # Exact Parseval check: sum W(u)^2 == 2^(2n) == 65536
    if sum(w * w for w in W) != N * N:
        fail(f"{name}: Parseval identity violated")
    max_abs_w = max(abs(w) for w in W)
    nl = (N - max_abs_w) // 2
    deg = anf_degree(tt)
    # Exact resiliency order t: largest t >= 0 such that W(u) == 0 for all wt(u) <= t; -1 if unbalanced
    res_order = -1
    if W[0] == 0:
        res_order = 0
        for order in range(1, 9):
            if all(W[u] == 0 for u in range(N) if popcount(u) <= order):
                res_order = order
            else:
                break
    if res_order != expected_t:
        fail(f"{name}: resiliency {res_order} != expected {expected_t}")
    # Siegenthaler bound: for t >= 0, deg <= n - t - 1
    if expected_t >= 0 and deg > 8 - expected_t - 1:
        fail(f"{name}: Siegenthaler bound violated deg={deg} > {8 - expected_t - 1}")
    # Sarkar-Maitra divisibility: for t >= 1, 2^(t+2) | W(u) for all u
    if expected_t >= 1:
        div = 1 << (expected_t + 2)
        if any(w % div != 0 for w in W):
            fail(f"{name}: Sarkar-Maitra divisibility by {div} violated")
    spec = {}
    for w in W:
        aw = abs(w)
        spec[aw] = spec.get(aw, 0) + 1
    return {"wt": wt, "nl": nl, "deg": deg, "t": res_order, "spec": dict(sorted(spec.items()))}


def build_mm_bent_8():
    # f(x, y) = (x . y) over F_2^4 x F_2^4, where x = low 4 bits, y = high 4 bits
    return [parity((z & 0xF) & (z >> 4)) for z in range(256)]


def build_dobbertin_balanced_nl116():
    # Dobbertin (1994) normal-bent modification on F_2^4 x F_2^4:
    # For y != 0: f(x, y) = x . y (15 distinct nonzero linear functions, each balanced on x)
    # For y == 0: replace constant 0 on the 4-dim flat {y=0} with a 4-var balanced function g(x) of NL=4
    # (specifically a 4-var bent modified on 2-dim flat -> 4-var balanced with NL=4: wt=8, |W_g| in {0, 8})
    # Wait: 4-var balanced function max NL is 4 (e.g., g(x0,x1,x2,x3) = x0*x1 ^ x2 ^ (x0*x2*x3) etc.).
    # Better: use Dobbertin's exact recursive construction:
    # On 4-var: y'=(x2,x3), x'=(x0,x1): for y'!=0, x'.y'; for y'==0, x0 (balanced 2-var linear -> |W_g|<=8, NL=4!)
    g4 = []
    for x in range(16):
        xp = x & 3
        yp = x >> 2
        if yp != 0:
            g4.append(parity(xp & yp))
        else:
            g4.append(xp & 1)
    tt = []
    for z in range(256):
        x = z & 0xF
        y = z >> 4
        if y != 0:
            tt.append(parity(x & y))
        else:
            tt.append(g4[x])
    return tt


def build_mm_resilient(t):
    # Split 8 = k + m with m = 5 - t, k = 3 + t? Wait:
    # Need injective phi: F_2^m -> {v in F_2^k : wt(v) >= t + 1}.
    # t=1: k=4, m=4 -> |{v in F_2^4 : wt>=2}| = 6+4+1 = 11 < 16! Wait: for t=1, NL=112 uses k=5, m=3!
    # Check k=5, m=3: |{v in F_2^5 : wt>=2}| = 10+10+5+1 = 26 >= 8 -> injective -> |W| in {0, 32} -> NL=112!
    # For t=2: k=5, m=3 -> |{v in F_2^5 : wt>=3}| = 10+5+1 = 16 >= 8 -> injective -> |W| in {0, 32} -> NL=112!
    # For t=3: k=6, m=2 -> |{v in F_2^6 : wt>=4}| = 15+6+1 = 22 >= 4 -> injective -> |W| in {0, 64} -> NL=96!
    # For t=4: k=7, m=1 -> |{v in F_2^7 : wt>=5}| = 21+7+1 = 29 >= 2 -> injective -> |W| in {0, 128} -> NL=64!
    splits = {1: (5, 3), 2: (5, 3), 3: (6, 2), 4: (7, 1)}
    k, m = splits[t]
    candidates = [v for v in range(1 << k) if popcount(v) >= t + 1]
    phi = candidates[: (1 << m)]
    mask_x = (1 << k) - 1
    tt = []
    for z in range(256):
        x = z & mask_x
        y = z >> k
        tt.append(parity(phi[y] & x))
    return tt


def main():
    t0 = time.time()
    witnesses = [
        ("BENT", build_mm_bent_8(), -1, 120, 120, 2, {16: 256}),
        ("BALANCED_T0", build_dobbertin_balanced_nl116(), 0, 128, 116, 7,
         {0: 16, 8: 16, 12: 64, 16: 80, 20: 64, 24: 16}),
        ("RESILIENT_T1", build_mm_resilient(1), 1, 128, 112, 4, {0: 192, 32: 64}),
        ("RESILIENT_T2", build_mm_resilient(2), 2, 128, 112, 4, {0: 192, 32: 64}),
        ("RESILIENT_T3", build_mm_resilient(3), 3, 128, 96, 3, {0: 240, 64: 16}),
        ("RESILIENT_T4", build_mm_resilient(4), 4, 128, 64, 2, {0: 252, 128: 4}),
    ]
    summary_parts = []
    for name, table, order, weight, nl, degree, spec in witnesses:
        expected = {"t": order, "wt": weight, "nl": nl, "deg": degree, "spec": spec}
        result = analyze_bool(name, table, order)
        if result != expected:
            fail(f"{name}: expected {expected}, got {result}")
        print(f"BOOL8={name} wt={weight} t={order} NL={nl} deg={degree} |W|={spec}")
        summary_parts.append(f"{name}:t{order}_NL{nl}_d{degree}")

    # Three callable negative controls
    # NEGCTRL 1: Flipping 1 bit of Dobbertin balanced NL=116 destroys balancedness (W[0] != 0)
    bad_bal = build_dobbertin_balanced_nl116()
    bad_bal[0] ^= 1
    if fwht_walsh(bad_bal)[0] == 0:
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Linear function f(z) = z & 1 has NL == 0
    lin_tt = [z & 1 for z in range(256)]
    if analyze_bool("LIN", lin_tt, 0)["nl"] != 0:
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3: Adding a weight-1 vector to phi in t=1 breaks 1-resiliency
    bad_r1 = [parity((1 if (z >> 5) == 0 else (3 + (z >> 5))) & (z & 31)) for z in range(256)]
    W_bad = fwht_walsh(bad_r1)
    if all(W_bad[u] == 0 for u in range(256) if popcount(u) <= 1):
        fail("NEGCTRL 3 failed")

    print(
        f"BOOL8_FRONTIER_CERT_PASS {' '.join(summary_parts)} negctrl=3 time={time.time()-t0:.3f}s"
    )


if __name__ == "__main__":
    main()
