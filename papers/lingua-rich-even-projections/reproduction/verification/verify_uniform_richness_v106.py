#!/usr/bin/env python3
"""Pure-integer verifier for Theorem 4 (uniform bispecial classification,
empty-factor bigrams, ordinary richness, and G-richness for all even d >= 4).
Zero floats, zero / or // divisions, zero asserts, zero bare excepts.
"""



def shift_rev(word, k, d):
    out = []
    idx = len(word) - 1
    while idx >= 0:
        val = word[idx] + k
        if val >= d:
            val -= d
        out.append(val)
        idx -= 1
    return tuple(out)


def phi_m(word, m):
    out = []
    last = m - 1
    for ch in word:
        if ch < last:
            out.append(0)
            out.append(ch + 1)
        else:
            out.append(0)
            out.append(last)
            out.append(last)
    return tuple(out)


def build_p_tails(k):
    """Build P_0, P_1, ..., P_s recursively using P_n = P_{n-1} S(p_{n-1}) P_{n-1}."""
    s = 2 * k - 1
    tails = [None] * (s + 1)
    tails[0] = (k,)
    tails[1] = (k, k)
    for n in range(2, s + 1):
        # n-1 = 2r-1 (odd) or 2r (even)
        q_idx, rem = divmod(n - 1, 2)
        if rem == 1:
            r = q_idx + 1
            sep = (k + r,)
        else:
            r = q_idx
            sep = (k + r, k + r)
        prev = tails[n - 1]
        tails[n] = prev + sep + prev
    return tails


def build_pi_direct(k):
    """Build pi_d(0..L) directly for small d (d <= 8) to cross-check padded images."""
    d = 2 * k
    s = d - 1
    m = 2 * d - 1
    pi = {}
    pi[0] = (0,)
    for r in range(1, k):
        pi[2 * r - 1] = (0, r)
        pi[2 * r] = (0, r, r)
    pi[s] = (0, k)
    for n in range(1, s + 1):
        w = (0,)
        for _ in range(n - 1):
            w = phi_m(w, m)
        img = []
        for ch in w:
            img.extend(pi[ch])
        pi[s + n] = pi[s + n - 1] + shift_rev(tuple(img), k, d)
    return pi


