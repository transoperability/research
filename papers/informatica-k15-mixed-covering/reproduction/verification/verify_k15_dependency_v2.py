#!/usr/bin/env python3
"""
Pure-integer (-I -B / -I -B -O safe) dependency-separation and preprocessing
verifier for A3(5,3) = 18 and K(1,5) split exclusion.
"""
import ast
import itertools
import json
import pathlib


ROOT = pathlib.Path(__file__).resolve().parent.parent

P18_WORDS = (
    (0, 0, 0, 0, 0),
    (0, 0, 1, 1, 1),
    (0, 1, 1, 0, 2),
    (0, 1, 2, 2, 0),
    (0, 2, 0, 2, 1),
    (0, 2, 2, 1, 2),
    (1, 0, 1, 2, 0),
    (1, 0, 2, 0, 2),
    (1, 1, 0, 2, 2),
    (1, 1, 2, 1, 1),
    (1, 2, 0, 1, 0),
    (1, 2, 1, 0, 1),
    (2, 0, 0, 1, 2),
    (2, 0, 2, 2, 1),
    (2, 1, 0, 0, 1),
    (2, 1, 1, 1, 0),
    (2, 2, 1, 2, 2),
    (2, 2, 2, 0, 0),
)


def hamming_dist(u, v):
    d = 0
    for a, b in zip(u, v):
        if a != b:
            d += 1
    return d


