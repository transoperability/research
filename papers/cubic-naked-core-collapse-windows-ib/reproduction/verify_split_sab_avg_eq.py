from fractions import Fraction
from itertools import combinations


def avg_eq_payoff(n, adj, coalition):
    s_set = set(coalition)
    k = len(coalition)
    v = {}
    for i in coalition:
        d = len(adj[i] & s_set)
        e = k - 1 - d
        v[i] = Fraction(n * d - e)
    u = {}
    for i in coalition:
        nbrs = adj[i] & s_set
        d = len(nbrs)
        tot = v[i] + sum((v[j] for j in nbrs), Fraction(0))
        u[i] = tot * Fraction(1, d + 1)
    return u


def is_connected(adj, coalition):
    if not coalition:
        return False
    s_set = set(coalition)
    start = coalition[0]
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v in s_set and v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == len(s_set)


def check_partition_sc(n, adj, partition):
    """Check strict-core stability over ALL nonempty coalitions S <= V (1 <= |S| <= n)."""
    u_pi = {}
    for block in partition:
        u_pi.update(avg_eq_payoff(n, adj, block))
    verts = list(range(n))
    for r in range(1, n + 1):
        for comb in combinations(verts, r):
            u_s = avg_eq_payoff(n, adj, comb)
            if all(u_s[i] >= u_pi[i] for i in comb) and any(u_s[i] > u_pi[i] for i in comb):
                return False, comb
    return True, None


def build_split_cluster(a, b, p_tuple, branch_lens):
    m = a + b
    adj = {i: set() for i in range(m)}
    for i in range(a):
        for j in range(i + 1, a):
            adj[i].add(j)
            adj[j].add(i)
        for j in range(a, m):
            adj[i].add(j)
            adj[j].add(i)
    nxt = m
    br = {k: [] for k in range(m)}
    for k in range(m):
        for _ in range(p_tuple[k]):
            adj[nxt] = {k}
            adj[k].add(nxt)
            nxt += 1
        for L in branch_lens[k]:
            prev = k
            bverts = []
            for _ in range(L):
                adj[nxt] = {prev}
                adj[prev].add(nxt)
                bverts.append(nxt)
                prev = nxt
                nxt += 1
            br[k].append(bverts)
    return nxt, adj, br


def run_algebraic_grid():
    grid_checks = 0
    # 1. Naked-core payoff gap identities for S_{a,b} = K_a + \overline{K_b}
    for a in range(2, 12):
        for b in range(1, 25):
            m = a + b
            for mult in (2, 3):
                n = mult * m
                vu_m = Fraction(m * n - (m - 1))
                vv_m = Fraction((a + 1) * n - (2 * m - 2 - a))
                vx_m = Fraction(n - (2 * m - 2))
                ua_m = (a * vu_m + b * vv_m + vx_m) * Fraction(1, m + 1)
                ub_m = (vv_m + vx_m + a * vu_m) * Fraction(1, a + 2)

                vu_s = Fraction((m - 1) * n)
                vv_s = Fraction(a * n - (b - 1))
                ua_s = (a * vu_s + b * vv_s) * Fraction(1, m)
                ub_s = (vv_s + a * vu_s) * Fraction(1, a + 1)

                lhs_a = Fraction(m * (m + 1)) * (ua_m - ua_s)
                rhs_a = Fraction(
                    (b * (b + 1) + 2 * a) * n
                    - m * m * m
                    - a * a
                    - 2 * a * b
                    + 2 * a
                    + b
                )
                if lhs_a != rhs_a:
                    raise ValueError(f"S_{{{a},{b}}} A-side gap identity failed at n={n}")

                lhs_b = Fraction((a + 1) * (a + 2)) * (ub_m - ub_s)
                rhs_b = Fraction(
                    (3 * a + 2 - a * b) * n
                    - a * a * a
                    - a * a * b
                    - 3 * a * a
                    - 4 * a * b
                    + a
                    - 2 * b
                    + 2
                )
                if lhs_b != rhs_b:
                    raise ValueError(f"S_{{{a},{b}}} B-side gap identity failed at n={n}")

                if mult == 2 and a == 2:
                    if lhs_a != Fraction(b * (b * b - 3) + 8) or lhs_a <= 0:
                        raise ValueError(f"S_{{2,{b}}} immunity failed")
                if mult == 3 and a in (3, 4):
                    if lhs_a <= 0:
                        raise ValueError(f"S_{{{a},{b}}} P2 immunity failed")
                grid_checks += 1

    # 2. Exact I_b-side local-star gap law on S_{a,b}:
    #    (p_v + a + 1) * (u_{v0}(M) - u_{v0}(H_{v0})) == (a - 2)*(b - 1)*p_v + c0(a, b)
    for a in range(2, 10):
        for b in range(1, 13):
            m = a + b
            for p_v in range(1, 12):
                n = p_v + 2 * m - 1
                v0_m = Fraction((p_v + a) * n - (n - 1 - p_v - a))
                vx_m = Fraction(2)
                vu_m = Fraction(m * n - (n - 1 - m))
                u_m = (v0_m + p_v * vx_m + a * vu_m) * Fraction(1, p_v + a + 1)

                v0_h = Fraction((p_v + a) * n)
                vx_h = Fraction(n - (p_v + a - 1))
                vu_h = Fraction(a * n - p_v)
                u_h = (v0_h + p_v * vx_h + a * vu_h) * Fraction(1, p_v + a + 1)

                lhs = Fraction(p_v + a + 1) * (u_m - u_h)
                c1 = (a - 2) * (b - 1)
                c0 = 2 * a * b * (a + b - 1) - a * (a - 1) - 2 * (b - 1)
                rhs = Fraction(c1 * p_v + c0)
                if lhs != rhs or lhs <= 0:
                    raise ValueError(f"Local-star gap failed for a={a}, b={b}, p_v={p_v}")
                if a == 2 and rhs != Fraction(2 * b * (2 * b + 1)):
                    raise ValueError(f"S_{{2,{b}}} p_v-invariance failed")
                if b == 1 and rhs != Fraction(a * (a + 1)):
                    raise ValueError(f"S_{{{a},1}} p_v-invariance failed")
                grid_checks += 1
    return grid_checks


