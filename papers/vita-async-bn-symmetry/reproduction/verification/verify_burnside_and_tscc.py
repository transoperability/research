#!/usr/bin/env python3
"""Exact integer verifier for signed-coordinate (B_N) Burnside orbit counts
a_{N,K} (1 <= N <= 6, 0 <= K <= N) and N=2 terminal strongly connected
components (terminal SCCs) across synchronous, single-node asynchronous, and
general non-empty-subset asynchronous update rules.

Zero floating-point arithmetic, zero true-division operators, and zero assert
statements (all checks use explicit runtime guards so -I -B and -I -B -O behave
identically).
"""

from collections import Counter
from itertools import permutations, product
import math


EXPECTED_ORBITS = {
    1: [1, 3],
    2: [1, 11, 43],
    3: [1, 35, 1340, 352744],
    4: [1, 112, 69628, 2057949075, 48038431091088416],
    5: [
        1,
        341,
        5019707,
        16545227713085,
        948081740140538081570897,
        380599384721589407253467900488697416122580992,
    ],
    6: [
        1,
        1044,
        458298187,
        186984372830672638,
        18465120810341311485367202790064,
        6354118286650545876156325649817738421231492645113799107765,
        855078259470366302349805557728811063553678427681966288752681049145413905791637049449915971376284411737392807936,
    ],
}


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def signed_cycle_types(n, max_pair=None):
    """Yield all signed cycle types of B_n as sorted tuples of (length, parity)."""
    if n == 0:
        yield ()
        return
    if max_pair is None:
        max_pair = (n, 1)
    for d in range(min(n, max_pair[0]), 0, -1):
        for s in (1, 0):
            if (d, s) > max_pair:
                continue
            for rest in signed_cycle_types(n - d, (d, s)):
                yield ((d, s),) + rest


def conjugacy_class_size(n, ctype):
    """Exact conjugacy class size of signed cycle type ctype in B_n."""
    cnt = Counter(ctype)
    centralizer = 1
    for (d, _s), mult in cnt.items():
        centralizer *= math.factorial(mult) * ((2 * d) ** mult)
    group_order = (1 << n) * math.factorial(n)
    q, r = divmod(group_order, centralizer)
    require(r == 0 and q * centralizer == group_order, f"Non-integer class size for {ctype}")
    return q


def build_representative(ctype):
    """Canonical representative g = (sigma, eps) in B_n for signed cycle type ctype.

    Action on state x in {0,1}^n: (g.x)[sigma[j]] = x[j] ^ eps[sigma[j]].
    """
    sigma = []
    eps = []
    idx = 0
    for d, s in ctype:
        for k in range(d):
            sigma.append(idx + ((k + 1) % d))
            eps.append(s if k == 0 else 0)
        idx += d
    return sigma, eps


def compose_signed(g1, g2):
    s1, e1 = g1
    s2, e2 = g2
    n = len(s1)
    s = [s1[s2[j]] for j in range(n)]
    e = [0] * n
    for j in range(n):
        t = s1[s2[j]]
        e[t] = e2[s2[j]] ^ e1[t]
    return s, e


def power_signed(g, exp):
    n = len(g[0])
    res = (list(range(n)), [0] * n)
    for _ in range(exp):
        res = compose_signed(g, res)
    return res


def perm_cycles(sigma):
    n = len(sigma)
    vis = [False] * n
    cycs = []
    for i in range(n):
        if not vis[i]:
            cyc = []
            cur = i
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                cur = sigma[cur]
            cycs.append(cyc)
    return cycs


