"""Pure-integer dual-solver verification for Weighted Cartesian Products and Hypercubes."""

import heapq
import sys


INF = 1000000000


def all_pairs_dijkstra(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    dist = [[INF] * n for _ in range(n)]
    for s in range(n):
        dist[s][s] = 0
        pq = [(0, s)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[s][u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[s][v]:
                    dist[s][v] = nd
                    heapq.heappush(pq, (nd, v))
    return dist


def all_pairs_floyd_warshall(n, edges):
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            for j in range(n):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
    return dist


def burn_number_from_dist(n, dist):
    full = (1 << n) - 1
    for b in range(1, n + 1):
        masks = []
        for r in range(b - 1, -1, -1):
            seen = set()
            rm = []
            for v in range(n):
                m = 0
                dv = dist[v]
                for u in range(n):
                    if dv[u] <= r:
                        m |= 1 << u
                if m not in seen:
                    seen.add(m)
                    rm.append(m)
            masks.append(rm)
        memo = {}

        def can(idx, covered):
            if covered == full:
                return True
            if idx == b:
                return False
            key = (idx, covered)
            if key in memo:
                return memo[key]
            for m in masks[idx]:
                if (m | covered) != covered:
                    if can(idx + 1, covered | m):
                        memo[key] = True
                        return True
            memo[key] = False
            return False

        if can(0, 0):
            return b
    return n


def dual_burn_number(n, edges):
    d1 = all_pairs_dijkstra(n, edges)
    d2 = all_pairs_floyd_warshall(n, edges)
    if d1 != d2:
        raise ValueError("Solver distance mismatch")
    b1 = burn_number_from_dist(n, d1)
    b2 = burn_number_from_dist(n, d2)
    if b1 != b2:
        raise ValueError("Solver burning-number mismatch")
    return b1


def graph_radius(n, edges):
    d1 = all_pairs_dijkstra(n, edges)
    d2 = all_pairs_floyd_warshall(n, edges)
    if d1 != d2:
        raise ValueError("Radius distance mismatch")
    rad = INF
    for u in range(n):
        ecc = 0
        for v in range(n):
            if d1[u][v] > ecc:
                ecc = d1[u][v]
        if ecc < rad:
            rad = ecc
    return rad


def make_path(k, w):
    return [(i, i + 1, w) for i in range(k - 1)]


def make_cycle(k, w):
    return make_path(k, w) + [(0, k - 1, w)]


def make_cartesian(n1, e1, n2, e2):
    n = n1 * n2
    edges = []
    for u1 in range(n1):
        for a, b, w in e2:
            edges.append((u1 * n2 + a, u1 * n2 + b, w))
    for u2 in range(n2):
        for a, b, w in e1:
            edges.append((a * n2 + u2, b * n2 + u2, w))
    return n, edges


def make_hypercube(weights):
    d = len(weights)
    n = 1 << d
    edges = []
    for u in range(n):
        for bit in range(d):
            v = u ^ (1 << bit)
            if u < v:
                edges.append((u, v, weights[bit]))
    return n, edges


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - i + 1
        den *= i
    q, rem = divmod(num, den)
    if rem != 0:
        raise ValueError("Non-integer binomial")
    return q


def hamming_ball_volume(d, k):
    total = 0
    limit = k if k <= d else d
    for j in range(limit + 1):
        total += comb_int(d, j)
    return total


def hamming_volume_lower_bound(d, attach_w):
    target = 1 << d
    for b in range(1, target + 1):
        covered_cap = 0
        for i in range(1, b + 1):
            k, _ = divmod(b - i, attach_w)
            covered_cap += hamming_ball_volume(d, k)
        if covered_cap >= target:
            return b
    return target


def run_verification(negative=False):
    checks = 0
    failures = 0

    # 1. Weighted MPR Theorem 7 product bound and implied layer bound
    g1_list = [
        ("K_2(1)", 2, make_path(2, 1)),
        ("P_3(1)", 3, make_path(3, 1)),
        ("C_4(1)", 4, make_cycle(4, 1)),
        ("P_3(2)", 3, make_path(3, 2)),
    ]
    g2_list = [
        ("K_2", 2, make_path(2, 1)),
        ("P_3", 3, make_path(3, 1)),
    ]
    strict_gains = 0
    for n1_name, n1, e1 in g1_list:
        rad1 = graph_radius(n1, e1)
        b1 = dual_burn_number(n1, e1)
        for n2_name, n2, e2 in g2_list:
            for w2_scale in [1, 2, 4, 8]:
                e2s = [(u, v, w * w2_scale) for u, v, w in e2]
                rad2 = graph_radius(n2, e2s)
                b2 = dual_burn_number(n2, e2s)
                nc, ec = make_cartesian(n1, e1, n2, e2s)
                bc = dual_burn_number(nc, ec)

                mpr_b1 = b2 + rad1
                mpr_b2 = b1 + rad2
                mpr_bound = mpr_b1 if mpr_b1 <= mpr_b2 else mpr_b2
                if negative and n1_name == "C_4(1)" and n2_name == "P_3" and w2_scale == 1:
                    mpr_bound = bc - 1

                layer_b1 = n2 + rad1
                layer_b2 = n1 + rad2
                layer_bound = layer_b1 if layer_b1 <= layer_b2 else layer_b2

                checks += 1
                if bc > mpr_bound:
                    failures += 1
                    print("FAIL MPR_BOUND", n1_name, n2_name, w2_scale, bc, mpr_bound)

                checks += 1
                if mpr_bound > layer_bound:
                    failures += 1
                    print("FAIL MPR_LE_LAYER", n1_name, n2_name, w2_scale, mpr_bound, layer_bound)
                elif mpr_bound < layer_bound:
                    strict_gains += 1

    # 2. Metric decomposition check on small Cartesian products
    for n1, e1 in [(2, make_path(2, 1)), (3, make_path(3, 2)), (4, make_cycle(4, 1))]:
        d1 = all_pairs_dijkstra(n1, e1)
        for n2, e2 in [(2, make_path(2, 3)), (3, make_path(3, 2))]:
            d2 = all_pairs_dijkstra(n2, e2)
            nc, ec = make_cartesian(n1, e1, n2, e2)
            dc = all_pairs_dijkstra(nc, ec)
            for u1 in range(n1):
                for u2 in range(n2):
                    iu = u1 * n2 + u2
                    for v1 in range(n1):
                        for v2 in range(n2):
                            iv = v1 * n2 + v2
                            checks += 1
                            if dc[iu][iv] != d1[u1][v1] + d2[u2][v2]:
                                failures += 1
                                print("FAIL METRIC", n1, n2, iu, iv)

    # 3. Uniform hypercubes Q_d(W) vs Hamming-volume lower bound & linear closed form
    q_rows = {}
    for d in [2, 3, 4]:
        row = []
        for w in [1, 2, 3, 4, 5, 6, 7, 8]:
            if d == 4 and w > 6:
                continue
            nh, eh = make_hypercube([w] * d)
            bh = dual_burn_number(nh, eh)
            row.append((w, bh))
            lb = hamming_volume_lower_bound(d, w)
            checks += 1
            if bh < lb:
                failures += 1
                print("FAIL HAMMING_LB", d, w, bh, lb)
            if bh <= 2 * w:
                num = (1 << d) - w
                lin_lb = (1 << d) if num <= 0 else w + ((num + d) // (d + 1))
                if lin_lb > (1 << d):
                    lin_lb = 1 << d
                checks += 1
                if bh < lin_lb:
                    failures += 1
                    print("FAIL LINEAR_LB", d, w, bh, lin_lb)
            if w >= (1 << d):
                checks += 1
                if bh != (1 << d):
                    failures += 1
                    print("FAIL HYPERCUBE_SAT", d, w, bh)
        q_rows[d] = row

    # 4. Anisotropic Q_3(1, 1, W) = 3 for W = 1..8 and 16
    aniso_row = []
    for w in [1, 2, 3, 4, 5, 6, 7, 8, 16]:
        na, ea = make_hypercube([1, 1, w])
        ba = dual_burn_number(na, ea)
        if w <= 8:
            aniso_row.append((w, ba))
        checks += 1
        if ba != 3:
            failures += 1
            print("FAIL ANISO_Q3", w, ba)

    print("MPR_STRICT_IMPROVEMENTS=" + str(strict_gains))
    for d in [2, 3, 4]:
        print("TABLE_Q" + str(d) + "=" + ",".join(str(b) for _, b in q_rows[d]))
    print("TABLE_ANISO_Q3=" + ",".join(str(b) for _, b in aniso_row))
    print("CHECKS=" + str(checks))
    print("FAILURES=" + str(failures))
    if failures != 0:
        sys.exit(1)


def main():
    args = sys.argv[1:]
    if not args:
        run_verification(negative=False)
    elif args == ["--negative"]:
        run_verification(negative=True)
    else:
        print("UNKNOWN_ARGS=" + " ".join(args))
        sys.exit(2)


if __name__ == "__main__":
    main()
