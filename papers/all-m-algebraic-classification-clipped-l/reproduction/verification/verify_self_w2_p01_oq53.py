"""
Strict pure-integer dual-mode verifier for:
All-m Algebraic Classification of Clipped L-Shaped Apery Sets, Split Eviction
Drops, and Complete Modulo-4 Closure of S0 = <3d+2, 2d+2, 3d+1>, h = 3d+3.

Uses only Python stdlib (sys). Zero floats, zero divisions, zero modulo,
zero asserts. Supports --negative for tamper rejection verification.
"""
import sys


def exact_mod(val, modulus):
    """Pure-integer remainder in [0, modulus - 1] via repeated subtraction."""
    r = val
    if r < 0:
        step = modulus
        while r + step < 0:
            step = step + step
        while r < 0:
            while r + step < 0:
                step = step + step
            if r + step >= 0 and step > modulus:
                half = step
                # avoid division: use doubling from modulus
                step = modulus
                while r + (step + step) < 0:
                    step = step + step
                r = r + step
            else:
                r = r + step
            if step > modulus:
                step = modulus
    if r >= modulus:
        # binary doubling subtraction without / or // or %
        powers = []
        p = modulus
        while p <= r:
            powers.append(p)
            p = p + p
        for p in reversed(powers):
            if r >= p:
                r = r - p
    return r


def apery_dijkstra(gens, x):
    """Compute exact Apery set Ap(S, x) by shortest-path relaxation."""
    dist = [None] * x
    dist[0] = 0
    visited = [False] * x
    for _ in range(x):
        best_r = -1
        best_d = None
        for r in range(x):
            if not visited[r] and dist[r] is not None:
                if best_d is None or dist[r] < best_d:
                    best_d = dist[r]
                    best_r = r
        if best_r < 0:
            break
        visited[best_r] = True
        for g in gens:
            nr = exact_mod(best_r + g, x)
            nd = best_d + g
            if dist[nr] is None or nd < dist[nr]:
                dist[nr] = nd
    return dist


def check(cond, msg, results, negative_mode=False):
    if cond:
        results.append(("PASS", msg))
    else:
        results.append(("FAIL", msg))
        if not negative_mode:
            return False
    return True


