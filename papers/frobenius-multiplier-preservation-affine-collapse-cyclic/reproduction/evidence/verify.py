#!/usr/bin/env python3
"""Pure-integer verifier for SELF-25070729-H2: Frobenius multiplier preservation and affine collapse."""

N = 21
MASK = (1 << N) - 1


def popcount(x):
    return x.bit_count()


def rot(x):
    return ((x >> 1) | ((x & 1) << (N - 1))) & MASK


def reduce_mod_n(val):
    while val >= N:
        val -= N
    return val


def make_mul_fn(k):
    t0 = [0] * 128
    t1 = [0] * 128
    t2 = [0] * 128
    for c in range(128):
        r0 = 0
        r1 = 0
        r2 = 0
        for b in range(7):
            if (c >> b) & 1:
                r0 |= 1 << reduce_mod_n(k * b)
                r1 |= 1 << reduce_mod_n(k * (b + 7))
                r2 |= 1 << reduce_mod_n(k * (b + 14))
        t0[c] = r0
        t1[c] = r1
        t2[c] = r2

    def fn(x):
        return t0[x & 127] | t1[(x >> 7) & 127] | t2[(x >> 14) & 127]

    return fn


MUL2 = make_mul_fn(2)
MUL4 = make_mul_fn(4)
REV = make_mul_fn(20)


def comp(x):
    return x ^ MASK


def enumerate_group_orbits(gens):
    seen = bytearray(1 << N)
    orbits = []
    for x in range(1 << N):
        if seen[x]:
            continue
        orb = {x}
        frontier = [x]
        while frontier:
            cur = frontier.pop()
            for g in gens:
                nxt = g(cur)
                if nxt not in orb:
                    orb.add(nxt)
                    frontier.append(nxt)
        for y in orb:
            seen[y] = 1
        orbits.append(sorted(orb))
    return orbits


def filter_admissible(orbits):
    adm = []
    for orb in orbits:
        ok = True
        length = len(orb)
        for i in range(length):
            a = orb[i]
            for j in range(i + 1, length):
                if popcount(a ^ orb[j]) < 10:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            adm.append(orb)
    return adm


def max_compatible_codes(adm):
    m = len(adm)
    compat = [[False] * m for _ in range(m)]
    for i in range(m):
        oi = adm[i]
        for j in range(i + 1, m):
            oj = adm[j]
            ok = True
            for a in oi:
                for b in oj:
                    if popcount(a ^ b) < 10:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                compat[i][j] = True
                compat[j][i] = True

    best = 0
    best_codes = []

    def dfs(idx, chosen, sz):
        nonlocal best, best_codes
        if sz > best:
            best = sz
            best_codes = [list(chosen)]
        elif sz == best:
            best_codes.append(list(chosen))
        for nxt in range(idx, m):
            ok = True
            for c in chosen:
                if not compat[nxt][c]:
                    ok = False
                    break
            if ok:
                chosen.append(nxt)
                dfs(nxt + 1, chosen, sz + len(adm[nxt]))
                chosen.pop()

    dfs(0, [], 0)
    return best, best_codes


def verify_code_explicit(words):
    length = len(words)
    for i in range(length):
        for j in range(i + 1, length):
            if popcount(words[i] ^ words[j]) < 10:
                raise ValueError("Explicit distance < 10")
    return 1


def check_fano_qr_and_h1_collapse():
    # 1. Verify QR mod 7 = {1, 2, 4} preserves Fano 7-bit difference set {0, 1, 3}
    fano = 11  # bits 0, 1, 3
    fano_cyc = set()
    cur = fano
    for _ in range(7):
        fano_cyc.add(cur)
        cur = ((cur >> 1) | ((cur & 1) << 6)) & 127
    # Apply multiplication by 2 mod 7 on 7-bit word
    fano_mul2 = 0
    for b in range(7):
        if (fano >> b) & 1:
            nb = b + b
            if nb >= 7:
                nb -= 7
            fano_mul2 |= 1 << nb
    if fano_mul2 not in fano_cyc:
        raise ValueError("Fano 7-bit block should be invariant under mul2 mod 7")

    # 2. Verify all 4 palindromic D_21 21-orbits from H1 fail MUL2 invariance
    h1_pal_reps = (22989, 86235, 208851, 302767)
    for rep in h1_pal_reps:
        c21 = set()
        cur = rep
        for _ in range(21):
            c21.add(cur)
            cur = rot(cur)
        mrep = MUL2(rep)
        if mrep in c21:
            raise ValueError("H1 palindromic orbit unexpectedly MUL2-invariant")
        # Also verify min distance between O(rep) and O(MUL2(rep)) is 6 < 10
        c21_m = set()
        cur = mrep
        for _ in range(21):
            c21_m.add(cur)
            cur = rot(cur)
        dmin = N
        for a in c21:
            for b in c21_m:
                d = popcount(a ^ b)
                if d < dmin:
                    dmin = d
        if dmin >= 10:
            raise ValueError("H1 palindromic orbit unexpectedly compatible with MUL2 image")
    return 1