def count_fixed_tables_by_indegree(n, g_pow, parity):
    """Count Boolean functions h: {0,1}^n -> {0,1} satisfying
    h(g_pow(x)) = h(x) ^ parity with at most K essential variables,
    for each K in 0..n, via Mobius inversion over sigma^d-invariant subsets.
    """
    sigma, eps = g_pow
    cycs = perm_cycles(sigma)
    m = len(cycs)
    subset_count = 1 << m
    F = [0] * subset_count
    sizes = [0] * subset_count

    for mask in range(subset_count):
        coords = []
        for idx in range(m):
            if (mask >> idx) & 1:
                coords.extend(cycs[idx])
        k = len(coords)
        sizes[mask] = k
        pos = {c: i for i, c in enumerate(coords)}
        num_states = 1 << k
        nxt = [0] * num_states
        for st in range(num_states):
            ns = 0
            for i, c in enumerate(coords):
                bit = (st >> i) & 1
                nb = bit ^ eps[sigma[c]]
                ns |= nb << pos[sigma[c]]
            nxt[st] = ns
        vis = [False] * num_states
        orbits = 0
        ok = True
        for st in range(num_states):
            if not vis[st]:
                cur = st
                olen = 0
                while not vis[cur]:
                    vis[cur] = True
                    cur = nxt[cur]
                    olen += 1
                if parity == 1 and (olen % 2 == 1):
                    ok = False
                    break
                orbits += 1
        F[mask] = (1 << orbits) if ok else 0

    E = list(F)
    for i in range(m):
        bit = 1 << i
        for mask in range(subset_count):
            if mask & bit:
                E[mask] -= E[mask ^ bit]

    for val in E:
        require(val >= 0, "Negative Mobius count encountered")

    cnt_le = [0] * (n + 1)
    for mask in range(subset_count):
        sz = sizes[mask]
        val = E[mask]
        for k_bound in range(sz, n + 1):
            cnt_le[k_bound] += val
    return cnt_le


def verify_burnside_table():
    """Verify exact B_N Burnside orbit counts a_{N,K} for N=1..6, 0<=K<=N."""
    for n in range(1, 7):
        group_order = (1 << n) * math.factorial(n)
        class_sum = 0
        weighted_sums = [0] * (n + 1)
        for ctype in signed_cycle_types(n):
            csize = conjugacy_class_size(n, ctype)
            class_sum += csize
            g = build_representative(ctype)
            cache = {}
            prod_le = [1] * (n + 1)
            for d, s in ctype:
                if (d, s) not in cache:
                    g_pow = power_signed(g, d)
                    cache[(d, s)] = count_fixed_tables_by_indegree(n, g_pow, s)
                arr = cache[(d, s)]
                for k_bound in range(n + 1):
                    prod_le[k_bound] *= arr[k_bound]
            for k_bound in range(n + 1):
                weighted_sums[k_bound] += csize * prod_le[k_bound]
        require(class_sum == group_order, f"Class size sum mismatch at N={n}")
        computed = []
        for k_bound in range(n + 1):
            q, r = divmod(weighted_sums[k_bound], group_order)
            require(
                r == 0 and q * group_order == weighted_sums[k_bound],
                f"Burnside sum not divisible by |B_{n}| at K={k_bound}",
            )
            computed.append(q)
        require(
            computed == EXPECTED_ORBITS[n],
            f"Orbit table mismatch at N={n}: got {computed}",
        )
        require(computed[0] == 1, f"a_{n},0 != 1")

    a55 = EXPECTED_ORBITS[5][5]
    a66 = EXPECTED_ORBITS[6][6]
    require(len(str(a55)) == 45, "a_{5,5} digit count mismatch")
    require(380599 * (10 ** 39) < a55 < 380600 * (10 ** 39), "a_{5,5} magnitude mismatch")
    require(len(str(a66)) == 111, "a_{6,6} digit count mismatch")
    require(855078 * (10 ** 105) < a66 < 855079 * (10 ** 105), "a_{6,6} magnitude mismatch")


def apply_b_state(g, st, n):
    perm, eps = g
    ns = 0
    for j in range(n):
        ns |= (((st >> j) & 1) ^ eps[perm[j]]) << perm[j]
    return ns


def apply_b_inv_state(g, st, n):
    perm, eps = g
    ns = 0
    for j in range(n):
        ns |= (((st >> perm[j]) & 1) ^ eps[perm[j]]) << j
    return ns


def verify_bruteforce_n1_n2():
    """Cross-check N=1 (4 maps) and N=2 (256 maps) by direct B_N orbit enumeration."""
    for n in (1, 2):
        group = [
            (list(perm), list(eps))
            for perm in permutations(range(n))
            for eps in product((0, 1), repeat=n)
        ]
        num_states = 1 << n
        orbits_by_k = [set() for _ in range(n + 1)]
        for f in product(range(num_states), repeat=num_states):
            mx_ess = 0
            for coord in range(n):
                ess = 0
                for var in range(n):
                    dep = False
                    for st in range(num_states):
                        if ((f[st] >> coord) & 1) != ((f[st ^ (1 << var)] >> coord) & 1):
                            dep = True
                            break
                    if dep:
                        ess += 1
                if ess > mx_ess:
                    mx_ess = ess
            canon = None
            for g in group:
                gf = tuple(
                    apply_b_state(g, f[apply_b_inv_state(g, st, n)], n)
                    for st in range(num_states)
                )
                if canon is None or gf < canon:
                    canon = gf
            for k_bound in range(mx_ess, n + 1):
                orbits_by_k[k_bound].add(canon)
        bf_counts = [len(s) for s in orbits_by_k]
        require(
            bf_counts == EXPECTED_ORBITS[n],
            f"Brute-force orbit mismatch at N={n}: {bf_counts}",
        )


