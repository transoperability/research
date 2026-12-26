import subprocess, json, os, math

CERT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "certificates")
os.makedirs(CERT_DIR, exist_ok=True)

def run_kissat_clauses(nvars, clauses, timeout=10):
    cnf = "/tmp/gen_wit.cnf"
    with open(cnf, "w") as f:
        f.write(f"p cnf {nvars} {len(clauses)}\n")
        for cl in clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")
    p = subprocess.run(["kissat", "--plain", f"--time={timeout}", cnf], capture_output=True, text=True)
    res = [l.split()[1] for l in p.stdout.splitlines() if l.startswith("s ")]
    if not res or res[0] != "SATISFIABLE":
        raise RuntimeError(f"Unexpected solver result: {res}")
    vals = set(int(t) for l in p.stdout.splitlines() if l.startswith("v ") for t in l.split()[1:] if int(t) > 0)
    return vals

def generate_strip_witnesses(b_list):
    out = {}
    for b in b_list:
        L = 2 * b
        bases = list(range(2*b + 1, 4*b, 2))
        W = b + 1
        clauses = []
        nvars = W * 6
        def bv(i, c): return i * 6 + c + 1
        for i in range(W):
            clauses.append([bv(i, c) for c in range(6)])
            for c1 in range(6):
                for c2 in range(c1+1, 6): clauses.append([-bv(i, c1), -bv(i, c2)])
            clauses.append([-bv(i, 4)]); clauses.append([-bv(i, 5)])

        def add_graph(edges_list, inc_list, wire_to_b_pairs, forbid_class2_edges=None, exact_q4_edges=None):
            nonlocal nvars
            base_var = nvars
            m = len(edges_list)
            nvars += m * 6
            def xv(e, c): return base_var + e * 6 + c + 1
            for e in range(m):
                clauses.append([xv(e, c) for c in range(6)])
                for c1 in range(6):
                    for c2 in range(c1+1, 6): clauses.append([-xv(e, c1), -xv(e, c2)])
            for eid, bi in wire_to_b_pairs:
                for c in range(6):
                    clauses.append([-xv(eid, c), bv(bi, c)])
                    clauses.append([xv(eid, c), -bv(bi, c)])
            if forbid_class2_edges is not None:
                for e in forbid_class2_edges:
                    clauses.append([-xv(e, 4)]); clauses.append([-xv(e, 5)])
            if exact_q4_edges is not None:
                qset = set(exact_q4_edges)
                for e in range(m):
                    if e in qset:
                        clauses.append([xv(e, 4), xv(e, 5)])
                    else:
                        clauses.append([-xv(e, 4)]); clauses.append([-xv(e, 5)])
            for es in inc_list:
                for ci in range(3):
                    c0, c1 = 2*ci, 2*ci+1
                    for x in range(len(es)):
                        for y in range(x+1, len(es)):
                            clauses.append([-xv(es[x], c0), -xv(es[y], c0)])
                            clauses.append([-xv(es[x], c1), -xv(es[y], c1)])
                    for e in es:
                        clauses.append([-xv(e, c0)] + [xv(f, c1) for f in es if f != e])
                        clauses.append([-xv(e, c1)] + [xv(f, c0) for f in es if f != e])
            return xv

        # Strip L = 2b
        s_inc = [[] for _ in range(L)]
        w_pairs = []
        s_edges = [(-1, 0)] + [(-b+j, j) for j in range(b)] + [(L-1, L)] + [(L-b+j, L+j) for j in range(b)]
        L_v = [0] + list(range(b))
        R_v = [L - 1] + [L - b + j for j in range(b)]
        for i, v in enumerate(L_v): s_inc[v].append(i); w_pairs.append((i, i))
        for i, v in enumerate(R_v): s_inc[v].append(W + i); w_pairs.append((W + i, i))
        for i in range(L - 1):
            eid = len(s_edges); s_edges.append((i, i+1))
            s_inc[i].append(eid); s_inc[i+1].append(eid)
        for i in range(L - b):
            eid = len(s_edges); s_edges.append((i, i+b))
            s_inc[i].append(eid); s_inc[i+b].append(eid)
        xv_strip = add_graph(s_edges, s_inc, w_pairs, forbid_class2_edges=list(range(len(s_edges))))

        base_info = []
        for B in bases:
            b_inc = [[] for _ in range(B)]
            bedges = [(B-1, 0)] + [(B-b+j, j) for j in range(b)]
            bw = []
            for i, (u, v) in enumerate(bedges):
                b_inc[u].append(i); b_inc[v].append(i); bw.append((i, i))
            for i in range(B - 1):
                eid = len(bedges); bedges.append((i, i+1))
                b_inc[i].append(eid); b_inc[i+1].append(eid)
            for i in range(B - b):
                eid = len(bedges); bedges.append((i, i+b))
                b_inc[i].append(eid); b_inc[i+b].append(eid)
            qset = {tuple(sorted((0, 1))), tuple(sorted((1, 1+b))), tuple(sorted((b, 1+b))), tuple(sorted((0, b)))}
            q4_eids = [eid for eid, (u, v) in enumerate(bedges) if tuple(sorted((u, v))) in qset]
            bxv = add_graph(bedges, b_inc, bw, exact_q4_edges=q4_eids)
            base_info.append((B, bedges, bxv))

        vals = run_kissat_clauses(nvars, clauses)
        b_cols = [[c for c in range(6) if bv(i, c) in vals][0] for i in range(W)]
        s_step1 = [[c for c in range(6) if xv_strip(2*W + i, c) in vals][0] for i in range(L - 1)]
        s_stepb = [[c for c in range(6) if xv_strip(2*W + (L - 1) + i, c) in vals][0] for i in range(L - b)]
        bases_dict = {}
        for B, bedges, bxv in base_info:
            b_wrap = [[c for c in range(6) if bxv(i, c) in vals][0] for i in range(W)]
            b_step1 = [[c for c in range(6) if bxv(W + i, c) in vals][0] for i in range(B - 1)]
            b_stepb = [[c for c in range(6) if bxv(W + (B - 1) + i, c) in vals][0] for i in range(B - b)]
            bases_dict[str(B)] = {"wrap": b_wrap, "step1": b_step1, "stepb": b_stepb}
        out[str(b)] = {
            "b": b,
            "strip_len": L,
            "boundary": b_cols,
            "strip_step1": s_step1,
            "strip_stepb": s_stepb,
            "bases": bases_dict
        }
        print(f"Extracted C_n(1, {b}): boundary={b_cols}, strip_len={L}, bases={bases}")
    return out

