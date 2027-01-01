"""Pure stdlib self-contained pure-integer verifier for n=5 equivalence frames (Bell B5=52)
and bimodal L(scn, Delta) / L(scn, Box) irreflexive-reduction failure witnesses.

Runs under python3 -I -B and python3 -I -B -O with zero floats, zero asserts, and zero divisions.
"""

import ast


def ev(f, R, V, n, cache):
    if f in cache:
        return cache[f]
    k = f[0]
    mask = (1 << n) - 1
    if k == "p":
        res = V[f[1]]
    elif k == "not":
        res = mask ^ ev(f[1], R, V, n, cache)
    elif k == "and":
        res = ev(f[1], R, V, n, cache) & ev(f[2], R, V, n, cache)
    elif k == "or":
        res = ev(f[1], R, V, n, cache) | ev(f[2], R, V, n, cache)
    elif k == "imp":
        res = (mask ^ ev(f[1], R, V, n, cache)) | ev(f[2], R, V, n, cache)
    elif k == "iff":
        res = mask ^ (ev(f[1], R, V, n, cache) ^ ev(f[2], R, V, n, cache))
    elif k == "tc":
        a = ev(f[1], R, V, n, cache)
        res = 0
        for w in range(n):
            nb = R[w] & (mask ^ (1 << w))
            if (nb & a) == nb or (nb & a) == 0:
                res |= 1 << w
    elif k == "delta":
        a = ev(f[1], R, V, n, cache)
        res = 0
        for w in range(n):
            nb = R[w]
            if (nb & a) == nb or (nb & a) == 0:
                res |= 1 << w
    elif k == "box":
        a = ev(f[1], R, V, n, cache)
        res = 0
        for w in range(n):
            nb = R[w]
            if (nb & a) == nb:
                res |= 1 << w
    else:
        raise ValueError("unknown operator")
    cache[f] = res
    return res


def BD(psi, phi):
    return ("and", ("tc", phi), ("tc", ("imp", psi, phi)))


def irref(R, n):
    mask = (1 << n) - 1
    return tuple(R[i] & (mask ^ (1 << i)) for i in range(n))


def is_refl(R, n):
    for a in range(n):
        if not ((R[a] >> a) & 1):
            return False
    return True


def is_sym(R, n):
    for a in range(n):
        for b in range(n):
            if ((R[a] >> b) & 1) != ((R[b] >> a) & 1):
                return False
    return True


def is_trans(R, n):
    for a in range(n):
        row = R[a]
        for b in range(n):
            if (row >> b) & 1:
                if (row & R[b]) != R[b]:
                    return False
    return True


def gen_partitions(n):
    blocks = []
    out = []

    def dfs(i):
        if i == n:
            R = [0] * n
            for blk in blocks:
                m = 0
                for w in blk:
                    m |= 1 << w
                for w in blk:
                    R[w] = m
            out.append(tuple(R))
            return
        for idx in range(len(blocks)):
            blocks[idx].append(i)
            dfs(i + 1)
            blocks[idx].pop()
        blocks.append([i])
        dfs(i + 1)
        blocks.pop()

    dfs(0)
    return out


def check_n5_s5_fast(frames):
    mask = 31
    lim = 32
    for R in frames:
        tc_tbl = [0] * lim
        for a in range(lim):
            res = 0
            for w in range(5):
                nb = R[w] & (mask ^ (1 << w))
                if (nb & a) == nb or (nb & a) == 0:
                    res |= 1 << w
            tc_tbl[a] = res
        for vp in range(lim):
            tcp = tc_tbl[vp]
            ntcp = mask ^ tcp
            p_iff = mask ^ (tcp ^ (mask ^ vp))
            tc_ntcp = tc_tbl[ntcp]
            tc_p_iff = tc_tbl[p_iff]
            for vr in range(lim):
                ntcr = mask ^ tc_tbl[vr]
                bd_r_p = tcp & tc_tbl[(mask ^ vr) | vp]
                bd_r_ntcp = tc_ntcp & tc_tbl[(mask ^ vr) | ntcp]
                bd_r_p_iff = tc_p_iff & tc_tbl[(mask ^ vr) | p_iff]

                # A5_nt: ~scn(r) -> ((~p & BD(r,p)) -> BD(r, ~scn(p)))
                lhs_nt = ntcr & (mask ^ vp) & bd_r_p
                if (lhs_nt & bd_r_ntcp) != lhs_nt:
                    return False

                # A5_triv: ~scn(r) -> ((p & ~BD(r,p) & ~BD(r,~scn(p))) -> BD(r, scn(p)<->~p))
                lhs_triv = ntcr & vp & (mask ^ bd_r_p) & (mask ^ bd_r_ntcp)
                if (lhs_triv & bd_r_p_iff) != lhs_triv:
                    return False

                for vq in range(lim):
                    ntcq = mask ^ tc_tbl[vq]
                    bd_q_p = tcp & tc_tbl[(mask ^ vq) | vp]

                    # A4_2: ~scn(r) -> ((p & BD(r,p)) -> BD(r, BD(q,p)))
                    lhs_a4 = ntcr & vp & bd_r_p
                    rhs_a4 = tc_tbl[bd_q_p] & tc_tbl[(mask ^ vr) | bd_q_p]
                    if (lhs_a4 & rhs_a4) != lhs_a4:
                        return False

                    # A5_eucl: ~scn(r) -> (~BD(r,p) -> BD(r, (p & ~scn(q)) -> ~BD(q,p)))
                    inner_eucl = (mask ^ (vp & ntcq)) | (mask ^ bd_q_p)
                    rhs_eucl = tc_tbl[inner_eucl] & tc_tbl[(mask ^ vr) | inner_eucl]
                    lhs_eucl = ntcr & (mask ^ bd_r_p)
                    if (lhs_eucl & rhs_eucl) != lhs_eucl:
                        return False
    return True


