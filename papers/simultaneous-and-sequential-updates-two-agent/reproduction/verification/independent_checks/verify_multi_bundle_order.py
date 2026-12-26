"""Exact finite verification of multi-bundle simultaneous vs. sequential agreement.

Checks:
1. All 4,096 profiles of 3 bundles over 2 fluents (all 6 permutations, all 4 states):
   - State-independence of the missing-fluent gap.
   - Exact equivalence between greedy backward peeling and permutation existence (3,952 / 4,096).
   - Exchange-safety: every eligible choice at every step extends to a valid permutation.
2. Exact m=2 reduction on all 256 two-fluent profiles (248 solvable, 8 mutual obstructions).
3. All 6,561 disjoint-effect 4-bundle profiles over 2 fluents (24 permutations, 4 states).
4. Explicit 3-fluent and 4-bundle witnesses, including self-restoring (T_i & I_i != 0) bundles
   and cyclic obstructions.
"""

from itertools import permutations, product


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def apply_seq(perm, s_init):
    s = s_init
    for on_mask, off_mask in perm:
        s = (s & ~off_mask) | on_mask
    return s


def greedy_all_branches_valid(ops, u_mask, full_mask, target_list, chosen_rev):
    """Explore all eligible backward-peeling choices; verify every branch succeeds."""
    if not ops:
        perm = tuple(reversed(chosen_rev))
        for s in range(full_mask + 1):
            if apply_seq(perm, s) != target_list[s]:
                return False, 0
        return True, 1

    eligible = []
    for idx, (on_m, off_m) in enumerate(ops):
        pure_term = off_m & ~on_m
        if (pure_term & u_mask) == 0:
            eligible.append(idx)

    if not eligible:
        return False, 0

    total_branches = 0
    for idx in eligible:
        on_m, off_m = ops[idx]
        rest = ops[:idx] + ops[idx + 1:]
        ok, cnt = greedy_all_branches_valid(
            rest,
            u_mask & ~on_m,
            full_mask,
            target_list,
            chosen_rev + [(on_m, off_m)],
        )
        if not ok:
            return False, 0
        total_branches += cnt
    return True, total_branches


def verify_profile(ops, n_fluents, check_all_branches=False):
    full_mask = (1 << n_fluents) - 1
    all_on = 0
    all_off = 0
    for on_m, off_m in ops:
        all_on |= on_m
        all_off |= off_m

    targets = [((s & ~all_off) | all_on) for s in range(full_mask + 1)]

    # Verify state-independence of gap across all permutations and states
    sols = []
    for perm in permutations(ops):
        gap0 = targets[0] & ~apply_seq(perm, 0)
        ok_all = True
        for s in range(full_mask + 1):
            res_s = apply_seq(perm, s)
            check((res_s & ~targets[s]) == 0, "sequential result not contained in simultaneous")
            gap_s = targets[s] & ~res_s
            check(gap_s == gap0, "gap depends on initial state")
            if gap_s != 0:
                ok_all = False
        if ok_all:
            sols.append(perm)

    # Greedy single-path check
    pool = list(ops)
    u_mask = all_on
    rev = []
    while pool:
        picked = None
        for idx, (on_m, off_m) in enumerate(pool):
            if (off_m & ~on_m & u_mask) == 0:
                picked = idx
                break
        if picked is None:
            break
        on_m, off_m = pool.pop(picked)
        u_mask &= ~on_m
        rev.append((on_m, off_m))

    greedy_ok = len(pool) == 0
    check(greedy_ok == bool(sols), "greedy solvability disagrees with exhaustive search")
    if greedy_ok:
        check(tuple(reversed(rev)) in sols, "greedy permutation not in valid solutions")
        if check_all_branches:
            all_ok, branch_count = greedy_all_branches_valid(
                list(ops), all_on, full_mask, targets, []
            )
            check(all_ok and branch_count >= 1, "an eligible greedy branch failed")
            return True, branch_count
    return greedy_ok, 0


