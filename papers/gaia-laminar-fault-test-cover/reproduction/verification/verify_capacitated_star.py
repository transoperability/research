#!/usr/bin/env python3
"""Pure-integer 5-ZERO verifier for capacitated pairwise-sum closed form (n=2..5, D=1..6)."""

import itertools


def brute_force_min_sum(caps, d_thresh):
    """Exact exhaustive integer search over 0 <= b_i <= c_i with b_i + b_j >= D."""
    n = len(caps)
    ranges = [range(c + 1) for c in caps]
    best = None
    for vec in itertools.product(*ranges):
        ok = True
        for i in range(n):
            for j in range(i + 1, n):
                if vec[i] + vec[j] < d_thresh:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            s = sum(vec)
            if best is None or s < best:
                best = s
    return best


def closed_form_min_sum(sorted_caps, d_thresh):
    """Closed-form minimum: None if c_1 + c_2 < D, else a + (n - 1) * (D - a)."""
    n = len(sorted_caps)
    if sorted_caps[0] + sorted_caps[1] < d_thresh:
        return None
    a = min(sorted_caps[0], d_thresh // 2)
    return a + (n - 1) * (d_thresh - a)


def main():
    total_vectors = 0
    feasible_vectors = 0
    infeasible_vectors = 0

    for n in range(2, 6):
        for d_thresh in range(1, 7):
            for caps in itertools.combinations_with_replacement(range(d_thresh + 1), n):
                total_vectors += 1
                bf = brute_force_min_sum(caps, d_thresh)
                cf = closed_form_min_sum(caps, d_thresh)
                if bf != cf:
                    raise RuntimeError(f"Mismatch at n={n}, D={d_thresh}, caps={caps}: bf={bf}, cf={cf}")
                if cf is None:
                    infeasible_vectors += 1
                else:
                    feasible_vectors += 1

    if total_vectors != 1676:
        raise RuntimeError(f"Expected 1676 sorted vectors, got {total_vectors}")

    # Verify joint detection + separation with shared trunk (c_0) treated as an (k+1)-th bundle
    joint_checks = 0
    for k in range(2, 5):
        for d_thresh in range(1, 5):
            for all_caps in itertools.combinations_with_replacement(range(d_thresh + 1), k + 1):
                # Test one permutation where trunk is minimum and one where trunk is maximum
                for trunk_first in (True, False):
                    if trunk_first:
                        c0, branches = all_caps[0], all_caps[1:]
                    else:
                        c0, branches = all_caps[-1], all_caps[:-1]
                    best = None
                    for t in range(c0 + 1):
                        for bvec in itertools.product(*(range(c + 1) for c in branches)):
                            ok = True
                            for i in range(k):
                                if t + bvec[i] < d_thresh:
                                    ok = False
                                    break
                                for j in range(i + 1, k):
                                    if bvec[i] + bvec[j] < d_thresh:
                                        ok = False
                                        break
                                if not ok:
                                    break
                            if ok:
                                val = t + sum(bvec)
                                if best is None or val < best:
                                    best = val
                    cf = closed_form_min_sum(all_caps, d_thresh)
                    if best != cf:
                        raise RuntimeError(f"Joint trunk mismatch at k={k}, D={d_thresh}, caps={all_caps}")
                    joint_checks += 1

    # Explicit Section 3 example: k=2, D=4, c_1=1, c_2=4, c_0=4 -> 7
    ex_val = closed_form_min_sum((1, 4, 4), 4)
    if ex_val != 7:
        raise RuntimeError(f"Expected 7 for (1,4,4) at D=4, got {ex_val}")

    print(
        f"CAPACITATED_STAR_PASS total_vectors={total_vectors} "
        f"feasible={feasible_vectors} infeasible={infeasible_vectors} "
        f"joint_trunk_checks={joint_checks} ex_1_4_4_D4={ex_val}"
    )


if __name__ == "__main__":
    main()
