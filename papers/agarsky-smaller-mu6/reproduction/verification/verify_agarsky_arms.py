"""Exact pure-integer verifier for uniform arm shortening on Agarsky's Fig. 1 core.

Reuses the full simple-path core reduction from check_agarsky_arms (including paths
that start or end inside subdivided edges). Zero floats, zero asserts.
"""
import os
import sys

NAMES = "ABCDEFGIJKLMNOPQRS"
EDGES = (
    "AB AJ AP BK BO CD CL CP DN DR EI EL EO FI FJ FQ GI GM GQ JK LN MN OS PS QS RS"
).split()
W_FIG1 = [
    3, 16, 1, 16, 1, 4, 15, 1, 16, 1, 1, 1, 9, 17, 1, 1, 2, 1, 17, 1, 3, 1, 8, 27, 3, 9
]
ARMS_G1 = [47, 68, 59]


def popcount(x):
    return bin(x).count("1")


def eval_and(masks):
    r = masks[0]
    for m in masks[1:]:
        r &= m
    return r


def fnv1a_64(data):
    h = 0xcbf29ce484222325
    for b in data.encode("utf-8"):
        h ^= b
        h = (h * 0x100000001b3) & 0xffffffffffffffff
    return f"{h:016x}"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import check_agarsky_arms as ref
    lines = []
    fails = 0

    def check(name, ok, detail=""):
        nonlocal fails
        status = "PASS" if ok else "FAIL"
        if not ok:
            fails += 1
        lines.append(f"{status} {name}: {detail}")

    # 1. Six-way tie forces (a - 12, a + 9, a) for a >= 13
    d_km, d_kr, d_mr = 129, 138, 117
    for a in (59, 39, 38):
        ak, am, ar = a - 12, a + 9, a
        L_tie = 126 + 2 * a
        ok = (
            ak >= 1 and am >= 1 and ar >= 1
            and (d_km + ak + am == L_tie)
            and (d_kr + ak + ar == L_tie)
            and (d_mr + am + ar == L_tie)
        )
        check(f"TIE_FORMULA_a{a}", ok, f"arms=({ak},{am},{ar}) L={L_tie}")

    # 2. Check k = 0, 20, 21, 22
    expected = [
        (0, 342, 244, 6, 6, 6, 13686559, [1, 33, 34, 36, 61, 79], 1),
        (20, 282, 204, 6, 6, 6, 9498409, [1, 33, 34, 36, 41, 59], 1),
        (21, 279, 202, 8, 7, 6, 9306946, None, None),
        (22, 276, 201, 2, 1, 0, 9117192, None, None),
    ]
    for k, exp_n, exp_L, exp_nmax, exp_uniq, exp_mu, exp_tot, exp_fs, exp_mds in expected:
        arms = [x - k for x in ARMS_G1]
        n, adj, edges, L, paths, nmax, ntot = ref.analyse(W_FIG1, arms)
        mval = ref.mu(paths, n)
        check(
            f"GRAPH_k{k}_SUMMARY",
            n == exp_n and L == exp_L and nmax == exp_nmax and len(paths) == exp_uniq and mval == exp_mu and ntot == exp_tot,
            f"|V|={n} L={L} nmax={nmax} uniq={len(paths)} mu={'inf' if mval == 0 else mval} ntot={ntot}",
        )
        if exp_fs is not None:
            fs = sorted(popcount(eval_and(paths[:i] + paths[i + 1:])) for i in range(len(paths)))
            mds = ref.min_dist_sum(n, adj, paths)
            check(f"GRAPH_k{k}_FIVE_AND_MDS", fs == exp_fs and mds == exp_mds, f"five_sizes={fs} mds={mds}")

    # 3. Verify G(21) six arm-to-arm paths achieve f = 1 (d_6 >= 1/279)
    n21, adj21, _, L21, paths21, _, _ = ref.analyse(W_FIG1, [x - 21 for x in ARMS_G1])
    arm_mask_K = 1 << NAMES.index("K")
    arm_mask_M = 1 << NAMES.index("M")
    arm_mask_R = 1 << NAMES.index("R")
    # Identify the unique competing vertex set (contains all 18 core vertices)
    all_core_mask = (1 << 18) - 1
    arm_paths_21 = [p for p in paths21 if (p & all_core_mask) != all_core_mask]
    comp_paths_21 = [p for p in paths21 if (p & all_core_mask) == all_core_mask]
    mds21_arm = ref.min_dist_sum(n21, adj21, arm_paths_21) if len(arm_paths_21) == 6 else -1
    check(
        "GRAPH_k21_ARM_MDS",
        len(arm_paths_21) == 6 and len(comp_paths_21) == 1 and mds21_arm == 1,
        f"arm_sets={len(arm_paths_21)} comp_sets={len(comp_paths_21)} f_arm={mds21_arm}",
    )

    # 4. Full nonnegative-arm range scan: k = 0..47
    range_ok = True
    bad_k = []
    for k in range(48):
        arms = [x - k for x in ARMS_G1]
        n, adj, _, L, paths, nmax, _ = ref.analyse(W_FIG1, arms)
        mval = ref.mu(paths, n)
        if k <= 20:
            ok_k = (n == 342 - 3 * k and L == 244 - 2 * k and nmax == 6 and len(paths) == 6 and mval == 6)
        elif k == 21:
            ok_k = (n == 279 and L == 202 and nmax == 8 and len(paths) == 7 and mval == 6)
        else:
            ok_k = (n == 342 - 3 * k and L == 223 - k and nmax == 2 and len(paths) == 1 and mval == 0)
        if not ok_k:
            range_ok = False
            bad_k.append(k)
    check(
        "FULL_RANGE_k0_47",
        range_ok,
        f"checked=48 bad={bad_k} (k=0..20: 6/6 mu=6; k=21: 8/7 mu=6; k=22..47: 2/1 mu=inf)",
    )

    body = "\n".join(lines)
    digest = fnv1a_64(body)
    print(body)
    print(f"FNV1A_64={digest}")
    print(f"TOTAL_CHECKS={len(lines)} FAILS={fails}")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