def terminal_sccs(adj):
    """Return sorted tuple of sorted-tuple terminal SCCs for a finite digraph."""
    nodes = sorted(adj.keys())
    reach = {}
    for u in nodes:
        vis = {u}
        stack = [u]
        while stack:
            cur = stack.pop()
            for nxt in adj[cur]:
                if nxt not in vis:
                    vis.add(nxt)
                    stack.append(nxt)
        reach[u] = vis
    seen = set()
    sccs = []
    for u in nodes:
        if u not in seen:
            comp = tuple(sorted(v for v in nodes if v in reach[u] and u in reach[v]))
            seen.update(comp)
            sccs.append(comp)
    term = []
    for comp in sccs:
        comp_set = set(comp)
        if all(v in comp_set for u in comp for v in adj[u]):
            term.append(comp)
    return tuple(sorted(term))


def verify_n2_terminal_sccs():
    """Verify terminal SCC separations across all 256 two-node Boolean maps."""
    b2 = [
        (list(perm), list(eps))
        for perm in permutations(range(2))
        for eps in product((0, 1), repeat=2)
    ]

    def canon_b2(f):
        return min(
            tuple(apply_b_state(g, f[apply_b_inv_state(g, st, 2)], 2) for st in range(4))
            for g in b2
        )

    c_sa = 0
    c_ag = 0
    c_sg = 0
    c_all3 = 0
    orb_sa = set()
    orb_ag = set()
    orb_sg = set()
    orb_all3 = set()
    witness_res = None

    for f in product(range(4), repeat=4):
        adj_sync = {x: {f[x]} for x in range(4)}
        adj_async1 = {
            x: {(x & 2) | (f[x] & 1), (x & 1) | (f[x] & 2)} for x in range(4)
        }
        adj_gen = {x: adj_async1[x] | {f[x]} for x in range(4)}
        ts = terminal_sccs(adj_sync)
        ta = terminal_sccs(adj_async1)
        tg = terminal_sccs(adj_gen)
        cf = canon_b2(f)
        if ts != ta:
            c_sa += 1
            orb_sa.add(cf)
        if ta != tg:
            c_ag += 1
            orb_ag.add(cf)
        if ts != tg:
            c_sg += 1
            orb_sg.add(cf)
        if ts != ta and ta != tg and ts != tg:
            c_all3 += 1
            orb_all3.add(cf)
        if f == (3, 0, 0, 0):
            witness_res = (ts, ta, tg)

    require(c_sa == 67 and len(orb_sa) == 12, f"sync!=async1 mismatch: {c_sa}, {len(orb_sa)}")
    require(c_ag == 16 and len(orb_ag) == 3, f"async1!=gen mismatch: {c_ag}, {len(orb_ag)}")
    require(c_sg == 63 and len(orb_sg) == 11, f"sync!=gen mismatch: {c_sg}, {len(orb_sg)}")
    require(c_all3 == 12 and len(orb_all3) == 2, f"all3 mismatch: {c_all3}, {len(orb_all3)}")
    require(
        witness_res == (((0, 3),), ((0, 1, 2),), ((0, 1, 2, 3),)),
        f"Witness [3,0,0,0] mismatch: {witness_res}",
    )


def main():
    verify_burnside_table()
    verify_bruteforce_n1_n2()
    verify_n2_terminal_sccs()
    print("BURNSIDE_AND_TSCC_PASS")
    print("burnside: n1_n6=27_ok bruteforce_n1_n2=ok a55=45d a66=111d")
    print("tscc_n2: sa=67(12o) ag=16(3o) sg=63(11o) all3=12(2o)")
    print("witness_[3,0,0,0]: sync={0,3} async1={0,1,2} gen={0,1,2,3}")


if __name__ == "__main__":
    main()
