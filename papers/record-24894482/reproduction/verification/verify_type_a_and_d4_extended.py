import json
import math
import os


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


def verify_psl():
    primes = primes_below(100)
    triples = 0
    exceptions = []
    ineq_fails = []
    for p in primes:
        for f in range(1, 9):
            q = p ** f
            if q > 10 ** 6:
                break
            for n in range(3, 31):
                triples += 1
                d = math.gcd(n, q - 1)
                M = (q ** n - 1) // (q - 1)
                N = M // d
                Q = {pow(q, j, N) for j in range(n)}
                hits = [
                    (k, s)
                    for k in range(f)
                    for s in (1, -1)
                    if (s * pow(p, k, N)) % N in Q
                ]
                if hits != [(0, 1)]:
                    exceptions.append((n, q, p, f, N, hits))
                if N <= 1 or (N - 1) ** 2 <= q ** n:
                    ineq_fails.append((n, q, N))
    return triples, exceptions, ineq_fails


def verify_psu():
    primes = primes_below(100)
    triples = 0
    exceptions = []
    ineq_fails = []
    for p in primes:
        for f in range(1, 9):
            q = p ** f
            if q > 10 ** 6:
                break
            for n in range(3, 31):
                if n == 3 and q == 2:
                    continue
                triples += 1
                m = n if (n % 2 == 1) else (n - 1)
                M = (q ** m + 1) // (q + 1) if n == m else (q ** m + 1)
                d = math.gcd(n, q + 1)
                N = M // d
                neg_q = (-q) % N
                Q = {pow(neg_q, j, N) for j in range(2 * m)}
                hits = [k for k in range(2 * f) if pow(p, k, N) in Q]
                if hits != [0]:
                    exceptions.append((n, q, p, f, m, N, hits))
                if N <= 1 or (N - 1) ** 3 <= q ** m:
                    ineq_fails.append((n, q, m, N))
    return triples, exceptions, ineq_fails


def orbit_sizes_from_fusion(fusion_list):
    counts = {}
    for x in fusion_list:
        counts[x] = counts.get(x, 0) + 1
    hist = {}
    for sz in counts.values():
        hist[sz] = hist.get(sz, 0) + 1
    return counts, hist


def verify_d4_fusion(path):
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    o8_2 = data["inputs"]["O8+(2)"]
    c2_2, h2_2 = orbit_sizes_from_fusion(o8_2["to_order_2"])
    _, h2_full = orbit_sizes_from_fusion(o8_2["full"])
    w2 = data["result"]["O8+(2)"]["witness"]
    w2_orbits = [o8_2["full"][i - 1] for i in w2]
    w2_inv_sizes = [c2_2[o8_2["to_order_2"][i - 1]] for i in w2]

    o8_3 = data["inputs"]["O8+(3)"]
    c3_2, _ = orbit_sizes_from_fusion(o8_3["to_order_2"])
    c3_4, _ = orbit_sizes_from_fusion(o8_3["to_order_4"])
    _, h3_full = orbit_sizes_from_fusion(o8_3["full"])
    w3 = data["result"]["O8+(3)"]["witness"]
    w3_orbits = [o8_3["full"][i - 1] for i in w3]
    w3_inv_sizes = [c3_2[o8_3["to_order_2"][i - 1]] for i in w3]

    orb1 = [i for i, v in enumerate(o8_3["full"], 1) if v == w3_orbits[0]]
    orb2 = [i for i, v in enumerate(o8_3["full"], 1) if v == w3_orbits[1]]
    orb1_inv_fix = [i for i in orb1 if c3_2[o8_3["to_order_2"][i - 1]] == 1]
    orb2_inv_fix = [i for i in orb2 if c3_2[o8_3["to_order_2"][i - 1]] == 1]
    orb1_4_fix = [i for i in orb1 if c3_4[o8_3["to_order_4"][i - 1]] == 1]
    orb2_4_fix = [i for i in orb2 if c3_4[o8_3["to_order_4"][i - 1]] == 1]

    return {
        "o8_2_classes": len(o8_2["full"]),
        "o8_2_full_hist": h2_full,
        "o8_2_witness": w2,
        "o8_2_distinct_orbits": w2_orbits[0] != w2_orbits[1],
        "o8_2_inv_fiber_sizes": w2_inv_sizes,
        "o8_3_classes": len(o8_3["full"]),
        "o8_3_full_hist": h3_full,
        "o8_3_witness": w3,
        "o8_3_distinct_orbits": w3_orbits[0] != w3_orbits[1],
        "o8_3_inv_fiber_sizes": w3_inv_sizes,
        "o8_3_orb1_inv_fix": orb1_inv_fix,
        "o8_3_orb2_inv_fix": orb2_inv_fix,
        "o8_3_orb1_ord4_fix": orb1_4_fix,
        "o8_3_orb2_ord4_fix": orb2_4_fix,
    }


def main():
    psl_n, psl_exc, psl_ineq = verify_psl()
    psu_n, psu_exc, psu_ineq = verify_psu()
    d4_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "data",
        "d4_fusion_certificate.json",
    )
    d4 = verify_d4_fusion(d4_path)

    ok = (
        psl_n == 2884
        and len(psl_exc) == 1
        and psl_exc[0][0] == 3
        and psl_exc[0][1] == 4
        and psu_n == 2883
        and len(psu_exc) == 0
        and d4["o8_2_distinct_orbits"]
        and d4["o8_2_inv_fiber_sizes"] == [1, 2]
        and d4["o8_3_distinct_orbits"]
        and d4["o8_3_inv_fiber_sizes"] == [1, 2]
        and len(d4["o8_3_orb1_inv_fix"]) == 2
        and len(d4["o8_3_orb2_inv_fix"]) == 2
        and len(d4["o8_3_orb1_ord4_fix"]) == 0
        and len(d4["o8_3_orb2_ord4_fix"]) == 0
    )

    print("PSL_TRIPLES:", psl_n, "PSL_EXC:", psl_exc, "PSL_INEQ_FAILS:", psl_ineq)
    print("PSU_TRIPLES:", psu_n, "PSU_EXC:", psu_exc, "PSU_INEQ_FAILS:", psu_ineq)
    print("D4_CHECK:", json.dumps(d4, sort_keys=True))
    print("ALL_OK:", ok)
    if not ok or psl_ineq != [(3, 4, 7), (3, 7, 19)] or psu_ineq:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