def audit_5zero():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise ValueError("float constant forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                raise ValueError("forbidden call")
        if isinstance(node, (ast.Assert, ast.Div, ast.FloorDiv)):
            raise ValueError("forbidden AST node")


def main():
    audit_5zero()
    checks = 0
    fails = 0

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Bell number B_5 = 52 equivalence frames on n=5
    s5_5 = gen_partitions(5)
    rec(len(s5_5) == 52)
    eq_ok = True
    for R in s5_5:
        if not (is_refl(R, 5) and is_sym(R, 5) and is_trans(R, 5)):
            eq_ok = False
    rec(eq_ok)

    # Cross-check fast evaluator against AST evaluator on a non-trivial n=5 partition
    p = ("p", 0)
    q = ("p", 1)
    r = ("p", 2)
    A4_2 = ("imp", ("not", ("tc", r)), ("imp", ("and", p, BD(r, p)), BD(r, BD(q, p))))
    A5_nt = ("imp", ("not", ("tc", r)), ("imp", ("and", ("not", p), BD(r, p)), BD(r, ("not", ("tc", p)))))
    A5_triv = (
        "imp",
        ("not", ("tc", r)),
        (
            "imp",
            ("and", p, ("and", ("not", BD(r, p)), ("not", BD(r, ("not", ("tc", p)))))),
            BD(r, ("iff", ("tc", p), ("not", p))),
        ),
    )
    A5_eucl = (
        "imp",
        ("not", ("tc", r)),
        ("imp", ("not", BD(r, p)), BD(r, ("imp", ("and", p, ("not", ("tc", q))), ("not", BD(q, p))))),
    )
    sample_R = s5_5[10]
    sample_V = (11, 22, 5)
    rec(ev(A4_2, sample_R, sample_V, 5, {}) == 31)
    rec(ev(A5_nt, sample_R, sample_V, 5, {}) == 31)
    rec(ev(A5_triv, sample_R, sample_V, 5, {}) == 31)
    rec(ev(A5_eucl, sample_R, sample_V, 5, {}) == 31)

    # Exhaustive check over all 52 S5_5 frames x 32^3 valuations
    rec(check_n5_s5_fast(s5_5))

    # 2. Bimodal irreflexive-reduction failure witnesses: L(scn, Box) and L(scn, Delta)
    # 1-world reflexive frame R1 = (1,) vs R1^-T = (0,)
    R1 = (1,)
    R1_ir = irref(R1, 1)
    f_box_bot = ("box", ("and", p, ("not", p)))
    rec(ev(f_box_bot, R1, (1,), 1, {}) == 0 and ev(f_box_bot, R1_ir, (1,), 1, {}) == 1)

    # 2-world frame R2 = (3, 0) vs R2^-T = (2, 0), valuation V = (1,) (p={0})
    R2 = (3, 0)
    R2_ir = irref(R2, 2)
    f_delta = ("delta", p)
    f_scn = ("tc", p)
    # L(scn) invariant at world 0, L(scn, Delta) breaks at world 0
    rec((ev(f_scn, R2, (1,), 2, {}) & 1) == (ev(f_scn, R2_ir, (1,), 2, {}) & 1))
    rec((ev(f_delta, R2, (1,), 2, {}) & 1) == 0 and (ev(f_delta, R2_ir, (1,), 2, {}) & 1) == 1)

    # Negative control: ~scn(p) -> (Box(p) | Box(~p)) fails on R2 (since R2(0)={0,1} disagrees on p={0})
    neg_box = ("imp", ("not", f_scn), ("or", ("box", p), ("box", ("not", p))))
    rec((ev(neg_box, R2, (1,), 2, {}) & 1) == 1)  # at world 0, scn(p) is TRUE (only other successor is 1 where ~p)
    # Test on R3 = (7, 0, 0) with p={1} (worlds 1,2 disagree, world 0 has p=0) -> ~scn(p) is true, Box(p)|Box(~p) false
    R3 = (7, 0, 0)
    rec((ev(neg_box, R3, (2,), 3, {}) & 1) == 0)

    status = "N5_S5_BIMODAL_PASS" if fails == 0 else "N5_S5_BIMODAL_FAIL"
    print(
        status
        + " checks=" + str(checks)
        + " fails=" + str(fails)
        + " s5_n5=52"
        + " bimodal_box_sep=True"
        + " bimodal_delta_sep=True"
    )
    if fails != 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