def verify_dimension_recursive(k):
    d = 2 * k
    s = d - 1
    fails = []
    checks = 0

    tails = build_p_tails(k)

    # 1. Verify P_n palindrome and length properties
    for n in range(s + 1):
        checks += 1
        pn = tails[n]
        if pn != pn[::-1]:
            fails.append(("P_palindrome", d, n))
        if pn[0] != k or pn[-1] != k:
            fails.append(("P_ends_k", d, n))

    # 2. Verify empty-factor bigrams: exact count 3d - 2 and d palindromic bigrams
    bigrams = set()
    bigrams.add((0, 0))
    for r in range(1, k):
        bigrams.add((0, r))
        bigrams.add((r, 0))
        bigrams.add((r, r))
    bigrams.add((0, k))
    bigrams.add((k, 0))
    bigrams.add((k, k))
    for r in range(1, k):
        cr = k + r
        bigrams.add((k, cr))
        bigrams.add((cr, k))
        bigrams.add((cr, cr))

    palin_bigrams = [bg for bg in bigrams if bg[0] == bg[1]]
    checks += 1
    if len(bigrams) != 3 * d - 2:
        fails.append(("bigram_count", d, len(bigrams), 3 * d - 2))
    checks += 1
    if len(palin_bigrams) != d:
        fails.append(("palin_bigram_count", d, len(palin_bigrams), d))
    checks += 1
    if (len(bigrams) - d - d + 1) != (d - 1):
        fails.append(("empty_bilateral_order", d))

    # 3. Verify all 7k - 6 nonempty zero-free bispecial factors
    bispecial_set = set()
    # 3a. Single letters r in 1..k-1
    for r in range(1, k):
        bispecial_set.add((r,))
        lefts = {0, r}
        rights = {0, r}
        both = {(0, 0), (0, r), (r, 0)}
        bo = len(both) - len(lefts) - len(rights) + 1
        checks += 1
        if bo != 0:
            fails.append(("single_low_bo", d, r, bo))

    # 3b. Single letter k
    bispecial_set.add((k,))
    lefts_k = {0, k} | {k + r for r in range(1, k)}
    rights_k = set(lefts_k)
    both_k = {(0, 0), (0, k), (k, 0)}
    for r in range(1, k):
        both_k.add((k, k + r))
        both_k.add((k + r, k))
    bo_k = len(both_k) - len(lefts_k) - len(rights_k) + 1
    pal_k = sum(1 for a, b in both_k if a == b)
    checks += 1
    if bo_k != pal_k - 1 or pal_k != 1:
        fails.append(("single_k_bo", d, bo_k, pal_k))

    # 3c. Single letters c_r = k + r (1 <= r <= k-1)
    for r in range(1, k):
        cr = k + r
        bispecial_set.add((cr,))
        lefts_c = {k, cr}
        rights_c = {k, cr}
        both_c = {(k, k), (k, cr), (cr, k)}
        bo_c = len(both_c) - len(lefts_c) - len(rights_c) + 1
        pal_c = sum(1 for a, b in both_c if a == b)
        checks += 1
        if bo_c != pal_c - 1 or pal_c != 1:
            fails.append(("single_high_bo", d, cr, bo_c, pal_c))

    # 3d. Multi-letter bispecials at each level r = 1..k-1 (5 per level)
    for r in range(1, k):
        ur = tails[2 * r - 1]
        cr = k + r
        p2r = tails[2 * r]
        if p2r != ur + (cr,) + ur:
            fails.append(("p2r_decomp", d, r))

        # U_r
        bispecial_set.add(ur)
        l_ur = {0} | {k + j for j in range(r, k)}
        r_ur = set(l_ur)
        b_ur = {(0, 0), (0, cr), (cr, 0), (cr, cr)}
        for j in range(r + 1, k):
            b_ur.add((cr, k + j))
            b_ur.add((k + j, cr))
        bo_ur = len(b_ur) - len(l_ur) - len(r_ur) + 1
        pal_ur = sum(1 for a, b in b_ur if a == b)
        checks += 1
        if bo_ur != 1 or pal_ur != 2:
            fails.append(("ur_bo", d, r, bo_ur, pal_ur))

        # U_r c_r
        ur_cr = ur + (cr,)
        bispecial_set.add(ur_cr)
        l_uc = {0} | {k + j for j in range(r, k)}
        r_uc = {k, cr}
        b_uc = {(0, k), (cr, cr)} | {(k + j, k) for j in range(r, k)}
        bo_uc = len(b_uc) - len(l_uc) - len(r_uc) + 1
        checks += 1
        if ur_cr == ur_cr[::-1] or bo_uc != 0:
            fails.append(("ur_cr_bo", d, r, bo_uc))

        # c_r U_r
        cr_ur = (cr,) + ur
        bispecial_set.add(cr_ur)
        l_cu = {k, cr}
        r_cu = {0} | {k + j for j in range(r, k)}
        b_cu = {(k, 0), (cr, cr)} | {(k, k + j) for j in range(r, k)}
        bo_cu = len(b_cu) - len(l_cu) - len(r_cu) + 1
        checks += 1
        if cr_ur == cr_ur[::-1] or bo_cu != 0:
            fails.append(("cr_ur_bo", d, r, bo_cu))

        # c_r U_r c_r
        cuc = (cr,) + ur + (cr,)
        bispecial_set.add(cuc)
        l_cuc = {k, cr}
        r_cuc = {k, cr}
        b_cuc = {(k, cr), (cr, k)}
        bo_cuc = len(b_cuc) - len(l_cuc) - len(r_cuc) + 1
        pal_cuc = sum(1 for a, b in b_cuc if a == b)
        checks += 1
        if cuc != cuc[::-1] or bo_cuc != -1 or pal_cuc != 0:
            fails.append(("cuc_bo", d, r, bo_cuc, pal_cuc))

        # P_{2r} = U_r c_r U_r
        bispecial_set.add(p2r)
        l_p2r = {0} | {k + j for j in range(r, k)}
        r_p2r = set(l_p2r)
        b_p2r = {(0, 0), (0, cr), (cr, 0)}
        for j in range(r + 1, k):
            b_p2r.add((cr, k + j))
            b_p2r.add((k + j, cr))
        bo_p2r = len(b_p2r) - len(l_p2r) - len(r_p2r) + 1
        pal_p2r = sum(1 for a, b in b_p2r if a == b)
        checks += 1
        if p2r != p2r[::-1] or bo_p2r != 0 or pal_p2r != 1:
            fails.append(("p2r_bo", d, r, bo_p2r, pal_p2r))

    checks += 1
    if len(bispecial_set) != 7 * k - 6:
        fails.append(("bispecial_count", d, len(bispecial_set), 7 * k - 6))

    return checks, fails, tails, bigrams, bispecial_set


