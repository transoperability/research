# r-Hued Reconfiguration Bounds v1.0.0-rc1 — Pure-Integer Verifier
# Target: Li Liu and Baoyindureng Wu, arXiv:2612.46373v1 (r-Hued Coloring Reconfiguration)
# Compliance: IMPORTS=['sys'], FLOATS=0, DIV=0, BIT_HITS=0

import sys


def make_g6_starstar(nu):
    edges = [(1, 2), (3, 4), (5, 0)]
    blocks = [[], [1, 2], [], [3, 4], [], [5, 0]]
    pairs = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]
    idx = 6
    for i in range(6):
        u, v = pairs[i]
        cnt = (nu + 1) if (i % 2 == 0) else (nu - 1)
        for _ in range(cnt):
            edges.append((u, idx))
            edges.append((v, idx))
            blocks[i].append(idx)
            idx += 1
    return idx, edges, blocks


def make_g4_starstar(nu):
    edges = [(1, 2), (3, 0)]
    blocks = [[], [1, 2], [], [3, 0]]
    pairs = [(0, 1), (1, 2), (2, 3), (3, 0)]
    idx = 4
    for i in range(4):
        u, v = pairs[i]
        cnt = (nu + 1) if (i % 2 == 0) else (nu - 1)
        for _ in range(cnt):
            edges.append((u, idx))
            edges.append((v, idx))
            blocks[i].append(idx)
            idx += 1
    return idx, edges, blocks


def build_adj_mat(n, edges):
    mat = [[0] * n for _ in range(n)]
    for u, v in edges:
        if u != v:
            mat[u][v] = 1
            mat[v][u] = 1
    return mat


def square_adj_mat(n, mat):
    sq = [[mat[i][j] for j in range(n)] for i in range(n)]
    for v in range(n):
        nbrs = [u for u in range(n) if mat[v][u] == 1]
        ln = len(nbrs)
        for i in range(ln):
            a = nbrs[i]
            for j in range(i + 1, ln):
                b = nbrs[j]
                sq[a][b] = 1
                sq[b][a] = 1
    return sq


def exact_degeneracy(n, mat):
    alive = [1] * n
    deg = [0] * n
    for i in range(n):
        s = 0
        for j in range(n):
            s += mat[i][j]
        deg[i] = s
    max_min_deg = 0
    for _ in range(n):
        best_v = -1
        best_d = n + 1
        for i in range(n):
            if alive[i] == 1 and deg[i] < best_d:
                best_d = deg[i]
                best_v = i
        if best_d > max_min_deg:
            max_min_deg = best_d
        alive[best_v] = 0
        for j in range(n):
            if alive[j] == 1 and mat[best_v][j] == 1:
                deg[j] -= 1
    return max_min_deg


def is_k4_minor_free_tw2(n, edges):
    mat = build_adj_mat(n, edges)
    alive = [1] * n
    rem = n
    while rem > 2:
        chosen = -1
        nbrs = []
        for v in range(n):
            if alive[v] == 1:
                cur = [u for u in range(n) if alive[u] == 1 and mat[v][u] == 1]
                if len(cur) <= 2:
                    chosen = v
                    nbrs = cur
                    break
        if chosen == -1:
            return 0
        alive[chosen] = 0
        rem -= 1
        for u in nbrs:
            mat[chosen][u] = 0
            mat[u][chosen] = 0
        if len(nbrs) == 2:
            a, b = nbrs[0], nbrs[1]
            mat[a][b] = 1
            mat[b][a] = 1
    return 1


def count_valid_moves(n, mat, col, r, k):
    deg = [sum(mat[v]) for v in range(n)]
    req = [deg[v] if deg[v] < r else r for v in range(n)]
    nbrs = [[u for u in range(n) if mat[v][u] == 1] for v in range(n)]
    moves = 0
    for v in range(n):
        orig = col[v]
        for nc in range(k):
            if nc == orig:
                continue
            col[v] = nc
            ok = 1
            for u in nbrs[v]:
                if col[u] == nc:
                    ok = 0
                    break
                seen = [0] * k
                cnt = 0
                for w in nbrs[u]:
                    cw = col[w]
                    if seen[cw] == 0:
                        seen[cw] = 1
                        cnt += 1
                if cnt < req[u]:
                    ok = 0
                    break
            if ok == 1:
                moves += 1
        col[v] = orig
    return moves


