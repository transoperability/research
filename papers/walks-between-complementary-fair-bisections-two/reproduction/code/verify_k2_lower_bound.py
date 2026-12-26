"""Quadratic Lower Bound Addendum exact-integer Verifier: Exact All-Lengths Bound (m >= 46) & Burnside Census."""
import ast
import collections
import sys


def self_ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    float_lit = 0
    div_op = 0
    assert_stmt = 0
    eval_call = 0
    exec_call = 0
    float_name = 0
    extra = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            float_lit += 1
        elif isinstance(node, ast.Div):
            div_op += 1
        elif isinstance(node, ast.Assert):
            assert_stmt += 1
        elif isinstance(node, ast.Name) and node.id == "float":
            float_name += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                eval_call += 1
            elif node.func.id == "exec":
                exec_call += 1
    total = float_lit + div_op + assert_stmt + eval_call + exec_call + float_name + extra
    return float_lit, div_op, assert_stmt, eval_call, exec_call, float_name, extra, total


def exact_formula(m):
    k, p = divmod(m - 22, 24)
    eps = p % 2
    if eps == 0:
        return 24 * k * k + 52 * k + 35 + (2 * k + 2) * p
    return 24 * k * k + 60 * k + 37 + (2 * k + 3) * (p - 1)


def baseline_formula(m):
    k, p = divmod(m - 22, 24)
    eps = p % 2
    return 24 * k * k + 52 * k + 31 + (2 * k + 2) * (p - eps) + eps


