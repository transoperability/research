"""Pure-integer verifier for asymmetric-cost anchored k-modal bracketing."""

from fractions import Fraction


def compute_pareto_sets(a, b, max_budget):
    """Return dict B -> set of resolvable (l, r) pairs."""
    sets = {0: {(1, 1)}}
    for budget in range(1, max_budget + 1):
        cur = set(sets[budget - 1])
        if budget >= a:
            prev = sets[budget - a]
            by_right = {}
            by_left = {}
            for l1, r1 in prev:
                by_right.setdefault(r1, set()).add(l1)
                by_left.setdefault(l1, set()).add(r1)
            for k in set(by_right.keys()) & set(by_left.keys()):
                for lm in by_right[k]:
                    for r in by_left[k]:
                        cur.add((lm + k, r))
        if budget >= b:
            prev = sets[budget - b]
            by_right = {}
            by_left = {}
            for l1, r1 in prev:
                by_right.setdefault(r1, set()).add(l1)
                by_left.setdefault(l1, set()).add(r1)
            for k in set(by_right.keys()) & set(by_left.keys()):
                for rm in by_left[k]:
                    for l in by_right[k]:
                        cur.add((l, k + rm))
        sets[budget] = cur
    return sets


def min_budget_dp(n, x, a, b, memo):
    """Exact recursive minimax cost for grid size n and anchor x."""
    if n <= 1:
        return 0
    key = (n, x, a, b)
    if key in memo:
        return memo[key]
    best = 1000000000
    for y in range(1, n + 1):
        if y == x:
            continue
        if y < x:
            c1 = min_budget_dp(x - 1, y, a, b, memo)
            c2 = min_budget_dp(n - y, x - y, a, b, memo)
            cost = a + (c1 if c1 >= c2 else c2)
        else:
            c1 = min_budget_dp(n - x, y - x, a, b, memo)
            c2 = min_budget_dp(y - 1, x, a, b, memo)
            cost = b + (c1 if c1 >= c2 else c2)
        if cost < best:
            best = cost
    memo[key] = best
    return best


def verify_t1():
    """Theorem 1: Exact arm-transfer recurrence vs DP & downward closure."""
    count = 0
    memo = {}
    for a, b, max_b in [(1, 1, 7), (1, 2, 8), (1, 3, 9), (2, 3, 8)]:
        sets = compute_pareto_sets(a, b, max_b)
        for budget in range(max_b + 1):
            cur = sets[budget]
            # Check downward closure
            for l, r in cur:
                if l > 1 and (l - 1, r) not in cur:
                    raise ValueError(f"Downward closure failed (l-1) at {(a, b, budget, l, r)}")
                if r > 1 and (l, r - 1) not in cur:
                    raise ValueError(f"Downward closure failed (r-1) at {(a, b, budget, l, r)}")
            # Cross-check against direct minimax DP on bounded grids
            max_n = max(l + r - 1 for l, r in cur)
            for n in range(1, min(max_n + 2, 16)):
                for x in range(1, n + 1):
                    l = x
                    r = n - x + 1
                    in_s = (l, r) in cur
                    dp_ok = min_budget_dp(n, x, a, b, memo) <= budget
                    if in_s != dp_ok:
                        raise ValueError(f"DP mismatch at {(a, b, budget, n, x)}")
            count += 1
    return count


def verify_t2():
    """Theorem 2: Mirror dominance, endpoint identity, coupled envelope, Fibonacci."""
    count = 0
    fib = [0, 1, 1]
    for _ in range(15):
        fib.append(fib[-1] + fib[-2])

    for a, b, max_b in [(1, 1, 8), (1, 2, 11), (1, 3, 11), (2, 3, 10)]:
        sets = compute_pareto_sets(a, b, max_b)
        L = [max(l for l, r in sets[B] if r == 1) for B in range(max_b + 1)]
        R = [max(r for l, r in sets[B] if l == 1) for B in range(max_b + 1)]
        M = [max(l + r - 1 for l, r in sets[B]) for B in range(max_b + 1)]
        for B in range(max_b + 1):
            # Mirror dominance (a <= b)
            for l, r in sets[B]:
                if l == 1 and (r, 1) not in sets[B]:
                    raise ValueError(f"Mirror dominance failed at {(a, b, B, r)}")
            if L[B] < R[B]:
                raise ValueError(f"L < R at {(a, b, B)}")
            # Coupled arm-sum envelope
            if B >= a and L[B] > L[B - a] + R[B - a]:
                raise ValueError(f"L envelope failed at {(a, b, B)}")
            if B >= b and R[B] > L[B - b] + R[B - b]:
                raise ValueError(f"R envelope failed at {(a, b, B)}")
            if M[B] > L[B] + R[B] - 1:
                raise ValueError(f"Box upper bound failed at {(a, b, B)}")
            # Endpoint-capacity identity M(B) == L(B+a) - 1
            if B + a <= max_b and M[B] != L[B + a] - 1:
                raise ValueError(f"Endpoint identity failed at {(a, b, B)}")
            # Symmetric Fibonacci specialization
            if a == 1 and b == 1:
                if M[B] != fib[B + 3] - 1 or L[B] != fib[B + 2] or R[B] != fib[B + 2]:
                    raise ValueError(f"Fibonacci mismatch at B={B}")
            count += 1

    # Strict Pareto separation witness at (a, b) = (1, 2), B = 6
    s12 = compute_pareto_sets(1, 2, 6)
    m6 = max(l + r - 1 for l, r in s12[6])
    l6 = max(l for l, r in s12[6] if r == 1)
    r6 = max(r for l, r in s12[6] if l == 1)
    if m6 != 14 or l6 != 11 or r6 != 6 or (l6 + r6 - 1) != 16:
        raise ValueError("Pareto separation witness failed")
    count += 1
    return count


