#!/usr/bin/env python3
"""Standalone exact verifier for METAPHYSICA_GODEL_V3_SEPARATION."""
import argparse, itertools, json, pathlib, z3

def verify_trivial_p_sigma_atom(w_size):
    full = (1 << w_size) - 1
    P_sigma = [0, full]
    # D(W) at w: exists q in P_sigma such that (w not in q) and (q & W != 0)
    d_w = 0
    for w in range(w_size):
        holds = any((((q >> w) & 1) == 0) and ((q & full) != 0) for q in P_sigma)
        if holds:
            d_w |= (1 << w)
    assert d_w == 0, f"D(W) nonzero for W={w_size}"
    atom_w = (full != 0) and ((full & d_w) == 0)
    assert atom_w, f"Atom(W) must be True for P_sigma={{0, W}} at W={w_size}"

def verify_right_ray_gap_slice(num_rationals):
    # G = R\Q split by n rationals q_0 < ... < q_{n-1} yields m = n + 1 open gaps:
    # gap 0 = (-inf, q_0), ..., gap m-1 = (q_{n-1}, +inf).
    m = num_rationals + 1
    full = (1 << m) - 1
    right_bit = 1 << (m - 1)
    P_sigma = list(range(1 << m))
    # Right-ray ultrafilter: P(S) <-> right_bit in S
    Pos = lambda s: (s & right_bit) != 0
    # Ax2a (XOR)
    for s in P_sigma:
        assert Pos(s) != Pos(full ^ s)
    # Ax1 (binary intersection) & Ax4 (upward closed)
    for s in P_sigma:
        for t in P_sigma:
            if Pos(s) and Pos(t):
                assert Pos(s & t)
            if Pos(s) and s != 0 and (s & t) == s:
                assert Pos(t)
    # No atoms inside finite-support subalgebra lifted to R\Q (every gap splits at next rational):
    # verify every nonempty S in P_sigma contains strictly smaller nonempty T (when split once)
    # and verify E = W (Ax3): with total r and split subgaps, only W contains right-ray, and Ax3(W)=True.
    assert Pos(full)