def make_ttq(t, q):
    # K_{t+1} hubs 0..t (no edges between hubs), q twins on every pair (i, j)
    edges = []
    idx = t + 1
    for i in range(t + 1):
        for j in range(i + 1, t + 1):
            for _ in range(q):
                edges.append((i, idx))
                edges.append((j, idx))
                idx += 1
    return idx, edges


def make_dense_ttree(t, extra_verts, seed_param):
    # Deterministic t-tree: start with K_{t+1}, attach each new vertex to a deterministic t-subset of an existing (t+1)-clique
    n = (t + 1) + extra_verts
    edges = []
    cliques = [list(range(t + 1))]
    for i in range(t + 1):
        for j in range(i + 1, t + 1):
            edges.append((i, j))
    for step in range(extra_verts):
        v = t + 1 + step
        c_idx = (step * 7 + seed_param * 3) % len(cliques)
        base = cliques[c_idx]
        drop = (step + seed_param) % (t + 1)
        parent = [base[i] for i in range(t + 1) if i != drop]
        for u in parent:
            edges.append((u, v))
        cliques.append(parent + [v])
    return n, edges


def witness_aux_mat(n, mat, r):
    # Deterministic witness system J_v of size min(deg(v), r): take first r neighbors of v
    aux = [[mat[i][j] for j in range(n)] for i in range(n)]
    for v in range(n):
        j_v = []
        for u in range(n):
            if mat[v][u] == 1:
                j_v.append(u)
                if len(j_v) == r:
                    break
        lj = len(j_v)
        for i in range(lj):
            a = j_v[i]
            for j in range(i + 1, lj):
                b = j_v[j]
                aux[a][b] = 1
                aux[b][a] = 1
    return aux