def generate_torus_tiles():
    clauses = []
    nvars = 0
    def new_wire_group(k):
        nonlocal nvars
        base = nvars; nvars += k * 6
        for i in range(k):
            clauses.append([base + i*6 + c + 1 for c in range(6)])
            for c1 in range(6):
                for c2 in range(c1+1, 6):
                    clauses.append([-(base + i*6 + c1 + 1), -(base + i*6 + c2 + 1)])
            clauses.append([-(base + i*6 + 4 + 1)])
            clauses.append([-(base + i*6 + 5 + 1)])
        return lambda i, c: base + i*6 + c + 1

    H = new_wire_group(3)
    V = new_wire_group(3)
    TH = new_wire_group(2)
    TV = new_wire_group(2)

    def add_2d_patch(R, C, wrap_v, wrap_h, wire_H, wire_V, q4_set=None):
        nonlocal nvars
        inc = [[] for _ in range(R * C)]
        edges = []
        wire_eq = []
        # Horizontal edges first:
        if not wrap_h:
            for r in range(R):
                eidL = len(edges); edges.append(('HL', r)); inc[r*C + 0].append(eidL); wire_eq.append((eidL, wire_H, r))
                eidR = len(edges); edges.append(('HR', r)); inc[r*C + (C-1)].append(eidR); wire_eq.append((eidR, wire_H, r))
                for c in range(C - 1):
                    eid = len(edges); edges.append(((r, c), (r, c+1)))
                    inc[r*C + c].append(eid); inc[r*C + c + 1].append(eid)
        else:
            for r in range(R):
                eid = len(edges); edges.append(((r, C-1), (r, 0)))
                inc[r*C + C - 1].append(eid); inc[r*C + 0].append(eid)
                wire_eq.append((eid, wire_H, r))
                for c in range(C - 1):
                    eid = len(edges); edges.append(((r, c), (r, c+1)))
                    inc[r*C + c].append(eid); inc[r*C + c + 1].append(eid)
        # Vertical edges next:
        if not wrap_v:
            for c in range(C):
                eidT = len(edges); edges.append(('VT', c)); inc[0*C + c].append(eidT); wire_eq.append((eidT, wire_V, c))
                eidB = len(edges); edges.append(('VB', c)); inc[(R-1)*C + c].append(eidB); wire_eq.append((eidB, wire_V, c))
                for r in range(R - 1):
                    eid = len(edges); edges.append(((r, c), (r+1, c)))
                    inc[r*C + c].append(eid); inc[(r+1)*C + c].append(eid)
        else:
            for c in range(C):
                eid = len(edges); edges.append(((R-1, c), (0, c)))
                inc[(R-1)*C + c].append(eid); inc[0*C + c].append(eid)
                wire_eq.append((eid, wire_V, c))
                for r in range(R - 1):
                    eid = len(edges); edges.append(((r, c), (r+1, c)))
                    inc[r*C + c].append(eid); inc[(r+1)*C + c].append(eid)

        base_v = nvars
        nvars += len(edges) * 6
        def xv(e, c): return base_v + e*6 + c + 1
        for e in range(len(edges)):
            clauses.append([xv(e, c) for c in range(6)])
            for c1 in range(6):
                for c2 in range(c1+1, 6): clauses.append([-xv(e, c1), -xv(e, c2)])
            if q4_set is not None and edges[e] in q4_set:
                clauses.append([xv(e, 4), xv(e, 5)])
            else:
                clauses.append([-xv(e, 4)]); clauses.append([-xv(e, 5)])
        for eid, wfn, wi in wire_eq:
            for c in range(6):
                clauses.append([-xv(eid, c), wfn(wi, c)])
                clauses.append([xv(eid, c), -wfn(wi, c)])
        for es in inc:
            for ci in range(3):
                c0, c1 = 2*ci, 2*ci+1
                for x in range(len(es)):
                    for y in range(x+1, len(es)):
                        clauses.append([-xv(es[x], c0), -xv(es[y], c0)])
                        clauses.append([-xv(es[x], c1), -xv(es[y], c1)])
                for e in es:
                    clauses.append([-xv(e, c0)] + [xv(f, c1) for f in es if f != e])
                    clauses.append([-xv(e, c1)] + [xv(f, c0) for f in es if f != e])
        return edges, xv

    q4_edges = {((0,0),(0,1)), ((1,0),(1,1)), ((0,0),(1,0)), ((0,1),(1,1))}
    p33_e, p33_x = add_2d_patch(3, 3, True, True, H, V, q4_set=q4_edges)
    p32_e, p32_x = add_2d_patch(3, 2, True, False, H, TV, q4_set=set())
    p23_e, p23_x = add_2d_patch(2, 3, False, True, TH, V, q4_set=set())
    p22_e, p22_x = add_2d_patch(2, 2, False, False, TH, TV, q4_set=set())

    vals = run_kissat_clauses(nvars, clauses)
    def dump_patch(edges, xv):
        return [(repr(e), [c for c in range(6) if xv(i, c) in vals][0]) for i, e in enumerate(edges)]
    return {
        "H": [[c for c in range(6) if H(i, c) in vals][0] for i in range(3)],
        "V": [[c for c in range(6) if V(i, c) in vals][0] for i in range(3)],
        "TH": [[c for c in range(6) if TH(i, c) in vals][0] for i in range(2)],
        "TV": [[c for c in range(6) if TV(i, c) in vals][0] for i in range(2)],
        "patch_3x3": dump_patch(p33_e, p33_x),
        "patch_3x2": dump_patch(p32_e, p32_x),
        "patch_2x3": dump_patch(p23_e, p23_x),
        "patch_2x2": dump_patch(p22_e, p22_x),
    }

w_circ = generate_strip_witnesses([4, 5, 6, 7])
w_torus = generate_torus_tiles()
with open(os.path.join(CERT_DIR, "circulant_witnesses.json"), "w") as f:
    json.dump(w_circ, f, indent=2)
with open(os.path.join(CERT_DIR, "torus_tiles.json"), "w") as f:
    json.dump(w_torus, f, indent=2)
print("Saved both JSON certificate bundles cleanly!")
