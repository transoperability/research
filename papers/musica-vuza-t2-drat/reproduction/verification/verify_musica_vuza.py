#!/usr/bin/env python3
"""
Standalone verifier for cyclic tiling exclusions and spectra.
Pure Python stdlib only + drat-trim binary verification. Zero third-party solvers, zero assert statements.
"""
import base64
import gzip
import json
from itertools import combinations, combinations_with_replacement, product, zip_longest
import math
import os
import subprocess
import sys
import tempfile


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def cyclotomic_poly(n: int):
    if n == 1:
        return [-1, 1]
    num = [0] * (n + 1)
    num[0] = -1
    num[n] = 1
    for d in range(1, n):
        if n % d == 0:
            den = cyclotomic_poly(d)
            q = [0] * (len(num) - len(den) + 1)
            rem = list(num)
            for k in range(len(q) - 1, -1, -1):
                c = rem[k + len(den) - 1] // den[-1]
                q[k] = c
                for j in range(len(den)):
                    rem[k + j] -= c * den[j]
            num = q
    return num


PHI_CACHE = {}


def get_phi(n: int):
    if n not in PHI_CACHE:
        PHI_CACHE[n] = cyclotomic_poly(n)
    return PHI_CACHE[n]


def poly_divides_phi(S_set, N: int, d: int) -> bool:
    phi = get_phi(d)
    deg = len(phi) - 1
    rem = [0] * N
    for x in S_set:
        rem[x % N] += 1
    for pos in range(N - 1, deg - 1, -1):
        c = rem[pos]
        if c != 0:
            for j in range(deg + 1):
                rem[pos - deg + j] -= c * phi[j]
    return all(v == 0 for v in rem)


def prime_factors(n: int):
    ps = []
    d = 2
    t = n
    while d * d <= t:
        if t % d == 0:
            ps.append(d)
            while t % d == 0:
                t //= d
        d += 1
    if t > 1:
        ps.append(t)
    return ps


def is_aperiodic(S_set, N: int) -> bool:
    s = set(x % N for x in S_set)
    for p in prime_factors(N):
        sh = N // p
        if all(((x + sh) % N) in s for x in s):
            return False
    return True


def case_keys(N, width=2):
    powers = tuple(d for d in range(2, N + 1) if N % d == 0 and len(prime_factors(d)) == 1)
    for size in range(1, len(powers)):
        for sb in combinations(powers, size):
            sa = set(powers) - set(sb)
            if len({prime_factors(d)[0] for d in sa}) != 3:
                continue
            for factors in combinations(sorted(sa), width):
                if len({prime_factors(d)[0] for d in factors}) == width:
                    yield (N, sb, math.prod(factors)), sorted(sa)


def compressed_remainders(L, orders, mass):
    """Pack exact signed coefficient vectors into integers with no zero aliases."""
    vectors = [[] for _ in range(L)]
    for d in orders:
        phi = get_phi(d)
        rem = [1] + [0] * (len(phi) - 2)
        for r in range(L):
            vectors[r].extend(rem)
            lead = rem[-1]
            rem = [0] + rem[:-1]
            rem = [v - lead * c for v, c in zip(rem, phi)]
    base = 1 + 2 * mass * max(abs(v) for vector in vectors for v in vector)
    weights = [base**i for i in range(len(vectors[0]))]
    return [sum(v * w for v, w in zip(vector, weights)) for vector in vectors]


def has_folded_mask(sb, d, mass):
    orders = (*sb, d)
    L = math.lcm(*orders)
    signatures = compressed_remainders(L, orders, mass)
    left_size = (mass - 1) // 2
    left = {sum(values) for values in combinations_with_replacement(signatures, left_size)}
    return any(-signatures[0] - sum(values) in left
               for values in combinations_with_replacement(signatures, mass - 1 - left_size))


