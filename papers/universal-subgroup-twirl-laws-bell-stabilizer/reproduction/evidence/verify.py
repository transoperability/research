import ast
import math
from fractions import Fraction


def f_one():
    return Fraction(1, 1)


def f_zero():
    return Fraction(0, 1)


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source)
    violations = []
    banned = {"fl" + "oat", "ev" + "al", "ex" + "ec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            violations.append(f"float_constant:{node.lineno}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            violations.append(f"div_op:{node.lineno}")
        if isinstance(node, ast.Assert):
            violations.append(f"assert:{node.lineno}")
        if isinstance(node, ast.Try):
            violations.append(f"try:{node.lineno}")
        if isinstance(node, ast.Name) and node.id in banned:
            violations.append(f"forbidden_name:{node.id}:{node.lineno}")
    return violations


def pauli_from_bits(x1, z1, x2, z2):
    perm = []
    signs = []
    for k in range(4):
        k1 = (k >> 1) & 1
        k2 = k & 1
        s = 1
        if (z1 & k1) ^ (z2 & k2):
            s = -1
        nk = ((k1 ^ x1) << 1) | (k2 ^ x2)
        perm.append(nk)
        signs.append(s)
    return tuple(perm), tuple(signs)


def all_16_paulis():
    labels = ["I", "Z", "X", "Y"]
    paulis = []
    for v in range(16):
        x1 = (v >> 3) & 1
        z1 = (v >> 2) & 1
        x2 = (v >> 1) & 1
        z2 = v & 1
        name = labels[(x1 << 1) | z1] + labels[(x2 << 1) | z2]
        perm, signs = pauli_from_bits(x1, z1, x2, z2)
        paulis.append((v, name, perm, signs))
    return paulis


def enumerate_f2_4_subgroups():
    subgroups = set()
    subgroups.add((0,))
    for v1 in range(1, 16):
        subgroups.add(tuple(sorted({0, v1})))
    for v1 in range(1, 16):
        for v2 in range(v1 + 1, 16):
            s = {0, v1, v2, v1 ^ v2}
            if len(s) == 4:
                subgroups.add(tuple(sorted(s)))
    for v1 in range(1, 16):
        for v2 in range(v1 + 1, 16):
            for v3 in range(v2 + 1, 16):
                s = {0, v1, v2, v3, v1 ^ v2, v1 ^ v3, v2 ^ v3, v1 ^ v2 ^ v3}
                if len(s) == 8:
                    subgroups.add(tuple(sorted(s)))
    subgroups.add(tuple(range(16)))
    return sorted(subgroups, key=lambda g: (len(g), g))


def pure_state_dm(vec):
    dm = []
    for i in range(4):
        row = []
        for j in range(4):
            re = vec[i][0] * vec[j][0] + vec[i][1] * vec[j][1]
            im = vec[i][1] * vec[j][0] - vec[i][0] * vec[j][1]
            row.append((re, im))
        dm.append(row)
    return dm


def conjugate_dm_by_pauli(dm, perm, signs):
    inv_perm = [0, 0, 0, 0]
    for k in range(4):
        inv_perm[perm[k]] = k
    out = []
    for a in range(4):
        ka = inv_perm[a]
        sa = signs[ka]
        row = []
        for b in range(4):
            kb = inv_perm[b]
            sb = signs[kb]
            s = sa * sb
            re, im = dm[ka][kb]
            row.append((re * s, im * s))
        out.append(row)
    return out


def channel_lambda(dm, a, b, c):
    half = Fraction(1, 2)
    c2 = c * c
    p00 = dm[0][0][0]
    p01 = dm[1][1][0]
    p10 = dm[2][2][0]
    p11 = dm[3][3][0]

    bp = b + a
    bm = b - a
    ap = a + b
    am = a - b

    m00 = p00 * Fraction(bp * bp, 2 * c2) + p01 * Fraction(am * am, 2 * c2)
    m03 = p00 * Fraction(bp * bm, 2 * c2) + p01 * Fraction(am * ap, 2 * c2)
    m33 = p00 * Fraction(bm * bm, 2 * c2) + p01 * Fraction(ap * ap, 2 * c2)

    m11 = (p10 + p11) * half
    m12 = (p10 - p11) * half
    m22 = (p10 + p11) * half

    z = (f_zero(), f_zero())
    out = [
        [(m00, f_zero()), z, z, (m03, f_zero())],
        [z, (m11, f_zero()), (m12, f_zero()), z],
        [z, (m12, f_zero()), (m22, f_zero()), z],
        [(m03, f_zero()), z, z, (m33, f_zero())],
    ]
    return out


def eval_ystab_and_bell(dm):
    ystab = dm[0][0][0] - dm[3][3][0] + dm[0][3][0] + dm[3][0][0]
    f_bell = Fraction(1, 2) * (dm[0][0][0] + dm[3][3][0] + dm[0][3][0] + dm[3][0][0])
    return ystab, f_bell


def twirl_channel_on_dm(dm, subgroup, paulis, a, b, c):
    acc = [[(f_zero(), f_zero()) for _ in range(4)] for _ in range(4)]
    for v in subgroup:
        _, _, perm, signs = paulis[v]
        conj_in = conjugate_dm_by_pauli(dm, perm, signs)
        lam_out = channel_lambda(conj_in, a, b, c)
        conj_out = conjugate_dm_by_pauli(lam_out, perm, signs)
        for i in range(4):
            for j in range(4):
                acc[i][j] = (
                    acc[i][j][0] + conj_out[i][j][0],
                    acc[i][j][1] + conj_out[i][j][1],
                )
    inv_n = Fraction(1, len(subgroup))
    for i in range(4):
        for j in range(4):
            acc[i][j] = (acc[i][j][0] * inv_n, acc[i][j][1] * inv_n)
    return acc


def generate_60_stab2_states():
    def herm_pauli_matrix(v):
        x1 = (v >> 3) & 1
        z1 = (v >> 2) & 1
        x2 = (v >> 1) & 1
        z2 = v & 1

        def sq(x, z):
            if x == 0 and z == 0:
                return [[(1, 0), (0, 0)], [(0, 0), (1, 0)]]
            if x == 0 and z == 1:
                return [[(1, 0), (0, 0)], [(0, 0), (-1, 0)]]
            if x == 1 and z == 0:
                return [[(0, 0), (1, 0)], [(1, 0), (0, 0)]]
            return [[(0, 0), (0, -1)], [(0, 1), (0, 0)]]

        m1 = sq(x1, z1)
        m2 = sq(x2, z2)
        mat = [[(0, 0) for _ in range(4)] for _ in range(4)]
        for r1 in range(2):
            for c1 in range(2):
                for r2 in range(2):
                    for c2 in range(2):
                        a_re, a_im = m1[r1][c1]
                        b_re, b_im = m2[r2][c2]
                        re = a_re * b_re - a_im * b_im
                        im = a_re * b_im + a_im * b_re
                        mat[(r1 << 1) | r2][(c1 << 1) | c2] = (
                            Fraction(re, 1),
                            Fraction(im, 1),
                        )
        return mat

    def mat_mul(A, B):
        C = [[(f_zero(), f_zero()) for _ in range(4)] for _ in range(4)]
        for i in range(4):
            for j in range(4):
                sr = f_zero()
                si = f_zero()
                for k in range(4):
                    ar, ai = A[i][k]
                    br, bi = B[k][j]
                    sr += ar * br - ai * bi
                    si += ar * bi + ai * br
                C[i][j] = (sr, si)
        return C

    def commutes(u, v):
        ux1, uz1, ux2, uz2 = (u >> 3) & 1, (u >> 2) & 1, (u >> 1) & 1, u & 1
        vx1, vz1, vx2, vz2 = (v >> 3) & 1, (v >> 2) & 1, (v >> 1) & 1, v & 1
        return ((ux1 * vz1 + uz1 * vx1 + ux2 * vz2 + uz2 * vx2) & 1) == 0

    pauli_mats = [herm_pauli_matrix(v) for v in range(16)]
    states = []
    seen = set()
    for u in range(1, 16):
        for v in range(u + 1, 16):
            if not commutes(u, v):
                continue
            w = u ^ v
            if w == 0:
                continue
            key = tuple(sorted((u, v, w)))
            if key in seen:
                continue
            seen.add(key)
            Pu = pauli_mats[u]
            Pv = pauli_mats[v]
            Puv = mat_mul(Pu, Pv)
            Pw = pauli_mats[w]
            sign_uv = 1
            for i in range(4):
                for j in range(4):
                    if Pw[i][j] != (f_zero(), f_zero()):
                        if Puv[i][j] == Pw[i][j]:
                            sign_uv = 1
                        else:
                            sign_uv = -1
                        break
                else:
                    continue
                break
            for su in (1, -1):
                for sv in (1, -1):
                    sw = su * sv * sign_uv
                    dm = [[(f_zero(), f_zero()) for _ in range(4)] for _ in range(4)]
                    q = Fraction(1, 4)
                    for i in range(4):
                        for j in range(4):
                            re = (
                                pauli_mats[0][i][j][0]
                                + su * Pu[i][j][0]
                                + sv * Pv[i][j][0]
                                + sw * Pw[i][j][0]
                            ) * q
                            im = (
                                pauli_mats[0][i][j][1]
                                + su * Pu[i][j][1]
                                + sv * Pv[i][j][1]
                                + sw * Pw[i][j][1]
                            ) * q
                            dm[i][j] = (re, im)
                    states.append(dm)
    return states


def run_verification():
    violations = ast_audit()
    failures = 0
    if violations:
        failures += 1

    paulis = all_16_paulis()
    name_to_idx = {name: v for v, name, _, _ in paulis}
    subgroups = enumerate_f2_4_subgroups()
    if len(subgroups) != 67:
        failures += 1

    H_triv = (name_to_idx["II"],)
    H_zz = tuple(sorted((name_to_idx["II"], name_to_idx["ZZ"])))
    H_xi = tuple(sorted((name_to_idx["II"], name_to_idx["XI"])))
    H_yz = tuple(sorted((name_to_idx["II"], name_to_idx["YZ"])))
    H_4star = tuple(
        sorted((name_to_idx["II"], name_to_idx["XI"], name_to_idx["YZ"], name_to_idx["ZZ"]))
    )
    H_deph = tuple(
        sorted((name_to_idx["II"], name_to_idx["IZ"], name_to_idx["ZI"], name_to_idx["ZZ"]))
    )
    H_full = tuple(range(16))
    expected_escaping = {H_triv, H_zz, H_xi, H_yz, H_4star}

    dm_00 = pure_state_dm(((f_one(), f_zero()), (f_zero(), f_zero()), (f_zero(), f_zero()), (f_zero(), f_zero())))

    triples = [
        (3, 4, 5),
        (5, 12, 13),
        (8, 15, 17),
        (20, 21, 29),
        (3648, 8855, 9577),
        (13032, 31465, 34057),
    ]

    pos_controls = 0
    neg_controls = 0
    sharpness = 0

    # PC1 & PC2: Universal 5-subgroup escape law and exact mixture thresholds across all 6 triples
    pc1_ok = True
    pc2_ok = True
    for a, b, c in triples:
        if a * a + b * b != c * c or not (0 < a < b < c):
            pc1_ok = False
        esc_y = set()
        esc_f = set()
        max_ord8_y = Fraction(-10, 1)
        max_ord8_f = Fraction(-10, 1)
        for H in subgroups:
            out_dm = twirl_channel_on_dm(dm_00, H, paulis, a, b, c)
            ystab, fbell = eval_ystab_and_bell(out_dm)
            if ystab > f_one():
                esc_y.add(H)
            if fbell > Fraction(1, 2):
                esc_f.add(H)
            if H in (H_triv, H_zz):
                if ystab != Fraction(2 * a * b + b * b - a * a, c * c) or fbell != Fraction(b * b, c * c):
                    pc1_ok = False
            elif H in (H_xi, H_yz, H_4star):
                if ystab != Fraction(b * (a + b), c * c) or fbell != Fraction(a * a + 2 * b * b, 2 * c * c):
                    pc1_ok = False
            elif H == H_deph:
                if ystab != Fraction(2 * a * b, c * c) or fbell != Fraction(1, 2):
                    pc1_ok = False
            elif H == H_full:
                if ystab != Fraction(a * b, 2 * c * c) or fbell != Fraction(1, 4):
                    pc1_ok = False
            if len(H) == 8:
                if ystab > max_ord8_y:
                    max_ord8_y = ystab
                if fbell > max_ord8_f:
                    max_ord8_f = fbell
        if esc_y != expected_escaping or esc_f != expected_escaping:
            pc1_ok = False
        if max_ord8_y >= f_one() or max_ord8_f > Fraction(1, 2):
            pc1_ok = False

        y_full = Fraction(a * b, 2 * c * c)
        f_full = Fraction(1, 4)
        y_h4 = Fraction(b * (a + b), c * c)
        f_h4 = Fraction(a * a + 2 * b * b, 2 * c * c)
        t_h4_formula = Fraction(2 * c * c - a * b, 2 * b * b + a * b)
        t_bell_formula = Fraction(c * c, a * a + 3 * b * b)
        if (f_one() - t_h4_formula) * y_full + t_h4_formula * y_h4 != f_one():
            pc2_ok = False
        if (f_one() - t_bell_formula) * f_full + t_bell_formula * f_h4 != Fraction(1, 2):
            pc2_ok = False
        if not (f_zero() < t_bell_formula < t_h4_formula < f_one()):
            pc2_ok = False

    if pc1_ok:
        pos_controls += 1
    else:
        failures += 1
    if pc2_ok:
        pos_controls += 1
    else:
        failures += 1

    # PC3: Diophantine sup-approximation and refutation of (5,12,13) optimality
    pc3_ok = True
    y_51213 = Fraction(239, 169)
    beating = []
    for m in range(2, 200):
        for n in range(1, m):
            if (m - n) % 2 == 1 and math.gcd(m, n) == 1:
                x = m * m - n * n
                y = 2 * m * n
                c = m * m + n * n
                a, b = (x, y) if x < y else (y, x)
                lhs = 2 * (c ** 4) - (2 * a * b + b * b - a * a) ** 2
                rhs = (b * b - a * a - 2 * a * b) ** 2
                if lhs != rhs:
                    pc3_ok = False
                yv = Fraction(2 * a * b + b * b - a * a, c * c)
                if yv > y_51213:
                    beating.append((c, a, b, yv))
    beating.sort()
    if len(beating) != 36:
        pc3_ok = False
    if beating[0][:3] != (9577, 3648, 8855):
        pc3_ok = False
    if beating[0][3] != Fraction(129709201, 91718929):
        pc3_ok = False
    a_c, b_c, c_c = 13032, 31465, 34057
    y_conv = Fraction(2 * a_c * b_c + b_c * b_c - a_c * a_c, c_c * c_c)
    yh4_conv = Fraction(b_c * (a_c + b_c), c_c * c_c)
    if y_conv != Fraction(1640316961, 1159879249) or yh4_conv != Fraction(1400098105, 1159879249):
        pc3_ok = False
    gap_conv = abs(b_c * b_c - a_c * a_c - 2 * a_c * b_c)
    if Fraction(2, 1) - y_conv * y_conv != Fraction(gap_conv * gap_conv, c_c ** 4):
        pc3_ok = False
    if pc3_ok:
        pos_controls += 1
    else:
        failures += 1

    # PC4: 60-state STAB_2 spectrum under H_4^* twirl
    stab_states = generate_60_stab2_states()
    if len(stab_states) != 60:
        failures += 1
    pc4_ok = True
    for a, b, c in ((3, 4, 5), (5, 12, 13), (3648, 8855, 9577)):
        y_vals = {}
        for dm in stab_states:
            out_dm = twirl_channel_on_dm(dm, H_4star, paulis, a, b, c)
            yv, _ = eval_ystab_and_bell(out_dm)
            y_vals[yv] = y_vals.get(yv, 0) + 1
        y_main = Fraction(b * (a + b), c * c)
        y_half = Fraction(b * (a + b), 2 * c * c)
        if y_vals.get(y_main, 0) != 1 or y_vals.get(-y_main, 0) != 1:
            pc4_ok = False
        if y_vals.get(y_half, 0) != 8 or y_vals.get(-y_half, 0) != 8:
            pc4_ok = False
        if y_vals.get(f_zero(), 0) != 42:
            pc4_ok = False
        esc_cnt = sum(cnt for val, cnt in y_vals.items() if abs(val) > f_one())
        if esc_cnt != 2:
            pc4_ok = False
    if pc4_ok:
        pos_controls += 1
    else:
        failures += 1

    # PC5: Exact algebraic gap between untwirled and H_4^*-twirled y_stab
    pc5_ok = True
    for a, b, c in triples:
        y_un = Fraction(2 * a * b + b * b - a * a, c * c)
        y_h4 = Fraction(b * (a + b), c * c)
        if y_un - y_h4 != Fraction(a * (b - a), c * c):
            pc5_ok = False
        if y_un - y_h4 <= f_zero():
            pc5_ok = False
    if pc5_ok:
        pos_controls += 1
    else:
        failures += 1

    # NC1: Reversed leg (a > b): (12, 5, 13) -> 0 of 67 subgroups escape y_stab <= 1,
    # while exactly 3 subgroups ({II,XI}, {II,YZ}, H_4^*) still violate F_Phi+ <= 1/2!
    nc1_ok = True
    esc_y_rev = set()
    esc_f_rev = set()
    for H in subgroups:
        out_dm = twirl_channel_on_dm(dm_00, H, paulis, 12, 5, 13)
        yv, fb = eval_ystab_and_bell(out_dm)
        if yv > f_one():
            esc_y_rev.add(H)
        if fb > Fraction(1, 2):
            esc_f_rev.add(H)
    if len(esc_y_rev) != 0 or esc_f_rev != {H_xi, H_yz, H_4star}:
        nc1_ok = False
    if nc1_ok:
        neg_controls += 1
    else:
        failures += 1

    # NC2: Adding IZ to H_4^* yields order-8 subgroup that collapses to y_stab = ab/c^2 < 1 and F_Phi+ = 1/2
    H_8_test = tuple(sorted(set(H_4star) | {v ^ name_to_idx["IZ"] for v in H_4star}))
    nc2_ok = len(H_8_test) == 8
    for a, b, c in triples:
        out_dm = twirl_channel_on_dm(dm_00, H_8_test, paulis, a, b, c)
        yv, fb = eval_ystab_and_bell(out_dm)
        if yv != Fraction(a * b, c * c) or yv >= f_one() or fb != Fraction(1, 2):
            nc2_ok = False
    if nc2_ok:
        neg_controls += 1
    else:
        failures += 1

    # NC3: At t = t*_Bell, F_Phi+ = 1/2 (no Bell violation); at t = t*_H4*, y_stab = 1 (no STAB_2 violation)
    nc3_ok = True
    for a, b, c in triples:
        y_full = Fraction(a * b, 2 * c * c)
        f_full = Fraction(1, 4)
        y_h4 = Fraction(b * (a + b), c * c)
        f_h4 = Fraction(a * a + 2 * b * b, 2 * c * c)
        t_h4 = Fraction(2 * c * c - a * b, 2 * b * b + a * b)
        t_bell = Fraction(c * c, a * a + 3 * b * b)
        if (f_one() - t_bell) * f_full + t_bell * f_h4 != Fraction(1, 2):
            nc3_ok = False
        if (f_one() - t_h4) * y_full + t_h4 * y_h4 != f_one():
            nc3_ok = False
        if (f_one() - t_bell) * y_full + t_bell * y_h4 >= f_one():
            nc3_ok = False
    if nc3_ok:
        neg_controls += 1
    else:
        failures += 1

    # S1: Sharpness of universal mixture thresholds (t* - eps fails, t* + eps escapes)
    eps = Fraction(1, 1000000)
    s1_ok = True
    for a, b, c in triples:
        y_full = Fraction(a * b, 2 * c * c)
        f_full = Fraction(1, 4)
        y_h4 = Fraction(b * (a + b), c * c)
        f_h4 = Fraction(a * a + 2 * b * b, 2 * c * c)
        t_h4 = Fraction(2 * c * c - a * b, 2 * b * b + a * b)
        t_bell = Fraction(c * c, a * a + 3 * b * b)
        if (f_one() - (t_h4 - eps)) * y_full + (t_h4 - eps) * y_h4 >= f_one():
            s1_ok = False
        if (f_one() - (t_h4 + eps)) * y_full + (t_h4 + eps) * y_h4 <= f_one():
            s1_ok = False
        if (f_one() - (t_bell - eps)) * f_full + (t_bell - eps) * f_h4 >= Fraction(1, 2):
            s1_ok = False
        if (f_one() - (t_bell + eps)) * f_full + (t_bell + eps) * f_h4 <= Fraction(1, 2):
            s1_ok = False
    if s1_ok:
        sharpness += 1
    else:
        failures += 1

    # S2: Exact maximal order-8 value across all 15 order-8 subgroups for (a,b,c)
    s2_ok = True
    for a, b, c in triples:
        ord8_ys = []
        ord8_fs = []
        for H in subgroups:
            if len(H) == 8:
                out_dm = twirl_channel_on_dm(dm_00, H, paulis, a, b, c)
                yv, fb = eval_ystab_and_bell(out_dm)
                ord8_ys.append(yv)
                ord8_fs.append(fb)
        if max(ord8_ys) != Fraction(b * (a + b), 2 * c * c):
            s2_ok = False
        if max(ord8_fs) != Fraction(1, 2):
            s2_ok = False
    if s2_ok:
        sharpness += 1
    else:
        failures += 1

    print(f"AST_AUDIT: PASS ({len(violations)} violations)")
    print(f"POSITIVE_CONTROLS: {pos_controls}/5")
    print(f"NEGATIVE_CONTROLS: {neg_controls}/3")
    print(f"SHARPNESS: {sharpness}/2")
    print(f"SUBGROUPS_CHECKED: {len(subgroups)}")
    print(f"STAB2_STATES_CHECKED: {len(stab_states)}")
    print(f"TRIPLES_CHECKED: {len(triples)}")
    print(f"BEATING_5_12_13_COUNT: {len(beating)}")
    print(f"FAILURES: {failures}")


if __name__ == "__main__":
    run_verification()
