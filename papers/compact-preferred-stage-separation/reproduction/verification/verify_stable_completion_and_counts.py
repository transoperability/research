#!/usr/bin/env python3
"""
Standalone exact integer verifier for Section 5:
- Column factorization N(S) = prod_v |T_v| of labeled superset realizers S subseteq stb(F)
- Necessary and sufficient Condition (A) characterization of forced stable extensions
- Exact minimum stable completion surplus Delta_stb(S_n) = 1 for n = 10..14
- Exact closed-form superset-realizer count N(S_n) for n = 10..13
- Secondary nine-extension witness S'_10 and explicit >8 / >10 superset realizers

Pure Python 3 standard library, -I -B -O safe, 0 assert, 0 float literals,
0 division operators, relative path fallback from unpacked archive root.
"""
import json
import os
import sys

SCRIPT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def resolve_path(*parts):
    cand_cwd = os.path.join(os.getcwd(), *parts)
    if os.path.exists(cand_cwd):
        return cand_cwd
    return os.path.join(SCRIPT_ROOT, *parts)


WIT_PATH = resolve_path("witnesses", "sec62_inf_witnesses.json")


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def lift_sig(s10_masks, n):
    ext = []
    for m in s10_masks:
        mm = m
        if (m >> 4) & 1:
            for w in range(10, n):
                mm |= (1 << w)
        ext.append(mm)
    return sorted(ext)


def permissible_pools(n, s_masks):
    full = (1 << n) - 1
    pools = []
    for v in range(n):
        co = 1 << v
        for e in s_masks:
            if (e >> v) & 1:
                co |= e
        pools.append(full & ~co)
    return pools


def count_valid_columns(n, s_masks, pools):
    counts = []
    for v in range(n):
        pv = pools[v]
        req = [e for e in s_masks if not ((e >> v) & 1)]
        cnt = 0
        t = pv
        while True:
            if all((t & e) != 0 for e in req):
                cnt += 1
            if t == 0:
                break
            t = (t - 1) & pv
        counts.append(cnt)
    return counts


def stb_from_in_cols(n, cols):
    stbs = []
    for m in range(1 << n):
        cf = True
        for v in range(n):
            if ((m >> v) & 1) and (cols[v] & m) != 0:
                cf = False
                break
        if not cf:
            continue
        full_rng = True
        for v in range(n):
            if not ((m >> v) & 1) and (cols[v] & m) == 0:
                full_rng = False
                break
        if full_rng:
            stbs.append(m)
    return stbs


def check_family_complete(n, s_masks, expected_t_counts, expected_prod, expected_cf, expected_extra_mask, expected_drop02_extra):
    pools = permissible_pools(n, s_masks)
    t_counts = count_valid_columns(n, s_masks, pools)
    if t_counts != expected_t_counts:
        fail("Column counts mismatch: got " + str(t_counts))
    prod = 1
    for c in t_counts:
        prod *= c
    if prod != expected_prod:
        fail("Product mismatch: got " + str(prod))

    s_set = set(s_masks)
    cf_hs = []
    stb_hs = []
    forced = []
    excl_ok = 0

    for m in range(1 << n):
        if any((pools[v] & m) != 0 for v in range(n) if (m >> v) & 1):
            continue
        cf_hs.append(m)
        if all((pools[v] & m) != 0 for v in range(n) if not ((m >> v) & 1)):
            stb_hs.append(m)

        is_cond_a = True
        fail_v = -1
        for v in range(n):
            if (m >> v) & 1:
                continue
            if not any(((e & pools[v]) & ~m) == 0 for e in s_masks if not ((e >> v) & 1)):
                is_cond_a = False
                fail_v = v
                break
        if is_cond_a:
            forced.append(m)
        else:
            col_v = pools[fail_v] & ~m
            if not all((col_v & e) != 0 for e in s_masks if not ((e >> fail_v) & 1)):
                fail("Single-column witness broke S at fail_v=" + str(fail_v))
            if (col_v & m) != 0:
                fail("Single-column witness did not exclude M at fail_v=" + str(fail_v))
            excl_ok += 1

    if len(cf_hs) != expected_cf:
        fail("CF(H_S) count mismatch: got " + str(len(cf_hs)))
    expected_stb = sorted(s_masks + [expected_extra_mask])
    if stb_hs != expected_stb:
        fail("stb(H_S) mismatch")
    if forced != expected_stb:
        fail("Condition (A) forced set mismatch")
    if excl_ok != len(cf_hs) - len(forced):
        fail("Single-column exclusion count mismatch")

    # Verify explicit superset realizer with strictly more than |S|+1 stable extensions
    # by deleting the symmetric pair 0 <-> 2 from H_S.
    cols_drop02 = list(pools)
    cols_drop02[0] = pools[0] & ~(1 << 2)
    cols_drop02[2] = pools[2] & ~(1 << 0)
    for v in (0, 2):
        if not all((cols_drop02[v] & e) != 0 for e in s_masks if not ((e >> v) & 1)):
            fail("Drop 0<->2 broke S subseteq stb(F)")
    stbs_drop02 = stb_from_in_cols(n, cols_drop02)
    for e in s_masks:
        if e not in stbs_drop02:
            fail("Drop 0<->2 lost prescribed extension")
    extra_drop02 = sorted([m for m in stbs_drop02 if m not in s_set])
    if extra_drop02 != sorted(expected_drop02_extra):
        fail("Drop 0<->2 extra extensions mismatch: got " + str(extra_drop02))

    return prod, len(cf_hs), len(stb_hs), excl_ok, len(stbs_drop02)