def table1_cnf_lines(N, rhythm):
    """The exact-cover clauses, then a disagreement witness for each prime shift."""
    shifts = [N // p for p in prime_factors(N)]
    variables = N + sum(N - shift for shift in shifts)
    clauses = 1 + N * (1 + math.comb(len(rhythm), 2)) + sum(2 * (N - shift) + 1 for shift in shifts)
    yield f"p cnf {variables} {clauses}"
    yield "1 0"
    for r in range(N):
        choices = sorted((r - a) % N + 1 for a in rhythm)
        yield " ".join(map(str, choices)) + " 0"
        for u, v in combinations(choices, 2):
            yield f"{-u} {-v} 0"
    aux = N + 1
    for shift in shifts:
        start = aux
        for u in range(1, N - shift + 1):
            v = u + shift
            yield f"{-aux} {u} {v} 0"
            yield f"{-aux} {-u} {-v} 0"
            aux += 1
        yield " ".join(map(str, range(start, aux))) + " 0"


TABLE1 = {
    1050: [0, 15, 30, 35, 45, 60, 70, 75, 90, 105],
    2310: [0, 5, 6, 10, 12, 18, 24, 26, 30, 31, 36],
    6300: [0, 2, 4, 5, 6, 7, 8, 10, 12, 350, 352, 354, 355, 356, 357, 358, 360, 362],
}


def check_drat(cnf_txt: str, drat_b64: str, tmpdir: str, tag: str) -> bool:
    cnf_p = os.path.join(tmpdir, f"{tag}.cnf")
    drat_p = os.path.join(tmpdir, f"{tag}.drat")
    with open(cnf_p, "w") as f:
        f.write(cnf_txt)
    with open(drat_p, "wb") as f:
        f.write(base64.b64decode(drat_b64))
    res = subprocess.run(["drat-trim", cnf_p, drat_p], capture_output=True, text=True)
    return (res.returncode == 0) and ("s VERIFIED" in res.stdout)


def check_tiling_and_spectrum(N: int, A, B, Lambda, expected_SA) -> bool:
    # 1. Bijection A + B = Z_N
    if (not A or not B or not set(A).issubset(range(N)) or not set(B).issubset(range(N))
            or len(A) * len(B) != N):
        return False
    cov = [0] * N
    for a in A:
        for b in B:
            cov[(a + b) % N] += 1
    if any(c != 1 for c in cov):
        return False
    # 2. Aperiodicity of both A and B (Vuza canon)
    if not is_aperiodic(A, N) or not is_aperiodic(B, N):
        return False
    # 3. Cyclotomic (T1) and (T2), including products of three powers.
    divs = [d for d in range(2, N + 1) if N % d == 0]
    R_A = None
    for factor in (A, B):
        divisors = {d for d in divs if poly_divides_phi(factor, N, d)}
        powers = sorted(d for d in divisors if len(prime_factors(d)) == 1)
        if math.prod(prime_factors(d)[0] for d in powers) != len(factor):
            return False
        for k in range(2, len(powers) + 1):
            for selection in combinations(powers, k):
                if len({prime_factors(d)[0] for d in selection}) == k and math.prod(selection) not in divisors:
                    return False
        if factor is A:
            if powers != sorted(expected_SA):
                return False
            R_A = divisors

    # 4. Compare to Laba's construction and verify exact Fourier orthogonality.
    bases = [prime_factors(d)[0] for d in expected_SA]
    constructed = {
        sum(digit * (N // order) for digit, order in zip(digits, expected_SA)) % N
        for digits in product(*(range(base) for base in bases))
    }
    if len(Lambda) != len(A) or set(Lambda) != constructed or len(constructed) != len(A):
        return False
    return all(N // math.gcd(N, b - a) in R_A for a, b in combinations(Lambda, 2))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    cpath = os.path.join(here, "musica_vuza_t2_certs.json.gz")
    if not os.path.exists(cpath):
        cpath = os.path.join(os.path.dirname(here), "witnesses", "musica_vuza_t2_certs.json.gz")
    if not os.path.exists(cpath):
        cpath = os.path.join(os.path.dirname(here), "verification", "musica_vuza_t2_certs.json.gz")
    with gzip.open(cpath, "rt") as f:
        data = json.load(f)

    t2_certs = data["t2_drat_certs"]
    lean_dis = data["lean_discharged"]
    t1_certs = data["table1_certs"]
    vuza_certs = data["vuza_spectral_certs"]

    if len(t2_certs) != 54 or len(lean_dis) != 2:
        fail(f"unexpected Part A split: drat={len(t2_certs)}, lean={len(lean_dis)}")

    expected = dict(case_keys(120))
    expected.update(case_keys(180))
    actual = {}
    for entry in t2_certs + lean_dis:
        N, sb, d = entry["N"], tuple(sorted(entry["sb"])), entry["fd"]
        key = (N, sb, d)
        if key in actual or key not in expected:
            fail(f"Unexpected or duplicate case: {key}")
        actual[key] = entry
        mass = math.prod(prime_factors(q)[0] for q in sb)
        if sorted(entry["sa"]) != expected[key] or entry["mB"] != mass:
            fail(f"Incorrect partition or complement size: {key}")
        if "L" in entry and entry["L"] != math.lcm(*sb, d):
            fail(f"Incorrect folding modulus: {key}")
        if has_folded_mask(sb, d, mass):
            fail(f"Independent folded enumeration found a mask: {key}")
    if actual.keys() != expected.keys() or len(expected) != 56:
        fail("Incomplete two-prime key coverage")
    three_prime_counts = {}
    for N in (120, 180):
        cases = list(case_keys(N, width=3))
        three_prime_counts[N] = len(cases)
        for (_, sb, d), _ in cases:
            mass = math.prod(prime_factors(q)[0] for q in sb)
            if has_folded_mask(sb, d, mass):
                fail(f"Independent enumeration found a three-prime mask: {(N, sb, d)}")
    if three_prime_counts != {120: 9, 180: 12}:
        fail(f"Unexpected three-prime case counts: {three_prime_counts}")
    arithmetic = {(e["N"], tuple(e["sb"]), e["fd"], e["lean_theorem"]) for e in lean_dis}
    if arithmetic != {
        (180, (4, 9), 10, "obstruct_mB6_phi4_phi10"),
        (180, (4, 9), 15, "obstruct_mB6_phi9_phi15"),
    }:
        fail("Unexpected arithmetic case mapping")

    if sorted(x["N"] for x in vuza_certs) != [72, 108, 120, 144, 180, 180]:
        fail("Unexpected Vuza spectral orders")
    short_first, long_first = sorted((x for x in vuza_certs if x["N"] == 180), key=lambda x: len(x["A"]))
    if (len(short_first["A"]) != 6 or len(short_first["B"]) != 30
            or set(short_first["A"]) != set(long_first["B"])
            or set(short_first["B"]) != set(long_first["A"])):
        fail("The order-180 certificates must exchange the same two factors")
    if sorted(x["N"] for x in t1_certs) != list(TABLE1):
        fail("Table 1 orders mismatch")
    for entry in t1_certs:
        N, rhythm = entry["N"], entry["A"]
        if rhythm != TABLE1[N]:
            fail(f"Table 1 rhythm mismatch at order {N}")
        if any(a != b for a, b in zip_longest(table1_cnf_lines(N, rhythm), entry["cnf"].splitlines())):
            fail(f"Regenerated Table 1 clauses differ from the archive at order {N}")

    with tempfile.TemporaryDirectory() as tmpdir:
        # 1. Verify all 54 DRAT proofs for Z_120 (24) and Z_180 (30)
        part_a_ok = 0
        seen_keys = set()
        for idx, entry in enumerate(t2_certs):
            key = (entry["N"], tuple(entry["sb"]), entry["fd"])
            if key in seen_keys:
                fail(f"duplicate Part A entry {key}")
            seen_keys.add(key)
            # Sanity check CNF header and forced 0 in B unit clause "1 0"
            if "\n1 0\n" not in entry["cnf"]:
                fail(f"missing unit 0-in-B clause in {key}")
            if not check_drat(entry["cnf"], entry["drat_b64"], tmpdir, f"pa_{idx}"):
                fail(f"DRAT verification failed for {key}")
            part_a_ok += 1

        # 2. Verify all 3 Table 1 aperiodic DRAT proofs (1050, 2310, 6300)
        t1_ok = 0
        for idx, entry in enumerate(t1_certs):
            if not check_drat(entry["cnf"], entry["drat_b64"], tmpdir, f"t1_{idx}"):
                fail(f"Table 1 DRAT failed for N={entry['N']}")
            t1_ok += 1

        # 3. Verify all 6 Vuza + Fuglede spectral pairs (72, 108, 120, 144, 180x2)
        vuza_ok = 0
        for vc in vuza_certs:
            if not check_tiling_and_spectrum(vc["N"], vc["A"], vc["B"], vc["Lambda"], vc["S_A"]):
                fail(f"Vuza/Spectral verification failed for N={vc['N']} S_A={vc['S_A']}")
            vuza_ok += 1

        # 4. Positive control: square-free Z_30 tile A={0,1,2,15,16,17} tiles with periodic B={0,3,6,9,12} and is spectral
        pos_ok = False
        A_pos, B_pos, L_pos = [0, 1, 2, 15, 16, 17], [0, 3, 6, 9, 12], [0, 10, 20, 15, 25, 5]
        cov_pos = [0] * 30
        for a in A_pos:
            for b in B_pos:
                cov_pos[(a + b) % 30] += 1
        if all(c == 1 for c in cov_pos) and not is_aperiodic(A_pos, 30):
            pos_ok = all(poly_divides_phi(A_pos, 30, 30 // math.gcd(30, b - a))
                         for a, b in combinations(L_pos, 2))
        if not pos_ok:
            fail("Positive control Z_30 failed")

        # 5. Negative controls 1-3 (-O immune)
        # Negative control 1: mutate Vuza N=180 tile A -> breaks tiling & spectrum
        vc0 = vuza_certs[4]
        bad_A = list(vc0["A"])
        bad_A[1] = (bad_A[1] + 1) % vc0["N"]
        if check_tiling_and_spectrum(vc0["N"], bad_A, vc0["B"], vc0["Lambda"], vc0["S_A"]):
            fail("Negative control 1 failed to catch mutated Vuza tile")

        # Negative control 2: mutate spectrum element -> breaks Fourier orthogonality
        bad_L = list(vc0["Lambda"])
        bad_L[1] = (bad_L[1] + 1) % vc0["N"]
        if check_tiling_and_spectrum(vc0["N"], vc0["A"], vc0["B"], bad_L, vc0["S_A"]):
            fail("Negative control 2 failed to catch mutated Fuglede spectrum")

        # Negative control 3: mutate CNF unit clause in Table 1 DRAT -> drat-trim must reject
        bad_cnf = t1_certs[0]["cnf"].replace("\n1 0\n", "\n-1 0\n", 1)
        if check_drat(bad_cnf, t1_certs[0]["drat_b64"], tmpdir, "neg_drat"):
            fail("Negative control 3 failed to reject tampered CNF against DRAT")

    print(
        f"MUSICA VUZA T2 FUGLEDE VERIFIED: "
        f"z120_z180_drat={part_a_ok}/54 lean_obstructions={len(lean_dis)}/2 "
        f"table1_drat={t1_ok}/3 vuza_spectral={vuza_ok}/6 positive_controls=1/1 negative_controls=3/3 "
        f"folded={len(actual)}/56 three_prime=21/21 table1_cnf=3/3 laba=6/6"
    )


if __name__ == "__main__":
    main()
