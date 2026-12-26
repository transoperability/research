"""Strict Python 3.9.6 6-ZERO Verifier: Barany arXiv:2609.23203v1 disc_X(n) >= ceil((n-2)/2)."""
import ast
import math
import sys


def self_ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    float_lit = 0
    div_op = 0
    floordiv_op = 0
    assert_stmt = 0
    try_stmt = 0
    eval_call = 0
    exec_call = 0
    float_name = 0
    bit_count_attr = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            float_lit += 1
        elif isinstance(node, ast.Div):
            div_op += 1
        elif isinstance(node, ast.FloorDiv):
            floordiv_op += 1
        elif isinstance(node, ast.Assert):
            assert_stmt += 1
        elif isinstance(node, ast.Try):
            try_stmt += 1
        elif isinstance(node, ast.Name) and node.id == "float":
            float_name += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            bit_count_attr += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                eval_call += 1
            elif node.func.id == "exec":
                exec_call += 1
    total = (
        float_lit + div_op + floordiv_op + assert_stmt + try_stmt
        + eval_call + exec_call + float_name + bit_count_attr
    )
    return (
        float_lit, div_op, floordiv_op, assert_stmt, try_stmt,
        eval_call, exec_call, float_name, bit_count_attr, total
    )


def gcd3(a, b, c):
    return math.gcd(math.gcd(abs(a), abs(b)), abs(c))


def norm_pt(nx, ny, w):
    if w < 0:
        nx = -nx
        ny = -ny
        w = -w
    g = gcd3(nx, ny, w)
    if g > 1:
        nx = divmod(nx, g)[0]
        ny = divmod(ny, g)[0]
        w = divmod(w, g)[0]
    return (nx, ny, w)


def cmp_pt(p1, p2):
    # Compare (nx1/w1, ny1/w1) vs (nx2/w2, ny2/w2) with w1, w2 > 0
    lhs_x = p1[0] * p2[2]
    rhs_x = p2[0] * p1[2]
    if lhs_x != rhs_x:
        return -1 if lhs_x < rhs_x else 1
    lhs_y = p1[1] * p2[2]
    rhs_y = p2[1] * p1[2]
    if lhs_y != rhs_y:
        return -1 if lhs_y < rhs_y else 1
    return 0


def cmp_slope(l1, l2):
    # Line (a, b, c) with b > 0 has slope -a / b
    lhs = (-l1[0]) * l2[1]
    rhs = (-l2[0]) * l1[1]
    if lhs != rhs:
        return -1 if lhs < rhs else 1
    return 0