def run_instance_checks():
    cases = [
        ("S_{2,1} all-P1", 2, 1, (1, 1, 1), [[] for _ in range(3)], True, None),
        ("S_{2,2} all-P1", 2, 2, (1, 1, 1, 1), [[] for _ in range(4)], True, None),
        ("S_{2,2} heavy p_v0=3", 2, 2, (1, 1, 3, 1), [[] for _ in range(4)], True, None),
        ("S_{2,3} all-P1", 2, 3, (1, 1, 1, 1, 1), [[] for _ in range(5)], True, None),
        ("S_{2,4} all-P1", 2, 4, (1, 1, 1, 1, 1, 1), [[] for _ in range(6)], True, None),
        ("S_{3,1} all-P1", 3, 1, (1, 1, 1, 1), [[] for _ in range(4)], False, (0, 1, 2, 3)),
        ("S_{3,1} all-P2", 3, 1, (0, 0, 0, 0), [[2] for _ in range(4)], True, None),
        ("S_{3,2} all-P1", 3, 2, (1, 1, 1, 1, 1), [[] for _ in range(5)], False, (0, 1, 2, 3, 4)),
        ("S_{3,2} all-P2", 3, 2, (0, 0, 0, 0, 0), [[2] for _ in range(5)], True, None),
    ]
    for label, a, b, p_tup, br_lens, expected_sc, expected_blk in cases:
        m = a + b
        n, adj, br = build_split_cluster(a, b, p_tup, br_lens)
        if all(len(x) == 0 for x in br_lens):
            part = [tuple(range(n))]
        else:
            core = list(range(m)) + [br[k][0][0] for k in range(m)]
            outers = [(br[k][0][1],) for k in range(m)]
            part = [tuple(core)] + outers
        ok, blk = check_partition_sc(n, adj, part)
        if ok != expected_sc or blk != expected_blk:
            raise ValueError(f"Instance {label} failed: got ok={ok}, blk={blk}")
    return len(cases)


def run_negative_controls():
    """Confirm verifier rejects tampered blocking expectations and perturbed identities."""
    neg_ok = 0
    # 1. S_{3,1} all-P1 must NOT be strictly core stable
    n, adj, _ = build_split_cluster(3, 1, (1, 1, 1, 1), [[] for _ in range(4)])
    ok, blk = check_partition_sc(n, adj, [tuple(range(n))])
    if (not ok) and blk == (0, 1, 2, 3):
        neg_ok += 1
    else:
        raise ValueError("Negative control 1 failed: S_{3,1} all-P1 was not blocked by naked core")
    # 2. Perturbing Theorem 1 constant term by +1 must fail identity
    a, b = 3, 2
    m = a + b
    n2 = 2 * m
    vu_m = Fraction(m * n2 - (m - 1))
    vv_m = Fraction((a + 1) * n2 - (2 * m - 2 - a))
    vx_m = Fraction(n2 - (2 * m - 2))
    ua_m = (a * vu_m + b * vv_m + vx_m) * Fraction(1, m + 1)
    vu_s = Fraction((m - 1) * n2)
    vv_s = Fraction(a * n2 - (b - 1))
    ua_s = (a * vu_s + b * vv_s) * Fraction(1, m)
    lhs_a = Fraction(m * (m + 1)) * (ua_m - ua_s)
    rhs_bad = Fraction((b * (b + 1) + 2 * a) * n2 - m * m * m - a * a - 2 * a * b + 2 * a + b + 1)
    if lhs_a != rhs_bad:
        neg_ok += 1
    else:
        raise ValueError("Negative control 2 failed: perturbed identity matched")
    return neg_ok


def main(negative=False):
    if negative:
        print("[NEGATIVE] Tampered expectation: asserting S_{3,1} all-P1 is in SC(G)")
        n, adj, _ = build_split_cluster(3, 1, (1, 1, 1, 1), [[] for _ in range(4)])
        ok, blk = check_partition_sc(n, adj, [tuple(range(n))])
        if ok:
            print("STATUS=UNEXPECTED_PASS")
            return 0
        print(f"STATUS=FAIL (caught blocker={blk})")
        return 1
    grid_checks = run_algebraic_grid()
    inst_checks = run_instance_checks()
    neg_checks = run_negative_controls()
    print(f"GRID_CHECKS={grid_checks}")
    print(f"INSTANCE_CHECKS={inst_checks}")
    print(f"NEG_CTRL_CHECKS={neg_checks}")
    print("STATUS=PASS")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main(negative=("--negative" in sys.argv[1:])))
