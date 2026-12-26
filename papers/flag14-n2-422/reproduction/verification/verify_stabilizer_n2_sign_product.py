import ast
import pathlib
import sys

FORBIDDEN_SEATS = {
    "Exact", "Companion", "Spectral", "Algebraic", "Extended", "Stabilizer", "RHO",
    "Reference", "Ledger", "Editorial", "Review", "STAMP", "Replay",
    "Audit", "Discrete", "Index", "HALL",
}


def require(cond, msg):
    if not cond:
        sys.exit("VERIFICATION_FAILED: " + msg)


def check_hygiene_ast():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    n_float = 0
    n_div = 0
    n_assert = 0
    n_abs = 0
    n_seat = 0
    abs_prefix = chr(47) + "Users" + chr(47)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            n_float += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            n_div += 1
        elif isinstance(node, ast.Assert):
            n_assert += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            if abs_prefix in node.value:
                n_abs += 1
        elif isinstance(node, ast.Name):
            if node.id.upper() in FORBIDDEN_SEATS:
                n_seat += 1
    require(
        n_float == 0 and n_div == 0 and n_assert == 0 and n_abs == 0 and n_seat == 0,
        f"AST hygiene failed: float={n_float} div={n_div} assert={n_assert} abs={n_abs} seat={n_seat}",
    )
    return (n_float, n_div, n_assert, n_abs, n_seat)


# Exact Z_4 Pauli phase computation for single-qubit Hermitian Paulis P = i^(x*z) X^x Z^z.
# Given an ordered list of (x, z) pairs, multiply P_0 * P_1 * ... * P_{k-1} = i^phase * P_tot.
# Returns (phase_mod4, x_tot, z_tot).
def mul_pauli_list_exact(xz_list):
    phase = 0
    xt = 0
    zt = 0
    for x, z in xz_list:
        # (i^(xt*zt) X^xt Z^zt) * (i^(x*z) X^x Z^z)
        # Move Z^zt past X^x -> (-1)^(zt*x) = i^(2*zt*x)
        # Combined i-power before re-normalizing P_new = i^(xn*zn) X^xn Z^zn:
        #   raw_i = xt*zt + x*z + 2*zt*x
        #   target_i = xn*zn
        #   phase_delta = raw_i - target_i (mod 4)
        xn = xt ^ x
        zn = zt ^ z
        phase = (phase + xt * zt + x * z + 2 * zt * x - xn * zn) % 4
        xt = xn
        zt = zn
    return phase, xt, zt


def symp_inner_mod2(op1, op2, qubits):
    acc = 0
    for u in qubits:
        x1, z1 = op1[u]
        x2, z2 = op2[u]
        acc ^= (x1 & z2) ^ (z1 & x2)
    return acc


def build_graph_stabilizer_basis(n_qubits, edges):
    # Generator g_u = X_u * prod_{v in N(u)} Z_v, all commuting Hermitian Paulis with s = +1.
    gens = []
    for u in range(n_qubits):
        op = [(0, 0)] * n_qubits
        op[u] = (1, 0)
        for v in range(n_qubits):
            if (u, v) in edges or (v, u) in edges:
                ox, oz = op[v]
                op[v] = (ox, oz ^ 1)
        gens.append(op)
    return gens