def run_all(negative_mode=False):
    results = []
    # Tamper factor for negative test: flips expected drop coefficient on E_A
    tamper = 1 if negative_mode else 0

    # Gate 1: Fundamental syzygies across d = 4m and d = 4m+1 (m = 1..10)
    ok1 = True
    for rmod in (0, 1):
        for m in range(1, 11):
            d = 4 * m + rmod
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            if not (g2 == x - 1 and h == x + 1 and 3 * g1 == 2 * h and g2 + h == 2 * x):
                ok1 = False
            if not (3 * g1 + g2 == 2 * x + h and 3 * g1 + 2 * g2 == 4 * x):
                ok1 = False
    check(ok1, "Gate 1: Fundamental syzygies hold for all m=1..10 (r=0,1)", results, negative_mode)

    # Gate 2: Contiguous interval bijection of T0 = R_A U R_B onto Z/xZ (m = 1..10)
    ok2 = True
    for rmod in (0, 1):
        for m in range(1, 11):
            d = 4 * m + rmod
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            k = 2 * m + 2 + rmod
            T0 = []
            for c1 in range(3):
                for c2 in range(k):
                    T0.append((c1, c2))
            for c1 in range(3, 3 * m + 1):
                for c2 in range(2):
                    T0.append((c1, c2))
            if len(T0) != x:
                ok2 = False
                continue
            seen = set()
            for c1, c2 in T0:
                res = exact_mod(c1 * g1 + c2 * g2, x)
                if res in seen:
                    ok2 = False
                seen.add(res)
            if len(seen) != x:
                ok2 = False
    check(ok2, "Gate 2: L-shaped region T0 = R_A U R_B is a bijection mod x (m=1..10)", results, negative_mode)

    # Gate 3: Three outer corner reductions (0,k), (3,2), (3m+1,0) into T0 (m = 1..10)
    ok3 = True
    for rmod in (0, 1):
        for m in range(1, 11):
            d = 4 * m + rmod
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            k = 2 * m + 2 + rmod
            # Corner (0, k) -> (3m-2, 0) with drop (3 + rmod) * x
            if k * g2 - (3 * m - 2) * g1 != (3 + rmod) * x:
                ok3 = False
            # Corner (3, 2) -> (0, 0) with drop 4 * x
            if 3 * g1 + 2 * g2 != 4 * x:
                ok3 = False
            # Corner (3m+1, 0) -> (0, k-2) with drop (1 - rmod) * x
            if (3 * m + 1) * g1 - (k - 2) * g2 != (1 - rmod) * x:
                ok3 = False
    check(ok3, "Gate 3: Exact three outer corner reductions hold (m=1..10, r=0,1)", results, negative_mode)

    # Gate 4: Exact Ap(S0, x) matches T0 weights via Dijkstra (m = 1..8)
    ok4 = True
    for rmod in (0, 1):
        for m in range(1, 9):
            d = 4 * m + rmod
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            k = 2 * m + 2 + rmod
            ap0 = apery_dijkstra([x, g1, g2], x)
            for c1 in range(3):
                for c2 in range(k):
                    v = c1 * g1 + c2 * g2
                    if ap0[exact_mod(v, x)] != v:
                        ok4 = False
            for c1 in range(3, 3 * m + 1):
                for c2 in range(2):
                    v = c1 * g1 + c2 * g2
                    if ap0[exact_mod(v, x)] != v:
                        ok4 = False
    check(ok4, "Gate 4: Dijkstra Ap(S0, x) equals T0 weights identically (m=1..8)", results, negative_mode)

    # Gate 5: Exact eviction set E_A U E_B, split vs uniform drops, Bellman-Ford (m = 1..8)
    ok5 = True
    for rmod in (0, 1):
        drop_A_mult = (1 + rmod) + tamper  # 1 for r=0, 2 for r=1
        for m in range(1, 9):
            d = 4 * m + rmod
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            k = 2 * m + 2 + rmod
            ap0 = apery_dijkstra([x, g1, g2], x)
            ap1 = apery_dijkstra([x, g1, g2, h], x)
            ev_count = 0
            for c1 in range(3):
                for c2 in range(k):
                    v = c1 * g1 + c2 * g2
                    r = exact_mod(v, x)
                    if c2 == k - 1:
                        if ap0[r] - ap1[r] != drop_A_mult * x:
                            ok5 = False
                        if ap1[r] != (c1 + 3 * m - 2) * g1 + h:
                            ok5 = False
                        ev_count = ev_count + 1
                    else:
                        if ap1[r] != ap0[r]:
                            ok5 = False
            for c1 in range(3, 3 * m + 1):
                for c2 in range(2):
                    v = c1 * g1 + c2 * g2
                    r = exact_mod(v, x)
                    if c2 == 1:
                        if ap0[r] - ap1[r] != 2 * x:
                            ok5 = False
                        if ap1[r] != (c1 - 3) * g1 + h:
                            ok5 = False
                        ev_count = ev_count + 1
                    else:
                        if ap1[r] != ap0[r]:
                            ok5 = False
            if ev_count != 3 * m + 1:
                ok5 = False
    check(ok5, "Gate 5: Ev(h) = E_A U E_B, split(1x,2x)/uniform(2x) drops (m=1..8)", results, negative_mode)

    # Gate 6: Closed-form F(S0), F(S), L0, L1, and a*(h) (m = 1..8)
    ok6 = True
    for rmod in (0, 1):
        for m in range(1, 9):
            d = 4 * m + rmod
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            k = 2 * m + 2 + rmod
            ap0 = apery_dijkstra([x, g1, g2], x)
            ap1 = apery_dijkstra([x, g1, g2, h], x)
            F0_exp = 24 * m * m + (18 + 18 * rmod) * m + (3 + 8 * rmod)
            F1_exp = 24 * m * m + (6 + 18 * rmod) * m + (2 + 5 * rmod)
            if max(ap0) - x != F0_exp or max(ap1) - x != F1_exp:
                ok6 = False
            if F0_exp - F1_exp != g2:
                ok6 = False
            # Extension order a*(h) = max{a >= 0 : w0(a*h mod x) >= a*h} = k - 1
            a_star = 0
            for a in range(x + 1):
                if ap0[exact_mod(a * h, x)] >= a * h:
                    a_star = a
            if a_star != k - 1:
                ok6 = False
            # Exhaustive minimal-representation check: L0 = (3m+3r, k-1), L1 = (3m+3r, k-2)
            max_w0 = max(ap0)
            L0_c1 = 0
            L0_c2 = 0
            L1_c1 = 0
            L1_c2 = 0
            extra_cnt = 0
            c1 = 0
            while c1 * g1 <= max_w0:
                c2 = 0
                while c1 * g1 + c2 * g2 <= max_w0:
                    v = c1 * g1 + c2 * g2
                    res = exact_mod(v, x)
                    if v == ap0[res]:
                        if c1 > L0_c1:
                            L0_c1 = c1
                        if c2 > L0_c2:
                            L0_c2 = c2
                        if ap1[res] == ap0[res]:
                            if c1 > L1_c1:
                                L1_c1 = c1
                            if c2 > L1_c2:
                                L1_c2 = c2
                        if c1 > 3 * m:
                            extra_cnt = extra_cnt + 1
                    c2 = c2 + 1
                c1 = c1 + 1
            if (L0_c1, L0_c2) != (3 * m + 3 * rmod, k - 1):
                ok6 = False
            if (L1_c1, L1_c2) != (3 * m + 3 * rmod, k - 2):
                ok6 = False
            if extra_cnt != (0 if rmod == 0 else 6):
                ok6 = False
    check(ok6, "Gate 6: Exhaustive min-rep L0/L1=(3m+3r, k-1/k-2), F(S0), F(S), a*(h)=k-1 (m=1..8)", results, negative_mode)

    # Gate 7: Direct Bellman-Ford edge optimality on candidate weight u = w0 - drop*x (m = 1..8)
    ok7 = True
    for rmod in (0, 1):
        drop_A_mult = 1 + rmod
        for m in range(1, 9):
            d = 4 * m + rmod
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            k = 2 * m + 2 + rmod
            u = [0] * x
            for c1 in range(3):
                for c2 in range(k):
                    v = c1 * g1 + c2 * g2
                    r = exact_mod(v, x)
                    if c2 == k - 1:
                        u[r] = v - drop_A_mult * x
                    else:
                        u[r] = v
            for c1 in range(3, 3 * m + 1):
                for c2 in range(2):
                    v = c1 * g1 + c2 * g2
                    r = exact_mod(v, x)
                    if c2 == 1:
                        u[r] = v - 2 * x
                    else:
                        u[r] = v
            if u[0] != 0:
                ok7 = False
            for r in range(x):
                for g in (g1, g2, h):
                    if u[exact_mod(r + g, x)] > u[r] + g:
                        ok7 = False
    check(ok7, "Gate 7: Direct Bellman-Ford inequalities u(r+g) <= u(r)+g (m=1..8)", results, negative_mode)

    # Gate 8: Complete modulo-4 closure check for all d = 2..17 (all 4 residue classes)
    ok8 = True
    for d in range(2, 18):
        x = 3 * d + 2
        g1 = 2 * d + 2
        g2 = 3 * d + 1
        h = 3 * d + 3
        rmod4 = exact_mod(d, 4)
        ap0 = apery_dijkstra([x, g1, g2], x)
        ap1 = apery_dijkstra([x, g1, g2, h], x)
        if rmod4 in (2, 3):
            # m = (d + 2) // 4 computed purely without division
            m = 1
            while 4 * m - (4 - rmod4) < d:
                m = m + 1
            k = 2 * m + (0 if rmod4 == 2 else 1)
            expected_ev = 3 * m - 2
            expected_clip = 0
        else:
            m = 1
            while 4 * m + rmod4 < d:
                m = m + 1
            k = 2 * m + 2 + rmod4
            expected_ev = 3 * m + 1
            expected_clip = 1
        ev_cnt = sum(1 for r in range(x) if ap1[r] < ap0[r])
        if ev_cnt != expected_ev:
            ok8 = False
        # Compute L0,2 and L1,2 via T0
        rep = {}
        for c1 in range(3):
            for c2 in range(k):
                rep[exact_mod(c1 * g1 + c2 * g2, x)] = (c1, c2)
        for c1 in range(3, 3 * m + 1):
            for c2 in range(2):
                rep[exact_mod(c1 * g1 + c2 * g2, x)] = (c1, c2)
        L0_2 = max(c[1] for c in rep.values())
        L1_2 = max(rep[r][1] for r in range(x) if ap1[r] == ap0[r])
        if L0_2 - L1_2 != expected_clip:
            ok8 = False
    check(ok8, "Gate 8: All-d modulo-4 closure d=2..17 (clipping & |Ev(h)|)", results, negative_mode)

    passed = sum(1 for s, _ in results if s == "PASS")
    total = len(results)
    for status, msg in results:
        print(f"[{status}] {msg}")
    print(f"SUMMARY: {passed}/{total} PASS")
    return passed == total


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    ok = run_all(negative_mode=neg)
    sys.exit(0 if ok else 1)