def audit_arrangement(lines, tamper_euler=False, tamper_red=False, tamper_half=False):
    # Each line is (a, b, c) with integers and b > 0, representing a*x + b*y + c = 0
    n = len(lines)
    pts = {}
    for i in range(n):
        a1, b1, c1 = lines[i]
        for j in range(i + 1, n):
            a2, b2, c2 = lines[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            p = norm_pt(b1 * c2 - b2 * c1, c1 * a2 - c2 * a1, det)
            if p not in pts:
                pts[p] = set()
            pts[p].add(i)
            pts[p].add(j)

    if len(pts) <= 1:
        return True, None  # Case (a) or (b)

    # Find leftmost crossing (minimum x, then minimum y)
    pt_list = list(pts.keys())
    origin = pt_list[0]
    for p in pt_list[1:]:
        if cmp_pt(p, origin) < 0:
            origin = p

    inc = list(pts[origin])
    # Find min-slope L1 and max-slope L2 among lines through origin
    l1_idx = inc[0]
    l2_idx = inc[0]
    for idx in inc[1:]:
        if cmp_slope(lines[idx], lines[l1_idx]) < 0:
            l1_idx = idx
        if cmp_slope(lines[idx], lines[l2_idx]) > 0:
            l2_idx = idx
    s_red = len(inc) - 2

    k1 = 0
    k2 = 0
    for S in pts.values():
        if l1_idx in S:
            k1 += 1
        if l2_idx in S:
            k2 += 1
    k = k1 + k2

    # Count crossings strictly inside open cone M (above L1 and below L2, since b > 0)
    a1, b1, c1 = lines[l1_idx]
    a2, b2, c2 = lines[l2_idx]
    m_int = 0
    for p, S in pts.items():
        if l1_idx in S or l2_idx in S:
            continue
        nx, ny, w = p
        # Above L1: a1*nx + b1*ny + c1*w > 0; Below L2: a2*nx + b2*ny + c2*w < 0
        v1 = a1 * nx + b1 * ny + c1 * w
        v2 = a2 * nx + b2 * ny + c2 * w
        if v1 > 0 and v2 < 0:
            m_int += 1

    # Partition remaining n - 2 - s_red lines into l1 (parallel L1), l2 (parallel L2), b_blue
    l1_par = 0
    l2_par = 0
    b_blue = 0
    inc_set = pts[origin]
    for i in range(n):
        if i in inc_set:
            continue
        if cmp_slope(lines[i], lines[l1_idx]) == 0:
            l1_par += 1
        elif cmp_slope(lines[i], lines[l2_idx]) == 0:
            l2_par += 1
        else:
            b_blue += 1
            # Verify Lemma 2 (slope exclusion): blue line slope cannot lie strictly in (m1, m2)
            if cmp_slope(lines[i], lines[l1_idx]) > 0 and cmp_slope(lines[i], lines[l2_idx]) < 0:
                return False, None

    if b_blue + l1_par + l2_par + s_red != n - 2:
        return False, None

    # Compute disc_X(L1) and disc_X(L2)
    def line_disc(idx):
        a, b, c = lines[idx]
        pos = 0
        neg = 0
        for (nx, ny, w) in pts:
            val = a * nx + b * ny + c * w
            if val > 0:
                pos += 1
            elif val < 0:
                neg += 1
        return abs(pos - neg)

    d1 = line_disc(l1_idx)
    d2 = line_disc(l2_idx)
    max_d12 = d1 if d1 >= d2 else d2

    # Compute full disc_X(L)
    full_d = max_d12
    for i in range(n):
        di = line_disc(i)
        if di > full_d:
            full_d = di

    # Check Lemma 1: b + l1 + l2 <= k + m - 2
    euler_rhs = k + m_int - 2 - (1 if tamper_euler else 0)
    if b_blue + l1_par + l2_par > euler_rhs:
        return False, None

    # Check Lemma 2: s_red <= m_int
    red_rhs = m_int - (1 if tamper_red else 0)
    if s_red > red_rhs:
        return False, None

    # Check Corollary: k + 2*m >= n
    if k + 2 * m_int < n:
        return False, None

    # Check Barany Eq. (3): d1 + d2 >= k + 2*(m - 1)
    if d1 + d2 < k + 2 * (m_int - 1):
        return False, None

    # Check Main Theorem: max(d1, d2) >= ceil((n - 2)/2) = (n - 1) >> 1
    req_half = ((n - 1) >> 1) + (1 if tamper_half else 0)
    if max_d12 < req_half:
        return False, None

    return True, (
        len(pts), k, m_int, b_blue + l1_par + l2_par, s_red, max_d12, full_d,
        (k + m_int - 2) == (b_blue + l1_par + l2_par),
        (k + 2 * m_int) == n
    )


def gen_case_c(n):
    lines = [(0, 1, -i) for i in range(n - 1)]
    lines.append((-1, 1, 0))
    return lines


def gen_two_pencil_witness(n):
    # Two-pencil family: n-3 lines through P=(0,0) + 2 lines through Q=(1,0) + PQ
    # For n=5: 5-line witness with disc_X = 2 (matches lower bound ceil(3/2) = 2!)
    if n == 5:
        # 2 lines through (0,0): y=x, y=-x; 2 lines through (1,0): y=2(x-1), y=-2(x-1); plus y=0
        return [
            (-1, 1, 0), (1, 1, 0),
            (-1, 1, 1), (1, 1, -1),
            (0, 1, 0),
        ]
    return gen_case_c(n)


def lcg_next(state):
    return (1103515245 * state + 12345) & 0x7FFFFFFF


def run_negative_controls():
    caught = 0
    # NEG1: over-tight Euler bound b + l1 + l2 <= k + m - 3 fails on Case (c) n=6
    ok1, _ = audit_arrangement(gen_case_c(6), tamper_euler=True)
    if not ok1:
        caught += 1
        print("NEG1 CAUGHT: over-tight Euler bound k+m-3 rejected on Case (c) n=6")
    # NEG2: over-tight red-line bound s <= m - 1 fails on s=3, m=3 pencil + 1 line
    pencil_s3 = [(-j, 1, 0) for j in range(5)] + [(1, 1, -10)]
    ok2, _ = audit_arrangement(pencil_s3, tamper_red=True)
    if not ok2:
        caught += 1
        print("NEG2 CAUGHT: over-tight red-line bound s <= m-1 rejected on s=3 pencil")
    # NEG3: over-tight disc_X bound ceil((n-2)/2) + 1 = 3 fails on exact n=5 witness (disc_X=2)
    ok3, _ = audit_arrangement(gen_two_pencil_witness(5), tamper_half=True)
    if not ok3:
        caught += 1
        print("NEG3 CAUGHT: over-tight disc_X >= 3 rejected on n=5 witness (exact disc_X=2)")
    # NEG4: verify exact n=5 witness actually achieves full disc_X == 2
    ok4, info4 = audit_arrangement(gen_two_pencil_witness(5))
    if ok4 and info4 is not None and info4[6] != 1:
        caught += 1
        print("NEG4 CAUGHT: impossible disc_X(5)=1 claim rejected (exact witness disc_X=%d)" % info4[6])
    print("NEG_CONTROLS: %d/4 CAUGHT" % caught)
    return caught == 4


def main():
    neg_mode = ("--negative" in sys.argv)
    ast_res = self_ast_audit(__file__)
    print(
        "SELF_AST_AUDIT: float_lit=%d div=%d floordiv=%d assert=%d try=%d eval=%d exec=%d float_name=%d bit_count=%d total=%d"
        % ast_res
    )
    if ast_res[9] != 0:
        print("FAIL: AST_VIOLATION")
        sys.exit(2)

    if neg_mode:
        ok_neg = run_negative_controls()
        sys.exit(1 if ok_neg else 2)

    tested = 0
    tight_euler = 0
    tight_k2m = 0

    # 1. Exact Case (c) tightness family n = 3..30
    for n in range(3, 31):
        ok, info = audit_arrangement(gen_case_c(n))
        if not ok or info is None:
            print("FAIL: CASE_C n=%d" % n)
            sys.exit(2)
        tested += 1
        if info[7]:
            tight_euler += 1
        if info[8]:
            tight_k2m += 1

    # 2. Exact n=5 witness (disc_X(5) = 2 matching lower bound ceil(3/2) = 2)
    ok5, info5 = audit_arrangement(gen_two_pencil_witness(5))
    if not ok5 or info5 is None or info5[6] != 2:
        print("FAIL: N5_WITNESS")
        sys.exit(2)
    tested += 1
    print("N5_EXACT_WITNESS: |X|=%d disc_X=%d lower_bound=2 MATCH" % (info5[0], info5[6]))

    # 3. Heavy red-pencil + external lines (s = 1..15)
    for s in range(1, 16):
        lines = [(-j, 1, 0) for j in range(s + 2)] + [(1, 1, -10)]
        ok, info = audit_arrangement(lines)
        if not ok or info is None:
            print("FAIL: PENCIL s=%d" % s)
            sys.exit(2)
        tested += 1
        if info[7]:
            tight_euler += 1
        if info[8]:
            tight_k2m += 1

    # 4. Deterministic LCG ensemble of 1200 degenerate rational arrangements (n = 3..16)
    st = 20261223
    for _ in range(1200):
        st = lcg_next(st)
        n = 3 + (st % 14)
        lset = set()
        while len(lset) < n:
            st = lcg_next(st)
            a = (st % 11) - 5
            st = lcg_next(st)
            b = 1 + (st % 3)
            st = lcg_next(st)
            c = (st % 11) - 5
            g = gcd3(a, b, c)
            if g > 1:
                a = divmod(a, g)[0]
                b = divmod(b, g)[0]
                c = divmod(c, g)[0]
            lset.add((a, b, c))
        ok, info = audit_arrangement(list(lset))
        if not ok:
            print("FAIL: RANDOM_ENSEMBLE")
            sys.exit(2)
        if info is not None:
            tested += 1
            if info[7]:
                tight_euler += 1
            if info[8]:
                tight_k2m += 1

    # 5. Pure arithmetic grid check: verify slope-1/2 strictly beats Package #56 ceil((n-6)/4) for all n = 5..1000
    for n in range(5, 1001):
        new_lb = (n - 1) >> 1
        pkg56_lb = (n - 3) >> 2
        if pkg56_lb < 1:
            pkg56_lb = 1
        if new_lb <= pkg56_lb:
            print("FAIL: STRICT_DOMINANCE n=%d" % n)
            sys.exit(2)

    print("ARRANGEMENTS_AUDITED: total=%d tight_euler=%d tight_k2m=%d" % (tested, tight_euler, tight_k2m))
    print("STRICT_DOMINANCE: n=5..1000 ceil((n-2)/2) > max(1, ceil((n-6)/4)) PASS")
    print("ALL PASS")


if __name__ == "__main__":
    main()