def main():
    # Gate 1: All 4,096 three-bundle profiles on 2 fluents (with full branch exchange check)
    single_bundle_2f = list(product(range(4), repeat=2))
    solvable_3 = 0
    total_branches_3 = 0
    for ops in product(single_bundle_2f, repeat=3):
        ok, branches = verify_profile(ops, 2, check_all_branches=True)
        if ok:
            solvable_3 += 1
            total_branches_3 += branches
    check(solvable_3 == 3952, f"expected 3952 solvable 3-bundle profiles, got {solvable_3}")

    # Gate 2: All 256 two-bundle profiles on 2 fluents (reduces to X_12==0 or X_21==0)
    solvable_2 = 0
    for ops in product(single_bundle_2f, repeat=2):
        ok, _ = verify_profile(ops, 2, check_all_branches=True)
        if ok:
            solvable_2 += 1
    check(solvable_2 == 248, f"expected 248 solvable 2-bundle profiles, got {solvable_2}")

    # Gate 3: All 6,561 disjoint-effect (I_i & T_i == 0) four-bundle profiles on 2 fluents
    disjoint_2f = [(on_m, off_m) for on_m, off_m in single_bundle_2f if (on_m & off_m) == 0]
    check(len(disjoint_2f) == 9, "expected 9 disjoint-effect single bundles on 2 fluents")
    solvable_4_disjoint = 0
    for ops in product(disjoint_2f, repeat=4):
        ok, _ = verify_profile(ops, 2, check_all_branches=False)
        if ok:
            solvable_4_disjoint += 1

    # Gate 4: Explicit 3-fluent & 4-bundle witnesses (cyclic obstructions, self-restoring, unique chain)
    # 4a. 3-bundle cyclic obstruction on 3 fluents: (p,-q), (q,-r), (r,-p)
    cyc3 = ((1, 2), (2, 4), (4, 1))
    ok_cyc3, _ = verify_profile(cyc3, 3, check_all_branches=True)
    check(not ok_cyc3, "3-cycle should be unsolvable")

    # 4b. Self-restoring bundle breaks the cycle: add r to bundle 3's initiation as well -> (1,2),(2,4),(4,5)
    #Wait: (1,2) initiates p(1) terminates q(2); (2,4) initiates q(2) terminates r(4);
    # (5,1) initiates p|r (5) and terminates p(1), so T_3 \ I_3 = 0 -> bundle 3 can go last!
    restored3 = ((1, 2), (2, 4), (5, 1))
    ok_restored3, _ = verify_profile(restored3, 3, check_all_branches=True)
    check(ok_restored3, "self-restoring bundle should unlock valid order")

    # 4c. 4-bundle unique chain on 3 fluents:
    # B1=(1,0), B2=(2,1), B3=(4,2), B4=(0,4) -> pure terms: {},{p},{q},{r}, U={p,q,r}
    # Only B4 has pure_term & U == 4? No, B4 terminates r in U! Wait: I_all = {p,q,r}.
    # Make B4=(1,0) no: B1=(1,0), B2=(2,1), B3=(4,2), B4=(0,0) -> B4 has pure_term=0.
    # For unique order (4,3,2,1): B1=(1,2|4), B2=(2,4), B3=(4,0), B4=(0,1|2|4) -> B4 fails U={p,q,r}.
    # Correct unique order (1,2,3,4):
    # B1=(1,0) [init p], B2=(2,1) [init q, term p], B3=(4,2) [init r, term q], B4=(0,4)? No, B4 must not term r.
    # Let I_1={p},T_1={q,r}; I_2={q},T_2={r}; I_3={r},T_3={}; I_4={}?
    # Order (1,2,3): B3=(4,0) goes last (U={p,q,r}, T_3\I_3=0), then U={p,q}, B2=(2,4) has T_2\I_2={r} disjoint from {p,q},
    # then U={p}, B1=(1,6) has T_1\I_1={q,r} disjoint from {p}! Unique order is (B1, B2, B3)!
    # Extend to 4 bundles: B0=(0,7) must go BEFORE B1,B2,B3 -> unique order (B0, B1, B2, B3)!
    chain4 = ((0, 7), (1, 6), (2, 4), (4, 0))
    ok_chain4, br_chain4 = verify_profile(chain4, 3, check_all_branches=True)
    check(ok_chain4 and br_chain4 == 1, f"expected unique branch for chain4, got {br_chain4}")

    print(
        f"MULTI_BUNDLE_ORDER_PASS "
        f"3bundle_2f={solvable_3}/4096 "
        f"branches_3b={total_branches_3} "
        f"2bundle_2f={solvable_2}/256 "
        f"4bundle_disjoint_2f={solvable_4_disjoint}/6561 "
        f"witnesses=3/3"
    )


if __name__ == "__main__":
    main()