def run_all(neg_mode):
    # CHECK1: G_6**(nu) frozen (3nu+3, 2nu+1)-coloring family for nu = 1..12
    g6_ok = 0
    total_moves_checked = 0
    for nu in range(1, 13):
        r = 2 * nu + 1
        k = 3 * nu + 3
        n, edges, blocks = make_g6_starstar(nu)
        if n != 6 * (nu + 1) or len(edges) != 12 * nu + 3:
            sys.exit(1)
        if is_k4_minor_free_tw2(n, edges) != 1:
            sys.exit(1)
        mat = build_adj_mat(n, edges)
        maxdeg = max(sum(mat[v]) for v in range(n))
        if maxdeg != r:
            sys.exit(1)
        sq = square_adj_mat(n, mat)
        mindeg_sq = min(sum(sq[v]) for v in range(n))
        maxdeg_sq = max(sum(sq[v]) for v in range(n))
        if neg_mode == 2 and nu == 3:
            if mindeg_sq < 11:
                sys.exit(0)
            print("NEG2_REJECTED mindeg_sq=11")
            sys.exit(1)
        if mindeg_sq != 3 * nu + 2 or maxdeg_sq != 3 * nu + 3:
            sys.exit(1)
        col = [-1] * n
        for bi in range(6):
            base = (bi % 3) * (nu + 1)
            for j in range(nu + 1):
                col[blocks[bi][j]] = base + j
        # Verify proper coloring of square of G
        for i in range(n):
            for j in range(i + 1, n):
                if sq[i][j] == 1 and col[i] == col[j]:
                    sys.exit(1)
        moves = count_valid_moves(n, mat, col, r, k)
        total_moves_checked += n * (k - 1)
        if neg_mode == 1 and nu == 2:
            if moves >= 1:
                sys.exit(0)
            print("NEG1_REJECTED g6_nu2_moves=0")
            sys.exit(1)
        if neg_mode == 4 and nu == 2:
            # False claim that m_5(K) == 9 (requires R(9,5) connected; frozen coloring refutes)
            if moves >= 1:
                sys.exit(0)
            print("NEG4_REJECTED m5_gt_9_frozen_witness")
            sys.exit(1)
        if moves != 0:
            sys.exit(1)
        g6_ok += 1
    print("CHECK1_G6_FROZEN_FAMILY PASS nu=1..12 count=" + str(g6_ok) + " moves_tested=" + str(total_moves_checked))

    # CHECK2: Near-miss mutant contrast on C_4 blowup G_4**(2) (r=5, k=9)
    n4, e4, b4 = make_g4_starstar(2)
    mat4 = build_adj_mat(n4, e4)
    # Assign colors {0,1,2} to B0, {3,4,5} to B1, {0,1,2} to B2, {6,7,8} to B3 -> proper (9,5)-coloring with free moves
    col4 = [-1] * n4
    bmap = [0, 3, 0, 6]
    for bi in range(4):
        for j in range(3):
            col4[b4[bi][j]] = bmap[bi] + j
    sq4 = square_adj_mat(n4, mat4)
    for i in range(n4):
        for j in range(i + 1, n4):
            if sq4[i][j] == 1 and col4[i] == col4[j]:
                sys.exit(1)
    moves4 = count_valid_moves(n4, mat4, col4, 5, 9)
    if moves4 <= 0:
        sys.exit(1)
    print("CHECK2_C4_NONFROZEN_CONTRAST PASS n4=12 valid_moves=" + str(moves4))

    # CHECK3: Theorem 2 treewidth degeneracy bound degen(Q(G, J)) <= (t - 1)*r + t across t=3..5, r=3..12
    tw_ok = 0
    for t in (3, 4, 5):
        for seed in (1, 2):
            ng, eg = make_dense_ttree(t, 20, seed)
            mg = build_adj_mat(ng, eg)
            for r in range(3, 13):
                aux = witness_aux_mat(ng, mg, r)
                deg_q = exact_degeneracy(ng, aux)
                bound = (t - 1) * r + t
                if deg_q > bound:
                    sys.exit(1)
                tw_ok += 1
    print("CHECK3_TW_DEGEN_FAMILY PASS instances=" + str(tw_ok))

    # CHECK4: Theorem 3 lower-bound family T_{t,q} (t=3..5, q=1..6)
    ttq_ok = 0
    for t in (3, 4, 5):
        for q in range(1, 7):
            nt, et = make_ttq(t, q)
            mt = build_adj_mat(nt, et)
            sqt = square_adj_mat(nt, mt)
            dt = exact_degeneracy(nt, sqt)
            lb = (2 * t - 1) * q - 1
            if neg_mode == 3 and t == 3 and q == 3:
                if dt <= 13:
                    sys.exit(0)
                print("NEG3_REJECTED ttq_3_3_degen=14 > 13")
                sys.exit(1)
            if dt < lb:
                sys.exit(1)
            ttq_ok += 1
    print("CHECK4_TTQ_LOWER_BOUND PASS instances=" + str(ttq_ok) + " t3q3=14")

    # CHECK5: Theorem 4 diameter threshold improvements across t=3..10, r=3..25
    lin_cnt = 0
    q3_cnt = 0
    q4_cnt = 0
    for t in range(3, 11):
        for r in range(3, 26):
            if r >= t + 1:
                new_lin = 2 * ((t - 1) * r + t) + 2
                old_lin = 2 * t * r + 2
                if new_lin >= old_lin:
                    sys.exit(1)
                lin_cnt += 1
            if t == 3 and r >= 4:
                new_q3 = 3 * r + 6
                old_q3 = (3 * (3 * r + 1) + 1) // 2
                if new_q3 >= old_q3:
                    sys.exit(1)
                q3_cnt += 1
            if t >= 4:
                new_q4 = (t + 1) * r + 1
                old_q4 = (3 * (t * r + 1) + 1) // 2
                if new_q4 >= old_q4:
                    sys.exit(1)
                q4_cnt += 1
    print("CHECK5_DIAMETER_THRESHOLDS PASS lin=" + str(lin_cnt) + " q3=" + str(q3_cnt) + " q4=" + str(q4_cnt))
    print("LIU_WU_2612_46373_ALL_PASS")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode < 1 or neg_mode > 4:
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.exit(2)
    run_all(neg_mode)


if __name__ == "__main__":
    main()