def build_policy(a, b, max_budget):
    """Construct explicit next-probe table for (l, r, budget)."""
    sets = compute_pareto_sets(a, b, max_budget)
    policy = {}
    for B in range(1, max_budget + 1):
        for l, r in sets[B]:
            if l == 1 and r == 1:
                continue
            if (l, r) in sets[B - 1]:
                policy[(l, r, B)] = policy.get((l, r, B - 1))
                if policy[(l, r, B)] is not None:
                    continue
            found = None
            if B >= a and l > 1:
                prev = sets[B - a]
                for k in range(1, l):
                    if (l - k, k) in prev and (k, r) in prev:
                        found = ("L", k)
                        break
            if found is None and B >= b and r > 1:
                prev = sets[B - b]
                for k in range(1, r):
                    if (k, r - k) in prev and (l, k) in prev:
                        found = ("R", k)
                        break
            if found is None:
                raise ValueError(f"Missing policy witness at {(l, r, B)}")
            policy[(l, r, B)] = found
    return sets, policy


def run_anchored_search(f_vals, x0, a, b, budget, policy):
    """Simulate anchored search on f_vals[0..N+1] and verify local min + cost."""
    left_bound = 0
    right_bound = len(f_vals) - 1
    x = x0
    spent = 0
    rem = budget
    while right_bound - left_bound > 2:
        if not (f_vals[left_bound] > f_vals[x] and f_vals[right_bound] > f_vals[x]):
            raise ValueError("Valley sentinel invariant violated")
        l = x - left_bound
        r = right_bound - x
        side, k = policy[(l, r, rem)]
        if side == "L":
            y = x - k
            spent += a
            rem -= a
            if f_vals[y] <= f_vals[x]:
                right_bound = x
                x = y
            else:
                left_bound = y
        else:
            y = x + k
            spent += b
            rem -= b
            if f_vals[y] <= f_vals[x]:
                left_bound = x
                x = y
            else:
                right_bound = y
    if spent > budget:
        raise ValueError("Budget exceeded")
    if not (f_vals[x] <= f_vals[x - 1] and f_vals[x] <= f_vals[x + 1]):
        raise ValueError("Final point is not a discrete local minimum")
    return x, spent


def verify_t3_and_boundary():
    """Theorem 3: Bimodal/trimodal anchored execution + orientation reversal."""
    sets12, pol12 = build_policy(1, 2, 6)
    # Bimodal (k=2) grid N=5: f = [100, 9, 4, 7, 2, 5, 100], local mins at 2 and 4
    f_bimodal = [Fraction(100), Fraction(9), Fraction(4), Fraction(7), Fraction(2), Fraction(5), Fraction(100)]
    loc1, cost1 = run_anchored_search(f_bimodal, 4, 1, 2, 3, pol12)
    if cost1 > 3 or loc1 not in (2, 4):
        raise ValueError("Bimodal search failed")

    # Four local minima (positions 2,5,7,9) grid N=10: f = [100, 8, 3, 9, 5, 1, 6, 4, 7, 2, 8, 100]
    f_trimodal = [
        Fraction(100), Fraction(8), Fraction(3), Fraction(9), Fraction(5),
        Fraction(1), Fraction(6), Fraction(4), Fraction(7), Fraction(2),
        Fraction(8), Fraction(100),
    ]
    loc2, cost2 = run_anchored_search(f_trimodal, 8, 1, 2, 5, pol12)
    if cost2 > 5 or not (f_trimodal[loc2] <= f_trimodal[loc2 - 1] and f_trimodal[loc2] <= f_trimodal[loc2 + 1]):
        raise ValueError("Trimodal search failed")

    # Orientation reversal boundary control: (N=5, x=4) -> (4,2) in S_{1,2}(3),
    # whereas (N=5, x=2) -> (2,4) not in S_{1,2}(4) and in S_{1,2}(5).
    if (4, 2) not in sets12[3] or (2, 4) in sets12[4] or (2, 4) not in sets12[5]:
        raise ValueError("Orientation reversal control failed")

    # Boundary control: unanchored vs anchored stall at N=2, B=1 for (1,2)
    if (1, 2) in sets12[1] or (2, 1) not in sets12[1]:
        raise ValueError("Boundary asymmetry control failed")

    return 2, 2


def main():
    t1 = verify_t1()
    t2 = verify_t2()
    t3, boundary = verify_t3_and_boundary()
    total = t1 + t2 + t3 + boundary
    print(f"ASYMMETRIC_COST_BRACKETING_PASS total={total} T1={t1} T2={t2} T3={t3} boundary={boundary}")


if __name__ == "__main__":
    main()