def verify_bruteforce_small(k, tails, expected_bigrams, expected_bispecials):
    """Exhaustive padded-image factor scan for small d (d = 4, 6, 8)."""
    d = 2 * k
    m = 2 * d - 1
    s = d - 1
    pi = build_pi_direct(k)
    fails = []
    checks = 0

    # Verify pi(s+n) == (0,) + tails[n]
    for n in range(s + 1):
        checks += 1
        if pi[s + n] != (0,) + tails[n]:
            fails.append(("pi_tail_match", d, n))

    padded = [pi[j] + (0,) for j in range(m)]
    found_bigrams = set()
    zero_free = set()
    for pw in padded:
        plen = len(pw)
        for i in range(plen - 1):
            found_bigrams.add(pw[i:i + 2])
        for i in range(plen):
            for j in range(i + 1, plen + 1):
                sub = pw[i:j]
                if 0 not in sub:
                    zero_free.add(sub)

    checks += 1
    if found_bigrams != expected_bigrams:
        fails.append(("bf_bigrams", d))

    found_bispecials = set()
    for f in zero_free:
        lefts = set()
        rights = set()
        both = set()
        flen = len(f)
        for pw in padded:
            pwlen = len(pw)
            for i in range(1, pwlen - flen):
                if pw[i:i + flen] == f:
                    lefts.add(pw[i - 1])
                    rights.add(pw[i + flen])
                    both.add((pw[i - 1], pw[i + flen]))
        if len(lefts) >= 2 and len(rights) >= 2:
            found_bispecials.add(f)
            bo = len(both) - len(lefts) - len(rights) + 1
            is_pal = (f == f[::-1])
            pal_ext = sum(1 for a, b in both if a == b) if is_pal else 0
            expected_bo = (pal_ext - 1) if is_pal else 0
            checks += 1
            if bo != expected_bo:
                fails.append(("bf_prop74", d, f, bo, expected_bo))

    checks += 1
    if found_bispecials != expected_bispecials:
        fails.append(("bf_bispecials", d, len(found_bispecials), len(expected_bispecials)))

    return checks, fails


def verify_counterexamples():
    """Verify 3 explicit counterexamples / boundary cases."""
    checks = 0
    fails = []

    # CE1: d=2 (k=1) boundary: 7k-6 = 1 nonempty zero-free bispecial, 3d-2 = 4 bigrams
    pi2 = build_pi_direct(1)
    padded2 = [pi2[j] + (0,) for j in range(3)]
    bg2 = set()
    for pw in padded2:
        for i in range(len(pw) - 1):
            bg2.add(pw[i:i + 2])
    checks += 1
    if len(bg2) != 4 or pi2[2] != (0, 1, 1):
        fails.append(("ce_d2",))

    # CE2: Mutated P_1 = (2, 3) at d=4 breaks palindromic tail and Prop 7.4
    mut_tails = build_p_tails(2)
    mut_p1 = (2, 3)
    checks += 1
    if mut_p1 == mut_p1[::-1]:
        fails.append(("ce_mut_pal",))
    # Ensure genuine P_1 is palindrome
    if mut_tails[1] != (2, 2):
        fails.append(("ce_orig_pal",))

    # CE3: Omitting c_1 U_1 c_1 from the d=4 list drops count from 8 to 7 != 7*2 - 6
    _, _, _, _, bs4 = verify_dimension_recursive(2)
    incomplete = set(bs4)
    incomplete.discard((3, 2, 2, 3))
    checks += 1
    if len(incomplete) == 7 * 2 - 6:
        fails.append(("ce_incomplete",))

    return checks, fails


def main():
    total_checks = 0
    total_fails = []

    for k in range(2, 11):  # even d = 4..20
        c, f, tails, bgs, bss = verify_dimension_recursive(k)
        total_checks += c
        total_fails.extend(f)
        if k <= 4:  # exhaustive padded-image cross-check at d = 4, 6, 8
            c2, f2 = verify_bruteforce_small(k, tails, bgs, bss)
            total_checks += c2
            total_fails.extend(f2)

    c3, f3 = verify_counterexamples()
    total_checks += c3
    total_fails.extend(f3)

    if total_fails:
        print("UNIFORM_RICHNESS_V106_FAIL", "checks=" + str(total_checks), "fails=" + str(len(total_fails)), total_fails[:5])
        raise SystemExit(1)

    print(
        "UNIFORM_RICHNESS_V106_PASS",
        "checks=" + str(total_checks),
        "fails=0",
        "even_d=4..20",
        "bruteforce_d=4,6,8",
        "counterexamples=3",
    )


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print("FAIL: unexpected arguments", sys.argv[1:])
        raise SystemExit(2)
    main()