def run_negative_controls():
    # NegCtrl 1: Period-3 orbits 299593 (wt 7) and 898779 (wt 14) have distance 7 < 10
    if popcount(299593 ^ 898779) != 7:
        raise ValueError("NegCtrl 1 failed")
    # NegCtrl 2: 0^21 and 299593 have distance 7 < 10
    if popcount(0 ^ 299593) != 7:
        raise ValueError("NegCtrl 2 failed")
    # NegCtrl 3: 1^21 and 898779 have distance 7 < 10
    if popcount(MASK ^ 898779) != 7:
        raise ValueError("NegCtrl 3 failed")
    return 3


def main():
    if check_fano_qr_and_h1_collapse() != 1:
        raise ValueError("Fano/H1 collapse check failed")

    # 1. C_21 x| C_3 (multiplier 4)
    c3_orbs = enumerate_group_orbits((rot, MUL4))
    c3_adm = filter_admissible(c3_orbs)
    c3_max, c3_codes = max_compatible_codes(c3_adm)
    if len(c3_orbs) != 33464 or len(c3_adm) != 32 or c3_max != 32 or len(c3_codes) != 4:
        raise ValueError("C_21 x| C_3 check failed")

    # 2. C_21 x| C_6 (multiplier 2)
    c6_orbs = enumerate_group_orbits((rot, MUL2))
    c6_adm = filter_admissible(c6_orbs)
    c6_max, c6_codes = max_compatible_codes(c6_adm)
    if len(c6_orbs) != 17144 or len(c6_adm) != 16 or c6_max != 32 or len(c6_codes) != 4:
        raise ValueError("C_21 x| C_6 check failed")
    for code in c6_codes:
        words = []
        for idx in code:
            words.extend(c6_adm[idx])
        if len(words) != 32:
            raise ValueError("C_21 x| C_6 optimal code size != 32")
        verify_code_explicit(words)

    # 3. AGL(1, 21) = <rot, MUL2, REV>
    agl_orbs = enumerate_group_orbits((rot, MUL2, REV))
    agl_adm = filter_admissible(agl_orbs)
    agl_max, agl_codes = max_compatible_codes(agl_adm)
    if len(agl_orbs) != 8868 or len(agl_adm) != 4 or agl_max != 4 or len(agl_codes) != 2:
        raise ValueError("AGL(1,21) check failed")
    for code in agl_codes:
        words = []
        for idx in code:
            words.extend(agl_adm[idx])
        if len(words) != 4:
            raise ValueError("AGL(1,21) optimal code size != 4")
        verify_code_explicit(words)

    # 4. AGL(1, 21) x Z_2 = <rot, MUL2, REV, comp>
    aglz_orbs = enumerate_group_orbits((rot, MUL2, REV, comp))
    aglz_adm = filter_admissible(aglz_orbs)
    aglz_max, aglz_codes = max_compatible_codes(aglz_adm)
    if len(aglz_orbs) != 4434 or len(aglz_adm) != 1 or aglz_max != 2 or len(aglz_codes) != 1:
        raise ValueError("AGL(1,21) x Z_2 check failed")

    neg = run_negative_controls()
    c6_reps = [tuple(c6_adm[idx][0] for idx in code) for code in c6_codes]
    agl_reps = [tuple(agl_adm[idx][0] for idx in code) for code in agl_codes]

    print(
        "AFFINE_FROBENIUS_PASS "
        f"c3_tot={len(c3_orbs)} c3_adm={len(c3_adm)} c3_max={c3_max} c3_opt={len(c3_codes)} "
        f"c6_tot={len(c6_orbs)} c6_adm={len(c6_adm)} c6_max={c6_max} c6_opt={len(c6_codes)} "
        f"agl_tot={len(agl_orbs)} agl_adm={len(agl_adm)} agl_max={agl_max} agl_opt={len(agl_codes)} "
        f"aglz_tot={len(aglz_orbs)} aglz_adm={len(aglz_adm)} aglz_max={aglz_max} "
        f"neg={neg} c6_reps={c6_reps} agl_reps={agl_reps}"
    )


if __name__ == "__main__":
    main()