def closed_form_n_sn(n):
    k = n - 9
    return (
        3
        * (68 ** (k + 1))
        * (2 ** (k + 10))
        * (((2 ** (k + 1)) - 1) ** 4)
        * ((2 ** (k + 2)) - 1)
        * (3 * (2 ** (k + 1)) - 1)
    )


def main():
    with open(WIT_PATH, "r", encoding="utf-8") as fh:
        wit = json.load(fh)

    s10 = sorted(wit["primary_all_ge_10_family"]["S10_masks"])
    s2 = sorted(wit["secondary_n10_witness"]["S10_masks"])

    m156 = (1 << 1) | (1 << 5) | (1 << 6)
    m023 = (1 << 0) | (1 << 2) | (1 << 3)
    m025 = (1 << 0) | (1 << 2) | (1 << 5)

    # 1. Complete order-10 verification for primary family S_10
    prod10, cf10, stb10, excl10, drop10 = check_family_complete(
        10,
        s10,
        [14, 8, 3, 6, 68, 6, 6, 12, 44, 68],
        177192271872,
        42,
        m156,
        [m156, m023, m025],
    )

    # 2. Complete order-10 verification for secondary family S'_10
    m136 = (1 << 1) | (1 << 3) | (1 << 6)
    m02 = (1 << 0) | (1 << 2)
    prod2, cf2, stb2, excl2, drop2 = check_family_complete(
        10,
        s2,
        [15, 3, 12, 6, 4, 20, 1, 9, 20, 92],
        4292352000,
        37,
        m136,
        [m02, m136],
    )

    # 3. Verify canonical attainment stb(H_{S_n}) = S_n U {M} for n = 10..14
    lifted_checked = 0
    for n in range(10, 15):
        sn = lift_sig(s10, n)
        pools = permissible_pools(n, sn)
        stbs = stb_from_in_cols(n, pools)
        if stbs != sorted(sn + [m156]):
            fail("Canonical stb(H_{S_n}) mismatch at n=" + str(n))
        lifted_checked += 1

    # 4. Verify closed-form N(S_n) against direct column enumeration for n = 10..13
    formula_checked = 0
    for n in range(10, 14):
        sn = lift_sig(s10, n)
        pools = permissible_pools(n, sn)
        t_counts = count_valid_columns(n, sn, pools)
        prod_direct = 1
        for c in t_counts:
            prod_direct *= c
        if prod_direct != closed_form_n_sn(n):
            fail("Closed-form N(S_n) mismatch at n=" + str(n))
        formula_checked += 1

    # 5. Negative check: a family with a 1-blocker has empty T_v and N(S) = 0
    # On A_3 = {0,1,2}, S_bad = {{0}, {0,1}, {0,2}}: argument 0 co-occurs with 1 and 2,
    # so 1 is a 1-blocker for {0} (co-occurs with every member of {0}).
    s_bad = [1 << 0, (1 << 0) | (1 << 1), (1 << 0) | (1 << 2)]
    pools_bad = permissible_pools(3, s_bad)
    t_bad = count_valid_columns(3, s_bad, pools_bad)
    prod_bad = 1
    for c in t_bad:
        prod_bad *= c
    if prod_bad != 0:
        fail("Negative check failed: 1-blocker family should yield N(S)=0")

    print(
        "STABLE_COMPLETION_VERIFIED"
        + " N_S10="
        + str(prod10)
        + " cf_S10="
        + str(cf10)
        + " stb_HS10="
        + str(stb10)
        + " excl_S10="
        + str(excl10)
        + "/34"
        + " drop02_S10="
        + str(drop10)
        + " N_S10_prime="
        + str(prod2)
        + " stb_HS10_prime="
        + str(stb2)
        + " excl_S10_prime="
        + str(excl2)
        + "/27"
        + " drop02_S10_prime="
        + str(drop2)
        + " lifted_canon="
        + str(lifted_checked)
        + " closed_form="
        + str(formula_checked)
        + " neg_1blocker=1/1"
    )


if __name__ == "__main__":
    main()