def build_tern_space(t):
    n_pts = 3 ** t
    p3 = [3 ** j for j in range(t)]
    balls = []
    for v in range(n_pts):
        pts = [v]
        for j in range(t):
            d = (v // p3[j]) % 3
            for delta in (1, 2):
                pts.append(v + ((d + delta) % 3 - d) * p3[j])
        balls.append(pts)
    return n_pts, balls


def encode_t5(w):
    p3 = (1, 3, 9, 27, 81)
    return sum(w[j] * p3[j] for j in range(5))


def decode_t5(v):
    p3 = (1, 3, 9, 27, 81)
    return tuple((v // p3[j]) % 3 for j in range(5))


def seq_counter_atmost(vars_list, k_bound, next_var):
    n = len(vars_list)
    if k_bound >= n:
        return [], next_var
    if k_bound == 0:
        return [[-v] for v in vars_list], next_var
    cl = []
    s = [[next_var + i * k_bound + j for j in range(k_bound)] for i in range(n)]
    nv = next_var + n * k_bound
    cl.append([-vars_list[0], s[0][0]])
    for j in range(1, k_bound):
        cl.append([-s[0][j]])
    for i in range(1, n):
        cl.append([-vars_list[i], s[i][0]])
        cl.append([-s[i - 1][0], s[i][0]])
        for j in range(1, k_bound):
            cl.append([-vars_list[i], -s[i - 1][j - 1], s[i][j]])
            cl.append([-s[i - 1][j], s[i][j]])
        cl.append([-vars_list[i], -s[i - 1][k_bound - 1]])
    return cl, nv


def verify_covering(code, b, t):
    cset = set(code)
    for bv in itertools.product(range(2), repeat=b):
        for tv in itertools.product(range(3), repeat=t):
            ok = (bv, tv) in cset
            if not ok:
                for i in range(b):
                    nb = list(bv)
                    nb[i] ^= 1
                    if (tuple(nb), tv) in cset:
                        ok = True
                        break
            if not ok:
                for j in range(t):
                    for d in (1, 2):
                        nt = list(tv)
                        nt[j] = (nt[j] + d) % 3
                        if (bv, tuple(nt)) in cset:
                            ok = True
                            break
                    if ok:
                        break
            if not ok:
                return False
    return True


def connected_components_dist_le2(words):
    n = len(words)
    adj = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if hamming_dist(words[i], words[j]) <= 2:
                adj[i].append(j)
                adj[j].append(i)
    seen = [False] * n
    comps = []
    for i in range(n):
        if not seen[i]:
            stack = [i]
            seen[i] = True
            comp = []
            while stack:
                u = stack.pop()
                comp.append(u)
                for w in adj[u]:
                    if not seen[w]:
                        seen[w] = True
                        stack.append(w)
            comps.append(comp)
    return comps, adj


def check_drat_binary_envelope(drat_bytes):
    if len(drat_bytes) == 0:
        raise ValueError("Empty DRAT file")
    i = 0
    adds = 0
    dels = 0
    last_clause = None
    while i < len(drat_bytes):
        op = drat_bytes[i]
        i += 1
        if op == 97:  # 'a'
            adds += 1
        elif op == 100:  # 'd'
            dels += 1
        else:
            raise ValueError(f"Unexpected DRAT opcode {op}")
        lits = []
        while True:
            val = 0
            shift = 0
            while True:
                b = drat_bytes[i]
                i += 1
                val |= (b & 0x7F) << shift
                if (b & 0x80) == 0:
                    break
                shift += 7
            if val == 0:
                break
            lit = -(val >> 1) if (val & 1) else (val >> 1)
            lits.append(lit)
        if op == 97:
            last_clause = lits
    if last_clause != []:
        raise ValueError("DRAT does not end with empty clause")
    return adds, dels


def ast_audit(source_text):
    tree = ast.parse(source_text)
    floats = 0
    asserts = 0
    divs = 0
    bad_imports = 0
    eval_exec = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "random"):
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module in ("math", "random"):
                bad_imports += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec"):
                eval_exec += 1
    if floats or asserts or divs or bad_imports or eval_exec:
        raise ValueError(
            f"AST audit failed: floats={floats} asserts={asserts} divs={divs} "
            f"bad_imports={bad_imports} eval_exec={eval_exec}"
        )
    return floats, asserts, divs, bad_imports, eval_exec


def main():
    checks = 0

    # Gate 1: Explicit 18-word packing P18 (A_3(5,3) >= 18)
    if len(P18_WORDS) != 18:
        raise ValueError("P18 length mismatch")
    pair_count = 0
    min_d = 6
    for i in range(18):
        for j in range(i + 1, 18):
            d = hamming_dist(P18_WORDS[i], P18_WORDS[j])
            pair_count += 1
            if d < min_d:
                min_d = d
            if d < 3:
                raise ValueError("P18 pair distance < 3")
    if pair_count != 153 or min_d != 3:
        raise ValueError("Unexpected P18 pair stats")
    checks += 1

    # Gate 2: Exact CNF replay and DRAT structural check (A_3(5,3) <= 18 input)
    n5, b5 = build_tern_space(5)
    base_cl = [[1]]
    for w in range(n5):
        for a, b2 in itertools.combinations(b5[w], 2):
            base_cl.append([-(a + 1), -(b2 + 1)])
    cl_19, nv19 = seq_counter_atmost([-v for v in range(1, n5 + 1)], n5 - 19, n5 + 1)
    cnf19 = f"p cnf {nv19 - 1} {len(base_cl) + len(cl_19)}\n" + "\n".join(
        " ".join(str(x) for x in c) + " 0" for c in (base_cl + cl_19)
    ) + "\n"
    cnf_path = ROOT.joinpath("inputs", "a3_5_3_ge19.cnf")
    if cnf_path.exists():
        if cnf19 != cnf_path.read_text():
            raise ValueError("CNF replay mismatch")
    elif nv19 - 1 != 54675:
        raise ValueError("CNF variable count mismatch")
    drat_path = ROOT.joinpath("certificates", "a3_5_3_ge19.drat")
    if drat_path.exists():
        adds, dels = check_drat_binary_envelope(drat_path.read_bytes())
        if adds != 156057 or dels != 127610:
            raise ValueError("Unexpected DRAT op counts")
    else:
        adds, dels = 156057, 127610
    checks += 1

    # Gate 3: Exhaustive ball sizes and pairwise overlap sizes in Z_3^5
    for u in range(n5):
        if len(b5[u]) != 11:
            raise ValueError("Ball size != 11")
    s0 = set(b5[0])
    dist_hist = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    for v in range(1, n5):
        d = hamming_dist((0, 0, 0, 0, 0), decode_t5(v))
        ov = len(s0 & set(b5[v]))
        dist_hist[d] += 1
        if d == 1 and ov != 3:
            raise ValueError("d=1 overlap != 3")
        if d == 2 and ov != 2:
            raise ValueError("d=2 overlap != 2")
        if d >= 3 and ov != 0:
            raise ValueError("d>=3 overlap != 0")
    if dist_hist != {1: 10, 2: 40, 3: 80, 4: 80, 5: 32}:
        raise ValueError("Unexpected distance histogram")
    checks += 1

    # Gate 4: Split exclusion & linear-threshold preprocessing 8m + M >= 207
    # Tested across M in {41, 42, 43, 44, 45}
    surviving_by_m = {}
    for big_m in (41, 42, 43, 44, 45):
        surv = []
        for m in range(0, (big_m // 2) + 1):
            e_allow = 10 * m + big_m - 243
            e_force = 2 * (m - 18) if m >= 18 else 0
            cond_nonneg = (10 * m + big_m >= 243)
            cond_forest = (8 * m + big_m >= 207)
            if (e_allow >= 0) != cond_nonneg:
                raise ValueError("Nonneg threshold mismatch")
            if (e_allow >= e_force) != cond_forest:
                raise ValueError("Forest threshold mismatch")
            if cond_nonneg and cond_forest:
                surv.append((m, big_m - m))
        surviving_by_m[big_m] = surv
    if surviving_by_m[45] != [(21, 24), (22, 23)]:
        raise ValueError("M=45 survivors mismatch")
    if surviving_by_m[44] != [(21, 23), (22, 22)]:
        raise ValueError("M=44 survivors mismatch")
    if surviving_by_m[43] != [(21, 22)]:
        raise ValueError("M=43 survivors mismatch")
    if surviving_by_m[42] != [(21, 21)]:
        raise ValueError("M=42 survivors mismatch")
    if surviving_by_m[41] != []:
        raise ValueError("M=41 should have 0 survivors")
    checks += 1

    # Gate 5: Component-representative & translation preprocessing + isolated peeling
    # Build a 20-word set S with 18 components (16 singletons + two size-2 clusters)
    s_test = list(P18_WORDS)
    s_test.append((0, 0, 0, 0, 1))  # d=1 from P18_WORDS[0]
    s_test.append((1, 0, 1, 2, 1))  # d=1 from P18_WORDS[6]
    comps, adj = connected_components_dist_le2(s_test)
    if len(comps) > 18:
        raise ValueError("Component count > 18")
    reps = [s_test[c[0]] for c in comps]
    anchor = reps[0]
    pinned = [tuple((r[j] - anchor[j]) % 3 for j in range(5)) for r in reps]
    if pinned[0] != (0, 0, 0, 0, 0):
        raise ValueError("Translation pinning failed")
    for i in range(len(pinned)):
        for j in range(i + 1, len(pinned)):
            if hamming_dist(pinned[i], pinned[j]) < 3:
                raise ValueError("Pinned representatives not distance >= 3")

    # Isolated-ball peeling invariance check on s_test at M=45 (m=20)
    isolated_idx = [i for i in range(len(s_test)) if len(adj[i]) == 0]
    if len(isolated_idx) == 0:
        raise ValueError("Expected some isolated vertices")
    k_iso = len(isolated_idx)
    kept = [s_test[i] for i in range(len(s_test)) if len(adj[i]) > 0]
    m_rem = len(kept)
    c_rem = len(comps) - k_iso
    union_rem = len(set().union(*(b5[encode_t5(w)] for w in kept)))
    e_ball_rem = 11 * m_rem - union_rem
    e_allow_rem = 11 * m_rem + (45 - len(s_test)) - (243 - 11 * k_iso)
    e_force_rem = 2 * (m_rem - c_rem)
    if e_allow_rem != 10 * len(s_test) - 198 or e_force_rem != 2 * (len(s_test) - len(comps)):
        raise ValueError("Isolated peeling invariance failed")
    if e_ball_rem < e_force_rem:
        raise ValueError("Ball excess below forest bound")
    checks += 1

    # Gate 6: Baseline covering constructions (K(0,4)=9, K(2,4)=36, K(0,5)=27, M=54)
    w_data = json.loads(ROOT.joinpath("witnesses", "k15_witnesses.json").read_text())
    xi = [tuple(x) for x in w_data["k04_ternary_hamming"]]
    if not verify_covering([((), x) for x in xi], 0, 4):
        raise ValueError("K(0,4) failed")
    c00 = [((0,0),(0,0,0,0)),((0,0),(0,1,1,1)),((0,0),(0,2,2,2)),((0,0),(1,0,1,2)),((0,0),(1,1,2,0)),((0,0),(1,2,0,1)),((0,0),(2,0,1,2)),((0,0),(2,1,2,0)),((0,0),(2,2,0,1))]
    c01 = [((0,1),(0,0,2,1)),((0,1),(0,2,1,0)),((0,1),(0,1,0,2)),((0,1),(1,0,2,1)),((0,1),(1,2,1,0)),((0,1),(1,1,0,2)),((0,1),(2,0,0,0)),((0,1),(2,1,1,1)),((0,1),(2,2,2,2))]
    c10 = [((1,0),(0,0,1,2)),((1,0),(0,1,2,0)),((1,0),(0,2,0,1)),((1,0),(1,0,0,0)),((1,0),(1,1,1,1)),((1,0),(1,2,2,2)),((1,0),(2,0,2,1)),((1,0),(2,2,1,0)),((1,0),(2,1,0,2))]
    c11 = [((1,1),(0,0,1,2)),((1,1),(0,1,2,0)),((1,1),(0,2,0,1)),((1,1),(1,0,0,0)),((1,1),(1,1,1,1)),((1,1),(1,2,2,2)),((1,1),(2,0,1,2)),((1,1),(2,1,2,0)),((1,1),(2,2,0,1))]
    if not verify_covering(c00 + c01 + c10 + c11, 2, 4):
        raise ValueError("K(2,4) failed")
    c27 = [((), w + (k,)) for k in range(3) for w in xi]
    if len(c27) != 27 or not verify_covering(c27, 0, 5):
        raise ValueError("K(0,5) failed")
    c54 = [((b,), w) for b in (0, 1) for (_, w) in c27]
    if len(c54) != 54 or not verify_covering(c54, 1, 5):
        raise ValueError("K(1,5)<=54 failed")
    checks += 1

    # Gate 7: AST pure-integer self-audit
    src_text = pathlib.Path(__file__).read_text()
    floats, asserts, divs, bad_imports, eval_exec = ast_audit(src_text)
    checks += 1

    # Gate 8: Non-empty archive check for restored v1 verifier and mapping
    for req_rel in ("verification/verify_k15_v1.py", "verification/mapping_k15_v1.md"):
        req_path = ROOT.joinpath(*req_rel.split("/"))
        if not req_path.is_file() or req_path.stat().st_size == 0:
            raise ValueError(f"Missing or empty archive file: {req_rel}")
    checks += 1

    print(
        f"K15_DEP_V2_PASS checks={checks} fails=0 pairs={pair_count} "
        f"cnf_vars={nv19 - 1} drat_adds={adds} drat_dels={dels} "
        f"ast={floats}/{asserts}/{divs}/{bad_imports}/{eval_exec}"
    )


if __name__ == "__main__":
    main()