def build_and_audit_m(m, tamper_m1=False, tamper_m2=False):
    k, p = divmod(m - 22, 24)
    eps = p % 2
    L = 16 * k + 12 + p - eps
    w_half = "ab" * (L // 2)
    word = w_half + "a" * 7 + "bbbbaaaa" * k + "b" * (3 + eps) + w_half + "b" * 4 + "ab" * (4 * k + 3) + "b" * eps
    if len(word) != 2 * m or word.count("b") != m + eps:
        return False, None

    D = [0] * (2 * m + 1)
    for idx, ch in enumerate(word):
        D[idx + 1] = D[idx] + (1 if ch == "b" else -1)
    E = [D[m + v] - eps for v in range(m + 1)]

    mask = 0
    for idx, ch in enumerate(word):
        if ch == "b":
            mask |= (1 << idx)
    allbits = (1 << (2 * m)) - 1

    if (mask & ((1 << m) - 1)).bit_count() * 2 == m + eps:
        return False, None

    vertices = {}
    for u in range(1, m):
        low = (1 << u) - 1
        high_base = (1 << (m - u)) - 1
        for v in range(1, m + 1):
            z = low + (high_base << (u + v))
            if (mask & z).bit_count() * 2 != m + eps:
                continue
            if v == 1 or u == m - 1:
                return False, None
            if D[u] + E[v] != D[u + v]:
                return False, None
            vertices[z] = (u, v)

    v_eq_m = [z for z, (_, v) in vertices.items() if v == m]
    if len(v_eq_m) != 1 or vertices[v_eq_m[0]] != (L + 2, m):
        return False, None
    A = v_eq_m[0]
    B = A ^ allbits

    # Verify M1 (s = m) and M2 (s = m + L - 1) exact slice bounds
    m1_vs = [v for (u, v) in vertices.values() if u + v == m]
    m2_vs = [v for (u, v) in vertices.values() if u + v == m + L - 1]
    if not m1_vs or not m2_vs:
        return False, None

    min_v_m1 = min(m1_vs)
    max_v_m2 = max(m2_vs)
    req_m1 = (8 * k + 10) if eps == 0 else (L + 1)
    req_m2 = (m - 5) if eps == 0 else (m - 4)
    if tamper_m1:
        req_m1 += 1
    if tamper_m2:
        req_m2 -= 1
    if min_v_m1 < req_m1 or max_v_m2 > req_m2:
        return False, None

    # Independent graph construction via common (m-1)-subsets
    G = {z: [] for z in vertices}
    for z in vertices:
        G[z ^ allbits] = []
    bags = collections.defaultdict(list)
    cross = 0
    for z in G:
        q = z
        while q:
            bit = q & -q
            q -= bit
            bag = bags[z ^ bit]
            for w in bag:
                if ((w ^ z) & mask).bit_count() not in (0, 2):
                    return False, None
                if (z ^ w) & 1:
                    cross += 1
                    if z not in (A, B) and w not in (A, B):
                        return False, None
                G[z].append(w)
                G[w].append(z)
            bag.append(z)
    if cross != 2:
        return False, None

    coords = dict(vertices)
    coords[B] = (0, L + 2)
    for z, (u, v) in coords.items():
        for w in G[z]:
            if w in coords:
                a, b = coords[w]
                if max(abs(u - a), abs(v - b), abs(u + v - a - b)) > 1:
                    return False, None

    dist = {B: 0}
    dq = collections.deque([B])
    while dq:
        z = dq.popleft()
        dz = dist[z] + 1
        for w in G[z]:
            if w not in dist:
                dist[w] = dz
                dq.append(w)

    exact_d = exact_formula(m)
    if dist[A] != exact_d:
        return False, None

    return True, (m, len(G), dist[A], baseline_formula(m), exact_d - baseline_formula(m))


def verify_burnside_census(tamper_burnside=False):
    expected_orbits = {4: 39, 5: 135, 6: 543, 7: 2079}
    expected_l2 = {4: 4, 5: 6, 6: 8, 7: 12}
    if tamper_burnside:
        expected_orbits[4] = 54
    out = {}
    for m in (4, 5, 6, 7):
        n = 2 * m
        full_mask = (1 << n) - 1
        orbits = set()
        for z in range(1, full_mask):
            if z.bit_count() % 2 != 0:
                continue
            rev = 0
            for i in range(n):
                if (z >> i) & 1:
                    rev |= 1 << (n - 1 - i)
            canon = min(z, rev, z ^ full_mask, rev ^ full_mask)
            orbits.add(canon)
        burnside_num = (1 << (n - 1)) - 2 + (1 << m) - 2 + ((1 << m) if (m % 2 == 0) else 0)
        if 4 * len(orbits) != burnside_num:
            return False, {}
        if len(orbits) != expected_orbits[m]:
            return False, {}

        # Compute exact L_2(m) across all canonical orbits
        best_d = 0
        for z in orbits:
            b_tot = z.bit_count()
            half_b = b_tot // 2
            verts = []
            # 1-cut
            w1 = (1 << m) - 1
            if (z & w1).bit_count() == half_b:
                verts.append(w1)
                verts.append(w1 ^ full_mask)
            # 2-cut
            for u in range(1, m):
                low = (1 << u) - 1
                high_base = (1 << (m - u)) - 1
                for v in range(1, m + 1):
                    st = low + (high_base << (u + v))
                    if (z & st).bit_count() == half_b:
                        verts.append(st)
                        verts.append(st ^ full_mask)
            vset = set(verts)
            adj = {x: [] for x in vset}
            bags = collections.defaultdict(list)
            for x in vset:
                q = x
                while q:
                    bit = q & -q
                    q -= bit
                    bag = bags[x ^ bit]
                    for y in bag:
                        adj[x].append(y)
                        adj[y].append(x)
                    bag.append(x)
            # Min antipodal distance
            min_d = None
            for src in vset:
                if not (src & 1):
                    continue
                tgt = src ^ full_mask
                dist = {src: 0}
                dq = collections.deque([src])
                while dq:
                    cur = dq.popleft()
                    if cur == tgt:
                        if min_d is None or dist[cur] < min_d:
                            min_d = dist[cur]
                        break
                    dn = dist[cur] + 1
                    if min_d is not None and dn >= min_d:
                        continue
                    for nxt in adj[cur]:
                        if nxt not in dist:
                            dist[nxt] = dn
                            dq.append(nxt)
            if min_d is None:
                return False, {}
            if min_d > best_d:
                best_d = min_d
        if best_d != expected_l2[m]:
            return False, {}
        out[m] = (len(orbits), best_d)
    return True, out


def run_negative_controls():
    caught = 0
    ok1, _ = build_and_audit_m(46, tamper_m1=True)
    if not ok1:
        caught += 1
        print("NEG1 CAUGHT: over-tight M1 slice bound v >= 8K+11 rejected at m=46")
    ok2, _ = build_and_audit_m(46, tamper_m2=True)
    if not ok2:
        caught += 1
        print("NEG2 CAUGHT: over-tight M2 slice bound v <= m-6 rejected at m=46")
    ok3, _ = build_and_audit_m(47, tamper_m2=True)
    if not ok3:
        caught += 1
        print("NEG3 CAUGHT: over-tight M2 slice bound v <= m-5 rejected at m=47")
    ok4, _ = verify_burnside_census(tamper_burnside=True)
    if not ok4:
        caught += 1
        print("NEG4 CAUGHT: erroneous m=4 orbit count 54 rejected (exact Burnside=39)")
    print("NEG_CONTROLS: %d/4 CAUGHT" % caught)
    return caught == 4


def main():
    neg_mode = ("--negative" in sys.argv)
    ast_res = self_ast_audit(__file__)
    print("SELF_AST_AUDIT: float_lit=%d div=%d assert=%d eval=%d exec=%d float_name=%d extra=%d total=%d" % ast_res)
    if ast_res[7] != 0:
        print("FAIL: AST_VIOLATION")
        sys.exit(2)

    if neg_mode:
        ok_neg = run_negative_controls()
        sys.exit(1 if ok_neg else 2)

    total_verts = 0
    for m in range(46, 94):
        ok, info = build_and_audit_m(m)
        if not ok:
            print("FAIL: m=%d" % m)
            sys.exit(2)
        total_verts += info[1]
        if m in (46, 47, 48, 69, 70, 71, 92, 93):
            print("SAMPLE m=%d V=%d exact_dist=%d baseline_lb=%d closed_gap=%d" % info)
    print("ALL_48_LENGTHS_EXACT: m=46..93 total_V=%d gap=0/48" % total_verts)

    ok_c, census = verify_burnside_census()
    if not ok_c:
        print("FAIL: CENSUS")
        sys.exit(2)
    for m in (4, 5, 6, 7):
        print("BURNSIDE_CENSUS m=%d orbits=%d L2=%d" % (m, census[m][0], census[m][1]))
    print("ALL PASS")


if __name__ == "__main__":
    main()