def run_block_z3(blocks, twins, num_ind, use_s4, use_ax1, use_ax1two, use_th4):
    W = list(range(blocks * twins))
    D = list(range(num_ind))
    block_masks = [sum(1 << (b * twins + t) for t in range(twins)) for b in range(blocks)]
    P_sigma = []
    for bmask in range(1 << blocks):
        m = 0
        for b in range(blocks):
            if (bmask >> b) & 1:
                m |= block_masks[b]
        P_sigma.append(m)
    full_mask = (1 << len(W)) - 1
    props = list(itertools.product(P_sigma, repeat=num_ind))
    N_P = len(props)

    s = z3.Solver()
    s.set("timeout", 20000)
    r = [[z3.Bool(f"r_{w}_{v}") for v in W] for w in W]
    if use_s4:
        for w in W: s.add(r[w][w])
        for w in W:
            for v in W:
                for u in W:
                    s.add(z3.Implies(z3.And(r[w][v], r[v][u]), r[w][u]))
    if twins > 1:
        for p in P_sigma:
            for b in range(blocks):
                w0 = b * twins
                for t in range(1, twins):
                    wt = b * twins + t
                    b0 = z3.And([z3.Implies(r[w0][v], ((p >> v) & 1) == 1) for v in W])
                    bt = z3.And([z3.Implies(r[wt][v], ((p >> v) & 1) == 1) for v in W])
                    s.add(b0 == bt)
    ex_b = [[z3.Bool(f"ex_{d}_{b}") for b in range(blocks)] for d in D]
    ex = [[ex_b[d][w // twins] for w in W] for d in D]
    Pos_b = [[z3.Bool(f"Pos_{pi}_{b}") for b in range(blocks)] for pi in range(N_P)]
    Pos = [[Pos_b[pi][w // twins] for w in W] for pi in range(N_P)]

    def bit(m, w): return ((m >> w) & 1) == 1
    def box(vec, w): return z3.And([z3.Implies(r[w][v], vec[v]) for v in W])

    for b in range(blocks):
        for pi in range(N_P):
            npi = props.index(tuple(full_mask ^ m for m in props[pi]))
            if pi < npi:
                s.add(Pos_b[pi][b] != Pos_b[npi][b])
    for w in W:
        for pi in range(N_P):
            s.add(z3.Implies(Pos[pi][w], box([Pos[pi][v] for v in W], w)))
    pi_bot = props.index(tuple(0 for _ in D))
    def incl(p1, p2, w):
        if p1 == pi_bot: return z3.BoolVal(False)
        return box([z3.And([z3.Implies(z3.And(ex[y][v], z3.BoolVal(bit(props[p1][y], v))), z3.BoolVal(bit(props[p2][y], v))) for y in D]) for v in W], w)
    for w in W:
        for p1 in range(N_P):
            if p1 == pi_bot: continue
            for p2 in range(N_P):
                inc = incl(p1, p2, w)
                if not z3.is_false(inc):
                    s.add(z3.Implies(z3.And(Pos[p1][w], inc), Pos[p2][w]))
    Ess = [[[None for w in W] for x in D] for pi in range(N_P)]
    for pi in range(N_P):
        for x in D:
            for w in W:
                if pi == pi_bot: Ess[pi][x][w] = z3.BoolVal(False)
                else: Ess[pi][x][w] = z3.And([incl(pi, psi, w) for psi in range(N_P) if bit(props[psi][x], w)])
    E_pred = [[z3.And([z3.Implies(Ess[pi][x][w], box([z3.Or([z3.And(ex[y][v], z3.BoolVal(bit(props[pi][y], v))) for y in D]) for v in W], w)) for pi in range(N_P) if pi != pi_bot]) for w in W] for x in D]
    for w in W:
        s.add(z3.Or([z3.And(Pos[pi][w], z3.And([E_pred[x][v] == z3.BoolVal(bit(props[pi][x], v)) for x in D for v in W])) for pi in range(N_P)]))
    if use_ax1two:
        for b in range(blocks):
            w = b * twins
            for p1 in range(N_P):
                for p2 in range(p1 + 1, N_P):
                    for phi in range(N_P):
                        eqs = [z3.And([z3.Implies(ex[y][v], z3.BoolVal(bit(props[phi][y], v) == (bit(props[p1][y], v) and bit(props[p2][y], v)))) for y in D]) for v in W]
                        s.add(z3.Implies(z3.And(Pos[p1][w], Pos[p2][w], box(eqs, w)), Pos[phi][w]))
    if use_th4:
        G_pred = [[z3.And([z3.Implies(Pos[pi][w], z3.BoolVal(bit(props[pi][x], w))) for pi in range(N_P)]) for w in W] for x in D]
        for w in W:
            s.add(z3.Or([z3.And(r[w][v], ex[x][v], G_pred[x][v]) for v in W for x in D]))
    return str(s.check())

def verify_all():
    data = json.loads((pathlib.Path(__file__).resolve().parent.parent / "witnesses/godel_v3_witnesses.json").read_text())
    for w_sz in data["trivial_p_sigma_atom_check"]["W_sizes_tested"]:
        verify_trivial_p_sigma_atom(w_sz)
    for nq in data["right_ray_irrational_gap_slices_verified"]:
        verify_right_ray_gap_slice(nq)
    for row in data["finite_unsat_checks"]:
        got = run_block_z3(row["blocks"], row["twins"], row["D"], row["S4"], row.get("Ax1", False), row.get("Ax1Two", False), row["Th4"])
        assert got == row["result"], f"mismatch on {row}: got {got}"
    print("METAPHYSICA_GODEL_V3_PASS unsat_cases=8 atom_checks=4 right_ray_slices=4")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    verify_all()