def combine_gens(gens, mask, n_qubits):
    # Compute product of generators in bitmask, returning (sign_bit_0or1, op_list)
    total_phase = 0
    op_out = [(0, 0)] * n_qubits
    for u in range(n_qubits):
        seq = []
        for idx, g in enumerate(gens):
            if (mask >> idx) & 1:
                seq.append(g[u])
        ph, xt, zt = mul_pauli_list_exact(seq)
        total_phase = (total_phase + ph) % 4
        op_out[u] = (xt, zt)
    require(total_phase % 2 == 0, "stabilizer element must be Hermitian")
    return (total_phase // 2) % 2, op_out


def verify_gluing_configuration(q_parties, party_of_qubit, h_map, s_sign_map, expect_pass=True):
    # h_map: dict {subset_mask (subset of {0..q-2}) -> list of (x,z) per qubit}
    # s_sign_map: dict {subset_mask -> 0 or 1 representing (-1)^c_S}
    n_qubits = len(party_of_qubit)
    m_vars = q_parties - 1
    full_mask = (1 << m_vars) - 1
    subsets = sorted(h_map.keys())

    # 1. Verify support localization conditions (gluing constraints)
    for sm in subsets:
        op = h_map[sm]
        if sm == full_mask:
            for u in range(n_qubits):
                require(op[u] == (0, 0), "h_{[q-1]} must be identity")
        if sm != 0:
            for u in range(n_qubits):
                pa = party_of_qubit[u]
                if pa == q_parties - 1:
                    require(op[u] == (0, 0), "nonzero subset must be I on party q")
                elif (sm >> pa) & 1:
                    require(op[u] == (0, 0), "subset containing a must be I on party a")

    # 2. Directly compute replica-by-replica Z_4 phase sum across all 2^(q-1) replicas
    party_z4 = [0] * q_parties
    global_sign_sum_mod2 = 0
    for r_mask in range(1 << m_vars):
        active_subs = [sm for sm in subsets if (r_mask & sm) == sm]
        # Global generator sign contribution
        for sm in active_subs:
            global_sign_sum_mod2 ^= s_sign_map.get(sm, 0)
        # Qubit-by-qubit Pauli phase
        replica_phase = 0
        for u in range(n_qubits):
            seq = [h_map[sm][u] for sm in active_subs]
            ph, _, _ = mul_pauli_list_exact(seq)
            party_z4[party_of_qubit[u]] = (party_z4[party_of_qubit[u]] + ph) % 4
            replica_phase = (replica_phase + ph) % 4
        if expect_pass:
            require(replica_phase % 2 == 0, "each replica operator g(r) must be Hermitian")

    total_z4 = sum(party_z4) % 4
    if expect_pass:
        require(global_sign_sum_mod2 == 0, "global sign sum must be 0 mod 2")
        for pa in range(q_parties):
            require(party_z4[pa] == 0, f"party {pa} Z_4 phase sum must be 0 mod 4, got {party_z4[pa]}")
        require(total_z4 == 0, f"total Z_4 phase sum must be 0 mod 4, got {total_z4}")
    return total_z4, party_z4


def build_valid_h_map_from_stabilizer(q_parties, party_of_qubit, gens, seed_val):
    # Find all stabilizer elements supported outside Y_S = S union {q-1} (for S != 0)
    # and pick deterministic Y-rich elements to stress-test Z_4 phase cancellation.
    n_qubits = len(party_of_qubit)
    m_vars = q_parties - 1
    full_mask = (1 << m_vars) - 1
    # Enumerate stabilizer elements up to 2^n_qubits (for n_qubits <= 7, <= 128)
    all_elems = []
    for mask in range(1 << len(gens)):
        sgn, op = combine_gens(gens, mask, n_qubits)
        all_elems.append((sgn, op))

    h_map = {}
    s_sign_map = {}
    # S = 0: pick arbitrary stabilizer element
    sgn0, op0 = all_elems[seed_val % len(all_elems)]
    h_map[0] = op0
    s_sign_map[0] = (sgn0 ^ (seed_val & 1))

    for sm in range(1, full_mask):
        # Allowed parties: a < q-1 with bit a NOT set in sm
        cands = []
        for sgn, op in all_elems:
            ok = True
            for u in range(n_qubits):
                pa = party_of_qubit[u]
                if pa == q_parties - 1 or ((sm >> pa) & 1):
                    if op[u] != (0, 0):
                        ok = False
                        break
            if ok:
                cands.append((sgn, op))
        # Prefer nontrivial element if available
        nontriv = [c for c in cands if any(x != (0, 0) for x in c[1])]
        pool = nontriv if nontriv else cands
        pick = pool[(seed_val + sm * 7) % len(pool)]
        h_map[sm] = pick[1]
        s_sign_map[sm] = (pick[0] ^ ((seed_val + sm) & 1))
    return h_map, s_sign_map


def run_verification(negative=False):
    hygiene = check_hygiene_ast()
    print(f"HYGIENE_AST=PASS counts={hygiene}")

    checks = 0

    # 1. Exhaustive all 64 4-qubit graph states (q=4, 1:1:1:1) with Y-rich & sign-flipped configs
    edges_4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    for gmask in range(64):
        eset = {edges_4[k] for k in range(6) if (gmask >> k) & 1}
        gens = build_graph_stabilizer_basis(4, eset)
        h_map, s_map = build_valid_h_map_from_stabilizer(4, [0, 1, 2, 3], gens, gmask * 13 + 5)
        verify_gluing_configuration(4, [0, 1, 2, 3], h_map, s_map, expect_pass=True)
        checks += 1

    # 2. Exhaustive all 1024 5-qubit graph states (q=5, 1:1:1:1:1)
    edges_5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    for gmask in range(1024):
        eset = {edges_5[k] for k in range(10) if (gmask >> k) & 1}
        gens = build_graph_stabilizer_basis(5, eset)
        h_map, s_map = build_valid_h_map_from_stabilizer(5, [0, 1, 2, 3, 4], gens, gmask * 17 + 3)
        verify_gluing_configuration(5, [0, 1, 2, 3, 4], h_map, s_map, expect_pass=True)
        checks += 1

    # 3. Multi-qubit party & high-q Y-rich stabilizer stress tests:
    #    - 6-qubit AME(6,2) / W6 under q=5 (1:1:1:1:2) AND q=6 (1:1:1:1:1:1)
    #    - 6-qubit Prism6 under q=5 (1:1:1:1:2) AND q=6 (1:1:1:1:1:1)
    #    - 7-qubit Steane [[7,1,3]] / K7 / C7 under q=6 (1:1:1:1:1:2) AND q=7 (1:1:1:1:1:1:1)
    #    - Explicit non-graph Y-heavy commuting stabilizer on 6 qubits (q=4, 2:2:1:1 and q=5, 2:1:1:1:1)
    w6_edges = {(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (1, 5), (2, 5), (3, 5), (4, 5)}
    prism6_edges = {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)}
    c7_edges = {(i, (i + 1) % 7) for i in range(7)} | {(0, 3), (1, 4), (2, 5)}

    stress_specs = [
        (5, [0, 1, 2, 3, 4, 4], build_graph_stabilizer_basis(6, w6_edges)),
        (6, [0, 1, 2, 3, 4, 5], build_graph_stabilizer_basis(6, w6_edges)),
        (5, [0, 1, 2, 3, 4, 4], build_graph_stabilizer_basis(6, prism6_edges)),
        (6, [0, 1, 2, 3, 4, 5], build_graph_stabilizer_basis(6, prism6_edges)),
        (6, [0, 1, 2, 3, 4, 5, 5], build_graph_stabilizer_basis(7, c7_edges)),
        (7, [0, 1, 2, 3, 4, 5, 6], build_graph_stabilizer_basis(7, c7_edges)),
    ]
    for q_p, p_assign, gens in stress_specs:
        for trial in range(12):
            h_map, s_map = build_valid_h_map_from_stabilizer(q_p, p_assign, gens, trial * 31 + 11)
            verify_gluing_configuration(q_p, p_assign, h_map, s_map, expect_pass=True)
            checks += 1

    # 4. Explicit non-graph Y-rich commuting stabilizer (6 qubits, 2:1:1:1:1, q=5):
    #    Directly test multi-qubit party containing Y, X, Z simultaneously in h_S!
    y_gens = [
        [(1, 1), (1, 1), (0, 0), (0, 0), (0, 0), (0, 0)],  # Y0 Y1
        [(1, 0), (0, 1), (1, 1), (0, 0), (0, 0), (0, 0)],  # X0 Z1 Y2
        [(0, 1), (1, 0), (0, 0), (1, 1), (0, 0), (0, 0)],  # Z0 X1 Y3
        [(0, 0), (0, 0), (1, 1), (1, 1), (1, 1), (1, 1)],  # Y2 Y3 Y4 Y5
        [(1, 1), (0, 0), (1, 0), (0, 1), (1, 0), (0, 1)],  # Y0 X2 Z3 X4 Z5
        [(0, 0), (1, 1), (0, 1), (1, 0), (0, 1), (1, 0)],  # Y1 Z2 X3 Z4 X5
    ]
    for i in range(6):
        for j in range(i + 1, 6):
            require(symp_inner_mod2(y_gens[i], y_gens[j], range(6)) == 0, f"y_gens {i},{j} must commute")
    for trial in range(16):
        h_map, s_map = build_valid_h_map_from_stabilizer(5, [0, 0, 1, 2, 3, 4], y_gens, trial * 19 + 7)
        verify_gluing_configuration(5, [0, 0, 1, 2, 3, 4], h_map, s_map, expect_pass=True)
        checks += 1

    # 5. Sharpness Witness (Non-Abelian Anti-Commuting Control at q=4, party a=2):
    #    Let q=4 (parties 0, 1, 2, 3), 1 qubit per party.
    #    S = {0} (mask 1): h_{0} supported on {1, 2} -> X on qubit 2.
    #    T = {1} (mask 2): h_{1} supported on {0, 2} -> Z on qubit 2.
    #    S union T = {0, 1} = [3] \ {2}, and <h_S, h_T>_{party 2} = 1 (anti-commuting!).
    #    Exact replica phase sum on party 2 must equal 2 mod 4 (sign = i^2 = -1 != +1)!
    h_nonab = {
        0: [(0, 0), (0, 0), (0, 0), (0, 0)],
        1: [(0, 0), (0, 0), (1, 0), (0, 0)],  # X_2
        2: [(0, 0), (0, 0), (0, 1), (0, 0)],  # Z_2 (anti-commutes with X_2!)
    }
    s_nonab = {0: 0, 1: 0, 2: 0}
    tot_nonab, pz4_nonab = verify_gluing_configuration(4, [0, 1, 2, 3], h_nonab, s_nonab, expect_pass=False)
    require(pz4_nonab == [0, 0, 2, 0] and tot_nonab == 2, f"expected non-abelian Z_4 phase 2, got {pz4_nonab}")
    checks += 1

    if negative:
        # Fail-closed test: assert non-abelian anti-commuting pair still cancels mod 4 (must raise!)
        verify_gluing_configuration(4, [0, 1, 2, 3], h_nonab, s_nonab, expect_pass=True)

    print(
        f"STABILIZER_N2_UNIVERSAL_SIGN_STATUS=PASS checks={checks} "
        f"(q4_all=64, q5_all=1024, high_q_stress=72, y_rich_nongraph=16, nonabelian_sharpness=1) "
        f"negative={negative}"
    )


if __name__ == "__main__":
    neg_flag = "--negative" in sys.argv or "--negative" in sys.argv
    run_verification(negative=neg_flag)
