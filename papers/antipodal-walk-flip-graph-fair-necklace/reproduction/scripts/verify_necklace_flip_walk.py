#!/usr/bin/env python3
"""Exact integer verifier for:
"An Antipodal Walk in the Flip Graph of Fair Necklace Bisections with k+1 Cuts".

Standard library only; zero floating-point operations; zero assert statements.
Checks:
  1. Explicit length-7 antipodal walk in G_3(N_0) on N_0 = a^6 b^2 a^2 and
     non-existence of any antipodal walk in G_2(N_0).
  2. Explicit length-14 antipodal walk in G_5(N_1) on the k=4, n=20
     double-gadget N_1 = a^6 b^2 a^2 c^6 d^2 c^2.
  3. Exhaustive check of all 1,359 canonical k=2 necklaces for n in {4,6,8,10,12}.
  4. Exhaustive check of all 225 canonical k=3 necklaces for n in {6,8}.
  5. Negative-control mode (--negative): injects 4 corruptions across Checks 1-4
     and exits with status 2.
"""
import itertools
import sys
from collections import deque


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILED: " + msg)


def cuts_of_mask(mask, n):
    x = mask ^ (mask >> 1)
    return bin(x & ((1 << (n - 1)) - 1)).count("1")


def has_antipodal_walk(neck, k, r):
    n = len(neck)
    by_col = [[] for _ in range(k)]
    for idx, ch in enumerate(neck):
        by_col[ch].append(idx)
    col_choices = [list(itertools.combinations(g, len(g) // 2)) for g in by_col]
    verts = set()
    for prod in itertools.product(*col_choices):
        mask = 0
        for tup in prod:
            for idx in tup:
                mask |= (1 << idx)
        if cuts_of_mask(mask, n) <= r:
            verts.add(mask)
    if not verts:
        return False
    full = (1 << n) - 1
    visited = set()
    for start in verts:
        if start in visited:
            continue
        comp = {start}
        q = deque([start])
        visited.add(start)
        while q:
            u = q.popleft()
            for g in by_col:
                in_a = [i for i in g if (u >> i) & 1]
                in_b = [i for i in g if not ((u >> i) & 1)]
                for i in in_a:
                    bit_i = 1 << i
                    for j in in_b:
                        v = u ^ bit_i ^ (1 << j)
                        if v in verts and v not in visited:
                            visited.add(v)
                            comp.add(v)
                            q.append(v)
        if (start ^ full) in comp:
            return True
    return False


def check_explicit_walk(neck, k, r, walk):
    n = len(neck)
    full = (1 << n) - 1
    by_col = [[] for _ in range(k)]
    for idx, ch in enumerate(neck):
        by_col[ch].append(idx)
    if (walk[0] ^ full) != walk[-1]:
        return False, "walk endpoints not complements"
    for m in walk:
        if cuts_of_mask(m, n) > r:
            return False, "cuts exceeded"
        for g in by_col:
            cnt = sum(1 for i in g if (m >> i) & 1)
            if cnt != len(g) // 2:
                return False, "not fair"
    for a, b in zip(walk, walk[1:]):
        diff = a ^ b
        if bin(diff).count("1") != 2:
            return False, "not a 2-bead flip"
        bits = [i for i in range(n) if (diff >> i) & 1]
        if neck[bits[0]] != neck[bits[1]]:
            return False, "flip across different colours"
        if ((a >> bits[0]) & 1) == ((a >> bits[1]) & 1):
            return False, "not opposite sides"
    return True, "ok"


def run_negative_controls():
    caught = 0
    # Trap 1: falsely require antipodal walk in G_2(N_0)
    n0 = [0] * 6 + [1] * 2 + [0] * 2
    if not has_antipodal_walk(n0, 2, 2):
        print("NEG_TRAP1_CHECK1: CAUGHT | G_2(N_0) has no antipodal walk")
        caught += 1

    # Trap 2: corrupt walk_n0 with a cross-colour 2-bead swap
    walk_n0_bad = [899, 899 ^ (1 << 0) ^ (1 << 6), 124]
    ok, reason = check_explicit_walk(n0, 2, 3, walk_n0_bad)
    if not ok:
        print("NEG_TRAP2_CHECK2: CAUGHT | corrupted N_0 walk rejected (" + reason + ")")
        caught += 1

    # Trap 3: corrupt N_1 walk cut bound from 5 to 4
    walk_n0 = [899, 391, 143, 79, 103, 115, 121, 124]
    n1 = [0] * 6 + [1] * 2 + [0] * 2 + [2] * 6 + [3] * 2 + [2] * 2
    comp_walk_n0 = [1023 ^ m for m in walk_n0]
    walk_n1 = [m | (124 << 10) for m in walk_n0] + [124 | (m << 10) for m in comp_walk_n0[1:]]
    ok, reason = check_explicit_walk(n1, 4, 4, walk_n1)
    if not ok:
        print("NEG_TRAP3_CHECK3: CAUGHT | N_1 walk rejected at cap r=4 (" + reason + ")")
        caught += 1

    # Trap 4: corrupt k=3 cut cap to r=3 on a known G_3-failing necklace aabbccbb? Wait: use a^2 b^2 c^2 b^2? Check n=8 k=3 first failing necklace.
    n3_fail = [0, 0, 1, 1, 0, 2, 2, 0]
    if not has_antipodal_walk(n3_fail, 3, 3):
        print("NEG_TRAP4_CHECK4: CAUGHT | k=3 n=8 necklace aabbacca fails in G_3")
        caught += 1

    require(caught == 4, "expected 4 negative traps caught")
    print("NEGATIVE_CONTROL: PASS (4/4 corruptions caught across Checks 1-4; expected exit 2)")
    sys.exit(2)


def main():
    if "--negative" in sys.argv:
        run_negative_controls()

    # Check 1: N_0 = a^6 b^2 a^2
    n0 = [0] * 6 + [1] * 2 + [0] * 2
    walk_n0 = [899, 391, 143, 79, 103, 115, 121, 124]
    ok, reason = check_explicit_walk(n0, 2, 3, walk_n0)
    require(ok, "N_0 walk: " + reason)
    require(has_antipodal_walk(n0, 2, 3) is True, "N_0 G_3")
    require(has_antipodal_walk(n0, 2, 2) is False, "N_0 G_2")
    print("CHECK1_N0_GADGET: PASS | len=7 in G_3(N_0), no walk in G_2(N_0)")

    # Check 2: N_1 = a^6 b^2 a^2 c^6 d^2 c^2 (k=4, n=20)
    n1 = [0] * 6 + [1] * 2 + [0] * 2 + [2] * 6 + [3] * 2 + [2] * 2
    comp_walk_n0 = [1023 ^ m for m in walk_n0]
    walk_n1 = [m | (124 << 10) for m in walk_n0] + [124 | (m << 10) for m in comp_walk_n0[1:]]
    ok, reason = check_explicit_walk(n1, 4, 5, walk_n1)
    require(ok, "N_1 walk: " + reason)
    print("CHECK2_N1_DOUBLE_GADGET: PASS | k=4 n=20 len=" + str(len(walk_n1) - 1) + " in G_5(N_1)")

    # Check 3: Exhaustive k=2, n in {4, 6, 8, 10, 12}
    tot2 = 0
    ok2 = 0
    fail_g2 = 0
    parts2 = []
    for n in (4, 6, 8, 10, 12):
        tn = 0
        fn = 0
        for c0 in range(2, n, 2):
            for pos0 in itertools.combinations(range(n), c0):
                if 0 not in pos0:
                    continue
                neck = [1] * n
                for i in pos0:
                    neck[i] = 0
                tn += 1
                tot2 += 1
                require(has_antipodal_walk(neck, 2, 3) is True, "k=2 G_3 failed")
                ok2 += 1
                if not has_antipodal_walk(neck, 2, 2):
                    fn += 1
                    fail_g2 += 1
        parts2.append("n=" + str(n) + ":" + str(tn) + "(G2_fail=" + str(fn) + ")")
    require(tot2 == 1359 and ok2 == 1359 and fail_g2 == 1302, "k=2 totals")
    print("CHECK3_K2_EXHAUSTIVE: PASS | G3=" + str(ok2) + "/" + str(tot2) + " G2_fail=" + str(fail_g2) + "/" + str(tot2) + " | " + " ".join(parts2))

    # Check 4: Exhaustive k=3, n in {6, 8}
    tot3 = 0
    ok3 = 0
    fail_g3 = 0
    parts3 = []
    for n in (6, 8):
        tn = 0
        fn = 0
        for c0 in range(2, n - 2, 2):
            for c1 in range(2, n - c0, 2):
                c2 = n - c0 - c1
                if c2 < 2 or c2 % 2 != 0:
                    continue
                for p0 in itertools.combinations(range(n), c0):
                    if 0 not in p0:
                        continue
                    rem = [i for i in range(n) if i not in p0]
                    for p1 in itertools.combinations(rem, c1):
                        if rem[0] not in p1:
                            continue
                        neck = [2] * n
                        for i in p0:
                            neck[i] = 0
                        for i in p1:
                            neck[i] = 1
                        tn += 1
                        tot3 += 1
                        require(has_antipodal_walk(neck, 3, 4) is True, "k=3 G_4 failed")
                        ok3 += 1
                        if not has_antipodal_walk(neck, 3, 3):
                            fn += 1
                            fail_g3 += 1
        parts3.append("n=" + str(n) + ":" + str(tn) + "(G3_fail=" + str(fn) + ")")
    require(tot3 == 225 and ok3 == 225 and fail_g3 == 84, "k=3 totals")
    print("CHECK4_K3_EXHAUSTIVE: PASS | G4=" + str(ok3) + "/" + str(tot3) + " G3_fail=" + str(fail_g3) + "/" + str(tot3) + " | " + " ".join(parts3))
    print("OVERALL: PASS (4/4 exact integer checks)")


if __name__ == "__main__":
    main()
